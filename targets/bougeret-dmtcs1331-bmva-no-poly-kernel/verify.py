"""Independent pure-integer verification for:
  Bougeret, Duvillie, Giroudeau, Watrigant (DMTCS 19:4, 2017, #3),
  Section 5 / Section 2 open question:
  Does BMVA admit a polynomial kernel parameterized by k only? -> NO
  (unless NP subseteq coNP/poly).

All computations use exact integers, tuples, and sets (no floats, no division,
no modulo, no exponentiation). Native BMVA evaluation is performed directly on
{0, 1}^p binary tuples using componentwise bitwise AND.
"""

import ast
import itertools


def ast_self_audit(path):
    """Verify this script contains only pure-integer AST constructs."""
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)

    banned_imports = {"math", "cmath", "decimal", "fractions", "numpy", "scipy"}
    banned_ops = (ast.Div, ast.FloorDiv, ast.Mod, ast.Pow)
    banned_names = {
        "float",
        "complex",
        "pow",
        "round",
        "eval",
        "exec",
        "compile",
        "__import__",
    }

    hits = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root in banned_imports:
                    hits.append(f"Banned import: {alias.name}")
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                root = node.module.split(".")[0]
                if root in banned_imports:
                    hits.append(f"Banned from-import: {node.module}")
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ in {"float", "complex"}:
                hits.append(f"Banned constant: {node.value!r}")
        elif isinstance(node, banned_ops):
            hits.append(f"Banned op: {type(node).__name__}")
        elif isinstance(node, ast.Name):
            if node.id in banned_names:
                hits.append(f"Banned name: {node.id}")
    assert not hits, f"AST self-audit failed: {hits}"


# ---------------------------------------------------------------------------
# Explicit Derangement Matching (Lemma 1)
# ---------------------------------------------------------------------------

def derangement_matching(set_a, set_b):
    """Constructive bijection pi: A -> B with pi(a) != a for all a in A,
    given |A| == |B| >= 2.
    """
    a_list = sorted(set_a)
    b_list = sorted(set_b)
    q = len(a_list)
    assert q == len(b_list) and q >= 2

    common = sorted(set(a_list) & set(b_list))
    a_only = sorted(set(a_list) - set(b_list))
    b_only = sorted(set(b_list) - set(a_list))
    assert len(a_only) == len(b_only)

    pi = {}
    r = len(common)
    if r == 0:
        for a, b in zip(a_list, b_list):
            pi[a] = b
    elif r >= 2:
        for idx in range(r - 1):
            pi[common[idx]] = common[idx + 1]
        pi[common[r - 1]] = common[0]
        for a, b in zip(a_only, b_only):
            pi[a] = b
    else:
        # r == 1, so len(a_only) == len(b_only) == q - 1 >= 1
        z = common[0]
        a0 = a_only[0]
        b0 = b_only[0]
        pi[z] = b0
        pi[a0] = z
        for a, b in zip(a_only[1:], b_only[1:]):
            pi[a] = b

    # Sanity verification of bijection and fixed-point-freeness
    assert set(pi.keys()) == set(a_list)
    assert set(pi.values()) == set(b_list)
    for a, b in pi.items():
        assert a != b
    return pi


# ---------------------------------------------------------------------------
# CNF-SAT representation & exact brute-force evaluator
# Variables: 0, 1, ..., N-1
# Literals: (var, pol) with pol in {1 (positive x_var), 0 (negated ~x_var)}
# ---------------------------------------------------------------------------

def all_literals(num_vars):
    lits = []
    for v in range(num_vars):
        lits.append((v, 1))
        lits.append((v, 0))
    return lits


def find_sat_assignment(num_vars, clauses):
    """Exact exhaustive CNF-SAT solver returning a satisfying assignment tuple
    in {0, 1}^N, or None if unsatisfiable.
    """
    for assign in itertools.product((0, 1), repeat=num_vars):
        ok = True
        for clause in clauses:
            clause_sat = False
            for var, pol in clause:
                if assign[var] == pol:
                    clause_sat = True
                    break
            if not clause_sat:
                ok = False
                break
        if ok:
            return assign
    return None


# ---------------------------------------------------------------------------
# Native BMVA representation in {0, 1}^p and bitwise-AND stack evaluation
# ---------------------------------------------------------------------------

def zero_set_to_binvec(zero_set, coords):
    """Convert zero-set Z subseteq coords to native binary vector in {0, 1}^p."""
    return tuple(0 if c in zero_set else 1 for c in coords)


def bitwise_and_vec(u, v):
    assert len(u) == len(v)
    return tuple(1 if (a == 1 and b == 1) else 0 for a, b in zip(u, v))


def vec_cost(v):
    """Number of zeros in binary vector v."""
    return sum(1 for bit in v if bit == 0)


def eval_bmva_solution(bmva_sets, stacks):
    """Independently verify that `stacks` is a valid set of n disjoint stacks
    for `bmva_sets` and return its exact native bitwise-AND cost.
    `stacks` is a list of n tuples, each of length M, where stacks[j][i] is the
    index in range(n) of the vector chosen from bmva_sets[i] for stack j.
    """
    m = len(bmva_sets)
    n = len(bmva_sets[0])
    p = len(bmva_sets[0][0])
    assert len(stacks) == n
    for i in range(m):
        used = [stacks[j][i] for j in range(n)]
        assert sorted(used) == list(range(n)), f"Set {i} not partitioned disjointly"
    total_cost = 0
    for j in range(n):
        vec = bmva_sets[0][stacks[j][0]]
        for i in range(1, m):
            vec = bitwise_and_vec(vec, bmva_sets[i][stacks[j][i]])
        assert len(vec) == p
        total_cost += vec_cost(vec)
    return total_cost


# ---------------------------------------------------------------------------
# Section 2 reduction: CNF-SAT (N >= 2) -> BMVA in native {0, 1}^p vectors
# ---------------------------------------------------------------------------

def reduce_cnf_to_bmva(num_vars, clauses, strict_sets=True):
    assert num_vars >= 2
    lits = all_literals(num_vars)
    lits_set = set(lits)
    star = ("STAR", -1)
    coords = lits + [star]
    p = len(coords)
    n = len(lits)
    k = 4 * num_vars * num_vars - num_vars

    bmva_sets = []

    # 1. V_lit: L \ {ell} for ell in L
    v_lit = [zero_set_to_binvec(lits_set - {ell}, coords) for ell in lits]
    bmva_sets.append(v_lit)

    # 2. V_var: B_a = (L \ {x_a, ~x_a}) U {star} plus N dummies
    v_var = []
    for a in range(num_vars):
        b_a = (lits_set - {(a, 1), (a, 0)}) | {star}
        v_var.append(zero_set_to_binvec(b_a, coords))
    for a in range(num_vars):
        d_a = {(a, 1)} if strict_sets else set()
        v_var.append(zero_set_to_binvec(d_a, coords))
    bmva_sets.append(v_var)

    # 3. Clause sets V^{C_i}
    first_lit = (0, 1)
    other_lits = [ell for ell in lits if ell != first_lit]
    for clause in clauses:
        c_set = set(clause)
        w_i = (lits_set - c_set) | {star}
        v_ci = [zero_set_to_binvec(w_i, coords)]
        for ell in other_lits:
            e_ell = {ell} if strict_sets else set()
            v_ci.append(zero_set_to_binvec(e_ell, coords))
        bmva_sets.append(v_ci)

    # Verify structural properties (Lemma 2)
    assert p == 2 * num_vars + 1
    assert n == 2 * num_vars
    assert len(bmva_sets) == len(clauses) + 2
    assert n <= k and p <= k
    for vi in bmva_sets:
        assert len(vi) == n
        if strict_sets:
            assert len(set(vi)) == n, "Duplicate binary vector in strict-set mode"
    # Every coordinate has at least one 0 (Lemma 2 of Bougeret et al. is exhausted)
    for r in range(p):
        has_zero = any(vec[r] == 0 for vi in bmva_sets for vec in vi)
        assert has_zero, f"Coordinate {r} is all-1"

    return bmva_sets, n, p, k, coords


def build_forward_stacks(num_vars, clauses, assign, strict_sets=True):
    """Construct the explicit disjoint stacks of Lemma 3 (=>) from a
    satisfying assignment `assign` in {0, 1}^N.
    Stack j corresponds to lits[j] (order matching V_lit).
    """
    lits = all_literals(num_vars)
    lit_to_stack = {ell: idx for idx, ell in enumerate(lits)}
    n = len(lits)
    m = len(clauses) + 2

    # per_set[i][stack_idx] = vec_idx in bmva_sets[i]
    per_set = [[None] * n for _ in range(m)]

    # V_lit: vec idx j goes to stack j
    for j in range(n):
        per_set[0][j] = j

    # V_var: B_a (vec idx a) goes to true literal of variable a;
    # D_a (vec idx num_vars + a) goes via derangement matching to false literals
    false_lits = []
    for a in range(num_vars):
        true_lit = (a, assign[a])
        false_lit = (a, 1 - assign[a])
        per_set[1][lit_to_stack[true_lit]] = a
        false_lits.append(false_lit)

    if strict_sets:
        pos_lits = [(a, 1) for a in range(num_vars)]
        pi_var = derangement_matching(pos_lits, false_lits)
        for a in range(num_vars):
            target_lit = pi_var[(a, 1)]
            per_set[1][lit_to_stack[target_lit]] = num_vars + a
    else:
        for a, flit in enumerate(false_lits):
            per_set[1][lit_to_stack[flit]] = num_vars + a

    # Clause sets V^{C_i}
    first_lit = (0, 1)
    other_lits = [ell for ell in lits if ell != first_lit]
    for ci_idx, clause in enumerate(clauses):
        set_idx = ci_idx + 2
        true_lit = None
        for var, pol in clause:
            if assign[var] == pol:
                true_lit = (var, pol)
                break
        assert true_lit is not None, "Assignment does not satisfy clause"
        per_set[set_idx][lit_to_stack[true_lit]] = 0
        rem_lits = [ell for ell in lits if ell != true_lit]
        if strict_sets:
            pi_c = derangement_matching(other_lits, rem_lits)
            for dummy_pos, ell in enumerate(other_lits):
                target_lit = pi_c[ell]
                per_set[set_idx][lit_to_stack[target_lit]] = dummy_pos + 1
        else:
            for dummy_pos, target_lit in enumerate(rem_lits):
                per_set[set_idx][lit_to_stack[target_lit]] = dummy_pos + 1

    stacks = [tuple(per_set[i][j] for i in range(m)) for j in range(n)]
    return stacks


# ---------------------------------------------------------------------------
# Independent Exact BMVA Solver (Native {0, 1}^p, sound branch-and-bound)
# ---------------------------------------------------------------------------

def find_zero_delta_matching(vi, vec_indices, stack_vecs, free_stacks):
    """Exact Kuhn augmenting-path bipartite matching checking whether every
    vector vi[v_idx] (v_idx in vec_indices) can be matched to a distinct stack
    st in free_stacks with zero additional zeros (bitwise_and == stack_vecs[st]).
    Returns dict {st: v_idx} if a perfect matching exists, else None.
    """
    adj = {}
    for v_idx in vec_indices:
        v = vi[v_idx]
        adj[v_idx] = [
            st for st in free_stacks if bitwise_and_vec(stack_vecs[st], v) == stack_vecs[st]
        ]

    match_stack = {}

    def augment(v_idx, visited):
        for st in adj[v_idx]:
            if st in visited:
                continue
            visited.add(st)
            if st not in match_stack or augment(match_stack[st], visited):
                match_stack[st] = v_idx
                return True
        return False

    for v_idx in vec_indices:
        if not augment(v_idx, set()):
            return None
    return match_stack


def bmva_exact_has_cost_at_most(bmva_sets, budget):
    """Independent exact solver in native {0, 1}^p representation.
    Returns (True, witness_stacks, exact_cost) if there exists a set of n
    disjoint stacks of cost <= budget, or (False, None, None) otherwise.
    Uses only the sound monotone lower bound: bitwise AND can never decrease
    the number of zeros in any stack (and when running_cost == budget, all
    remaining vectors in the current set must match with zero cost increase).
    """
    m = len(bmva_sets)
    n = len(bmva_sets[0])
    init_vecs = tuple(bmva_sets[0])
    init_cost = sum(vec_cost(v) for v in init_vecs)
    if init_cost > budget:
        return False, None, None
    if m == 1:
        stacks = [(j,) for j in range(n)]
        return True, stacks, init_cost

    chosen = [[0] * m for _ in range(n)]
    for j in range(n):
        chosen[j][0] = j
    failed_states = set()

    def search_set(set_idx, stack_vecs, cur_cost):
        if set_idx == m:
            return cur_cost
        state_key = (set_idx, stack_vecs)
        if state_key in failed_states:
            return None

        vi = bmva_sets[set_idx]
        if cur_cost == budget:
            match = find_zero_delta_matching(vi, list(range(n)), stack_vecs, list(range(n)))
            if match is None:
                failed_states.add(state_key)
                return None
            for st, v_idx in match.items():
                chosen[st][set_idx] = v_idx
            res = search_set(set_idx + 1, stack_vecs, cur_cost)
            if res is None:
                failed_states.add(state_key)
            return res

        used = [False] * n
        next_vecs = list(stack_vecs)

        def assign_vec(vec_idx, running_cost):
            if vec_idx == n:
                return search_set(set_idx + 1, tuple(next_vecs), running_cost)
            if running_cost == budget:
                rem_vecs = list(range(vec_idx, n))
                free_st = [st for st in range(n) if not used[st]]
                match = find_zero_delta_matching(vi, rem_vecs, next_vecs, free_st)
                if match is None:
                    return None
                for st, v_idx in match.items():
                    chosen[st][set_idx] = v_idx
                return search_set(set_idx + 1, tuple(next_vecs), running_cost)

            v = vi[vec_idx]
            for st in range(n):
                if not used[st]:
                    old_v = stack_vecs[st]
                    new_v = bitwise_and_vec(old_v, v)
                    delta = vec_cost(new_v) - vec_cost(old_v)
                    new_cost = running_cost + delta
                    if new_cost <= budget:
                        used[st] = True
                        next_vecs[st] = new_v
                        chosen[st][set_idx] = vec_idx
                        res = assign_vec(vec_idx + 1, new_cost)
                        if res is not None:
                            return res
                        used[st] = False
                        next_vecs[st] = old_v
            return None

        res = assign_vec(0, cur_cost)
        if res is None:
            failed_states.add(state_key)
        return res

    res = search_set(1, init_vecs, init_cost)
    if res is None:
        return False, None, None
    stacks = [tuple(chosen[j]) for j in range(n)]
    verified_cost = eval_bmva_solution(bmva_sets, stacks)
    assert verified_cost == res and verified_cost <= budget
    return True, stacks, verified_cost


def bmva_exact_opt_cost_small(bmva_sets):
    """Exact optimal cost for small instances (n <= 4) via full branch-and-bound."""
    m = len(bmva_sets)
    n = len(bmva_sets[0])
    init_vecs = tuple(bmva_sets[0])
    init_cost = sum(vec_cost(v) for v in init_vecs)
    best = [n * len(init_vecs[0]) + 1]

    def dfs(set_idx, stack_vecs, cur_cost):
        if cur_cost >= best[0]:
            return
        if set_idx == m:
            best[0] = cur_cost
            return
        vi = bmva_sets[set_idx]
        seen = set()
        for perm in itertools.permutations(range(n)):
            nxt = tuple(bitwise_and_vec(stack_vecs[j], vi[perm[j]]) for j in range(n))
            nc = sum(vec_cost(v) for v in nxt)
            if nc < best[0]:
                key = tuple(sorted(nxt))
                if key not in seen:
                    seen.add(key)
                    dfs(set_idx + 1, nxt, nc)

    dfs(1, init_vecs, init_cost)
    return best[0]


# ---------------------------------------------------------------------------
# Section 3 OR-Cross-Composition: t equivalent 3-SAT instances -> BMVA
# ---------------------------------------------------------------------------

def or_cross_compose_3sat_to_bmva(num_vars_0, formulas, strict_sets=True):
    """Exact implementation of the Section 3 OR-cross-composition."""
    t = len(formulas)
    assert t >= 1 and num_vars_0 >= 1

    # Smallest q >= 1 such that 2^q >= t (pure integer, no logs/powers)
    q = 1
    t_prime = 2
    while t_prime < t:
        q += 1
        t_prime = t_prime + t_prime

    padded = list(formulas) + [formulas[0]] * (t_prime - t)
    assert len(padded) == t_prime

    bit_patterns = list(itertools.product((0, 1), repeat=q))
    assert len(bit_patterns) == t_prime

    total_vars = num_vars_0 + q
    assert total_vars >= 2

    psi_clauses = []
    for idx in range(t_prime):
        bits = bit_patterns[idx]
        q_i = [(num_vars_0 + r, 1 - bits[r]) for r in range(q)]
        for clause in padded[idx]:
            # Deduplicate literals preserving determinism
            combined = tuple(sorted(set(clause) | set(q_i)))
            psi_clauses.append(combined)

    bmva_sets, n, p, k, coords = reduce_cnf_to_bmva(
        total_vars, psi_clauses, strict_sets=strict_sets
    )
    return total_vars, psi_clauses, bmva_sets, n, p, k, q, t_prime


# ---------------------------------------------------------------------------
# Verification Suites
# ---------------------------------------------------------------------------

def run_suite_1_derangement_matching():
    checked = 0
    for q in (2, 3):
        univ = list(range(2 * q))
        subsets = list(itertools.combinations(univ, q))
        for a in subsets:
            for b in subsets:
                pi = derangement_matching(a, b)
                assert len(pi) == q
                checked += 1
    for num_vars in (2, 3, 4):
        univ = list(range(2 * num_vars))
        a = univ[1:]
        for omit in univ:
            b = [x for x in univ if x != omit]
            pi = derangement_matching(a, b)
            assert len(pi) == 2 * num_vars - 1
            checked += 1
    print(f"[Suite 1 PASS] Explicit Derangement Matching verified on {checked} pairs.")


def run_suite_2_exact_n2():
    x0, nx0 = (0, 1), (0, 0)
    x1, nx1 = (1, 1), (1, 0)

    test_cases = [
        ("empty_formula", []),
        ("empty_clause", [()]),
        ("sat_with_empty_clause", [(x0,), ()]),
        ("tautology_only", [(x0, nx0), (x1, nx1)]),
        ("unit_sat", [(x0,), (nx1,)]),
        ("unit_unsat", [(x0,), (nx0,)]),
        ("sat_unique_00", [(nx0,), (nx1,), (x0, nx1)]),
        ("sat_unique_10", [(x0, x1), (x0, nx1), (nx0, nx1)]),
        ("unsat_full_2cnf", [(x0, x1), (x0, nx1), (nx0, x1), (nx0, nx1)]),
        ("unsat_3cl_chain", [(x0,), (nx0, x1), (nx1,)]),
        ("sat_3cl", [(x0, x1), (nx0, nx1), (x0, nx1)]),
        ("unsat_taut_plus_contra", [(x0, nx0), (x1,), (nx1,)]),
        ("sat_single_4lit", [(x0, nx0, x1, nx1)]),
        ("sat_dup_clauses", [(x0, x1), (x0, x1), (nx0, nx1)]),
        ("unsat_mixed", [(x0, x1), (nx0, x1), (nx1,)]),
        ("sat_horn", [(x0,), (nx0, x1), (x1, nx1)]),
    ]

    for strict in (True, False):
        for name, clauses in test_cases:
            assign = find_sat_assignment(2, clauses)
            is_sat = assign is not None
            bmva_sets, n, p, k, _ = reduce_cnf_to_bmva(2, clauses, strict_sets=strict)
            assert (n, p, k) == (4, 5, 14)

            opt_cost = bmva_exact_opt_cost_small(bmva_sets)
            has_le_k, _, witness_cost = bmva_exact_has_cost_at_most(bmva_sets, k)
            assert has_le_k == is_sat, f"Mismatch on {name} (strict={strict})"
            if is_sat:
                assert opt_cost == k and witness_cost == k
                fwd_stacks = build_forward_stacks(2, clauses, assign, strict_sets=strict)
                fwd_cost = eval_bmva_solution(bmva_sets, fwd_stacks)
                assert fwd_cost == k
            else:
                assert opt_cost > k
    print(
        f"[Suite 2 PASS] Exact N=2 BMVA optimality verified on {len(test_cases)} "
        f"formulas x 2 variants (strict-set & multiset), k=14."
    )


def run_suite_3_exact_n3():
    x0, nx0 = (0, 1), (0, 0)
    x1, nx1 = (1, 1), (1, 0)
    x2, nx2 = (2, 1), (2, 0)

    full_3cnf_unsat = [
        ((0, b0), (1, b1), (2, b2))
        for b0, b1, b2 in itertools.product((0, 1), repeat=3)
    ]
    unique_3cnf_sat = full_3cnf_unsat[:-1]  # uniquely satisfied by (0, 0, 0)

    test_cases = [
        ("n3_empty_formula", []),
        ("n3_empty_clause", [()]),
        ("n3_unit_unsat", [(x2,), (nx2,)]),
        ("n3_horn_unsat", [(x0,), (nx0, x1), (nx1, x2), (nx0, nx1, nx2)]),
        ("n3_full_8cl_unsat", full_3cnf_unsat),
        ("n3_unique_7cl_sat", unique_3cnf_sat),
        ("n3_taut_and_sat", [(x0, nx0), (x1, x2), (nx1, x2), (x0, nx2)]),
        ("n3_3sat_sat", [(x0, x1, x2), (nx0, nx1, x2), (x0, nx1, nx2), (nx0, x1, nx2)]),
    ]

    for name, clauses in test_cases:
        assign = find_sat_assignment(3, clauses)
        is_sat = assign is not None
        bmva_sets, n, p, k, _ = reduce_cnf_to_bmva(3, clauses, strict_sets=True)
        assert (n, p, k) == (6, 7, 33)

        has_le_k, _, w_cost = bmva_exact_has_cost_at_most(bmva_sets, k)
        assert has_le_k == is_sat, f"Mismatch on {name}"
        if is_sat:
            assert w_cost == k
            fwd_stacks = build_forward_stacks(3, clauses, assign, strict_sets=True)
            assert eval_bmva_solution(bmva_sets, fwd_stacks) == k
            # Also confirm strictly impossible with budget k - 1
            has_less, _, _ = bmva_exact_has_cost_at_most(bmva_sets, k - 1)
            assert not has_less
        else:
            assert w_cost is None
    print(
        f"[Suite 3 PASS] Exact N=3 strict-set BMVA verification passed on "
        f"{len(test_cases)} formulas (k=33, exact optimality & UNSAT impossibility)."
    )


def run_suite_4_or_cross_composition():
    x0, nx0 = (0, 1), (0, 0)
    x1, nx1 = (1, 1), (1, 0)

    # 1-variable 3-SAT instances (m0 = 2 clauses each)
    sat_1a = [(x0,), (x0,)]
    sat_1b = [(nx0,), (nx0,)]
    unsat_1 = [(x0,), (nx0,)]

    # Test t = 1 (forces q = 1, N = 2, k = 14) and t = 2 (q = 1, N = 2, k = 14)
    # and t = 3 (padded to t' = 4, q = 2, N = 3, k = 33) and t = 4 (q = 2, N = 3, k = 33)
    cases_n0_1 = [
        ("t1_unsat", [unsat_1]),
        ("t1_sat", [sat_1a]),
        ("t2_all_unsat", [unsat_1, unsat_1]),
        ("t2_sat_pos0", [sat_1a, unsat_1]),
        ("t2_sat_pos1", [unsat_1, sat_1b]),
        ("t2_both_sat", [sat_1a, sat_1b]),
        ("t3_all_unsat_pad", [unsat_1, unsat_1, unsat_1]),
        ("t3_sat_pos0_pad", [sat_1a, unsat_1, unsat_1]),
        ("t3_sat_pos1_pad", [unsat_1, sat_1b, unsat_1]),
        ("t3_sat_pos2_pad", [unsat_1, unsat_1, sat_1a]),
        ("t4_all_unsat", [unsat_1, unsat_1, unsat_1, unsat_1]),
        ("t4_sat_pos3", [unsat_1, unsat_1, unsat_1, sat_1b]),
    ]

    for name, formulas in cases_n0_1:
        expected_or = any(find_sat_assignment(1, f) is not None for f in formulas)
        total_vars, psi_clauses, bmva_sets, n, p, k, q, t_prime = (
            or_cross_compose_3sat_to_bmva(1, formulas, strict_sets=True)
        )
        psi_assign = find_sat_assignment(total_vars, psi_clauses)
        assert (psi_assign is not None) == expected_or, f"Claim mismatch on {name}"

        has_le_k, _, w_cost = bmva_exact_has_cost_at_most(bmva_sets, k)
        assert has_le_k == expected_or, f"BMVA OR mismatch on {name}"
        if expected_or:
            assert w_cost == k
            fwd_stacks = build_forward_stacks(
                total_vars, psi_clauses, psi_assign, strict_sets=True
            )
            assert eval_bmva_solution(bmva_sets, fwd_stacks) == k

    # Test N0 = 2, t = 2 (q = 1, N = 3, k = 33) with exact BMVA check
    unsat_2 = [(x0, x1), (x0, nx1), (nx0, x1), (nx0, nx1)]
    sat_2 = [(x0, x1), (x0, nx1), (nx0, x1), (x0, nx0)]
    for name, formulas in [
        ("n2_t2_unsat", [unsat_2, unsat_2]),
        ("n2_t2_sat0", [sat_2, unsat_2]),
        ("n2_t2_sat1", [unsat_2, sat_2]),
    ]:
        expected_or = any(find_sat_assignment(2, f) is not None for f in formulas)
        total_vars, psi_clauses, bmva_sets, n, p, k, q, t_prime = (
            or_cross_compose_3sat_to_bmva(2, formulas, strict_sets=True)
        )
        assert (total_vars, n, p, k) == (3, 6, 7, 33)
        psi_assign = find_sat_assignment(total_vars, psi_clauses)
        assert (psi_assign is not None) == expected_or
        has_le_k, _, w_cost = bmva_exact_has_cost_at_most(bmva_sets, k)
        assert has_le_k == expected_or
        if expected_or:
            assert w_cost == k

    # Larger scaling check: N0 = 4, t = 16 (q = 4, N = 8, k = 248)
    unsat_4 = [((0, 1),), ((0, 0),)]
    sat_4 = [((0, 1), (1, 0), (2, 1)), ((3, 0), (1, 1), (2, 0))]
    big_formulas = [unsat_4] * 11 + [sat_4] + [unsat_4] * 4
    total_vars, psi_clauses, bmva_sets, n, p, k, q, t_prime = (
        or_cross_compose_3sat_to_bmva(4, big_formulas, strict_sets=True)
    )
    assert (total_vars, n, p, k, q, t_prime) == (8, 16, 17, 248, 4, 16)
    psi_assign = find_sat_assignment(total_vars, psi_clauses)
    assert psi_assign is not None
    fwd_stacks = build_forward_stacks(
        total_vars, psi_clauses, psi_assign, strict_sets=True
    )
    assert eval_bmva_solution(bmva_sets, fwd_stacks) == 248

    print(
        "[Suite 4 PASS] End-to-end OR-cross-composition verified on 15 exact "
        "instances (t=1..4) plus N=8, t=16 scaling check (k=248)."
    )


def main():
    ast_self_audit(__file__)
    print("[AST PASS] verify.py is strictly pure-integer.")
    run_suite_1_derangement_matching()
    run_suite_2_exact_n2()
    run_suite_3_exact_n3()
    run_suite_4_or_cross_composition()
    print("ALL VERIFICATION SUITES PASSED.")


if __name__ == "__main__":
    main()
