"""Pure-stdlib exact zero-float verifier for targets/lai-0409466-km-minus-pk-graphic.

Verifies our disproof of Chunhui Lai's Conjecture (arXiv:math/0409466v2, L221-222):
  sigma(K_m - P_k, n) = (2m - 6)n - (m - 3)(m - 2) + 2  for n >= m >= k + 1 >= 4.
"""

import ast
import itertools
import sys


def target_T(m, n):
    return (2 * m - 6) * n - (m - 3) * (m - 2) + 2


def is_subgraph_of_Pk(n_verts, edges, k):
    """Exact check: does simple graph (0..n_verts-1, edges) embed as a subgraph of P_k
    (path with k edges and k + 1 vertices)?"""
    if len(edges) > k:
        return False
    if not edges:
        return True
    adj = {}
    for u, v in edges:
        if u == v:
            raise ValueError("self-loop")
        adj.setdefault(u, set()).add(v)
        adj.setdefault(v, set()).add(u)
    for u, nbs in adj.items():
        if len(nbs) > 2:
            return False
    seen = set()
    total_non_iso = 0
    for start in adj:
        if start in seen:
            continue
        comp = set()
        stack = [start]
        seen.add(start)
        while stack:
            x = stack.pop()
            comp.add(x)
            for y in adj[x]:
                if y not in seen:
                    seen.add(y)
                    stack.append(y)
        deg_sum = sum(len(adj[x]) for x in comp)
        # Connected simple graph with deg <= 2 is a path iff deg_sum == 2*(|comp| - 1)
        if deg_sum != 2 * (len(comp) - 1):
            return False
        total_non_iso += len(comp)
    return total_non_iso <= k + 1


def has_Km_minus_Pk_in_complement(n, comp_edges, m, k):
    """True iff G = K_n - comp_edges contains K_m - P_k as a subgraph."""
    for sub in itertools.combinations(range(n), m):
        sset = set(sub)
        sub_edges = [(u, v) for (u, v) in comp_edges if u in sset and v in sset]
        if is_subgraph_of_Pk(m, sub_edges, k):
            return True
    return False


def enumerate_realizations(deg_seq):
    """Exhaustively enumerate ALL labeled simple graphs on n vertices with exact degree sequence deg_seq."""
    n = len(deg_seq)
    if sum(deg_seq) % 2 != 0:
        return
    rem = list(deg_seq)
    edges = []

    def bt(u):
        while u < n and rem[u] == 0:
            u += 1
        if u == n:
            yield tuple(edges)
            return
        need = rem[u]
        cands = [v for v in range(u + 1, n) if rem[v] > 0]
        if len(cands) < need:
            return
        for comb in itertools.combinations(cands, need):
            rem[u] = 0
            for v in comb:
                rem[v] -= 1
                edges.append((u, v))
            yield from bt(u + 1)
            for v in comb:
                edges.pop()
                rem[v] += 1
            rem[u] = need

    yield from bt(0)


def check_sequence_fails_all_realizations(m, k, n, deg_seq):
    assert n >= m >= k + 1 >= 4
    assert len(deg_seq) == n
    assert sum(deg_seq) == target_T(m, n)
    comp_deg = tuple(n - 1 - d for d in deg_seq)
    count = 0
    for comp_edges in enumerate_realizations(comp_deg):
        count += 1
        # Confirm exact degree sequence of G = K_n - comp_edges
        d_check = [n - 1] * n
        for u, v in comp_edges:
            assert 0 <= u < v < n
            d_check[u] -= 1
            d_check[v] -= 1
        assert tuple(d_check) == deg_seq
        if has_Km_minus_Pk_in_complement(n, comp_edges, m, k):
            raise AssertionError(f"Found K_{m}-P_{k} realization for {deg_seq}: {comp_edges}")
    assert count > 0, f"Sequence {deg_seq} is not graphical!"
    return count


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=path)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            assert tname not in ("float", "complex"), f"Forbidden constant type {tname}"
        if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Div, ast.Pow)):
            raise AssertionError(f"Forbidden binary op {type(node.op).__name__} at line {node.lineno}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("pow", "float", "complex", "eval", "exec"):
            raise AssertionError(f"Forbidden call {node.func.id} at line {node.lineno}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in ("ast", "itertools", "sys"), f"Forbidden import {alias.name}"
        if isinstance(node, ast.ImportFrom):
            raise AssertionError(f"Forbidden from-import {node.module}")
    print("AST self-audit: PASS (stdlib-only, zero float/complex/Div/Pow/pow)")


def main():
    ast_self_audit(__file__)

    # 1. Negative sanity check: is_subgraph_of_Pk correctly distinguishes P_3, 3K_2, P_2+K_2, P_2+K_2 in P_4
    assert is_subgraph_of_Pk(4, [(0, 1), (1, 2), (2, 3)], 3) is True       # P_3 <= P_3
    assert is_subgraph_of_Pk(6, [(0, 1), (2, 3), (4, 5)], 3) is False      # 3K_2 !<= P_3
    assert is_subgraph_of_Pk(5, [(0, 1), (1, 2), (3, 4)], 3) is False      # P_2 + K_2 !<= P_3
    assert is_subgraph_of_Pk(5, [(0, 1), (1, 2), (3, 4)], 4) is True       # P_2 + K_2 <= P_4
    assert is_subgraph_of_Pk(3, [(0, 1), (1, 2), (0, 2)], 3) is False      # K_3 !<= P_3
    assert is_subgraph_of_Pk(8, [(0, 1), (2, 3), (4, 5), (6, 7)], 6) is False  # 4K_2 !<= P_6
    print("Sanity checks on is_subgraph_of_Pk: PASS")

    # 2. Theorem 1: exhaustive check over ALL labeled realizations of (m,k,n)=(7,3,8), S=(6^6,5^2)
    c1 = check_sequence_fails_all_realizations(7, 3, 8, (6, 6, 6, 6, 6, 6, 5, 5))
    print(f"Theorem 1 (m=7,k=3,n=8, S=(6^6,5^2), T=46): ALL {c1} labeled realizations fail K_7 - P_3!")

    # 3. Also check (m,k,n)=(7,3,9), S=(6^9), T=54 (Remark)
    c2 = check_sequence_fails_all_realizations(7, 3, 9, (6, 6, 6, 6, 6, 6, 6, 6, 6))
    print(f"Remark (m=7,k=3,n=9, S=(6^9), T=54): ALL {c2} labeled realizations fail K_7 - P_3!")

    # 4. Also check (m,k,n)=(8,3,9), S=(8,7^6,6^2), T=62 (Theorem 2 at m=8)
    c3 = check_sequence_fails_all_realizations(8, 3, 9, (8, 7, 7, 7, 7, 7, 7, 6, 6))
    print(f"Theorem 2 (m=8,k=3,n=9, S=(8,7^6,6^2), T=62): ALL {c3} labeled realizations fail K_8 - P_3!")

    # 5. Also check smallest Theorem 3 unique-realization instance: (r=1, k=6, m=9, n=10), S=(8^10), T=80
    comp_5K2 = [(0, 1), (2, 3), (4, 5), (6, 7), (8, 9)]
    assert sum((8,) * 10) == target_T(9, 10) == 80
    assert has_Km_minus_Pk_in_complement(10, comp_5K2, 9, 6) is False
    assert has_Km_minus_Pk_in_complement(10, comp_5K2, 9, 3) is False
    print("Theorem 3 (r=1, k=3..6, m=9, n=10, S=(8^10), T=80, unique F=5K_2): FAIL verified!")

    # 6. Exact integer identity checks for Theorem 2 (m=7..100), Theorem 3 (r=1..20, all valid k, m=r^2+4r+4..r^2+4r+10),
    #    and Remark 2-regular family (r=2..20)
    t2_checked = 0
    for m in range(7, 101):
        n = m + 1
        T = target_T(m, n)
        seq_sum = (m - 7) * m + 6 * (m - 1) + 2 * (m - 2)
        assert seq_sum == T
        assert n * (n - 1) - T == 10
        assert (m - 7) + 6 + 2 == n
        assert n >= m >= 4
        t2_checked += 1

    t3_checked = 0
    for r in range(1, 21):
        two_er = (r + 1) * (r + 4)
        assert two_er % 2 == 0
        er = two_er // 2
        k_max = r * r + 3 * r + 2
        m_min = r * r + 4 * r + 4
        assert k_max % 2 == 0
        assert 2 * (er - r) == r * r + 3 * r + 4 > k_max + 1
        for m in range(m_min, m_min + 7):
            n = m + r
            T = target_T(m, n)
            assert n - two_er >= 0
            assert (n - two_er) * (n - 1) + two_er * (n - 2) == T
            assert n * (n - 1) - T == two_er
            assert n >= m >= k_max + 1 >= 4
            t3_checked += 1

    rem_checked = 0
    for r in range(2, 21):
        two_er = (r + 1) * (r + 4)
        er = two_er // 2
        m_min = (r * r + 3 * r + 4) // 2
        assert (r * r + 3 * r + 4) % 2 == 0
        assert er >= 3
        k_max = (r * r + r + 2) // 2
        assert (r * r + r + 2) % 2 == 0
        assert er - 2 * r == (r * r + r + 4) // 2 > k_max
        assert (r * r + r + 4) % 2 == 0
        for m in range(m_min, m_min + 5):
            n = m + r
            T = target_T(m, n)
            assert n >= er
            assert (n - er) * (n - 1) + er * (n - 3) == T
            assert n * (n - 1) - T == two_er
            assert n >= m >= k_max + 1 >= 4
            rem_checked += 1

    # 7. Sanity check that (6,3,7) with d=(5^4,4^3) and (7,4,8) with d=(6^6,5^2) DO have realizations (non-vacuous boundary!)
    assert has_Km_minus_Pk_in_complement(7, [(0, 1), (0, 3), (1, 4), (2, 5), (2, 6)], 6, 3) is True
    assert has_Km_minus_Pk_in_complement(8, [(0, 2), (0, 3), (1, 5), (1, 4), (6, 7)], 7, 4) is True
    print(f"Exact identities: Thm2={t2_checked}, Thm3={t3_checked}, Remark={rem_checked}, boundary-pos=PASS")
    print("ALL VERIFICATION SUITES PASS.")


if __name__ == "__main__":
    main()
