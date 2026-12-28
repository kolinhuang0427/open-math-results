#!/usr/bin/env python3
"""Exact pure-integer counterexample verifier for
Jendrej-Oleszkiewicz-Wojtaszczyk (ToC 2015, v011a018) Question 6.12.

Strict AST audit: imports restricted to {ast, sys}, binary ops restricted to
{Add, Sub, Mult}, unary ops restricted to {Not, USub}, no AugAssign, no float/complex.

Verifies that A, B subset Z^6 (|A|=|B|=3, Delta=6) refute Question 6.12 in both
(R^6, l_inf) and (R^6, l_10) (and hence all (R^6, l_p) for p in [10, inf]):
  1. All 3 pairs in A and all 3 pairs in B have l_inf == 6 and sum(d^10) > 6^10.
  2. All 9 sums s_{3i+j} = a_i + b_j in A + B are distinct.
  3. All 7 pairs in {(0,8), (2,4), (1,3), (3,7), (5,7), (5,6), (1,6)} have
     l_inf == 5 < 6 and exact sum(d^10) < 6^10 = 60466176.
  4. Partition {0,8} U {2,4} U C5(1,3,7,5,6) bounds |C| <= 1+1+2 = 4 < 5.
  5. Exhaustive check over all C(9, 5) = 126 five-subsets of A + B finds 0
     6-separated subsets in l_inf and 0 in l_10.
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "sys"}
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    allowed_unaryops = (ast.Not, ast.USub)
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, "disallowed import: " + alias.name
        elif isinstance(node, ast.ImportFrom):
            assert False, "ImportFrom disallowed"
        elif isinstance(node, ast.BinOp):
            assert isinstance(node.op, allowed_binops), "disallowed binop: " + type(node.op).__name__
        elif isinstance(node, ast.UnaryOp):
            assert isinstance(node.op, allowed_unaryops), "disallowed unaryop: " + type(node.op).__name__
        elif isinstance(node, ast.AugAssign):
            assert False, "AugAssign disallowed"
        elif isinstance(node, ast.Constant):
            assert not isinstance(node.value, (float, complex)), "float/complex disallowed"
    return nodes


def iabs(x):
    return -x if x < 0 else x


def pow10(x):
    x2 = x * x
    x4 = x2 * x2
    return x4 * x4 * x2


def linf_dist(u, v):
    best = 0
    for k in range(6):
        d = iabs(u[k] - v[k])
        if d > best:
            best = d
    return best


def l10_pow_dist(u, v):
    acc = 0
    for k in range(6):
        acc = acc + pow10(u[k] - v[k])
    return acc


def main():
    nodes = ast_self_audit(__file__)
    delta = 6
    delta10 = pow10(delta)
    assert delta10 == 60466176

    A = [
        (0, 0, 0, 0, 0, 0),
        (-6, -3, -3, -2, 2, -1),
        (-3, -6, 3, -1, 1, -2),
    ]
    B = [
        (0, 0, 0, 0, 0, 0),
        (-1, -1, -1, -6, -3, 3),
        (-2, 1, 1, -4, -6, -3),
    ]
    assert len(A) == 3 and len(B) == 3

    # 1. Verify A and B are 6-separated in both l_inf and l_10
    for i in range(3):
        for j in range(i + 1, 3):
            assert linf_dist(A[i], A[j]) == delta
            assert linf_dist(B[i], B[j]) == delta
            assert l10_pow_dist(A[i], A[j]) > delta10
            assert l10_pow_dist(B[i], B[j]) > delta10

    # 2. Construct all 9 elements of A + B and verify distinctness
    S = []
    for i in range(3):
        for j in range(3):
            S.append(tuple(A[i][k] + B[j][k] for k in range(6)))
    assert len(set(S)) == 9

    # 3. Verify the 7 close pairs in both l_inf and l_10
    close_edges = [(0, 8), (2, 4), (1, 3), (3, 7), (5, 7), (5, 6), (1, 6)]
    l10_vals = []
    for u, v in close_edges:
        assert linf_dist(S[u], S[v]) == 5
        assert linf_dist(S[u], S[v]) < delta
        d10 = l10_pow_dist(S[u], S[v])
        assert d10 < delta10
        l10_vals.append(d10)

    # 4. Verify partition {0,8} U {2,4} U C5(1,3,7,5,6)
    e_set = set()
    for u, v in close_edges:
        e_set.add((u, v) if u < v else (v, u))
    assert set([0, 8, 2, 4, 1, 3, 7, 5, 6]) == set(range(9))
    cyc = [1, 3, 7, 5, 6]
    for idx in range(5):
        a = cyc[idx]
        b = cyc[idx + 1 if idx < 4 else 0]
        assert ((a, b) if a < b else (b, a)) in e_set

    # 5. Exhaustive check over all C(9, 5) = 126 five-subsets of A + B
    checked5 = 0
    for i0 in range(9):
        for i1 in range(i0 + 1, 9):
            for i2 in range(i1 + 1, 9):
                for i3 in range(i2 + 1, 9):
                    for i4 in range(i3 + 1, 9):
                        checked5 = checked5 + 1
                        sub = (i0, i1, i2, i3, i4)
                        ok_inf = True
                        ok_10 = True
                        for a in range(5):
                            for b in range(a + 1, 5):
                                if linf_dist(S[sub[a]], S[sub[b]]) < delta:
                                    ok_inf = False
                                if l10_pow_dist(S[sub[a]], S[sub[b]]) < delta10:
                                    ok_10 = False
                        assert not ok_inf
                        assert not ok_10
    assert checked5 == 126

    # Also witness max |C| = 4 is achieved by {0, 2, 1, 7}
    wit = (0, 2, 1, 7)
    for a in range(4):
        for b in range(a + 1, 4):
            assert linf_dist(S[wit[a]], S[wit[b]]) >= delta
            assert l10_pow_dist(S[wit[a]], S[wit[b]]) >= delta10

    print(
        "AST_SELF_AUDIT=PASS nodes=" + str(nodes)
        + " | DELTA=" + str(delta)
        + " | DELTA10=" + str(delta10)
        + " | CLOSE_EDGES=" + str(len(close_edges))
        + " | MAX_CLOSE_L10=" + str(max(l10_vals))
        + " | CHECKED_5SUBSETS=" + str(checked5)
        + " | WITNESS_4={0,2,1,7}"
    )
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
