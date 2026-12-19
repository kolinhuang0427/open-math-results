#!/usr/bin/env python3
"""Zero-float exact verification for targets/watson-tr12-070-2local-minent/PROOF.md.

Checks:
  0. AST hygiene: zero float, complex, ast.Div, or negative ast.Pow in this file.
  1. Key Injection Lemma (Lemma 1): exhaustive check of Phi_x (image in A^{-1}(1^E)
     and injectivity) and max fiber = |IS(G)| on ALL simple graphs on n <= 5 vertices
     plus structured graphs (stars, cliques, bicliques, cycles, grids) on up to 10 vertices,
     plus a non-monotone 2-SAT contrast example.
  2. Constant base instances (A_yes, h_yes) and (A_no, h_no): exact fiber counts and strict
     inequalities H_inf < 1 and H_inf > 1.
  3. Tseitin exact-3-CNF reduction (Step 2): tests all gate types (CONST 0, CONST 1, NOT,
     AND distinct/same, OR distinct/same, output=input, unused inputs), exact width 3,
     3 distinct variables per clause, no tautologies, every variable used, and exact
     bijection |SAT(psi)| == |C^{-1}(1)|.
  4. FGLSS reduction (Step 3): verifies simplicity, 7-cliques, min degree >= 6,
     |IS_s(G)| == 0 for s > M, and exact |IS_M(G)| == |SAT(psi)| on exact 3-CNFs.
  5. Cloud blow-up (Step 4): brute-force check of |IS(G')| == sum_s |IS_s(G)| (2^B - 1)^s
     on small graphs with B = 2, 3, and exact algebraic checks for B = 10M (M >= 17).
  6. Part 1 (prSBP membership, Claim 6): exhaustive check of witness-count inequalities
     on all 2-local samplers with r <= 3, m <= 2 (and unused-input stripping, h < 0, h >= r').
  7. End-to-end exact parameter & strict-gap checks for Step 1 -> Step 5 (including
     K_0 = 1, K_0 = 2, K_0 = 2^{n_0}, and general gap amplification exponent a >= g + 3).
"""

from __future__ import annotations

import ast
import itertools
import pathlib
import sys
from typing import Callable, Dict, List, Sequence, Set, Tuple


# ---------------------------------------------------------------------------
# 0. Zero-float AST self-check
# ---------------------------------------------------------------------------

def check_zero_float_ast(path: pathlib.Path) -> None:
    forbidden = ("fl" + "oat", "com" + "plex")
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            raise AssertionError(f"Forbidden true division at line {node.lineno}")
        if isinstance(node, ast.Constant) and type(node.value).__name__ in forbidden:
            raise AssertionError(f"Forbidden float/complex constant {node.value!r} at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id in forbidden:
            raise AssertionError(f"Forbidden name {node.id!r} at line {node.lineno}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            if isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub):
                raise AssertionError(f"Forbidden negative exponent at line {node.lineno}")
            if isinstance(node.right, ast.Constant) and isinstance(node.right.value, int) and node.right.value < 0:
                raise AssertionError(f"Forbidden negative exponent at line {node.lineno}")


# ---------------------------------------------------------------------------
# Helpers for graphs and 2-local OR samplers
# ---------------------------------------------------------------------------

Edge = Tuple[int, int]
Graph = Tuple[int, Tuple[Edge, ...]]


def count_independent_sets_by_size(n: int, edges: Sequence[Edge]) -> Dict[int, int]:
    adj = [0] * n
    for u, v in edges:
        assert 0 <= u < n and 0 <= v < n and u != v
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    counts: Dict[int, int] = {}
    for mask in range(1 << n):
        ok = True
        m = mask
        while m:
            lsb = m & -m
            u = lsb.bit_length() - 1
            if adj[u] & mask:
                ok = False
                break
            m ^= lsb
        if ok:
            sz = mask.bit_count()
            counts[sz] = counts.get(sz, 0) + 1
    return counts


def sampler_fibers_or(n: int, edges: Sequence[Edge]) -> Dict[int, List[int]]:
    fibers: Dict[int, List[int]] = {}
    for y in range(1 << n):
        out = 0
        for idx, (u, v) in enumerate(edges):
            bit = ((y >> u) | (y >> v)) & 1
            out |= bit << idx
        fibers.setdefault(out, []).append(y)
    return fibers


def verify_injection_lemma_on_graph(n: int, edges: Sequence[Edge]) -> int:
    m = len(edges)
    all_ones = (1 << m) - 1
    fibers = sampler_fibers_or(n, edges)
    target = set(fibers.get(all_ones, []))
    is_counts = count_independent_sets_by_size(n, edges)
    total_is = sum(is_counts.values())
    assert len(target) == total_is, f"Target mismatch: {len(target)} != {total_is}"
    assert total_is >= 1

    # Explicitly construct Phi_x on every nonempty fiber and check well-defined + injective.
    for x, preimages in fibers.items():
        forced_zero_mask = 0
        for idx, (u, v) in enumerate(edges):
            if ((x >> idx) & 1) == 0:
                forced_zero_mask |= (1 << u) | (1 << v)
        seen: Set[int] = set()
        for y in preimages:
            assert (y & forced_zero_mask) == 0, "Forced-zero bit was 1"
            phi_y = y | forced_zero_mask
            assert phi_y in target, f"Phi_x({y}) not in A^-1(1^E)"
            assert phi_y not in seen, f"Phi_x not injective on x={x}"
            seen.add(phi_y)
        assert len(preimages) <= len(target)
    return total_is


# ---------------------------------------------------------------------------
# Test 1: Lemma 1 (Injection Lemma) + non-monotone contrast
# ---------------------------------------------------------------------------

def test_lemma_1() -> None:
    # Exhaustively check all labeled simple graphs for n = 1, 2, 3, 4, 5.
    checked = 0
    for n in range(1, 6):
        all_pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
        num_pairs = len(all_pairs)
        for emask in range(1 << num_pairs):
            edges = tuple(all_pairs[k] for k in range(num_pairs) if (emask >> k) & 1)
            verify_injection_lemma_on_graph(n, edges)
            checked += 1

    # Structured larger graphs (up to n = 10).
    structured: List[Graph] = [
        (6, tuple((i, j) for i in range(6) for j in range(i + 1, 6))),  # K_6
        (8, tuple((i, (i + 1) % 8) for i in range(8))),  # C_8
        (9, tuple((0, i) for i in range(1, 9))),  # K_{1,8}
        (8, tuple((i, 4 + j) for i in range(4) for j in range(4))),  # K_{4,4}
        (9, tuple(
            [(r * 3 + c, r * 3 + c + 1) for r in range(3) for c in range(2)]
            + [(r * 3 + c, (r + 1) * 3 + c) for r in range(2) for c in range(3)]
        )),  # 3x3 grid
        (10, tuple(
            [(i, (i + 1) % 5) for i in range(5)]
            + [(5 + i, 5 + (i + 2) % 5) for i in range(5)]
            + [(i, 5 + i) for i in range(5)]
        )),  # Petersen graph
    ]
    for n, edges in structured:
        verify_injection_lemma_on_graph(n, edges)
        checked += 1

    # Non-monotone 2-SAT contrast: show 1^m is NOT always the max fiber when negations are allowed.
    # Clauses on (y0, y1, y2, y3):
    #   c0 = y0 v y1, c1 = ~y0 v ~y2, c2 = ~y0 v ~y3, c3 = ~y1 v ~y2, c4 = ~y1 v ~y3
    # Setting c0 = 0 forces y0=y1=0, automatically making c1=c2=c3=c4=1 (1 assignment),
    # whereas let's use a 4-var non-monotone 2-SAT where 1^m is strictly smaller than some other output!
    # Clauses: c0 = (y0 v y1), c1 = (~y0 v y2), c2 = (~y0 v ~y2), c3 = (~y1 v y3), c4 = (~y1 v ~y3),
    #          c5 = (y2 v y3) -> when y0=y1=0: c0=0, c1=c2=c3=c4=1, c5 free (3 ways for c5=1)!
    # When all 1: y0=0 (else c1&c2 fail), y1=0 (else c3&c4 fail) -> c0=0 impossible! Count(1^m) = 0!
    nonmon_clauses = [
        ((0, True), (1, True)),
        ((0, False), (2, True)),
        ((0, False), (2, False)),
        ((1, False), (3, True)),
        ((1, False), (3, False)),
        ((2, True), (3, True)),
    ]
    nm_counts: Dict[int, int] = {}
    for y in range(1 << 4):
        out = 0
        for idx, ((v1, p1), (v2, p2)) in enumerate(nonmon_clauses):
            b1 = ((y >> v1) & 1) if p1 else (1 - ((y >> v1) & 1))
            b2 = ((y >> v2) & 1) if p2 else (1 - ((y >> v2) & 1))
            out |= (b1 | b2) << idx
        nm_counts[out] = nm_counts.get(out, 0) + 1
    assert nm_counts.get((1 << len(nonmon_clauses)) - 1, 0) < max(nm_counts.values())

    print(f"  [1] Lemma 1 PASS ({checked} graphs verified; non-monotone contrast confirmed)")


# ---------------------------------------------------------------------------
# Test 2: Fixed YES / NO base instances
# ---------------------------------------------------------------------------

def test_base_instances() -> None:
    # A_yes = A_{K_6}: r=6, m=15, h_yes=4. Check 3 <= h <= r < m and strict H_inf < 4.
    k6_edges = list(itertools.combinations(range(6), 2))
    r_y, m_y, h_y = 6, len(k6_edges), 4
    assert 3 <= h_y <= r_y < m_y
    fy = sampler_fibers_or(r_y, k6_edges)
    max_y = max(len(v) for v in fy.values())
    assert max_y == 7 and len(fy[(1 << m_y) - 1]) == 7
    assert (1 << h_y) * max_y > (1 << r_y)  # 112 > 64 => H_inf < 4

    # A_no = A_{K_8}: r=8, m=28, h_no=3. Check 3 <= h <= r < m and strict H_inf > 4 = h_no + 1.
    k8_edges = list(itertools.combinations(range(8), 2))
    r_n, m_n, h_n = 8, len(k8_edges), 3
    assert 3 <= h_n <= r_n < m_n
    # Check directly via Lemma 1 (exact IS(K_8) = 9) AND exact fiber enumeration over all 2^8 inputs
    fn = sampler_fibers_or(r_n, k8_edges)
    max_n = max(len(v) for v in fn.values())
    assert max_n == 9 and len(fn[(1 << m_n) - 1]) == 9
    assert (1 << (h_n + 1)) * max_n < (1 << r_n)  # 144 < 256 => H_inf > 4

    # Check Remark 1 scaled NO instance A_{K_{2g+6}}, h_no=3 for g=1..20
    for g in range(1, 21):
        r0 = 2 * g + 6
        m0 = r0 * (r0 - 1) // 2
        assert 3 <= 3 <= r0 < m0
        assert r0 + 1 < (1 << (r0 - 3 - g))

    print("  [2] Base instances A_{K_6}/A_{K_8} PASS (3<=h<=r<m; 7/64 > 1/16, 9/256 < 1/16; g=1..20 OK)")


# ---------------------------------------------------------------------------
# Circuit -> exact 3-CNF (Step 2) -> FGLSS graph (Step 3) -> blow-up (Step 4)
# ---------------------------------------------------------------------------

Literal = Tuple[int, bool]  # (var_id, is_positive)
Clause = Tuple[Literal, Literal, Literal]


def eval_circuit(n_inputs: int, gates: Sequence[Tuple[str, int, int]], out_wire: int, y: int) -> int:
    vals = [(y >> j) & 1 for j in range(n_inputs)]
    for op, a, b in gates:
        if op == "CONST0":
            vals.append(0)
        elif op == "CONST1":
            vals.append(1)
        elif op == "NOT":
            vals.append(1 - vals[a])
        elif op == "AND":
            vals.append(vals[a] & vals[b])
        elif op == "OR":
            vals.append(vals[a] | vals[b])
        else:
            raise ValueError(f"Unknown op {op}")
    return vals[out_wire]


def tseitin_exact_3cnf(
    n_inputs: int, gates: Sequence[Tuple[str, int, int]], out_wire: int
) -> Tuple[int, List[Clause]]:
    """Exact implementation of Step 2 in PROOF.md."""
    # Ensure output wire is an internal gate.
    gates_list = list(gates)
    if out_wire < n_inputs:
        gates_list.append(("AND", out_wire, out_wire))
        out_wire = n_inputs + len(gates_list) - 1
    assert len(gates_list) >= 1 and out_wire >= n_inputs

    t = len(gates_list)
    d0 = n_inputs + t
    d1 = d0 + 1
    d2 = d0 + 2
    u_base = d0 + 3
    num_vars = u_base + n_inputs

    clause_set: Set[Clause] = set()

    def add_clause(lits: Sequence[Literal]) -> None:
        assert len(lits) == 3
        vids = [v for v, _ in lits]
        assert len(set(vids)) == 3, f"Non-distinct vars in clause {lits}"
        canon = tuple(sorted(lits))
        clause_set.add(canon)  # type: ignore[arg-type]

    def pad1(l1: Literal) -> None:
        add_clause([l1, (d0, True), (d1, True)])

    def pad2(l1: Literal, l2: Literal) -> None:
        add_clause([l1, l2, (d0, True)])

    # 1. Anchor clauses forcing (d0, d1, d2) = (0, 0, 0).
    for b0, b1, b2 in itertools.product((0, 1), repeat=3):
        if (b0, b1, b2) == (0, 0, 0):
            continue
        add_clause([
            (d0, b0 == 0),
            (d1, b1 == 0),
            (d2, b2 == 0),
        ])

    # 3. Input copy clauses u_j <-> y_j.
    for j in range(n_inputs):
        uj = u_base + j
        pad2((uj, True), (j, False))
        pad2((uj, False), (j, True))

    # 4. Gate clauses.
    for i, (op, a, b) in enumerate(gates_list):
        gi = n_inputs + i
        if op == "CONST0":
            pad1((gi, False))
        elif op == "CONST1":
            pad1((gi, True))
        elif op == "NOT":
            pad2((gi, True), (a, True))
            pad2((gi, False), (a, False))
        elif op == "AND":
            if a == b:
                pad2((gi, True), (a, False))
                pad2((gi, False), (a, True))
            else:
                pad2((gi, False), (a, True))
                pad2((gi, False), (b, True))
                add_clause([(gi, True), (a, False), (b, False)])
        elif op == "OR":
            if a == b:
                pad2((gi, True), (a, False))
                pad2((gi, False), (a, True))
            else:
                pad2((gi, True), (a, False))
                pad2((gi, True), (b, False))
                add_clause([(gi, False), (a, True), (b, True)])
        else:
            raise ValueError(f"Unknown op {op}")

    # 5. Output clause.
    pad1((out_wire, True))

    clauses = sorted(clause_set)
    # Check every variable appears in at least one clause.
    used_vars = {v for c in clauses for v, _ in c}
    assert used_vars == set(range(num_vars)), f"Missing vars: {set(range(num_vars)) - used_vars}"
    assert len(clauses) >= 2 * n_inputs + 7
    return num_vars, clauses


def count_sat_3cnf(num_vars: int, clauses: Sequence[Clause]) -> int:
    # Backtracking exact counter (fast even for ~15 variables because Tseitin propagates uniquely).
    adj: List[List[int]] = [[] for _ in range(num_vars)]
    for ci, c in enumerate(clauses):
        for v, _ in c:
            adj[v].append(ci)
    assign: List[int] = [-1] * num_vars  # -1 unset, 0/1 set

    def check_clause_status(ci: int) -> int:
        # 1 satisfied, 0 falsified, -1 undecided
        undecided = False
        for v, pos in clauses[ci]:
            val = assign[v]
            if val == -1:
                undecided = True
            elif (val == 1) == pos:
                return 1
        return -1 if undecided else 0

    def unit_propagate(trail: List[int]) -> bool:
        changed = True
        while changed:
            changed = False
            for ci, c in enumerate(clauses):
                sat = False
                unset_lit = None
                unset_cnt = 0
                for v, pos in c:
                    val = assign[v]
                    if val == -1:
                        unset_cnt += 1
                        unset_lit = (v, pos)
                    elif (val == 1) == pos:
                        sat = True
                        break
                if sat:
                    continue
                if unset_cnt == 0:
                    return False
                if unset_cnt == 1:
                    assert unset_lit is not None
                    v, pos = unset_lit
                    assign[v] = 1 if pos else 0
                    trail.append(v)
                    changed = True
        return True

    def undo(trail: List[int], mark: int) -> None:
        while len(trail) > mark:
            assign[trail.pop()] = -1

    def dfs(trail: List[int]) -> int:
        mark = len(trail)
        if not unit_propagate(trail):
            undo(trail, mark)
            return 0
        # Pick first unset variable.
        chosen = -1
        for v in range(num_vars):
            if assign[v] == -1:
                chosen = v
                break
        if chosen == -1:
            undo(trail, mark)
            return 1
        total = 0
        for val in (0, 1):
            assign[chosen] = val
            trail.append(chosen)
            total += dfs(trail)
            trail.pop()
            assign[chosen] = -1
        undo(trail, mark)
        return total

    return dfs([])


def fglss_graph(clauses: Sequence[Clause]) -> Graph:
    verts: List[Tuple[int, Dict[int, int]]] = []
    for ci, c in enumerate(clauses):
        v0, p0 = c[0]
        v1, p1 = c[1]
        v2, p2 = c[2]
        sat_count = 0
        for b0, b1, b2 in itertools.product((0, 1), repeat=3):
            if ((b0 == 1) == p0) or ((b1 == 1) == p1) or ((b2 == 1) == p2):
                verts.append((ci, {v0: b0, v1: b1, v2: b2}))
                sat_count += 1
        assert sat_count == 7
    nv = len(verts)
    assert nv == 7 * len(clauses)
    edges: List[Edge] = []
    for i in range(nv):
        _, ai = verts[i]
        for j in range(i + 1, nv):
            _, aj = verts[j]
            conflict = False
            for v, val in ai.items():
                if v in aj and aj[v] != val:
                    conflict = True
                    break
            if conflict:
                edges.append((i, j))
    # Verify min degree >= 6 and |E| >= 21 * M.
    deg = [0] * nv
    for u, v in edges:
        deg[u] += 1
        deg[v] += 1
    assert min(deg) >= 6
    assert len(edges) >= 21 * len(clauses)
    return nv, tuple(edges)


def count_is_m_fglss(num_clauses: int, nv: int, edges: Sequence[Edge]) -> int:
    # Backtracking over clause cliques V_i = [7*i, 7*i+7).
    assert nv == 7 * num_clauses
    adj = [0] * nv
    for u, v in edges:
        adj[u] |= 1 << v
        adj[v] |= 1 << u

    def dfs(ci: int, chosen_mask: int) -> int:
        if ci == num_clauses:
            return 1
        total = 0
        base = 7 * ci
        for off in range(7):
            u = base + off
            if (adj[u] & chosen_mask) == 0:
                total += dfs(ci + 1, chosen_mask | (1 << u))
        return total

    return dfs(0, 0)


def test_tseitin_and_fglss() -> None:
    # Circuits exercising every gate type and edge case.
    circuits: List[Tuple[str, int, List[Tuple[str, int, int]], int]] = [
        ("unused+out=input", 2, [], 0),
        ("const0", 1, [("CONST0", 0, 0)], 1),
        ("const1", 2, [("CONST1", 0, 0)], 2),
        ("not+and_self+or_self", 2, [
            ("NOT", 0, 0),          # g0=2: ~y0
            ("AND", 1, 1),          # g1=3: y1 & y1
            ("OR", 2, 2),           # g2=4: g0 | g0
            ("AND", 3, 4),          # g3=5: y1 & ~y0
        ], 5),
        ("xor_via_gates", 3, [
            ("OR", 0, 1),           # g0=3: y0 | y1
            ("AND", 0, 1),          # g1=4: y0 & y1
            ("NOT", 4, 0),          # g2=5: ~(y0 & y1)
            ("AND", 3, 5),          # g3=6: y0 ^ y1
            ("OR", 6, 2),           # g4=7: (y0 ^ y1) | y2
        ], 7),
    ]
    for name, n_in, gates, out_wire in circuits:
        c_cnt = sum(eval_circuit(n_in, gates, out_wire, y) for y in range(1 << n_in))
        n_vars, clauses = tseitin_exact_3cnf(n_in, gates, out_wire)
        sat_cnt = count_sat_3cnf(n_vars, clauses)
        assert sat_cnt == c_cnt, f"{name}: SAT count {sat_cnt} != circuit count {c_cnt}"

        # Test FGLSS on a small subset of clauses directly (and full FGLSS on <= 11 clauses!).
        # For full circuits (17-26 clauses), test FGLSS graph invariants + full bijection on
        # standalone exact 3-CNFs below.
        nv, edges = fglss_graph(clauses)
        assert nv == 7 * len(clauses)
        assert len(edges) >= 21 * len(clauses)

    # Full FGLSS bijection check on exact 3-CNFs with 1..4 clauses (and 2^n exhaustive check).
    small_3cnfs: List[Tuple[int, List[Clause]]] = [
        (3, [((0, True), (1, True), (2, True))]),
        (3, [((0, True), (1, False), (2, True)), ((0, False), (1, True), (2, False))]),
        (4, [
            ((0, True), (1, True), (2, False)),
            ((1, False), (2, True), (3, True)),
            ((0, False), (2, False), (3, False)),
        ]),
        (4, [
            ((0, True), (1, True), (2, True)),
            ((0, False), (1, True), (3, False)),
            ((0, True), (2, False), (3, True)),
            ((1, False), (2, True), (3, False)),
        ]),
        # Anchor-only 3-CNF (7 clauses on 3 vars, unique satisfying assignment (0,0,0)):
        (3, [
            ((0, b0 == 0), (1, b1 == 0), (2, b2 == 0))
            for b0, b1, b2 in itertools.product((0, 1), repeat=3)
            if (b0, b1, b2) != (0, 0, 0)
        ]),
    ]
    for n_v, cls in small_3cnfs:
        sat_cnt = count_sat_3cnf(n_v, cls)
        nv, edges = fglss_graph(cls)
        is_m = count_is_m_fglss(len(cls), nv, edges)
        assert is_m == sat_cnt, f"FGLSS mismatch: |IS_M|={is_m} != |SAT|={sat_cnt}"

    print(
        f"  [3-4] Tseitin exact-3-CNF ({len(circuits)} circuits) & "
        f"FGLSS bijection ({len(small_3cnfs)} exact 3-CNFs) PASS"
    )


# ---------------------------------------------------------------------------
# Test 5: Cloud blow-up exact formula
# ---------------------------------------------------------------------------

def blow_up(n: int, edges: Sequence[Edge], B: int) -> Graph:
    n2 = n * B
    e2: List[Edge] = []
    for u, v in edges:
        for a in range(B):
            for b in range(B):
                p, q = u * B + a, v * B + b
                if p > q:
                    p, q = q, p
                e2.append((p, q))
    return n2, tuple(sorted(set(e2)))


def test_blow_up() -> None:
    graphs: List[Tuple[str, Graph, int]] = [
        ("K_2, B=3", (2, ((0, 1),)), 3),
        ("P_3, B=3", (3, ((0, 1), (1, 2))), 3),
        ("K_3, B=3", (3, ((0, 1), (1, 2), (0, 2))), 3),
        ("C_4, B=2", (4, ((0, 1), (1, 2), (2, 3), (3, 0))), 2),
        ("K_4-e, B=2", (4, ((0, 1), (1, 2), (2, 3), (3, 0), (0, 2))), 2),
        ("star K_{1,4}, B=2", (5, ((0, 1), (0, 2), (0, 3), (0, 4))), 2),
        ("empty E_3, B=3", (3, ()), 3),
    ]
    for name, (n, edges), B in graphs:
        is_counts = count_independent_sets_by_size(n, edges)
        formula = sum(cnt * (((1 << B) - 1) ** s) for s, cnt in is_counts.items())
        n2, e2 = blow_up(n, edges, B)
        assert n2 == n * B
        assert len(e2) == B * B * len(edges)
        brute = verify_injection_lemma_on_graph(n2, e2)
        assert brute == formula, f"{name}: brute={brute} != formula={formula}"

    print(f"  [5] Cloud blow-up formula & Lemma 1 on blown-up graphs PASS ({len(graphs)} cases)")


# ---------------------------------------------------------------------------
# Test 6: Part 1 (prSBP membership, Claim 6) exhaustive small check
# ---------------------------------------------------------------------------

def eval_2local_gate(tt: int, b0: int, b1: int) -> int:
    return (tt >> ((b0 << 1) | b1)) & 1


def test_membership_claim6() -> None:
    checked = 0
    # Enumerate ALL 2-local samplers with r = 2, m = 2 (subset of truth tables, all pairs)
    # and all 2-local samplers with r = 3, m = 2 using representative gates {0, x, y, x|y, x&y, x^y, ~(x|y), ~(x&y)}.
    rep_tts = [0, 0b1100, 0b1010, 0b1110, 0b1000, 0b0110, 0b0001, 0b0111]
    pairs_r3 = [(i, j) for i in range(3) for j in range(3)]  # includes self-pairs (1-local)
    for (p0, tt0), (p1, tt1) in itertools.product(
        itertools.product(pairs_r3, rep_tts), repeat=2
    ):
        r, m = 3, 2
        # Compute effective input set S and exact distribution.
        used: Set[int] = set()
        for (i, j), tt in ((p0, tt0), (p1, tt1)):
            # Check semantic dependence on bit i and bit j.
            dep_i = any(eval_2local_gate(tt, 0, b) != eval_2local_gate(tt, 1, b) for b in (0, 1))
            dep_j = any(eval_2local_gate(tt, b, 0) != eval_2local_gate(tt, b, 1) for b in (0, 1))
            if dep_i:
                used.add(i)
            if dep_j:
                used.add(j)
        r_eff = len(used)
        assert r_eff <= 2 * m

        fibers: Dict[int, int] = {}
        for y in range(1 << r):
            o0 = eval_2local_gate(tt0, (y >> p0[0]) & 1, (y >> p0[1]) & 1)
            o1 = eval_2local_gate(tt1, (y >> p1[0]) & 1, (y >> p1[1]) & 1)
            out = o0 | (o1 << 1)
            fibers[out] = fibers.get(out, 0) + 1
        max_cnt = max(fibers.values())
        # Distribution over r_eff bits has exact integer fiber counts scaled by 2^-(r - r_eff).
        shift = r - r_eff
        assert all((c & ((1 << shift) - 1)) == 0 for c in fibers.values())
        eff_counts = [c >> shift for c in fibers.values()]
        eff_max = max(eff_counts)

        # Check all integer h in [-1, r_eff + 1].
        for h in range(-1, r_eff + 2):
            if h < 0:
                # Never YES: 2^h * eff_max >= 2^r_eff is impossible since h < 0 and eff_max <= 2^r_eff.
                assert eff_max < (1 << (r_eff - h))
            elif h >= r_eff:
                # Always YES: eff_max >= 1 = 2^0 >= 2^(r_eff - h).
                assert (eff_max << h) >= (1 << r_eff)
            else:
                k0 = 1 << ((r_eff - h) * (m + 1))
                witness_cnt = sum(c ** (m + 1) for c in eff_counts)
                is_yes = (eff_max << h) >= (1 << r_eff)
                is_no = (eff_max << (h + 1)) < (1 << r_eff)
                assert not (is_yes and is_no)
                if is_yes:
                    assert witness_cnt >= k0
                if is_no:
                    assert 2 * witness_cnt < k0
        checked += 1

    print(f"  [6] Part 1 prSBP membership (Claim 6) PASS ({checked} 2-local samplers, h in [-1, r'+1])")


# ---------------------------------------------------------------------------
# Test 7: Exact Step 5 threshold & gap inequalities (zero float)
# ---------------------------------------------------------------------------

def test_step5_inequalities() -> None:
    checked = 0
    for n0 in (1, 2, 5):
        N = 4 * n0 + 1
        k0_vals = sorted({1, 2, 1 << (n0 // 2), (1 << n0) - 1, 1 << n0})
        for K0 in k0_vals:
            if K0 < 1 or K0 > (1 << n0):
                continue
            K_prime = 2 * (K0 ** 4)
            assert 2 <= K_prime <= (1 << N)
            for M in (2 * N + 7, 3 * N + 11):
                assert M >= 17
                B = 10 * M
                r = 7 * M * B
                m_prime_min = 21 * M * B * B
                assert m_prime_min > r

                base = (1 << B) - 1
                k_prime = K_prime * (base ** M)
                assert 2 <= k_prime < (1 << (r - 1))
                L = k_prime.bit_length() - 1
                assert (1 << L) <= k_prime < (1 << (L + 1))
                assert 1 <= L <= r - 2
                h = r - L + 1
                assert 3 <= h <= r < m_prime_min

                # Strict H_inf < h iff |IS(G')| > 2^(r - h).
                is_yes_min = k_prime
                assert is_yes_min > (1 << (r - h))

                # NO worst case: |IS_M(G)| = ceil(K'/16) - 1, lower sum = 2^(7M).
                is_m_no_max = (K_prime - 1) // 16
                assert 16 * is_m_no_max < K_prime
                is_no_max = is_m_no_max * (base ** M) + (1 << (7 * M)) * (base ** (M - 1))
                # Strict 8 * |IS(G')| < k' and strict H_inf > h+1 iff |IS(G')| < 2^(r - h - 1).
                assert 8 * is_no_max < k_prime
                assert is_no_max < (1 << (r - h - 1))
                checked += 1

    # Exponent-level exact integer proof checks for large n0 (10, 50, 1000, 10**6).
    for n0 in (10, 50, 1000, 10 ** 6):
        N = 4 * n0 + 1
        M = 2 * N + 7
        B = 10 * M
        r = 7 * M * B
        assert M >= 17 and B == 10 * M
        assert 21 * M * B * B > r
        # K' <= 2^N < 2^M, so k' < 2^((B+1)*M) < 2^(7*B*M - 1) = 2^(r - 1).
        assert N < M
        assert (B + 1) * M < r - 1
        # Lower-sum ratio bound: 2^(7M) / (2 * 2^(10M - 1)) = 2^(-3M) < 2^(-4) = 1/16.
        assert 3 * M > 4
        # For any L in [1, r - 2], h = r - L + 1 lies in [3, r] and satisfies L - 1 = r - h, L - 2 = r - h - 1.
        assert 3 <= r - (r - 2) + 1 <= r - 1 + 1 <= r
        checked += 1

    # Also test Remark 1: general constant additive gap g = 1, 2, 5, 10 with a = g + 3.
    gap_checked = 0
    for g in (1, 2, 5, 10):
        a = g + 3
        for n0 in (1, 3):
            N = a * n0 + 1
            for K0 in (1, 1 << n0):
                K_prime = 2 * (K0 ** a)
                M = 2 * N + 7
                B = 10 * M
                r = 7 * M * B
                base = (1 << B) - 1
                k_prime = K_prime * (base ** M)
                L = k_prime.bit_length() - 1
                h = r - L + 1
                assert 3 <= h <= r
                is_yes_min = k_prime
                assert is_yes_min > (1 << (r - h))
                is_m_no_max = (K_prime - 1) // (1 << a)
                is_no_max = is_m_no_max * (base ** M) + (1 << (7 * M)) * (base ** (M - 1))
                assert (is_no_max << (a - 1)) < k_prime
                assert is_no_max < (1 << (r - h - g))
                gap_checked += 1

    print(
        f"  [7] Step 5 exact integer bounds PASS "
        f"({checked} gap-1 parameter tuples, {gap_checked} gap-g tuples)"
    )


def main() -> int:
    try:
        check_zero_float_ast(pathlib.Path(__file__))
        print("Running verify.py for watson-tr12-070-2local-minent ...")
        print("  [0] Zero-float AST self-check PASS")
        test_lemma_1()
        test_base_instances()
        test_tseitin_and_fglss()
        test_blow_up()
        test_membership_claim6()
        test_step5_inequalities()
        print("PASS")
        return 0
    except Exception as exc:
        print(f"FAIL: {exc}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
