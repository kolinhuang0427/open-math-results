"""Pure-integer verification for Brankovic-López-Miller-Sebé (2014) AMC 220 Problem 2.2.

Checks for G_k (k = 3..25) and the Delta=Delta' variant H_k (k = 4..25):
1. Hardened AST self-audit (zero floats, zero division/modulo/power, zero external libs).
2. Simplicity, exact |V|, |E|, delta(G_k)=2, 2-connectivity of G_k, and connectedness
   of perturbed output G'_k = (G_k - {a_{k-1} b_{k-1}}) + uv (delta(G'_k)=1).
3. Exact triangle count T = k - 1 before perturbation.
4. Exact step-by-step trace of Algorithm 1 (Round 1 deleting each a_i b_i down to 0
   triangles; Round 2 adding back a_1 b_1..a_{k-2} b_{k-2} one triangle at a time to reach
   T'' = k - 2 = T - 1; final step adding (u, v) from edge (u, w_1) and neighbor v of w_1).
5. Exact extremal equalities:
   T_uv = |N''(u) cap N''(v)| = |N''(u)| = |N''(v)| = Delta' - 1 = k,
   T' = 2k - 2 = T + Delta' - 2, and termination T' >= T.
"""

import ast
import sys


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


def add_edge(adj, x, y):
    assert x != y
    assert y not in adj[x]
    assert x not in adj[y]
    adj[x].add(y)
    adj[y].add(x)


def remove_edge(adj, x, y):
    assert y in adj[x] and x in adj[y]
    adj[x].remove(y)
    adj[y].remove(x)


def count_triangles(adj):
    n = len(adj)
    total = 0
    x = 0
    while x < n:
        for y in adj[x]:
            if y > x:
                for z in adj[x]:
                    if z > y and z in adj[y]:
                        total = total + 1
        x = x + 1
    return total


def is_connected(adj):
    n = len(adj)
    if n == 0:
        return True
    seen = {0}
    stack = [0]
    while stack:
        cur = stack.pop()
        for nb in adj[cur]:
            if nb not in seen:
                seen.add(nb)
                stack.append(nb)
    return len(seen) == n


def is_two_connected(adj):
    n = len(adj)
    if n < 3:
        return False
    skip = 0
    while skip < n:
        start = 0 if skip != 0 else 1
        seen = {start}
        stack = [start]
        while stack:
            cur = stack.pop()
            for nb in adj[cur]:
                if nb != skip and nb not in seen:
                    seen.add(nb)
                    stack.append(nb)
        if len(seen) != n - 1:
            return False
        skip = skip + 1
    return True


def build_gk(k, equal_delta):
    # Vertices: u=0, v=1, w_1..w_k = 2..k+1, a_1..a_{k-1} = k+2..2k,
    #           b_1..b_{k-1} = 2k+1..3k-1, optional z_1..z_{k-2} = 3k..4k-3.
    u = 0
    v = 1
    w = [2 + idx for idx in range(k)]  # w[0] = w_1, w[1] = w_2, w[2] = w_3
    a = [w[0]] + [2 + k + idx for idx in range(k - 1)]  # a[0]=w_1, a[i]=a_i
    b = [1 + k + k + idx for idx in range(k - 1)]  # b[i-1]=b_i
    n = k + k + k
    if equal_delta:
        assert k >= 4
        n = n + (k - 2)
    adj = [set() for _ in range(n)]
    for wj in w:
        add_edge(adj, u, wj)
        add_edge(adj, v, wj)
    i = 1
    while i < k:
        add_edge(adj, a[i - 1], a[i])
        add_edge(adj, a[i - 1], b[i - 1])
        add_edge(adj, a[i], b[i - 1])
        i = i + 1
    add_edge(adj, a[k - 1], w[1])
    if equal_delta:
        r = 0
        while r < k - 2:
            z = k + k + k + r
            add_edge(adj, z, w[1])
            add_edge(adj, z, w[2])
            r = r + 1
    return adj, u, v, w, a, b


def verify_instance(k, equal_delta):
    adj, u, v, w, a, b = build_gk(k, equal_delta)
    n = len(adj)
    ecount_2 = sum(len(nb) for nb in adj)
    if equal_delta:
        exp_n = 4 * k - 2
        exp_e2 = 2 * (7 * k - 6)
    else:
        exp_n = 3 * k
        exp_e2 = 2 * (5 * k - 2)
    assert n == exp_n
    assert ecount_2 == exp_e2
    assert min(len(nb) for nb in adj) == 2
    assert is_two_connected(adj)
    T = count_triangles(adj)
    assert T == k - 1
    delta_in = max(len(nb) for nb in adj)
    if equal_delta:
        assert delta_in == k + 1
    else:
        assert delta_in == (4 if k == 3 else k)

    # Round 1: remove edge (a_i, b_i) from each triangle (a_{i-1}, a_i, b_i).
    i = 1
    while i < k:
        assert a[i] in adj[a[i - 1]] and b[i - 1] in adj[a[i - 1]] and b[i - 1] in adj[a[i]]
        remove_edge(adj, a[i], b[i - 1])
        i = i + 1
    assert count_triangles(adj) == 0

    # Round 2, first k-2 steps: pick edge (a_{i-1}, a_i), b=0, neighbor b_i.
    i = 1
    while i < k - 1:
        assert count_triangles(adj) == i - 1
        assert i - 1 < T
        assert a[i] in adj[a[i - 1]]
        assert b[i - 1] in adj[a[i - 1]]
        assert b[i - 1] != a[i] and b[i - 1] not in adj[a[i]]
        add_edge(adj, a[i], b[i - 1])
        assert count_triangles(adj) == i
        i = i + 1

    # Extremal pre-final graph G''_k.
    T_pp = count_triangles(adj)
    assert T_pp == T - 1
    assert w[0] in adj[u]
    assert v in adj[w[0]]
    assert v != u and v not in adj[u]
    common = adj[u].intersection(adj[v])
    assert common == set(w)
    assert len(common) == len(adj[u]) and len(common) == len(adj[v])
    assert len(common) == k

    # Final step: add (u, v).
    add_edge(adj, u, v)
    T_prime = count_triangles(adj)
    delta_prime = max(len(nb) for nb in adj)
    assert delta_prime == k + 1
    assert len(common) == delta_prime - 1
    assert T_prime == 2 * k - 2
    assert T_prime == T + delta_prime - 2
    assert T_prime >= T
    assert is_connected(adj)
    assert len(adj[b[k - 2]]) == 1
    assert sum(len(nb) for nb in adj) == exp_e2
    if equal_delta:
        assert delta_in == delta_prime


def main():
    ast_self_audit()
    k = 3
    while k <= 25:
        verify_instance(k, False)
        k = k + 1
    print("FAMILY_GK_OK k=3..25 count=23 T=k-1 delta_prime=k+1 T_prime=2k-2 in_2conn=True out_conn=True")
    k = 4
    while k <= 25:
        verify_instance(k, True)
        k = k + 1
    print("FAMILY_HK_OK k=4..25 count=22 delta_in=delta_prime=k+1 T_prime=2k-2 in_2conn=True out_conn=True")
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
