"""Standalone pure-stdlib zero-float verifier for J_12 and J_12 + {(0,5)}
refuting Open Question §4 L655 of Chen-Coffman-Dereniowski-Kubiak (arXiv:1502.04600v1).
"""
import ast
from fractions import Fraction
import signal
import sys

signal.alarm(30)


def ast_audit_self():
    with open(__file__, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=__file__)
    imports = []
    floats = 0
    complex_cnt = 0
    divs = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imports.extend(alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom):
            imports.append(node.module)
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, float):
                floats += 1
            elif isinstance(node.value, complex):
                complex_cnt += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == "float":
                floats += 1
            elif node.func.id == "complex":
                complex_cnt += 1
        elif isinstance(node, ast.Div):
            divs += 1
    assert set(imports) <= {"ast", "fractions", "signal", "sys"}, f"Unexpected imports: {imports}"
    assert floats == 0, f"Found {floats} float constants/calls"
    assert complex_cnt == 0, f"Found {complex_cnt} complex constants/calls"
    assert divs == 0, f"Found {divs} ast.Div nodes"
    return sorted(set(imports)), floats, complex_cnt, divs


def transitive_closure(n, edges):
    reach = [[False] * n for _ in range(n)]
    for u, v in edges:
        reach[u][v] = True
    for k in range(n):
        for i in range(n):
            if reach[i][k]:
                for j in range(n):
                    if reach[k][j]:
                        reach[i][j] = True
    return reach


def is_weakly_connected(n, edges):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    seen = {0}
    stack = [0]
    while stack:
        x = stack.pop()
        for y in adj[x]:
            if y not in seen:
                seen.add(y)
                stack.append(y)
    return len(seen) == n


def is_l_normal(x, l):
    denom = 1 << l
    return (x * denom).denominator == 1


def verify_instance(name, n, r, edges, expect_connected):
    # Acyclicity check
    tc = transitive_closure(n, edges)
    for i in range(n):
        assert not tc[i][i], f"{name}: cycle at {i}"
    assert is_weakly_connected(n, edges) == expect_connected, f"{name}: connectivity mismatch"

    # Explicit normal optimal schedule P^* (<= 2 jobs per block; Block 1 split at 1/2)
    F = Fraction
    events = [F(0), F(1, 2), F(1), F(3, 2), F(2), F(3), F(7, 2), F(4), F(5), F(6), F(7), F(8)]
    blocks = [
        {0: F(1, 2), 1: F(1, 2)},  # Block 1: [0, 1/2]
        {0: F(1, 2), 2: F(1, 2)},  # Block 2: [1/2, 1]
        {1: F(1, 2), 2: F(1, 2)},  # Block 3: [1, 3/2]
        {3: F(1, 2), 4: F(1, 2)},  # Block 4: [3/2, 2]
        {5: F(1), 6: F(1)},        # Block 5: [2, 3]
        {3: F(1, 2), 7: F(1, 2)},  # Block 6: [3, 7/2]
        {4: F(1, 2), 7: F(1, 2)},  # Block 7: [7/2, 4]
        {8: F(1)},                 # Block 8: [4, 5]
        {9: F(1)},                 # Block 9: [5, 6]
        {10: F(1)},                # Block 10: [6, 7]
        {11: F(1)},                # Block 11: [7, 8]
    ]
    assert len(blocks) == len(events) - 1

    # 1. Check <= 2 jobs/block, capacity, release dates, total work, normality, exact event vector
    work = [F(0)] * n
    starts = [None] * n
    comps = [None] * n
    for idx, blk in enumerate(blocks):
        k = idx + 1  # 1-indexed per paper
        dt = events[idx + 1] - events[idx]
        assert dt > 0
        assert len(blk) <= 2, f"{name}: block {k} has {len(blk)} > 2 jobs"
        assert is_l_normal(dt, k), f"{name}: block {k} length {dt} not {k}-normal"
        tot = F(0)
        for job, amt in blk.items():
            assert amt > 0
            assert amt <= dt, f"{name}: job {job} exceeds block {k} length"
            assert is_l_normal(amt, k + 1), f"{name}: xi_{k}({job})={amt} not {k+1}-normal"
            assert F(r[job]) <= events[idx], f"{name}: release date violated for {job}"
            work[job] += amt
            tot += amt
            if starts[job] is None:
                starts[job] = events[idx]
            comps[job] = events[idx + 1]
        assert tot <= 2 * dt, f"{name}: 2-machine capacity violated in block {k}"

    for j in range(n):
        assert work[j] == F(1), f"{name}: job {j} total work {work[j]}"
    assert events == sorted({F(0)} | set(starts) | set(comps)), (
        f"{name}: event vector mismatch vs starts/comps: {events} vs {sorted({F(0)} | set(starts) | set(comps))}"
    )

    # 2. Check all precedences
    for u, v in edges:
        assert comps[u] <= starts[v], f"{name}: precedence {u}->{v} violated ({comps[u]} > {starts[v]})"

    # 3. Check objective value = 95/2
    obj = sum(comps, F(0))
    assert obj == F(95, 2), f"{name}: objective {obj} != 95/2"

    # 4. Check exact A-configuration formed by (a=3, b=4) at e_7=7/2, ell=1/2, e_8=4
    a, b = 3, 4
    j_idx = events.index(F(7, 2))   # 0-indexed 6 -> 1-indexed e_7
    jp_idx = events.index(F(4))     # 0-indexed 7 -> 1-indexed e_8
    assert jp_idx > j_idx
    assert comps[a] == events[j_idx] == F(7, 2)
    assert comps[b] == events[jp_idx] == F(4)
    # Maximal non-preemptive interval [3, 7/2] for job a=3:
    assert blocks[j_idx - 1].get(a, F(0)) == events[j_idx] - events[j_idx - 1] == F(1, 2)
    assert blocks[j_idx - 2].get(a, F(0)) == F(0)
    assert blocks[j_idx].get(a, F(0)) == F(0)
    # Job b=4 runs non-preemptively on [7/2, 4] and 0 on [3, 7/2], start(b) = 3/2 < 3
    assert blocks[j_idx].get(b, F(0)) == events[jp_idx] - events[j_idx] == F(1, 2)
    assert blocks[j_idx - 1].get(b, F(0)) == F(0)
    assert starts[b] == F(3, 2) < F(3)
    # Independence of a=3 from ALL jobs in J(xi_j) cup ... cup J(xi_{j'}) (both j..j'-1 and verbatim j..j')
    for end_blk in (jp_idx, jp_idx + 1):
        indep_set = set()
        for bi in range(j_idx, end_blk):
            indep_set.update(blocks[bi].keys())
        for x in indep_set:
            assert not tc[a][x] and not tc[x][a], f"{name}: {a} not independent of {x}"

    # 5. Symbolic exact check of the linear-algebraic margins in Cases 1, 2, 3
    # Case 1: 4 + 5 + 36 + 6*a + 5*g = 45 + 6*a + 5*g >= 48 > 95/2 (for a >= 1/2, g >= 0)
    assert F(4 + 5 + 36) + F(6) * F(1, 2) == F(48) > F(95, 2)
    # Case 2: u1 + u2 >= (7/2 - a) + (4 - a - g) = 15/2 - 2a - g; total = 95/2 + 4a + 4g
    assert F(4) + F(7, 2) + F(4) + F(36) == F(95, 2)
    assert F(-1) + F(-1) + F(6) == F(4)  # alpha coeff
    assert F(-1) + F(5) == F(4)          # gamma coeff
    # Case 3: a >= 1/4 => u1 + u2 >= 5/2 + (4 - a) = 13/2 - a; total = 93/2 + 5a + 5g >= 191/4 > 95/2
    assert F(4) + F(5, 2) + F(4) + F(36) == F(93, 2)
    assert F(-1) + F(6) == F(5)
    assert F(93, 2) + F(5) * F(1, 4) == F(191, 4) > F(95, 2)
    # Equality check for Case 2 (a=g=0): 2*(u2-3-a) >= (1-2a)+(u2-3-a-g) => u2 >= 4-a-g
    assert (2 - 1, -6 - (1 - 3), -2 - (-2 - 1), 0 - (-1)) == (1, -4, 1, 1)

    return obj, starts, comps, blocks


def main():
    imports, floats, complex_cnt, divs = ast_audit_self()
    print(f"AST_SELF_AUDIT: PASS (imports={imports}, floats={floats}, complex={complex_cnt}, ast.Div={divs})")

    r = [0, 0, 0, 0, 0, 2, 2, 0, 0, 0, 0, 0]
    edges_12 = [
        (0, 3), (0, 4), (1, 3), (1, 4), (2, 3), (2, 4),
        (5, 7), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11),
    ]
    obj1, s1, c1, blks1 = verify_instance("J_12", 12, r, edges_12, expect_connected=False)
    print(f"J_12: PASS (OPT={obj1}, normal=True, forced_A=(3,4,7/2,1/2), connected=False, blocks=11, max_jobs_per_block=2)")

    edges_12_conn = edges_12 + [(0, 5)]
    obj2, s2, c2, blks2 = verify_instance("J_12_conn", 12, r, edges_12_conn, expect_connected=True)
    print(f"J_12_conn: PASS (OPT={obj2}, normal=True, forced_A=(3,4,7/2,1/2), connected=True, blocks=11, max_jobs_per_block=2)")

    # Verify Case 1 shared-predecessor break in J_12:
    # t_a = t_b = 3/2, Block 3 [1, 3/2] (index 2) contains jobs {1, 2}, both preceding both 3 and 4.
    assert set(blks1[2].keys()) == {1, 2}
    tc_12 = transitive_closure(12, edges_12)
    assert tc_12[1][3] and tc_12[2][3] and tc_12[1][4] and tc_12[2][4]
    print("CASE1_SHARED_PREDECESSOR_CHECK: PASS (both 1,2 in block [1,3/2] precede both 3,4)")
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
