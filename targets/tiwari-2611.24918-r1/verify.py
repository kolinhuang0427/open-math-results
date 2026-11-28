#!/usr/bin/env python3
"""Exact zero-float verification of PROOF.md for tiwari-2611.24918-r1.

Strictly pure integer / Fraction arithmetic:
  - ZERO float literals, ZERO float() calls, ZERO `/` true divisions (audited via AST).
Verifies all 6 suites corresponding to Lemmas 1.1, 2.1, 2.2, 4.1, Theorems 1 & 2, and Proposition 3.
"""

import ast
from collections import deque
from fractions import Fraction
from itertools import product
from pathlib import Path


def ast_audit(path: Path) -> None:
    tree = ast.parse(path.read_text())
    floats = [n.lineno for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, float)]
    float_calls = [
        n.lineno
        for n in ast.walk(tree)
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "float"
    ]
    divs = [n.lineno for n in ast.walk(tree) if isinstance(n, ast.BinOp) and isinstance(n.op, ast.Div)]
    assert not floats and not float_calls and not divs, (floats, float_calls, divs)


# ---------------------------------------------------------------------------
# Shared Exact Appendix A (en_t / sus_t) Game Dynamics Simulator
# ---------------------------------------------------------------------------
def compute_M_from_coords(coords, d):
    nodes = sorted(coords.keys())
    M = {u: set() for u in nodes}
    for i in range(len(nodes)):
        u = nodes[i]
        cu = coords[u]
        for j in range(i + 1, len(nodes)):
            v = nodes[j]
            if abs(cu - coords[v]) <= d:
                M[u].add(v)
                M[v].add(u)
    return M


def step_en_sus(nodes, boards, source, E_set, prev_en):
    """Exact Appendix A recurrence (arXiv:2611.24918v2 main.tex L909-916) via Kosaraju SCC."""
    adj = {u: set() for u in nodes}
    for a, b in E_set:
        adj[a].add(b)
    for b in boards:
        for x in b:
            for y in b:
                if x != y:
                    adj[x].add(y)

    # Kosaraju SCC on G'(E)[prev_en]
    visited = set()
    order = []
    for x in prev_en:
        if x in visited:
            continue
        stack = [(x, 0)]
        while stack:
            node, state = stack.pop()
            if state == 0:
                if node in visited:
                    continue
                visited.add(node)
                stack.append((node, 1))
                for nxt in adj[node]:
                    if nxt in prev_en and nxt not in visited:
                        stack.append((nxt, 0))
            else:
                order.append(node)

    rev = {x: set() for x in prev_en}
    for x in prev_en:
        for y in adj[x]:
            if y in prev_en:
                rev[y].add(x)

    comp_id = {}
    comps = []
    for x in reversed(order):
        if x in comp_id:
            continue
        cid = len(comps)
        comp = set()
        st = [x]
        comp_id[x] = cid
        while st:
            cur = st.pop()
            comp.add(cur)
            for y in rev[cur]:
                if y not in comp_id:
                    comp_id[y] = cid
                    st.append(y)
        comps.append(comp)

    sus = set()
    for a, b in E_set:
        if a != source and a in comp_id and b in comp_id and comp_id[a] == comp_id[b]:
            sus |= comps[comp_id[a]]

    new_en = {source} | sus
    q = deque(new_en)
    while q:
        cur = q.popleft()
        for nxt in adj[cur]:
            if nxt not in new_en:
                new_en.add(nxt)
                q.append(nxt)
    return frozenset(new_en), frozenset(sus)


def simulate_play(coords, d, source, boards, moves):
    M = compute_M_from_coords(coords, d)
    nodes = sorted(coords.keys())
    E = set()
    en = frozenset({source})
    sus_hist = [frozenset()]
    en_hist = [en]
    for kind, (u, v) in moves:
        assert v != source, f"Wire points into source: {u}->{v}"
        assert v in M[u], f"Non-connectable wire: {u}->{v}"
        if kind == "connect":
            assert (u, v) not in E
            for a, b in E:
                assert u not in (a, b) and v not in (a, b), f"Degree > 1 at {u}->{v}"
            E.add((u, v))
        elif kind == "disconnect":
            assert (u, v) in E
            E.remove((u, v))
        else:
            raise ValueError(kind)
        en, sus = step_en_sus(nodes, boards, source, E, en)
        sus_hist.append(sus)
        en_hist.append(en)
    no_source_wire = all(a != source for a, b in E)
    all_en = all(any(u in en for u in b) for b in boards)
    monotone = all(sus_hist[i] <= sus_hist[i + 1] for i in range(len(sus_hist) - 1))
    return no_source_wire and all_en, monotone, sus_hist, en_hist


# ---------------------------------------------------------------------------
# Suite 1: Band-2 Switch Chain Lemma 2.1 (P_{6k+4}^2 for k = 0, 1, 2, 3)
# ---------------------------------------------------------------------------
def perfect_matchings(n, edges):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    pms = []

    def bt(rem, cur):
        if not rem:
            pms.append(frozenset(cur))
            return
        u = min(rem)
        for v in sorted(adj[u] & rem):
            bt(rem - {u, v}, cur + [(u, v)])

    bt(set(range(n)), [])
    return pms


def trace_multigraph_ports(M_edges, B_edges, ports, n):
    adj = [[] for _ in range(n)]
    for u, v in M_edges:
        adj[u].append(v)
        adj[v].append(u)
    for u, v in B_edges:
        adj[u].append(v)
        adj[v].append(u)
    vis = set()
    pairs = []
    for p in sorted(ports):
        if p in vis:
            continue
        cur, prev = p, -1
        vis.add(p)
        while True:
            nxts = [x for x in adj[cur] if x != prev]
            if not nxts:
                break
            prev, cur = cur, nxts[0]
            if cur in vis:
                return None
            vis.add(cur)
        pairs.append((p, cur))
    if len(vis) != n:
        return None
    return frozenset(pairs)


def decode_4switch(pairs, base):
    s0 = frozenset([(base, base + 1), (base + 2, base + 3)])
    s1 = frozenset([(base, base + 2), (base + 1, base + 3)])
    sub = frozenset((u, v) for u, v in pairs if base <= u < base + 4 and base <= v < base + 4)
    if len(sub) != 2:
        return None
    if sub == s0:
        return 0
    if sub == s1:
        return 1
    return None


def suite_1_band2_switch_chains():
    expected_pm_counts = {0: 2, 1: 8, 2: 34, 3: 144}
    expected_state_counts = {0: 2, 1: 3, 2: 5, 3: 8}
    for k in (0, 1, 2, 3):
        n = 6 * k + 4
        # Verify both integer embedding (d = 2) and half-integer Fraction embedding (d = 1)
        int_coords = list(range(n))
        frac_coords = [Fraction(i, 2) for i in range(n)]
        E_int = [(i, j) for i in range(n) for j in range(i + 1, n) if abs(int_coords[i] - int_coords[j]) <= 2]
        E_frac = [
            (i, j) for i in range(n) for j in range(i + 1, n) if abs(frac_coords[i] - frac_coords[j]) <= Fraction(1)
        ]
        E_band2 = [(i, j) for i in range(n) for j in range(i + 1, min(n, i + 3))]
        assert E_int == E_band2 and E_frac == E_band2

        B_int = frozenset((6 * j + 4, 6 * j + 5) for j in range(k))
        ports = set(range(n)) - {v for e in B_int for v in e}
        pms = perfect_matchings(n, E_band2)
        assert len(pms) == expected_pm_counts[k]

        states = set()
        for pm in pms:
            out = trace_multigraph_ports(pm, B_int, ports, n)
            if out is None:
                continue
            tup = tuple(decode_4switch(out, 6 * j) for j in range(k + 1))
            assert all(x in (0, 1) for x in tup), f"Cross-switch path at k={k}: {out}"
            states.add(tup)

        expected = {
            tup for tup in product((0, 1), repeat=k + 1) if all(tup[j] + tup[j + 1] <= 1 for j in range(k))
        }
        assert states == expected and len(states) == expected_state_counts[k]


# ---------------------------------------------------------------------------
# Suite 2: Two-Port NEQ and 1-IN-3 Gadgets (Lemma 2.2)
# ---------------------------------------------------------------------------
def sw_pm(base, state):
    return ((base, base + 1), (base + 2, base + 3)) if state == 0 else ((base, base + 2), (base + 1, base + 3))


def decompose_multigraph(M_edges, B_edges, ports, n):
    """Decompose a degree-{1,2} multigraph on 0..n-1 into open port paths and isolated closed cycles."""
    adj = [[] for _ in range(n)]
    for u, v in M_edges:
        adj[u].append(v)
        adj[v].append(u)
    for u, v in B_edges:
        adj[u].append(v)
        adj[v].append(u)
    vis = set()
    paths = []
    for p in sorted(ports):
        if p in vis:
            continue
        cur, prev = p, -1
        vis.add(p)
        length = 1
        while True:
            nxts = [x for x in adj[cur] if x != prev]
            if not nxts:
                break
            prev, cur = cur, nxts[0]
            assert cur not in vis, "Port path entered a cycle"
            vis.add(cur)
            length += 1
        assert cur in ports and cur != p
        paths.append((p, cur, length))
    cycles = set()
    for start in range(n):
        if start in vis:
            continue
        assert len(adj[start]) == 2
        cur = start
        prev = adj[start][1]
        cyc = []
        while cur not in vis:
            vis.add(cur)
            cyc.append(cur)
            nxts = [x for x in adj[cur] if x != prev]
            assert len(nxts) == 1
            prev, cur = cur, nxts[0]
        assert cur == start and len(cyc) >= 2
        cycles.add(frozenset(cyc))
    assert len(vis) == n
    return paths, frozenset(cycles)


def suite_2_two_port_gadgets():
    # 2a. NEQ(S0, S1)
    B_neq = frozenset([(1, 5), (2, 6), (3, 7)])
    expected_neq_fail = {
        (0, 0): ([(0, 4, 4)], frozenset({frozenset({2, 3, 6, 7})})),
        (1, 1): ([(0, 4, 4)], frozenset({frozenset({1, 3, 5, 7})})),
    }
    surv_neq = []
    for s0 in (0, 1):
        for s1 in (0, 1):
            M = frozenset(sw_pm(0, s0) + sw_pm(4, s1))
            res = trace_multigraph_ports(M, B_neq, {0, 4}, 8)
            paths, cycles = decompose_multigraph(M, B_neq, {0, 4}, 8)
            if res is not None:
                assert res == frozenset([(0, 4)])
                assert paths == [(0, 4, 8)] and not cycles
                surv_neq.append((s0, s1))
            else:
                assert (paths, cycles) == expected_neq_fail[(s0, s1)]
    assert surv_neq == [(0, 1), (1, 0)]

    # 2b. 1-IN-3(S0, S1, S2)
    B_1in3 = frozenset([(1, 4), (2, 9), (3, 6), (5, 10), (7, 8)])
    expected_1in3_fail = {
        (0, 0, 0): ([(0, 11, 6)], frozenset({frozenset({2, 3, 6, 7, 8, 9})})),
        (0, 1, 1): ([(0, 11, 8)], frozenset({frozenset({5, 7, 8, 10})})),
        (1, 0, 1): ([(0, 11, 4)], frozenset({frozenset({1, 3, 4, 5, 6, 7, 8, 10})})),
        (1, 1, 0): ([(0, 11, 8)], frozenset({frozenset({1, 3, 4, 6})})),
        (1, 1, 1): ([(0, 11, 4)], frozenset({frozenset({1, 3, 4, 6}), frozenset({5, 7, 8, 10})})),
    }
    surv_1in3 = []
    for s0 in (0, 1):
        for s1 in (0, 1):
            for s2 in (0, 1):
                M = frozenset(sw_pm(0, s0) + sw_pm(4, s1) + sw_pm(8, s2))
                res = trace_multigraph_ports(M, B_1in3, {0, 11}, 12)
                paths, cycles = decompose_multigraph(M, B_1in3, {0, 11}, 12)
                if res is not None:
                    assert res == frozenset([(0, 11)])
                    assert paths == [(0, 11, 12)] and not cycles
                    surv_1in3.append((s0, s1, s2))
                else:
                    assert (paths, cycles) == expected_1in3_fail[(s0, s1, s2)]
    assert surv_1in3 == [(0, 0, 1), (0, 1, 0), (1, 0, 0)]


# ---------------------------------------------------------------------------
# Suite 3: End-to-End 3-SAT -> R^1 Reduction & Exact Appendix A Verification
# ---------------------------------------------------------------------------
def reduce_3sat_to_r1(n_vars, clauses):
    assert n_vars >= 1 and len(clauses) >= 1
    coords = {"s": -20, "p3": -19, "p1": -14, "p2": -13}
    boards = []

    pos_occs = {v: [] for v in range(1, n_vars + 1)}
    neg_occs = {v: [] for v in range(1, n_vars + 1)}
    for ci, cl in enumerate(clauses):
        assert len(cl) == 3
        for li, lit in enumerate(cl):
            if lit > 0:
                pos_occs[lit].append((ci, li))
            else:
                neg_occs[-lit].append((ci, li))

    clusters = []
    cid = 0

    def alloc_chain(k):
        nonlocal cid
        n_v = 6 * k + 4
        base_x = 30 * cid
        my_cid = cid
        cid += 1
        nodes = [f"c{my_cid}_v{i}" for i in range(n_v)]
        for i, nm in enumerate(nodes):
            coords[nm] = base_x + i
        int_boards = []
        for j in range(k):
            b = [nodes[6 * j + 4], nodes[6 * j + 5]]
            boards.append(b)
            int_boards.append(tuple(b))
        clusters.append((k, nodes, int_boards))
        return [tuple(nodes[6 * j : 6 * j + 4]) for j in range(k + 1)]

    lit_switch = {}
    neq_pairs = []

    for v in range(1, n_vars + 1):
        Bp0, Cp0, Cm0, Bm0 = alloc_chain(3)
        B_pos, C_pos = [Bp0], [Cp0]
        for occ in pos_occs[v]:
            Ai, Bi, Ci = alloc_chain(2)
            lit_switch[occ] = Ai
            B_pos.append(Bi)
            C_pos.append(Ci)
        Lp = len(B_pos)
        for i in range(Lp):
            neq_pairs.append((C_pos[i], B_pos[(i + 1) % Lp]))

        B_neg, C_neg = [Bm0], [Cm0]
        for occ in neg_occs[v]:
            Ai, Bi, Ci = alloc_chain(2)
            lit_switch[occ] = Ai
            B_neg.append(Bi)
            C_neg.append(Ci)
        Lm = len(B_neg)
        for j in range(Lm):
            neq_pairs.append((C_neg[j], B_neg[(j + 1) % Lm]))

    gadgets = []
    for sw0, sw1 in neq_pairs:
        boards.append([sw0[1], sw1[1]])
        boards.append([sw0[2], sw1[2]])
        boards.append([sw0[3], sw1[3]])
        gadgets.append((sw0[0], sw1[0]))

    for ci in range(len(clauses)):
        s0, s1, s2 = lit_switch[(ci, 0)], lit_switch[(ci, 1)], lit_switch[(ci, 2)]
        boards.append([s0[1], s1[0]])
        boards.append([s0[2], s2[1]])
        boards.append([s0[3], s1[2]])
        boards.append([s1[1], s2[2]])
        boards.append([s1[3], s2[0]])
        gadgets.append((s0[0], s2[3]))

    for t in range(len(gadgets) - 1):
        boards.append([gadgets[t][1], gadgets[t + 1][0]])

    b_star = ["p1", "p2", "p3", gadgets[0][0]]
    b_sink = [gadgets[-1][1]]
    all_boards = [b_star] + boards + [b_sink]

    m = len(clauses)
    P = [u for b in all_boards for u in b]
    assert len(P) == len(set(P)) == 22 * n_vars + 48 * m + 3
    assert len(all_boards) == 11 * n_vars + 24 * m + 1
    assert len(P) - 1 == 2 * len(all_boards)
    assert len(set(coords.values())) == len(coords)
    assert min(coords.values()) == -20
    assert max(coords.values()) <= 30 * (n_vars + 3 * m) - 9
    return coords, 2, "s", all_boards, clusters, gadgets, pos_occs, neg_occs


def chain_pm_from_states(nodes, states):
    k = len(states) - 1
    used_l = [False] * (k + 1)
    used_r = [False] * (k + 1)
    wires = []
    for j in range(k):
        assert states[j] + states[j + 1] <= 1
        if states[j] == 0:
            wires.append((nodes[6 * j + 2], nodes[6 * j + 4]))
            wires.append((nodes[6 * j + 3], nodes[6 * j + 5]))
            used_r[j] = True
        else:
            wires.append((nodes[6 * j + 4], nodes[6 * j + 6]))
            wires.append((nodes[6 * j + 5], nodes[6 * j + 7]))
            used_l[j + 1] = True
    for j in range(k + 1):
        b = 6 * j
        if states[j] == 1:
            assert not used_l[j] and not used_r[j]
            wires.append((nodes[b], nodes[b + 2]))
            wires.append((nodes[b + 1], nodes[b + 3]))
        else:
            if not used_l[j]:
                wires.append((nodes[b], nodes[b + 1]))
            if not used_r[j]:
                wires.append((nodes[b + 2], nodes[b + 3]))
    return wires


def verify_sat_play(n_vars, clauses, assignment):
    coords, d, source, boards, clusters, gadgets, pos_occs, neg_occs = reduce_3sat_to_r1(n_vars, clauses)
    M_int = compute_M_from_coords(coords, d)
    # Also confirm half-integer Fraction scaling with d = 1 yields identical M!
    frac_coords = {u: Fraction(val, 2) for u, val in coords.items()}
    assert compute_M_from_coords(frac_coords, Fraction(1)) == M_int
    # Verify exact isolation of source and anchor loop, max degree 4
    assert M_int["s"] == {"p3"} and M_int["p3"] == {"s"}
    assert M_int["p1"] == {"p2"} and M_int["p2"] == {"p1"}
    assert max(len(nb) for nb in M_int.values()) == 4

    chosen_lit = {}
    for ci, cl in enumerate(clauses):
        for li, lit in enumerate(cl):
            val = assignment[abs(lit)] if lit > 0 else (1 - assignment[abs(lit)])
            if val == 1:
                chosen_lit[ci] = li
                break
        assert ci in chosen_lit

    c_ptr = 0
    wire_edges = []
    for v in range(1, n_vars + 1):
        xv = assignment[v]
        _, nodes, _ = clusters[c_ptr]
        c_ptr += 1
        wire_edges.extend(chain_pm_from_states(nodes, [1 - xv, xv, 1 - xv, xv]))
        for ci, li in pos_occs[v]:
            _, nodes, _ = clusters[c_ptr]
            c_ptr += 1
            a_st = 1 if chosen_lit[ci] == li else 0
            wire_edges.extend(chain_pm_from_states(nodes, [a_st, 1 - xv, xv]))
        for ci, li in neg_occs[v]:
            _, nodes, _ = clusters[c_ptr]
            c_ptr += 1
            a_st = 1 if chosen_lit[ci] == li else 0
            wire_edges.extend(chain_pm_from_states(nodes, [a_st, xv, 1 - xv]))

    w_adj = {}
    for u, v in wire_edges:
        assert v in M_int[u]
        w_adj[u] = v
        w_adj[v] = u
    b_adj = {}
    for b in boards[1:-1]:
        assert len(b) == 2
        b_adj[b[0]] = b[1]
        b_adj[b[1]] = b[0]

    moves = [
        ("connect", ("s", "p3")),
        ("connect", ("p1", "p2")),
        ("disconnect", ("s", "p3")),
    ]
    cur = gadgets[0][0]
    visited_wires = 0
    while True:
        nxt = w_adj[cur]
        moves.append(("connect", (cur, nxt)))
        visited_wires += 1
        if nxt == gadgets[-1][1]:
            break
        cur = b_adj[nxt]
    assert visited_wires == len(wire_edges)
    assert len(moves) == len(boards) + 2

    won, mono, _, _ = simulate_play(coords, d, source, boards, moves)
    assert won and mono


def raw_has_ham_path_matching(coords, d, boards, x0, y0):
    """Exact zero-shortcut solver directly on coordinate-derived M and raw boards (no Lemma 2.1/2.2 assumptions).

    1. Extracts connected components of M[P_core] directly from |coords[u] - coords[v]| <= d.
    2. For each component C, enumerates ALL perfect matchings of M[C] that form zero closed cycles
       with intra-C boards of B_2, recording their exact induced port pairings on C's external ports.
    3. Backtracks over component port-pairings with incremental cycle/path-endpoint pruning (Union-Find)
       to decide whether ANY global perfect matching W_0 of M[P_core] makes (P_core, W_0 U B_2) a single
       Hamiltonian path from x0 to y0.
    """
    M = compute_M_from_coords(coords, d)
    b_edges = []
    b_adj = {}
    for b in boards[1:-1]:
        assert len(b) == 2
        b_edges.append((b[0], b[1]))
        b_adj[b[0]] = b[1]
        b_adj[b[1]] = b[0]
    core_nodes = sorted(set(b_adj.keys()) | {x0, y0})
    core_set = set(core_nodes)
    M_core = {u: sorted(v for v in M[u] if v in core_set) for u in core_nodes}

    # 1. Connected components of M_core
    vis = set()
    comps = []
    for u in core_nodes:
        if u in vis:
            continue
        comp = []
        q = deque([u])
        vis.add(u)
        while q:
            cur = q.popleft()
            comp.append(cur)
            for nb in M_core[cur]:
                if nb not in vis:
                    vis.add(nb)
                    q.append(nb)
        comps.append(sorted(comp))

    # 2. For each component, enumerate ALL raw perfect matchings of M[comp] with zero intra-comp cycles
    comp_options = []
    ext_boards = []
    comp_of = {}
    for ci, comp in enumerate(comps):
        for u in comp:
            comp_of[u] = ci
    for u, v in b_edges:
        if comp_of[u] != comp_of[v]:
            ext_boards.append((u, v))

    # Note: intra-component boards whose endpoints sit in the SAME component C:
    # A board (u, v) is "internal" to C if both u, v in C, EXCEPT wait: in single-polarity variables (d_v = 0),
    # NEQ(C0, B0) has boards between two distinct switches of the SAME P_22^2 component!
    # That STILL works identically: EVERY intra-C board is included in C's local trace, leaving only
    # ports of C that touch x0, y0, or ext_boards!
    ext_port_set = {x0, y0} | {u for e in ext_boards for u in e}

    for ci, comp in enumerate(comps):
        idx = {u: i for i, u in enumerate(comp)}
        c_set = set(comp)
        e_int = [(idx[u], idx[v]) for u in comp for v in M_core[u] if u < v]
        b_int = [(idx[u], idx[v]) for u, v in b_edges if u in c_set and v in c_set]
        ports_idx = {idx[u] for u in comp if u in ext_port_set}
        pms = perfect_matchings(len(comp), e_int)
        opts = set()
        for pm in pms:
            traced = trace_multigraph_ports(pm, b_int, ports_idx, len(comp))
            if traced is not None:
                opts.add(frozenset((comp[a], comp[b]) for a, b in traced))
        if not opts:
            return False
        comp_options.append((ci, sorted(ports_idx), list(opts)))

    # Order components to maximize already-touched external boards (greedy incremental cycle pruning!)
    ext_b_adj = {}
    for u, v in ext_boards:
        ext_b_adj[u] = v
        ext_b_adj[v] = u

    # Build adjacency between components via ext_boards for good backtracking order
    n_c = len(comps)
    order = []
    in_ord = set()
    # Start from component with fewest options
    first_c = min(range(n_c), key=lambda i: len(comp_options[i][2]))
    order.append(first_c)
    in_ord.add(first_c)
    while len(order) < n_c:
        best = None
        best_score = -1
        for i in range(n_c):
            if i in in_ord:
                continue
            links = sum(1 for u, v in ext_boards if (comp_of[u] == i and comp_of[v] in in_ord) or (comp_of[v] == i and comp_of[u] in in_ord))
            score = links * 100 - len(comp_options[i][2])
            if score > best_score:
                best_score = score
                best = i
        order.append(best)
        in_ord.add(best)

    # Precompute which ext_boards become active at each step of `order`
    step_boards = [[] for _ in range(n_c)]
    seen_c = set()
    for step, ci in enumerate(order):
        seen_c.add(ci)
        for u, v in ext_boards:
            cu, cv = comp_of[u], comp_of[v]
            if (cu == ci and cv in seen_c) or (cv == ci and cu in seen_c):
                step_boards[step].append((u, v))

    # Incremental path-endpoint tracking (no cycles, and premature x0-y0 path forbidden!)
    end_of = {u: u for u in ext_port_set}

    def bt(step):
        if step == n_c:
            # Verify single path x0 <-> y0 covering all ext_port_set
            return end_of[x0] == y0
        ci = order[step]
        active_b = step_boards[step]
        for opt in comp_options[ci][2]:
            # Add edges from opt + active_b sequentially, rolling back on cycle or premature x0-y0!
            added = []
            ok = True
            edges_to_add = list(opt) + active_b
            for u, v in edges_to_add:
                eu = end_of[u]
                ev = end_of[v]
                if eu == v:
                    # Closed cycle!
                    ok = False
                    break
                # Check premature x0-y0 connection (before the very last edge!)
                if (eu == x0 and ev == y0) or (eu == y0 and ev == x0):
                    if step < n_c - 1 or (u, v) != edges_to_add[-1]:
                        # Wait: could there be more edges in remaining components? If yes, x0-y0 closed early!
                        if step < n_c - 1:
                            ok = False
                            break
                        # At last step, check if any other edge remains to be added!
                        if len(added) + 1 < len(edges_to_add):
                            ok = False
                            break
                added.append((u, v, eu, ev))
                end_of[eu] = ev
                end_of[ev] = eu
            if ok:
                if bt(step + 1):
                    return True
            for u, v, eu, ev in reversed(added):
                end_of[eu] = u
                end_of[ev] = v
                end_of[u] = eu
                end_of[v] = ev
        return False

    return bt(0)


def suite_3_end_to_end_3sat():
    # 3a. Single-polarity variable test (x2 has d_2^- = 0! x1 appears both signs)
    verify_sat_play(2, [(1, 2, 2), (-1, 2, 2)], {1: 0, 2: 1})
    verify_sat_play(2, [(1, 2, 2), (-1, 2, 2)], {1: 1, 2: 1})

    # 3b. Unique-solution 2-variable 3-SAT: (x1 v x2 v x2) ^ (~x1 v ~x2 v ~x2) ^ (~x1 v x2 v x2) -> x1=0, x2=1
    verify_sat_play(2, [(1, 2, 2), (-1, -2, -2), (-1, 2, 2)], {1: 0, 2: 1})

    # 3c. Pure positive single-clause test (d_1^- = 0!)
    verify_sat_play(1, [(1, 1, 1)], {1: 1})

    # 3d. UNSAT 1-variable formula: (x1 v x1 v x1) ^ (~x1 v ~x1 v ~x1)
    #     Verify BOTH via exhaustive 125,000 cluster-state search AND direct raw coordinate-graph DFS!
    unsat1 = [(1, 1, 1), (-1, -1, -1)]
    coords, d, source, boards, clusters, gadgets, _, _ = reduce_3sat_to_r1(1, unsat1)
    assert not raw_has_ham_path_matching(coords, d, boards, gadgets[0][0], gadgets[-1][1])

    valid_chain = {
        2: [(a, b, c) for a in (0, 1) for b in (0, 1) for c in (0, 1) if a + b <= 1 and b + c <= 1],
        3: [
            (a, b, c, e)
            for a in (0, 1)
            for b in (0, 1)
            for c in (0, 1)
            for e in (0, 1)
            if a + b <= 1 and b + c <= 1 and c + e <= 1
        ],
    }
    wins = 0
    for st0 in valid_chain[3]:
        for pos_st in product(valid_chain[2], repeat=3):
            Bps = [st0[0]] + [s[1] for s in pos_st]
            Cps = [st0[1]] + [s[2] for s in pos_st]
            if not all(Cps[i] != Bps[(i + 1) % 4] for i in range(4)):
                continue
            if sum(s[0] for s in pos_st) != 1:
                continue
            for neg_st in product(valid_chain[2], repeat=3):
                Bms = [st0[3]] + [s[1] for s in neg_st]
                Cms = [st0[2]] + [s[2] for s in neg_st]
                if not all(Cms[i] != Bms[(i + 1) % 4] for i in range(4)):
                    continue
                if sum(s[0] for s in neg_st) != 1:
                    continue
                wins += 1
    assert wins == 0

    # 3e. Raw coordinate-graph DFS on SAT formula (x1 v x1 v x1) confirms True (exact sanity check on DFS!)
    c_sat, d_sat, _, b_sat, _, g_sat, _, _ = reduce_3sat_to_r1(1, [(1, 1, 1)])
    assert raw_has_ham_path_matching(c_sat, d_sat, b_sat, g_sat[0][0], g_sat[-1][1])

    # 3f. UNSAT 2-variable 4-clause formula via raw coordinate-graph DFS!
    unsat2 = [(1, 2, 2), (1, -2, -2), (-1, 2, 2), (-1, -2, -2)]
    c_u2, d_u2, _, b_u2, _, g_u2, _, _ = reduce_3sat_to_r1(2, unsat2)
    assert not raw_has_ham_path_matching(c_u2, d_u2, b_u2, g_u2[0][0], g_u2[-1][1])


# ---------------------------------------------------------------------------
# Suite 4: Unit Interval Anchored Hamiltonian Path Characterization (Lemma 4.1 / Thm 2a)
# ---------------------------------------------------------------------------
def all_connected_uigs(n):
    res = []

    def gen(i, prev_r, cur):
        if i == n:
            if all(cur[u] >= u + 1 for u in range(n - 1)):
                res.append(tuple(cur))
            return
        for r in range(max(i, prev_r), n):
            gen(i + 1, r, cur + [r])

    gen(0, 0, [])
    return res


def has_ham_path_dp(n, r_arr, start):
    adj = [[] for _ in range(n)]
    for u in range(n):
        for v in range(u + 1, r_arr[u] + 1):
            adj[u].append(v)
            adj[v].append(u)
    full = (1 << n) - 1
    dp = [0] * (1 << n)
    dp[1 << start] = 1 << start
    for mask in range(1 << n):
        cur = dp[mask]
        if not cur:
            continue
        for u in range(n):
            if (cur >> u) & 1:
                for v in adj[u]:
                    if not ((mask >> v) & 1):
                        dp[mask | (1 << v)] |= 1 << v
    return dp[full] != 0


def build_explicit_ham_path_2jump(n, r_arr, start):
    if start == 0:
        return list(range(n))
    if start == n - 1:
        return list(range(n - 1, -1, -1))
    if all(r_arr[i] >= i + 2 for i in range(0, start)):
        if start % 2 == 0:
            path = list(range(start, -1, -2)) + list(range(1, start, 2)) + list(range(start + 1, n))
        else:
            path = list(range(start, 0, -2)) + list(range(0, start, 2)) + list(range(start + 1, n))
        return path
    if all(r_arr[i] >= i + 2 for i in range(start - 1, n - 2)):
        # Reverse order i -> n - 1 - i, apply left construction, reverse labels back
        rev_r = [0] * n
        for u in range(n):
            for v in range(u, r_arr[u] + 1):
                ru, rv = (n - 1) - v, (n - 1) - u
                if rv > rev_r[ru]:
                    rev_r[ru] = rv
        rev_path = build_explicit_ham_path_2jump(n, rev_r, (n - 1) - start)
        return [(n - 1) - x for x in rev_path]
    return None


def suite_4_uig_anchored_ham_path():
    total = 0
    yes_cnt = 0
    for n in range(2, 9):
        for r_arr in all_connected_uigs(n):
            adj_set = {(u, v) for u in range(n) for v in range(u + 1, r_arr[u] + 1)}
            for start in range(n):
                total += 1
                dp_ans = has_ham_path_dp(n, r_arr, start)
                path = build_explicit_ham_path_2jump(n, r_arr, start)
                assert dp_ans == (path is not None), f"Mismatch at n={n}, r={r_arr}, start={start}"
                if path is not None:
                    yes_cnt += 1
                    assert len(path) == n and set(path) == set(range(n)) and path[0] == start
                    for i in range(n - 1):
                        a, b = path[i], path[i + 1]
                        if a > b:
                            a, b = b, a
                        assert (a, b) in adj_set
    assert total == 4706 and yes_cnt > 0


# ---------------------------------------------------------------------------
# Suite 5: Disjoint-Clique + Size-<=2 Boards Linear-Time Characterization (Thm 2b)
# ---------------------------------------------------------------------------
def euler_disjoint_clique_pred(n_cliques, c_start, size2_boards, size1_cliques):
    if len(size1_cliques) >= 2:
        return False
    adj = [set() for _ in range(n_cliques)]
    deg = [0] * n_cliques
    for u, v in size2_boards:
        adj[u].add(v)
        adj[v].add(u)
        deg[u] += 1
        deg[v] += 1
    vis = {c_start}
    stack = [c_start]
    while stack:
        x = stack.pop()
        for y in adj[x]:
            if y not in vis:
                vis.add(y)
                stack.append(y)
    for c in range(n_cliques):
        if deg[c] > 0 and c not in vis:
            return False
    odd = [c for c in range(n_cliques) if deg[c] % 2 == 1]
    if len(size1_cliques) == 1:
        c_end = size1_cliques[0]
        if c_end not in vis:
            return False
        if c_start == c_end:
            return len(odd) == 0
        return set(odd) == {c_start, c_end}
    if len(size2_boards) == 0:
        return True
    return len(odd) == 0 or (len(odd) == 2 and c_start in odd)


def exact_disjoint_clique_path(n_cliques, c_start, size2_boards, size1_cliques):
    if len(size1_cliques) >= 2:
        return False
    m = len(size2_boards)
    if m == 0:
        return True if len(size1_cliques) == 0 else (size1_cliques[0] == c_start)
    used = [False] * m

    def bt(cur_c, count):
        if count == m:
            return True if len(size1_cliques) == 0 else (cur_c == size1_cliques[0])
        for i in range(m):
            if used[i]:
                continue
            u, v = size2_boards[i]
            if u == cur_c:
                used[i] = True
                if bt(v, count + 1):
                    return True
                used[i] = False
            if v == cur_c and u != v:
                used[i] = True
                if bt(u, count + 1):
                    return True
                used[i] = False
        return False

    return bt(c_start, 0)


def realize_disjoint_clique_instance(n_cliques, c_start, size2_boards, size1_cliques):
    """Build a distinct-integer R^1 realization of a Theorem 2(b) disjoint-clique instance."""
    clique_socks = [[] for _ in range(n_cliques)]
    clique_socks[c_start].append("x0")
    s2_pairs = []
    non_anchor_boards = []
    for idx, (cu, cv) in enumerate(size2_boards):
        u_sock = f"b{idx}_0"
        v_sock = f"b{idx}_1"
        clique_socks[cu].append(u_sock)
        clique_socks[cv].append(v_sock)
        s2_pairs.append((cu, cv, u_sock, v_sock))
        non_anchor_boards.append([u_sock, v_sock])
    s1_socks = []
    for idx, ce in enumerate(size1_cliques):
        y_sock = f"y{idx}"
        clique_socks[ce].append(y_sock)
        s1_socks.append((ce, y_sock))
        non_anchor_boards.append([y_sock])

    max_c = max((len(socks) for socks in clique_socks), default=0)
    d = max(1, max_c)
    step = 10 * d
    coords = {"s": -2 * step, "p3": -2 * step + 1, "p1": -step, "p2": -step + 1}
    for c in range(n_cliques):
        for off, sock in enumerate(clique_socks[c]):
            coords[sock] = c * step + off
    assert len(set(coords.values())) == len(coords)

    M = compute_M_from_coords(coords, d)
    assert M["s"] == {"p3"} and M["p3"] == {"s"}
    assert M["p1"] == {"p2"} and M["p2"] == {"p1"}
    for c in range(n_cliques):
        c_set = set(clique_socks[c])
        for u in c_set:
            assert M[u] == c_set - {u}
    boards = [["p1", "p2", "p3", "x0"]] + non_anchor_boards
    return coords, d, boards, s2_pairs, s1_socks


def verify_disjoint_clique_monotone_win(n_cliques, c_start, size2_boards, size1_cliques):
    coords, d, boards, s2_pairs, s1_socks = realize_disjoint_clique_instance(
        n_cliques, c_start, size2_boards, size1_cliques
    )
    inc = [[] for _ in range(n_cliques)]
    for e_idx, (cu, cv, _, _) in enumerate(s2_pairs):
        inc[cu].append((cv, e_idx))
        if cu != cv:
            inc[cv].append((cu, e_idx))
    used_e = [False] * len(s2_pairs)
    ptr = [0] * n_cliques
    stack = [(c_start, None)]
    rev_trail = []
    while stack:
        u, in_info = stack[-1]
        while ptr[u] < len(inc[u]) and used_e[inc[u][ptr[u]][1]]:
            ptr[u] += 1
        if ptr[u] < len(inc[u]):
            v, e_idx = inc[u][ptr[u]]
            ptr[u] += 1
            used_e[e_idx] = True
            stack.append((v, (e_idx, u, v)))
        else:
            stack.pop()
            if in_info is not None:
                rev_trail.append(in_info)
    trail = list(reversed(rev_trail))
    assert len(trail) == len(s2_pairs)

    moves = [
        ("connect", ("s", "p3")),
        ("connect", ("p1", "p2")),
        ("disconnect", ("s", "p3")),
    ]
    cur_sock = "x0"
    for e_idx, from_c, to_c in trail:
        cu, cv, u_s, v_s = s2_pairs[e_idx]
        if from_c == cu and to_c == cv:
            enter_s, exit_s = u_s, v_s
        else:
            assert from_c == cv and to_c == cu
            enter_s, exit_s = v_s, u_s
        moves.append(("connect", (cur_sock, enter_s)))
        cur_sock = exit_s
    if len(s1_socks) == 1:
        end_c, y_sock = s1_socks[0]
        assert (trail[-1][2] if trail else c_start) == end_c
        moves.append(("connect", (cur_sock, y_sock)))

    won, mono, _, _ = simulate_play(coords, d, "s", boards, moves)
    assert won and mono


def verify_disjoint_clique_no_bfs(n_cliques, c_start, size2_boards, size1_cliques):
    """Exhaustive Appendix A BFS over all legal plays certifying non-winnability."""
    coords, d, boards, _, _ = realize_disjoint_clique_instance(
        n_cliques, c_start, size2_boards, size1_cliques
    )
    M = compute_M_from_coords(coords, d)
    nodes = sorted(coords.keys())
    dir_edges = [(u, v) for u in nodes for v in sorted(M[u]) if v != "s"]
    start = (frozenset(), frozenset({"s"}), frozenset())
    q = deque([start])
    seen = {start}
    while q:
        E, en, sus = q.popleft()
        assert not (all(a != "s" for a, _ in E) and all(any(u in en for u in b) for b in boards))
        used = {u for e in E for u in e}
        for a, b in dir_edges:
            if a not in used and b not in used:
                E2 = E | {(a, b)}
                en2, sus2 = step_en_sus(nodes, boards, "s", E2, en)
                st = (E2, en2, sus2)
                if st not in seen:
                    seen.add(st)
                    q.append(st)
        for e in E:
            E2 = E - {e}
            en2, sus2 = step_en_sus(nodes, boards, "s", E2, en)
            st = (E2, en2, sus2)
            if st not in seen:
                seen.add(st)
                q.append(st)


def suite_5_disjoint_clique_p():
    state = 424242

    def rand_int(k):
        nonlocal state
        state = (1103515245 * state + 12345) & 0x7FFFFFFF
        return state % k

    yes_cnt = 0
    no_cnt = 0
    sim_yes_tested = 0
    for _ in range(400):
        nc = 1 + rand_int(5)
        c_start = rand_int(nc)
        m = rand_int(7)
        s2 = [(rand_int(nc), rand_int(nc)) for _ in range(m)]
        ns1 = rand_int(3)
        s1 = [rand_int(nc) for _ in range(ns1)]
        p = euler_disjoint_clique_pred(nc, c_start, s2, s1)
        e = exact_disjoint_clique_path(nc, c_start, s2, s1)
        assert p == e
        if p:
            yes_cnt += 1
            if sim_yes_tested < 25:
                verify_disjoint_clique_monotone_win(nc, c_start, s2, s1)
                sim_yes_tested += 1
        else:
            no_cnt += 1
    assert yes_cnt > 50 and no_cnt > 50 and sim_yes_tested == 25

    # Explicit Theorem 2(b) regime checks under exact Appendix A dynamics
    yes_cases = [
        (3, 1, [], []),  # |B_1| = 0, E(H) = empty
        (3, 0, [(0, 0), (0, 1), (1, 0)], []),  # |B_1| = 0, closed Eulerian circuit + self-loop + isolated clique
        (3, 0, [(0, 1), (1, 1), (1, 2)], []),  # |B_1| = 0, open trail from c_start + self-loop
        (2, 0, [(0, 0), (0, 1), (1, 0)], [0]),  # |B_1| = 1, c_end == c_start
        (3, 0, [(0, 1), (1, 1), (1, 2)], [2]),  # |B_1| = 1, c_end != c_start
    ]
    for case in yes_cases:
        assert euler_disjoint_clique_pred(*case)
        verify_disjoint_clique_monotone_win(*case)

    no_cases = [
        (2, 0, [], [0, 0]),  # |B_1| = 2
        (2, 0, [(1, 1)], []),  # disconnected edge
        (3, 0, [(0, 1), (1, 0), (1, 2)], []),  # odd degrees {1, 2}, c_start = 0
        (2, 0, [], [1]),  # |B_1| = 1, c_end unreachable
        (2, 0, [(0, 1)], [0]),  # |B_1| = 1, c_end == c_start with odd degrees
    ]
    for case in no_cases:
        assert not euler_disjoint_clique_pred(*case)
        verify_disjoint_clique_no_bfs(*case)


# ---------------------------------------------------------------------------
# Suite 6: 7-Socket R^1 Temporary Battery (Proposition 3) & prop:battery Obstruction
# ---------------------------------------------------------------------------
def suite_6_r1_temporary_battery():
    # 6a. Verify prop:battery from arXiv:2611.24918v2 is NOT a unit interval graph (induced claws + C_6)
    pb_edges = {("x", "p"), ("x", "z"), ("p", "q"), ("p", "t"), ("y", "r"), ("q", "r"), ("z", "s"), ("r", "s")}
    pb_adj = {u: set() for u in ["t", "p", "q", "r", "x", "y", "z", "s"]}
    for u, v in pb_edges:
        pb_adj[u].add(v)
        pb_adj[v].add(u)
    # Induced claw at p: {q, t, x} mutually non-adjacent
    for a, b in [("q", "t"), ("q", "x"), ("t", "x")]:
        assert b not in pb_adj[a]
    assert {"q", "t", "x"} <= pb_adj["p"]
    # Induced claw at r: {q, s, y} mutually non-adjacent
    for a, b in [("q", "s"), ("q", "y"), ("s", "y")]:
        assert b not in pb_adj[a]
    assert {"q", "s", "y"} <= pb_adj["r"]
    # Induced C_6: p - q - r - s - z - x - p
    c6 = ["p", "q", "r", "s", "z", "x"]
    c6_set = set(c6)
    for i, u in enumerate(c6):
        assert pb_adj[u] & c6_set == {c6[(i - 1) % 6], c6[(i + 1) % 6]}

    # 6b. Verify our 7-socket R^1 battery at integers {0,1,2, 10,11,12, 20,21} with d = 1
    coords = {"t": 0, "p": 1, "q": 2, "s": 10, "r": 11, "y": 12, "x": 20, "z": 21}
    boards = [["t"], ["p", "q", "r"], ["x", "y", "z"]]
    source = "s"
    M = compute_M_from_coords(coords, 1)
    M_edges = {(u, v) for u in M for v in M[u] if u < v}
    assert M_edges == {("p", "q"), ("p", "t"), ("r", "s"), ("r", "y"), ("x", "z")}

    # Verify explicit 9-move play & exact step-by-step (sus_t, en_t) table from PROOF.md Section 5!
    moves9 = [
        ("connect", ("s", "r")),
        ("connect", ("p", "q")),
        ("disconnect", ("s", "r")),
        ("connect", ("r", "y")),
        ("connect", ("x", "z")),
        ("disconnect", ("r", "y")),
        ("disconnect", ("p", "q")),
        ("connect", ("p", "t")),
        ("connect", ("y", "r")),
    ]
    won, mono, sus_h, en_h = simulate_play(coords, 1, source, boards, moves9)
    assert won and not mono
    expected_sus = [
        set(),
        set(),
        {"p", "q", "r"},
        {"p", "q", "r"},
        {"p", "q", "r"},
        {"p", "q", "r", "x", "y", "z"},
        {"p", "q", "r", "x", "y", "z"},
        {"x", "y", "z"},
        {"x", "y", "z"},
        {"x", "y", "z"},
    ]
    expected_en = [
        {"s"},
        {"p", "q", "r", "s"},
        {"p", "q", "r", "s"},
        {"p", "q", "r", "s"},
        {"p", "q", "r", "s", "x", "y", "z"},
        {"p", "q", "r", "s", "x", "y", "z"},
        {"p", "q", "r", "s", "x", "y", "z"},
        {"s", "x", "y", "z"},
        {"s", "x", "y", "z"},
        {"p", "q", "r", "s", "t", "x", "y", "z"},
    ]
    for t in range(10):
        assert set(sus_h[t]) == expected_sus[t], f"sus mismatch at t={t}"
        assert set(en_h[t]) == expected_en[t], f"en mismatch at t={t}"

    # Also verify the 9-move play with (x, z) pre-wired while dark at t=4 (t*-1=5 has (x,z) and (r,y) in E_5)
    moves9_prewired = [
        ("connect", ("s", "r")),
        ("connect", ("p", "q")),
        ("disconnect", ("s", "r")),
        ("connect", ("x", "z")),
        ("connect", ("r", "y")),
        ("disconnect", ("r", "y")),
        ("disconnect", ("p", "q")),
        ("connect", ("p", "t")),
        ("connect", ("y", "r")),
    ]
    won_pw, mono_pw, sus_pw, en_pw = simulate_play(coords, 1, source, boards, moves9_prewired)
    assert won_pw and not mono_pw
    assert set(sus_pw[4]) == {"p", "q", "r"} and set(en_pw[4]) == {"p", "q", "r", "s"}
    assert set(sus_pw[5]) == {"p", "q", "r"} and set(en_pw[5]) == {"p", "q", "r", "s", "x", "y", "z"}
    assert set(sus_pw[6]) == {"p", "q", "r", "x", "y", "z"}
    assert set(sus_pw[9]) == {"x", "y", "z"} and set(en_pw[9]) == {"p", "q", "r", "s", "t", "x", "y", "z"}

    # Exhaustive BFS over ALL legal plays AND over ALL monotone plays!
    nodes = sorted(coords.keys())
    dir_edges = []
    for u, v in M_edges:
        if v != source:
            dir_edges.append((u, v))
        if u != source:
            dir_edges.append((v, u))

    def bfs_all(monotone_only):
        start = (frozenset(), frozenset({source}), frozenset())
        q = deque([start])
        seen = {start: 0}
        while q:
            E, en, sus = q.popleft()
            dist = seen[(E, en, sus)]
            if all(a != source for a, b in E) and all(any(u in en for u in b) for b in boards):
                return True, dist, len(seen)
            used = {u for e in E for u in e}
            for a, b in dir_edges:
                if a not in used and b not in used:
                    E2 = E | {(a, b)}
                    en2, sus2 = step_en_sus(nodes, boards, source, E2, en)
                    if monotone_only and not (sus <= sus2):
                        continue
                    st = (E2, en2, sus2)
                    if st not in seen:
                        seen[st] = dist + 1
                        q.append(st)
            for e in E:
                E2 = E - {e}
                en2, sus2 = step_en_sus(nodes, boards, source, E2, en)
                if monotone_only and not (sus <= sus2):
                    continue
                st = (E2, en2, sus2)
                if st not in seen:
                    seen[st] = dist + 1
                    q.append(st)
        return False, None, len(seen)

    w_any, min_len, _ = bfs_all(monotone_only=False)
    w_mono, _, mono_states = bfs_all(monotone_only=True)
    assert w_any and min_len == 9
    assert (not w_mono) and mono_states == 100


def main():
    ast_audit(Path(__file__))
    suite_1_band2_switch_chains()
    suite_2_two_port_gadgets()
    suite_3_end_to_end_3sat()
    suite_4_uig_anchored_ham_path()
    suite_5_disjoint_clique_p()
    suite_6_r1_temporary_battery()
    print("PASS")


if __name__ == "__main__":
    main()
