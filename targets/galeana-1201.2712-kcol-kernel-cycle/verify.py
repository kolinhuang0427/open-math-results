"""Exact-integer AST-self-audited verifier for the pinwheel counterexample family
D_k (k >= 3) refuting the conjecture in arXiv:1201.2712v1 (main.tex L925-929).

Uses only exact integer +, -, * arithmetic, tuples/frozensets (no floats,
complex, /, //, %, **, bitwise, or shift ops). Prints PASS and exits 0.
"""

import ast
import sys
from collections import deque


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=__file__)
    forbidden_binops = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.Pow,
        ast.LShift,
        ast.RShift,
        ast.BitOr,
        ast.BitXor,
        ast.BitAnd,
    )
    forbidden_augops = forbidden_binops
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("float/complex literal forbidden")
        if isinstance(node, ast.BinOp) and isinstance(node.op, forbidden_binops):
            raise AssertionError("forbidden BinOp: " + type(node.op).__name__)
        if isinstance(node, ast.AugAssign) and isinstance(node.op, forbidden_augops):
            raise AssertionError("forbidden AugAssign: " + type(node.op).__name__)
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.Invert):
            raise AssertionError("forbidden UnaryOp Invert")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in ("ast", "sys"):
                    raise AssertionError("forbidden import: " + alias.name)
        if isinstance(node, ast.ImportFrom):
            if node.module != "collections":
                raise AssertionError("forbidden ImportFrom: " + str(node.module))
    return nodes


def prev_hub(i):
    if i == 0:
        return 2
    return i - 1


def next_hub(i):
    if i == 2:
        return 0
    return i + 1


def build_pinwheel(k):
    """Build D_k: n = 3k vertices, 3k+3 arcs, m = k+1 colors {0..k}."""
    arcs = [(0, 1, 0), (1, 2, 1), (2, 0, 2)]
    nxt = 3
    petals = []
    for i in range(3):
        c_end = prev_hub(i)
        mid_cols = list(range(3, k + 1))
        seq = [c_end] + mid_cols + [c_end]
        internal = list(range(nxt, nxt + len(seq) - 1))
        nxt += len(seq) - 1
        vs = [i] + internal + [i]
        petals.append(internal)
        for j in range(len(seq)):
            arcs.append((vs[j], vs[j + 1], seq[j]))
    return nxt, arcs, petals


def all_simple_cycles(n, arcs):
    adj = [[] for _ in range(n)]
    for u, v, c in arcs:
        adj[u].append((v, c))
    cycles = []
    for s in range(n):
        def dfs(u, path_v, path_c):
            for v, c in adj[u]:
                if v == s:
                    cycles.append((tuple(path_v), frozenset(path_c + [c])))
                elif v > s and v not in path_v:
                    dfs(v, path_v + [v], path_c + [c])
        dfs(s, [s], [])
    return cycles


def closure_paths(n, arcs, k):
    adj = [[] for _ in range(n)]
    for u, v, c in arcs:
        adj[u].append((v, c))
    cl = [set() for _ in range(n)]
    for s in range(n):
        stack = [(s, frozenset([s]), frozenset())]
        while stack:
            u, vis, cols = stack.pop()
            for v, c in adj[u]:
                if v in vis:
                    continue
                ncols = cols.union((c,))
                if len(ncols) <= k:
                    cl[s].add(v)
                    stack.append((v, vis.union((v,)), ncols))
    return [frozenset(s) for s in cl]


def closure_walks(n, arcs, k):
    adj = [[] for _ in range(n)]
    for u, v, c in arcs:
        adj[u].append((v, c))
    cl = [set() for _ in range(n)]
    for s in range(n):
        empty = frozenset()
        seen = {(s, empty)}
        q = deque([(s, empty)])
        while q:
            u, cols = q.popleft()
            for v, c in adj[u]:
                ncols = cols.union((c,))
                if len(ncols) <= k:
                    if v != s:
                        cl[s].add(v)
                    st = (v, ncols)
                    if st not in seen:
                        seen.add(st)
                        q.append(st)
    return [frozenset(s) for s in cl]


def find_kernels_bruteforce(n, cl):
    all_v = frozenset(range(n))
    found = []

    def enum_subsets(idx, chosen):
        if idx == n:
            if not chosen:
                return
            cs = frozenset(chosen)
            # independence: no arc in cl between distinct vertices of cs
            for u in cs:
                if cl[u].intersection(cs.difference((u,))):
                    return
            # absorption: every u outside cs has an arc in cl into cs
            for u in all_v.difference(cs):
                if not cl[u].intersection(cs):
                    return
            found.append(cs)
            return
        enum_subsets(idx + 1, chosen)
        enum_subsets(idx + 1, chosen + (idx,))

    enum_subsets(0, ())
    return found


def find_kernels_backtrack(n, cl):
    all_v = frozenset(range(n))
    in_nb = [set() for _ in range(n)]
    for u in range(n):
        for v in cl[u]:
            in_nb[v].add(u)
    in_nb_f = [frozenset(s) for s in in_nb]
    found = []

    def bt(idx, chosen, forb, cov):
        if idx == n:
            if chosen and cov == all_v:
                found.append(chosen)
            return
        if idx not in forb:
            nforb = forb.union(cl[idx]).union(in_nb_f[idx])
            ncov = cov.union((idx,)).union(in_nb_f[idx])
            bt(idx + 1, chosen.union((idx,)), nforb, ncov)
        bt(idx + 1, chosen, forb, cov)

    bt(0, frozenset(), frozenset(), frozenset())
    return found


def verify_case(k, brute_force=False):
    n, arcs, petals = build_pinwheel(k)
    assert n == 3 * k
    assert len(arcs) == 3 * k + 3
    arc_pairs = {(u, v) for u, v, _ in arcs}
    assert len(arc_pairs) == len(arcs), "parallel arcs"
    assert all(u != v for u, v, _ in arcs), "self-loop"
    assert all((v, u) not in arc_pairs for u, v in arc_pairs), "2-cycle"
    cols_used = {c for _, _, c in arcs}
    assert cols_used == set(range(k + 1)), "unexpected color set"

    cycles = all_simple_cycles(n, arcs)
    assert len(cycles) == 4, "expected 4 simple cycles"
    covered = set()
    for pv, cols in cycles:
        assert len(cols) <= k, "cycle uses > k colors"
        m = len(pv)
        for i in range(m):
            nxt_i = i + 1
            if nxt_i == m:
                nxt_i = 0
            covered.add((pv[i], pv[nxt_i]))
    assert covered == arc_pairs, "not all arcs lie on a directed cycle"

    cl_p = closure_paths(n, arcs, k)
    cl_w = closure_walks(n, arcs, k)
    assert cl_p == cl_w, "simple-path and walk closures differ"

    all_v = frozenset(range(n))
    for i in range(3):
        # Fact 1: hub i reaches every other vertex
        assert cl_p[i] == all_v.difference((i,)), "Fact 1 failed"
        # Fact 2: v_{i+1, 1} does not reach i
        vi1 = petals[next_hub(i)][0]
        assert i not in cl_p[vi1], "Fact 2 failed"
        # Fact 3: every v_{i, r} reaches all other vertices of P_i and all of P_{i+1}
        pi_set = frozenset([i] + petals[i])
        pi1_set = frozenset([next_hub(i)] + petals[next_hub(i)])
        for v in petals[i]:
            need = pi_set.difference((v,)).union(pi1_set)
            assert need.issubset(cl_p[v]), "Fact 3 failed"
            # Fact 4: v_{i+1, 1} does not reach v
            assert v not in cl_p[vi1], "Fact 4 failed"

    if brute_force:
        assert find_kernels_bruteforce(n, cl_p) == [], "kernel found (bruteforce)"
    else:
        assert find_kernels_backtrack(n, cl_p) == [], "kernel found (backtrack)"
    print("TEST k=" + str(k) + " (n=" + str(n) + ", |A|=" + str(len(arcs)) + ", m=" + str(k + 1) + ") PASS")


def main():
    nodes = ast_self_audit()
    print("AST_SELF_AUDIT=PASS nodes=" + str(nodes))
    verify_case(3, brute_force=True)
    verify_case(4, brute_force=False)
    verify_case(5, brute_force=False)
    verify_case(6, brute_force=False)
    print("PASS")


if __name__ == "__main__":
    main()
