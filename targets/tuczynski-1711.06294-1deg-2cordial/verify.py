"""Exact pure-integer verifier for Tuczynski-Wenus-Wesek (2019), Conjecture 20.

Disproves Conjecture 20 ("All 1-degenerated connected hypergraphs are 2-cordial"):
  1. Strict AST self-audit (zero float/complex/Decimal/Fraction/Div/FloorDiv/
     eval/exec/compile/__import__, and zero decimal/fractions/math/cmath imports).
  2. Verifies CE1 (n=6, m=4, edge sizes [3,3,2,2]), CE2 (n=6, m=4, 3-uniform),
     and CE3 (n=14, m=8, 3-uniform and linear): simplicity, |e| >= 2, connectedness,
     1-degeneracy over every subhypergraph (for CE1, CE2 exhaustively over all
     (V', E'); for CE3 via a private degree-1 vertex in every edge), all-odd
     vertex degrees, and non-existence of any 2-cordial labeling (exhaustively
     over all 2^n labelings for CE1 and CE2, and via exact mod-2 parity for CE3).
  3. Verifies the infinite family H_k (n = 4k+2, m = 4k) for k = 1..5.
  4. Exhaustively verifies minimality: no simple connected 1-degenerate hypergraph
     with |e| >= 2 on n <= 5 vertices fails 2-cordiality.
"""

import ast
import itertools


def ast_self_audit(path):
    """Fail if path uses floats, complex, Fraction, Decimal, /, //, or dynamic exec."""
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    banned_imports = {"decimal", "fractions", "math", "cmath"}
    banned_names = {
        "float",
        "complex",
        "Decimal",
        "Fraction",
        "eval",
        "exec",
        "compile",
        "__import__",
    }
    errors = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root in banned_imports:
                    errors.append(f"banned import {alias.name} at line {node.lineno}")
        elif isinstance(node, ast.ImportFrom):
            root = (node.module or "").split(".")[0]
            if root in banned_imports:
                errors.append(f"banned from-import {node.module} at line {node.lineno}")
            for alias in node.names:
                if alias.name in banned_names or alias.name.split(".")[0] in banned_imports:
                    errors.append(f"banned from-import name {alias.name} at line {node.lineno}")
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ in ("float", "complex"):
                errors.append(f"banned literal {node.value!r} at line {node.lineno}")
        elif isinstance(node, (ast.BinOp, ast.AugAssign)) and isinstance(node.op, (ast.Div, ast.FloorDiv)):
            errors.append(f"banned division op at line {node.lineno}")
        elif isinstance(node, ast.Name) and node.id in banned_names:
            errors.append(f"banned name {node.id} at line {node.lineno}")
        elif isinstance(node, ast.Attribute) and node.attr in banned_names:
            errors.append(f"banned attribute {node.attr} at line {node.lineno}")
    if errors:
        raise AssertionError("AST audit failed: " + "; ".join(errors))
    print("AST_SELF_AUDIT=PASS")


def is_connected(n, edges):
    if n <= 1:
        return True
    seen = {0}
    queue = [0]
    while queue:
        u = queue.pop()
        for e in edges:
            if u in e:
                for v in e:
                    if v not in seen:
                        seen.add(v)
                        queue.append(v)
    return len(seen) == n


def is_1deg_all_subhypergraphs(n, edges):
    """Exhaustively check every nonempty subhypergraph (V', E') has min deg <= 1."""
    for vm in range(1, 1 << n):
        vsub = {v for v in range(n) if (vm >> v) & 1}
        esub = [e for e in edges if set(e) <= vsub]
        for em in range(1 << len(esub)):
            ep = [esub[i] for i in range(len(esub)) if (em >> i) & 1]
            min_deg = min(sum(1 for e in ep if v in e) for v in vsub)
            if min_deg > 1:
                return False
    return True


def is_1deg_peeling(n, edges):
    """Equivalent peeling check: repeatedly delete a vertex of degree <= 1."""
    rem_v = set(range(n))
    rem_e = list(edges)
    while rem_v:
        victim = None
        for v in rem_v:
            if sum(1 for e in rem_e if v in e) <= 1:
                victim = v
                break
        if victim is None:
            return False
        rem_v.remove(victim)
        rem_e = [e for e in rem_e if victim not in e]
    return True


def has_private_deg1_per_edge(n, edges):
    """Sufficient condition for 1-degeneracy: every edge has a degree-1 vertex."""
    degs = [sum(1 for e in edges if v in e) for v in range(n)]
    return all(any(degs[v] == 1 for v in e) for e in edges)


def count_2cordial_labelings(n, edges):
    """Exhaustively count all 2-cordial labelings f: V -> {0, 1}."""
    m = len(edges)
    lo_n = n >> 1
    hi_n = (n + 1) >> 1
    lo_m = m >> 1
    hi_m = (m + 1) >> 1
    count = 0
    for lm in range(1 << n):
        n1 = lm.bit_count()
        if n1 < lo_n or n1 > hi_n:
            continue
        e1 = 0
        for e in edges:
            s = 0
            for v in e:
                s += (lm >> v) & 1
            if s & 1:
                e1 += 1
        if lo_m <= e1 <= hi_m:
            count += 1
    return count


def parity_obstruction_holds(n, edges):
    """Check n = 2 (mod 4), m = 0 (mod 4), and every vertex has odd degree."""
    m = len(edges)
    degs = [sum(1 for e in edges if v in e) for v in range(n)]
    return (n & 3) == 2 and (m & 3) == 0 and all((d & 1) == 1 for d in degs)


def check_simple_edges(n, edges):
    assert len(edges) == len({frozenset(e) for e in edges}), "duplicate edge"
    assert all(len(e) >= 2 and all(0 <= v < n for v in e) for e in edges)
    used = set()
    for e in edges:
        used.update(e)
    assert len(used) == n, "isolated vertex present"


def check_linear(edges):
    for i in range(len(edges)):
        si = set(edges[i])
        for j in range(i + 1, len(edges)):
            if len(si & set(edges[j])) > 1:
                return False
    return True


def verify_witnesses():
    # CE1: smallest order and size (n=6, m=4, sizes [3,3,2,2])
    ce1 = [(0, 1, 2), (0, 1, 3), (0, 4), (1, 5)]
    check_simple_edges(6, ce1)
    assert is_connected(6, ce1)
    assert is_1deg_all_subhypergraphs(6, ce1)
    assert has_private_deg1_per_edge(6, ce1)
    assert parity_obstruction_holds(6, ce1)
    assert count_2cordial_labelings(6, ce1) == 0
    print("CHECK_CE1=PASS (n=6, m=4, degs=[3,3,1,1,1,1], 2cordial=0/64, all_subhyp_1deg=True)")

    # CE2: 3-uniform (n=6, m=4, sizes [3,3,3,3])
    ce2 = [(0, 1, 2), (0, 1, 3), (0, 2, 4), (1, 2, 5)]
    check_simple_edges(6, ce2)
    assert all(len(e) == 3 for e in ce2)
    assert is_connected(6, ce2)
    assert is_1deg_all_subhypergraphs(6, ce2)
    assert is_1deg_peeling(6, ce2)
    assert parity_obstruction_holds(6, ce2)
    assert count_2cordial_labelings(6, ce2) == 0
    print("CHECK_CE2_3UNIFORM=PASS (n=6, m=4, degs=[3,3,3,1,1,1], 2cordial=0/64, all_subhyp_1deg=True)")

    # CE3: 3-uniform AND linear (n=14, m=8)
    ce3 = [
        (0, 5, 6),
        (0, 1, 7),
        (0, 2, 8),
        (1, 3, 9),
        (1, 4, 10),
        (2, 3, 11),
        (2, 4, 12),
        (3, 4, 13),
    ]
    check_simple_edges(14, ce3)
    assert all(len(e) == 3 for e in ce3)
    assert check_linear(ce3)
    assert is_connected(14, ce3)
    assert has_private_deg1_per_edge(14, ce3)
    assert is_1deg_peeling(14, ce3)
    assert parity_obstruction_holds(14, ce3)
    assert count_2cordial_labelings(14, ce3) == 0
    print("CHECK_CE3_3UNIF_LINEAR=PASS (n=14, m=8, linear=True, 3-uniform=True, parity_blocked=True, 2cordial=0/16384)")


def verify_infinite_family():
    for k in range(1, 6):
        n = 4 * k + 2
        m = 4 * k
        edges = [(0, 1, 2), (0, 1, 3)]
        for i in range(1, 2 * k):
            edges.append((0, 3 + i))
        for i in range(1, 2 * k):
            edges.append((1, 2 * k + 2 + i))
        assert len(edges) == m
        check_simple_edges(n, edges)
        assert is_connected(n, edges)
        assert has_private_deg1_per_edge(n, edges)
        assert is_1deg_peeling(n, edges)
        assert parity_obstruction_holds(n, edges)
        if k == 1:
            assert count_2cordial_labelings(n, edges) == 0
    print("CHECK_INFINITE_FAMILY=PASS (k=1..5, n=4k+2, m=4k)")


def verify_minimality_n_le_5():
    checked = 0
    for n in range(2, 6):
        subs = [
            frozenset(c)
            for sz in range(2, n + 1)
            for c in itertools.combinations(range(n), sz)
        ]
        # Any 1-degenerate hypergraph with |e| >= 2 has m <= n - 1
        for m in range(1, n):
            for es in itertools.combinations(subs, m):
                union_v = set()
                for e in es:
                    union_v.update(e)
                if len(union_v) != n:
                    continue
                if not is_connected(n, es):
                    continue
                if not is_1deg_peeling(n, es):
                    continue
                checked += 1
                assert count_2cordial_labelings(n, es) > 0, (n, m, es)
    print(f"CHECK_MINIMALITY_N2_TO_5=PASS (checked={checked}, counterexamples=0)")


def main():
    ast_self_audit(__file__)
    verify_witnesses()
    verify_infinite_family()
    verify_minimality_n_le_5()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
