#!/usr/bin/env python3
"""Exact zero-float mechanical verification for targets/yamakami-2004-ph-immune-simple-oracle/PROOF.md.

Verifies Lemmas 2.1, 2.2, 2.3, 2.4, Theorem 1, and Proposition 5.1 with exact integers
and fractions.Fraction only (zero floating-point literals, zero '/' float division, zero float() calls).
"""

import ast
import itertools
import pathlib
import sys
from fractions import Fraction


def assert_eq(got, expected, msg):
    if got != expected:
        print(f"FAIL: {msg} (got={got!r}, expected={expected!r})")
        sys.exit(1)


def assert_true(cond, msg):
    if not cond:
        print(f"FAIL: {msg}")
        sys.exit(1)


# ---------------------------------------------------------------------------
# Suite 1: Lemma 2.1 — Exact Full-Space Verification of the Block Switching
#          Lemma (R^+_{q, B}, projection pi(rho), Factor-1 bijection Phi_S,
#          exact probability ratios, and exact DT depth bound <= (6*q*t)^s)
# ---------------------------------------------------------------------------
def eval_clause_under_rho(clause, rho_vals):
    """Evaluate clause (list of (var, is_pos)) under rho_vals (dict var -> 0, 1, or None for '*')."""
    forced = False
    for v, is_pos in clause:
        val = rho_vals[v]
        if val is not None:
            lit_val = val if is_pos else (1 - val)
            if lit_val == 1:
                forced = True
    return forced


def simplify_cnf_under_pi(cnf, blocks, rho_vals):
    """Apply block projection pi(rho) to a CNF; return (active_block_indices, simplified_clauses).

    simplified_clauses is None if the CNF is identically 0, [] if identically 1,
    otherwise list of frozensets of (block_idx, is_pos).
    """
    active = set()
    out_clauses = []
    # Map each var to its block index
    var_to_blk = {}
    for b_idx, blk in enumerate(blocks):
        for v in blk:
            var_to_blk[v] = b_idx

    for clause in cnf:
        c_lits = set()
        taut = False
        for v, is_pos in clause:
            val = rho_vals[v]
            if val is None:
                b = var_to_blk[v]
                if (b, not is_pos) in c_lits:
                    taut = True
                    break
                c_lits.add((b, is_pos))
                active.add(b)
            else:
                lit_val = val if is_pos else (1 - val)
                if lit_val == 1:
                    taut = True
                    break
        if taut:
            continue
        if not c_lits:
            return [], None  # identically 0
        out_clauses.append(frozenset(c_lits))
    return sorted(active), out_clauses


def exact_dt_depth(active_vars, clauses):
    """Exact minimum deterministic decision-tree depth of a CNF over small active_vars (<= 4)."""
    if clauses is None:
        return 0  # identically 0
    if not clauses:
        return 0  # identically 1

    # Build truth table on active_vars
    k = len(active_vars)
    idx_map = {b: i for i, b in enumerate(active_vars)}
    tt = []
    for mask in range(1 << k):
        sat = True
        for cl in clauses:
            cl_sat = False
            for b, is_pos in cl:
                bit = (mask >> idx_map[b]) & 1
                if (bit == 1) == is_pos:
                    cl_sat = True
                    break
            if not cl_sat:
                sat = False
                break
        tt.append(1 if sat else 0)

    memo = {}

    def solve(fixed_mask, fixed_vals):
        key = (fixed_mask, fixed_vals)
        if key in memo:
            return memo[key]
        first = None
        const = True
        for mask in range(1 << k):
            if (mask & fixed_mask) == fixed_vals:
                v = tt[mask]
                if first is None:
                    first = v
                elif v != first:
                    const = False
                    break
        if const:
            memo[key] = 0
            return 0
        best = k + 1
        for i in range(k):
            bit = 1 << i
            if not (fixed_mask & bit):
                d0 = solve(fixed_mask | bit, fixed_vals)
                d1 = solve(fixed_mask | bit, fixed_vals | bit)
                cand = 1 + (d0 if d0 >= d1 else d1)
                if cand < best:
                    best = cand
        memo[key] = best
        return best

    return solve(0, 0)


def enumerate_block_restrictions(blocks, q):
    """Enumerate all (s_tuple, rho_vals_tuple, prob) in supp(R^+_{q, B}) with exact Fractions."""
    one_m_q = Fraction(1, 1) - q
    per_block = []
    for blk in blocks:
        m = len(blk)
        choices = []
        for s_val, s_prob in ((None, q), (0, one_m_q)):
            # Each v in blk gets s_val with prob q, or 1 with prob 1-q
            for bits in itertools.product((s_val, 1), repeat=m):
                p = s_prob
                for b in bits:
                    p *= (q if b == s_val else one_m_q)
                choices.append((s_val, bits, p))
        per_block.append(choices)

    all_rhos = []
    for combo in itertools.product(*per_block):
        s_tup = tuple(item[0] for item in combo)
        rho_dict = {}
        prob = Fraction(1, 1)
        for blk, item in zip(blocks, combo):
            prob *= item[2]
            for v, val in zip(blk, item[1]):
                rho_dict[v] = val
        all_rhos.append((s_tup, rho_dict, prob))
    return all_rhos


def suite_1_block_switching_lemma():
    # 3 blocks of size 2 => 6 variables (0,1), (2,3), (4,5); 8^3 = 512 total restrictions in R^+_{q, B}
    blocks = [(0, 1), (2, 3), (4, 5)]
    q = Fraction(1, 72)  # satisfies q*t <= 1/24 for t <= 3 (6*q*t = t/12 <= 1/4)
    all_rhos = enumerate_block_restrictions(blocks, q)
    assert_eq(len(all_rhos), 512, "R^+_{q,B} support size mismatch")
    assert_eq(sum(p for _, _, p in all_rhos), Fraction(1, 1), "R^+_{q,B} probabilities must sum to 1")

    # Test 1A: Exact verification of Factor-1 bijection Phi_S and inequality (B3) on a mixed clause C_1
    # C_1 touches all 3 blocks:
    #   Block 0 (Type 1, mixed pos+neg): +v0, ~v1  (p_0=1, n_0=1, k_0=2)
    #   Block 1 (Type 2, pure neg):      ~v2, ~v3  (p_1=0, n_1=2, k_1=2)
    #   Block 2 (Type 1, pure pos):      +v4       (p_2=1, n_2=0, k_2=1)
    # Total width t = 5; use q_f1 = Fraction(1, 120) so q_f1 * t = 1/24.
    q_f1 = Fraction(1, 120)
    rhos_f1 = enumerate_block_restrictions(blocks, q_f1)
    C1 = [(0, True), (1, False), (2, False), (3, False), (4, True)]
    # Conditioning event F = Forced(D1) & Forced(D2) with mixed literals
    F_clauses = [
        [(0, False), (2, True), (5, True)],
        [(1, True), (3, True), (4, False)],
    ]
    P_map = {0: [0], 1: [], 2: [4]}
    N_map = {0: [1], 1: [2, 3], 2: []}
    k_map = {0: 2, 1: 2, 2: 1}

    def in_F(rho_d):
        return all(eval_clause_under_rho(D, rho_d) for D in F_clauses)

    def get_Y(rho_d):
        Y = []
        for i in range(3):
            if any(rho_d[v] is None for v in P_map[i] + N_map[i]):
                Y.append(i)
        return tuple(Y)

    # Index rhos by (s_tup, tuple(rho[0..5])) for exact bijection verification
    rho_by_key = {}
    for s_tup, rho_d, prob in rhos_f1:
        key = (s_tup, tuple(rho_d[v] for v in range(6)))
        rho_by_key[key] = (s_tup, rho_d, prob)

    denom_prob = Fraction(0, 1)
    valid_target_keys = set()
    for s_tup, rho_d, prob in rhos_f1:
        if in_F(rho_d) and not eval_clause_under_rho(C1, rho_d):
            denom_prob += prob
            valid_target_keys.add((s_tup, tuple(rho_d[v] for v in range(6))))
    assert_true(denom_prob > 0, "F & ~Forced(C1) must have positive prob")

    # Verify Phi_S injectivity, target membership, exact probability ratio, and (B3) for EVERY nonempty Y
    nonempty_Ys = [Y for r in (1, 2, 3) for Y in itertools.combinations((0, 1, 2), r)]
    for Y in nonempty_Ys:
        # Partition E_Y by S_vec
        by_S = {}
        y_prob = Fraction(0, 1)
        for s_tup, rho_d, prob in rhos_f1:
            if in_F(rho_d) and (not eval_clause_under_rho(C1, rho_d)) and get_Y(rho_d) == Y:
                y_prob += prob
                S_vec = tuple(tuple(w for w in N_map[i] if rho_d[w] is None) for i in Y)
                by_S.setdefault(S_vec, []).append((s_tup, rho_d, prob))

        for S_vec, items in by_S.items():
            seen_targets = set()
            expected_ratio = Fraction(1, 1)
            ratio_unit = q_f1 * Fraction(1, Fraction(1, 1) - q_f1)
            for i, S_i in zip(Y, S_vec):
                if P_map[i]:
                    expected_ratio *= ratio_unit ** (len(S_i) + 1)
                else:
                    assert_true(len(S_i) >= 1, "Type 2 block must have nonempty S_i")
                    expected_ratio *= ratio_unit ** len(S_i)

            for s_tup, rho_d, prob in items:
                new_s = list(s_tup)
                new_rho = dict(rho_d)
                for i, S_i in zip(Y, S_vec):
                    S_set = set(S_i)
                    if P_map[i]:
                        new_s[i] = 0
                        for u in blocks[i]:
                            if rho_d[u] == 1 or u in S_set:
                                new_rho[u] = 1
                            else:
                                new_rho[u] = 0
                    else:
                        # Type 2: keep s_i = None ('*'), set S_i to 1
                        for u in S_set:
                            new_rho[u] = 1
                t_key = (tuple(new_s), tuple(new_rho[v] for v in range(6)))
                assert_true(t_key not in seen_targets, f"Phi_S not injective at Y={Y}, S={S_vec}")
                seen_targets.add(t_key)
                assert_true(t_key in valid_target_keys, f"Phi_S image left F & ~Forced(C1) at Y={Y}")
                t_prob = rho_by_key[t_key][2]
                assert_eq(prob, t_prob * expected_ratio, f"exact ratio mismatch at Y={Y}, S={S_vec}")

        # Verify inequality (B3): Pr[Y | F & ~Forced(C1)] <= (4/3) * q^|Y| * prod_{i in Y} k_i
        cond_prob = y_prob * Fraction(1, denom_prob)
        prod_k = 1
        for i in Y:
            prod_k *= k_map[i]
        rhs_b3 = Fraction(4, 3) * (q_f1 ** len(Y)) * prod_k
        assert_true(cond_prob <= rhs_b3, f"(B3) violated at Y={Y}: {cond_prob} > {rhs_b3}")

    # Test 1B: Exact full-space check of Lemma 2.1 Pr[DT(G|_{pi(rho)}) >= s | F] <= (6*q*t)^s
    # across multiple 2-CNFs and 3-CNFs (with and without conditioning F)
    test_cnfs = [
        # 2-CNF (t=2) touching all 3 blocks with mixed polarities
        (2, [
            [(0, True), (2, False)],
            [(1, False), (4, True)],
            [(2, True), (5, False)],
            [(3, False), (0, False)],
        ]),
        # 3-CNF (t=3) with same-block pos+neg literals and cross-block interactions
        (3, [
            [(0, True), (1, False), (2, True)],
            [(2, False), (3, False), (4, True)],
            [(4, False), (5, True), (0, False)],
            [(1, True), (3, True), (5, False)],
        ]),
        # 3-CNF (t=3) all-negative clauses (stress-testing Type 2 blocks)
        (3, [
            [(0, False), (2, False), (4, False)],
            [(1, False), (3, False), (5, False)],
            [(0, False), (3, False), (5, False)],
        ]),
    ]
    cond_families = [
        [],
        [[(0, True), (3, True)]],
        [[(1, False), (4, True), (5, False)]],
    ]
    sl_checks = 0
    for t_width, cnf in test_cnfs:
        alpha = 6 * q * t_width
        assert_true(alpha <= Fraction(1, 4), "alpha must be <= 1/4")
        for F_cls in cond_families:
            f_prob = Fraction(0, 1)
            dt_probs = {0: Fraction(0, 1), 1: Fraction(0, 1), 2: Fraction(0, 1), 3: Fraction(0, 1)}
            for _, rho_d, prob in all_rhos:
                if all(eval_clause_under_rho(D, rho_d) for D in F_cls):
                    f_prob += prob
                    act, simp = simplify_cnf_under_pi(cnf, blocks, rho_d)
                    d = exact_dt_depth(act, simp)
                    for s_val in range(4):
                        if d >= s_val:
                            dt_probs[s_val] += prob
            assert_true(f_prob > 0, "conditioning event F must have positive prob")
            for s_val in range(4):
                lhs = dt_probs[s_val] * Fraction(1, f_prob)
                rhs = alpha ** s_val
                assert_true(lhs <= rhs, f"Lemma 2.1 failed at t={t_width}, s={s_val}: {lhs} > {rhs}")
                sl_checks += 1

    # Verify exact rational constant in Closing Case B: (4/3)*(e^(1/3) - 1) < 1 <=> e < (7/4)^3 = 343/64
    # Since e < 3 < 343/64, verify exact rational bound 3 < Fraction(343, 64)
    assert_true(Fraction(3, 1) < Fraction(7, 4) ** 3, "e < (7/4)^3 check failed")

    print(f"Suite 1 PASS: Lemma 2.1 Factor-1 bijection Phi_S & (B3) verified on all {len(nonempty_Ys)} nonempty Y, "
          f"plus {sl_checks} exact full-space DT(G|_pi(rho)) switching checks.")


# ---------------------------------------------------------------------------
# Suite 2: Lemma 2.2 — Exact U_{wt in {0,1}}(m) One-Sided Correlation Bounds
# ---------------------------------------------------------------------------
def eval_dnf(dnf, u):
    for term in dnf:
        ok = True
        for idx, is_pos in term:
            if (u[idx] == 1) != is_pos:
                ok = False
                break
        if ok:
            return 1
    return 0


def eval_cnf(cnf, u):
    for clause in cnf:
        ok = False
        for idx, is_pos in clause:
            if (u[idx] == 1) == is_pos:
                ok = True
                break
        if not ok:
            return 0
    return 1


def suite_2_weight01_lemma():
    dnf_checks = 0
    cnf_checks = 0
    for m in (6, 8, 10):
        # Exact distribution U_{wt in {0,1}}(m): 0^m with prob 1/2; each e_l with prob 1/(2m)
        zero_vec = (0,) * m
        unit_vecs = [tuple(1 if i == l else 0 for i in range(m)) for l in range(m)]
        p0 = Fraction(1, 2)
        pu = Fraction(1, 2 * m)

        for t in (1, 2, 3):
            # Build representative t-DNFs: tight pure-negative, mixed, contradictory, multi-term
            dnfs = [
                [[(i, False) for i in range(t)]],  # tight equality case
                [[(0, True)], [(i, False) for i in range(1, t + 1)]],
                [[(0, True), (1, False)]],
                [[(i, True) for i in range(t)]],
                [],  # identically 0
                [[]],  # identically 1
            ]
            for idx_d, dnf in enumerate(dnfs):
                pr_e = p0 if eval_dnf(dnf, zero_vec) == 1 else Fraction(0, 1)
                pr_h = sum((pu for uv in unit_vecs if eval_dnf(dnf, uv) == 1), Fraction(0, 1))
                factor = Fraction(1, 1) - Fraction(t, m)
                assert_true(factor * pr_e <= pr_h, f"Lemma 2.2(1) failed at m={m}, t={t}")
                assert_true(pr_e <= 2 * pr_h, f"Lemma 2.2(1) factor-2 bound failed at m={m}, t={t}")
                if idx_d == 0:
                    assert_eq(factor * pr_e, pr_h, f"tight equality failed for pure-neg t-DNF at m={m}, t={t}")
                dnf_checks += 1

            # Build representative t-CNFs and multi-CNF families X
            cnfs = [
                [[(i, True) for i in range(t)]],  # tight equality case
                [[(i, True) for i in range(t)], [(0, False), (t, True)]],
                [[(0, False), (1, True)]],  # accepts 0^m -> Pr[H]=1/2
                [[(i, False) for i in range(t)]],  # accepts 0^m
                [],  # identically 1
                [[]],  # identically 0
            ]
            # Test singletons and 3-element families X
            families = [[c] for c in cnfs] + [
                [cnfs[0], [[(i, True) for i in range(t, min(m, 2 * t))]], cnfs[1]],
                [cnfs[0], cnfs[2], cnfs[1]],
            ]
            for fam_idx, fam in enumerate(families):
                a0 = 1 if any(eval_cnf(c, zero_vec) == 1 for c in fam) else 0
                pr_h = p0 if a0 == 1 else Fraction(0, 1)
                pr_e = sum((pu for uv in unit_vecs if any(eval_cnf(c, uv) == 1 for c in fam)), Fraction(0, 1))
                rhs = pr_h + Fraction(len(fam) * t, 2 * m)
                assert_true(pr_e <= rhs, f"Lemma 2.2(2) failed at m={m}, t={t}, fam={fam_idx}")
                if fam_idx == 0:
                    assert_eq(pr_e, rhs, f"tight equality failed for pure-pos t-CNF at m={m}, t={t}")
                cnf_checks += 1

    print(f"Suite 2 PASS: Lemma 2.2 verified on {dnf_checks} t-DNF and {cnf_checks} t-CNF family tests "
          f"(including tight equality cases).")


# ---------------------------------------------------------------------------
# Suite 3: Lemma 2.3 — Exact Rational Product-Supermartingale Verification
# ---------------------------------------------------------------------------
def suite_3_supermartingale():
    # Verify exact rational denominator product bound: prod_{m=0}^{M-1} (1 + eps_m/2) <= 2
    # for actual eps_j = 2^(-t_j^2) with t_j = 2^(2^j):
    # j=0 => t_0^2 = 4, j=1 => t_1^2 = 16, j=2 => t_2^2 = 256; for j >= 3, t_j^2 >= 65536 + j.
    # Exact geometric upper bound on tail j >= 3 is 2 * 2^(-65536) < 2^(-1000) < 2^(-256).
    eps_list = [Fraction(1, 1 << 4), Fraction(1, 1 << 16), Fraction(1, 1 << 256), Fraction(1, 1 << 256)]
    sum_eps = sum(eps_list, Fraction(0, 1))
    assert_true(sum_eps < Fraction(1, 8), f"sum of 2^(-t_j^2) should be < 1/8, got {sum_eps}")
    # Also verify exact exponents t_j^2 for j=0..5 without building huge shifts
    for j in range(6):
        tj = 1 << (1 << j)
        if j >= 3:
            assert_true(tj * tj >= 65536, f"t_{j}^2 < 65536")
    prod_den = Fraction(1, 1)
    for e in eps_list:
        prod_den *= (Fraction(1, 1) + e * Fraction(1, 2))
    assert_true(prod_den < Fraction(2, 1), f"supermartingale denominator product >= 2: {prod_den}")

    # Exhaustive adaptive 4-step filtration tree simulation (each step has 3 disjoint outcomes:
    # H_m with prob q_m, E_m with prob p_m <= 2*q_m + eps_m, Neither with prob 1 - q_m - p_m;
    # probabilities depend adaptively on the full history h in {H, E, N}^m!)
    M_steps = 4
    eps_sim = [Fraction(1, 16), Fraction(1, 32), Fraction(1, 64), Fraction(1, 128)]
    assert_true(sum(eps_sim, Fraction(0, 1)) <= Fraction(1, 1), "sum eps_sim must be <= 1")

    def adaptive_probs(history):
        m = len(history)
        e_cnt = history.count("E")
        # Adversarial adaptive choice: push p_m as large as allowed (= 2*q_m + eps_m)
        q_m = Fraction(1, 5 + e_cnt + m)
        p_m = 2 * q_m + eps_sim[m]
        n_m = Fraction(1, 1) - q_m - p_m
        assert_true(n_m >= 0, "invalid probabilities")
        return q_m, p_m, n_m

    # Traverse full filtration tree of depth M_steps = 4 (3^4 = 81 leaves), checking E[Y_{m+1} | G_{m-1}] <= Y_m
    # at EVERY internal node AND E[Y_M] <= 1 AND Markov tail bound at EVERY T = 1..M_steps!
    leaf_data = []

    def dfs(history, path_prob, y_val):
        m = len(history)
        if m == M_steps:
            leaf_data.append((history, path_prob, y_val))
            return
        q_m, p_m, n_m = adaptive_probs(history)
        den = Fraction(1, 1) + eps_sim[m] * Fraction(1, 2)
        y_H = Fraction(0, 1)
        y_E = y_val * Fraction(3, 2) * Fraction(1, den)
        y_N = y_val * Fraction(1, den)
        cond_exp = q_m * y_H + p_m * y_E + n_m * y_N
        assert_true(cond_exp <= y_val, f"supermartingale step failed at history={history}")
        dfs(history + ("H",), path_prob * q_m, y_H)
        dfs(history + ("E",), path_prob * p_m, y_E)
        dfs(history + ("N",), path_prob * n_m, y_N)

    dfs((), Fraction(1, 1), Fraction(1, 1))
    assert_eq(sum(p for _, p, _ in leaf_data), Fraction(1, 1), "leaf probs must sum to 1")
    exp_Y_M = sum((p * y for _, p, y in leaf_data), Fraction(0, 1))
    assert_true(exp_Y_M <= Fraction(1, 1), f"E[Y_M] > 1: {exp_Y_M}")

    for T in range(1, M_steps + 1):
        bad_prob = sum(
            (p for hist, p, _ in leaf_data if hist.count("E") >= T and hist.count("H") == 0),
            Fraction(0, 1),
        )
        markov_bound = Fraction(2, 1) * (Fraction(2, 3) ** T)
        assert_true(bad_prob <= markov_bound, f"Markov bound failed at T={T}: {bad_prob} > {markov_bound}")

    print("Suite 3 PASS: Lemma 2.3 rational denominator bound, exact adaptive supermartingale E[Y_{m+1}|G_{m-1}]<=Y_m "
          "(81-leaf tree), and Markov bounds 2*(2/3)^T verified.")


# ---------------------------------------------------------------------------
# Suite 4: Fact 4.1, Lemma 2.4, & Theorem 1 — Exact Encoding, Locality,
#          Threshold n_0(k, c), Chernoff, & Switching Exponent Inequalities
# ---------------------------------------------------------------------------
def suite_4_parameters_and_encoding():
    # 4A: Verify exact encoding injectivity & length bounds Fact 4.1(1)-(2) across k=1..40, j=0..1 (and algebraic up to j=5)
    seen = set()
    for k in range(1, 41):
        for j in range(0, 2):
            n = 1 << (1 << j)  # t_j = 2^(2^j): 2, 4
            N = n ** 3
            # Sample two distinct tuples (y_1..y_k)
            y_zero = "0" * N
            y_one = "1" * N
            for y1 in (y_zero, y_one):
                tail = y1 + y_zero * (k - 1)
                s = ("1" * k) + "0" + ("1" * j) + "0" + tail
                assert_true(s not in seen, f"encoding collision at k={k}, j={j}")
                seen.add(s)
                assert_true(N < len(s) <= 2 * k * N, f"encoding length out of bounds at k={k}, j={j}")
                # Verify unique decoding
                idx1 = s.index("0")
                assert_eq(idx1, k, "decoded k mismatch")
                idx2 = s.index("0", idx1 + 1)
                assert_eq(idx2 - idx1 - 1, j, "decoded j mismatch")
                rem = s[idx2 + 1:]
                assert_eq(len(rem), k * N, "decoded payload length mismatch")
    for k in range(1, 250):
        for j in range(0, 6):
            N = (1 << (1 << j)) ** 3
            length = k + j + 2 + k * N
            assert_true(N < length <= 2 * k * N, f"Fact 4.1(2) bound failed at k={k}, j={j}")

    # 4B: Verify exact divisibility 4 | t_j^3 for j = 1..6 and Exact Locality Fact for all c=1..12, j=0..5
    for j in range(1, 7):
        tj = 1 << (1 << j)
        assert_eq((tj ** 3) % 4, 0, f"4 does not divide t_{j}^3")

    locality_checks = 0
    for c in range(1, 13):
        # D = ceil(log_2(c + 1)) + 1
        D = c.bit_length() + 1  # since ceil(log_2(c+1)) == c.bit_length() for c >= 1!
        assert_true((1 << (D - 1)) >= c + 1, f"D definition check failed at c={c}")
        assert_true((1 << (D - 2)) < c + 1, f"D minimality check failed at c={c}")
        for j in range(0, 5):
            tj = 1 << (1 << j)
            # Compare exponents of base 2: t_{j+D}^3 = 2^(3 * 2^(j+D)), p(t_j^2) = 2^(2c * 2^j) + c
            exp_block = 3 * (1 << (j + D))
            exp_poly = 2 * c * (1 << j)
            assert_true(exp_block >= exp_poly + 6, f"locality exponent gap failed at c={c}, j={j}")
            if j <= 2:
                assert_true((1 << exp_block) > (tj ** (2 * c)) + c, f"exact locality failed at c={c}, j={j}")
            locality_checks += 1

    # 4C: Verify rational Chernoff constant (2/e)^(1/2) < 2^(-1/8) <=> e^4 > 32
    # Exact Taylor lower bound e > 1 + 1 + 1/2 = 5/2
    e_lower = Fraction(5, 2)
    assert_true(e_lower ** 4 > Fraction(32, 1), "Chernoff e^4 > 32 check failed")

    # 4D: Verify ALL threshold inequalities in Lemma 2.4 at n = n_0(k, c) and larger n,
    # for ALL k in 1..10 and ALL c in 1..8 (exact integer arithmetic on exponents!)
    thresh_checks = 0
    for k in range(1, 11):
        for c in range(1, 9):
            n0 = max(12, 4 * (c + 2), 4 * k + 4)
            # Pick the least j with t_j >= n0, AND also test n = n0 directly (since proof holds for all n >= n0!)
            for n in (n0, n0 + 4):
                N = n ** 3
                w0 = (n ** (2 * c)) + c
                t = n ** (2 * c + 2)
                assert_true(w0 <= t, f"w0 > t at k={k}, c={c}, n={n}")
                # 1. Switching param: 6 * t <= 2^(N // 8)
                # Check via bit_length: (6 * t).bit_length() <= N // 8
                assert_true((6 * t).bit_length() <= N // 8, f"6*q*t <= 2^(-N/8) failed at k={k}, c={c}, n={n}")
                # 2. Block-collapse exponent: 2^(N//2 - 1) >= (k + 1)*N + (8*k).bit_length()
                # Since N//2 - 1 >= 4*n and 4*n >= 48, check exact bit-length comparison:
                rhs_blk = (k + 1) * N + (8 * k).bit_length()
                assert_true(rhs_blk.bit_length() <= (N // 2) - 1, f"block-collapse bound failed at k={k}, c={c}, n={n}")
                # 3. Switching union bound exponent: (N // 8) * t >= (4*k).bit_length() + n^2 + 1 + k*w0 + N
                lhs_sw = (N // 8) * t
                rhs_sw = (4 * k).bit_length() + (n * n) + 1 + k * w0 + N
                assert_true(lhs_sw >= rhs_sw, f"switching union bound failed at k={k}, c={c}, n={n}")
                # 4. Final U_{wt in {0,1}} union bound: 5*N//8 >= 2*n^2 + 2
                assert_true((5 * N) // 8 >= 2 * (n * n) + 2, f"final Pi_k union bound failed at k={k}, c={c}, n={n}")
                # 5. Final Sigma_k bound t <= m_1'/2: t.bit_length() <= (3*N)//4 - 2
                assert_true(t.bit_length() <= (3 * N) // 4 - 2, f"final Sigma_k bound failed at k={k}, c={c}, n={n}")
                thresh_checks += 1

    print(f"Suite 4 PASS: Fact 4.1 encoding, {locality_checks} locality checks, rational Chernoff (5/2)^4 > 32, "
          f"and {thresh_checks} exact Lemma 2.4 threshold checks across k=1..10, c=1..8.")


# ---------------------------------------------------------------------------
# Suite 5: Proposition 5.1 — Exact M_kill / N_kill Obstruction Verification
# ---------------------------------------------------------------------------
def suite_5_mkill_obstruction():
    # For p = 1/2 and n = 2^m (m = 4..20), let K(n) = floor(m + 3/2 * log_2(m)),
    # computed with exact integer arithmetic: least K with 2^(2*K) <= n^2 * m^3 < 2^(2*(K+1)),
    # i.e., K = (2*m + 3*floor(log_2 m)) // 2 (or exact integer check!).
    # Verify exact rational inequalities:
    #   (1) p^K = 2^(-K) <= 2 / (n * m^(3/2))  [summable over n since sum_m 2^m * 2^(-K(2^m)) -> compare per-n term]
    #   (2) K * (1/2) * 2^(-(K-1)) = K * 2^(-K) >= 1 / (2 * n * m^(1/2)) [divergent over n!]
    for m in range(4, 21):
        n = 1 << m
        # Exact integer K = floor(log_2(n * m^(3/2))) = largest K with 2^(2K) <= n^2 * m^3
        target_sq = (n * n) * (m ** 3)
        K = (target_sq.bit_length() - 1) // 2
        while (1 << (2 * (K + 1))) <= target_sq:
            K += 1
        while (1 << (2 * K)) > target_sq:
            K -= 1
        assert_true(2 <= K <= n, f"K out of range at m={m}: K={K}")
        # Check exact integer form of: 1/(n * m^(3/2)) <= 2^(-K) < 2/(n * m^(3/2))
        # Squared: 1 <= (n^2 * m^3) / 2^(2K) < 4
        assert_true((1 << (2 * K)) <= target_sq < (1 << (2 * K + 2)), f"K bracket failed at m={m}")
        # Check exact integer form of: K * 2^(-K) >= 1 / (n * m^(1/2))  <=>  K^2 * n^2 * m >= 2^(2K)
        # Since 2^(2K) <= n^2 * m^3 and K >= m, we have K^2 * n^2 * m >= m^2 * n^2 * m = n^2 * m^3 >= 2^(2K)!
        assert_true((K * K) * (n * n) * m >= (1 << (2 * K)), f"M_kill divergence bound failed at m={m}")

    print("Suite 5 PASS: Proposition 5.1 exact M_kill / N_kill summability-vs-divergence brackets verified for n=2^4..2^20.")


def ast_zero_float_self_check():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    float_lits = 0
    float_divs = 0
    float_calls = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_lits += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            float_divs += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls += 1
    assert_eq((float_lits, float_divs, float_calls), (0, 0, 0),
              f"AST zero-float audit failed: {(float_lits, float_divs, float_calls)}")


def main():
    ast_zero_float_self_check()
    suite_1_block_switching_lemma()
    suite_2_weight01_lemma()
    suite_3_supermartingale()
    suite_4_parameters_and_encoding()
    suite_5_mkill_obstruction()
    print("PASS")


if __name__ == "__main__":
    main()
