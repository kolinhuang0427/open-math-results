#!/usr/bin/env python3
"""Independent zero-float verifier for targets/gmps-aij11-bargaining-tw-conphard/.

Written from scratch against arXiv:0810.3136v3 (tr.tex §6, §7) and PROOF.md
without reading the author's verify.py.

Run with:
  .venv/bin/python -B -W error -u targets/gmps-aij11-bargaining-tw-conphard/notes/check-1-verify.py
"""

from __future__ import annotations

import itertools
from fractions import Fraction
from typing import Dict, List, Optional, Set, Tuple
import z3

Edge = Tuple[int, int]

class GraphGame:
    def __init__(self, n_players: int, weights: Dict[Edge, int]) -> None:
        self.n = n_players
        self.weights: Dict[Edge, int] = {}
        for (a, b), w in weights.items():
            assert 0 <= a < n_players and 0 <= b < n_players and a != b
            key = (a, b) if a < b else (b, a)
            assert key not in self.weights
            self.weights[key] = w

    def worth(self, mask: int) -> int:
        total = 0
        for (a, b), w in self.weights.items():
            if ((mask >> a) & 1) and ((mask >> b) & 1):
                total += w
        return total

    def excess(self, mask: int, x: List[int]) -> int:
        return self.worth(mask) - sum(x[p] for p in range(self.n) if (mask >> p) & 1)

def check_imputation(g: GraphGame, x: List[int]) -> None:
    full = (1 << g.n) - 1
    assert sum(x) == g.worth(full), f"Efficiency failed: {sum(x)} != {g.worth(full)}"
    for p in range(g.n):
        assert x[p] >= g.worth(1 << p), f"IR failed at {p}"

def find_justified_pairs(
    g: GraphGame,
    x: List[int],
    weak_obj: bool = False,
    strict_counter_ij: Optional[Set[int]] = None,
) -> List[Tuple[int, int]]:
    """Exact Z3 Real LP solver for ALL ordered pairs (p, q) and ALL coalitions S."""
    n = g.n
    worth_cache = [g.worth(m) for m in range(1 << n)]
    exc_cache = [worth_cache[m] - sum(x[k] for k in range(n) if (m >> k) & 1) for m in range(1 << n)]
    justified: List[Tuple[int, int]] = []
    for p in range(n):
        for q in range(n):
            if p == q:
                continue
            found = False
            # Precompute all T' with q in T', p not in T'
            t_list = [m for m in range(1 << n) if ((m >> q) & 1) and not ((m >> p) & 1)]
            need_strict_t = (strict_counter_ij is not None and q in strict_counter_ij)
            for sm in range(1 << n):
                if not ((sm >> p) & 1) or ((sm >> q) & 1):
                    continue
                es = exc_cache[sm]
                if es <= 0:
                    continue
                # Group T' by exact intersection inter = T' & sm; only the max excess matters!
                max_et_by_inter: Dict[int, int] = {}
                for tm in t_list:
                    inter = tm & sm
                    et = exc_cache[tm]
                    if inter not in max_et_by_inter or et > max_et_by_inter[inter]:
                        max_et_by_inter[inter] = et
                # Fast precheck: if inter == 0 has max_et >= 0 (or > 0 when strict), counterobjection is immediate!
                if 0 in max_et_by_inter:
                    et0 = max_et_by_inter[0]
                    if (need_strict_t and et0 > 0) or ((not need_strict_t) and et0 >= 0):
                        continue
                members = [k for k in range(n) if (sm >> k) & 1]
                s = z3.Solver()
                dvars = {k: z3.Real(f"d_{k}") for k in members}
                for k in members:
                    if weak_obj and k != p:
                        s.add(dvars[k] >= 0)
                    else:
                        s.add(dvars[k] > 0)
                s.add(z3.Sum([dvars[k] for k in members]) == es)
                impossible = False
                for inter, et in max_et_by_inter.items():
                    if inter == 0:
                        continue
                    if (need_strict_t and et <= 0) or ((not need_strict_t) and et < 0):
                        continue
                    overlap = [dvars[k] for k in members if (inter >> k) & 1]
                    if need_strict_t:
                        s.add(z3.Sum(overlap) >= et)
                    else:
                        s.add(z3.Sum(overlap) > et)
                if not impossible and s.check() == z3.sat:
                    found = True
                    break
            if found:
                justified.append((p, q))
    return justified

def build_subset_sum_game(ws: List[int], T: int) -> Tuple[GraphGame, List[int]]:
    n = len(ws)
    W = sum(ws)
    assert 1 <= T < W and all(w >= 1 for w in ws)
    # Players: 0=i, 1=j, 2=u_0, 3..n+2 = u_1..u_n
    weights: Dict[Edge, int] = {
        (0, 2): 2 * T + 1,
        (1, 2): -(W + 4 * T + 2),
        (0, 1): 2 * W + T + 3,
    }
    for t, wt in enumerate(ws):
        u = 3 + t
        weights[(0, u)] = -wt
        weights[(1, u)] = wt
    x = [1, W - T + 1, 0] + [0] * n
    g = GraphGame(n + 3, weights)
    check_imputation(g, x)
    # Check magnitude bound <= 5W - 2
    assert max(abs(v) for v in weights.values()) <= 5 * W - 2
    assert max(abs(v) for v in x) <= 5 * W - 2
    return g, x

def subset_sum_exact(ws: List[int], T: int):
    n = len(ws)
    for mask in range(1 << n):
        if sum(ws[t] for t in range(n) if (mask >> t) & 1) == T:
            return [t for t in range(n) if (mask >> t) & 1]
    return None

def verify_tree_decomp(adj: Dict[int, Set[int]], bags: List[Set[int]], tree_edges: List[Tuple[int, int]], max_tw: int) -> None:
    assert max(len(b) - 1 for b in bags) <= max_tw
    # Verify tree structure (connected, |E| = |V| - 1)
    nb = len(bags)
    assert len(tree_edges) == nb - 1
    tadj: List[Set[int]] = [set() for _ in range(nb)]
    for u, v in tree_edges:
        tadj[u].add(v)
        tadj[v].add(u)
    seen = {0}
    stack = [0]
    while stack:
        cur = stack.pop()
        for nxt in tadj[cur]:
            if nxt not in seen:
                seen.add(nxt)
                stack.append(nxt)
    assert len(seen) == nb
    # Vertex coverage & connected subtree
    verts = set(adj.keys())
    for v in verts:
        containing = {bi for bi, b in enumerate(bags) if v in b}
        assert len(containing) >= 1
        start = next(iter(containing))
        vis = {start}
        st = [start]
        while st:
            cur = st.pop()
            for nxt in tadj[cur]:
                if nxt in containing and nxt not in vis:
                    vis.add(nxt)
                    st.append(nxt)
        assert vis == containing, f"Vertex {v} disconnected in tree decomp!"
    # Edge coverage
    for u, nbrs in adj.items():
        for v in nbrs:
            assert any((u in b and v in b) for b in bags), f"Edge ({u},{v}) uncovered!"

def check_k3_base_cases() -> None:
    k3 = GraphGame(3, {(0, 1): 1, (0, 2): 1, (1, 2): 1})
    x_no = [1, 1, 1]
    check_imputation(k3, x_no)
    assert find_justified_pairs(k3, x_no) == []
    assert find_justified_pairs(k3, x_no, weak_obj=True) == []
    assert find_justified_pairs(k3, x_no, strict_counter_ij={0, 1, 2}) == []

    x_yes = [0, 3, 0]
    check_imputation(k3, x_yes)
    assert len(find_justified_pairs(k3, x_yes)) > 0
    assert len(find_justified_pairs(k3, x_yes, weak_obj=True)) > 0
    assert len(find_justified_pairs(k3, x_yes, strict_counter_ij={0, 1, 2})) > 0

    # Check exact witness y = (1/2, 1/2) on S = {0, 2} against q = 1
    assert k3.excess(0b101, x_yes) == 1
    assert Fraction(1, 2) > x_yes[0] and Fraction(1, 2) > x_yes[2]
    assert k3.excess(0b010, x_yes) == -3 < 0
    assert k3.excess(0b110, x_yes) == -2 < Fraction(1, 2)
    # Also confirm PROOF.md L23 typo: (1, 0) fails strict y_c > x_c!
    assert not (0 > x_yes[2])

    # Check K_3 MC-net IG treewidth-2 decomposition
    ig_adj: Dict[int, Set[int]] = {0: {3, 4}, 1: {3, 5}, 2: {4, 5}, 3: {0, 1}, 4: {0, 2}, 5: {1, 2}}
    verify_tree_decomp(ig_adj, [{0, 1, 2}, {0, 1, 3}, {0, 2, 4}, {1, 2, 5}], [(0, 1), (0, 2), (0, 3)], 2)
    print("[PASS] Check 1: K_3 base cases (strict/weak/strict-counter + y=(1/2,1/2) vs L23 typo (1,0) + IG tw=2)")

def check_subset_sum_lp_and_mcn() -> None:
    instances = [
        ([1, 2], 1), ([1, 2], 2),
        ([2, 2], 1), ([2, 2], 2), ([2, 2], 3),
        ([2, 3, 5], 4), ([2, 3, 5], 5), ([2, 3, 5], 6), ([2, 3, 5], 7), ([2, 3, 5], 9),
        ([3, 3, 3], 3), ([3, 3, 3], 4), ([3, 3, 3], 5), ([3, 3, 3], 6),
        ([1, 4, 7, 10], 11), ([1, 4, 7, 10], 12), ([1, 4, 7, 10], 13), ([1, 4, 7, 10], 14),
        ([2, 4, 6, 8], 9), ([2, 4, 6, 8], 10), ([2, 4, 6, 8], 11),
        ([3, 5, 7, 11, 13], 18), ([3, 5, 7, 11, 13], 19), ([3, 5, 7, 11, 13], 20),
    ]
    yes_cnt = 0
    no_cnt = 0
    for ws, T in instances:
        sol = subset_sum_exact(ws, T)
        is_yes = sol is not None
        g, x = build_subset_sum_game(ws, T)
        # Strict objection + z_q >= x_q (0810.3136v3 verbatim)
        jp = find_justified_pairs(g, x)
        if is_yes:
            assert jp == [(0, 1)], f"YES mismatch {ws}, {T}: {jp}"
            yes_cnt += 1
            # Verify explicit rational witness in exact Fraction!
            assert sol is not None
            sm = (1 << 0) | (1 << 2)
            for t in sol:
                sm |= (1 << (3 + t))
            deltas = {0: Fraction(1, 4), 2: Fraction(1, 4)}
            for t in sol:
                deltas[3 + t] = Fraction(2 * T - 1, 2 * T) * ws[t]
            assert all(dv > 0 for dv in deltas.values())
            assert all(deltas[3 + t] < ws[t] for t in sol)
            assert sum(deltas.values(), Fraction(0)) == g.excess(sm, x)
            for tm in range(1 << g.n):
                if ((tm >> 1) & 1) and not ((tm >> 0) & 1):
                    inter = tm & sm
                    req = sum((deltas[k] for k in deltas if (inter >> k) & 1), Fraction(0))
                    assert g.excess(tm, x) - req <= Fraction(-1, 2)
        else:
            assert jp == [], f"NO mismatch {ws}, {T}: {jp}"
            no_cnt += 1

        # Weak objections & 2x-scaled strict counterobjections (on n <= 4 for speed)
        if len(ws) <= 4:
            jp_w = find_justified_pairs(g, x, weak_obj=True)
            assert (jp_w == [(0, 1)]) if is_yes else (jp_w == [])
            g2, x2 = build_subset_sum_game([2 * w for w in ws], 2 * T)
            jp_s = find_justified_pairs(g2, x2, strict_counter_ij={0, 1})
            assert (jp_s == [(0, 1)]) if is_yes else (jp_s == [])
            # Also weak objection + strict counterobjection together!
            jp_ws = find_justified_pairs(g2, x2, weak_obj=True, strict_counter_ij={0, 1})
            assert (jp_ws == [(0, 1)]) if is_yes else (jp_ws == [])

        # Verify AG & IG tree decompositions of width 2 and MCN worth equality (on n <= 4)
        if len(ws) <= 4:
            n = len(ws)
            # GG (= AG) pathwidth-2 decomp
            ag_adj: Dict[int, Set[int]] = {v: set() for v in range(g.n)}
            for (a, b) in g.weights:
                ag_adj[a].add(b)
                ag_adj[b].add(a)
            bags_ag = [{0, 1, 2 + t} for t in range(n + 1)]
            tedges_ag = [(t, t + 1) for t in range(n)]
            verify_tree_decomp(ag_adj, bags_ag, tedges_ag, 2)

            # IG treewidth-2 decomp
            rules = list(g.weights.items())
            ig_adj: Dict[int, Set[int]] = {v: set() for v in range(g.n + len(rules))}
            bags_ig = list(bags_ag)
            tedges_ig = list(tedges_ag)
            for ri, ((a, b), _w) in enumerate(rules):
                rv = g.n + ri
                ig_adj[a].add(rv)
                ig_adj[rv].add(a)
                ig_adj[b].add(rv)
                ig_adj[rv].add(b)
                # Find parent bag containing both a and b
                if (a, b) == (0, 1):
                    pbag = 0
                else:
                    u_node = max(a, b)
                    pbag = u_node - 2
                assert a in bags_ag[pbag] and b in bags_ag[pbag]
                new_bi = len(bags_ig)
                bags_ig.append({a, b, rv})
                tedges_ig.append((pbag, new_bi))
            verify_tree_decomp(ig_adj, bags_ig, tedges_ig, 2)

            # Verify MCN worth == GG worth on all 2^{n+3} coalitions
            for mask in range(1 << g.n):
                mcn_v = sum(w for ((a, b), w) in rules if ((mask >> a) & 1) and ((mask >> b) & 1))
                assert mcn_v == g.worth(mask)

    print(f"[PASS] Check 2: {len(instances)}/{len(instances)} Z3 Real LP checks ({yes_cnt} YES, {no_cnt} NO) + explicit witnesses + weak/2x-strict-counter/combined + AG/IG tw=2 + MCN worth")

def check_large_binary_witness() -> None:
    ws = [1000000007, 1000000009, 1000000021, 1000000033, 1000000087, 1000000093,
          1000000097, 1000000103, 1000000123, 1000000181, 1000000207, 1000000223,
          1000000241, 1000000271, 1000000289]
    sol = [0, 3, 5, 8, 11, 14]
    T = sum(ws[t] for t in sol)
    g, x = build_subset_sum_game(ws, T)
    sm = (1 << 0) | (1 << 2)
    for t in sol:
        sm |= (1 << (3 + t))
    deltas = {0: Fraction(1, 4), 2: Fraction(1, 4)}
    for t in sol:
        deltas[3 + t] = Fraction(2 * T - 1, 2 * T) * ws[t]
    assert sum(deltas.values(), Fraction(0)) == g.excess(sm, x)
    # Closed-form max F(T') == (T - 1) - sum min(d_t, w_t) = -1/2
    max_f = (T - 1) - sum((min(deltas[3 + t], Fraction(ws[t])) for t in sol), Fraction(0))
    assert max_f == Fraction(-1, 2)
    print(f"[PASS] Check 3: Large 15-item 34-bit witness (W={sum(ws)}, T={T}, max_F=-1/2)")

if __name__ == "__main__":
    check_k3_base_cases()
    check_subset_sum_lp_and_mcn()
    check_large_binary_witness()
    print("PASS")
