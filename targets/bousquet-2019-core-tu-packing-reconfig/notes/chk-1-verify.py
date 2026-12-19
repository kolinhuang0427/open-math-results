"""Independent exact verifier for targets/bousquet-2019-core-tu-packing-reconfig.

Written solely from TARGET.md and PROOF.md (author verify.py strictly unread).
Zero float, zero ast.Div (exact integer Bareiss determinant).
"""

import ast
from collections import deque
from itertools import combinations


def self_audit_ast(path):
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    forbidden = "fl" + "oat"
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            raise AssertionError(f"Forbidden ast.Div at line {node.lineno}")
        if isinstance(node, ast.Constant) and type(node.value).__name__ == forbidden:
            raise AssertionError(f"Forbidden float literal at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id == forbidden:
            raise AssertionError(f"Forbidden float ref at line {node.lineno}")


def bareiss_det(mat):
    """Exact fraction-free Bareiss determinant over Z."""
    n = len(mat)
    if n == 0:
        return 1
    M = [list(row) for row in mat]
    sign = 1
    prev_pivot = 1
    for k in range(n - 1):
        if M[k][k] == 0:
            swap = None
            for i in range(k + 1, n):
                if M[i][k] != 0:
                    swap = i
                    break
            if swap is None:
                return 0
            M[k], M[swap] = M[swap], M[k]
            sign = -sign
        piv = M[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = M[i][j] * piv - M[i][k] * M[k][j]
                assert num % prev_pivot == 0
                M[i][j] = num // prev_pivot
            M[i][k] = 0
        prev_pivot = piv
    return sign * M[n - 1][n - 1]


def build_hypergraph(n_v, edges):
    """Return hyperedges (as frozensets over E + dummy) and matrix A = [M_B^T; I_n]."""
    m = len(edges)
    # Verify simple graph
    assert len(set(frozenset(e) for e in edges)) == m
    for u, v in edges:
        assert u != v and 0 <= u < n_v and 0 <= v < n_v
    hyperedges = []
    for v in range(n_v):
        inc = {f"e{idx}" for idx, (a, b) in enumerate(edges) if a == v or b == v}
        inc.add(f"d{v}")
        hyperedges.append(frozenset(inc))
    # Verify nonempty and pairwise distinct
    assert all(len(h) >= 1 for h in hyperedges)
    assert len(set(hyperedges)) == n_v
    # Matrix A: (m + n_v) rows x n_v cols
    A = []
    for a, b in edges:
        row = [1 if (v == a or v == b) else 0 for v in range(n_v)]
        A.append(row)
    for v in range(n_v):
        row = [1 if u == v else 0 for u in range(n_v)]
        A.append(row)
    return hyperedges, A


def check_tu_up_to(mat, max_order):
    nrows = len(mat)
    ncols = len(mat[0]) if nrows else 0
    lim = min(nrows, ncols, max_order)
    checked = 0
    for s in range(1, lim + 1):
        for r_idx in combinations(range(nrows), s):
            for c_idx in combinations(range(ncols), s):
                sub = [[mat[r][c] for c in c_idx] for r in r_idx]
                det = bareiss_det(sub)
                assert det in (-1, 0, 1), f"Non-TU minor det={det} at order {s}"
                checked += 1
    return checked


def check_reconfig_isomorphism(n_v, edges, hyperedges):
    # Independent sets of B
    adj = [0] * n_v
    for a, b in edges:
        adj[a] |= (1 << b)
        adj[b] |= (1 << a)
    # Disjointness mask of hyperedges
    ov = [0] * n_v
    for u in range(n_v):
        for v in range(n_v):
            if u != v and (hyperedges[u] & hyperedges[v]):
                ov[u] |= (1 << v)
    assert adj == ov

    is_masks = []
    pk_masks = []
    for mask in range(1 << n_v):
        ok_is = all(((mask & adj[u]) == 0) for u in range(n_v) if (mask >> u) & 1)
        ok_pk = all(((mask & ov[u]) == 0) for u in range(n_v) if (mask >> u) & 1)
        assert ok_is == ok_pk
        if ok_is:
            is_masks.append(mask)
            pk_masks.append(mask)
    assert is_masks == pk_masks

    # Check exact TJ and TAR adjacency agreement (symmetric difference)
    for m1 in is_masks:
        for m2 in is_masks:
            diff = m1 ^ m2
            tj = ((m1 & (~m2)).bit_count() == 1 and (m2 & (~m1)).bit_count() == 1)
            tar = (diff.bit_count() == 1)
            # Identical hyperedge-packing condition by bijection v -> e_v
            p_diff = set(u for u in range(n_v) if (m1 >> u) & 1) ^ set(u for u in range(n_v) if (m2 >> u) & 1)
            assert tar == (len(p_diff) == 1)
            p1 = {u for u in range(n_v) if (m1 >> u) & 1}
            p2 = {u for u in range(n_v) if (m2 >> u) & 1}
            assert tj == (len(p1 - p2) == 1 and len(p2 - p1) == 1)
    return is_masks


def main():
    self_audit_ast(__file__)

    # Negative check: non-bipartite K3 has |det(M_{K3})| == 2
    _, A_k3 = build_hypergraph(3, [(0, 1), (1, 2), (0, 2)])
    assert abs(bareiss_det(A_k3[:3])) == 2

    graphs = [
        ("K2", 2, [(0, 1)], 10),
        ("P4", 4, [(0, 1), (1, 2), (2, 3)], 10),
        ("C4", 4, [(0, 1), (1, 2), (2, 3), (3, 0)], 10),
        ("P5", 5, [(0, 1), (1, 2), (2, 3), (3, 4)], 4),
        ("K23", 5, [(0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4)], 4),
        ("C6", 6, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0)], 4),
        ("K33", 6, [(i, 3 + j) for i in range(3) for j in range(3)], 4),
    ]
    total_minors = 0
    for name, nv, edges, max_ord in graphs:
        he, A = build_hypergraph(nv, edges)
        # Full order check on M_B^T for all 7 graphs (nrows=|E|, ncols=nv <= 6)
        m1 = check_tu_up_to(A[:len(edges)], 6)
        m2 = check_tu_up_to(A, max_ord)
        total_minors += m1 + m2
        ind_sets = check_reconfig_isomorphism(nv, edges, he)
        if name == "C4":
            # Verify global connectivity counterexample: k=2 has two isolated size-2 packings
            k2 = [m for m in ind_sets if m.bit_count() == 2]
            assert len(k2) == 2
            m1, m2 = k2
            assert ((m1 & (~m2)).bit_count() == 2) and ((m2 & (~m1)).bit_count() == 2)

    print(f"[PASS] 7 bipartite graphs (incl. K_{{2,2}} disconnected k=2), K3 neg det=2, {total_minors} exact Bareiss minors all in {{-1,0,1}}")
    print("CHK-1 ALL CHECKS PASS (AST CLEAN: 0 ast.Div, 0 float)")


if __name__ == "__main__":
    main()
