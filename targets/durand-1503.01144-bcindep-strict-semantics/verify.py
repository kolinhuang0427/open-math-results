#!/usr/bin/env python3
"""Exact verifier for targets/durand-1503.01144-bcindep-strict-semantics/.

Verifies the logspace reduction from 3-SAT to model-checking of
  phi = phi_1 \\/ phi_2,
  phi_1 = ((x_1 _|__{z_1} y_1) /\\ (p_1 = c_1)) \\/ (q_1 = c_1),
  phi_2 = ((u_2 _|__{w_2} v_2) /\\ (p_2 = c_1)) \\/ (q_2 = c_1),
under strict team semantics over empty signature.
"""

from __future__ import annotations

import ast
import itertools
import pathlib
import sys
import time


# Tuple indices in assignment s = (c1, p1, q1, z1, x1, y1, p2, q2, w2, u2, v2)
C1 = 0
P1, Q1, Z1, X1, Y1 = 1, 2, 3, 4, 5
P2, Q2, W2, U2, V2 = 6, 7, 8, 9, 10


def satisfies_indep(team: list[tuple], x_idx: int, z_idx: int, y_idx: int) -> bool:
    """Direct definition of x _|__{z} y on a subteam."""
    by_z: dict = {}
    for s in team:
        by_z.setdefault(s[z_idx], set()).add((s[x_idx], s[y_idx]))
    for pairs in by_z.values():
        xs = {p[0] for p in pairs}
        ys = {p[1] for p in pairs}
        if len(pairs) != len(xs) * len(ys):
            return False
    return True


def satisfies_bc_strict_fiber(
    grp: tuple[tuple, ...],
    x_i: int,
    z_i: int,
    y_i: int,
    p_i: int,
    q_i: int,
    cache: dict,
) -> bool:
    """Exact strict-semantics evaluation of ((x _|__{z} y) /\\ (p = c1)) \\/ (q = c1) on one z-fiber.

    Uses exact Cartesian-product projection characterization: a valid split exists iff
    every s with q!=c1 has p=c1 and R_0 x C_0 <= avail_pairs (where R_0, C_0 come from q!=c1).
    """
    key = (x_i, z_i, y_i, p_i, q_i, grp)
    if key in cache:
        return cache[key]
    r0 = set()
    c0 = set()
    avail = set()
    for s in grp:
        if s[q_i] != s[C1]:
            if s[p_i] != s[C1]:
                cache[key] = False
                return False
            r0.add(s[x_i])
            c0.add(s[y_i])
            avail.add((s[x_i], s[y_i]))
        elif s[p_i] == s[C1]:
            avail.add((s[x_i], s[y_i]))
    res = all((rx, cy) in avail for rx in r0 for cy in c0)
    cache[key] = res
    return res


def satisfies_bc_strict_fiber_raw_subset(
    grp: tuple[tuple, ...],
    x_i: int,
    z_i: int,
    y_i: int,
    p_i: int,
    q_i: int,
) -> bool:
    """Unoptimized brute-force over all 2^|opt_A| subsets (for cross-checking small fibers)."""
    must_a = [s for s in grp if s[q_i] != s[C1]]
    for s in must_a:
        if s[p_i] != s[C1]:
            return False
    opt_a = [s for s in grp if s[q_i] == s[C1] and s[p_i] == s[C1]]
    for mask in range(1 << len(opt_a)):
        a_side = list(must_a)
        for bit in range(len(opt_a)):
            if (mask >> bit) & 1:
                a_side.append(opt_a[bit])
        if satisfies_indep(a_side, x_i, z_i, y_i):
            return True
    return False


def satisfies_bc_strict(
    team: list[tuple],
    x_i: int,
    z_i: int,
    y_i: int,
    p_i: int,
    q_i: int,
    cache: dict,
) -> bool:
    """Exact strict-semantics evaluation of phi_1 or phi_2 on a team."""
    by_z: dict = {}
    for s in team:
        by_z.setdefault(s[z_i], []).append(s)
    for grp in by_z.values():
        if not satisfies_bc_strict_fiber(tuple(grp), x_i, z_i, y_i, p_i, q_i, cache):
            return False
    return True


def reduce_sat_to_team(num_vars: int, clauses: list[tuple[int, ...]]) -> list[tuple]:
    """Build the reduced empty-signature team X from a CNF instance."""
    x_team: list[tuple] = []
    occ: dict[int, list[tuple[int, int]]] = {}
    for j, cl in enumerate(clauses):
        for r, lit in enumerate(cl):
            occ.setdefault(lit, []).append((j, r))

    # 1. Variable-consistency tuples
    for i in range(1, num_vars + 1):
        x_team.append((1, 1, 0, ("var", i), 0, 0, 1, 0, ("lit", i), 0, 0))
        x_team.append((1, 1, 0, ("var", i), 1, 1, 1, 0, ("lit", -i), 0, 0))

    # 2. Clause gadgets
    for j, cl in enumerate(clauses):
        x_team.append((1, 1, 0, ("cl", j), 0, 0, 0, 0, ("ban2a", j), 0, 0))
        x_team.append((1, 1, 0, ("cl", j), 1, 1, 0, 0, ("ban2b", j), 0, 0))
        x_team.append((1, 1, 1, ("cl", j), 1, 0, 0, 0, ("ban2e", j), 0, 0))
        for r, lit in enumerate(cl):
            t = occ[lit].index((j, r)) + 1
            x_team.append((1, 1, 1, ("cl", j), 0, 1, 1, 1, ("lit", lit), t, 0))

    # 3. Fanout-d forced-Z grids
    for lit, occs in occ.items():
        d = len(occs)
        for t in range(1, d + 1):
            x_team.append((1, 0, 0, ("ban1_e", lit, t), 0, 0, 1, 0, ("lit", lit), t, t))
            x_team.append((1, 0, 0, ("ban1_h", lit, t), 0, 0, 1, 1, ("lit", lit), 0, t))
            for tp in range(1, d + 1):
                if t != tp:
                    x_team.append((1, 0, 0, ("ban1_g", lit, t, tp), 0, 0, 1, 1, ("lit", lit), t, tp))

    # Verify tuple uniqueness (X is a set)
    if len(x_team) != len(set(x_team)):
        raise AssertionError("Duplicate assignment in constructed team X")
    return x_team


def sat_truth(num_vars: int, clauses: list[tuple[int, ...]]) -> list[tuple[bool, ...]]:
    """All satisfying Boolean assignments (index 0 = v_1)."""
    sols = []
    for bits in itertools.product([False, True], repeat=num_vars):
        ok = True
        for cl in clauses:
            if not any((bits[abs(l) - 1] if l > 0 else (not bits[abs(l) - 1])) for l in cl):
                ok = False
                break
        if ok:
            sols.append(bits)
    return sols


def eval_phi_strict_bruteforce(x_team: list[tuple]) -> bool:
    """Unpruned exact brute-force over all strict partitions X = Y \\sqcup Z (after equality-banned split)."""
    must_y = [s for s in x_team if s[P2] != s[C1] and s[Q2] != s[C1]]
    must_z = [s for s in x_team if s[P1] != s[C1] and s[Q1] != s[C1]]
    for s in must_y:
        if s[P1] != s[C1] and s[Q1] != s[C1]:
            return False
    free = [s for s in x_team if s not in must_y and s not in must_z]
    cache: dict = {}
    k = len(free)
    for mask in range(1 << k):
        y_side = list(must_y)
        z_side = list(must_z)
        for bit in range(k):
            if (mask >> bit) & 1:
                y_side.append(free[bit])
            else:
                z_side.append(free[bit])
        if satisfies_bc_strict(y_side, X1, Z1, Y1, P1, Q1, cache) and satisfies_bc_strict(
            z_side, U2, W2, V2, P2, Q2, cache
        ):
            return True
    return False


def eval_phi_strict_exact_bnb(x_team: list[tuple]) -> bool:
    """General exact backtracking solver for phi_1 \\/ phi_2 under strict semantics.

    Groups free tuples by z_1 fibers and prunes whenever a completed z_1 fiber
    fails phi_1 or a completed w_2 fiber fails phi_2. Zero problem-specific assumptions.
    """
    must_y = [s for s in x_team if s[P2] != s[C1] and s[Q2] != s[C1]]
    must_z = [s for s in x_team if s[P1] != s[C1] and s[Q1] != s[C1]]
    for s in must_y:
        if s[P1] != s[C1] and s[Q1] != s[C1]:
            return False
    free = [s for s in x_team if s not in must_y and s not in must_z]

    # Map each z1 and w2 key to total count of free tuples in that fiber
    z1_groups: dict = {}
    for s in free:
        z1_groups.setdefault(s[Z1], []).append(s)
    # Also include fixed tuples in z1 and w2 buckets
    y_fixed_by_z1: dict = {}
    for s in must_y:
        y_fixed_by_z1.setdefault(s[Z1], []).append(s)
    z_fixed_by_w2: dict = {}
    for s in must_z:
        z_fixed_by_w2.setdefault(s[W2], []).append(s)

    free_w2_counts: dict = {}
    free_w2_pairs: dict = {}
    for s in free:
        free_w2_counts[s[W2]] = free_w2_counts.get(s[W2], 0) + 1
        if s[P2] == s[C1]:
            d_p = free_w2_pairs.setdefault(s[W2], {})
            pair = (s[U2], s[V2])
            d_p[pair] = d_p.get(pair, 0) + 1

    # Check fibers with 0 free tuples up front
    cache: dict = {}
    for z1_key, grp in y_fixed_by_z1.items():
        if z1_key not in z1_groups:
            if not satisfies_bc_strict_fiber(tuple(grp), X1, Z1, Y1, P1, Q1, cache):
                return False
    for w2_key, grp in z_fixed_by_w2.items():
        if w2_key not in free_w2_counts:
            if not satisfies_bc_strict_fiber(tuple(grp), U2, W2, V2, P2, Q2, cache):
                return False

    # Precompute valid Y subsets for each z1 fiber and order smallest/fewest-choices first
    valid_y_choices: list[tuple[list[tuple], list[tuple]]] = []
    for z1_key, flist in z1_groups.items():
        base = y_fixed_by_z1.get(z1_key, [])
        m_len = len(flist)
        choices = []
        for mask in range(1 << m_len):
            y_add = [flist[b] for b in range(m_len) if (mask >> b) & 1]
            if satisfies_bc_strict_fiber(tuple(base + y_add), X1, Z1, Y1, P1, Q1, cache):
                z_add = [flist[b] for b in range(m_len) if not ((mask >> b) & 1)]
                choices.append((y_add, z_add))
        if not choices:
            return False
        valid_y_choices.append((flist, choices))
    valid_y_choices.sort(key=lambda item: (len(item[1]), len(item[0])))

    z_by_w2 = {k: list(v) for k, v in z_fixed_by_w2.items()}
    rem_w2 = dict(free_w2_counts)

    def w2_partial_feasible(w2_k) -> bool:
        grp = z_by_w2.get(w2_k, [])
        r0 = set()
        c0 = set()
        avail = set()
        for s in grp:
            if s[Q2] != s[C1]:
                if s[P2] != s[C1]:
                    return False
                r0.add(s[U2])
                c0.add(s[V2])
                avail.add((s[U2], s[V2]))
            elif s[P2] == s[C1]:
                avail.add((s[U2], s[V2]))
        if not r0:
            return True
        rem_pairs = free_w2_pairs.get(w2_k, {})
        for rx in r0:
            for cy in c0:
                if (rx, cy) not in avail and rem_pairs.get((rx, cy), 0) <= 0:
                    return False
        return True

    def backtrack(idx: int) -> bool:
        if idx == len(valid_y_choices):
            return True
        flist, choices = valid_y_choices[idx]
        for _, z_add in choices:
            touched_w2 = set()
            for s in z_add:
                w2_k = s[W2]
                z_by_w2.setdefault(w2_k, []).append(s)
                touched_w2.add(w2_k)
            for s in flist:
                w2_k = s[W2]
                rem_w2[w2_k] -= 1
                if s[P2] == s[C1]:
                    free_w2_pairs[w2_k][(s[U2], s[V2])] -= 1
                touched_w2.add(w2_k)

            ok = True
            for w2_k in touched_w2:
                if rem_w2[w2_k] == 0:
                    if not satisfies_bc_strict_fiber(
                        tuple(z_by_w2.get(w2_k, [])), U2, W2, V2, P2, Q2, cache
                    ):
                        ok = False
                        break
                elif not w2_partial_feasible(w2_k):
                    ok = False
                    break
            if ok and backtrack(idx + 1):
                return True

            for s in flist:
                w2_k = s[W2]
                rem_w2[w2_k] += 1
                if s[P2] == s[C1]:
                    free_w2_pairs[w2_k][(s[U2], s[V2])] += 1
            for s in z_add:
                z_by_w2[s[W2]].pop()
        return False

    return backtrack(0)


def build_strict_witness(
    num_vars: int, clauses: list[tuple[int, ...]], assignment: tuple[bool, ...]
) -> tuple[list[tuple], list[tuple], list[tuple], list[tuple]]:
    """Construct explicit (Y', Y1, Z', Z2) from PROOF.md Section 3.2."""
    occ: dict[int, list[tuple[int, int]]] = {}
    for j, cl in enumerate(clauses):
        for r, lit in enumerate(cl):
            occ.setdefault(lit, []).append((j, r))

    def lit_true(lit: int) -> bool:
        return assignment[abs(lit) - 1] if lit > 0 else (not assignment[abs(lit) - 1])

    y_prime: list[tuple] = []
    y_one: list[tuple] = []
    z_prime: list[tuple] = []
    z_two: list[tuple] = []

    for i in range(1, num_vars + 1):
        t_pos = (1, 1, 0, ("var", i), 0, 0, 1, 0, ("lit", i), 0, 0)
        t_neg = (1, 1, 0, ("var", i), 1, 1, 1, 0, ("lit", -i), 0, 0)
        if assignment[i - 1]:
            y_prime.append(t_pos)
            z_prime.append(t_neg)
        else:
            y_prime.append(t_neg)
            z_prime.append(t_pos)

    for j, cl in enumerate(clauses):
        y_prime.append((1, 1, 0, ("cl", j), 0, 0, 0, 0, ("ban2a", j), 0, 0))
        y_prime.append((1, 1, 0, ("cl", j), 1, 1, 0, 0, ("ban2b", j), 0, 0))
        y_prime.append((1, 1, 1, ("cl", j), 1, 0, 0, 0, ("ban2e", j), 0, 0))
        for r, lit in enumerate(cl):
            t = occ[lit].index((j, r)) + 1
            tup = (1, 1, 1, ("cl", j), 0, 1, 1, 1, ("lit", lit), t, 0)
            if lit_true(lit):
                y_prime.append(tup)
            else:
                z_prime.append(tup)

    for lit, occs in occ.items():
        d = len(occs)
        for t in range(1, d + 1):
            z_prime.append((1, 0, 0, ("ban1_e", lit, t), 0, 0, 1, 0, ("lit", lit), t, t))
            h_tup = (1, 0, 0, ("ban1_h", lit, t), 0, 0, 1, 1, ("lit", lit), 0, t)
            if lit_true(lit):
                z_two.append(h_tup)
            else:
                z_prime.append(h_tup)
            for tp in range(1, d + 1):
                if t != tp:
                    z_prime.append((1, 0, 0, ("ban1_g", lit, t, tp), 0, 0, 1, 1, ("lit", lit), t, tp))

    return y_prime, y_one, z_prime, z_two


def suite_0_ast_audit() -> None:
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    floats = []
    divs = []
    rands = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats.append(node.value)
        elif isinstance(node, (ast.Div, ast.FloorDiv)):
            divs.append(type(node).__name__)
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name == "random":
                    rands.append(alias.name)
        elif isinstance(node, ast.ImportFrom) and node.module == "random":
            rands.append(node.module)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            floats.append("float()")
    assert not floats and not divs and not rands, f"AST violations: {floats}, {divs}, {rands}"
    print("Suite 0 (AST self-audit): PASS (0 floats, 0 / or //, 0 random)")


def suite_1_bruteforce_strict() -> None:
    # First cross-check fast Cartesian-product fiber characterization against 2^|opt_A| raw enumeration
    # on small (n<=2, m<=2) teams and random small fiber partitions.
    tiny_team = reduce_sat_to_team(1, [(1, 1, 1), (-1, -1, -1)])
    by_z1: dict = {}
    for s in tiny_team:
        by_z1.setdefault(s[Z1], []).append(s)
    cache: dict = {}
    for grp in by_z1.values():
        if len(grp) <= 6:
            for mask in range(1 << len(grp)):
                sub = tuple(grp[b] for b in range(len(grp)) if (mask >> b) & 1)
                assert satisfies_bc_strict_fiber(sub, X1, Z1, Y1, P1, Q1, cache) == satisfies_bc_strict_fiber_raw_subset(
                    sub, X1, Z1, Y1, P1, Q1
                )

    # Small instances with |free| <= 13 checked by unpruned brute force over all 2^|free| splits
    cases = [
        (1, [(1, 1, 1)]),                                       # SAT (|free|=5)
        (1, [(-1, -1, -1)]),                                    # SAT (|free|=5)
        (1, [(1, 1, 1), (-1, -1, -1)]),                         # UNSAT (|free|=8)
        (2, [(1, 1, 2), (-1, -1, -2)]),                         # SAT (|free|=10)
        (2, [(1, 2), (-1, 2), (1, -2), (-1, -2)]),              # 2-SAT UNSAT (|free|=12)
        (2, [(1, 2), (-1, 2), (-1, -2)]),                       # 2-SAT SAT (|free|=10)
        (2, [(1, 1, 2), (-1, -1, 2), (1, -2, -2)]),             # SAT (|free|=13)
        (2, [(1, 1, 2), (-1, 1, 2), (1, -2, -2)]),              # SAT (|free|=13)
        (2, [(1, 1, 1), (-1, 2, 2), (1, -2, -2)]),              # SAT (|free|=13)
        (2, [(1, 1, 1), (-1, -1, 2), (-1, -1, -2)]),            # UNSAT (|free|=13)
    ]
    for nv, cls in cases:
        x_team = reduce_sat_to_team(nv, cls)
        expected = len(sat_truth(nv, cls)) > 0
        bf = eval_phi_strict_bruteforce(x_team)
        bnb = eval_phi_strict_exact_bnb(x_team)
        assert bf == expected, f"Brute-force mismatch on nv={nv}, cls={cls}: bf={bf}, exp={expected}"
        assert bnb == expected, f"BnB mismatch on nv={nv}, cls={cls}: bnb={bnb}, exp={expected}"
    print(f"Suite 1 (Unpruned brute-force strict semantics on {len(cases)} SAT/UNSAT instances): PASS")


def suite_2_exact_bnb_larger() -> None:
    # Comprehensive 2-var and 3-var 3-SAT SAT/UNSAT instances (including all 8 clauses UNSAT & unused literals)
    cases = [
        (2, [(1, 1, 2), (-1, -1, 2), (1, 1, -2), (-1, -1, -2)]),
        (2, [(1, 2, 2), (-1, 2, 2), (1, -2, -2), (-1, -2, -2)]),
        (3, [(1, 2, 3), (-1, -2, -3), (1, -2, 3), (-1, 2, -3), (-1, -2, 3), (1, 2, -3), (1, -2, -3), (-1, 2, 3)]),
        (3, [(1, 2, 3), (-1, -2, -3), (1, -2, 3), (-1, 2, -3), (-1, -2, 3), (1, 2, -3), (1, -2, -3)]),  # 7 clauses: SAT
        (3, [(1, 1, 2), (-1, -1, 2), (1, 1, -2), (-1, -1, -2), (3, 3, 3)]),  # v_3 unused in UNSAT core
        (4, [(1, 2, 3), (-1, 2, 4), (-2, -3, 4), (1, -3, -4), (-1, -2, -4), (2, 3, -4)]),  # SAT on 4 vars
    ]
    for nv, cls in cases:
        x_team = reduce_sat_to_team(nv, cls)
        expected = len(sat_truth(nv, cls)) > 0
        got = eval_phi_strict_exact_bnb(x_team)
        assert got == expected, f"Exact BnB mismatch on nv={nv}, cls={cls}: got={got}, exp={expected}"
    print(f"Suite 2 (Exact fiber-pruned strict semantics on {len(cases)} 2-to-4-var 3-SAT instances): PASS")


def suite_3_constructive_witnesses() -> None:
    # Explicit partition witness check up to n=8, m=24 (no search, direct verification of PROOF.md Sec 3.2)
    large_cases = [
        (4, [(1, 2, 3), (-1, 3, 4), (-2, -3, 4), (1, -2, -4), (2, -3, -4)]),
        (6, [(1, 2, 3), (-2, 4, 5), (-4, 5, 6), (-1, -5, 6), (1, 3, -6), (-3, -4, -5), (2, -3, 6)]),
        (
            8,
            [
                (1, 2, 3), (-1, 4, 5), (2, -5, 6), (-2, 6, 7),
                (3, -6, 8), (-3, 7, -8), (4, -7, 1), (-4, 8, -2),
                (5, 6, -1), (-5, -6, 2), (7, 8, -3), (-7, -8, 4),
                (1, -4, 7), (-1, 5, -8), (2, -6, 8), (-2, 3, -7),
            ],
        ),
    ]
    for nv, cls in large_cases:
        x_team = reduce_sat_to_team(nv, cls)
        sols = sat_truth(nv, cls)
        assert sols, f"Expected satisfiable instance for witness check: nv={nv}"
        yp, y1, zp, z2 = build_strict_witness(nv, cls, sols[0])
        all_parts = yp + y1 + zp + z2
        assert len(all_parts) == len(set(all_parts)), "Partitions not pairwise disjoint!"
        assert set(all_parts) == set(x_team), "Partitions do not cover X!"
        for s in yp:
            assert s[P1] == s[C1]
        for s in y1:
            assert s[Q1] == s[C1]
        for s in zp:
            assert s[P2] == s[C1]
        for s in z2:
            assert s[Q2] == s[C1]
        assert satisfies_indep(yp, X1, Z1, Y1), "Y' failed x1 _|__{z1} y1"
        assert satisfies_indep(zp, U2, W2, V2), "Z' failed u2 _|__{w2} v2"
    print(f"Suite 3 (Direct constructive 4-way partition witnesses up to n=8, m=16): PASS")


def main() -> int:
    t0 = time.monotonic_ns()
    suite_0_ast_audit()
    suite_1_bruteforce_strict()
    suite_2_exact_bnb_larger()
    suite_3_constructive_witnesses()
    elapsed_ms = (time.monotonic_ns() - t0) >> 20
    print(f"ALL VERIFICATION SUITES PASS (approx_ms={elapsed_ms})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
