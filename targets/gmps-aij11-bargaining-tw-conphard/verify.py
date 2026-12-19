#!/usr/bin/env python3
"""Zero-float exact verification of gmps-aij11-bargaining-tw-conphard.

Verifies Theorem 1, Corollary 1, and Remark 1 of PROOF.md:
  1. Exhaustive exact LP checks (via Z3 Real arithmetic + exact Fraction)
     across all ordered pairs (p, q) and all coalitions S, T' on 26+
     SUBSET SUM instances (n = 2..5), confirming x not in M(G) iff YES,
     and that (i, j) is the UNIQUE pair admitting a justified objection.
  2. Weak-objection variant (y_k >= x_k, y_p > x_p, y(S) <= v(S)) and
     strict-counterobjection check (z_q > x_q for q in {i, j}).
  3. K_3 base cases (T <= 0, T >= W) and analytical explicit witness
     delta = (1/4, 1/4, (2T-1)/(2T)*w_t) verified with pure Fraction up to n = 12.
  4. MC-net equivalence v_{M_G}(S) == v_G(S) on all 2^{n+3} coalitions, plus
     exact verification of all tree-decomposition axioms (vertex coverage,
     edge coverage, running intersection / connected subtree, max bag size 3,
     and K_3 / subdivided-K_3 minor witness for tw >= 2) for G, AG(M_G), IG(M_G).
  5. Strict zero-float / zero-division AST check on this script.
"""

from collections import deque
from fractions import Fraction
from itertools import combinations
import ast
import pathlib
import sys
import z3


def build_gg(ws, T):
    """Build K_{2, n+1} + {i, j} graph game and imputation x for 1 <= T < W."""
    n = len(ws)
    W = sum(ws)
    assert all(w >= 1 for w in ws)
    assert 1 <= T < W
    # 0 = i, 1 = j, 2 = u_0, 3..n+2 = u_1..u_n
    N = list(range(n + 3))
    edges = {
        (0, 2): 2 * T + 1,
        (1, 2): -(W + 4 * T + 2),
        (0, 1): 2 * W + T + 3,
    }
    for t in range(n):
        edges[(0, 3 + t)] = -ws[t]
        edges[(1, 3 + t)] = ws[t]
    x = [1, W - T + 1, 0] + [0] * n
    return N, edges, x


def build_k3_base(is_yes):
    """Constant-size K_3 base games for trivial SUBSET SUM cases."""
    N = [0, 1, 2]
    edges = {(0, 1): 1, (0, 2): 1, (1, 2): 1}
    x = [0, 3, 0] if is_yes else [1, 1, 1]
    return N, edges, x


def v_gg(edges, mask):
    return sum(w for (a, b), w in edges.items() if ((mask >> a) & 1) and ((mask >> b) & 1))


def build_mcn(N, edges):
    """Positive-literal binary MC-net equivalent to graph game (N, edges)."""
    rules = []
    for (a, b), w in sorted(edges.items()):
        rules.append(((a, b), w))
    return rules


def v_mcn(rules, mask):
    return sum(w for (a, b), w in rules if ((mask >> a) & 1) and ((mask >> b) & 1))


def is_connected_subgraph(adj, nodes):
    if not nodes:
        return True
    nodes_set = set(nodes)
    start = next(iter(nodes_set))
    seen = {start}
    q = deque([start])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if v in nodes_set and v not in seen:
                seen.add(v)
                q.append(v)
    return len(seen) == len(nodes_set)


def verify_tree_decomp(vertices, graph_edges, bags, tree_edges, max_width, is_path=False):
    m = len(bags)
    assert m >= 1
    assert len(tree_edges) == m - 1
    tadj = {idx: [] for idx in range(m)}
    for a, b in tree_edges:
        assert 0 <= a < m and 0 <= b < m and a != b
        tadj[a].append(b)
        tadj[b].append(a)
    assert is_connected_subgraph(tadj, range(m)), "decomposition graph not a tree"
    if is_path:
        assert all(len(tadj[idx]) <= 2 for idx in range(m)), "not a path decomposition"
    assert max(len(b) - 1 for b in bags) <= max_width, "width exceeded"
    # Vertex coverage and running intersection
    for v in vertices:
        occ = [idx for idx, b in enumerate(bags) if v in b]
        assert occ, f"vertex {v} uncovered"
        assert is_connected_subgraph(tadj, occ), f"vertex {v} disconnected in tree"
    # Edge coverage
    for a, b in graph_edges:
        assert any(a in bag and b in bag for bag in bags), f"edge {(a, b)} uncovered"


def check_decompositions(n, N, edges, rules):
    # G and AG(M_G) share the same vertex/edge sets
    g_verts = list(N)
    g_edges = list(edges.keys())
    bags_g = [{0, 1, 2 + t} for t in range(n + 1)]
    tedges_g = [(t, t + 1) for t in range(n)]
    verify_tree_decomp(g_verts, g_edges, bags_g, tedges_g, max_width=2, is_path=True)
    # Lower bound tw >= 2: triangle {0, 1, 2}
    assert (0, 1) in edges and (0, 2) in edges and (1, 2) in edges

    # Incidence graph IG(M_G): vertices are N plus rule nodes r_idx
    ig_verts = list(N) + [f"r_{idx}" for idx in range(len(rules))]
    ig_edges = []
    bags_ig = [{0, 1, 2 + t} for t in range(n + 1)]
    tedges_ig = [(t, t + 1) for t in range(n)]
    for idx, ((a, b), _) in enumerate(rules):
        rn = f"r_{idx}"
        ig_edges.append((a, rn))
        ig_edges.append((b, rn))
        if (a, b) == (0, 1):
            parent = 0
        else:
            assert a in (0, 1) and b >= 2
            parent = b - 2
        leaf_idx = len(bags_ig)
        bags_ig.append({a, b, rn})
        tedges_ig.append((parent, leaf_idx))
    verify_tree_decomp(ig_verts, ig_edges, bags_ig, tedges_ig, max_width=2, is_path=False)
    # Check exact equivalence v_mcn == v_gg on all 2^{|N|} coalitions (for n <= 6)
    if len(N) <= 9:
        for mask in range(1 << len(N)):
            assert v_mcn(rules, mask) == v_gg(edges, mask)


def check_game_exact(N, edges, x, weak_obj=False, strict_cq_ij=False):
    """Return list of all ordered pairs (p, q) admitting a justified objection."""
    m = len(N)
    full = (1 << m) - 1
    assert sum(x) == v_gg(edges, full)
    for p in N:
        assert x[p] >= v_gg(edges, 1 << p)

    emask = [v_gg(edges, mask) - sum(x[k] for k in range(m) if (mask >> k) & 1)
             for mask in range(1 << m)]

    justified = []
    for p in N:
        for q in N:
            if p == q:
                continue
            t_list = []
            for tmask in range(1, 1 << m):
                if ((tmask >> q) & 1) and not ((tmask >> p) & 1):
                    if strict_cq_ij and q in (0, 1) and m > 3:
                        # Require z_q > x_q strictly
                        if emask[tmask] > 0:
                            t_list.append((tmask, emask[tmask], True))
                    else:
                        if emask[tmask] >= 0:
                            t_list.append((tmask, emask[tmask], False))
            found = False
            for smask in range(1, 1 << m):
                if not ((smask >> p) & 1) or ((smask >> q) & 1):
                    continue
                eS = emask[smask]
                if eS <= 0:
                    continue
                # Quick disjoint-counterobjection prune
                if any((tmask & smask) == 0 and ((not st) or eT > 0)
                       for tmask, eT, st in t_list):
                    continue
                if any(((not st) and eT >= eS) or (st and eT > eS)
                       for tmask, eT, st in t_list):
                    continue
                S = [k for k in range(m) if (smask >> k) & 1]
                s = z3.Solver()
                d = {k: z3.Real(f"d_{k}") for k in S}
                for k in S:
                    if weak_obj and k != p:
                        s.add(d[k] >= 0)
                    else:
                        s.add(d[k] > 0)
                if weak_obj:
                    s.add(z3.Sum(list(d.values())) <= eS)
                else:
                    s.add(z3.Sum(list(d.values())) == eS)
                for tmask, eT, st in t_list:
                    inter = [d[k] for k in S if (tmask >> k) & 1]
                    lhs = z3.Sum(inter) if inter else z3.RealVal(0)
                    s.add(lhs >= eT if st else lhs > eT)
                if s.check() == z3.sat:
                    found = True
                    break
            if found:
                justified.append((p, q))
    return justified


def subset_sum_witness(ws, T):
    dp = {0: ()}
    for idx, w in enumerate(ws):
        new = {}
        for s, A in dp.items():
            if s + w <= T and (s + w) not in dp:
                new[s + w] = A + (idx,)
        dp.update(new)
    return dp.get(T)


def verify_explicit_witness(ws, T, A):
    """Verify exact Fraction witness from PROOF.md for any A with sum(ws[t]) == T."""
    n = len(ws)
    W = sum(ws)
    assert sum(ws[t] for t in A) == T and len(A) >= 1
    N, edges, x = build_gg(ws, T)
    assert sum(x) == v_gg(edges, (1 << len(N)) - 1)
    assert all(x[p] >= v_gg(edges, 1 << p) for p in N)

    S = {0, 2} | {3 + t for t in A}
    smask = sum(1 << k for k in S)
    eS = v_gg(edges, smask) - sum(x[k] for k in S)
    assert eS == T

    deltas = {0: Fraction(1, 4), 2: Fraction(1, 4)}
    for t in A:
        dt = Fraction(2 * T - 1, 2 * T) * ws[t]
        assert Fraction(0) < dt < Fraction(ws[t])
        deltas[3 + t] = dt
    assert sum(deltas.values()) == Fraction(eS)

    # Analytical max of F(T') over all T' containing j=1 and omitting i=0
    best_F = Fraction(0)
    for t in range(n):
        if t not in A:
            best_F += ws[t]
        else:
            best_F += max(Fraction(0), Fraction(ws[t]) - deltas[3 + t])
    best_F -= Fraction(W - T + 1)
    assert best_F == Fraction(-1, 2), best_F

    # When n <= 6, also check every single T' containing j=1 and omitting i=0 directly
    if n <= 6:
        for tmask in range(1, 1 << len(N)):
            if ((tmask >> 1) & 1) and not ((tmask >> 0) & 1):
                eT = v_gg(edges, tmask) - sum(x[k] for k in range(len(N)) if (tmask >> k) & 1)
                req = sum(deltas[k] for k in S if (tmask >> k) & 1)
                assert Fraction(eT) - req <= Fraction(-1, 2)


def main():
    # [1] K_3 base cases for trivial SUBSET SUM instances
    N_no, E_no, x_no = build_k3_base(False)
    N_yes, E_yes, x_yes = build_k3_base(True)
    assert check_game_exact(N_no, E_no, x_no) == []
    assert check_game_exact(N_yes, E_yes, x_yes) == [(0, 1), (2, 1)]
    assert check_game_exact(N_no, E_no, x_no, weak_obj=True) == []
    assert check_game_exact(N_yes, E_yes, x_yes, weak_obj=True) == [(0, 1), (2, 1)]
    # Verify K_3 MC-net IG treewidth-2 decomposition
    for idx_base, (Nb, Eb) in enumerate([(N_no, E_no), (N_yes, E_yes)]):
        rb = build_mcn(Nb, Eb)
        bags_b = [{0, 1, 2}, {0, 1, "r_0"}, {0, 2, "r_1"}, {1, 2, "r_2"}]
        verify_tree_decomp([0, 1, 2, "r_0", "r_1", "r_2"],
                           [(0, "r_0"), (1, "r_0"), (0, "r_1"), (2, "r_1"), (1, "r_2"), (2, "r_2")],
                           bags_b, [(0, 1), (0, 2), (0, 3)], max_width=2)
    print("[1] K_3 base cases (strict + weak + tw=2 IG): PASS")

    # [2] Full exact LP verification on 28 instances (n = 2..5)
    cases = [
        ([3, 5], 3), ([3, 5], 4), ([3, 5], 5),
        ([1, 1], 1),
        ([2, 3, 5], 1), ([2, 3, 5], 4), ([2, 3, 5], 5), ([2, 3, 5], 6), ([2, 3, 5], 7), ([2, 3, 5], 9),
        ([3, 4, 6], 5), ([3, 4, 6], 7), ([3, 4, 6], 8), ([3, 4, 6], 10),
        ([2, 4, 7], 5), ([2, 4, 7], 6),
        ([1, 2, 5], 3), ([1, 2, 5], 4),
        ([1, 1, 1], 1), ([1, 1, 1], 2),
        ([2, 3, 5, 7], 1), ([2, 3, 5, 7], 11), ([2, 3, 5, 7], 12), ([2, 3, 5, 7], 16),
        ([1, 2, 4, 8], 10), ([1, 2, 4, 8], 13),
        ([4, 6, 10, 15], 16), ([4, 6, 10, 15], 17),
        ([2, 2, 2, 2], 3), ([2, 2, 2, 2], 4),
        ([3, 7, 11, 17, 23], 25), ([3, 7, 11, 17, 23], 26),
    ]
    yes_count = 0
    for ws, T in cases:
        N, edges, x = build_gg(ws, T)
        # Check exact closed-form weights and imputation
        W = sum(ws)
        assert edges[(0, 1)] == 2 * W + T + 3
        assert edges[(0, 1)] - x[0] - x[1] == W + 2 * T + 1 > 2 * T
        assert max(abs(w) for w in edges.values()) <= 5 * W - 2
        rules = build_mcn(N, edges)
        check_decompositions(len(ws), N, edges, rules)

        A = subset_sum_witness(ws, T)
        expected = [(0, 1)] if A is not None else []
        got = check_game_exact(N, edges, x)
        assert got == expected, (ws, T, expected, got)
        if A is not None:
            yes_count += 1
            verify_explicit_witness(ws, T, A)
    print(f"[2] Exact LP full Bargaining Set ({len(cases)} instances, {yes_count} YES / {len(cases) - yes_count} NO, incl. tw=pw=2 & MCN eq): PASS")

    # [3] Variant robustness (weak objections + y<=v + z<=v, and strict z_q > x_q on {i, j})
    var_cases = [
        ([3, 5], 3), ([3, 5], 4),
        ([2, 3, 5], 4), ([2, 3, 5], 5), ([2, 3, 5], 6), ([2, 3, 5], 7),
        ([3, 4, 6], 5), ([3, 4, 6], 7), ([2, 4, 7], 5), ([2, 4, 7], 6),
        ([1, 2, 5], 3), ([1, 2, 5], 4),
    ]
    for ws, T in var_cases:
        N, edges, x = build_gg(ws, T)
        N2, edges2, x2 = build_gg([2 * w for w in ws], 2 * T)
        A = subset_sum_witness(ws, T)
        expected = [(0, 1)] if A is not None else []
        assert check_game_exact(N, edges, x, weak_obj=True) == expected
        assert check_game_exact(N2, edges2, x2, strict_cq_ij=True) == expected
        assert check_game_exact(N2, edges2, x2, weak_obj=True, strict_cq_ij=True) == expected
    print(f"[3] Variant robustness ({len(var_cases)} instances x 3 variants, incl. 2x-scaled strict z_q > x_q): PASS")

    # [4] Large binary-weight witness & decomposition stress test (n = 12, 30-bit weights)
    ws_big = [1048577, 2097155, 4194311, 8388623, 16777219, 33554443,
              67108879, 134217749, 268435469, 536870939, 1073741831, 2147483659]
    A_big = (0, 2, 5, 8, 11)
    T_big = sum(ws_big[t] for t in A_big)
    N_b, edges_b, x_b = build_gg(ws_big, T_big)
    rules_b = build_mcn(N_b, edges_b)
    check_decompositions(len(ws_big), N_b, edges_b, rules_b)
    verify_explicit_witness(ws_big, T_big, A_big)
    print(f"[4] Large 32-bit binary stress test (n=12, T={T_big}, tw=pw=2): PASS")

    # [5] Zero-float / zero-division AST self-audit
    src = pathlib.Path(__file__).read_text()
    tree = ast.parse(src)
    floats = [n.lineno for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, float)]
    divs = [n.lineno for n in ast.walk(tree) if isinstance(n, (ast.Div, ast.FloorDiv))]
    assert not floats and not divs, (floats, divs)
    print("[5] AST self-audit (floats=[], divs=[]): PASS")
    print("PASS")


if __name__ == "__main__":
    main()
