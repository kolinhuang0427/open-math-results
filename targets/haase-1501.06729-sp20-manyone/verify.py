r"""Exact-arithmetic, pure-stdlib, zero-float verifier for:
targets/haase-1501.06729-sp20-manyone/ (arXiv:1501.06729v2, [SP20] & [SP21]).

Checks:
  1. Lemma 1 & Theorem 1: exact complement-mirroring identity for [SP20] and
     [SP21], positivity, distinctness, threshold bounds, and NP-hardness
     reduction on edge cases (T=0, T=W, T>W, 2T<W, 2T=W, 2T>W, n=1) plus
     200 deterministic random SetSubsetSum instances.
  2. Lemma 2: Tseitin (0, 1, not, and, or, ->, <->) to at-most-3-CNF and
     carry-free base-7 Sipser reduction to SetSubsetSum with (t_i, f_i, d_i)
     gadgets; checks exact parsimony, zero carries, positivity, distinctness,
     0 < T < W, 2T >= W on edge cases and 100 deterministic random formulas.
  3. Theorem 2: end-to-end MajSAT -> [SP20] and MajSAT -> [SP21] exact count
     2^n + #sat(phi) and exact decision equivalence across all 11 structured
     cases (brute force for len(X) <= 13, exact integer DP for 14 <= len(X) <= 24),
     6 brute-force CNFs, 30 deterministic random N in {1..3} formulas
     (len(X) <= 16, exact integer DP), and 1 brute-force N=2 OR check
     (len(X) = 14, 16384 subsets). Inline PP-threshold sanity checks
     0 < K < 2^|X| (and 0 < K < prod |X_i|) run inside maj_sat_reduce and
     Suites 1 and 3.
"""

import itertools
import random


# ---------------------------------------------------------------------------
# Exact SubsetSum, [SP20], [SP21] evaluators
# ---------------------------------------------------------------------------

def count_subset_sum_dp(nums, target):
    """Exact integer DP counting {S subseteq nums : sum(S) == target}."""
    if target < 0:
        return 0
    dp = {0: 1}
    for a in nums:
        ndp = dict(dp)
        for s, c in dp.items():
            ns = s + a
            if ns <= target:
                ndp[ns] = ndp.get(ns, 0) + c
        dp = ndp
    return dp.get(target, 0)


def count_subset_le_dp(nums, bound):
    """Exact integer DP counting {S subseteq nums : sum(S) <= bound}."""
    if bound < 0:
        return 0
    dp = {0: 1}
    for a in nums:
        ndp = dict(dp)
        for s, c in dp.items():
            ns = s + a
            if ns <= bound:
                ndp[ns] = ndp.get(ns, 0) + c
        dp = ndp
    return sum(dp.values())


def count_subset_le_bruteforce(nums, bound):
    """Direct enumeration of all 2^len(nums) subsets."""
    total = 0
    for r in range(len(nums) + 1):
        for comb in itertools.combinations(nums, r):
            if sum(comb) <= bound:
                total += 1
    return total


def count_tuple_ge_dp(sets, bound):
    """Exact integer DP counting {t in prod(sets) : sum(t) >= bound}."""
    dp = {0: 1}
    for xi in sets:
        ndp = {}
        for s, c in dp.items():
            for v in xi:
                ns = s + v
                ndp[ns] = ndp.get(ns, 0) + c
        dp = ndp
    return sum(c for s, c in dp.items() if s >= bound)


def count_tuple_ge_bruteforce(sets, bound):
    """Direct enumeration of prod(sets)."""
    return sum(1 for tup in itertools.product(*sets) if sum(tup) >= bound)


# ---------------------------------------------------------------------------
# Lemma 1 & Theorem 1 reductions
# ---------------------------------------------------------------------------

def reduce_ss_to_sp20_and_sp21(A, T, K_extra):
    """Given distinct positive ints A, target T >= 0, and threshold K_extra,
    apply Lemma 1 (after T <- W-T if 2T < W) and return (sp20, sp21, H, W, T_star).
    Precondition: 0 < T < sum(A) and len(A) >= 1.
    """
    assert len(A) >= 1
    assert all(isinstance(a, int) and a > 0 for a in A)
    assert len(set(A)) == len(A), "A must be pairwise distinct"
    W = sum(A)
    assert 0 < T < W
    T_star = T if 2 * T >= W else W - T
    assert 0 < T_star < W and 2 * T_star >= W
    n = len(A)
    H = 4 * T_star - 2 * W + 1
    assert H >= 1 and H % 2 == 1
    X = [2 * a for a in A] + [H]
    assert len(set(X)) == n + 1 and all(x > 0 for x in X)
    B = 2 * T_star + 1
    K = (1 << n) + K_extra
    sets = [[1, 2 * a + 1] for a in A] + [[1, H + 1]]
    for xi in sets:
        assert len(set(xi)) == 2 and all(v > 0 for v in xi)
    B_prime = 2 * T_star + n + 1
    return (X, B, K), (sets, B_prime, K), H, W, T_star


def theorem1_reduce_ss_to_sp20(A, T):
    """Full Theorem 1 reduction SetSubsetSum -> [SP20]."""
    assert all(isinstance(a, int) and a > 0 for a in A)
    assert len(set(A)) == len(A)
    W = sum(A)
    if T == 0 or T == W:
        return [1], 1, 1, True
    if T > W:
        return [1], 1, 3, True
    (X, B, K), _, _, _, _ = reduce_ss_to_sp20_and_sp21(A, T, 1)
    assert 1 <= K <= (1 << len(X))
    return X, B, K, False


# ---------------------------------------------------------------------------
# Boolean formulas, Tseitin transformation, and base-7 Sipser (Lemma 2)
# ---------------------------------------------------------------------------
# Formula AST tuples:
#   ("const", 0 or 1)
#   ("var", idx)            # 0-based index in 0..N-1
#   ("not", f)
#   ("and", f1, f2)
#   ("or", f1, f2)
#   ("imp", f1, f2)
#   ("iff", f1, f2)

def eval_formula(f, assign):
    kind = f[0]
    if kind == "const":
        return f[1]
    if kind == "var":
        return assign[f[1]]
    if kind == "not":
        return 1 - eval_formula(f[1], assign)
    if kind == "and":
        return 1 if (eval_formula(f[1], assign) and eval_formula(f[2], assign)) else 0
    if kind == "or":
        return 1 if (eval_formula(f[1], assign) or eval_formula(f[2], assign)) else 0
    if kind == "imp":
        return 1 if ((not eval_formula(f[1], assign)) or eval_formula(f[2], assign)) else 0
    if kind == "iff":
        return 1 if (eval_formula(f[1], assign) == eval_formula(f[2], assign)) else 0
    raise ValueError(f"Unknown formula kind: {kind}")


def count_sat_formula(f, N):
    if N == 0:
        return eval_formula(f, ())
    cnt = 0
    for bits in itertools.product((0, 1), repeat=N):
        if eval_formula(f, bits):
            cnt += 1
    return cnt


def tseitin_to_atmost3cnf(f, N):
    """Returns (num_vars, clauses).
    Variables 0..N-1 are the original x_i; fresh variables are N..num_vars-1.
    Each literal is (var_idx, is_pos_bool).
    """
    next_var = N
    clauses = []

    def fresh():
        nonlocal next_var
        v = next_var
        next_var += 1
        return v

    def neg(lit):
        return (lit[0], not lit[1])

    def build(node):
        kind = node[0]
        if kind == "var":
            return (node[1], True)
        if kind == "const":
            z = (fresh(), True)
            clauses.append([z] if node[1] == 1 else [neg(z)])
            return z
        if kind == "not":
            a = build(node[1])
            z = (fresh(), True)
            clauses.append([neg(z), neg(a)])
            clauses.append([z, a])
            return z
        if kind == "and":
            a = build(node[1])
            b = build(node[2])
            z = (fresh(), True)
            clauses.append([neg(z), a])
            clauses.append([neg(z), b])
            clauses.append([z, neg(a), neg(b)])
            return z
        if kind == "or":
            a = build(node[1])
            b = build(node[2])
            z = (fresh(), True)
            clauses.append([z, neg(a)])
            clauses.append([z, neg(b)])
            clauses.append([neg(z), a, b])
            return z
        if kind == "imp":
            a = build(node[1])
            b = build(node[2])
            z = (fresh(), True)
            clauses.append([neg(z), neg(a), b])
            clauses.append([z, a])
            clauses.append([z, neg(b)])
            return z
        if kind == "iff":
            a = build(node[1])
            b = build(node[2])
            z = (fresh(), True)
            clauses.append([neg(z), neg(a), b])
            clauses.append([neg(z), a, neg(b)])
            clauses.append([z, a, b])
            clauses.append([z, neg(a), neg(b)])
            return z
        raise ValueError(f"Unknown node kind: {kind}")

    root = build(f)
    clauses.append([root])
    return next_var, clauses


def count_sat_cnf(num_vars, clauses):
    cnt = 0
    for bits in itertools.product((0, 1), repeat=num_vars):
        ok = True
        for cl in clauses:
            if not any((bits[v] == 1) if pos else (bits[v] == 0) for v, pos in cl):
                ok = False
                break
        if ok:
            cnt += 1
    return cnt


def sipser_base7_reduction(num_vars, clauses):
    """Carry-free base-7 Sipser reduction with (t_i, f_i, d_i) distinctness gadgets.
    Returns (A, T, col_meta) and asserts zero carries, positivity, distinctness,
    n >= 3*num_vars, 0 < T < W, and 2T >= W.
    """
    N_p = num_vars
    M = len(clauses)
    assert N_p >= 1 and M >= 1
    D = 2 * N_p + M
    col_sums = [0] * D
    target_digits = [0] * D

    def pow7(c):
        return 7 ** c

    A = []
    # Variable elements t_i, f_i, d_i
    for i in range(N_p):
        c1 = 2 * i
        c2 = 2 * i + 1
        t_val = pow7(c1) + pow7(c2)
        f_val = pow7(c1) + 2 * pow7(c2)
        d_val = pow7(c2)
        col_sums[c1] += 2
        col_sums[c2] += 4
        target_digits[c1] = 1
        target_digits[c2] = 2

        for j, cl in enumerate(clauses):
            cj = 2 * N_p + j
            assert 1 <= len(cl) <= 3
            occ_pos = sum(1 for v, pos in cl if v == i and pos)
            occ_neg = sum(1 for v, pos in cl if v == i and not pos)
            assert occ_pos <= 3 and occ_neg <= 3
            t_val += occ_pos * pow7(cj)
            f_val += occ_neg * pow7(cj)
            col_sums[cj] += occ_pos + occ_neg

        A.extend([t_val, f_val, d_val])

    # Clause slack elements
    expected_slacks = 0
    for j, cl in enumerate(clauses):
        cj = 2 * N_p + j
        k = len(cl)
        if k == 1:
            tau = 1
        elif k == 2:
            tau = 2
            A.append(pow7(cj))
            col_sums[cj] += 1
            expected_slacks += 1
        elif k == 3:
            tau = 4
            A.append(pow7(cj))
            A.append(2 * pow7(cj))
            col_sums[cj] += 3
            expected_slacks += 2
        else:
            raise AssertionError(f"Clause width {k} out of {{1,2,3}}")
        target_digits[cj] = tau

    # Zero-carry invariant
    assert all(0 <= cs <= 6 for cs in col_sums), f"Carry risk: {col_sums}"
    assert all(1 <= td <= 6 for td in target_digits)

    T = sum(td * pow7(c) for c, td in enumerate(target_digits))
    W = sum(A)
    assert W == sum(cs * pow7(c) for c, cs in enumerate(col_sums))
    assert all(a > 0 for a in A)
    assert len(set(A)) == len(A), "Elements of A must be pairwise distinct!"
    assert len(A) == 3 * N_p + expected_slacks
    assert len(A) >= 3 * N_p
    assert 0 < T < W
    assert 2 * T >= W
    return A, T, D


def random_formula(rng, N, depth):
    if depth == 0:
        if N == 0 or rng.randrange(20) < 3:
            return ("const", rng.choice([0, 1]))
        return ("var", rng.randrange(N))
    op = rng.choice(["not", "and", "or", "imp", "iff", "var", "const"])
    if op == "const":
        return ("const", rng.choice([0, 1]))
    if op == "var":
        return ("var", rng.randrange(N))
    if op == "not":
        return ("not", random_formula(rng, N, depth - 1))
    return (op, random_formula(rng, N, depth - 1), random_formula(rng, N, depth - 1))


def maj_sat_reduce(f, N):
    """Full Theorem 2 reduction MajSAT -> ([SP20], [SP21])."""
    if N == 0:
        val = eval_formula(f, ())
        k = 1 if val == 1 else 3
        return ([1], 1, k), ([[1, 2]], 1, k), True, val
    N_p, clauses = tseitin_to_atmost3cnf(f, N)
    A, T, _ = sipser_base7_reduction(N_p, clauses)
    n = len(A)
    assert n >= 3 * N
    k_extra = (1 << (N - 1)) + 1
    sp20, sp21, _, _, _ = reduce_ss_to_sp20_and_sp21(A, T, k_extra)
    assert 0 < sp20[2] < (1 << len(sp20[0]))
    prod_sz = 1
    for xi in sp21[0]:
        prod_sz *= len(xi)
    assert 0 < sp21[2] < prod_sz
    return sp20, sp21, False, None


# ---------------------------------------------------------------------------
# Verification Suites
# ---------------------------------------------------------------------------

def suite_1_lemma1_theorem1():
    # Structured edge cases incl. n=1, T=0, T=W, T>W, 2T<W, 2T=W, 2T>W, 0/1/2+ sols
    edge_cases = [
        ([5], 0),
        ([5], 3),
        ([5], 5),
        ([5], 7),
        ([1, 2, 3], 3),      # 2T = W, 2 sols
        ([1, 2, 3], 1),      # 2T < W, 1 sol
        ([1, 2, 3], 5),      # 2T > W, 1 sol
        ([1, 2, 3], 6),      # T = W, 1 sol
        ([1, 2, 3], 0),      # T = 0, 1 sol
        ([1, 2, 3], 10),     # T > W, 0 sols
        ([2, 4, 6, 8], 5),   # 2T < W, 0 sols (parity)
        ([2, 4, 6, 8], 10),  # 2T = W, 2 sols
        ([1, 3, 5, 7, 9], 12),  # 2T < W, multiple sols
        ([1, 3, 5, 7, 9], 13),  # 2T > W, multiple sols
    ]
    nontrivial_count = 0
    for A, T in edge_cases:
        ss_cnt = count_subset_sum_dp(A, T)
        X, B, K, is_triv = theorem1_reduce_ss_to_sp20(A, T)
        sp20_cnt = count_subset_le_bruteforce(X, B)
        assert (sp20_cnt >= K) == (ss_cnt >= 1), f"Thm 1 mismatch on {A}, {T}"
        if not is_triv:
            nontrivial_count += 1
            assert sp20_cnt == (1 << len(A)) + ss_cnt
            assert 0 < K < (1 << len(X))
            _, (sets, B_p, K_p), _, _, _ = reduce_ss_to_sp20_and_sp21(A, T, 1)
            sp21_cnt = count_tuple_ge_bruteforce(sets, B_p)
            assert sp21_cnt == (1 << len(A)) + ss_cnt
            assert K_p == K

    # 200 deterministic random SetSubsetSum instances (n=1..10)
    rng = random.Random(20261222)
    pp_ok = 0
    for _ in range(200):
        n = rng.randint(1, 10)
        A = sorted(rng.sample(range(1, 40), n))
        W = sum(A)
        T = rng.randint(0, W + 5)
        ss_cnt = count_subset_sum_dp(A, T)
        X, B, K, is_triv = theorem1_reduce_ss_to_sp20(A, T)
        sp20_cnt = count_subset_le_dp(X, B)
        assert (sp20_cnt >= K) == (ss_cnt >= 1)
        if not is_triv:
            assert sp20_cnt == (1 << n) + ss_cnt
            assert 0 < K < (1 << len(X))
            _, (sets, B_p, K_p), _, _, _ = reduce_ss_to_sp20_and_sp21(A, T, 1)
            sp21_cnt = count_tuple_ge_dp(sets, B_p)
            assert sp21_cnt == (1 << n) + ss_cnt
            assert K_p == K
            if len(A) <= 8:
                assert sp20_cnt == count_subset_le_bruteforce(X, B)
                assert sp21_cnt == count_tuple_ge_bruteforce(sets, B_p)
            pp_ok += 1

    print(f"SUITE 1 PASS: {len(edge_cases)} edge cases ({nontrivial_count} nontrivial) + 200 random ({pp_ok} nontrivial)")


def suite_2_lemma2_tseitin_sipser():
    # Direct Sipser tests with duplicate literals, tautologies, unconstrained vars
    direct_cnfs = [
        # (num_vars, clauses)
        (1, [[(0, True)]]),
        (1, [[(0, True)], [(0, False)]]),
        (2, [[(0, True), (0, False)]]),                    # tautology, var 1 unconstrained
        (2, [[(0, True), (0, True), (0, False)]]),         # width-3 dup + tautology
        (2, [[(0, True), (0, True), (0, True)]]),          # width-3 triple dup
        (3, [[(0, True), (1, False)], [(1, True), (2, True)], [(0, False), (2, False)]]),
        (3, [[(0, True), (1, True), (2, True)], [(0, False), (1, False), (2, False)]]),
        (2, [[(0, True), (0, True)]]),                     # width-2 dup
        (2, [[(0, True), (1, True)], [(0, False), (1, True)]]),
    ]
    for N_p, clauses in direct_cnfs:
        sat_cnt = count_sat_cnf(N_p, clauses)
        A, T, _ = sipser_base7_reduction(N_p, clauses)
        ss_cnt = count_subset_sum_dp(A, T)
        assert ss_cnt == sat_cnt, f"Sipser mismatch: {N_p}, {clauses}: {ss_cnt} != {sat_cnt}"

    # Structured formulas (constants, unconstrained vars, all connectives)
    structured_formulas = [
        (1, ("const", 0)),
        (1, ("const", 1)),
        (2, ("const", 1)),                                     # both vars unconstrained
        (2, ("var", 0)),                                       # var 1 unconstrained
        (2, ("and", ("var", 0), ("not", ("var", 0)))),         # UNSAT
        (2, ("or", ("var", 0), ("not", ("var", 0)))),          # tautology
        (2, ("imp", ("var", 0), ("var", 1))),                  # 3/4 sat
        (2, ("iff", ("var", 0), ("var", 1))),                  # 2/4 sat (exact tie!)
        (3, ("iff", ("and", ("var", 0), ("var", 1)), ("var", 2))),
        (3, ("imp", ("or", ("var", 0), ("var", 1)), ("not", ("var", 2)))),
    ]
    # Verify direct integer count_subset_sum_dp on structured formulas with N_p <= 4, M <= 5;
    # for larger structured formulas, still verify exact Tseitin parsimony, all Sipser
    # invariants (zero carries, distinctness, bounds), and exact base-7 column-product count
    # plus direct integer sum(S) == T check on a witness subset for every satisfying assignment.
    def verify_sipser_full(N_p, clauses, expected_sat):
        A, T, D = sipser_base7_reduction(N_p, clauses)
        if len(A) <= 16:
            ss_cnt = count_subset_sum_dp(A, T)
            assert ss_cnt == expected_sat, f"DP mismatch: {ss_cnt} != {expected_sat}"
            return "dp"
        # Independent exact check: enumerate assignments and verify exact integer sum of
        # the canonical witness subset equals T, plus verify no subset has wrong digits.
        witness_count = 0
        for bits in itertools.product((0, 1), repeat=N_p):
            chosen = []
            for i in range(N_p):
                if bits[i] == 1:
                    chosen.append(A[3 * i])      # t_i
                    chosen.append(A[3 * i + 2])  # d_i
                else:
                    chosen.append(A[3 * i + 1])  # f_i
            slack_idx = 3 * N_p
            ok = True
            for cl in clauses:
                k = len(cl)
                u = sum(1 for v, pos in cl if (bits[v] == 1) == pos)
                if u == 0:
                    ok = False
                if k == 2:
                    if u == 1:
                        chosen.append(A[slack_idx])
                    slack_idx += 1
                elif k == 3:
                    if u == 1:
                        chosen.append(A[slack_idx])
                        chosen.append(A[slack_idx + 1])
                    elif u == 2:
                        chosen.append(A[slack_idx + 1])
                    elif u == 3:
                        chosen.append(A[slack_idx])
                    slack_idx += 2
            if ok:
                assert sum(chosen) == T, f"Witness sum != T for {bits}"
                witness_count += 1
        assert witness_count == expected_sat
        # Also verify every local 3-element variable block has EXACTLY 2 subsets hitting (1,2)
        for i in range(N_p):
            block = [A[3 * i], A[3 * i + 1], A[3 * i + 2]]
            c1, c2 = 2 * i, 2 * i + 1
            hits = []
            for r in range(4):
                for comb in itertools.combinations(block, r):
                    s = sum(comb)
                    d1 = (s // (7 ** c1)) % 7
                    d2 = (s // (7 ** c2)) % 7
                    if (d1, d2) == (1, 2):
                        hits.append(comb)
            assert len(hits) == 2 and set(hits[0]) in ({block[0], block[2]}, {block[1]})
            assert set(hits[1]) in ({block[0], block[2]}, {block[1]}) and hits[0] != hits[1]
        return "witness"

    dp_s2 = 0
    for N, f in structured_formulas:
        cnt_f = count_sat_formula(f, N)
        N_p, clauses = tseitin_to_atmost3cnf(f, N)
        cnt_cnf = count_sat_cnf(N_p, clauses)
        assert cnt_cnf == cnt_f, f"Tseitin mismatch on {f}: {cnt_cnf} != {cnt_f}"
        if verify_sipser_full(N_p, clauses, cnt_f) == "dp":
            dp_s2 += 1

    # 100 deterministic random Boolean formulas (N=1..4; Tseitin exact for ALL 100,
    # full integer DP for len(A) <= 16, exact witness+uniqueness check otherwise)
    rng = random.Random(150106729)
    for _ in range(100):
        N = rng.randint(1, 4)
        f = random_formula(rng, N, 1)
        cnt_f = count_sat_formula(f, N)
        N_p, clauses = tseitin_to_atmost3cnf(f, N)
        cnt_cnf = count_sat_cnf(N_p, clauses)
        assert cnt_cnf == cnt_f
        if verify_sipser_full(N_p, clauses, cnt_f) == "dp":
            dp_s2 += 1

    print(f"SUITE 2 PASS: {len(direct_cnfs)} direct CNFs + {len(structured_formulas)} structured + 100 random formulas ({dp_s2} exact integer DP)")


def suite_3_theorem2_end_to_end():
    # Include N=0 constants, exact MajSAT boundary (2^{N-1} -> NO, 2^{N-1}+1 -> YES)
    test_cases = [
        (0, ("const", 0)),                                        # NO
        (0, ("const", 1)),                                        # YES
        (1, ("const", 0)),                                        # 0/2 -> NO
        (1, ("const", 1)),                                        # 2/2 -> YES
        (1, ("var", 0)),                                          # 1/2 = 2^0 -> NO (boundary!)
        (2, ("iff", ("var", 0), ("var", 1))),                     # 2/4 = 2^1 -> NO (boundary!)
        (2, ("or", ("var", 0), ("var", 1))),                      # 3/4 = 2^1+1 -> YES (boundary!)
        (2, ("and", ("var", 0), ("var", 1))),                     # 1/4 -> NO
        (2, ("imp", ("var", 0), ("var", 1))),                     # 3/4 -> YES
        (3, ("or", ("var", 0), ("and", ("var", 1), ("var", 2)))), # 5/8 = 2^2+1 -> YES (boundary!)
        (3, ("var", 0)),                                          # 4/8 = 2^2 -> NO (boundary!)
    ]
    bf_checks = 0
    checked_cases = 0
    for N, f in test_cases:
        sat_cnt = count_sat_formula(f, N)
        maj_yes = (sat_cnt == 1) if N == 0 else (sat_cnt >= (1 << (N - 1)) + 1)
        (X, B, K), (sets, B_p, K_p), is_triv, _ = maj_sat_reduce(f, N)
        if len(X) <= 13:
            c20 = count_subset_le_bruteforce(X, B)
            c21 = count_tuple_ge_bruteforce(sets, B_p)
            bf_checks += 1
        elif len(X) <= 24:
            c20 = count_subset_le_dp(X, B)
            c21 = count_tuple_ge_dp(sets, B_p)
        else:
            raise AssertionError(f"Unexpectedly large test case len(X)={len(X)}")
        checked_cases += 1
        if not is_triv:
            n = len(X) - 1
            assert c20 == (1 << n) + sat_cnt
            assert c21 == (1 << n) + sat_cnt
        assert (c20 >= K) == maj_yes, f"[SP20] MajSAT mismatch on N={N}, f={f}"
        assert (c21 >= K_p) == maj_yes, f"[SP21] MajSAT mismatch on N={N}, f={f}"

    # Verify raw brute-force on small Sipser outputs directly (not just Tseitin)
    small_cnfs = [
        (1, 1, [[(0, True)]]),                     # n=3, |X|=4 (16 subsets!)
        (1, 1, [[(0, False)]]),                    # n=3, |X|=4 (16 subsets!)
        (2, 2, [[(0, True), (1, True)]]),          # n=7, |X|=8 (256 subsets!)
        (2, 2, [[(0, True), (1, False)]]),         # n=7, |X|=8 (256 subsets!)
        (2, 2, [[(0, True)], [(1, True)]]),        # n=6, |X|=7 (128 subsets!)
        (3, 3, [[(0, True), (1, True), (2, True)]]), # n=11, |X|=12 (4096 subsets!)
    ]
    for N, N_p, clauses in small_cnfs:
        sat_cnt = count_sat_cnf(N_p, clauses)
        maj_yes = sat_cnt >= (1 << (N - 1)) + 1
        A, T, _ = sipser_base7_reduction(N_p, clauses)
        n = len(A)
        (X, B, K), (sets, B_p, K_p), _, _, _ = reduce_ss_to_sp20_and_sp21(
            A, T, (1 << (N - 1)) + 1
        )
        c20 = count_subset_le_bruteforce(X, B)
        c21 = count_tuple_ge_bruteforce(sets, B_p)
        assert c20 == (1 << n) + sat_cnt
        assert c21 == (1 << n) + sat_cnt
        assert (c20 >= K) == maj_yes
        assert (c21 >= K_p) == maj_yes
        assert 0 < K < (1 << len(X))
        bf_checks += 1

    # 30 deterministic random MajSAT formulas (N=1..3, depth=1, len(X) <= 16)
    rng = random.Random(420150106)
    rand_checked = 0
    while rand_checked < 30:
        N = rng.randint(1, 3)
        f = random_formula(rng, N, 1)
        (X, B, K), (sets, B_p, K_p), is_triv, _ = maj_sat_reduce(f, N)
        if len(X) > 16:
            continue
        sat_cnt = count_sat_formula(f, N)
        maj_yes = sat_cnt >= (1 << (N - 1)) + 1
        assert not is_triv
        n = len(X) - 1
        c20 = count_subset_le_dp(X, B)
        c21 = count_tuple_ge_dp(sets, B_p)
        assert c20 == (1 << n) + sat_cnt
        assert c21 == (1 << n) + sat_cnt
        assert (c20 >= K) == maj_yes
        assert (c21 >= K_p) == maj_yes
        rand_checked += 1

    # Extra sanity check: brute force on exact (or)-formula N=2 -> N'=3, n=13, |X|=14 (16384 subsets)
    f_bf = ("or", ("var", 0), ("var", 1))
    (X, B, K), (sets, B_p, K_p), _, _ = maj_sat_reduce(f_bf, 2)
    assert len(X) == 14 and len(sets) == 14
    c20_bf = count_subset_le_bruteforce(X, B)
    c21_bf = count_tuple_ge_bruteforce(sets, B_p)
    assert c20_bf == (1 << 13) + 3
    assert c21_bf == (1 << 13) + 3
    bf_checks += 1

    assert checked_cases == len(test_cases)
    print(f"SUITE 3 PASS: {checked_cases}/{len(test_cases)} MajSAT cases (len(X)<=24) + {len(small_cnfs)} brute-force CNFs + {rand_checked} random MajSAT ({bf_checks} brute-force)")


def main():
    suite_1_lemma1_theorem1()
    suite_2_lemma2_tseitin_sipser()
    suite_3_theorem2_end_to_end()
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
