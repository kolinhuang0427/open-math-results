"""Independent exact-arithmetic verifier for targets/beyersdorff-1310.7627-weakconsun.

Written solely from arXiv:1310.7627v2 §4.4 (L2466-2487) and COUNTEREXAMPLE.md,
without reading the author's verify.py.

Pure Python stdlib, 0 float, 0 ast.Div.
Run with: .venv/bin/python -B -W error -u targets/beyersdorff-1310.7627-weakconsun/notes/check_c_chk_2.py
"""

import ast
import itertools
import sys


def full_clause_set(vars_list):
    """Return A_m: all 2^m full clauses over vars_list, each as frozenset of (var, sign)."""
    clauses = []
    for signs in itertools.product((0, 1), repeat=len(vars_list)):
        clauses.append(frozenset(zip(vars_list, signs)))
    return clauses


def is_unsat_and_consistent(clauses, vars_list, pa):
    """Check bot not in pa * F: every clause is either satisfied or keeps >= 1 unassigned var."""
    pa_dict = dict(pa)
    for cl in clauses:
        # Clause (v, s) is satisfied if pa_dict[v] == s (literal v^s evaluates to 1)
        alive = False
        for v, s in cl:
            if v not in pa_dict or pa_dict[v] == s:
                alive = True
                break
        if not alive:
            return False
    return True


def verify_is_unsat(clauses, vars_list):
    """Verify F in USAT exhaustively over all total assignments."""
    for vals in itertools.product((0, 1), repeat=len(vars_list)):
        pa = frozenset(zip(vars_list, vals))
        if is_unsat_and_consistent(clauses, vars_list, pa):
            return False
    return True


def pa_subset(a, b):
    return a.issubset(b)


def analyze_weak_k_consistent(clauses, vars_list, P, k, enum_all_chains=True):
    """Return (is_weakly_k_consistent, failure_reason, info_dict)."""
    vset = set(vars_list)
    if len(P) == 0:
        return False, "empty_P", {}
    for pa in P:
        for v, val in pa:
            if v not in vset or val not in (0, 1):
                return False, "var_or_val_out_of_range", {}
        # Verify pa is a valid partial assignment (no conflicting values on same variable)
        seen_v = set()
        for v, _ in pa:
            if v in seen_v:
                return False, "contradictory_pa", {}
            seen_v.add(v)
        if not is_unsat_and_consistent(clauses, vars_list, pa):
            return False, f"falsifies_clause:{sorted(pa)}", {}

    P_list = sorted(P, key=lambda x: (len(x), sorted(x)))
    idx_map = {pa: i for i, pa in enumerate(P_list)}
    nP = len(P_list)

    # Proper inclusion DAG
    succ = [[] for _ in range(nP)]
    is_max = [True] * nP
    is_min = [True] * nP
    for i in range(nP):
        ai = P_list[i]
        for j in range(i + 1, nP):
            aj = P_list[j]
            if len(ai) < len(aj) and ai.issubset(aj):
                succ[i].append(j)
                is_max[i] = False
                is_min[j] = False

    # Build Hasse (immediate cover) edges for maximal chains
    cover = [[] for _ in range(nP)]
    for i in range(nP):
        for j in succ[i]:
            has_mid = False
            for m in succ[i]:
                if m != j and len(P_list[m]) < len(P_list[j]) and P_list[m].issubset(P_list[j]):
                    has_mid = True
                    break
            if not has_mid:
                cover[i].append(j)

    # Minimum length of a maximal chain: exact DP over Hasse edges (chain length = #edges = |K| - 1)
    min_len_from = [0] * nP
    max_len_from = [0] * nP
    for i in range(nP - 1, -1, -1):
        if is_max[i]:
            min_len_from[i] = 0
            max_len_from[i] = 0
        else:
            min_len_from[i] = 1 + min(min_len_from[j] for j in cover[i])
            max_len_from[i] = 1 + max(max_len_from[j] for j in cover[i])
    min_chain_len = min(min_len_from[i] for i in range(nP) if is_min[i])
    max_chain_len = max(max_len_from[i] for i in range(nP) if is_min[i])

    # Independently enumerate ALL maximal chains on smaller instances (k <= 2)
    chain_count = -1
    if enum_all_chains:
        chains = []

        def dfs(i, cur_len):
            if is_max[i]:
                chains.append(cur_len)
                return
            for j in cover[i]:
                dfs(j, cur_len + 1)

        for i in range(nP):
            if is_min[i]:
                dfs(i, 0)
        assert min(chains) == min_chain_len
        assert max(chains) == max_chain_len
        chain_count = len(chains)

    if min_chain_len < k:
        return False, f"min_chain_len={min_chain_len}<{k}", {"min_chain": min_chain_len}

    # Check non-maximal extension condition
    for i in range(nP):
        if is_max[i]:
            continue
        pa = P_list[i]
        pa_vars = {v for v, _ in pa}
        for v in vars_list:
            if v in pa_vars:
                continue
            for eps in (0, 1):
                req = pa | {(v, eps)}
                if not any(req.issubset(P_list[j]) for j in succ[i]):
                    return False, f"missing_ext:pa={sorted(pa)},add=({v},{eps})", {
                        "min_chain": min_chain_len,
                        "max_chain": max_chain_len,
                        "chains": chain_count,
                    }

    assert len(idx_map) == nP
    return True, "ok", {
        "size": nP,
        "min_chain": min_chain_len,
        "max_chain": max_chain_len,
        "chains": chain_count,
    }


def build_counterexample(k):
    if k == 0:
        vars_list = ["a", "b"]
        F = full_clause_set(vars_list)
        P1 = {frozenset()}
        P2 = {frozenset([("a", 0)])}
        return vars_list, F, P1, P2

    xs = [f"x{i}" for i in range(1, k)]
    vars_list = xs + ["a", "b", "c"]
    F = full_clause_set(vars_list)
    base = [(x, 0) for x in xs] + [("a", 0)]
    theta0 = frozenset(base + [("b", 0)])
    theta1 = frozenset(base + [("b", 1)])
    U = {theta0, theta1}

    P1 = set()
    for sz in range(k + 1):
        for comb in itertools.combinations(vars_list, sz):
            for vals in itertools.product((0, 1), repeat=sz):
                P1.add(frozenset(zip(comb, vals)))

    P2 = set(U)
    for pa in P1:
        if len(pa) <= k - 1:
            P2.add(pa)
        elif len(pa) == k:
            if not pa.issubset(theta0) and not pa.issubset(theta1):
                P2.add(pa)
    return vars_list, F, P1, P2


def check_self_ast_hygiene():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            raise AssertionError(f"Found ast.Div at line {node.lineno}")
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            raise AssertionError(f"Found float literal {node.value} at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id == "float":
            raise AssertionError(f"Found reference to float at line {node.lineno}")


def main():
    check_self_ast_hygiene()
    for k in (0, 1, 2, 3, 4):
        vars_list, F, P1, P2 = build_counterexample(k)
        assert verify_is_unsat(F, vars_list), f"k={k}: F is SAT!"
        enum_chains = (k <= 2)
        ok1, msg1, info1 = analyze_weak_k_consistent(F, vars_list, P1, k, enum_all_chains=enum_chains)
        ok2, msg2, info2 = analyze_weak_k_consistent(F, vars_list, P2, k, enum_all_chains=enum_chains)
        ok_u, msg_u, _ = analyze_weak_k_consistent(F, vars_list, P1 | P2, k, enum_all_chains=enum_chains)
        assert ok1, f"k={k}: P1 failed: {msg1}"
        assert ok2, f"k={k}: P2 failed: {msg2}"
        assert not ok_u, f"k={k}: P1 U P2 unexpectedly passed!"
        assert msg_u.startswith("missing_ext:"), f"k={k}: unexpected failure reason {msg_u}"
        # Verify exact match with Section 1 explicit sets for k=1
        if k == 1:
            exp_P1 = {
                frozenset(),
                frozenset([("a", 0)]), frozenset([("a", 1)]),
                frozenset([("b", 0)]), frozenset([("b", 1)]),
                frozenset([("c", 0)]), frozenset([("c", 1)]),
            }
            exp_P2 = {
                frozenset(),
                frozenset([("a", 0), ("b", 0)]),
                frozenset([("a", 0), ("b", 1)]),
                frozenset([("a", 1)]),
                frozenset([("c", 0)]),
                frozenset([("c", 1)]),
            }
            assert P1 == exp_P1 and P2 == exp_P2
        print(
            f"[OK] k={k} (A_{len(vars_list)}): |P1|={info1['size']} (chains={info1['chains']}, len={info1['min_chain']}..{info1['max_chain']}), "
            f"|P2|={info2['size']} (chains={info2['chains']}, len={info2['min_chain']}..{info2['max_chain']}), "
            f"union FAIL ({msg_u})"
        )
    print("PASS")


if __name__ == "__main__":
    sys.exit(main())
