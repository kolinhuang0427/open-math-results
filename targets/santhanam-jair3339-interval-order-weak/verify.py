"""Pure-integer exact verification of the disproof and IFF characterization of
Conjecture 1 in Santhanam, Basu, & Honavar (JAIR 42, 2011, p. 235).

Strict zero-float policy: only +, -, * arithmetic; no /, //, %, **, shifts,
bitwise ops, divmod, pow, round, eval, exec, compile, or dynamic imports.
Verified at runtime by ast_self_audit().
"""

import ast
import itertools
import pathlib


def ast_self_audit():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    banned_binops = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.Pow,
        ast.LShift,
        ast.RShift,
        ast.BitOr,
        ast.BitAnd,
        ast.BitXor,
    )
    banned_unary = (ast.Invert,)
    banned_calls = {"divmod", "pow", "round", "eval", "exec", "compile", "__import__", "float", "complex"}
    banned_imports = {"math", "fractions", "decimal", "numpy", "scipy", "sympy"}
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Float/complex literal found")
        if isinstance(node, ast.BinOp) and isinstance(node.op, banned_binops):
            raise AssertionError("Banned BinOp: " + type(node.op).__name__)
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, banned_unary):
            raise AssertionError("Banned UnaryOp: " + type(node.op).__name__)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in banned_calls:
            raise AssertionError("Banned call: " + node.func.id)
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            names = [a.name for a in node.names]
            if isinstance(node, ast.ImportFrom) and node.module:
                names.append(node.module)
            for nm in names:
                if nm.split(".")[0] in banned_imports:
                    raise AssertionError("Banned import: " + nm)
    return nodes


def is_interval_order(n, rel):
    for a in range(n):
        if (a, a) in rel:
            return False
    for a, b in rel:
        for c in range(n):
            if (b, c) in rel and (a, c) not in rel:
                return False
    for a, b in rel:
        for c, d in rel:
            if (a, d) not in rel and (c, b) not in rel:
                return False
    return True


def is_weak_order(n, rel):
    if not is_interval_order(n, rel):
        return False
    for a, b in rel:
        for c in range(n):
            if (a, c) not in rel and (c, b) not in rel:
                return False
    return True


def is_total_order(n, rel):
    if not is_weak_order(n, rel):
        return False
    for a in range(n):
        for b in range(n):
            if a != b and (a, b) not in rel and (b, a) not in rel:
                return False
    return True


def worst_frontier(subset):
    """For total order 0 < 1 < ... on integers, worst frontier is {min(subset)}."""
    return frozenset([min(subset)])


def dominates_def8(a, b):
    """Definition 8: forall y in b, exists x in a: x > y."""
    return all(any(x > y for x in a) for y in b)


def dominates_def11(n, rel, u, v):
    """Exact Definition 11 using worst-frontier sets and Definition 8."""
    for i in range(n):
        if dominates_def8(u[i], v[i]):
            ok = True
            for k in range(n):
                is_more_imp = (k, i) in rel
                is_incomp = (k != i) and ((k, i) not in rel) and ((i, k) not in rel)
                if is_more_imp or is_incomp:
                    if not (u[k] == v[k] or dominates_def8(u[k], v[k])):
                        ok = False
                        break
            if ok:
                return True
    return False


def build_relation(n, rel, sizes):
    vals = [tuple(worst_frontier([d]) for d in tup) for tup in itertools.product(*[range(s) for s in sizes])]
    dom = set()
    for u in vals:
        for v in vals:
            if dominates_def11(n, rel, u, v):
                dom.add((u, v))
    return vals, dom


def check_order_props(vals, dom):
    irref = all((x, x) not in dom for x in vals)
    trans = all(((x, z) in dom) for (x, y) in dom for z in vals if (y, z) in dom)
    neg_trans = all((((x, y) in dom) or ((y, z) in dom)) for (x, z) in dom for y in vals)
    ferrers = all((((a, d) in dom) or ((c, b) in dom)) for (a, b) in dom for (c, d) in dom)
    return irref, trans, neg_trans, ferrers


def iff_condition(n, rel, sizes):
    """Exact IFF criterion from COUNTEREXAMPLE.md Section 3."""
    if is_total_order(n, rel):
        return True
    if not is_weak_order(n, rel):
        return False
    # Partition into indifference classes (connected components of incomparability)
    incomp = {(i, j) for i in range(n) for j in range(n) if i != j and (i, j) not in rel and (j, i) not in rel}
    visited = set()
    tiers = []
    for i in range(n):
        if i in visited:
            continue
        cls = {i}
        for j in range(n):
            if (i, j) in incomp:
                cls.add(j)
        visited.update(cls)
        tiers.append(frozenset(cls))
    non_sing = [t for t in tiers if len(t) > 1]
    if len(non_sing) != 1:
        return False
    bot = non_sing[0]
    if len(bot) != 2:
        return False
    # Must be the least important tier: every x not in bot has (x, y) in rel for y in bot
    for x in range(n):
        if x not in bot:
            for y in bot:
                if (x, y) not in rel:
                    return False
    return all(sizes[y] == 2 for y in bot)


def check_counterexample():
    rel = {(0, 1)}  # X1 |> X2, X1 ~ X3, X2 ~ X3 (Remark 2, p. 228)
    assert is_interval_order(3, rel)
    assert not is_weak_order(3, rel)
    assert not is_total_order(3, rel)

    def val_of(tup):
        return tuple(worst_frontier([d]) for d in tup)

    u = val_of((1, 0, 0))
    v = val_of((0, 0, 1))
    w = val_of((0, 1, 0))

    assert dominates_def11(3, rel, u, w)
    assert not dominates_def11(3, rel, u, v)
    assert not dominates_def11(3, rel, v, w)
    assert not dominates_def11(3, rel, v, u)
    assert not dominates_def11(3, rel, w, v)

    # Ferrers failure on the same instance
    f1, f2 = val_of((1, 1, 0)), val_of((1, 0, 0))
    f3, f4 = val_of((0, 1, 1)), val_of((0, 0, 1))
    assert dominates_def11(3, rel, f1, f2)
    assert dominates_def11(3, rel, f3, f4)
    assert not dominates_def11(3, rel, f1, f4)
    assert not dominates_def11(3, rel, f3, f2)

    # Also verify Theorem 3 sanity on total order {(0,1),(0,2),(1,2)} with (2,3,2)
    to_rel = {(0, 1), (0, 2), (1, 2)}
    vals_t, dom_t = build_relation(3, to_rel, (2, 3, 2))
    ir, tr, nt, fe = check_order_props(vals_t, dom_t)
    assert ir and tr and nt and fe

    return "COUNTEREXAMPLE_OK neg_trans=False incomp_trans=False ferrers=False thm3_sanity=OK"


def check_iff_exhaustive():
    # Enumerate all strict relations on n elements via itertools.product (no bitwise/shifts!)
    stats = []
    for n, sizes_list in [
        (2, [(2, 2), (2, 3), (3, 2)]),
        (3, [(2, 2, 2), (3, 2, 2), (2, 3, 2), (2, 2, 3)]),
    ]:
        pairs = [(i, j) for i in range(n) for j in range(n) if i != j]
        io_cnt = 0
        wo_cnt = 0
        for mask in itertools.product((0, 1), repeat=len(pairs)):
            rel = {pairs[idx] for idx in range(len(pairs)) if mask[idx] == 1}
            if not is_interval_order(n, rel):
                continue
            io_cnt = io_cnt + 1
            for sizes in sizes_list:
                vals, dom = build_relation(n, rel, sizes)
                ir, tr, nt, _ = check_order_props(vals, dom)
                assert ir and tr
                pred = iff_condition(n, rel, sizes)
                assert nt == pred, "IFF mismatch: n=" + str(n) + " rel=" + str(sorted(rel)) + " sizes=" + str(sizes)
                if nt:
                    wo_cnt = wo_cnt + 1
        stats.append((n, io_cnt, len(sizes_list), wo_cnt))

    # Also check all interval orders on n=4 with D=(2,2,2,2) using recursive poset builder
    # (fast: 207 interval orders on 4 elements; build via upper-triangular/DAG pruning!)
    io4 = []
    pairs4 = [(i, j) for i in range(4) for j in range(4) if i != j]
    # Enumerate by picking a linear extension and checking subsets? Even faster:
    # enumerate unordered pairs {i,j} (6 pairs -> 3^6 = 729 orientations!)
    upairs4 = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    for choices in itertools.product((0, 1, 2), repeat=6):
        rel = set()
        for idx, ch in enumerate(choices):
            a, b = upairs4[idx]
            if ch == 1:
                rel.add((a, b))
            elif ch == 2:
                rel.add((b, a))
        if is_interval_order(4, rel):
            io4.append(rel)
    wo4 = 0
    for rel in io4:
        vals, dom = build_relation(4, rel, (2, 2, 2, 2))
        ir, tr, nt, _ = check_order_props(vals, dom)
        assert ir and tr
        assert nt == iff_condition(4, rel, (2, 2, 2, 2))
        if nt:
            wo4 = wo4 + 1
    stats.append((4, len(io4), 1, wo4))
    return "IFF_EXHAUSTIVE_OK stats(n,io,domain_tuples,wo_hits)=" + str(stats)


def main():
    nodes = ast_self_audit()
    print("AST_SELF_AUDIT=PASS nodes=" + str(nodes))
    print(check_counterexample())
    print(check_iff_exhaustive())
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
