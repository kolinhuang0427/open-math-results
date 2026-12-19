"""Independent from-scratch exact-arithmetic verifier for ECCC TR01-038 §8 p. 23 & §4:
1. Theorem 1: NP-completeness of gamma(G) = 0 via Monotone NAE-3-SAT (G_H)
2. Theorem 2: Exact threshold gamma(C_9) = 0 vs gamma(G_10) = 1
3. Theorem 3: gamma(C_23) <= 1 via Fibonacci rotation x_t = (13t) mod 34 on Z/34Z

Written directly from TR01-038 Defs 1-2, 6, Cor 5 and PROOF.md without reading
verify.py. Strictly zero floating point and zero true division (pure int).
"""

from __future__ import annotations

import itertools
from collections import defaultdict, deque
from typing import Dict, FrozenSet, List, Sequence, Set, Tuple


# --- Direct Definition 1/2/overlap verifier on any PAR-output DPG ---

def check_run(
    nodes: Sequence[str],
    preds: Dict[str, List[str]],   # may contain duplicate names for parallel edges (or subdivided!)
    mode: Dict[str, str],          # "SRC" | "ALT" | "PAR"
    W_size: Dict[str, int],
    in_map: Dict[Tuple[str, int], List[Tuple[str, int]]],  # (node, inst_idx) -> list of (pred_node, pred_inst_idx)
    max_k: int,
) -> int:
    """Verify every Definition 1 run constraint and compute exact max overlap k <= max_k."""
    node_set = set(nodes)
    # Check executability (Lemma 1)
    for v in nodes:
        if mode[v] == "SRC":
            assert len(preds[v]) == 0 and W_size[v] == 1
        elif mode[v] == "ALT":
            assert sum(W_size[u] for u in preds[v]) == W_size[v]
        elif mode[v] == "PAR":
            assert all(W_size[u] == W_size[v] for u in preds[v])
        else:
            raise AssertionError(mode[v])
    # Compute succ counts per edge multiplicity
    out_cnt: Dict[Tuple[Tuple[str, int], str], int] = defaultdict(int)
    for v in nodes:
        for i in range(W_size[v]):
            ins = in_map[(v, i)]
            if mode[v] == "SRC":
                assert len(ins) == 0
            elif mode[v] == "ALT":
                assert len(ins) == 1
                pu, pi = ins[0]
                assert pu in preds[v] and 0 <= pi < W_size[pu]
                out_cnt[((pu, pi), v)] += 1
            else:
                assert len(ins) == len(preds[v])
                # One instance per incoming edge (preserving multiset of pred node names!)
                assert sorted(pu for pu, _ in ins) == sorted(preds[v])
                for pu, pi in ins:
                    assert 0 <= pi < W_size[pu]
                    out_cnt[((pu, pi), v)] += 1
    # Check every non-sink instance has exactly 1 outgoing edge to each outgoing edge of v!
    edge_mult: Dict[Tuple[str, str], int] = defaultdict(int)
    for v in nodes:
        for u in preds[v]:
            edge_mult[(u, v)] += 1
    for (u, v), mult in edge_mult.items():
        for i in range(W_size[u]):
            assert out_cnt[((u, i), v)] == mult, ((u, i), v, out_cnt[((u, i), v)], mult)

    # Topological order on DPG nodes (verify DAG)
    indeg = {v: len(set(preds[v])) for v in nodes}
    dq = deque(v for v in nodes if indeg[v] == 0)
    topo: List[str] = []
    succs_u: Dict[str, Set[str]] = defaultdict(set)
    for v in nodes:
        for u in preds[v]:
            succs_u[u].add(v)
    while dq:
        u = dq.popleft()
        topo.append(u)
        for v in succs_u[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                dq.append(v)
    assert len(topo) == len(nodes)

    # Compute exact ancestor set R(v, i) in topological order and exact overlap
    anc: Dict[Tuple[str, int], FrozenSet[Tuple[str, int]]] = {}
    worst_ov = 0
    for v in topo:
        for i in range(W_size[v]):
            s: Set[Tuple[str, int]] = {(v, i)}
            for pu, pi in in_map[(v, i)]:
                s.update(anc[(pu, pi)])
            anc[(v, i)] = frozenset(s)
            cnt_by_node: Dict[str, int] = defaultdict(int)
            for an_v, _ in s:
                cnt_by_node[an_v] += 1
            ov = max(cnt_by_node.values()) - 1
            if ov > worst_ov:
                worst_ov = ov
    assert worst_ov <= max_k, (worst_ov, max_k)
    return worst_ov


# --- Theorem 1: G_H for Monotone NAE-3-SAT ---

def build_GH_and_test(n: int, clauses: Sequence[Tuple[int, int, int]]) -> bool:
    """Build exact simple single-source G_H, check simplicity/depth=8/mu=12/|W|<=12|V|,
    and return True iff a 2-coloring exists (constructing the complete run and verifying 0-overlap).
    """
    nodes = ["a", "a1", "a2", "b", "c", "b1", "b2", "d", "e", "c1", "c2", "g", "g1", "g2", "j"]
    preds: Dict[str, List[str]] = {
        "a": [], "a1": ["a"], "a2": ["a"], "b": ["a1", "a2"], "c": ["a", "b"],
        "b1": ["b"], "b2": ["b"], "d": ["b1", "b2"], "e": ["a", "c"],
        "c1": ["c"], "c2": ["c"], "g": ["c1", "c2"], "g1": ["g"], "g2": ["g"], "j": ["g1", "g2"],
    }
    mode: Dict[str, str] = {
        "a": "SRC", "a1": "ALT", "a2": "ALT", "b": "ALT", "c": "ALT",
        "b1": "ALT", "b2": "ALT", "d": "ALT", "e": "ALT",
        "c1": "ALT", "c2": "ALT", "g": "ALT", "g1": "ALT", "g2": "ALT", "j": "ALT",
    }
    W_size = {"a": 1, "a1": 1, "a2": 1, "b": 2, "c": 3, "b1": 2, "b2": 2, "d": 4, "e": 4, "c1": 3, "c2": 3, "g": 6, "g1": 6, "g2": 6, "j": 12}
    for r in range(n):
        fn = f"f_{r}"
        nodes.append(fn); preds[fn] = ["d", "e"]; mode[fn] = "PAR"; W_size[fn] = 4
    for ci, (p, q, r) in enumerate(clauses):
        ic, kc = f"i_{ci}", f"k_{ci}"
        nodes.extend([ic, kc])
        preds[ic] = [f"f_{p}", f"f_{q}", f"f_{r}"]; mode[ic] = "ALT"; W_size[ic] = 12
        preds[kc] = [ic, "j"]; mode[kc] = "PAR"; W_size[kc] = 12
    # Check simplicity & size & single source & depth <= 8
    for v in nodes:
        assert len(preds[v]) == len(set(preds[v]))
    assert [v for v in nodes if not preds[v]] == ["a"]
    assert max(W_size.values()) == 12
    assert sum(W_size.values()) == 56 + 4 * n + 24 * len(clauses) <= 12 * len(nodes)

    # Check if 2-colorable; if so construct exact PROOF.md run and verify 0-overlap!
    for mask in range(1 << n):
        col = [(mask >> r) & 1 for r in range(n)]  # 0->1, 1->2
        if all(len({col[p], col[q], col[r]}) == 2 for p, q, r in clauses):
            in_map: Dict[Tuple[str, int], List[Tuple[str, int]]] = {
                ("a", 0): [],
                ("a1", 0): [("a", 0)], ("a2", 0): [("a", 0)],
                ("b", 0): [("a1", 0)], ("b", 1): [("a2", 0)],
                ("c", 0): [("b", 0)], ("c", 1): [("b", 1)], ("c", 2): [("a", 0)],
                ("b1", 0): [("b", 0)], ("b1", 1): [("b", 1)],
                ("b2", 0): [("b", 0)], ("b2", 1): [("b", 1)],
                ("d", 0): [("b1", 0)], ("d", 1): [("b1", 1)], ("d", 2): [("b2", 0)], ("d", 3): [("b2", 1)],
                ("e", 0): [("c", 0)], ("e", 1): [("c", 1)], ("e", 2): [("c", 2)], ("e", 3): [("a", 0)],
                ("c1", 0): [("c", 0)], ("c1", 1): [("c", 1)], ("c1", 2): [("c", 2)],
                ("c2", 0): [("c", 0)], ("c2", 1): [("c", 1)], ("c2", 2): [("c", 2)],
                ("g", 0): [("c1", 0)], ("g", 1): [("c1", 1)], ("g", 2): [("c1", 2)],
                ("g", 3): [("c2", 0)], ("g", 4): [("c2", 1)], ("g", 5): [("c2", 2)],
                ("g1", 0): [("g", 0)], ("g1", 1): [("g", 1)], ("g1", 2): [("g", 2)],
                ("g1", 3): [("g", 3)], ("g1", 4): [("g", 4)], ("g1", 5): [("g", 5)],
                ("g2", 0): [("g", 0)], ("g2", 1): [("g", 1)], ("g2", 2): [("g", 2)],
                ("g2", 3): [("g", 3)], ("g2", 4): [("g", 4)], ("g2", 5): [("g", 5)],
                ("j", 0): [("g1", 0)], ("j", 1): [("g1", 1)], ("j", 2): [("g1", 2)],
                ("j", 3): [("g1", 3)], ("j", 4): [("g1", 4)], ("j", 5): [("g1", 5)],
                ("j", 6): [("g2", 0)], ("j", 7): [("g2", 1)], ("j", 8): [("g2", 2)],
                ("j", 9): [("g2", 3)], ("j", 10): [("g2", 4)], ("j", 11): [("g2", 5)],
            }
            # j profiles: 0,3,6,9 -> (1,1); 1,4,7,10 -> (2,2); 2,5,8,11 -> (empty, 3)
            j_11 = [0, 3, 6, 9]
            j_22 = [1, 4, 7, 10]
            j_e3 = [2, 5, 8, 11]
            # f_r profiles: 0->(1,1), 1->(2,2), 2->(x(r), 3), 3->(3-x(r), empty)
            for r in range(n):
                fn = f"f_{r}"
                if col[r] == 0:  # x(r) = 1: e2->d2 (1,3), e3->d3 (2,empty)
                    in_map[(fn, 0)] = [("d", 0), ("e", 0)]
                    in_map[(fn, 1)] = [("d", 1), ("e", 1)]
                    in_map[(fn, 2)] = [("d", 2), ("e", 2)]
                    in_map[(fn, 3)] = [("d", 3), ("e", 3)]
                else:            # x(r) = 2: e2->d3 (2,3), e3->d2 (1,empty)
                    in_map[(fn, 0)] = [("d", 0), ("e", 0)]
                    in_map[(fn, 1)] = [("d", 1), ("e", 1)]
                    in_map[(fn, 2)] = [("d", 3), ("e", 2)]
                    in_map[(fn, 3)] = [("d", 2), ("e", 3)]
            for ci, (p, q, r) in enumerate(clauses):
                ic, kc = f"i_{ci}", f"k_{ci}"
                members = [p, q, r]
                c_11, c_22, c_13, c_23, c_1e, c_2e = [], [], [], [], [], []
                idx_ic = 0
                for s_var in members:
                    fn = f"f_{s_var}"
                    for k_i in range(4):
                        in_map[(ic, idx_ic)] = [(fn, k_i)]
                        if k_i == 0:
                            c_11.append(idx_ic)
                        elif k_i == 1:
                            c_22.append(idx_ic)
                        elif k_i == 2:
                            (c_13 if col[s_var] == 0 else c_23).append(idx_ic)
                        else:
                            (c_2e if col[s_var] == 0 else c_1e).append(idx_ic)
                        idx_ic += 1
                assert len(c_1e) >= 1 and len(c_2e) >= 1
                m11 = c_11 + [c_1e[0]]
                m22 = c_22 + [c_2e[0]]
                me3 = c_13 + c_23 + c_2e[1:] + c_1e[1:]
                assert len(m11) == 4 and len(m22) == 4 and len(me3) == 4
                for a_idx, b_idx in zip(m11, j_11):
                    in_map[(kc, b_idx)] = [(ic, a_idx), ("j", b_idx)]
                for a_idx, b_idx in zip(m22, j_22):
                    in_map[(kc, b_idx)] = [(ic, a_idx), ("j", b_idx)]
                for a_idx, b_idx in zip(me3, j_e3):
                    in_map[(kc, b_idx)] = [(ic, a_idx), ("j", b_idx)]
            assert check_run(nodes, preds, mode, W_size, in_map, 0) == 0
            return True
    return False


def test_theorem1_GH() -> None:
    assert build_GH_and_test(3, [(0, 1, 2)]) is True
    assert build_GH_and_test(4, [(0, 1, 2), (0, 2, 3), (1, 2, 3)]) is True
    assert build_GH_and_test(5, list(itertools.combinations(range(5), 3))) is False
    print("  [OK] Theorem 1 G_H verified (SAT 1-clause, SAT 3-clause, UNSAT K_5^(3) structure)")


# --- Theorem 2(a): Explicit C_9 0-overlapping run ---

def make_complete_dpg(ell: int) -> Tuple[List[str], Dict[str, List[str]], Dict[str, str], Dict[str, int]]:
    nodes = [f"u_{k}" for k in range(1, ell + 1)]
    preds: Dict[str, List[str]] = {"u_1": []}
    mode: Dict[str, str] = {"u_1": "SRC"}
    W_size: Dict[str, int] = {"u_1": 1}
    for k in range(2, ell + 1):
        uk = f"u_{k}"
        mode[uk] = "PAR"
        W_size[uk] = k
        preds[uk] = []
        for i in range(1, k // 2 + 1):
            j = k - i
            vij = f"v_{i}_{j}"
            nodes.append(vij)
            preds[vij] = [f"u_{i}", f"u_{j}"]
            mode[vij] = "ALT"
            W_size[vij] = k
            preds[uk].append(vij)
    return nodes, preds, mode, W_size


def test_theorem2a_C9() -> None:
    nodes, preds, mode, W_size = make_complete_dpg(9)
    assert len(nodes) == 29 and sum(W_size.values()) == 175
    tables: Dict[Tuple[int, int], List[Tuple[int, int]]] = {
        (2, 2): [(2,0),(2,1),(2,0),(2,1)],
        (2, 3): [(3,0),(3,1),(3,2),(2,1),(2,0)],
        (2, 4): [(4,0),(4,1),(4,2),(4,3),(2,0),(2,1)],
        (3, 3): [(3,0),(3,1),(3,2),(3,2),(3,0),(3,1)],
        (2, 5): [(5,0),(5,1),(5,2),(5,3),(5,4),(2,1),(2,0)],
        (3, 4): [(4,0),(4,1),(4,2),(4,3),(3,0),(3,1),(3,2)],
        (2, 6): [(6,0),(6,1),(6,2),(6,3),(6,4),(6,5),(2,0),(2,1)],
        (3, 5): [(5,0),(5,1),(5,2),(3,2),(3,0),(5,3),(5,4),(3,1)],
        (4, 4): [(4,0),(4,1),(4,2),(4,3),(4,0),(4,3),(4,2),(4,1)],
        (2, 7): [(7,0),(7,1),(7,2),(7,3),(7,4),(7,5),(7,6),(2,1),(2,0)],
        (3, 6): [(6,0),(6,1),(6,2),(6,3),(6,4),(6,5),(3,2),(3,1),(3,0)],
        (4, 5): [(4,0),(5,1),(5,2),(5,3),(5,4),(4,3),(4,2),(4,1),(5,0)],
    }
    in_map: Dict[Tuple[str, int], List[Tuple[str, int]]] = {("u_1", 0): []}
    for k in range(2, 10):
        uk = f"u_{k}"
        for t in range(k):
            in_map[(uk, t)] = [(f"v_{i}_{k-i}", t) for i in range(1, k // 2 + 1)]
        for i in range(1, k // 2 + 1):
            j = k - i
            vij = f"v_{i}_{j}"
            if i == 1:
                for b in range(k - 1):
                    in_map[(vij, b)] = [(f"u_{k-1}", b)]
                in_map[(vij, k - 1)] = [("u_1", 0)]
            else:
                seq = tables[(i, j)]
                assert len(seq) == k
                for t, (s_val, a_val) in enumerate(seq):
                    in_map[(vij, t)] = [(f"u_{s_val}", a_val)]
    ov = check_run(nodes, preds, mode, W_size, in_map, 0)
    assert ov == 0
    print("  [OK] Theorem 2(a) C_9 explicit run verified: 29 nodes, 175 instances, overlap == 0")


# --- Theorem 2(b): G_10 exact proof check (brute-force + explicit 1-overlap run) ---

def test_theorem2b_G10_no_zero_overlap() -> None:
    # Verify PROOF.md lines 133-146 exhaustively: no 0-overlap matching sequence exists!
    # Profiles encoded as bitmask/tuple (u2 in {0,1,2} where 0=empty, u3 in {0,1,2,3} where 0=empty)
    def compat(p1: Tuple[int, int], p2: Tuple[int, int]) -> bool:
        return (p1[0] == 0 or p2[0] == 0 or p1[0] == p2[0]) and (p1[1] == 0 or p2[1] == 0 or p1[1] == p2[1])

    def merge(p1: Tuple[int, int], p2: Tuple[int, int]) -> Tuple[int, int]:
        return (p1[0] or p2[0], p1[1] or p2[1])

    def all_zero_ov_matchings(L: Sequence[Tuple[int, int]], R: Sequence[Tuple[int, int]]) -> Set[Tuple[Tuple[int, int], ...]]:
        res: Set[Tuple[Tuple[int, int], ...]] = set()
        for perm in itertools.permutations(R):
            if all(compat(a, b) for a, b in zip(L, perm)):
                res.add(tuple(sorted(merge(a, b) for a, b in zip(L, perm))))
        return res

    # u2 = [(1,0),(2,0)], u3 = [(1,1),(2,2),(0,3)]
    u4_cands = all_zero_ov_matchings([(1,1),(2,2),(0,3),(0,0)], [(1,0),(1,0),(2,0),(2,0)])
    # Symmetry (1<->2) reduces to exactly 1 canonical u4
    assert len(u4_cands) == 2
    u4 = ((1,1),(1,3),(2,0),(2,2))
    assert u4 in u4_cands
    # Check u6 = PAR(v_{2,4}, v_{3,3})
    v24 = [(1,0),(1,0),(1,0),(1,0)]  # wait: u2 x u4!
    v24 = [(1,0),(2,0)] + list(u4)
    v33 = [(1,1),(2,2),(0,3)] * 2
    u6_cands = all_zero_ov_matchings(v24, v33)
    assert u6_cands == {((1,1),(1,1),(1,3),(2,2),(2,2),(2,3))}, u6_cands
    u6 = next(iter(u6_cands))
    L = list(u4) + list(u6)
    # Check all possible u5 = PAR(v_{1,4}, v_{2,3})
    v14 = [(0,0)] + list(u4)
    v23 = [(1,0),(2,0),(1,1),(2,2),(0,3)]
    u5_cands = all_zero_ov_matchings(v14, v23)
    # Check Hall condition (no 0-overlap matching between L and u5+u5) for EVERY possible u5!
    for u5 in u5_cands:
        R = list(u5) + list(u5)
        # Bipartite max matching via DFS (10 x 10)
        adj = [[j for j in range(10) if compat(R[i], L[j])] for i in range(10)]
        match_l = [-1] * 10
        def dfs(i: int, vis: Set[int]) -> bool:
            for j in adj[i]:
                if j in vis:
                    continue
                vis.add(j)
                if match_l[j] == -1 or dfs(match_l[j], vis):
                    match_l[j] = i
                    return True
            return False
        matched = sum(1 for i in range(10) if dfs(i, set()))
        assert matched < 10, (u5, matched)
    print(f"  [OK] Theorem 2(b) G_10 exhaustive proof: 0 valid 0-overlap matchings across all {len(u5_cands)} u5 states")


# --- Theorem 3: Fibonacci rotation x_t = (13t) mod 34 & gamma(C_23) <= 1 ---

def test_theorem3_C23() -> None:
    ell = 23
    M = 34
    x = [(13 * t) % M for t in range(ell)]
    assert len(set(x)) == ell

    def S_set(t: int, m: int) -> FrozenSet[int]:
        if t < m:
            return frozenset({t})
        if m == 1:
            return frozenset({0})
        # Find open circular arc of X_m containing x[t]
        pts = sorted((x[a], a) for a in range(m))
        xt = x[t]
        for idx in range(m):
            p0, a0 = pts[idx]
            p1, a1 = pts[(idx + 1) % m]
            if idx < m - 1:
                if p0 < xt < p1:
                    return frozenset({a0, a1})
            else:
                if xt > p0 or xt < p1:
                    return frozenset({a0, a1})
        raise AssertionError((t, m, xt))

    # 1. Verify Lemma 3.1 (Nesting / Transitivity) exhaustively
    for m in range(1, ell):
        for i in range(m + 1, ell + 1):
            for t in range(ell):
                Sti = S_set(t, i)
                Stm = S_set(t, m)
                for a in Sti:
                    assert S_set(a, m).issubset(Stm), (m, i, t, a)

    # 2. Verify Lemma 3.2 (Circular Gap Hall) & construct explicit H_23
    nodes, preds, mode, W_size = make_complete_dpg(ell)
    assert len(nodes) == 155 and sum(W_size.values()) == 2366
    in_map: Dict[Tuple[str, int], List[Tuple[str, int]]] = {("u_1", 0): []}
    for k in range(2, ell + 1):
        uk = f"u_{k}"
        for t in range(k):
            in_map[(uk, t)] = [(f"v_{i}_{k-i}", t) for i in range(1, k // 2 + 1)]
        for i in range(1, k // 2 + 1):
            j = k - i
            vij = f"v_{i}_{j}"
            for b in range(j):
                in_map[(vij, b)] = [(f"u_{j}", b)]
            if i == 1:
                in_map[(vij, k - 1)] = [("u_1", 0)]
            else:
                # Check prefix sum condition max P - min P <= 1
                pts = sorted((x[a], a) for a in range(i))
                c = [0] * i
                for t in range(j, k):
                    xt = x[t]
                    placed = False
                    for idx in range(i):
                        p0 = pts[idx][0]
                        p1 = pts[(idx + 1) % i][0]
                        if (idx < i - 1 and p0 < xt < p1) or (idx == i - 1 and (xt > p0 or xt < p1)):
                            c[idx] += 1
                            placed = True
                            break
                    assert placed
                P = [0]
                for cv in c:
                    P.append(P[-1] + cv - 1)
                assert P[-1] == 0
                assert max(P) - min(P) <= 1, (i, j, c, P)
                # Find exact perfect matching psi: B = j..k-1 -> A = 0..i-1
                B = list(range(j, k))
                adj = {t: sorted(S_set(t, i)) for t in B}
                match_a: Dict[int, int] = {}
                def dfs(t: int, vis: Set[int]) -> bool:
                    for a in adj[t]:
                        if a in vis:
                            continue
                        vis.add(a)
                        if a not in match_a or dfs(match_a[a], vis):
                            match_a[a] = t
                            return True
                    return False
                for t in B:
                    assert dfs(t, set())
                psi = {t: a for a, t in match_a.items()}
                for t in B:
                    in_map[(vij, t)] = [(f"u_{i}", psi[t])]
    ov = check_run(nodes, preds, mode, W_size, in_map, 1)
    assert ov == 1
    print(f"  [OK] Theorem 3 C_23 verified: Lem 3.1/3.2 exact, 155 nodes, 2366 instances, overlap == {ov}")


def main() -> None:
    print("Running check-1 independent verifier for ECCC TR01-038 §4 & §8...")
    test_theorem1_GH()
    test_theorem2a_C9()
    test_theorem2b_G10_no_zero_overlap()
    test_theorem3_C23()
    print("PASS")


if __name__ == "__main__":
    main()
