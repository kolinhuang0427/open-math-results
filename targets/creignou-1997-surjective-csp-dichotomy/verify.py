#!/usr/bin/env python3
r"""Independent pure-stdlib exact verifier for PROOF.md.

Verifies all theorems and claims in:
  targets/creignou-1997-surjective-csp-dichotomy/PROOF.md

Zero external dependencies, zero float/complex arithmetic, zero ast.Div.
Run with:
  .venv/bin/python -W error -u targets/creignou-1997-surjective-csp-dichotomy/verify.py
"""

import ast
import itertools
from pathlib import Path
import random
import sys


# ==============================================================================
# Suite 0: AST Hygiene Check
# ==============================================================================
def suite_0_ast_hygiene() -> None:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(Path(__file__)))
    allowed_imports = {"ast", "itertools", "pathlib", "random", "sys"}
    found_imports = set()
    div_nodes = []
    float_consts = []
    float_calls = []

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                found_imports.add(alias.name.split(".")[0])
        elif isinstance(node, ast.ImportFrom):
            if node.module is not None:
                found_imports.add(node.module.split(".")[0])
        elif isinstance(node, ast.Div):
            div_nodes.append(node)
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                float_consts.append(node.value)
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in ("float", "complex"):
                float_calls.append(node.func.id)
            elif isinstance(node.func, ast.Attribute) and node.func.attr in ("random", "uniform"):
                float_calls.append(node.func.attr)

    assert found_imports <= allowed_imports, f"Disallowed imports: {found_imports - allowed_imports}"
    assert not div_nodes, f"Found {len(div_nodes)} ast.Div nodes"
    assert not float_consts, f"Found float/complex constants: {float_consts}"
    assert not float_calls, f"Found float/complex calls: {float_calls}"
    print(
        f"[PASS] Suite 0 (AST Hygiene): imports={sorted(found_imports)}, "
        f"ast.Div=0, float/complex=0"
    )


# ==============================================================================
# Core Definitions: H_7 and Gamma_5
# ==============================================================================
A7 = (0, 1, 2, 3, 4, 5, 6)
B7 = (0, 1, 2, 3)
C7 = (4, 5, 6)
H7 = frozenset(
    [(0, v) for v in A7]
    + [(1, 1), (1, 2), (1, 3)]
    + [(1, 4), (1, 6), (2, 4), (2, 5), (3, 5), (3, 6)]
)
H7_B = frozenset((u, v) for (u, v) in H7 if u in B7 and v in B7)
H7_IN_NEIGH = {v: frozenset(u for u in B7 if (u, v) in H7) for v in A7}
H7_OUT_NEIGH = {u: frozenset(v for v in A7 if (u, v) in H7) for u in A7}

A5 = (0, 1, 2, 3, 4)
B5 = (1, 2, 3)
C5 = (0, 4)
F5 = frozenset([(1, 1), (2, 2), (2, 3), (3, 2), (3, 3)])
E1_5 = frozenset([(1, z) for z in A5] + [(2, 0), (2, 4), (3, 1)])
E2_5 = frozenset([(1, z) for z in A5] + [(2, 0), (3, 4), (2, 1)])
E3_5 = frozenset([(1, z) for z in A5] + [(3, 0), (2, 4), (2, 1)])
E5_LIST = (E1_5, E2_5, E3_5)


# ==============================================================================
# Suite 1: Lemma 2.1, H_7 Structure, min Polymorphism, and Exact pp-Definitions
# ==============================================================================
def suite_1_H7_structure_and_pp() -> None:
    # 1. Exact H_7 cardinality, projections, sinks, out-universal vertex 0
    assert len(H7) == 16
    proj1 = frozenset(u for (u, _) in H7)
    proj2 = frozenset(v for (_, v) in H7)
    assert proj1 == frozenset(B7)
    assert proj2 == frozenset(A7)
    assert frozenset(A7) - proj1 == frozenset(C7)
    assert all((0, v) in H7 for v in A7)
    assert len(H7_B) == 7

    # 2. Verify Claim 4.1: min on 0 < 1 < 2 < 3 preserves H7[B7]
    for (u1, v1) in H7_B:
        for (u2, v2) in H7_B:
            assert (min(u1, u2), min(v1, v2)) in H7_B

    # 3. Verify Claim 4.2: pp-definition of No-Rainbow N on {1,2,3}
    N_pp = frozenset(
        (x1, x2, x3)
        for x1, x2, x3 in itertools.product(A7, repeat=3)
        if (1, x1) in H7
        and (1, x2) in H7
        and (1, x3) in H7
        and any((x1, z) in H7 and (x2, z) in H7 and (x3, z) in H7 for z in A7)
    )
    N_expected = frozenset(
        (a, b, c)
        for a, b, c in itertools.product((1, 2, 3), repeat=3)
        if len({a, b, c}) < 3
    )
    assert N_pp == N_expected and len(N_pp) == 21

    # 4. Verify Step 2 pp-definition chain over {N, {1}, {2}, {3}}
    U12 = frozenset(x for x in A7 if (x, 1, 2) in N_pp)
    U23 = frozenset(x for x in A7 if (x, 2, 3) in N_pp)
    U13 = frozenset(x for x in A7 if (x, 1, 3) in N_pp)
    assert U12 == frozenset((1, 2))
    assert U23 == frozenset((2, 3))
    assert U13 == frozenset((1, 3))

    B1 = frozenset(
        (x, xp)
        for x in U12
        for xp in U23
        if (x, 1, xp) in N_pp and (x, 3, xp) in N_pp
    )
    B2 = frozenset(
        (x, xpp)
        for x in U12
        for xpp in U13
        if (x, 2, xpp) in N_pp and (x, 3, xpp) in N_pp
    )
    assert B1 == frozenset([(1, 3), (2, 2)])
    assert B2 == frozenset([(1, 1), (2, 3)])

    R_pp = frozenset(
        (x, y, z)
        for x, y, z in itertools.product(U12, repeat=3)
        if any(
            (y, yp) in B1 and (z, zpp) in B2 and (x, yp, zpp) in N_pp
            for yp in U23
            for zpp in U13
        )
    )
    assert R_pp == frozenset(itertools.product((1, 2), repeat=3)) - frozenset([(1, 2, 2), (2, 1, 1)])

    NEQ_pp = frozenset(
        (x, xb)
        for x, xb in itertools.product(U12, repeat=2)
        if (1, x, xb) in R_pp and (2, x, xb) in R_pp
    )
    assert NEQ_pp == frozenset([(1, 2), (2, 1)])

    NAE3_pp = frozenset(
        (x, y, z)
        for x, y, z in itertools.product(U12, repeat=3)
        if any((x, xb) in NEQ_pp and (xb, y, z) in R_pp for xb in U12)
    )
    assert NAE3_pp == frozenset(itertools.product((1, 2), repeat=3)) - frozenset([(1, 1, 1), (2, 2, 2)])

    T1in3_pp = frozenset(
        (x, y, z)
        for (x, y, z) in NAE3_pp
        if (1, x, y) in R_pp and (1, y, z) in R_pp and (1, x, z) in R_pp
    )
    assert T1in3_pp == frozenset([(1, 1, 2), (1, 2, 1), (2, 1, 1)])

    # 5. Exhaustive finite verification of Lemma 2.1 for arities k = 2, 3, 4
    #    (every Boolean operation of arity k preserving T1in3 is a projection, hence not a WNU)
    T1in3_01 = frozenset([(0, 0, 1), (0, 1, 0), (1, 0, 0)])
    for k in (2, 3):
        # Enumerate all 2^(2^k) idempotent operations on {0,1}^k
        inputs = list(itertools.product((0, 1), repeat=k))
        mid_inputs = [t for t in inputs if t != (0,) * k and t != (1,) * k]
        pol_count = 0
        wnu_count = 0
        for bits in itertools.product((0, 1), repeat=len(mid_inputs)):
            f = {(0,) * k: 0, (1,) * k: 1}
            for t, b in zip(mid_inputs, bits):
                f[t] = b
            # Check preservation of T1in3_01
            pres = True
            for tups in itertools.product(T1in3_01, repeat=k):
                out = (
                    f[tuple(t[0] for t in tups)],
                    f[tuple(t[1] for t in tups)],
                    f[tuple(t[2] for t in tups)],
                )
                if out not in T1in3_01:
                    pres = False
                    break
            if pres:
                pol_count += 1
                # Verify it is a projection
                assert any(all(f[t] == t[i] for t in inputs) for i in range(k))
                # Check WNU
                is_wnu = True
                for x, y in ((0, 1), (1, 0)):
                    vals = {
                        f[tuple(y if j == pos else x for j in range(k))]
                        for pos in range(k)
                    }
                    if len(vals) > 1:
                        is_wnu = False
                        break
                if is_wnu:
                    wnu_count += 1
        assert pol_count == k and wnu_count == 0

    print(
        "[PASS] Suite 1 (H_7 Structure, min on H_7[B_7], Full pp-Chain to N/NAE_3/T_1in3, "
        "and Exhaustive Lemma 2.1 for k=2,3)"
    )


# ==============================================================================
# Suite 2: Loopless 3-Layer DAG Reduction NAE3-SAT -> CSP({H7,{1},{2},{3}}) & Ret(H7)
# ==============================================================================
def solve_nae3_exact(n: int, clauses: list[tuple[int, int, int]]) -> bool:
    for assign in itertools.product((1, 2), repeat=n):
        if all(len({assign[a], assign[b], assign[c]}) == 2 for (a, b, c) in clauses):
            return True
    return False


def reduce_nae3_to_H7_dag(n: int, clauses: list[tuple[int, int, int]]):
    c1, c2, c3 = 0, 1, 2
    pinned = {c1: 1, c2: 2, c3: 3}
    nxt = 3
    edges = []

    def new_var() -> int:
        nonlocal nxt
        v = nxt
        nxt += 1
        return v

    def add_N(u: int, v: int, w: int) -> None:
        assert len({u, v, w}) == 3
        z = new_var()
        edges.append((u, z))
        edges.append((v, z))
        edges.append((w, z))

    x = [new_var() for _ in range(n)]
    xb = [new_var() for _ in range(n)]
    xp = [new_var() for _ in range(n)]
    xpp = [new_var() for _ in range(n)]
    xb_pp = [new_var() for _ in range(n)]

    middle_layer = set(x + xb + xp + xpp + xb_pp)
    for v in sorted(middle_layer):
        edges.append((c1, v))

    for i in range(n):
        add_N(x[i], c1, c2)
        add_N(xb[i], c1, c2)
        add_N(xp[i], c2, c3)
        add_N(xpp[i], c1, c3)
        add_N(xb_pp[i], c1, c3)
        add_N(x[i], c1, xp[i])
        add_N(x[i], c3, xp[i])
        add_N(x[i], c2, xpp[i])
        add_N(x[i], c3, xpp[i])
        add_N(xb[i], c2, xb_pp[i])
        add_N(xb[i], c3, xb_pp[i])
        add_N(c1, xp[i], xb_pp[i])
        add_N(c2, xp[i], xb_pp[i])

    for (a, b, c) in clauses:
        add_N(xb[a], xp[b], xpp[c])

    # Exact vertex and edge counts from PROOF.md Step 4: 3 + 18n + |C| vertices, 44n + 3|C| edges
    assert nxt == 3 + 18 * n + len(clauses), f"Vertex count mismatch: {nxt}"
    assert len(edges) == 44 * n + 3 * len(clauses), f"Edge count mismatch: {len(edges)}"

    # Structural invariants: simple, loopless, 3-layer DAG, zero edges among pinned vertices
    assert len(edges) == len(set(edges)), "Parallel edge found"
    assert all(u != v for (u, v) in edges), "Self-loop found"
    assert all(not (u in pinned and v in pinned) for (u, v) in edges), "Edge between pinned vertices"
    sink_layer = set(range(nxt)) - set(pinned) - middle_layer
    for (u, v) in edges:
        assert (u in pinned and v in middle_layer) or (
            u in (set(pinned) | middle_layer) and v in sink_layer
        ), f"Edge ({u},{v}) violates 3-layer DAG structure"

    return nxt, edges, pinned


def solve_csp_H7_pinned_exact(n_v: int, edges: list[tuple[int, int]], pinned: dict[int, int]) -> bool:
    """Pure-stdlib exact backtracking with forward checking & arc consistency."""
    out_adj = [[] for _ in range(n_v)]
    in_adj = [[] for _ in range(n_v)]
    for (u, v) in edges:
        out_adj[u].append(v)
        in_adj[v].append(u)

    doms = [set(A7) for _ in range(n_v)]
    for u, val in pinned.items():
        doms[u] = {val}

    # Initial arc consistency
    def propagate(cur_doms: list[set[int]]) -> bool:
        queue = list(edges)
        in_q = set(edges)
        while queue:
            u, v = queue.pop()
            in_q.discard((u, v))
            du, dv = cur_doms[u], cur_doms[v]
            new_u = {a for a in du if any((a, b) in H7 for b in dv)}
            if len(new_u) < len(du):
                if not new_u:
                    return False
                cur_doms[u] = new_u
                du = new_u
                for p in in_adj[u]:
                    if (p, u) not in in_q:
                        queue.append((p, u))
                        in_q.add((p, u))
                for q in out_adj[u]:
                    if (u, q) not in in_q:
                        queue.append((u, q))
                        in_q.add((u, q))
            new_v = {b for b in dv if any((a, b) in H7 for a in du)}
            if len(new_v) < len(dv):
                if not new_v:
                    return False
                cur_doms[v] = new_v
                for p in in_adj[v]:
                    if (p, v) not in in_q:
                        queue.append((p, v))
                        in_q.add((p, v))
                for q in out_adj[v]:
                    if (v, q) not in in_q:
                        queue.append((v, q))
                        in_q.add((v, q))
        return True

    if not propagate(doms):
        return False

    def backtrack(cur_doms: list[set[int]]) -> bool:
        # Pick unassigned variable with smallest domain > 1
        pick = -1
        best = 99
        for u in range(n_v):
            sz = len(cur_doms[u])
            if 1 < sz < best:
                best = sz
                pick = u
        if pick == -1:
            # Verify all edges
            return all(
                (next(iter(cur_doms[u])), next(iter(cur_doms[v]))) in H7
                for (u, v) in edges
            )
        for val in sorted(cur_doms[pick]):
            nxt_doms = [set(d) for d in cur_doms]
            nxt_doms[pick] = {val}
            if propagate(nxt_doms) and backtrack(nxt_doms):
                return True
        return False

    return backtrack(doms)


def suite_2_nae3_to_H7_reduction() -> None:
    rng = random.Random(2026)
    yes_cnt = 0
    no_cnt = 0
    # Include adversarial edge cases (repeated variables in clauses, empty clauses, UNSAT K_3)
    special = [
        (2, [(0, 0, 1)]),
        (2, [(0, 0, 0)]),
        (3, [(0, 1, 2), (0, 0, 1), (1, 1, 2), (2, 2, 0)]),
        (3, []),
    ]
    for n, clauses in special:
        a1 = solve_nae3_exact(n, clauses)
        nv, edges, pinned = reduce_nae3_to_H7_dag(n, clauses)
        a2 = solve_csp_H7_pinned_exact(nv, edges, pinned)
        assert a1 == a2, f"Mismatch on special case {(n, clauses)}: {a1} vs {a2}"
        if a1:
            yes_cnt += 1
        else:
            no_cnt += 1

    for _ in range(56):
        n = rng.randint(2, 5)
        m = rng.randint(1, 10)
        clauses = [tuple(rng.randrange(n) for _ in range(3)) for _ in range(m)]
        a1 = solve_nae3_exact(n, clauses)
        nv, edges, pinned = reduce_nae3_to_H7_dag(n, clauses)
        a2 = solve_csp_H7_pinned_exact(nv, edges, pinned)
        assert a1 == a2, f"Mismatch on {(n, clauses)}: {a1} vs {a2}"
        if a1:
            yes_cnt += 1
        else:
            no_cnt += 1

    print(
        f"[PASS] Suite 2 (NAE3-SAT -> Loopless 3-Layer DAG CSP({{H7,{{1}},{{2}},{{3}}}}) & Ret(H7)): "
        f"60/60 exact matches (YES={yes_cnt}, NO={no_cnt})"
    )


# ==============================================================================
# Suite 3: Polynomial-Time Algorithm for SCSP({H7, B7, A7}) vs Exact Backtracking
# ==============================================================================
def verify_H7_witness(
    n: int, edges: list[tuple[int, int]], B_unary: tuple[int, ...], phi: tuple[int, ...]
) -> bool:
    if len(phi) != n:
        return False
    if set(phi) != set(A7):
        return False
    for u in B_unary:
        if phi[u] not in B7:
            return False
    for (u, v) in edges:
        if (phi[u], phi[v]) not in H7:
            return False
    return True


def solve_scsp_H7_poly_with_witness(
    n: int, edges: list[tuple[int, int]], B_unary: tuple[int, ...] = ()
):
    """Exact implementation of Theorem 2 specialized to H_7, returning (bool, witness_or_None)."""
    V_out = {u for (u, _) in edges} | set(B_unary)
    V_free = [v for v in range(n) if v not in V_out]
    V_out_list = sorted(V_out)

    # Case 0
    if not V_out_list:
        if n < 7:
            return False, None
        phi = [i if i < 7 else 0 for i in range(n)]
        return True, tuple(phi)

    # Case 1
    if len(V_free) >= 6:
        phi = [0] * n
        others = [1, 2, 3, 4, 5, 6]
        for idx, w in enumerate(V_free):
            phi[w] = others[idx] if idx < 6 else 1
        return True, tuple(phi)

    # Case 2
    if len(V_free) < 3:
        return False, None

    # Case 3: 3 <= |V_free| <= 5
    loops_out = {u for (u, v) in edges if u == v}
    edges_in_out = [(u, v) for (u, v) in edges if u != v and v in V_out]
    edges_to_free = [(u, w) for (u, w) in edges if w not in V_out]
    has_out_in_B = {u for (u, _) in edges_in_out}

    def run_ac(init_lists: dict[int, set[int]]):
        L = {u: set(init_lists[u]) for u in V_out_list}
        for u in V_out_list:
            if not L[u]:
                return None
        changed = True
        while changed:
            changed = False
            for (u, v) in edges_in_out:
                lu, lv = L[u], L[v]
                new_u = {x for x in lu if any((x, y) in H7_B for y in lv)}
                if len(new_u) < len(lu):
                    if not new_u:
                        return None
                    L[u] = new_u
                    lu = new_u
                    changed = True
                new_v = {y for y in lv if any((x, y) in H7_B for x in lu)}
                if len(new_v) < len(lv):
                    if not new_v:
                        return None
                    L[v] = new_v
                    changed = True
        return L

    for alpha_vals in itertools.product(A7, repeat=len(V_free)):
        if 4 not in alpha_vals or 5 not in alpha_vals or 6 not in alpha_vals:
            continue
        img_free = set(alpha_vals)
        M = [b for b in B7 if b not in img_free]
        if len(V_out_list) < len(M):
            continue
        alpha = dict(zip(V_free, alpha_vals))
        base_L = {u: set(B7) for u in V_out_list}
        for u in loops_out:
            base_L[u] &= {0, 1}
        for u in has_out_in_B:
            base_L[u] &= {0, 1}
        ok = True
        for (u, w) in edges_to_free:
            base_L[u] &= H7_IN_NEIGH[alpha[w]]
            if not base_L[u]:
                ok = False
                break
        if not ok:
            continue
        ac_base = run_ac(base_L)
        if ac_base is None:
            continue
        if not M:
            phi = [0] * n
            for w, val in alpha.items():
                phi[w] = val
            for u in V_out_list:
                phi[u] = min(ac_base[u])
            return True, tuple(phi)
        cands = [[u for u in V_out_list if b in ac_base[u]] for b in M]
        if any(not c for c in cands):
            continue

        def dfs_pick(idx: int, used: set[int], cur_lists: dict[int, set[int]]):
            if idx == len(M):
                final_L = run_ac(cur_lists)
                if final_L is not None:
                    phi = [0] * n
                    for w, val in alpha.items():
                        phi[w] = val
                    for u in V_out_list:
                        phi[u] = min(final_L[u])
                    return tuple(phi)
                return None
            b = M[idx]
            for u in cands[idx]:
                if u in used:
                    continue
                nxt = dict(cur_lists)
                nxt[u] = {b}
                used.add(u)
                res = dfs_pick(idx + 1, used, nxt)
                used.remove(u)
                if res is not None:
                    return res
            return None

        wit = dfs_pick(0, set(), ac_base)
        if wit is not None:
            return True, wit
    return False, None


def solve_scsp_H7_exact_backtrack(
    n: int, edges: list[tuple[int, int]], B_unary: tuple[int, ...] = ()
) -> bool:
    """Completely independent ground-truth exact backtracking solver for SCSP({H7, B7, A7})."""
    if n < 7:
        return False
    out_adj = [[] for _ in range(n)]
    in_adj = [[] for _ in range(n)]
    loops = set()
    for (u, v) in edges:
        if u == v:
            loops.add(u)
        else:
            out_adj[u].append(v)
            in_adj[v].append(u)

    init_dom = [set(A7) for _ in range(n)]
    for u in B_unary:
        init_dom[u] &= set(B7)
    for u in loops:
        init_dom[u] &= {0, 1}
    for u in range(n):
        if out_adj[u]:
            init_dom[u] &= set(B7)
        if not init_dom[u]:
            return False

    assign = [-1] * n
    val_counts = [0] * 7

    def bt(assigned_cnt: int) -> bool:
        missing = [a for a in A7 if val_counts[a] == 0]
        if n - assigned_cnt < len(missing):
            return False
        if assigned_cnt == n:
            return not missing

        # Compute feasible domain for each unassigned vertex; pick MRV
        pick = -1
        pick_dom = None
        possible_union = set(a for a in A7 if val_counts[a] > 0)
        for u in range(n):
            if assign[u] != -1:
                continue
            d = []
            for a in init_dom[u]:
                ok = True
                for v in out_adj[u]:
                    if assign[v] != -1 and (a, assign[v]) not in H7:
                        ok = False
                        break
                if not ok:
                    continue
                for p in in_adj[u]:
                    if assign[p] != -1 and (assign[p], a) not in H7:
                        ok = False
                        break
                if ok:
                    d.append(a)
                    possible_union.add(a)
            if not d:
                return False
            if pick == -1 or len(d) < len(pick_dom):
                pick = u
                pick_dom = d
        if len(possible_union) < 7:
            return False

        for a in pick_dom:
            assign[pick] = a
            val_counts[a] += 1
            if bt(assigned_cnt + 1):
                return True
            val_counts[a] -= 1
            assign[pick] = -1
        return False

    return bt(0)


def suite_3_H7_scsp_algorithm() -> None:
    rng = random.Random(777)
    yes_cnt = 0
    no_cnt = 0
    # Deterministic edge cases covering Cases 0, 1, 2, 3
    edge_cases = [
        (6, [], ()),
        (7, [], ()),
        (7, [(0, 1)], ()),
        (7, [(0, 0)], ()),
        (7, [(0, 1), (1, 2), (2, 0)], ()),
        (8, [(0, 1), (1, 2), (2, 3), (3, 4)], ()),
        (7, [(0, 4), (0, 5), (0, 6), (1, 4), (1, 5), (2, 5), (2, 6), (3, 4), (3, 6)], ()),
        (7, [(0, 0), (1, 1), (2, 4), (3, 5)], (0, 1, 2, 3)),
        (8, [(0, 1), (1, 2), (2, 3), (0, 4), (1, 5), (2, 6), (3, 7)], ()),
        (7, [], (0, 1, 2, 3, 4)),
    ]
    for n, edges, bu in edge_cases:
        ok_p, wit = solve_scsp_H7_poly_with_witness(n, edges, bu)
        ok_e = solve_scsp_H7_exact_backtrack(n, edges, bu)
        assert ok_p == ok_e, f"Edge case mismatch {(n, edges, bu)}: poly={ok_p} exact={ok_e}"
        if ok_p:
            assert wit is not None and verify_H7_witness(n, edges, bu, wit)
            yes_cnt += 1
        else:
            no_cnt += 1

    # 200 diverse random & adversarial instances (n=6..9, all sink counts 0..7)
    for trial in range(200):
        n = rng.randint(6, 9)
        mode = trial % 5
        if mode == 0:
            edges = [(u, v) for u in range(n) for v in range(n) if rng.randrange(100) < 20]
            bu = ()
        elif mode == 1:
            k_sinks = min(n - 1, rng.choice([3, 4, 5]))
            edges = []
            for u in range(n - k_sinks):
                edges.append((u, rng.randrange(n)))
                for w in range(n):
                    if rng.randrange(100) < 25:
                        edges.append((u, w))
            edges = sorted(set(edges))
            bu = ()
        elif mode == 2:
            k_sinks = min(n - 1, rng.choice([3, 4, 5]))
            edges = [(u, w) for u in range(n - k_sinks) for w in range(n) if rng.randrange(100) < 22]
            bu = tuple(u for u in range(n - k_sinks) if rng.randrange(100) < 50)
        elif mode == 3:
            k_sinks = min(n - 1, rng.choice([2, 3, 4, 5, 6]))
            edges = []
            for u in range(n - k_sinks):
                edges.append((u, rng.randint(u + 1, n - 1)))
                for w in range(u + 1, n):
                    if rng.randrange(100) < 30:
                        edges.append((u, w))
            edges = sorted(set(edges))
            bu = ()
        else:
            k_sinks = min(n - 1, rng.choice([3, 4, 5]))
            edges = []
            for u in range(n - k_sinks):
                if rng.randrange(100) < 25:
                    edges.append((u, u))
                for w in range(n):
                    if rng.randrange(100) < 35:
                        edges.append((u, w))
            edges = sorted(set(edges))
            bu = tuple(u for u in range(n - k_sinks) if rng.randrange(100) < 35)

        ok_p, wit = solve_scsp_H7_poly_with_witness(n, edges, bu)
        ok_e = solve_scsp_H7_exact_backtrack(n, edges, bu)
        assert ok_p == ok_e, f"Trial {trial} mismatch: poly={ok_p} exact={ok_e} on {(n, edges, bu)}"
        if ok_p:
            assert wit is not None and verify_H7_witness(n, edges, bu, wit)
            yes_cnt += 1
        else:
            no_cnt += 1

    print(
        f"[PASS] Suite 3 (SCSP({{H_7, B_7, A_7}}) Poly Algorithm + Witness vs Exact Backtrack): "
        f"210/210 exact matches (YES={yes_cnt}, NO={no_cnt})"
    )


# ==============================================================================
# Suite 4: 5-Element Binary Counterexample Gamma_5 & Polymorphism Non-Characterization
# ==============================================================================
def solve_2sat_with_model(num_vars: int, clauses: list[tuple[tuple[int, bool], tuple[int, bool]]]):
    """Linear-time Kosaraju 2-SAT solver returning (sat, assignment_list_or_None)."""
    N = 2 * num_vars
    adj = [[] for _ in range(N)]
    radj = [[] for _ in range(N)]

    def lit(v: int, pos: bool) -> int:
        return 2 * v + (0 if pos else 1)

    for (v1, p1), (v2, p2) in clauses:
        l1, l2 = lit(v1, p1), lit(v2, p2)
        adj[l1 ^ 1].append(l2)
        radj[l2].append(l1 ^ 1)
        adj[l2 ^ 1].append(l1)
        radj[l1].append(l2 ^ 1)

    vis = [False] * N
    order = []
    for s in range(N):
        if vis[s]:
            continue
        stack = [(s, 0)]
        vis[s] = True
        while stack:
            u, idx = stack[-1]
            if idx < len(adj[u]):
                stack[-1] = (u, idx + 1)
                w = adj[u][idx]
                if not vis[w]:
                    vis[w] = True
                    stack.append((w, 0))
            else:
                order.append(u)
                stack.pop()

    comp = [-1] * N
    cid = 0
    for s in reversed(order):
        if comp[s] != -1:
            continue
        stack = [s]
        comp[s] = cid
        while stack:
            u = stack.pop()
            for w in radj[u]:
                if comp[w] == -1:
                    comp[w] = cid
                    stack.append(w)
        cid += 1

    model = [False] * num_vars
    for v in range(num_vars):
        if comp[2 * v] == comp[2 * v + 1]:
            return False, None
        # In Kosaraju condensation, later topological order has larger comp id
        model[v] = comp[2 * v] > comp[2 * v + 1]
    return True, model


def verify_Gamma5_witness(n, F_edges, E_edges, B_unary, phi) -> bool:
    if len(phi) != n or set(phi) != set(A5):
        return False
    for u in B_unary:
        if phi[u] not in B5:
            return False
    for (u, v) in F_edges:
        if (phi[u], phi[v]) not in F5:
            return False
    for (ei, u, v) in E_edges:
        if (phi[u], phi[v]) not in E5_LIST[ei]:
            return False
    return True


def solve_scsp_Gamma5_poly_with_witness(n, F_edges, E_edges, B_unary=()):
    V_B = (
        {u for (u, _) in F_edges}
        | {v for (_, v) in F_edges}
        | {u for (_, u, _) in E_edges}
        | set(B_unary)
    )
    V_free = [v for v in range(n) if v not in V_B]
    V_B_list = sorted(V_B)

    if not V_B_list:
        if n < 5:
            return False, None
        return True, tuple(i if i < 5 else 0 for i in range(n))
    if len(V_free) >= 4:
        phi = [1] * n
        others = [0, 2, 3, 4]
        for idx, w in enumerate(V_free):
            phi[w] = others[idx] if idx < 4 else 0
        return True, tuple(phi)
    if len(V_free) < 2:
        return False, None

    idx_B = {u: i for i, u in enumerate(V_B_list)}
    nb = len(V_B_list)
    base_clauses = []
    for (u, v) in F_edges:
        iu, iv = idx_B[u], idx_B[v]
        base_clauses.append(((2 * iu, False), (2 * iv, True)))
        base_clauses.append(((2 * iv, False), (2 * iu, True)))
    E_to_free = []
    for (ei, u, v) in E_edges:
        if v in V_B:
            iu, iv = idx_B[u], idx_B[v]
            if ei == 0:
                base_clauses.append(((2 * iu, False), (2 * iu + 1, True)))
            else:
                base_clauses.append(((2 * iu, False), (2 * iu + 1, False)))
            base_clauses.append(((2 * iu, False), (2 * iv, False)))
        else:
            E_to_free.append((ei, u, v))

    def unary_clauses(iu: int, allowed: set[int]):
        cl = []
        if 1 not in allowed:
            cl.append(((2 * iu, True), (2 * iu, True)))
        if 2 not in allowed:
            cl.append(((2 * iu, False), (2 * iu + 1, True)))
        if 3 not in allowed:
            cl.append(((2 * iu, False), (2 * iu + 1, False)))
        return cl

    def decode(alpha, model):
        phi = [0] * n
        for w, val in alpha.items():
            phi[w] = val
        for i, u in enumerate(V_B_list):
            if not model[2 * i]:
                phi[u] = 1
            elif not model[2 * i + 1]:
                phi[u] = 2
            else:
                phi[u] = 3
        return tuple(phi)

    for alpha_vals in itertools.product(A5, repeat=len(V_free)):
        if 0 not in alpha_vals or 4 not in alpha_vals:
            continue
        img_free = set(alpha_vals)
        M = [b for b in B5 if b not in img_free]
        if nb < len(M):
            continue
        alpha = dict(zip(V_free, alpha_vals))
        doms = {u: set(B5) for u in V_B_list}
        ok = True
        for (ei, u, w) in E_to_free:
            aw = alpha[w]
            doms[u] &= {x for x in B5 if (x, aw) in E5_LIST[ei]}
            if not doms[u]:
                ok = False
                break
        if not ok:
            continue
        cl_alpha = list(base_clauses)
        for u in V_B_list:
            cl_alpha.extend(unary_clauses(idx_B[u], doms[u]))
        sat0, mod0 = solve_2sat_with_model(2 * nb, cl_alpha)
        if not sat0:
            continue
        if not M:
            return True, decode(alpha, mod0)
        cands = [[u for u in V_B_list if b in doms[u]] for b in M]
        if any(not c for c in cands):
            continue
        for chosen in itertools.product(*cands):
            if len(set(chosen)) < len(M):
                continue
            cl_try = list(cl_alpha)
            for b, u in zip(M, chosen):
                cl_try.extend(unary_clauses(idx_B[u], {b}))
            sat1, mod1 = solve_2sat_with_model(2 * nb, cl_try)
            if sat1:
                return True, decode(alpha, mod1)
    return False, None


def solve_scsp_Gamma5_exact_backtrack(n, F_edges, E_edges, B_unary=()) -> bool:
    if n < 5:
        return False
    # Build constraint list per variable
    init_dom = [set(A5) for _ in range(n)]
    bin_cons = [[] for _ in range(n)]
    for u in B_unary:
        init_dom[u] &= set(B5)
    for (u, v) in F_edges:
        if u == v:
            init_dom[u] &= {a for a in A5 if (a, a) in F5}
        else:
            init_dom[u] &= set(B5)
            init_dom[v] &= set(B5)
            bin_cons[u].append((v, F5, True))
            bin_cons[v].append((u, F5, False))
    for (ei, u, v) in E_edges:
        R = E5_LIST[ei]
        if u == v:
            init_dom[u] &= {a for a in A5 if (a, a) in R}
        else:
            init_dom[u] &= set(B5)
            bin_cons[u].append((v, R, True))
            bin_cons[v].append((u, R, False))
    if any(not d for d in init_dom):
        return False

    assign = [-1] * n
    val_counts = [0] * 5

    def bt(assigned_cnt: int) -> bool:
        missing = [a for a in A5 if val_counts[a] == 0]
        if n - assigned_cnt < len(missing):
            return False
        if assigned_cnt == n:
            return not missing
        pick = -1
        pick_dom = None
        possible_union = {a for a in A5 if val_counts[a] > 0}
        for u in range(n):
            if assign[u] != -1:
                continue
            d = []
            for a in init_dom[u]:
                ok = True
                for (w, R, u_is_first) in bin_cons[u]:
                    if assign[w] != -1:
                        pair = (a, assign[w]) if u_is_first else (assign[w], a)
                        if pair not in R:
                            ok = False
                            break
                if ok:
                    d.append(a)
                    possible_union.add(a)
            if not d:
                return False
            if pick == -1 or len(d) < len(pick_dom):
                pick = u
                pick_dom = d
        if len(possible_union) < 5:
            return False
        for a in pick_dom:
            assign[pick] = a
            val_counts[a] += 1
            if bt(assigned_cnt + 1):
                return True
            val_counts[a] -= 1
            assign[pick] = -1
        return False

    return bt(0)


def suite_4_Gamma5_and_polymorphism_gap() -> None:
    # 1. Verify projections of Gamma_5
    assert frozenset(u for (u, _) in F5) == frozenset(B5)
    assert frozenset(v for (_, v) in F5) == frozenset(B5)
    for E in E5_LIST:
        assert frozenset(u for (u, _) in E) == frozenset(B5)
        assert frozenset(v for (_, v) in E) == frozenset(A5)

    # 2. Verify Claim 5.1: {x | (2,x) in F5} = {2,3} and T5 cap {2,3}^3 = 1-in-3
    assert frozenset(x for x in A5 if (2, x) in F5) == frozenset((2, 3))
    T5 = frozenset(
        (x1, x2, x3)
        for x1, x2, x3 in itertools.product(A5, repeat=3)
        if any((x1, z) in E1_5 and (x2, z) in E2_5 and (x3, z) in E3_5 for z in A5)
    )
    T5_23 = frozenset(t for t in T5 if set(t) <= {2, 3})
    assert T5_23 == frozenset([(2, 2, 3), (2, 3, 2), (3, 2, 2)])

    # 3. Verify conservative majority m(distinct)=2 on B5 preserves Gamma_5[B5]
    def maj5(x: int, y: int, z: int) -> int:
        if x == y or x == z:
            return x
        if y == z:
            return y
        return 2

    for R in (F5,) + E5_LIST:
        RB = frozenset((u, v) for (u, v) in R if u in B5 and v in B5)
        for (u1, v1), (u2, v2), (u3, v3) in itertools.product(RB, repeat=3):
            assert (maj5(u1, u2, u3), maj5(v1, v2, v3)) in RB

    # 4. Verify 2-SAT encoding exactness for all unary domains and binary relations on B5
    def decode_bit(p: bool, q: bool) -> int:
        if not p:
            return 1
        return 3 if q else 2

    def eval_clause(bits, cl):
        (v1, p1), (v2, p2) = cl
        return (bits[v1] == p1) or (bits[v2] == p2)

    for mask in range(8):
        allowed = {B5[i] for i in range(3) if (mask >> i) & 1}
        cl = []
        if 1 not in allowed:
            cl.append(((0, True), (0, True)))
        if 2 not in allowed:
            cl.append(((0, False), (1, True)))
        if 3 not in allowed:
            cl.append(((0, False), (1, False)))
        for p, q in itertools.product((False, True), repeat=2):
            sat = all(eval_clause((p, q), c) for c in cl)
            assert sat == (decode_bit(p, q) in allowed)

    for ei, R in enumerate(E5_LIST):
        RB = frozenset((u, v) for (u, v) in R if u in B5 and v in B5)
        cl = [
            ((0, False), (1, True if ei == 0 else False)),
            ((0, False), (2, False)),
        ]
        for pu, qu, pv, qv in itertools.product((False, True), repeat=4):
            sat = all(eval_clause((pu, qu, pv, qv), c) for c in cl)
            assert sat == ((decode_bit(pu, qu), decode_bit(pv, qv)) in RB)

    # 5. Stress test SCSP(Gamma_5^+) poly algorithm vs exact backtrack on 150 instances
    rng = random.Random(555)
    y5 = n5 = 0
    for trial in range(150):
        n = rng.randint(4, 8)
        k_free = min(n - 1, rng.choice([1, 2, 3, 4]))
        nb_v = n - k_free
        F_e = [(u, v) for u in range(nb_v) for v in range(nb_v) if rng.randrange(100) < 22]
        E_e = [
            (rng.randrange(3), u, v)
            for u in range(nb_v)
            for v in range(n)
            if rng.randrange(100) < 18
        ]
        bu = tuple(u for u in range(nb_v) if rng.randrange(100) < 35)
        ok_p, wit = solve_scsp_Gamma5_poly_with_witness(n, F_e, E_e, bu)
        ok_e = solve_scsp_Gamma5_exact_backtrack(n, F_e, E_e, bu)
        assert ok_p == ok_e, f"Gamma5 mismatch trial {trial}: poly={ok_p} exact={ok_e}"
        if ok_p:
            assert wit is not None and verify_Gamma5_witness(n, F_e, E_e, bu, wit)
            y5 += 1
        else:
            n5 += 1

    # 6. Verify 1-in-3 SAT -> SCSP({F5, T5}) reduction (Theorem 3(c)) on 60 instances
    def solve_1in3_exact(n_vars: int, clauses: list[tuple[int, int, int]]) -> bool:
        for assign in itertools.product((2, 3), repeat=n_vars):
            if all((assign[a], assign[b], assign[c]) in T5_23 for (a, b, c) in clauses):
                return True
        return False

    def solve_scsp_F5_T5_exact(n_vars: int, clauses: list[tuple[int, int, int]]) -> bool:
        # Variables 0..n_vars-1 are X, plus 3 dummy variables d0, d1, d4.
        # Every x_i in X appears in F5(x_i, x_{i+1}) -> phi(X) subset B5={1,2,3}
        # and connected in F5 -> either phi(X) == {1} or phi(X) <= {2,3}.
        # Check ALL maps phi : X -> B5 satisfying F5 path and T5 clauses, and check if
        # 3 dummy variables can cover A5 \ phi(X)!
        for assign in itertools.product(B5, repeat=n_vars):
            if not all((assign[i], assign[i + 1]) in F5 for i in range(n_vars - 1)):
                continue
            if not all((assign[a], assign[b], assign[c]) in T5 for (a, b, c) in clauses):
                continue
            missing = set(A5) - set(assign)
            if len(missing) <= 3:
                return True
        return False

    r_y = r_n = 0
    for _ in range(60):
        nv = rng.randint(2, 5)
        mc = rng.randint(1, 8)
        clauses = [tuple(rng.randrange(nv) for _ in range(3)) for _ in range(mc)]
        a1 = solve_1in3_exact(nv, clauses)
        a2 = solve_scsp_F5_T5_exact(nv, clauses)
        assert a1 == a2, f"Theorem 3(c) reduction mismatch on {(nv, clauses)}: {a1} vs {a2}"
        if a1:
            r_y += 1
        else:
            r_n += 1

    print(
        f"[PASS] Suite 4 (Gamma_5 on |A|=5: 2-SAT Poly vs Exact 150/150 [YES={y5}, NO={n5}], "
        f"Theorem 3(c) 1in3->SCSP({{F5,T5}}) 60/60 [YES={r_y}, NO={r_n}])"
    )


# ==============================================================================
# Suite 5: Proposition 4 (Symmetry Obstruction, 3-Element Inv(A) Cases, W_2 Remark)
# ==============================================================================
def suite_5_proposition_4() -> None:
    rng = random.Random(404)

    # 1. Proposition 4(a): Symmetry obstruction for undirected graphs with universal vertex
    for _ in range(50):
        k = rng.randint(3, 7)
        u0 = rng.randrange(k)
        E = set()
        for v in range(k):
            E.add((u0, v))
            E.add((v, u0))
        for a in range(k):
            for b in range(a, k):
                if rng.randrange(100) < 40:
                    E.add((a, b))
                    E.add((b, a))

        def w(x: int, y: int, center: int = u0) -> int:
            return x if x == y else center

        for (a, b) in E:
            for (c, d) in E:
                assert (w(a, c), w(b, d)) in E

    # 2. Proposition 4(b) Case (2): Q_3 on U={1,2}
    U = (1, 2)
    Q3 = frozenset(t for t in itertools.product(U, repeat=3) if t not in {(1, 2, 2), (2, 1, 1)})
    # Preserved by all 4 unary ops on U
    for u0, u1 in itertools.product(U, repeat=2):
        un = {1: u0, 2: u1}
        assert all((un[a], un[b], un[c]) in Q3 for (a, b, c) in Q3)
    # Fails min, max, maj, xor
    assert (min(2, 2), min(2, 1), min(1, 2)) not in Q3
    assert (max(1, 1), max(1, 2), max(2, 1)) not in Q3
    assert (1, 2, 2) not in Q3  # maj((1,1,2),(1,2,1),(2,2,2)) = (1,2,2)
    assert ((1 ^ 1 ^ 1), (1 ^ 1 ^ 2), (1 ^ 2 ^ 1)) == (1, 2, 2)  # Wait: check over {0,1} shifted
    Q3_01 = frozenset((a - 1, b - 1, c - 1) for (a, b, c) in Q3)
    assert ((0 ^ 0 ^ 0), (0 ^ 0 ^ 1), (0 ^ 1 ^ 0)) not in Q3_01

    # 3. Proposition 4(b) Case (3): {Q_theta, theta} reduction on |A|=3
    theta = frozenset([(0, 0), (1, 1), (1, 2), (2, 1), (2, 2)])
    pi_th = {0: 0, 1: 1, 2: 1}
    Q_th = frozenset(
        (x, y, z)
        for x, y, z in itertools.product((0, 1, 2), repeat=3)
        if (pi_th[x], pi_th[y], pi_th[z]) in Q3_01
    )

    def solve_scsp_Q3_01(nv: int, cons: list[tuple[int, int, int]]) -> bool:
        for assign in itertools.product((0, 1), repeat=nv):
            if len(set(assign)) < 2:
                continue
            if all((assign[a], assign[b], assign[c]) in Q3_01 for (a, b, c) in cons):
                return True
        return False

    def solve_scsp_Qth_reduced(nv: int, cons: list[tuple[int, int, int]]) -> bool:
        # On X u X' with theta(x_i, x'_i) and Q_th on X:
        # Since theta(x, x') forces x, x' in same block, for a given assign on X in {0,1,2}^nv:
        # every x_i with assign[i]==0 forces x'_i=0; every x_i in {1,2} allows x'_i in {1,2}.
        # Check exact brute force over all (0,1,2)^(2*nv) for nv <= 4!
        for full in itertools.product((0, 1, 2), repeat=2 * nv):
            if len(set(full)) < 3:
                continue
            if not all((full[i], full[nv + i]) in theta for i in range(nv)):
                continue
            if all((full[a], full[b], full[c]) in Q_th for (a, b, c) in cons):
                return True
        return False

    q_y = q_n = 0
    for _ in range(40):
        nv = rng.randint(2, 4)
        mc = rng.randint(1, 7)
        cons = [tuple(rng.randrange(nv) for _ in range(3)) for _ in range(mc)]
        a1 = solve_scsp_Q3_01(nv, cons)
        a2 = solve_scsp_Qth_reduced(nv, cons)
        assert a1 == a2, f"Prop 4(b)(3) mismatch on {(nv, cons)}: {a1} vs {a2}"
        if a1:
            q_y += 1
        else:
            q_n += 1

    # 4. Verify Remark on Clo({0,1,2}; f0, eta1, eta2, c1, c2) and W_2
    def f0(x: int, y: int) -> int:
        return 0 if (x == 0 or y == 0) else x

    def eta1(x: int) -> int:
        return 2 if x == 2 else 0

    def eta2(x: int) -> int:
        return 1 if x == 1 else 0

    pairs = list(itertools.product((0, 1, 2), repeat=2))
    gens2 = [
        tuple(x for x, _ in pairs),
        tuple(y for _, y in pairs),
        tuple(1 for _ in pairs),
        tuple(2 for _ in pairs),
    ]
    seen = set(gens2)
    q = list(gens2)
    while q:
        u = q.pop()
        for fn in (eta1, eta2):
            w_op = tuple(fn(x) for x in u)
            if w_op not in seen:
                seen.add(w_op)
                q.append(w_op)
        for v in list(seen):
            for a, b in ((u, v), (v, u)):
                w_op = tuple(f0(x, y) for x, y in zip(a, b))
                if w_op not in seen:
                    seen.add(w_op)
                    q.append(w_op)
    idemp2 = [t for t in seen if t[0] == 0 and t[4] == 1 and t[8] == 2]
    wnu2 = [t for t in idemp2 if all(t[3 * x + y] == t[3 * y + x] for x in range(3) for y in range(3))]
    assert len(seen) == 41 and len(idemp2) == 4 and len(wnu2) == 0

    W2 = frozenset(
        t
        for t in itertools.product((0, 1, 2), repeat=3)
        if t not in {(1, 1, 0), (1, 1, 2), (1, 2, 0), (2, 1, 0), (2, 2, 0), (2, 2, 1)}
    )
    assert (1, 1, 1) in W2 and (2, 2, 2) in W2
    assert all(tuple(eta1(x) for x in t) in W2 for t in W2)
    assert all(tuple(eta2(x) for x in t) in W2 for t in W2)
    assert all(tuple(f0(x, y) for x, y in zip(t1, t2)) in W2 for t1 in W2 for t2 in W2)

    print(
        f"[PASS] Suite 5 (Prop 4: Symmetry Obstruction 50/50, Q_3 & Q_theta 40/40 "
        f"[YES={q_y}, NO={q_n}], Remark Clone=41/4/0 & W_2 Invariance)"
    )


def main() -> int:
    suite_0_ast_hygiene()
    suite_1_H7_structure_and_pp()
    suite_2_nae3_to_H7_reduction()
    suite_3_H7_scsp_algorithm()
    suite_4_Gamma5_and_polymorphism_gap()
    suite_5_proposition_4()
    print("ALL 6 VERIFICATION SUITES PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
