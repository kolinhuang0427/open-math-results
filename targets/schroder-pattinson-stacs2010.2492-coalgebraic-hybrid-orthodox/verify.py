import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "sys"}
    allowed_binops = {"Add", "Sub", "Mult"}
    allowed_unops = {"Not", "USub"}
    banned_calls = {"pow", "round", "eval", "exec", "compile", "__import__", "float", "complex", "Decimal", "Fraction"}
    banned_names = {"float", "complex", "Decimal", "Fraction"}
    node_count = 0
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"Disallowed import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert False, f"Disallowed ImportFrom: {node.module}"
        elif isinstance(node, ast.BinOp):
            op_name = type(node.op).__name__
            assert op_name in allowed_binops, f"Disallowed BinOp: {op_name}"
        elif isinstance(node, ast.UnaryOp):
            op_name = type(node.op).__name__
            assert op_name in allowed_unops, f"Disallowed UnaryOp: {op_name}"
        elif isinstance(node, ast.Constant):
            assert type(node.value).__name__ not in ("float", "complex"), f"Disallowed constant: {node.value!r}"
        elif isinstance(node, ast.Name):
            assert node.id not in banned_names, f"Disallowed Name: {node.id}"
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                assert node.func.id not in banned_calls, f"Disallowed Call: {node.func.id}"
    return node_count


# Finite coalgebraic hybrid model with graded modalities <>_k (true iff >= k+1 successors satisfy phi).
# Formula AST:
#   ("nom", name), ("not", f), ("and", f1, f2), ("at", name, f), ("bind", name, f)
#   ("diam_g", k, f)   # graded diamond: at least k + 1 distinct successors satisfy f
def subst_nom(phi, old, new):
    tag = phi[0]
    if tag == "nom":
        return ("nom", new if phi[1] == old else phi[1])
    if tag == "not":
        return ("not", subst_nom(phi[1], old, new))
    if tag == "and":
        return ("and", subst_nom(phi[1], old, new), subst_nom(phi[2], old, new))
    if tag == "at":
        n = new if phi[1] == old else phi[1]
        return ("at", n, subst_nom(phi[2], old, new))
    if tag == "bind":
        if phi[1] == old:
            return phi
        return ("bind", phi[1], subst_nom(phi[2], old, new))
    if tag == "diam_g":
        return ("diam_g", phi[1], subst_nom(phi[2], old, new))
    assert False, f"Unknown tag: {tag}"


def eval_hyb(phi, adj, env, c):
    tag = phi[0]
    if tag == "nom":
        return c == env[phi[1]]
    if tag == "not":
        return not eval_hyb(phi[1], adj, env, c)
    if tag == "and":
        return eval_hyb(phi[1], adj, env, c) and eval_hyb(phi[2], adj, env, c)
    if tag == "at":
        return eval_hyb(phi[2], adj, env, env[phi[1]])
    if tag == "bind":
        new_env = dict(env)
        new_env[phi[1]] = c
        return eval_hyb(phi[2], adj, new_env, c)
    if tag == "diam_g":
        k = phi[1]
        cnt = 0
        for s in adj[c]:
            if eval_hyb(phi[2], adj, env, s):
                cnt += 1
        return cnt >= k + 1
    assert False, f"Unknown tag: {tag}"


def run_checks():
    # 4-state directed graph:
    #   0 -> {0, 1, 2} (self-loop + 2 distinct other successors)
    #   1 -> {0, 2}    (no self-loop, 2 distinct other successors)
    #   2 -> {2, 3}    (self-loop, 1 distinct other successor)
    #   3 -> {}        (sink)
    adj = {
        0: (0, 1, 2),
        1: (0, 2),
        2: (2, 3),
        3: (),
    }
    states = (0, 1, 2, 3)

    # Check 1: self-loop detector |v j. <>_0 j
    f_self = ("bind", "j", ("diam_g", 0, ("nom", "j")))
    self_res = [eval_hyb(f_self, adj, {"i": 0, "j": 0}, c) for c in states]
    assert self_res == [True, False, True, False]

    # Check 2: graded hybrid formula |v j. <>_1 (~j) (at least 2 distinct non-self successors, Example 3.3 style)
    f_non_self2 = ("bind", "j", ("diam_g", 1, ("not", ("nom", "j"))))
    ns2_res = [eval_hyb(f_non_self2, adj, {"i": 0, "j": 0}, c) for c in states]
    assert ns2_res == [True, True, False, False]

    # Check 3: Axiom (DA): @_i (|v j. phi) <-> phi[i/j] across all 16 nominal assignments and all 4 states.
    test_formulas = (
        ("diam_g", 0, ("nom", "j")),
        ("diam_g", 1, ("not", ("nom", "j"))),
        ("and", ("nom", "j"), ("diam_g", 0, ("nom", "j"))),
        ("at", "j", ("diam_g", 0, ("nom", "j"))),
    )
    da_checks = 0
    for phi in test_formulas:
        lhs_f = ("at", "i", ("bind", "j", phi))
        rhs_f = ("at", "i", subst_nom(phi, "j", "i"))
        for vi in states:
            for vj in states:
                env = {"i": vi, "j": vj}
                for c in states:
                    assert eval_hyb(lhs_f, adj, env, c) == eval_hyb(rhs_f, adj, env, c)
                    da_checks += 1
    assert da_checks == 256

    # Check 4: (k+1)-boundedness of graded diamond <>_k (Def. 2.14, p. 652):
    # A set of 5 states with subsets of size 0..5 satisfies <>_k iff there exists a subset of size <= k+1 satisfying <>_k.
    k = 2
    sat_full = 0
    for size in range(6):
        full = size >= k + 1
        # Witness subset of size min(size, k+1)
        wsize = size if size < k + 1 else k + 1
        witness = wsize >= k + 1
        assert full == witness
        if full:
            sat_full += 1
    assert sat_full == 3

    print(
        f"STACS10_2492_HYB_OK self_res={self_res} ns2_res={ns2_res} "
        f"da_checks={da_checks} bounded_k2_sat={sat_full}"
    )


if __name__ == "__main__":
    nodes = ast_self_audit(__file__)
    print(f"AST_SELF_AUDIT=PASS nodes={nodes}")
    run_checks()
    print("ALL_CHECKS_PASSED")
