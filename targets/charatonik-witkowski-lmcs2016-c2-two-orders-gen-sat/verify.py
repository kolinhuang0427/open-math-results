"""Pure-integer, AST-audited sanity check for charatonik-witkowski-lmcs2016-c2-two-orders-gen-sat.

Checks exact small finite facts illustrating Charatonik & Witkowski (LMCS 12(2:8), 2016):
1. Non-FMP witness: forall x exists y (x < y) fails on every finite linear order {0..n-1} (n = 1..12).
2. Pairs of linear orders (<1, <2) on {0..n-1} (n = 1..5): modulo relabeling <1 to the standard order,
   there are exactly n! choices for <2; checks exact inversion counts and identity/reverse extremes.
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    allowed_imports = {"ast", "sys"}
    forbidden_nodes = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.Pow,
        ast.LShift,
        ast.RShift,
        ast.BitOr,
        ast.BitAnd,
        ast.BitXor,
        ast.Invert,
    )
    imports = []
    node_count = 0
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
                if alias.name not in allowed_imports:
                    raise AssertionError("forbidden import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("forbidden from-import")
        elif isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("forbidden float/complex constant")
        elif isinstance(node, forbidden_nodes):
            raise AssertionError("forbidden operator: " + type(node).__name__)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in {"pow", "round", "eval", "exec", "compile", "__import__", "divmod", "float", "complex"}:
                raise AssertionError("forbidden call: " + node.func.id)
    return node_count, sorted(set(imports))


def check_infinity_axiom():
    for n in range(1, 13):
        sat = True
        for x in range(n):
            has_gt = False
            for y in range(n):
                if x < y:
                    has_gt = True
            if not has_gt:
                sat = False
        assert sat is False
    print("NON_FMP_LINEAR_ORDER_OK max_n=12 all_finite_refuted=True")


def gen_perms(items):
    if len(items) == 0:
        return [()]
    res = []
    for i in range(len(items)):
        head = items[i]
        rest = items[:i] + items[i + 1:]
        for p in gen_perms(rest):
            res.append((head,) + p)
    return res


def check_two_orders():
    counts = []
    max_invs = []
    for n in range(1, 6):
        perms = gen_perms(list(range(n)))
        counts.append(len(perms))
        best_inv = 0
        zero_inv = 0
        for p in perms:
            inv = 0
            for i in range(n):
                for j in range(i + 1, n):
                    if p[i] > p[j]:
                        inv += 1
            if inv == 0:
                zero_inv += 1
            if inv > best_inv:
                best_inv = inv
        assert zero_inv == 1
        assert best_inv * 2 == n * (n - 1)
        max_invs.append(best_inv)
    assert counts == [1, 2, 6, 24, 120]
    assert max_invs == [0, 1, 3, 6, 10]
    print("TWO_ORDERS_OK counts=[1, 2, 6, 24, 120] max_invs=[0, 1, 3, 6, 10]")


def main():
    nodes, imports = ast_self_audit(__file__)
    print("AST_SELF_AUDIT=PASS nodes=" + str(nodes) + " imports=" + str(imports) + " bad=[]")
    check_infinity_axiom()
    check_two_orders()
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
