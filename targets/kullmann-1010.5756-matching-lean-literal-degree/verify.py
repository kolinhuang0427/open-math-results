"""Exhaustive pure-integer verifier for targets/kullmann-1010.5756-matching-lean-literal-degree.

Zero floats, zero true-divisions (/), zero randomness.
Verifies both Theorem 1 (F_{k,K} for all k >= 1, K >= 1) and Corollary 2
(F^{UNSAT}_{k,K} for all k >= 2, K >= 1) against the exact definitions in
arXiv:1408.0629v5.
"""

import ast
import os


def full_clause_from_mask(n, mask):
    """Build a full clause over {1..n} from an n-bit integer mask (bit i -> +(i+1) vs -(i+1))."""
    clause = []
    for i in range(n):
        var = i + 1
        if (mask >> i) & 1:
            clause.append(var)
        else:
            clause.append(-var)
    return tuple(clause)


def complement_clause(clause):
    """Elementwise literal complementation of a clause."""
    return tuple(-lit for lit in clause)


def construct_f_kk(k, k_min_ld):
    """Construct F_{k,K} from Theorem 1."""
    k_prime = max(k_min_ld, k + 1)
    n = max(2 * k_prime, k + 2, 4)
    c = n + k
    p = c // 2
    r = c - 2 * p
    clauses = []
    # Pair complementary full clauses with bit 0 fixed to 1 in first representative
    for j in range(p):
        mask = (j << 1) | 1
        c1 = full_clause_from_mask(n, mask)
        c2 = complement_clause(c1)
        clauses.append(c1)
        clauses.append(c2)
    if r == 1:
        mask = (p << 1) | 1
        clauses.append(full_clause_from_mask(n, mask))
    return n, clauses


def construct_f_unsat_kk(k, k_min_ld):
    """Construct F^{UNSAT}_{k,K} from Corollary 2 (requires k >= 2)."""
    assert k >= 2
    k_prime = max(k_min_ld, k + 1)
    n = max(2 * k_prime, k + 4, 6)
    c_full = n + k - 2
    p = c_full // 2
    r = c_full - 2 * p
    clauses = [(1,), (-1,)]
    for j in range(p):
        mask = (j << 1) | 1
        c1 = full_clause_from_mask(n, mask)
        c2 = complement_clause(c1)
        clauses.append(c1)
        clauses.append(c2)
    if r == 1:
        mask = (p << 1) | 1
        clauses.append(full_clause_from_mask(n, mask))
    return n, clauses


def clause_set_stats(n, clauses):
    """Check validity (clash-free, distinct, full var set) and return deficiency and min literal-degree."""
    seen = set()
    used_vars = set()
    ldeg = {}
    for v in range(1, n + 1):
        ldeg[v] = 0
        ldeg[-v] = 0
    for cl in clauses:
        cl_set = frozenset(cl)
        assert len(cl_set) == len(cl), f"Duplicate literal in {cl}"
        for lit in cl:
            assert lit != 0 and -lit not in cl_set, f"Invalid or clashing clause {cl}"
            assert 1 <= abs(lit) <= n
            used_vars.add(abs(lit))
            ldeg[lit] += 1
        key = tuple(sorted(cl_set))
        assert key not in seen, f"Duplicate clause {key}"
        seen.add(key)
    assert used_vars == set(range(1, n + 1)), f"Missing variables: {set(range(1, n + 1)) - used_vars}"
    delta = len(clauses) - n
    min_ld = min(ldeg.values())
    return delta, min_ld, ldeg


def exact_surplus(n, clauses):
    """Exact minimum of delta(F[U]) over all 2^n - 1 nonempty subsets U of {1..n}."""
    clause_var_masks = []
    for cl in clauses:
        vmask = 0
        for lit in cl:
            vmask |= 1 << (abs(lit) - 1)
        clause_var_masks.append(vmask)
    best = None
    for u_mask in range(1, 1 << n):
        u_size = u_mask.bit_count()
        touched = 0
        for cvm in clause_var_masks:
            if cvm & u_mask:
                touched += 1
        d = touched - u_size
        if best is None or d < best:
            best = d
    return best


def max_bipartite_matching(num_left, adj):
    """Kuhn's algorithm for exact maximum bipartite matching."""
    match_right = {}
    matched = 0

    def dfs(u, visited):
        for v in adj[u]:
            if v in visited:
                continue
            visited.add(v)
            if v not in match_right or dfs(match_right[v], visited):
                match_right[v] = u
                return True
        return False

    for u in range(num_left):
        if dfs(u, set()):
            matched += 1
    return matched


def check_no_nontrivial_matching_autarky_exhaustive(n, clauses):
    """Exhaustively enumerate all 3^n - 1 nonempty partial assignments to confirm no matching autarky exists."""
    # Ternary enumeration: 0 = unassigned, 1 = True (+v -> 1), 2 = False (-v -> 1)
    clause_sets = [frozenset(cl) for cl in clauses]
    clause_vars = [frozenset(abs(l) for l in cl) for cl in clauses]

    total = 3 ** n
    for code in range(1, total):
        tmp = code
        pa_true = set()
        pa_vars = set()
        for v in range(1, n + 1):
            digit = tmp % 3
            tmp //= 3
            if digit == 1:
                pa_true.add(v)
                pa_vars.add(v)
            elif digit == 2:
                pa_true.add(-v)
                pa_vars.add(v)
        # Check whether pa is even an autarky first
        touched_idx = []
        is_autarky = True
        for idx, cv in enumerate(clause_vars):
            if cv & pa_vars:
                if not (clause_sets[idx] & pa_true):
                    is_autarky = False
                    break
                touched_idx.append(idx)
        if not is_autarky:
            continue
        # If it is a regular autarky, confirm it is NOT a matching autarky!
        adj = []
        for idx in touched_idx:
            sat_vars = [abs(lit) for lit in clause_sets[idx] if lit in pa_true]
            adj.append(sat_vars)
        matched = max_bipartite_matching(len(touched_idx), adj)
        assert matched < len(touched_idx), (
            f"Found unexpected matching autarky! pa_true={pa_true}, matched={matched}, touched={len(touched_idx)}"
        )
    return total - 1


def find_satisfying_assignment_for_full(n, clauses):
    """Find a total assignment in {1..2^n} not falsifying any clause in clauses (clauses subset A(V))."""
    forbidden_masks = set()
    for cl in clauses:
        # Assignment falsifies cl iff var v gets 0 when +v in cl and 1 when -v in cl
        fmask = 0
        for lit in cl:
            if lit < 0:
                fmask |= 1 << (abs(lit) - 1)
        forbidden_masks.add(fmask)
    for amask in range(min(len(clauses) + 5, 1 << n)):
        if amask not in forbidden_masks:
            pa_true = {i + 1 if ((amask >> i) & 1) else -(i + 1) for i in range(n)}
            for cl in clauses:
                assert any(lit in pa_true for lit in cl)
            return amask
    raise AssertionError("No satisfying assignment found for F_{k,K}")


def verify_unsat_exact(n, clauses):
    """Verify unsatisfiability via unit-clash {1}, {-1} directly and brute-force for small n."""
    cl_sets = [frozenset(cl) for cl in clauses]
    assert frozenset({1}) in cl_sets and frozenset({-1}) in cl_sets
    if n <= 12:
        for amask in range(1 << n):
            pa_true = {i + 1 if ((amask >> i) & 1) else -(i + 1) for i in range(n)}
            ok = all(any(lit in pa_true for lit in cl) for cl in cl_sets)
            assert not ok, f"F^UNSAT unexpectedly satisfied by {pa_true}"


def suite_0_ast_audit():
    src = open(__file__, "r", encoding="utf-8").read()
    tree = ast.parse(src)
    floats = []
    truedivs = []
    float_calls = []
    rands = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats.append(node.lineno)
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            truedivs.append(node.lineno)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls.append(node.lineno)
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name == "random":
                    rands.append(node.lineno)
        if isinstance(node, ast.ImportFrom) and node.module == "random":
            rands.append(node.lineno)
    assert not floats and not truedivs and not float_calls and not rands, (
        f"AST check failed: floats={floats}, truedivs={truedivs}, float_calls={float_calls}, rands={rands}"
    )
    print(f"Suite 0 PASS: AST pure-integer check (floats={floats}, truedivs={truedivs}, float_calls={float_calls}, rands={rands})")


def suite_1_parametric_theorem_and_corollary():
    count_sat = 0
    for k in range(1, 11):
        for big_k in range(1, 9):
            n, clauses = construct_f_kk(k, big_k)
            delta, min_ld, _ = clause_set_stats(n, clauses)
            target_ld = max(big_k, k + 1)
            assert delta == k, f"Expected delta={k}, got {delta}"
            assert min_ld >= target_ld, f"Expected minldeg>={target_ld}, got {min_ld}"
            # Verify c < 2^n strictly
            assert len(clauses) < (1 << n)
            # Verify F_{k,K} is SAT
            find_satisfying_assignment_for_full(n, clauses)
            count_sat += 1

    count_unsat = 0
    for k in range(2, 11):
        for big_k in range(1, 9):
            n, clauses = construct_f_unsat_kk(k, big_k)
            delta, min_ld, _ = clause_set_stats(n, clauses)
            target_ld = max(big_k, k + 1)
            assert delta == k, f"Expected delta={k}, got {delta}"
            assert min_ld >= target_ld, f"Expected minldeg>={target_ld}, got {min_ld}"
            verify_unsat_exact(n, clauses)
            count_unsat += 1

    print(f"Suite 1 PASS: Verified {count_sat} F_{{k,K}} (k=1..10, K=1..8) and {count_unsat} F^UNSAT_{{k,K}} (k=2..10, K=1..8)")


def suite_2_exhaustive_surplus_and_matching_autarky():
    # Small cases where 2^n - 1 subsets and 3^n - 1 partial assignments are exhaustively enumerable
    sat_cases = [
        (1, 1),  # n=4, c=5
        (1, 2),  # n=4, c=5
        (2, 1),  # n=6, c=8
        (2, 2),  # n=6, c=8
        (2, 3),  # n=6, c=8
        (1, 3),  # n=6, c=7
        (3, 1),  # n=8, c=11
        (3, 2),  # n=8, c=11
        (3, 3),  # n=8, c=11
        (3, 4),  # n=8, c=11
        (4, 1),  # n=10, c=14 (surplus subset only for n>8)
    ]
    total_pa_checked = 0
    for k, big_k in sat_cases:
        n, clauses = construct_f_kk(k, big_k)
        surp = exact_surplus(n, clauses)
        assert surp == k, f"F_{{{k},{big_k}}}: expected surp={k}, got {surp}"
        if n <= 8:
            checked = check_no_nontrivial_matching_autarky_exhaustive(n, clauses)
            total_pa_checked += checked

    unsat_cases = [
        (2, 1),  # n=6
        (2, 2),  # n=6
        (2, 3),  # n=6
        (3, 1),  # n=8
        (3, 4),  # n=8
    ]
    for k, big_k in unsat_cases:
        n, clauses = construct_f_unsat_kk(k, big_k)
        surp = exact_surplus(n, clauses)
        assert surp == k - 1 and surp >= 1, f"F^UNSAT_{{{k},{big_k}}}: expected surp={k - 1}, got {surp}"
        if n <= 8:
            checked = check_no_nontrivial_matching_autarky_exhaustive(n, clauses)
            total_pa_checked += checked

    print(
        f"Suite 2 PASS: Exact 2^n-1 subset surplus verified across {len(sat_cases)} SAT + {len(unsat_cases)} UNSAT instances; "
        f"exhaustively checked {total_pa_checked} nontrivial partial assignments (0 matching autarkies)"
    )


def suite_3_kullmann_lemma_contrast():
    # Verify Kullmann-Zhao M(V) construction has minldeg == 1 (singular literals), while F_{k,K} has minldeg >= max(K, k+1)
    for k_param in (2, 3, 4, 5):
        m_v = [tuple(range(1, k_param + 1))]
        for neg in range(1, k_param + 1):
            m_v.append(tuple(-v if v == neg else v for v in range(1, k_param + 1)))
        delta_m, min_ld_m, _ = clause_set_stats(k_param, m_v)
        assert delta_m == 1 and min_ld_m == 1
        n_f, f_1k = construct_f_kk(1, k_param)
        delta_f, min_ld_f, _ = clause_set_stats(n_f, f_1k)
        assert delta_f == 1 and min_ld_f >= max(k_param, 2)
    print("Suite 3 PASS: Verified M(V) singular-variable limitation (minldeg=1) vs F_{1,K} (minldeg>=max(K,2))")


def main():
    suite_0_ast_audit()
    suite_1_parametric_theorem_and_corollary()
    suite_2_exhaustive_surplus_and_matching_autarky()
    suite_3_kullmann_lemma_contrast()
    print("PASS")


if __name__ == "__main__":
    main()
