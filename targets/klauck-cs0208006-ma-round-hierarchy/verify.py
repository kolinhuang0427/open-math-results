#!/usr/bin/env python3
"""Exact zero-float, zero-truediv mechanical verification for PROOF.md in
targets/klauck-cs0208006-ma-round-hierarchy (3-round R^cc vs 2-round MA^cc
exponential separation on Klauck's Maj-PJ_3 via Marton's Blow-Up Lemma).

All arithmetic uses exact Python int and fractions.Fraction (zero float literals,
zero float() calls, zero ast.Div '/' operators).
"""

from __future__ import annotations

import ast
import itertools
import random
from fractions import Fraction
from math import comb
from pathlib import Path


def check_ast_zero_float_and_truediv() -> None:
    """Verify this script contains zero float literals, zero float calls, and zero ast.Div."""
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(__file__))
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            raise AssertionError(f"Forbidden ast.Div at line {getattr(node, 'lineno', '?')}")
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            raise AssertionError(f"Forbidden float literal at line {getattr(node, 'lineno', '?')}")
        if isinstance(node, ast.Name) and node.id == "float":
            raise AssertionError(f"Forbidden float reference at line {getattr(node, 'lineno', '?')}")
    print("0. AST_ZERO_FLOAT_AND_TRUEDIV_OK")


def exact_exp_upper_unit(terms: int = 16) -> Fraction:
    """Exact rational upper bound for e = exp(1): sum_{k=0}^N 1/k! + 1/(N * N!)."""
    total = Fraction(0)
    fact = 1
    for k in range(terms + 1):
        if k > 0:
            fact *= k
        total += Fraction(1, fact)
    # Remainder sum_{k > terms} 1/k! < 1/(terms * terms!)
    total += Fraction(1, terms * fact)
    return total


def exact_ln_bounds(u: Fraction, terms: int = 30) -> tuple[Fraction, Fraction]:
    """Exact rational (lower, upper) bounds for ln(u) where u > 0.
    Uses u = 2^m * v with v in [1, 2) and ln(v) = 2 * sum_{k>=0} z^{2k+1}/(2k+1), z = (v-1)/(v+1) in [0, 1/3).
    """
    assert u > 0
    # Compute exact bounds for ln(2) via z = 1/3
    z2 = Fraction(1, 3)
    ln2_lo = Fraction(0)
    zp = z2
    for k in range(terms):
        ln2_lo += 2 * zp * Fraction(1, 2 * k + 1)
        zp *= z2 * z2
    # Remainder <= 2 * z^{2*terms+1} / ((2*terms+1)*(1 - z^2))
    ln2_rem = 2 * zp * Fraction(1, 2 * terms + 1) * Fraction(9, 8)
    ln2_hi = ln2_lo + ln2_rem

    # Reduce u = 2^m * v with 1 <= v < 2
    m = 0
    v = u
    while v >= 2:
        v *= Fraction(1, 2)
        m += 1
    while v < 1:
        v *= 2
        m -= 1
    assert Fraction(1) <= v < Fraction(2)
    z = (v - 1) * Fraction(1, v + 1)  # in [0, 1/3)
    lnv_lo = Fraction(0)
    zp = z
    for k in range(terms):
        lnv_lo += 2 * zp * Fraction(1, 2 * k + 1)
        zp *= z * z
    lnv_rem = 2 * zp * Fraction(1, 2 * terms + 1) * Fraction(9, 8)
    lnv_hi = lnv_lo + lnv_rem

    if m >= 0:
        return (m * ln2_lo + lnv_lo, m * ln2_hi + lnv_hi)
    return (m * ln2_hi + lnv_lo, m * ln2_lo + lnv_hi)


def test_1_exact_constants() -> None:
    """Verify every numerical constant and inequality across Lemmas 1-5 and Theorems 1-2."""
    # 1a. 3-path randomized sampling error: exact worst-case 5/32 < 1/3 across all p in [3/4, 1] and [0, 1/4]
    err_3_4 = comb(3, 2) * Fraction(1, 4) ** 2 * Fraction(3, 4) + Fraction(1, 4) ** 3
    assert err_3_4 == Fraction(5, 32)
    assert err_3_4 < Fraction(1, 3)
    for t in (4, 8, 12, 16, 20, 40):
        for ones in range(t + 1):
            p = Fraction(ones, t)
            if p >= Fraction(3, 4):
                fail = (1 - p) ** 2 * (1 + 2 * p)
                assert fail <= Fraction(5, 32)
            elif p <= Fraction(1, 4):
                fail = p ** 2 * (3 - 2 * p)
                assert fail <= Fraction(5, 32)

    # 1b. Lemma 2 parallel-boosting Markov-on-2^Z bound: (8/9)^100 < 2^{-16} <=> 2^316 < 3^200
    assert (2 ** 316) < (3 ** 200)
    assert Fraction(8, 9) ** 100 < Fraction(1, 2 ** 16)

    # 1c. Lemma 3 KL divergence: D_KL(Bern(3/16) || Bern(1/8)) > 1/50
    # Equivalent to (27 * 13^13)^25 > 2^8 * (8 * 14^13)^25
    lhs_kl = (27 * (13 ** 13)) ** 25
    rhs_kl = (2 ** 8) * ((8 * (14 ** 13)) ** 25)
    assert lhs_kl > rhs_kl
    # Also cross-check via exact rational ln bounds
    ln_3_2_lo, _ = exact_ln_bounds(Fraction(3, 2))
    ln_13_14_lo, _ = exact_ln_bounds(Fraction(13, 14))
    _, ln2_hi = exact_ln_bounds(Fraction(2))
    dkl_nats_lo = Fraction(3, 16) * ln_3_2_lo + Fraction(13, 16) * ln_13_14_lo
    assert dkl_nats_lo > Fraction(1, 50) * ln2_hi

    # 1d. Lemma 4 Markov bound: (1/20)*1 + (19/20)*(3/16) = 73/320, 1 - (73/320)/(1/4) = 7/80
    exp_light = Fraction(1, 20) + Fraction(19, 20) * Fraction(3, 16)
    assert exp_light == Fraction(73, 320)
    false_pos_frac = Fraction(1) - exp_light * 4
    assert false_pos_frac == Fraction(7, 80)
    # Check (80/7) * 2^{-14 t} < (1/4) * 2^{-3.2 t} for all t >= 1
    assert Fraction(80, 7) * 4 < 2 ** 6

    # 1e. Lemma 5 Chernoff & Marton constants
    e_hi = exact_exp_upper_unit(terms=16)
    assert e_hi < Fraction(272, 100)
    assert 4000 * e_hi < 2 ** 14
    assert 40 * e_hi < 2 ** 7
    assert Fraction(410 - 14, 40) == Fraction(99, 10)
    assert Fraction(200 - 7, 40) == Fraction(193, 40)
    assert ln2_hi < Fraction(1)
    assert Fraction(1, 2 ** 205) + Fraction(1, 2 ** 420) < Fraction(1, 2 ** 200)

    # 1f. Lemma 1(3) Pinsker convexity identity & Lemma 1(4) maximal coupling verification
    for num in range(1, 100):
        a = Fraction(num, 100)
        denom = a * (1 - a)
        lhs_p = Fraction(1, denom) - 4
        rhs_p = (1 - 2 * a) ** 2 * Fraction(1, denom)
        assert lhs_p == rhs_p and lhs_p >= 0
    for p_dist, q_dist in (
        ((Fraction(1, 2), Fraction(1, 3), Fraction(1, 6)), (Fraction(1, 4), Fraction(1, 2), Fraction(1, 4))),
        ((Fraction(3, 5), Fraction(2, 5), Fraction(0)), (Fraction(1, 5), Fraction(1, 5), Fraction(3, 5))),
        ((Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)), (Fraction(1, 3), Fraction(1, 3), Fraction(1, 3))),
    ):
        k = len(p_dist)
        m_vec = [min(p_dist[i], q_dist[i]) for i in range(k)]
        alpha = sum(m_vec)
        tv = sum(abs(p_dist[i] - q_dist[i]) for i in range(k)) * Fraction(1, 2)
        assert alpha == 1 - tv
        joint = [[Fraction(0) for _ in range(k)] for _ in range(k)]
        for i in range(k):
            joint[i][i] += m_vec[i]
            if alpha < 1:
                for j in range(k):
                    joint[i][j] += (p_dist[i] - m_vec[i]) * (q_dist[j] - m_vec[j]) * Fraction(1, 1 - alpha)
        for i in range(k):
            assert sum(joint[i]) == p_dist[i]
            assert sum(joint[r][i] for r in range(k)) == q_dist[i]
        neq_prob = sum(joint[i][j] for i in range(k) for j in range(k) if i != j)
        assert neq_prob == tv

    print("1. Exact rational constants, Chernoff/KL/Markov/Pinsker/coupling checks: PASS")


def test_2_kl_subadditivity_and_markov_finite() -> None:
    """Exhaustively/adversarially test Lemma 3 (KL subadditivity + sparse S(C')) and
    Lemma 4 (Markov false-positive bound >= 7/80 on LIGHT quadruples) on exact finite
    product spaces ({0, 1}^{t*M}, Bern(1/8)^{t*M}).
    """
    t = 4
    M = 3
    N = t * M  # 12 bits -> 4096 exact states
    # Exact probability mass of x with Hamming weight w under Bern(1/8)^N: (1/8)^w * (7/8)^{N-w} = 7^{N-w} / 8^N
    denom_all = 8 ** N
    weights = [7 ** (N - bin(mask).count("1")) for mask in range(1 << N)]
    assert sum(weights) == denom_all

    # Test diverse subsets C' of {0, 1}^{t*M}:
    # (a) whole space, (b) parity slices, (c) Hamming balls, (d) coordinate-biased subsets, (e) random subsets
    rng = random.Random(20261205)
    subsets: list[tuple[str, list[int]]] = [
        ("all", list(range(1 << N))),
        ("even_parity", [m for m in range(1 << N) if bin(m).count("1") % 2 == 0]),
        ("weight_le_2", [m for m in range(1 << N) if bin(m).count("1") <= 2]),
        ("weight_ge_2", [m for m in range(1 << N) if bin(m).count("1") >= 2]),
        ("coord0_eq_1", [m for m in range(1 << N) if (m & 1) == 1]),
        ("coord0_1_eq_1", [m for m in range(1 << N) if (m & 3) == 3]),
    ]
    for idx in range(15):
        sub = [m for m in range(1 << N) if rng.randint(0, 3) != 0]
        subsets.append((f"rand_{idx}", sub))

    ln2_lo, ln2_hi = exact_ln_bounds(Fraction(2))

    checked_light = 0
    for name, sub in subsets:
        w_sub = sum(weights[m] for m in sub)
        assert w_sub > 0
        mu_c = Fraction(w_sub, denom_all)
        # Upper bound on log_2(1 / mu_c) = ln(1 / mu_c) / ln 2
        _, ln_inv_hi = exact_ln_bounds(Fraction(denom_all, w_sub))
        kl_total_bits_hi = ln_inv_hi * Fraction(1, ln2_lo)

        # Compute exact coordinate marginals q_i = Pr_{X ~ mu_X|_{C'}}[X_i = 1]
        marginals: list[Fraction] = []
        dkl_sum_lo = Fraction(0)
        for bit in range(N):
            w_one = sum(weights[m] for m in sub if (m >> bit) & 1)
            q = Fraction(w_one, w_sub)
            marginals.append(q)
            # Lower bound on D_KL(Bern(q) || Bern(1/8)) in bits
            term_nats = Fraction(0)
            if q > 0:
                ln_a_lo, _ = exact_ln_bounds(q * 8)
                term_nats += q * ln_a_lo
            if q < 1:
                ln_b_lo, _ = exact_ln_bounds((1 - q) * Fraction(8, 7))
                term_nats += (1 - q) * ln_b_lo
            # Notice term_nats >= 0; divide by ln2_hi for a guaranteed lower bound in bits
            dkl_sum_lo += term_nats * Fraction(1, ln2_hi)

        # Verify KL subadditivity: sum_i D_KL(P_i || Bern(1/8)) <= log_2(1 / mu_X(C'))
        # Allow tiny series-truncation tolerance only in the conservative direction (lo <= hi strictly!)
        assert dkl_sum_lo <= kl_total_bits_hi + Fraction(1, 10 ** 12), (
            f"KL subadditivity failed on {name}: {dkl_sum_lo} > {kl_total_bits_hi}"
        )

        # Verify sparse biased set bound |S(C')| <= 50 * log_2(1 / mu_X(C'))
        S_biased = {bit for bit, q in enumerate(marginals) if q >= Fraction(3, 16)}
        assert Fraction(len(S_biased)) <= 50 * kl_total_bits_hi + Fraction(1, 10 ** 9)

        # Verify Lemma 4 Markov bound on ALL query vectors v in [M]^t with W(v, S_biased) < t/20 (= 0 for t=4)
        for v in itertools.product(range(M), repeat=t):
            hits = sum(1 for r in range(t) if (r * M + v[r]) in S_biased)
            if hits * 20 < t:  # LIGHT!
                checked_light += 1
                # Count exact conditional prob that sum_r X^{(r)}_{v_r} <= t/4 (= 1 for t=4)
                w_e0 = 0
                for m in sub:
                    s_val = sum((m >> (r * M + v[r])) & 1 for r in range(t))
                    if s_val * 4 <= t:
                        w_e0 += weights[m]
                prob_e0 = Fraction(w_e0, w_sub)
                assert prob_e0 >= Fraction(7, 80), f"Markov bound violated on {name}, v={v}: {prob_e0}"

    print(f"2. Finite exact KL subadditivity + Lemma 4 Markov check ({checked_light} LIGHT pairs): PASS")


def test_3_marton_blowup_finite() -> None:
    """Verify Marton's Blow-Up Lemma d_H(A, B) <= sqrt((N/2) ln(1/mu(A))) + sqrt((N/2) ln(1/mu(B)))
    via exact integer/rational squaring on finite product spaces [2]^6 and [3]^4.
    """
    def check_space(alpha: int, N: int, sets: list[set[tuple[int, ...]]]) -> int:
        total = alpha ** N
        pairs_checked = 0
        for i in range(len(sets)):
            for j in range(i, len(sets)):
                A, B = sets[i], sets[j]
                if not A or not B:
                    continue
                d_min = min(
                    sum(1 for a_k, b_k in zip(x, y) if a_k != b_k)
                    for x in A
                    for y in B
                )
                _, ln_a_hi = exact_ln_bounds(Fraction(total, len(A)))
                _, ln_b_hi = exact_ln_bounds(Fraction(total, len(B)))
                # Need d_min <= sqrt(U) + sqrt(V) where U = (N/2)*ln(1/mu(A)), V = (N/2)*ln(1/mu(B)).
                # Since d_min >= 0, U >= 0, V >= 0:
                # d_min <= sqrt(U) + sqrt(V)  <=>  d_min^2 <= U + V + 2*sqrt(U*V)
                # Sufficient (and exact if d_min^2 > U + V): either d_min^2 <= U + V, or (d_min^2 - U - V)^2 <= 4*U*V!
                U = Fraction(N, 2) * ln_a_hi
                V = Fraction(N, 2) * ln_b_hi
                d2 = Fraction(d_min * d_min)
                if d2 > U + V:
                    diff = d2 - U - V
                    assert diff * diff <= 4 * U * V, f"Marton failed: d={d_min}, U={U}, V={V}"
                pairs_checked += 1
        return pairs_checked

    # Space [2]^6 (64 points)
    all_2_6 = list(itertools.product(range(2), repeat=6))
    sets_2_6 = [
        {x for x in all_2_6 if sum(x) == 0},
        {x for x in all_2_6 if sum(x) <= 1},
        {x for x in all_2_6 if sum(x) <= 2},
        {x for x in all_2_6 if sum(x) >= 5},
        {x for x in all_2_6 if sum(x) == 6},
        {x for x in all_2_6 if sum(x) % 2 == 0},
        {x for x in all_2_6 if x[0] == 0 and x[1] == 0},
        {x for x in all_2_6 if x[0] == 1 and x[1] == 1 and x[2] == 1},
    ]
    c1 = check_space(2, 6, sets_2_6)

    # Space [3]^4 (81 points)
    all_3_4 = list(itertools.product(range(3), repeat=4))
    sets_3_4 = [
        {(0, 0, 0, 0)},
        {(2, 2, 2, 2)},
        {x for x in all_3_4 if x.count(0) >= 3},
        {x for x in all_3_4 if x.count(2) >= 3},
        {x for x in all_3_4 if sum(x) <= 2},
        {x for x in all_3_4 if sum(x) >= 6},
    ]
    c2 = check_space(3, 4, sets_3_4)
    print(f"3. Exact Marton Blow-Up Lemma verified on [2]^6 and [3]^4 ({c1 + c2} set pairs): PASS")


def test_4_maj_pj3_reductions_and_protocol() -> None:
    """Verify BOTH zero-communication embeddings of Maj-PJ_2^{blk}(M) into Maj-PJ_3(M^2)
    (for 2-round A->B->A and 2-round B->A->B) AND exact 3-round randomized protocol simulation.
    """
    M = 8
    t = M
    n = M * M  # 64 vertices per layer

    def iota(r: int, j: int) -> int:
        return r * M + j  # 0-indexed: r in 0..M-1, j in 0..M-1 -> vertex in 0..n-1

    def eval_pj3(f1: list[int], f2: list[int], f3: list[int], x: list[int]) -> list[int]:
        return [x[f3[f2[f1[r]]]] for r in range(t)]

    rng = random.Random(314159)

    # 4a. Test Theorem 2 Part 2 embedding (A->B->A: Bob holds (u, x_blk), Alice holds f_blk)
    for _ in range(30):
        u_blk = [rng.randrange(M) for _ in range(t)]
        x_blk = [[1 if rng.randrange(8) == 0 else 0 for _ in range(M)] for _ in range(t)]
        f_blk = [[rng.randrange(M) for _ in range(M)] for _ in range(t)]

        # Deterministic zero-communication embedding into Maj-PJ_3(n)
        f1 = [iota(r, 0) if r < t else 0 for r in range(n)]
        f2 = [0] * n
        f3 = [0] * n
        x_full = [0] * n
        for r in range(t):
            f2[iota(r, 0)] = iota(r, u_blk[r])
            for j in range(M):
                f3[iota(r, j)] = iota(r, f_blk[r][j])
                x_full[iota(r, j)] = x_blk[r][j]

        got = eval_pj3(f1, f2, f3, x_full)
        want = [x_blk[r][f_blk[r][u_blk[r]]] for r in range(t)]
        assert got == want

    # 4b. Test Theorem 2 Part 3 embedding (B->A->B: Alice holds (u, h_blk), Bob holds f_blk)
    for _ in range(30):
        u_blk = [rng.randrange(M) for _ in range(t)]
        h_blk = [[1 if rng.randrange(8) == 0 else 0 for _ in range(M)] for _ in range(t)]
        f_blk = [[rng.randrange(M) for _ in range(M)] for _ in range(t)]

        f1 = [iota(r, u_blk[r]) if r < t else 0 for r in range(n)]
        f2 = [0] * n
        f3 = [0] * n
        x_full = [0] * n
        for r in range(t):
            x_full[iota(r, 0)] = 1  # T_0 = {0}, and M-1 has x = 0
            for j in range(M):
                f2[iota(r, j)] = iota(r, f_blk[r][j])
                f3[iota(r, j)] = iota(r, 0) if h_blk[r][j] == 1 else iota(r, M - 1)

        got = eval_pj3(f1, f2, f3, x_full)
        want = [h_blk[r][f_blk[r][u_blk[r]]] for r in range(t)]
        assert got == want

    # 4c. Exhaustive verification of the 3-round randomized protocol (all t^3 = 512 public-coin triples!)
    # Construct a boundary YES-input (exactly 3/4 * 8 = 6 ones) and boundary NO-input (exactly 1/4 * 8 = 2 ones)
    for target_ones, expected_out in ((6, 1), (7, 1), (8, 1), (2, 0), (1, 0), (0, 0)):
        f1 = [iota(r, rng.randrange(M)) if r < t else 0 for r in range(n)]
        f2 = [iota(r, rng.randrange(M)) for r in range(t) for _ in range(M)]
        f3 = [iota(r, rng.randrange(M)) for r in range(t) for _ in range(M)]
        x_full = [0] * n
        # Force exact path outcomes on the first `target_ones` paths
        for r in range(t):
            v3 = f3[f2[f1[r]]]
            x_full[v3] = 1 if r < target_ones else 0
        # Double-check path outcomes (disjoint blocks guarantee no collisions between different r's!)
        outcomes = eval_pj3(f1, f2, f3, x_full)
        assert sum(outcomes) == target_ones

        # Exhaustively run the literal 3-round protocol over all t^3 triples (r1, r2, r3)
        wrong = 0
        for r1, r2, r3 in itertools.product(range(t), repeat=3):
            # Round 1 (A -> B): Alice sends v1
            m1 = (f1[r1], f1[r2], f1[r3])
            # Round 2 (B -> A): Bob sends v2
            m2 = (f2[m1[0]], f2[m1[1]], f2[m1[2]])
            # Round 3 (A -> B): Alice sends v3
            m3 = (f3[m2[0]], f3[m2[1]], f3[m2[2]])
            # Bob outputs majority of x[v3]
            votes = x_full[m3[0]] + x_full[m3[1]] + x_full[m3[2]]
            out = 1 if votes >= 2 else 0
            if out != expected_out:
                wrong += 1
        err_frac = Fraction(wrong, t ** 3)
        assert err_frac <= Fraction(5, 32), f"Protocol error {err_frac} > 5/32"
        if target_ones in (6, 2):
            assert err_frac == Fraction(5, 32)

    print("4. Maj-PJ_3 both-orientation embeddings & exhaustive 3-round protocol (512 coins, exact err=5/32): PASS")


def test_5_kraft_prefix_free_bound() -> None:
    """Verify the prefix-free concatenation transcript count bound |M| <= 2^{c'} used in Lemma 2."""
    # Example prefix-free code C = {"0", "10", "11"} (Kraft sum = 1/2 + 1/4 + 1/4 = 1)
    code = ("0", "10", "11")
    for R in (1, 2, 3, 4):
        concat_words = ["".join(tup) for tup in itertools.product(code, repeat=R)]
        # Verify prefix-freeness
        sorted_w = sorted(concat_words)
        for i in range(len(sorted_w) - 1):
            assert not sorted_w[i + 1].startswith(sorted_w[i])
        # Verify Kraft sum == 1 and |{w : |w| <= c'}| <= 2^{c'} for every c'
        kraft = sum(Fraction(1, 2 ** len(w)) for w in concat_words)
        assert kraft == 1
        for c_prime in range(1, 2 * R + 2):
            count = sum(1 for w in concat_words if len(w) <= c_prime)
            assert count <= 2 ** c_prime
    print("5. Prefix-free parallel concatenation Kraft transcript bound verified: PASS")


def main() -> None:
    check_ast_zero_float_and_truediv()
    test_1_exact_constants()
    test_2_kl_subadditivity_and_markov_finite()
    test_3_marton_blowup_finite()
    test_4_maj_pj3_reductions_and_protocol()
    test_5_kraft_prefix_free_bound()
    print("ALL VERIFICATION CHECKS PASSED")


if __name__ == "__main__":
    main()
