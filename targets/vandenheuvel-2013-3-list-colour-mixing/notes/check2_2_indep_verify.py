#!/usr/bin/env python3
"""Independent exact-arithmetic verifier for targets/vandenheuvel-2013-3-list-colour-mixing/PROOF.md.

Written completely from scratch from PROOF.md and arXiv:1312.2816v1 Section 3.1
without reading verify.py. Uses strictly integer/set/tuple arithmetic (zero floats).
"""

from __future__ import annotations

import ast
from collections import deque
import itertools
from pathlib import Path
import random
import sys
from typing import Dict, FrozenSet, List, Sequence, Set, Tuple

Literal = Tuple[int, bool]  # (var_idx in 0..n-1, is_positive)
Clause = Tuple[Literal, ...]
Assignment = Tuple[int, ...]
Colouring = Tuple[int, ...]


def check_no_floats_in_self() -> None:
    source = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(source)
    bad_nodes: List[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            bad_nodes.append(f"float_const@{node.lineno}:{node.value!r}")
        elif isinstance(node, ast.Div):
            bad_nodes.append(f"truediv@{node.lineno}")
        elif isinstance(node, ast.Name) and node.id == "float":
            bad_nodes.append(f"float_name@{node.lineno}")
    assert not bad_nodes, f"Disallowed float constructs found: {bad_nodes}"


def eval_clause(clause: Clause, sigma: Assignment) -> bool:
    for var_idx, is_pos in clause:
        val = sigma[var_idx]
        if (is_pos and val == 1) or (not is_pos and val == 0):
            return True
    return False


def eval_formula(clauses: Sequence[Clause], sigma: Assignment) -> bool:
    return all(eval_clause(c, sigma) for c in clauses)


def normalize_cnf(clauses: Sequence[Clause]) -> List[Tuple[Tuple[int, int], ...]]:
    """Normalize CNF per PROOF.md Section 3.1.

    Returns list of clauses, each a tuple of (var_idx, forbidden_polarity s_{j,r} in {0,1}).
    A literal is satisfied iff sigma[var_idx] != s_{j,r}.
    """
    norm: List[Tuple[Tuple[int, int], ...]] = []
    for clause in clauses:
        var_polarities: Dict[int, Set[int]] = {}
        ordered_vars: List[int] = []
        for var_idx, is_pos in clause:
            s_val = 0 if is_pos else 1
            if var_idx not in var_polarities:
                var_polarities[var_idx] = set()
                ordered_vars.append(var_idx)
            var_polarities[var_idx].add(s_val)
        # If both x_i and ~x_i appear, clause is a tautology -> delete
        if any(len(pols) == 2 for pols in var_polarities.values()):
            continue
        assert len(ordered_vars) >= 1, "Empty clause encountered after normalization"
        norm_clause = tuple((v, next(iter(var_polarities[v]))) for v in ordered_vars)
        norm.append(norm_clause)
    return norm


def build_reduction(
    n: int, raw_clauses: Sequence[Clause]
) -> Tuple[
    int,
    List[Set[int]],
    List[Tuple[int, int]],
    Set[int],
    Set[int],
    List[Tuple[Tuple[int, int], ...]],
    List[Dict[str, object]],
]:
    """Construct (G_phi, L) strictly following PROOF.md Section 3.2."""
    norm_clauses = normalize_cnf(raw_clauses)
    m = len(norm_clauses)

    lists: List[Set[int]] = []
    edges: List[Tuple[int, int]] = []
    part_a: Set[int] = set()
    part_b: Set[int] = set()

    # Variable vertices 0 .. n-1
    for i in range(n):
        lists.append({0, 1})
        part_a.add(i)

    clause_meta: List[Dict[str, object]] = []
    for clause in norm_clauses:
        k_j = len(clause)
        assert 1 <= k_j <= 3, f"Clause size {k_j} not in {{1,2,3}}"
        if k_j == 1:
            var_idx, s_val = clause[0]
            u_id = len(lists)
            lists.append({s_val})
            part_b.add(u_id)
            edges.append((var_idx, u_id))
            clause_meta.append(
                {
                    "k_j": 1,
                    "clause": clause,
                    "u_ids": [u_id],
                    "c_id": None,
                }
            )
        else:
            u_ids: List[int] = []
            for r_idx, (var_idx, s_val) in enumerate(clause, start=1):
                u_id = len(lists)
                lists.append({s_val, r_idx + 1})
                part_b.add(u_id)
                edges.append((var_idx, u_id))
                u_ids.append(u_id)
            c_id = len(lists)
            lists.append(set(range(2, k_j + 2)))
            part_a.add(c_id)
            for u_id in u_ids:
                edges.append((u_id, c_id))
            clause_meta.append(
                {
                    "k_j": k_j,
                    "clause": clause,
                    "u_ids": u_ids,
                    "c_id": c_id,
                }
            )

    num_verts = len(lists)
    # Check structural invariants claimed in PROOF.md Section 3.2
    assert num_verts <= n + 4 * m
    assert len(edges) <= 6 * m
    assert part_a.isdisjoint(part_b)
    assert part_a | part_b == set(range(num_verts))

    seen_edges: Set[Tuple[int, int]] = set()
    for u, v in edges:
        assert u != v, "Self-loop in G_phi"
        e_norm = (u, v) if u < v else (v, u)
        assert e_norm not in seen_edges, "Parallel edge in G_phi"
        seen_edges.add(e_norm)
        assert (u in part_a and v in part_b) or (u in part_b and v in part_a), "Not bipartite wrt (A,B)"

    for w, lst in enumerate(lists):
        assert 1 <= len(lst) <= 3, f"List size out of bounds at vertex {w}: {lst}"
        assert lst.issubset({0, 1, 2, 3, 4}), f"Colour out of palette {{0..4}} at vertex {w}: {lst}"

    return num_verts, lists, edges, part_a, part_b, norm_clauses, clause_meta


def build_adj(num_verts: int, edges: Sequence[Tuple[int, int]]) -> List[List[int]]:
    adj: List[List[int]] = [[] for _ in range(num_verts)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    return adj


def enumerate_local_extensions(
    sigma: Assignment,
    meta: Dict[str, object],
) -> List[Dict[int, int]]:
    """Enumerate all valid local L-colourings on W_j compatible with sigma."""
    k_j = meta["k_j"]
    clause = meta["clause"]
    u_ids = meta["u_ids"]
    c_id = meta["c_id"]
    assert isinstance(k_j, int)
    assert isinstance(clause, tuple)
    assert isinstance(u_ids, list)

    if k_j == 1:
        var_idx, s_val = clause[0]
        if sigma[var_idx] == s_val:
            return []
        return [{u_ids[0]: s_val}]

    assert isinstance(c_id, int)
    c_list = list(range(2, k_j + 2))
    u_choices: List[List[int]] = []
    for r_idx, (var_idx, s_val) in enumerate(clause, start=1):
        opts = []
        if sigma[var_idx] != s_val:
            opts.append(s_val)
        opts.append(r_idx + 1)
        u_choices.append(opts)

    exts: List[Dict[int, int]] = []
    for u_vals in itertools.product(*u_choices):
        used_by_u = set(u_vals)
        for c_val in c_list:
            if c_val not in used_by_u:
                d = {u_ids[idx]: u_vals[idx] for idx in range(k_j)}
                d[c_id] = c_val
                exts.append(d)
    return exts


def enumerate_all_colourings_globally(
    num_verts: int,
    lists: Sequence[Set[int]],
    adj: Sequence[Sequence[int]],
) -> List[Colouring]:
    """Backtracking exact enumeration of all valid L-colourings of G directly from definitions."""
    sorted_lists = [sorted(lst) for lst in lists]
    # Order vertices to prune early (variables first, then leaves, then centers)
    cur = [-1] * num_verts
    sols: List[Colouring] = []

    def dfs(v: int) -> None:
        if v == num_verts:
            sols.append(tuple(cur))
            return
        for c in sorted_lists[v]:
            ok = True
            for nb in adj[v]:
                if nb < v and cur[nb] == c:
                    ok = False
                    break
            if ok:
                cur[v] = c
                dfs(v + 1)
        cur[v] = -1

    dfs(0)
    return sols


def reconfig_components(
    nodes: Sequence[Tuple[int, ...]],
) -> List[List[Tuple[int, ...]]]:
    """Compute connected components under Hamming-distance-1 single-coordinate flips."""
    node_set = set(nodes)
    visited: Set[Tuple[int, ...]] = set()
    comps: List[List[Tuple[int, ...]]] = []
    if not nodes:
        return comps

    # Group by (n-1)-projections or if small, build edges directly by single-index lookup
    # Using wildcard buckets guarantees exactness and O(N * length) time!
    length = len(nodes[0])
    buckets: Dict[Tuple[int, Tuple[int, ...]], List[Tuple[int, ...]]] = {}
    for x in nodes:
        for pos in range(length):
            key = (pos, x[:pos] + x[pos + 1 :])
            buckets.setdefault(key, []).append(x)

    for start in nodes:
        if start in visited:
            continue
        comp: List[Tuple[int, ...]] = []
        q = deque([start])
        visited.add(start)
        while q:
            u = q.popleft()
            comp.append(u)
            for pos in range(length):
                key = (pos, u[:pos] + u[pos + 1 :])
                for v in buckets[key]:
                    if v != u and v not in visited:
                        visited.add(v)
                        q.append(v)
        comps.append(comp)
    return comps


def is_valid_colouring(col: Colouring, lists: Sequence[Set[int]], edges: Sequence[Tuple[int, int]]) -> bool:
    if len(col) != len(lists):
        return False
    for v, c in enumerate(col):
        if c not in lists[v]:
            return False
    for u, v in edges:
        if col[u] == col[v]:
            return False
    return True


def verify_canonical_fiber_path(
    alpha: Colouring,
    sigma: Assignment,
    clause_meta: Sequence[Dict[str, object]],
    lists: Sequence[Set[int]],
    edges: Sequence[Tuple[int, int]],
) -> Colouring:
    """Explicitly execute the constructive path from PROOF.md Lemma 2 and verify every step."""
    cur = list(alpha)
    n = len(sigma)
    for meta in clause_meta:
        k_j = meta["k_j"]
        clause = meta["clause"]
        u_ids = meta["u_ids"]
        c_id = meta["c_id"]
        assert isinstance(k_j, int)
        assert isinstance(clause, tuple)
        assert isinstance(u_ids, list)
        if k_j == 1:
            continue
        assert isinstance(c_id, int)

        t_set = [
            r_idx
            for r_idx, (var_idx, s_val) in enumerate(clause, start=1)
            if sigma[var_idx] != s_val
        ]
        assert t_set, "Unsatisfied clause inside satisfying fiber"
        r0 = t_set[0]
        r1 = cur[c_id] - 1
        assert r1 in t_set, "Center colour does not correspond to a satisfied literal"

        steps = 0
        if r1 != r0:
            s_r0 = clause[r0 - 1][1]
            u_r0 = u_ids[r0 - 1]
            if cur[u_r0] != s_r0:
                cur[u_r0] = s_r0
                steps += 1
                assert is_valid_colouring(tuple(cur), lists, edges)
                assert tuple(cur[:n]) == sigma
            cur[c_id] = r0 + 1
            steps += 1
            assert is_valid_colouring(tuple(cur), lists, edges)
            assert tuple(cur[:n]) == sigma

        for r_idx in t_set:
            if r_idx == r0:
                continue
            u_r = u_ids[r_idx - 1]
            if cur[u_r] != r_idx + 1:
                cur[u_r] = r_idx + 1
                steps += 1
                assert is_valid_colouring(tuple(cur), lists, edges)
                assert tuple(cur[:n]) == sigma

        assert steps <= k_j + 1
    return tuple(cur)


def verify_instance(n: int, raw_clauses: Sequence[Clause], label: str) -> None:
    num_verts, lists, edges, _part_a, _part_b, norm_clauses, clause_meta = build_reduction(
        n, raw_clauses
    )
    adj = build_adj(num_verts, edges)

    # 1. Exact SAT solution space G(phi)
    all_sigmas = list(itertools.product((0, 1), repeat=n))
    sat_sigmas = [s for s in all_sigmas if eval_formula(raw_clauses, s)]
    # Check normalized CNF defines identical satisfying set
    for s in all_sigmas:
        norm_sat = all(
            any(s[var_idx] != s_val for var_idx, s_val in cl) for cl in norm_clauses
        )
        assert norm_sat == (s in sat_sigmas), f"[{label}] Normalization changed SAT set at {s}"

    # 2. Global exact L-colouring enumeration
    all_cols = enumerate_all_colourings_globally(num_verts, lists, adj)
    for col in all_cols:
        assert is_valid_colouring(col, lists, edges)

    # Group by fiber sigma = col[:n]
    fibers: Dict[Assignment, List[Colouring]] = {s: [] for s in all_sigmas}
    for col in all_cols:
        fibers[col[:n]].append(col)

    # 3. Verify Lemma 1 (Exact Support) & exact fiber cardinality
    for s in all_sigmas:
        if s in sat_sigmas:
            assert len(fibers[s]) > 0, f"[{label}] Satisfying {s} has empty fiber"
            expected_count = 1
            for meta in clause_meta:
                k_j = meta["k_j"]
                clause = meta["clause"]
                assert isinstance(k_j, int) and isinstance(clause, tuple)
                exts = enumerate_local_extensions(s, meta)
                t_count = sum(1 for var_idx, s_val in clause if s[var_idx] != s_val)
                assert t_count >= 1
                formula_count = 1 if k_j == 1 else t_count * (1 << (t_count - 1))
                assert len(exts) == formula_count, (
                    f"[{label}] Local extension count mismatch: {len(exts)} != {formula_count}"
                )
                expected_count *= len(exts)
            assert len(fibers[s]) == expected_count, (
                f"[{label}] Global fiber size mismatch at {s}: {len(fibers[s])} != {expected_count}"
            )
        else:
            assert len(fibers[s]) == 0, f"[{label}] Unsatisfying {s} has non-empty fiber"

    # 4. Verify Lemma 2 (Fiber Connectivity + constructive path)
    for s in sat_sigmas:
        f_cols = fibers[s]
        f_comps = reconfig_components(f_cols)
        assert len(f_comps) == 1, f"[{label}] Fiber for {s} has {len(f_comps)} components!"
        targets = {
            verify_canonical_fiber_path(col, s, clause_meta, lists, edges) for col in f_cols
        }
        assert len(targets) == 1, f"[{label}] Canonical path did not converge to unique alpha*"

    # 5. Verify Lemma 3 (Transition Compatibility) for every edge in G(phi)
    sat_set = set(sat_sigmas)
    for s in sat_sigmas:
        for i in range(n):
            s_prime = s[:i] + (1 - s[i],) + s[i + 1 :]
            if s_prime not in sat_set:
                continue
            # Build alpha and alpha_prime constructively per Lemma 3
            alpha = list(s) + [-1] * (num_verts - n)
            for meta in clause_meta:
                k_j = meta["k_j"]
                clause = meta["clause"]
                u_ids = meta["u_ids"]
                c_id = meta["c_id"]
                assert isinstance(k_j, int) and isinstance(clause, tuple) and isinstance(u_ids, list)
                vars_in_cl = [var_idx for var_idx, _ in clause]
                if i not in vars_in_cl:
                    exts = enumerate_local_extensions(s, meta)
                    assert exts
                    for v_id, col_val in exts[0].items():
                        alpha[v_id] = col_val
                else:
                    assert k_j >= 2 and isinstance(c_id, int)
                    other_t = [
                        r_idx
                        for r_idx, (var_idx, s_val) in enumerate(clause, start=1)
                        if var_idx != i and s[var_idx] != s_val
                    ]
                    assert other_t, f"[{label}] Lemma 3 failed to find r' != r"
                    r_prime = other_t[0]
                    alpha[c_id] = r_prime + 1
                    for q_idx, (_var_idx, s_val) in enumerate(clause, start=1):
                        u_q = u_ids[q_idx - 1]
                        alpha[u_q] = s_val if q_idx == r_prime else (q_idx + 1)
            alpha_t = tuple(alpha)
            alpha_p = tuple(s_prime) + alpha_t[n:]
            assert is_valid_colouring(alpha_t, lists, edges), f"[{label}] Lemma 3 alpha invalid"
            assert is_valid_colouring(alpha_p, lists, edges), f"[{label}] Lemma 3 alpha' invalid"

    # 6. Global Component Bijection between G(phi) and C_L(G_phi)
    sat_comps = reconfig_components(sat_sigmas)
    col_comps = reconfig_components(all_cols)
    assert len(sat_comps) == len(col_comps), (
        f"[{label}] Component count mismatch: |pi0(G(phi))|={len(sat_comps)} != |pi0(C_L)|={len(col_comps)}"
    )

    sat_comp_of: Dict[Assignment, int] = {}
    for cid, comp in enumerate(sat_comps):
        for s in comp:
            sat_comp_of[s] = cid

    seen_sat_cids: Set[int] = set()
    for c_comp in col_comps:
        projected_cids = {sat_comp_of[col[:n]] for col in c_comp}
        assert len(projected_cids) == 1, f"[{label}] Colouring component spans multiple SAT components"
        seen_sat_cids.update(projected_cids)
    assert seen_sat_cids == set(range(len(sat_comps))), f"[{label}] Projection not surjective"

    # Verify connectedness equivalence (for non-empty and empty alike)
    g_phi_connected = len(sat_comps) <= 1
    c_l_connected = len(col_comps) <= 1
    assert g_phi_connected == c_l_connected


def verify_membership_algorithm_examples() -> None:
    """Independently check the membership definition on small non-reduction graphs."""
    # Example 1: C_6 with uniform lists {0,1,2} is NOT 3-mixing (famous Cereceda et al. minimal example)
    n6 = 6
    lists6 = [{0, 1, 2} for _ in range(n6)]
    edges6 = [(i, (i + 1) % n6) for i in range(n6)]
    cols6 = enumerate_all_colourings_globally(n6, lists6, build_adj(n6, edges6))
    comps6 = reconfig_components(cols6)
    assert len(comps6) > 1, "C_6 should NOT be 3-mixing (frozen cycles (0,1,2,0,1,2) vs (0,2,1,0,2,1))"

    # Example 2: C_4 with uniform lists {0,1,2} IS 3-mixing
    n4 = 4
    lists4 = [{0, 1, 2} for _ in range(n4)]
    edges4 = [(i, (i + 1) % n4) for i in range(n4)]
    cols4 = enumerate_all_colourings_globally(n4, lists4, build_adj(n4, edges4))
    comps4 = reconfig_components(cols4)
    assert len(comps4) == 1, "C_4 should be 3-mixing"

    # Example 3: K_{2,2} with lists {0,1} has 2 frozen colourings (not 2-mixing)
    lists_k22 = [{0, 1} for _ in range(4)]
    cols_k22 = enumerate_all_colourings_globally(4, lists_k22, build_adj(4, edges4))
    comps_k22 = reconfig_components(cols_k22)
    assert len(cols_k22) == 2 and len(comps_k22) == 2


def main() -> int:
    check_no_floats_in_self()

    checked = 0

    # A. Empty formula (m=0) for n = 0, 1, 2, 3
    for n in range(4):
        verify_instance(n, [], f"empty_m0_n{n}")
        checked += 1

    # B. Exhaustive all single-clause polarity gadgets for k_j in {1, 2, 3} (2 + 4 + 8 = 14)
    for k_j in (1, 2, 3):
        for mask in range(1 << k_j):
            clause = tuple((r, bool((mask >> r) & 1)) for r in range(k_j))
            verify_instance(k_j, [clause], f"single_k{k_j}_mask{mask}")
            checked += 1

    # C. Normalization edge cases: tautologies + duplicate literals
    verify_instance(
        2,
        [
            ((0, True), (0, False), (1, True)),  # tautology
            ((0, True), (0, True), (1, False)),  # duplicate -> 2-clause
        ],
        "norm_tautology_and_dup",
    )
    verify_instance(
        2,
        [
            ((0, True), (0, False), (1, True)),  # tautology only -> reduces to m=0
        ],
        "norm_all_tautology",
    )
    verify_instance(
        1,
        [
            ((0, True), (0, True), (0, True)),  # triple duplicate -> unit clause
        ],
        "norm_triple_dup_unit",
    )
    checked += 3

    # D. Structured multi-clause edge cases (unsat, unique sat, isolated components, non-empty multi-components)
    # 1) Unsatisfiable (0 solutions)
    verify_instance(1, [((0, True),), ((0, False),)], "unsat_unit")
    verify_instance(
        3,
        [
            ((v0, b0), (v1, b1), (v2, b2))
            for b0, b1, b2 in itertools.product((True, False), repeat=3)
            for v0, v1, v2 in [(0, 1, 2)]
        ],
        "unsat_all8_3clauses",
    )
    # 2) Unique solution in pure 3-CNF (all 7 other assignments blocked on 3 vars)
    verify_instance(
        3,
        [
            ((0, True), (1, True), (2, True)),
            ((0, True), (1, True), (2, False)),
            ((0, True), (1, False), (2, True)),
            ((0, True), (1, False), (2, False)),
            ((0, False), (1, True), (2, True)),
            ((0, False), (1, True), (2, False)),
            ((0, False), (1, False), (2, True)),
        ],
        "unique_sat_pure_3cnf",
    )
    # 3) Parity x0 ^ x1 ^ x2 = 0 (4 isolated solutions -> 4 components!)
    verify_instance(
        3,
        [
            ((0, False), (1, True), (2, True)),
            ((0, True), (1, False), (2, True)),
            ((0, True), (1, True), (2, False)),
            ((0, False), (1, False), (2, False)),
        ],
        "parity_4_isolated_components",
    )
    # 4) Two non-trivial components of size 2 each on n=4: (x0=x1=x2) with x3 free
    # Pure 3-clauses forcing x0=x1=x2: (~x0 v x1 v x2)? Wait: (x0=x1) & (x1=x2) in 2-clauses,
    # or in 3-clauses via dummy variable x3? Let's test 2-clauses + 3-clause and pure 3-clauses!
    verify_instance(
        4,
        [
            ((0, False), (1, True)),
            ((1, False), (2, True)),
            ((2, False), (0, True)),
            ((0, True), (1, True), (3, True)),  # keeps both (0,0,0,1) and (1,1,1,1), blocks (0,0,0,0)
        ],
        "two_components_asymmetric",
    )
    # 5) Pure 3-CNF with 2 components of size 2: x0=x1=x2 and x3 free ->
    # exclude 001*, 010*, 100*, 110*, 101*, 011* using pairs of 3-clauses with x3 and ~x3
    pure3_two_comps: List[Clause] = []
    for a, b, c in [(0, 0, 1), (0, 1, 0), (1, 0, 0), (1, 1, 0), (1, 0, 1), (0, 1, 1)]:
        for d in (0, 1):
            pure3_two_comps.append(
                (
                    (0, a == 0),
                    (1, b == 0),
                    (2, c == 0),
                )
            )
            break  # wait, 3-clause on vars 0,1,2 alone already excludes (a,b,c) regardless of x3!
    verify_instance(4, pure3_two_comps, "pure3_two_size2_components")
    checked += 6

    # E. Exhaustive 3-variable 2-clause pairs (all pairs of 2-clauses on 3 vars) -> sample all 4-var
    # Actually let's test ALL pairs of 3-clauses on 3 variables: (8*1)*(8*1) = 64 formulas,
    # and ALL triples of 3-clauses on 3 variables: C(8,3) = 56 formulas!
    all_3clauses_on_3 = [
        ((0, b0), (1, b1), (2, b2))
        for b0, b1, b2 in itertools.product((True, False), repeat=3)
    ]
    for comb in itertools.combinations(all_3clauses_on_3, 2):
        verify_instance(3, list(comb), f"exhaustive_n3_2clauses_{checked}")
        checked += 1
    for comb in itertools.combinations(all_3clauses_on_3, 3):
        verify_instance(3, list(comb), f"exhaustive_n3_3clauses_{checked}")
        checked += 1

    # F. Deterministic pseudo-random mixed 1/2/3-CNF formulas on n in {2,3,4}, m in {1..4}
    rng = random.Random(20261217)
    for trial in range(100):
        n = rng.choice([2, 3, 4])
        m = rng.choice([1, 2, 3, 4])
        clauses: List[Clause] = []
        for _ in range(m):
            k_j = rng.choice([1, 2, 3])
            k_j = min(k_j, n)
            vars_chosen = rng.sample(range(n), k_j)
            cl = tuple((v, rng.choice([True, False])) for v in vars_chosen)
            clauses.append(cl)
        verify_instance(n, clauses, f"random_trial_{trial}")
        checked += 1

    # G. Non-reduction membership sanity examples
    verify_membership_algorithm_examples()
    checked += 3

    print(f"PASS: independent zero-float verification succeeded across {checked} instances/checks.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
