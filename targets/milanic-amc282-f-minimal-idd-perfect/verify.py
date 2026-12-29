"""Pure-integer zero-search verification for Milanič (2013) AMC 282 §4 Problem 1.

Checks:
1. Hardened AST self-audit (zero floats, zero division/modulo/power, zero external libs).
2. Zero-search verification of explicit (D, I) certificates (|D|=|I|, N[D]=V, and
   pairwise disjoint closed neighborhoods for I) on ALL 122 base graphs:
   Case A (6), Case B (54), Case C (56), Case D (6).
3. Exact Theorem 10 witnesses on F_{2,2,2} (n=15: |D|=5, |I|=4, gamma=5, gamma^i=4).
4. Concrete checks of Lemma 1 (3-vertex pendant-path extension) and Lemma 2
   (3-subdivision C_6 -> C_9) on representative base graphs across Cases A, B, C, D.
"""

import ast
import sys

CERTS = [
    ('A', (0, 0), [1, 4, 9], [0, 5, 8]),
    ('A', (0, 1), [0, 2, 5, 8], [3, 6, 8, 11]),
    ('A', (0, 2), [1, 4, 9, 11], [0, 5, 8, 12]),
    ('A', (1, 1), [0, 2, 5, 8], [3, 6, 8, 12]),
    ('A', (1, 2), [0, 1, 4, 9, 12], [4, 7, 10, 11, 13]),
    ('A', (2, 2), [1, 4, 9, 11, 13], [1, 4, 9, 12, 14]),
    ('B', (0, 0, 0, 0), [0, 5], [0, 5]),
    ('B', (0, 0, 0, 1), [0, 5, 7], [3, 6, 7]),
    ('B', (0, 0, 0, 2), [0, 5, 7], [0, 5, 8]),
    ('B', (0, 0, 1, 1), [0, 2, 5], [3, 6, 7]),
    ('B', (0, 0, 1, 2), [0, 5, 7, 8], [3, 6, 7, 9]),
    ('B', (0, 0, 2, 2), [0, 5, 7, 9], [0, 5, 8, 10]),
    ('B', (0, 1, 0, 0), [1, 4], [0, 5]),
    ('B', (0, 1, 0, 1), [1, 4, 8], [3, 6, 8]),
    ('B', (0, 1, 0, 2), [1, 4, 8], [0, 5, 9]),
    ('B', (0, 1, 1, 1), [1, 2, 4], [3, 6, 8]),
    ('B', (0, 1, 1, 2), [1, 4, 8, 9], [3, 6, 8, 10]),
    ('B', (0, 1, 2, 2), [1, 4, 8, 10], [0, 5, 9, 11]),
    ('B', (0, 2, 0, 0), [0, 5, 7], [0, 5, 8]),
    ('B', (0, 2, 0, 1), [0, 5, 7, 9], [3, 6, 8, 9]),
    ('B', (0, 2, 0, 2), [0, 5, 7, 9], [0, 5, 8, 10]),
    ('B', (0, 2, 1, 1), [0, 2, 5, 7], [3, 6, 8, 9]),
    ('B', (0, 2, 1, 2), [0, 5, 7, 9, 10], [3, 6, 8, 9, 11]),
    ('B', (0, 2, 2, 2), [0, 5, 7, 9, 11], [0, 5, 8, 10, 12]),
    ('B', (1, 0, 0, 0), [0, 5], [0, 5]),
    ('B', (1, 0, 0, 1), [0, 5, 8], [3, 6, 8]),
    ('B', (1, 0, 0, 2), [0, 5, 8], [0, 5, 9]),
    ('B', (1, 0, 1, 1), [0, 2, 5], [3, 6, 8]),
    ('B', (1, 0, 1, 2), [0, 5, 8, 9], [3, 6, 8, 10]),
    ('B', (1, 0, 2, 2), [0, 5, 8, 10], [0, 5, 9, 11]),
    ('B', (1, 1, 0, 0), [0, 1, 4], [4, 7, 8]),
    ('B', (1, 1, 0, 1), [0, 1, 4, 9], [4, 7, 8, 9]),
    ('B', (1, 1, 0, 2), [0, 1, 4, 9], [4, 7, 8, 9]),
    ('B', (1, 1, 1, 1), [0, 1, 2, 4], [4, 7, 8, 9]),
    ('B', (1, 1, 1, 2), [0, 1, 4, 9, 10], [4, 7, 8, 9, 11]),
    ('B', (1, 1, 2, 2), [0, 1, 4, 9, 11], [4, 7, 8, 9, 12]),
    ('B', (1, 2, 0, 0), [0, 5, 8], [0, 5, 9]),
    ('B', (1, 2, 0, 1), [0, 5, 8, 10], [3, 6, 9, 10]),
    ('B', (1, 2, 0, 2), [0, 5, 8, 10], [0, 5, 9, 11]),
    ('B', (1, 2, 1, 1), [0, 2, 5, 8], [3, 6, 9, 10]),
    ('B', (1, 2, 1, 2), [0, 5, 8, 10, 11], [3, 6, 9, 10, 12]),
    ('B', (1, 2, 2, 2), [0, 5, 8, 10, 12], [0, 5, 9, 11, 13]),
    ('B', (2, 0, 0, 0), [0, 5, 8], [1, 4, 8]),
    ('B', (2, 0, 0, 1), [0, 5, 8, 9], [3, 6, 8, 9]),
    ('B', (2, 0, 0, 2), [0, 5, 8, 9], [1, 4, 8, 10]),
    ('B', (2, 0, 1, 1), [0, 2, 5, 8], [3, 6, 8, 9]),
    ('B', (2, 0, 1, 2), [0, 5, 8, 9, 10], [3, 6, 8, 9, 11]),
    ('B', (2, 0, 2, 2), [0, 5, 8, 9, 11], [1, 4, 8, 10, 12]),
    ('B', (2, 1, 0, 0), [1, 4, 7], [1, 4, 8]),
    ('B', (2, 1, 0, 1), [1, 4, 7, 10], [3, 6, 8, 10]),
    ('B', (2, 1, 0, 2), [1, 4, 7, 10], [1, 4, 8, 11]),
    ('B', (2, 1, 1, 1), [1, 2, 4, 7], [3, 6, 8, 10]),
    ('B', (2, 1, 1, 2), [1, 4, 7, 10, 11], [3, 6, 8, 10, 12]),
    ('B', (2, 1, 2, 2), [1, 4, 7, 10, 12], [1, 4, 8, 11, 13]),
    ('B', (2, 2, 0, 0), [0, 5, 8, 9], [2, 4, 8, 10]),
    ('B', (2, 2, 0, 1), [0, 5, 8, 9, 11], [3, 6, 8, 10, 11]),
    ('B', (2, 2, 0, 2), [0, 5, 8, 9, 11], [3, 6, 8, 10, 11]),
    ('B', (2, 2, 1, 1), [0, 2, 5, 8, 9], [3, 6, 8, 10, 11]),
    ('B', (2, 2, 1, 2), [0, 5, 8, 9, 11, 12], [3, 6, 8, 10, 11, 13]),
    ('B', (2, 2, 2, 2), [0, 5, 8, 9, 11, 13], [3, 6, 8, 10, 11, 14]),
    ('C', (0, 0, 0, 0, 0, 0), [0], [0]),
    ('C', (0, 0, 0, 0, 0, 1), [2], [0]),
    ('C', (0, 0, 0, 0, 0, 2), [0, 3], [0, 4]),
    ('C', (0, 0, 0, 0, 1, 1), [2], [0]),
    ('C', (0, 0, 0, 0, 1, 2), [2, 5], [0, 5]),
    ('C', (0, 0, 0, 0, 2, 2), [0, 3, 5], [0, 4, 6]),
    ('C', (0, 0, 0, 1, 0, 1), [1, 4], [3, 4]),
    ('C', (0, 0, 0, 1, 0, 2), [1, 4], [0, 5]),
    ('C', (0, 0, 0, 1, 1, 1), [1, 2], [3, 4]),
    ('C', (0, 0, 0, 1, 1, 2), [1, 4, 5], [3, 4, 6]),
    ('C', (0, 0, 0, 1, 2, 2), [1, 4, 6], [0, 5, 7]),
    ('C', (0, 0, 0, 2, 0, 2), [0, 3, 5], [0, 4, 6]),
    ('C', (0, 0, 0, 2, 1, 1), [2, 3], [0, 4]),
    ('C', (0, 0, 0, 2, 1, 2), [2, 3, 7], [0, 4, 7]),
    ('C', (0, 0, 0, 2, 2, 2), [0, 3, 5, 7], [0, 4, 6, 8]),
    ('C', (0, 0, 1, 1, 1, 1), [1, 2], [3, 5]),
    ('C', (0, 0, 1, 1, 1, 2), [1, 5, 6], [3, 5, 7]),
    ('C', (0, 0, 1, 1, 2, 2), [1, 5, 7], [0, 6, 8]),
    ('C', (0, 0, 1, 2, 1, 2), [1, 5, 6, 7], [3, 5, 6, 8]),
    ('C', (0, 0, 1, 2, 2, 2), [1, 5, 6, 8], [0, 5, 7, 9]),
    ('C', (0, 0, 2, 2, 2, 2), [0, 3, 5, 7, 9], [0, 4, 6, 8, 10]),
    ('C', (0, 1, 0, 1, 0, 1), [0, 4, 5], [3, 4, 5]),
    ('C', (0, 1, 0, 1, 0, 2), [0, 4, 5], [3, 4, 5]),
    ('C', (0, 1, 0, 1, 1, 1), [0, 2, 4], [3, 4, 5]),
    ('C', (0, 1, 0, 1, 1, 2), [0, 4, 5, 6], [3, 4, 5, 7]),
    ('C', (0, 1, 0, 1, 2, 2), [0, 4, 5, 7], [3, 4, 5, 8]),
    ('C', (0, 1, 0, 2, 0, 2), [0, 4, 6], [0, 5, 7]),
    ('C', (0, 1, 0, 2, 1, 1), [0, 2, 4], [3, 4, 6]),
    ('C', (0, 1, 0, 2, 1, 2), [0, 4, 6, 7], [3, 4, 6, 8]),
    ('C', (0, 1, 0, 2, 2, 2), [0, 4, 6, 8], [0, 5, 7, 9]),
    ('C', (0, 1, 1, 1, 1, 1), [0, 1, 2], [3, 4, 6]),
    ('C', (0, 1, 1, 1, 1, 2), [0, 1, 6, 7], [3, 4, 6, 8]),
    ('C', (0, 1, 1, 1, 2, 2), [0, 1, 6, 8], [3, 4, 6, 9]),
    ('C', (0, 1, 1, 2, 1, 2), [0, 4, 5, 7, 8], [3, 4, 6, 7, 9]),
    ('C', (0, 1, 1, 2, 2, 2), [0, 4, 5, 7, 9], [3, 4, 6, 7, 10]),
    ('C', (0, 1, 2, 2, 2, 2), [0, 4, 6, 8, 10], [0, 5, 7, 9, 11]),
    ('C', (0, 2, 0, 2, 0, 2), [3, 5, 7], [0, 6, 8]),
    ('C', (0, 2, 0, 2, 1, 1), [2, 3, 5], [2, 4, 6]),
    ('C', (0, 2, 0, 2, 1, 2), [2, 3, 5, 9], [3, 5, 7, 9]),
    ('C', (0, 2, 0, 2, 2, 2), [3, 5, 7, 9], [0, 6, 8, 10]),
    ('C', (0, 2, 1, 1, 1, 1), [1, 2, 3], [3, 5, 7]),
    ('C', (0, 2, 1, 1, 1, 2), [1, 3, 7, 8], [3, 5, 7, 9]),
    ('C', (0, 2, 1, 1, 2, 2), [1, 3, 7, 9], [1, 4, 8, 10]),
    ('C', (0, 2, 1, 2, 1, 2), [1, 3, 7, 8, 9], [3, 5, 7, 8, 10]),
    ('C', (0, 2, 1, 2, 2, 2), [1, 3, 7, 8, 10], [3, 5, 7, 8, 11]),
    ('C', (0, 2, 2, 2, 2, 2), [3, 5, 7, 9, 11], [0, 6, 8, 10, 12]),
    ('C', (1, 1, 1, 1, 1, 1), [0, 1, 2], [3, 5, 7]),
    ('C', (1, 1, 1, 1, 1, 2), [0, 1, 7, 8], [3, 5, 7, 9]),
    ('C', (1, 1, 1, 1, 2, 2), [0, 1, 7, 9], [3, 5, 7, 10]),
    ('C', (1, 1, 1, 2, 1, 2), [0, 5, 6, 8, 9], [3, 5, 7, 8, 10]),
    ('C', (1, 1, 1, 2, 2, 2), [0, 5, 6, 8, 10], [3, 5, 7, 8, 11]),
    ('C', (1, 1, 2, 2, 2, 2), [0, 5, 7, 9, 11], [0, 6, 8, 10, 12]),
    ('C', (1, 2, 1, 2, 1, 2), [0, 5, 6, 7, 9, 10], [3, 5, 6, 8, 9, 11]),
    ('C', (1, 2, 1, 2, 2, 2), [0, 5, 6, 7, 9, 11], [3, 5, 6, 8, 9, 12]),
    ('C', (1, 2, 2, 2, 2, 2), [0, 5, 6, 8, 10, 12], [3, 5, 6, 9, 10, 13]),
    ('C', (2, 2, 2, 2, 2, 2), [3, 5, 7, 9, 11, 13], [3, 6, 7, 10, 11, 14]),
    ('D', (0, 0), [0, 3], [0, 3]),
    ('D', (0, 1), [1, 4], [0, 3]),
    ('D', (0, 2), [0, 3, 6], [0, 3, 7]),
    ('D', (1, 1), [0, 1, 3], [3, 6, 7]),
    ('D', (1, 2), [0, 3, 7], [0, 3, 8]),
    ('D', (2, 2), [0, 3, 7, 8], [2, 5, 7, 9]),
]


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)
    imports = set()
    binops = set()
    augops = set()
    unops = set()
    fconsts = 0
    cconsts = 0
    open_calls = 0
    banned_names = {
        "eval",
        "exec",
        "compile",
        "__import__",
        "getattr",
        "setattr",
        "delattr",
        "globals",
        "locals",
        "vars",
        "float",
        "complex",
        "round",
        "pow",
        "divmod",
        "Fraction",
        "Decimal",
        "math",
        "fractions",
        "decimal",
        "numpy",
        "scipy",
        "sympy",
    }
    banned_attrs = {"system", "popen", "eval", "exec", "from_float"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            imports.add(node.module)
        elif isinstance(node, ast.BinOp):
            binops.add(type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            augops.add(type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            unops.add(type(node.op).__name__)
        elif isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            if tname == "float":
                fconsts = fconsts + 1
            elif tname == "complex":
                cconsts = cconsts + 1
        elif isinstance(node, ast.Name) and node.id in banned_names:
            raise AssertionError("banned name: " + node.id)
        elif isinstance(node, ast.Attribute) and node.attr in banned_attrs:
            raise AssertionError("banned attr: " + node.attr)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == "open":
                open_calls = open_calls + 1
    assert imports == {"ast", "sys"}, imports
    assert binops <= {"Add", "Mult", "Sub"}, binops
    assert augops == set(), augops
    assert unops <= {"Not", "USub"}, unops
    assert fconsts == 0 and cconsts == 0, (fconsts, cconsts)
    assert open_calls == 1, open_calls
    print(
        "AST_OK imports="
        + str(sorted(imports))
        + " binops="
        + str(sorted(binops))
        + " augops=[]"
        + " unops="
        + str(sorted(unops))
        + " fconsts=0 cconsts=0 open_calls=1"
    )


def add_edge(adj, u, v):
    assert u != v
    assert v not in adj[u]
    assert u not in adj[v]
    adj[u].add(v)
    adj[v].add(u)


def add_path(adj, root, length):
    prev = root
    k = 0
    end = root
    while k < length:
        w = len(adj)
        adj.append(set())
        add_edge(adj, prev, w)
        prev = w
        end = w
        k = k + 1
    return end


def add_cycle_on_edge(adj, u, v, num_int):
    prev = u
    k = 0
    while k < num_int:
        w = len(adj)
        adj.append(set())
        add_edge(adj, prev, w)
        prev = w
        k = k + 1
    add_edge(adj, prev, v)


def build_base(case, params):
    if case == "A":
        a, b = params
        adj = [set(), set(), set()]
        add_edge(adj, 0, 1)
        add_edge(adj, 1, 2)
        add_edge(adj, 2, 0)
        add_cycle_on_edge(adj, 0, 1, 4)
        add_cycle_on_edge(adj, 1, 2, 4)
        add_path(adj, 0, a)
        add_path(adj, 2, b)
        return adj
    if case == "B":
        a, b, c1, c2 = params
        adj = [set(), set(), set()]
        add_edge(adj, 0, 1)
        add_edge(adj, 1, 2)
        add_edge(adj, 2, 0)
        add_cycle_on_edge(adj, 0, 1, 4)
        add_path(adj, 0, a)
        add_path(adj, 1, b)
        add_path(adj, 2, c1)
        add_path(adj, 2, c2)
        return adj
    if case == "C":
        x1, x2, y1, y2, z1, z2 = params
        adj = [set(), set(), set()]
        add_edge(adj, 0, 1)
        add_edge(adj, 1, 2)
        add_edge(adj, 2, 0)
        add_path(adj, 0, x1)
        add_path(adj, 0, x2)
        add_path(adj, 1, y1)
        add_path(adj, 1, y2)
        add_path(adj, 2, z1)
        add_path(adj, 2, z2)
        return adj
    if case == "D":
        a, b = params
        adj = [set() for _ in range(6)]
        add_edge(adj, 0, 1)
        add_edge(adj, 1, 2)
        add_edge(adj, 2, 3)
        add_edge(adj, 3, 4)
        add_edge(adj, 4, 5)
        add_edge(adj, 5, 0)
        add_path(adj, 0, a)
        add_path(adj, 1, b)
        return adj
    raise AssertionError("unknown case: " + case)


def is_dominating(adj, dom):
    n = len(adj)
    covered = set()
    for v in dom:
        assert 0 <= v < n
        covered.add(v)
        for u in adj[v]:
            covered.add(u)
    return len(covered) == n


def is_two_packing(adj, pack):
    n = len(adj)
    used = set()
    for v in pack:
        assert 0 <= v < n
        if v in used:
            return False
        used.add(v)
        for u in adj[v]:
            if u in used:
                return False
            used.add(u)
    return True


def expected_param_sets():
    exp_a = []
    for a in range(3):
        for b in range(a, 3):
            exp_a.append(("A", (a, b)))
    exp_b = []
    for a in range(3):
        for b in range(3):
            for c1 in range(3):
                for c2 in range(c1, 3):
                    exp_b.append(("B", (a, b, c1, c2)))
    pairs = []
    for p1 in range(3):
        for p2 in range(p1, 3):
            pairs.append((p1, p2))
    exp_c = []
    i = 0
    while i < len(pairs):
        j = i
        while j < len(pairs):
            k = j
            while k < len(pairs):
                px = pairs[i]
                py = pairs[j]
                pz = pairs[k]
                exp_c.append(("C", (px[0], px[1], py[0], py[1], pz[0], pz[1])))
                k = k + 1
            j = j + 1
        i = i + 1
    exp_d = []
    for a in range(3):
        for b in range(a, 3):
            exp_d.append(("D", (a, b)))
    return exp_a + exp_b + exp_c + exp_d


def verify_all_122_certs():
    exp = expected_param_sets()
    assert len(exp) == 122
    assert len(CERTS) == 122
    seen = []
    counts = {"A": 0, "B": 0, "C": 0, "D": 0}
    for case, params, D, I in CERTS:
        seen.append((case, params))
        adj = build_base(case, params)
        assert len(D) == len(I), (case, params, D, I)
        assert is_dominating(adj, D), (case, params, "bad D", D)
        assert is_two_packing(adj, I), (case, params, "bad I", I)
        counts[case] = counts[case] + 1
    assert sorted(seen) == sorted(exp)
    assert counts == {"A": 6, "B": 54, "C": 56, "D": 6}
    print(
        "CERTS_122_OK A="
        + str(counts["A"])
        + " B="
        + str(counts["B"])
        + " C="
        + str(counts["C"])
        + " D="
        + str(counts["D"])
        + " total=122"
    )


def verify_lemma_extensions():
    # Lemma 1 check: attach 3-vertex pendant path w - v1 - v2 - v3 to vertex 0 of A(0,0), B(1,2,0,1), C(0,1,1,2,2,2), D(1,2).
    lookup = {}
    for case, params, D, I in CERTS:
        lookup[(case, params)] = (D, I)
    for key in [("A", (0, 0)), ("B", (1, 2, 0, 1)), ("C", (0, 1, 1, 2, 2, 2)), ("D", (1, 2))]:
        D0, I0 = lookup[key]
        adj = build_base(key[0], key[1])
        v1 = len(adj)
        v2 = v1 + 1
        v3 = v1 + 2
        add_path(adj, 0, 3)
        assert is_dominating(adj, D0 + [v2])
        assert is_two_packing(adj, I0 + [v3])
    # Lemma 2 check: 3-subdivide edge (3, 4) of C_6 in A(0,0), A(2,2), B(2,2,1,2), and edge (2,3) in D(2,2).
    sub_tests = [
        ("A", (0, 0), 3, 4),
        ("A", (2, 2), 3, 4),
        ("B", (2, 2, 1, 2), 3, 4),
        ("D", (2, 2), 2, 3),
    ]
    for case, params, w, u in sub_tests:
        D0, I0 = lookup[(case, params)]
        adj = build_base(case, params)
        assert u in adj[w]
        adj[w].remove(u)
        adj[u].remove(w)
        v1 = len(adj)
        v2 = v1 + 1
        v3 = v1 + 2
        adj.append(set())
        adj.append(set())
        adj.append(set())
        add_edge(adj, w, v1)
        add_edge(adj, v1, v2)
        add_edge(adj, v2, v3)
        add_edge(adj, v3, u)
        dset = set(D0)
        if w in dset and u not in dset:
            D1 = D0 + [v3]
        elif u in dset and w not in dset:
            D1 = D0 + [v1]
        else:
            D1 = D0 + [v2]
        iset = set(I0)
        assert not (w in iset and u in iset)
        if w in iset:
            I1 = I0 + [v3]
        elif u in iset:
            I1 = I0 + [v1]
        else:
            I1 = I0 + [v2]
        assert len(D1) == len(I1) and len(D1) == len(D0) + 1
        assert is_dominating(adj, D1)
        assert is_two_packing(adj, I1)
    print("LEMMAS_1_2_OK pendant_ext=4 subdiv3_ext=4")


def verify_f222_theorem10():
    # F_{2,2,2} has 15 vertices: 0=x(v^1_6=v^2_1), 1=y(v^2_6=v^3_1), 2=z(v^3_6=v^1_1),
    # Q1: 3..6 = v^1_2..v^1_5 (2-3-4-5-6-0),
    # Q2: 7..10 = v^2_2..v^2_5 (0-7-8-9-10-1),
    # Q3: 11..14 = v^3_2..v^3_5 (1-11-12-13-14-2).
    adj = [set() for _ in range(15)]
    add_edge(adj, 0, 1)
    add_edge(adj, 1, 2)
    add_edge(adj, 2, 0)
    # Q1 from z=2 to x=0
    for a, b in ((2, 3), (3, 4), (4, 5), (5, 6), (6, 0)):
        add_edge(adj, a, b)
    # Q2 from x=0 to y=1
    for a, b in ((0, 7), (7, 8), (8, 9), (9, 10), (10, 1)):
        add_edge(adj, a, b)
    # Q3 from y=1 to z=2
    for a, b in ((1, 11), (11, 12), (12, 13), (13, 14), (14, 2)):
        add_edge(adj, a, b)
    # Thm 10 dominating set of size 5: {v^1_1, v^1_4, v^2_2, v^2_5, v^3_3} = {2, 5, 7, 10, 12}.
    D = [2, 5, 7, 10, 12]
    assert is_dominating(adj, D)
    # Thm 10 2-packing of size 4: {v^1_3, v^1_6, v^2_4, v^3_3} = {4, 0, 9, 12}.
    I = [0, 4, 9, 12]
    assert is_two_packing(adj, I)
    # Exhaustively confirm no dominating set of size 4 exists on F_{2,2,2}.
    # Check C(15, 4) = 1365 subsets.
    found_4 = False
    a = 0
    while a < 15:
        b = a + 1
        while b < 15:
            c = b + 1
            while c < 15:
                d = c + 1
                while d < 15:
                    if is_dominating(adj, [a, b, c, d]):
                        found_4 = True
                        break
                    d = d + 1
                if found_4:
                    break
                c = c + 1
            if found_4:
                break
            b = b + 1
        if found_4:
            break
        a = a + 1
    assert not found_4
    print("F222_THM10_OK n=15 gamma=5 pack_witness=4 no_dom4=True")


def main():
    ast_self_audit()
    verify_all_122_certs()
    verify_lemma_extensions()
    verify_f222_theorem10()
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
