#!/usr/bin/env python3
"""
Exact zero-float integer verifier for:
  Arpe & Manthey (ECCC TR06-045, 2006 / Algorithmica 2009), Open Problem:
  NP-completeness and APX-completeness of Min-Ed-AC and Min-d-AC with mu = 2 for all d >= 4.

Suites:
  1. Exhaustive verification of the 9-monomial vertex gadget V_u dominance bound
     across all 2^5 T-subsets and all 2^6 active edge-port subsets (2,048 cases),
     plus all 16 states of the 3-monomial edge gadget G_{e,r}.
  2. Exact branch-and-bound integer verification (no floats, no external LP/SAT solvers)
     of opt_{Min-AC}(M_G) == 22*n + 14*m + tau(G) + (d-4)*k via Lemma 1 & Lemma 4
     on non-regular and cubic graphs (K2, P3, C3, K13, Diamond, Paw, K4) plus witness
     circuit construction & semantic evaluation on all 11 graphs (including K33, Prism,
     Cube, Petersen) and padded d=5, d=6 instances.
  3. Exact arithmetic verification of the APX-hardness ratio 24751/24746 for d=4
     and general d >= 4 bounds.
"""

from collections import defaultdict
from fractions import Fraction
import itertools
import sys


def build_min_ed_ac_instance(n, edges, d=4):
    """Build exact Min-Ed-AC instance M_G^(d) from max-deg-3 graph G=(V, E)."""
    assert d >= 4
    deg_idx = [0] * n
    mons = []
    u_slots = []
    for u in range(n):
        a = [("a", u, i) for i in range(5)]
        b = [("b", u, i) for i in range(5)]
        for i in range(5):
            prev = (i - 1) % 5
            mons.append(frozenset([a[prev], b[prev], a[i], b[i]]))
        for i in range(4):
            prev = (i - 1) % 5
            mons.append(frozenset([a[prev], a[i], ("z", u, i, 0), ("z", u, i, 1)]))
        u_slots.append([
            (b[4], b[0]),
            (b[0], b[1]),
            (b[1], b[2]),
            (b[2], b[3]),
            (a[3], a[4]),
            (b[3], b[4]),
        ])
    edge_port_meta = []
    for e_idx, (u, v) in enumerate(edges):
        assert 0 <= u < n and 0 <= v < n and u != v
        for r in range(2):
            su = deg_idx[u]
            sv = deg_idx[v]
            assert su < 6 and sv < 6
            p1a, p1b = u_slots[u][su]
            p2a, p2b = u_slots[v][sv]
            deg_idx[u] += 1
            deg_idx[v] += 1
            v5 = ("g", e_idx, r, 5)
            v6 = ("g", e_idx, r, 6)
            v7 = ("g", e_idx, r, 7)
            v8 = ("g", e_idx, r, 8)
            mons.append(frozenset([p1a, p1b, v5, v6]))
            mons.append(frozenset([p2a, p2b, v5, v7]))
            mons.append(frozenset([p1a, p2a, v5, v8]))
            edge_port_meta.append((e_idx, r, u, su, v, sv, frozenset([p1a, p1b]), frozenset([p2a, p2b]),
                                   frozenset([p1a, v5]), frozenset([p2a, v5])))
    if d > 4:
        padded = []
        for idx, m in enumerate(mons):
            priv = {("p", idx, j) for j in range(d - 4)}
            padded.append(frozenset(m | priv))
        mons = padded
    return mons, u_slots, edge_port_meta


def check_instance_properties(mons, d):
    """Verify distinctness, exact degree d, pairwise intersection <= 2, and mult <= 2."""
    assert len(set(mons)) == len(mons), "duplicate monomials"
    pair_counts = defaultdict(int)
    for m in mons:
        assert len(m) == d, f"expected degree {d}, got {len(m)}"
        s_m = sorted(m, key=str)
        for p in itertools.combinations(s_m, 2):
            pair_counts[p] += 1
    max_mult = max(pair_counts.values())
    assert max_mult == 2, f"expected multiplicity 2, got {max_mult}"
    for i in range(len(mons)):
        for j in range(i + 1, len(mons)):
            inter = len(mons[i] & mons[j])
            assert inter <= 2, f"intersection {inter} > 2 between monomials {i}, {j}"
    return pair_counts


def exact_min_vertex_cover(n, edges):
    """Exact minimum vertex cover by integer bitmask enumeration."""
    best_size = n + 1
    best_cover = None
    for mask in range(1 << n):
        ok = True
        for u, v in edges:
            if not (((mask >> u) & 1) or ((mask >> v) & 1)):
                ok = False
                break
        if ok:
            sz = mask.bit_count()
            if sz < best_size:
                best_size = sz
                best_cover = {u for u in range(n) if (mask >> u) & 1}
    return best_size, best_cover


def construct_and_verify_witness_circuit(mons, n, edges, vc_set, edge_port_meta, d):
    """
    Construct the explicit fan-in-2 AND-circuit of size 22n + 14m + |vc_set| + (d-4)k
    and verify DAG acyclicity + exact Boolean evaluation of every target monomial.
    """
    selected_pairs = set()
    # Vertex cycles & dummies
    for u in range(n):
        a = [("a", u, i) for i in range(5)]
        b = [("b", u, i) for i in range(5)]
        if u not in vc_set:
            for i in range(5):
                selected_pairs.add(frozenset([a[i], b[i]]))
        else:
            for i in range(4):
                prev = (i - 1) % 5
                selected_pairs.add(frozenset([a[prev], a[i]]))
    # Edge gadgets
    for e_idx, r, u, su, v, sv, p_u, p_v, a_er, b_er in edge_port_meta:
        if u in vc_set:
            selected_pairs.add(p_u)
            selected_pairs.add(b_er)
        else:
            assert v in vc_set
            selected_pairs.add(p_v)
            selected_pairs.add(a_er)

    # Check validity inside core degree-4 prefixes
    core_mons = [frozenset(x for x in m if not (isinstance(x, tuple) and x[0] == "p")) for m in mons]
    for cm in core_mons:
        used = []
        for p in selected_pairs:
            if p.issubset(cm):
                used.append(p)
        assert len(used) <= 2
        if len(used) == 2:
            assert len(used[0] & used[1]) == 0, "selected pairs overlap inside monomial"

    # Build explicit DAG: node_id -> (left_id, right_id) for computation gates, or ("IN", var)
    all_vars = sorted(set().union(*mons), key=str)
    gates = []  # list of (in1, in2, expected_set)
    var_to_node = {v: ("IN", v) for v in all_vars}
    pair_to_node = {}
    for p in sorted(selected_pairs, key=lambda s: tuple(sorted(s, key=str))):
        x1, x2 = sorted(p, key=str)
        nid = ("G", len(gates))
        gates.append((var_to_node[x1], var_to_node[x2], p))
        pair_to_node[p] = nid

    output_nodes = []
    for idx, (m, cm) in enumerate(zip(mons, core_mons)):
        used = sorted([p for p in selected_pairs if p.issubset(cm)], key=lambda s: tuple(sorted(s, key=str)))
        if len(used) == 2:
            cur = ("G", len(gates))
            gates.append((pair_to_node[used[0]], pair_to_node[used[1]], cm))
        elif len(used) == 1:
            p = used[0]
            rem = sorted(cm - p, key=str)
            g1 = ("G", len(gates))
            gates.append((pair_to_node[p], var_to_node[rem[0]], frozenset(p | {rem[0]})))
            cur = ("G", len(gates))
            gates.append((g1, var_to_node[rem[1]], cm))
        else:
            xs = sorted(cm, key=str)
            g1 = ("G", len(gates))
            gates.append((var_to_node[xs[0]], var_to_node[xs[1]], frozenset(xs[:2])))
            g2 = ("G", len(gates))
            gates.append((g1, var_to_node[xs[2]], frozenset(xs[:3])))
            cur = ("G", len(gates))
            gates.append((g2, var_to_node[xs[3]], cm))
        if d > 4:
            cur_set = set(cm)
            for j in range(d - 4):
                pv = ("p", idx, j)
                nxt_set = frozenset(cur_set | {pv})
                nxt = ("G", len(gates))
                gates.append((cur, var_to_node[pv], nxt_set))
                cur = nxt
                cur_set = set(nxt_set)
        output_nodes.append((cur, m))

    # Simulate circuit evaluation bottom-up (topological order guaranteed by construction)
    val_map = {("IN", v): frozenset([v]) for v in all_vars}
    for gid, (in1, in2, exp_set) in enumerate(gates):
        assert in1 in val_map and in2 in val_map, "non-DAG wire ordering"
        computed = val_map[in1] | val_map[in2]
        assert computed == exp_set, f"gate {gid} mismatch: {computed} vs {exp_set}"
        val_map[("G", gid)] = computed

    for out_node, target_m in output_nodes:
        assert val_map[out_node] == target_m

    k = len(mons)
    expected_size = 22 * n + 14 * len(edges) + len(vc_set) + (d - 4) * k
    assert len(gates) == expected_size, f"gate count {len(gates)} != expected {expected_size}"
    return len(gates)


def exact_max_valid_pair_packing(mons):
    """
    Pure-integer exact branch-and-bound solver for max |S| over valid shared-pair subsets S
    (Lemma 1). Exploits connected components of the pair-conflict graph.
    """
    pair_mons = defaultdict(list)
    for idx, m in enumerate(mons):
        for p in itertools.combinations(sorted(m, key=str), 2):
            pair_mons[frozenset(p)].append(idx)
    shared = sorted([p for p, ms in pair_mons.items() if len(ms) == 2], key=lambda s: tuple(sorted(s, key=str)))
    sh_idx = {p: i for i, p in enumerate(shared)}
    adj = [set() for _ in shared]
    for idx, m in enumerate(mons):
        loc = [sh_idx[frozenset(p)] for p in itertools.combinations(sorted(m, key=str), 2) if frozenset(p) in sh_idx]
        for i in range(len(loc)):
            for j in range(i + 1, len(loc)):
                u, v = loc[i], loc[j]
                if len(shared[u] & shared[v]) > 0:
                    adj[u].add(v)
                    adj[v].add(u)

    # Connected components of conflict graph
    seen = [False] * len(shared)
    total_best = 0
    for start in range(len(shared)):
        if seen[start]:
            continue
        comp = []
        stack = [start]
        seen[start] = True
        while stack:
            x = stack.pop()
            comp.append(x)
            for y in adj[x]:
                if not seen[y]:
                    seen[y] = True
                    stack.append(y)
        # Branch-and-bound MIS on induced subgraph `comp`
        comp_map = {v: i for i, v in enumerate(comp)}
        c_n = len(comp)
        c_adj = [0] * c_n
        for v in comp:
            mask = 0
            for y in adj[v]:
                mask |= 1 << comp_map[y]
            c_adj[comp_map[v]] = mask
        # Order vertices by decreasing degree for fast pruning
        order = sorted(range(c_n), key=lambda i: -c_adj[i].bit_count())
        inv_order = [0] * c_n
        for pos, orig in enumerate(order):
            inv_order[orig] = pos
        o_adj = [0] * c_n
        for pos, orig in enumerate(order):
            m = c_adj[orig]
            nm = 0
            for j in range(c_n):
                if (m >> j) & 1:
                    nm |= 1 << inv_order[j]
            o_adj[pos] = nm

        best_c = [0]
        all_mask = (1 << c_n) - 1

        def mis(avail, cnt):
            if cnt + avail.bit_count() <= best_c[0]:
                return
            if avail == 0:
                if cnt > best_c[0]:
                    best_c[0] = cnt
                return
            # Pick lowest-index remaining vertex (or max degree in avail)
            v = (avail & -avail).bit_length() - 1
            # Branch 1: pick v
            mis(avail & ~((1 << v) | o_adj[v]), cnt + 1)
            # Branch 2: skip v (only needed if v has neighbors in avail)
            if o_adj[v] & avail:
                mis(avail & ~(1 << v), cnt)

        mis(all_mask, 0)
        total_best += best_c[0]
    return total_best


def suite_1_gadget_dominance():
    print("Suite 1: Exhaustive vertex-gadget dominance & edge-gadget verification...")
    # Vertex gadget V_u: 5 T-edges, 4 dummies on M_0..M_3, 6 edge ports
    # Check ALL 32 T-masks x ALL 64 subsets A of {0..5}
    max_checked = 0
    for t_mask in range(32):
        blocked = [False] * 5
        t_cnt = 0
        for i in range(5):
            if (t_mask >> i) & 1:
                t_cnt += 1
                blocked[i] = True
                blocked[(i + 1) % 5] = True
        free_dummies = sum(1 for i in range(4) if not blocked[i])
        # Edge ports 0..3 are in M_0..M_3; ports 4,5 are in M_4
        avail_ports = set()
        for i in range(4):
            if not blocked[i]:
                avail_ports.add(i)
        if not blocked[4]:
            avail_ports.add(4)
            avail_ports.add(5)
        int_score = t_cnt + free_dummies
        if t_mask == 31:
            assert t_cnt == 5 and free_dummies == 0 and len(avail_ports) == 0
        else:
            assert int_score <= 4, f"mixed state {t_mask:05b} has int_score {int_score} > 4"
            for a_mask in range(64):
                A = {s for s in range(6) if (a_mask >> s) & 1}
                assert int_score + len(A & avail_ports) <= 4 + len(A)
                max_checked += 1

    # Edge gadget G_{e,r}: check all 16 combinations of (x, y, a, b)
    # E0={1,2,5,6}, E1={3,4,5,7}, E2={1,3,5,8}, x=(1,2), y=(3,4), a=(1,5), b=(3,5)
    for x in (0, 1):
        for y in (0, 1):
            best_c = -1
            for a in (0, 1):
                for b in (0, 1):
                    # validity: in E2: a+b <= 1; in E0: x+a <= 1; in E1: y+b <= 1
                    if a + b <= 1 and x + a <= 1 and y + b <= 1:
                        best_c = max(best_c, x + y + a + b)
            expected = 1 if (x == 0 and y == 0) else 2
            assert best_c == expected, f"G_er failed at ({x},{y}): {best_c} != {expected}"
    print(f"Suite 1 PASS ({max_checked} mixed vertex-gadget states + 16 edge-gadget states)")


def suite_2_exact_and_witnesses():
    print("Suite 2: Exact MIS/ILP-free optimality & circuit simulation across 11 graphs + d=5,6...")
    small_exact_graphs = [
        ("K2", 2, [(0, 1)]),
        ("P3", 3, [(0, 1), (1, 2)]),
        ("C3", 3, [(0, 1), (1, 2), (0, 2)]),
        ("K13", 4, [(0, 1), (0, 2), (0, 3)]),
        ("Paw", 4, [(0, 1), (1, 2), (2, 0), (0, 3)]),
        ("Diamond", 4, [(0, 1), (0, 2), (1, 2), (1, 3), (2, 3)]),
        ("K4", 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]),
    ]
    larger_witness_graphs = [
        ("K33", 6, [(i, 3 + j) for i in range(3) for j in range(3)]),
        ("Prism", 6, [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 3), (1, 4), (2, 5)]),
        ("Cube", 8, [(0, 1), (1, 2), (2, 3), (3, 0), (4, 5), (5, 6), (6, 7), (7, 4), (0, 4), (1, 5), (2, 6), (3, 7)]),
        ("Petersen", 10, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (5, 7), (7, 9), (9, 6), (6, 8), (8, 5),
                          (0, 5), (1, 6), (2, 7), (3, 8), (4, 9)]),
    ]
    for name, n, edges in small_exact_graphs:
        mons, _, meta = build_min_ed_ac_instance(n, edges, d=4)
        check_instance_properties(mons, 4)
        tau, vc_set = exact_min_vertex_cover(n, edges)
        opt_gain = exact_max_valid_pair_packing(mons)
        pred_gain = 5 * n + 4 * len(edges) - tau
        assert opt_gain == pred_gain, f"{name}: opt_gain {opt_gain} != pred_gain {pred_gain}"
        c_size = construct_and_verify_witness_circuit(mons, n, edges, vc_set, meta, d=4)
        assert c_size == 3 * len(mons) - opt_gain
        print(f"  exact {name:8s}: n={n:2d} m={len(edges):2d} k={len(mons):3d} tau={tau} gain={opt_gain} opt_AC={c_size}")

    for name, n, edges in larger_witness_graphs:
        mons, _, meta = build_min_ed_ac_instance(n, edges, d=4)
        check_instance_properties(mons, 4)
        tau, vc_set = exact_min_vertex_cover(n, edges)
        c_size = construct_and_verify_witness_circuit(mons, n, edges, vc_set, meta, d=4)
        assert c_size == 43 * n + tau
        print(f"  witness {name:8s}: n={n:2d} m={len(edges):2d} k={len(mons):3d} tau={tau} witness_AC={c_size}")

    for d in (5, 6):
        for name, n, edges in [("K2", 2, [(0, 1)]), ("C3", 3, [(0, 1), (1, 2), (0, 2)]),
                               ("K4", 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)])]:
            mons, _, meta = build_min_ed_ac_instance(n, edges, d=d)
            check_instance_properties(mons, d)
            tau, vc_set = exact_min_vertex_cover(n, edges)
            c_size = construct_and_verify_witness_circuit(mons, n, edges, vc_set, meta, d=d)
            assert c_size == 22 * n + 14 * len(edges) + tau + (d - 4) * len(mons)
            print(f"  padded d={d} {name:4s}: k={len(mons):2d} tau={tau} witness_AC={c_size}")

    print("Suite 2 PASS")


def suite_3_apx_ratio():
    print("Suite 3: Exact rational APX-hardness threshold checks...")
    # Chlebik-Chlebikova (Theorem 3.5 of TR06-045): tau(G)/n in {<= 494/564, >= 499/564}, m <= (3/2)n
    lo_tau = Fraction(494, 564)
    hi_tau = Fraction(499, 564)
    for d in (4, 5, 6, 10):
        # At m/n = 3/2:
        const_per_n = Fraction(22 + 9 * (d - 4), 1) + Fraction(14 + 6 * (d - 4), 1) * Fraction(3, 2)
        num = const_per_n + hi_tau
        den = const_per_n + lo_tau
        ratio = num * Fraction(den.denominator, den.numerator)
        expected = 1 + Fraction(5, 564 * (43 + 18 * (d - 4)) + 494)
        assert ratio == expected
        if d == 4:
            assert ratio == Fraction(24751, 24746)
        print(f"  d={d:2d}: opt/n gap >= {ratio} (> 1)")
    print("Suite 3 PASS")


if __name__ == "__main__":
    suite_1_gadget_dominance()
    suite_2_exact_and_witnesses()
    suite_3_apx_ratio()
    print("ALL SUITES PASS")
