"""Pure-stdlib exact zero-float verifier for targets/lai-0409041-km-minus-c4-graphic/.

Checks:
1. AST self-audit: stdlib-only, no float/complex literals or calls, no ast.Div,
   no ast.Pow, no pow().
2. Theorem 1 (m=7, n=8, S=(6^6, 5^2)): exact sum == T(7,8) == 46, positive,
   graphic, and exhaustive enumeration of ALL 180 labeled simple realizations
   of complement (2^2, 1^6), verifying that every 7-vertex induced subgraph
   has >= 5 non-isolated vertices AND is NOT a subgraph of C_4 (plus isolates).
3. Theorem 2 (m=7..14, n=m+1, S_m=(m^(m-7), (m-1)^6, (m-2)^2)): exact sum ==
   T(m, m+1), positive, even, graphic, and explicit realization of complement
   P_4 u 2K_2 u K_{m-7}^c verified on every m-vertex subset (non-iso >= 5) plus
   exact check of the two isomorphism types of (2^2, 1^6) and degree-sum proof.
4. Theorem 3 (r=1..5, m in {r^2+4r+4, ..., r^2+4r+7}, n=m+r): exact sum ==
   T(m, n), positive, even, unique complement e_r K_2 u K_{n-2e_r}^c,
   2*(e_r - r) >= 8 > 4; explicit all-subsets check for (r,m,n)=(1,9,10)
   (S=(8^10), complement 5K_2, all 10 9-vertex subgraphs have 4K_2).
5. Remark: exhaustive check that no 5-edge complement sequence forces
   avoidance of K_m - C_4 at (m,n) = (4,5), (5,6), (6,7) (while (7,8) has
   (2^2, 1^6) with 180 realizations, all avoiding K_7 - C_4).
"""

import ast
import itertools
import sys


def ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed = {"ast", "itertools", "sys"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed, f"disallowed import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert node.module in allowed, f"disallowed import from: {node.module}"
        elif isinstance(node, ast.Constant):
            assert not isinstance(node.value, (float, complex)), (
                f"disallowed constant type: {type(node.value).__name__}"
            )
        elif isinstance(node, ast.Div):
            raise AssertionError("disallowed ast.Div")
        elif isinstance(node, ast.Pow):
            raise AssertionError("disallowed ast.Pow")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id not in {"float", "complex", "pow"}, (
                f"disallowed call: {node.func.id}"
            )


def target_T(m, n):
    return (2 * m - 6) * n - (m - 3) * (m - 2) + 2


def havel_hakimi(seq):
    a = sorted((x for x in seq if x > 0), reverse=True)
    while a:
        d = a.pop(0)
        if d > len(a):
            return False
        for i in range(d):
            a[i] -= 1
            if a[i] < 0:
                return False
        a.sort(reverse=True)
    return True


def enum_realizations(deg):
    n = len(deg)
    d = list(deg)
    res = []

    def bt(u, v, edges):
        while u < n and d[u] == 0:
            u += 1
            v = u + 1
        if u == n:
            res.append(tuple(edges))
            return
        if v == n or d[u] > n - v:
            return
        if d[v] > 0:
            d[u] -= 1
            d[v] -= 1
            edges.append((u, v))
            bt(u, v + 1, edges)
            edges.pop()
            d[u] += 1
            d[v] += 1
        if d[u] <= n - 1 - v:
            bt(u, v + 1, edges)

    bt(0, 1, [])
    return res


def non_isolated_count(edges, n):
    deg = [0] * n
    for u, v in edges:
        deg[u] += 1
        deg[v] += 1
    return sum(1 for x in deg if x > 0), deg


def is_subgraph_of_c4(edges, n):
    """Exact check: edges fit inside a 4-cycle C_4 on <= 4 vertices."""
    if len(edges) > 4:
        return False
    noniso, deg = non_isolated_count(edges, n)
    if noniso > 4 or max(deg) > 2:
        return False
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    # Any simple graph on <= 4 vertices with max degree <= 2 and no triangle
    # is a subgraph of C_4 (list: empty, K_2, 2K_2, P_3, P_3+K_1, P_4, C_4).
    for u in range(n):
        nu = list(adj[u])
        for i in range(len(nu)):
            for j in range(i + 1, len(nu)):
                if nu[j] in adj[nu[i]]:
                    return False
    return True


def verify_complement_avoids(edges, n, m):
    """Check every m-vertex induced subgraph of H is NOT a subgraph of C_4."""
    verts = range(n)
    min_noniso = n
    for sub in itertools.combinations(verts, m):
        sset = set(sub)
        sub_edges = [(u, v) for u, v in edges if u in sset and v in sset]
        ni, _ = non_isolated_count(sub_edges, n)
        if ni < min_noniso:
            min_noniso = ni
        if is_subgraph_of_c4(sub_edges, n):
            return False, min_noniso
    return True, min_noniso


def suite_theorem1():
    m, n = 7, 8
    S = [6] * 6 + [5] * 2
    comp_S = [n - 1 - d for d in S]
    assert sorted(comp_S, reverse=True) == [2, 2, 1, 1, 1, 1, 1, 1]
    assert len(S) == n and min(S) > 0
    assert sum(S) == 46 and target_T(m, n) == 46
    assert havel_hakimi(S) and havel_hakimi(comp_S)

    reals = enum_realizations(sorted(comp_S, reverse=True))
    assert len(reals) == 180, f"expected 180 realizations, got {len(reals)}"
    global_min_ni = n
    for edges in reals:
        # Verify exact degree sequence of each realization
        _, deg = non_isolated_count(edges, n)
        assert sorted(deg, reverse=True) == [2, 2, 1, 1, 1, 1, 1, 1]
        avoids, min_ni = verify_complement_avoids(edges, n, m)
        assert avoids, f"found K_7-C_4 in complement of {edges}"
        if min_ni < global_min_ni:
            global_min_ni = min_ni
    assert global_min_ni == 5, f"expected min non-isolated == 5, got {global_min_ni}"
    print(f"SUITE 1 PASS: (m,n)=(7,8) S=(6^6,5^2) sum=T=46 reals=180 all_avoid=True min_noniso={global_min_ni}")


def suite_theorem2():
    # Degree-sum check for deleting 1 vertex from ANY (2^2, 1^6) realization
    for deg_v, e_rem, max_n2, expected_lb in [(2, 3, 1, 5), (1, 4, 2, 6)]:
        for n2 in range(max_n2 + 1):
            n1 = 2 * e_rem - 2 * n2
            assert n1 >= 0 and n1 + n2 >= expected_lb

    for m in range(7, 15):
        n = m + 1
        S = [m] * (m - 7) + [m - 1] * 6 + [m - 2] * 2
        T = target_T(m, n)
        assert len(S) == n and min(S) == m - 2 >= 5
        assert sum(S) == T and T % 2 == 0
        assert sum(S) == m * m + m - 10
        comp_S = sorted((n - 1 - d for d in S), reverse=True)
        assert comp_S == [2, 2] + [1] * 6 + [0] * (m - 7)
        assert havel_hakimi(S) and havel_hakimi(comp_S)
        # Explicit realization P_4 u 2K_2 u K_{m-7}^c
        edges = [(0, 1), (1, 2), (2, 3), (4, 5), (6, 7)]
        ni, deg = non_isolated_count(edges, n)
        assert ni == 8 and sorted(deg, reverse=True) == comp_S
        avoids, min_ni = verify_complement_avoids(edges, n, m)
        assert avoids and min_ni == 6
        # Second isomorphism type P_3 u P_3 u K_2 u K_{m-7}^c achieves min_noniso == 5
        edges2 = [(0, 1), (1, 2), (3, 4), (4, 5), (6, 7)]
        ni2, deg2 = non_isolated_count(edges2, n)
        assert ni2 == 8 and sorted(deg2, reverse=True) == comp_S
        avoids2, min_ni2 = verify_complement_avoids(edges2, n, m)
        assert avoids2 and min_ni2 == 5
    print("SUITE 2 PASS: Theorem 2 verified for m=7..14, n=m+1 (exact sum=T, positive, both iso types min_noniso=6,5)")


def suite_theorem3():
    checked = 0
    for r in range(1, 6):
        e_r = ((r + 1) * (r + 4)) // 2
        assert (r + 1) * (r + 4) == 2 * e_r
        assert e_r - r >= 4 and 2 * (e_r - r) >= 8
        m0 = r * r + 4 * r + 4
        for m in range(m0, m0 + 4):
            n = m + r
            assert n - 2 * e_r == m - m0 >= 0
            S = [n - 1] * (n - 2 * e_r) + [n - 2] * (2 * e_r)
            T = target_T(m, n)
            assert len(S) == n and min(S) == n - 2 >= 8
            assert sum(S) == T and T % 2 == 0
            assert sum(S) == n * (n - 1) - 2 * e_r
            comp_S = sorted((n - 1 - d for d in S), reverse=True)
            assert comp_S == [1] * (2 * e_r) + [0] * (n - 2 * e_r)
            assert havel_hakimi(S) and havel_hakimi(comp_S)
            checked += 1

    # Explicit exhaustive check of smallest instance (r, m, n) = (1, 9, 10), S = (8^10)
    m, n = 9, 10
    edges = [(2 * i, 2 * i + 1) for i in range(5)]
    avoids, min_ni = verify_complement_avoids(edges, n, m)
    assert avoids and min_ni == 8
    # Uniqueness of (1^10) up to isomorphism: 10 vertices of deg 1 -> 5 disjoint edges
    # (already immediate since max deg == 1, no vertex can share an incident edge).
    print(f"SUITE 3 PASS: Theorem 3 verified ({checked} triples r=1..5) and explicit (1,9,10) S=(8^10) min_noniso={min_ni}")


def partitions_desc(s, maxv):
    if s == 0:
        yield []
        return
    for x in range(min(s, maxv), 0, -1):
        for rest in partitions_desc(s - x, x):
            yield [x] + rest


def suite_remark_minimality():
    # n = m: complement has 4/2 = 2 edges -> always fits in C_4
    for m in range(4, 15):
        assert m * (m - 1) - target_T(m, m) == 4
    # n = m + 1 for m = 4, 5, 6: complement has 10/2 = 5 edges; verify no forced CE
    for m in [4, 5, 6]:
        n = m + 1
        assert n * (n - 1) - target_T(m, n) == 10
        forced = []
        for p in partitions_desc(10, min(5, n - 1)):
            if len(p) > n:
                continue
            deg = p + [0] * (n - len(p))
            reals = enum_realizations(deg)
            if reals and all(verify_complement_avoids(e, n, m)[0] for e in reals):
                forced.append((tuple(p), len(reals)))
        assert forced == [], f"unexpected forced CE at (m,n)=({m},{n}): {forced}"
    print("SUITE 4 PASS: minimality remark verified (n=m comp=2 edges; n=m+1 m=4,5,6 have 0 forced 5-edge CEs)")


def main():
    ast_audit(__file__)
    print("AST AUDIT PASS: stdlib-only, zero-float, zero-complex, zero-Div, zero-Pow, zero-pow")
    suite_theorem1()
    suite_theorem2()
    suite_theorem3()
    suite_remark_minimality()
    print("ALL 4 SUITES PASSED")


if __name__ == "__main__":
    main()
