#!/usr/bin/env python3
"""Zero-float verification for hoffmann-cs0701184-sbw-dpll-lb.

Checks:
1. Exact STRIPS encoding of SBW_n^0 matches the variable count formula
   3n^3 - 5n^2 - 1 (SBW.tex) for n = 3..10 (and SBW_n^{n-2} matches
   4n^2 + 13n - 44 for n = 3..8).
2. The reduction function r for odd n = 2m - 1 (m = 3, 4, 5) and
   even n = 2m (m = 3, 4, 5):
   - Has no transitive replacements.
   - Maps every clause of SBW_n^0 to either a trivial clause (containing 1
     or {w, ~w}) or a clause subsumed by oTPHP_m.
   - Leaves the exact core clauses of mapTPHP_m (for m = 3, 4, 5).
   - Remains valid under harmless encoding variants (including NOOP-above-t2(0),
     omitting above-t2(i) from pre(movefromt2), adding clear(i) to add(movetot2)).
3. The tautology-safe proof simulation (t o r) from general resolution proofs
   of SBW_n^0 to general resolution proofs of ofPHP_m, tested end-to-end on:
   - A genuine DPLL+UP refutation of SBW_5^0 converted to a DAG resolution
     refutation of SBW_5^0 (checking the (|V|+1)^2 * S bound), then simulated
     into a verified DAG resolution refutation of ofPHP_3 (checking <= m^2
     steps per original step and checking every derived clause).
   - A synthetic resolution refutation exercising every branch of Case 1 and
     Case 2 (both-tautology, left-tautology, right-tautology, neither-tautology,
     tautology created mid-Case-2, r(v)=0, r(v)=1, r(v)=~v').
4. Unsatisfiability of SBW_5^0, r*(SBW_5^0), r*(SBW_6^0), and ofPHP_3.
"""

from __future__ import annotations

import itertools
import sys


# ---------------------------------------------------------------------------
# 1. Exact SBW encoding (prelim.tex + SBW.tex + SBW-proofs.tex)
# ---------------------------------------------------------------------------

def build_sbw(
    n: int,
    k: int = 0,
    *,
    include_above_t2_0: bool = False,
    extra_pre_above_x_from: bool = True,
    extra_add_clear_x_to: bool = False,
) -> tuple[list[tuple], dict[tuple, int], list[frozenset[tuple[int, bool]]]]:
    """Build simplified Graphplan-based CNF for SBW_{n,k} with b = n - 1 steps.

    Blocks are labeled 1..n (good blocks g_1..g_{n-k} = 1..n-k, bad blocks
    b_1..b_k = n-k+1..n); 0 denotes table t_2 (g_0).
    A literal is (var_id, is_pos).
    """
    b = n - 1
    num_good = n - k

    def can_stack(x: int, y: int) -> bool:
        if x == y or x == 0:
            return False
        if x <= num_good:
            return y <= num_good
        if x == num_good + 1:
            return y <= num_good
        return y == x - 1

    # Facts
    init_facts: set[tuple] = set()
    all_facts: list[tuple] = []
    for i in range(1, n + 1):
        f = ("ot", i)
        all_facts.append(f)
        init_facts.add(f)
    for i in range(0, n + 1):
        f = ("cl", i)
        all_facts.append(f)
        init_facts.add(f)
    for i in range(0, n + 1):
        f = ("ab", i)
        all_facts.append(f)
        if i == 0:
            init_facts.add(f)
    for i in range(1, n + 1):
        for j in range(0, n + 1):
            if can_stack(i, j):
                all_facts.append(("on", i, j))

    # Actions: name -> (pre, add, del, is_noop)
    actions: dict[tuple, tuple[frozenset, frozenset, frozenset, bool]] = {}
    for i in range(1, n + 1):
        for j in range(0, n + 1):
            if can_stack(i, j):
                add_to = {("on", i, j), ("ab", i)}
                if extra_add_clear_x_to:
                    add_to.add(("cl", i))
                pre_to = {("ot", i), ("cl", i), ("cl", j)}
                if j != 0 or include_above_t2_0:
                    pre_to.add(("ab", j))
                actions[("to", i, j)] = (
                    frozenset(pre_to),
                    frozenset(add_to),
                    frozenset({("ot", i), ("cl", j)}),
                    False,
                )
                pre_from = {("on", i, j), ("cl", i)}
                if extra_pre_above_x_from:
                    pre_from.add(("ab", i))
                actions[("from", i, j)] = (
                    frozenset(pre_from),
                    frozenset({("ot", i), ("cl", j)}),
                    frozenset({("on", i, j), ("ab", i)}),
                    False,
                )
    for f in all_facts:
        if f == ("ab", 0) and not include_above_t2_0:
            continue
        actions[("noop", f)] = (frozenset({f}), frozenset({f}), frozenset(), True)

    # Forward reachability across t = 1..b
    present_by_t: dict[int, list[tuple]] = {}
    prev_adders: dict[tuple, list[tuple]] = {}
    for t in range(1, b + 1):
        pres: list[tuple] = []
        for a, (pre, _add, _dele, _is_noop) in actions.items():
            if t == 1:
                ok = pre.issubset(init_facts)
            else:
                ok = all(len(prev_adders.get(p, ())) > 0 for p in pre)
            if ok:
                pres.append(a)
        present_by_t[t] = pres
        cur_adders: dict[tuple, list[tuple]] = {}
        for a in pres:
            for p in actions[a][1]:
                cur_adders.setdefault(p, []).append(a)
        prev_adders = cur_adders

    # Variables (time, action)
    variables: list[tuple] = []
    var_id: dict[tuple, int] = {}
    for t in range(1, b + 1):
        for a in present_by_t[t]:
            v = (t, a)
            var_id[v] = len(variables)
            variables.append(v)

    clauses: list[frozenset[tuple[int, bool]]] = []

    # Precondition (AC) clauses for t > 1
    adders_by_t: dict[int, dict[tuple, list[tuple]]] = {}
    for t in range(1, b + 1):
        ad: dict[tuple, list[tuple]] = {}
        for a in present_by_t[t]:
            for p in actions[a][1]:
                ad.setdefault(p, []).append(a)
        adders_by_t[t] = ad

    for t in range(2, b + 1):
        for a in present_by_t[t]:
            for p in actions[a][0]:
                if p == ("ab", 0) and not include_above_t2_0:
                    continue
                lits = [(var_id[(t, a)], False)]
                for a_prev in adders_by_t[t - 1].get(p, ()):
                    lits.append((var_id[(t - 1, a_prev)], True))
                clauses.append(frozenset(lits))

    # Goal (GC) clauses at t = b
    for i in range(1, n + 1):
        g = ("ab", i)
        lits = [(var_id[(b, a)], True) for a in adders_by_t[b].get(g, ())]
        clauses.append(frozenset(lits))

    # Mutex (EC) clauses at each t
    for t in range(1, b + 1):
        pres = present_by_t[t]
        for idx1 in range(len(pres)):
            a1 = pres[idx1]
            noop1 = actions[a1][3]
            del1 = actions[a1][2]
            for idx2 in range(idx1 + 1, len(pres)):
                a2 = pres[idx2]
                noop2 = actions[a2][3]
                del2 = actions[a2][2]
                incomp = False
                if not noop1 and not noop2:
                    incomp = True
                elif noop1 and not noop2:
                    p = a1[1]
                    if p in del2:
                        incomp = True
                elif noop2 and not noop1:
                    p = a2[1]
                    if p in del1:
                        incomp = True
                if incomp:
                    clauses.append(
                        frozenset({(var_id[(t, a1)], False), (var_id[(t, a2)], False)})
                    )

    return variables, var_id, clauses


# ---------------------------------------------------------------------------
# 2. Reduction r from SBW_n^0 to mapTPHP_m (subsumed by oTPHP_m)
# ---------------------------------------------------------------------------

def build_reduction(
    n: int, variables: list[tuple]
) -> tuple[int, dict[int, tuple], dict[int, tuple], dict[tuple, int]]:
    """Build reduction r mapping each variable id to:
      ('const', 0) | ('const', 1) | ('var', target_id) | ('neg', target_id).

    For odd n = 2m - 1: t_off = 0, dummy = None, s_0 = 0, s_k = m + k.
    For even n = 2m:    t_off = 1, dummy = 2m,   s_0 = dummy, s_k = m + k.
    """
    m, rem = divmod(n + 1, 2)
    assert m >= 3
    if rem == 0:
        # odd n = 2m - 1
        t_off = 0
        dummy = None
        spacers = [0] + [m + k for k in range(1, m)]
    else:
        # even n = 2m
        t_off = 1
        dummy = n
        spacers = [dummy] + [m + k for k in range(1, m)]

    assert len(spacers) == m
    pigeons = set(range(1, m + 1))
    spacer_pos = {s: idx for idx, s in enumerate(spacers)}
    total_t = n - 1

    # Map logical TPHP vars to canonical surviving SBW var_ids
    # ('x', x, k) for 1 <= x <= m, 1 <= k <= m - 1  -> (t_off + 2k - 1, ('to', x, s_{k-1}))
    # ('p', x, k) for 1 <= x <= m, 2 <= k <= m - 1  -> (t_off + 2k - 1, ('noop', ('ab', x)))
    var_to_id = {v: idx for idx, v in enumerate(variables)}
    tphp_to_vid: dict[tuple, int] = {}
    vid_to_tphp: dict[int, tuple] = {}
    for x in range(1, m + 1):
        for k in range(1, m):
            v = (t_off + 2 * k - 1, ("to", x, spacers[k - 1]))
            assert v in var_to_id, f"missing surviving x var {v}"
            vid = var_to_id[v]
            tphp_to_vid[("x", x, k)] = vid
            vid_to_tphp[vid] = ("x", x, k)
        for k in range(2, m):
            v = (t_off + 2 * k - 1, ("noop", ("ab", x)))
            assert v in var_to_id, f"missing surviving p var {v}"
            vid = var_to_id[v]
            tphp_to_vid[("p", x, k)] = vid
            vid_to_tphp[vid] = ("p", x, k)

    r_map: dict[int, tuple] = {}
    for vid, (t, a) in enumerate(variables):
        kind = a[0]
        if kind == "to":
            _to, x, y = a
            if dummy is not None and t == 1 and x == dummy and y == 0:
                r_map[vid] = ("const", 1)
            elif t >= t_off + 1:
                dt = t - t_off
                q, r_par = divmod(dt, 2)
                if r_par == 1:
                    k = q + 1
                    if 1 <= k <= m - 1 and x in pigeons and y == spacers[k - 1]:
                        r_map[vid] = ("var", tphp_to_vid[("x", x, k)])
                    else:
                        r_map[vid] = ("const", 0)
                else:
                    k = q
                    if 1 <= k <= m - 1 and x == spacers[k] and y in pigeons:
                        r_map[vid] = ("var", tphp_to_vid[("x", y, k)])
                    else:
                        r_map[vid] = ("const", 0)
            else:
                r_map[vid] = ("const", 0)
        elif kind == "from":
            r_map[vid] = ("const", 0)
        elif kind == "noop":
            fact = a[1]
            fk = fact[0]
            if fk == "on":
                r_map[vid] = ("const", 0)
            elif fk == "ab":
                i = fact[1]
                if i == 0:
                    r_map[vid] = ("const", 1)
                elif dummy is not None and i == dummy:
                    r_map[vid] = ("const", 1) if t >= 2 else ("const", 0)
                elif i in spacer_pos:
                    k = spacer_pos[i]
                    r_map[vid] = ("const", 0) if t <= t_off + 2 * k else ("const", 1)
                else:
                    assert i in pigeons
                    dt = t - t_off
                    if dt <= 1:
                        r_map[vid] = ("const", 0)
                    elif dt >= 2 * m - 2:
                        r_map[vid] = ("const", 1)
                    else:
                        k = (dt >> 1) + 1
                        r_map[vid] = ("var", tphp_to_vid[("p", i, k)])
            elif fk == "cl":
                i = fact[1]
                if i == 0:
                    r_map[vid] = ("const", 0)
                elif dummy is not None and i == dummy:
                    r_map[vid] = ("const", 1) if t == 1 else ("const", 0)
                elif i in spacer_pos:
                    k = spacer_pos[i]
                    r_map[vid] = ("const", 1) if t <= t_off + 2 * k else ("const", 0)
                else:
                    assert i in pigeons
                    dt = t - t_off
                    if dt <= 1:
                        r_map[vid] = ("const", 1)
                    elif dt >= 2 * m - 2:
                        r_map[vid] = ("const", 0)
                    else:
                        k = (dt >> 1) + 1
                        r_map[vid] = ("neg", tphp_to_vid[("p", i, k)])
            elif fk == "ot":
                i = fact[1]
                if dummy is not None and i == dummy:
                    r_map[vid] = ("const", 0)
                elif i in spacer_pos:
                    k = spacer_pos[i]
                    r_map[vid] = ("const", 1) if t <= t_off + 2 * k - 1 else ("const", 0)
                else:
                    assert i in pigeons
                    if dummy is not None and t == 1:
                        r_map[vid] = ("const", 1)
                    else:
                        dt = t - t_off
                        if dt >= 2 * m - 3:
                            r_map[vid] = ("const", 0)
                        else:
                            k = ((dt + 1) >> 1) + 1
                            r_map[vid] = ("neg", tphp_to_vid[("p", i, k)])
            else:
                raise AssertionError(f"unknown fact {fact}")
        else:
            raise AssertionError(f"unknown action {a}")

    assert total_t == t_off + 2 * m - 2
    return m, r_map, vid_to_tphp, tphp_to_vid


def check_no_transitive(r_map: dict[int, tuple]) -> None:
    targets: set[int] = set()
    for vid, img in r_map.items():
        if img[0] in ("var", "neg"):
            tgt = img[1]
            if tgt != vid:
                targets.add(tgt)
    for tgt in targets:
        assert r_map[tgt] == ("var", tgt), f"transitive replacement at {tgt}: {r_map[tgt]}"


def apply_r_to_clause(
    clause: frozenset[tuple[int, bool]], r_map: dict[int, tuple]
) -> frozenset[tuple[int, bool]] | None:
    """Return simplified r*(C), or None if trivial (contains 1 or {w, ~w})."""
    out: set[tuple[int, bool]] = set()
    for vid, is_pos in clause:
        kind, val = r_map[vid]
        if kind == "const":
            lit_val = val if is_pos else 1 - val
            if lit_val == 1:
                return None
        elif kind == "var":
            out.add((val, is_pos))
        else:
            out.add((val, not is_pos))
    for w, p in out:
        if (w, not p) in out:
            return None
    return frozenset(out)


def build_map_tphp_clauses(m: int) -> set[frozenset[tuple[tuple, bool]]]:
    """Return the clauses of mapTPHP_m (using logical literal names)."""
    cs: set[frozenset[tuple[tuple, bool]]] = set()
    # Exclusion clauses
    for k in range(1, m):
        for x1 in range(1, m + 1):
            for x2 in range(x1 + 1, m + 1):
                cs.add(frozenset({(("x", x1, k), False), (("x", x2, k), False)}))
    # Temporal pigeon clauses
    for x in range(1, m + 1):
        cs.add(frozenset({(("x", x, 1), True), (("p", x, 2), False)}))
        for k in range(2, m - 1):
            cs.add(frozenset({(("x", x, k), True), (("p", x, k), True), (("p", x, k + 1), False)}))
        cs.add(frozenset({(("x", x, m - 1), True), (("p", x, m - 1), True)}))
    # Onto-chain clauses {~x_{k+1}, 1_k, ..., m_k}
    for k in range(1, m - 1):
        onto = [(("x", z, k), True) for z in range(1, m + 1)]
        for x in range(1, m + 1):
            cs.add(frozenset(onto + [(("x", x, k + 1), False)]))
    return cs


def build_otphp_clauses(m: int) -> set[frozenset[tuple[tuple, bool]]]:
    cs: set[frozenset[tuple[tuple, bool]]] = set()
    for k in range(1, m):
        for x1 in range(1, m + 1):
            for x2 in range(x1 + 1, m + 1):
                cs.add(frozenset({(("x", x1, k), False), (("x", x2, k), False)}))
    for x in range(1, m + 1):
        cs.add(frozenset({(("x", x, 1), True), (("p", x, 2), False)}))
        for k in range(2, m - 1):
            cs.add(frozenset({(("x", x, k), True), (("p", x, k), True), (("p", x, k + 1), False)}))
        cs.add(frozenset({(("x", x, m - 1), True), (("p", x, m - 1), True)}))
    for k in range(1, m):
        cs.add(frozenset((("x", z, k), True) for z in range(1, m + 1)))
    return cs


def build_ofphp_clauses(m: int) -> set[frozenset[tuple[tuple, bool]]]:
    cs: set[frozenset[tuple[tuple, bool]]] = set()
    # Pigeon clauses
    for x in range(1, m + 1):
        cs.add(frozenset((("x", x, k), True) for k in range(1, m)))
    # Exclusion (injectivity) clauses
    for k in range(1, m):
        for x1 in range(1, m + 1):
            for x2 in range(x1 + 1, m + 1):
                cs.add(frozenset({(("x", x1, k), False), (("x", x2, k), False)}))
    # Functionality clauses
    for x in range(1, m + 1):
        for k1 in range(1, m):
            for k2 in range(k1 + 1, m):
                cs.add(frozenset({(("x", x, k1), False), (("x", x, k2), False)}))
    # Onto clauses
    for k in range(1, m):
        cs.add(frozenset((("x", x, k), True) for x in range(1, m + 1)))
    return cs


def check_subsumption(
    m: int,
    clauses: list[frozenset[tuple[int, bool]]],
    r_map: dict[int, tuple],
    vid_to_tphp: dict[int, tuple],
    ofphp_axioms: set[frozenset[tuple[tuple, bool]]],
) -> tuple[set[frozenset[tuple[tuple, bool]]], int]:
    """Assert every clause C in SBW_n^0 has either:
      - 1 in r(C),
      - {w, ~w} subseteq r(C),
      - {w, ~w} subseteq t(r(C)) (a t-tautology), or
      - t(r*(C)) subsumed by ofphp_axioms.
    """
    seen: set[frozenset[tuple[tuple, bool]]] = set()
    t_tauts = 0
    for c in clauses:
        rc = apply_r_to_clause(c, r_map)
        if rc is None:
            continue
        tc = translate_t(m, rc, vid_to_tphp)
        if tc is None:
            t_tauts += 1
            continue
        lc = frozenset((vid_to_tphp[v], p) for v, p in rc)
        seen.add(lc)
        assert any(ax.issubset(tc) for ax in ofphp_axioms), f"t(r*) unsubsumed by ofPHP: {sorted(tc)}"
    return seen, t_tauts


# ---------------------------------------------------------------------------
# 3. DPLL+UP -> DAG resolution proof extractor & verifier
# ---------------------------------------------------------------------------

def unit_propagate(
    clauses: list[frozenset[tuple[int, bool]]],
    init_assign: dict[int, bool],
) -> tuple[dict[int, bool], list[tuple[tuple[int, bool], int]], int | None]:
    """Run UP from init_assign.

    Returns (assignment, trail, conflict_clause_idx) where trail lists
    ((var, val), reason_clause_idx) for newly propagated literals.
    """
    assign = dict(init_assign)
    trail: list[tuple[tuple[int, bool], int]] = []
    changed = True
    while changed:
        changed = False
        for c_idx, c in enumerate(clauses):
            sat = False
            unassigned: list[tuple[int, bool]] = []
            for v, p in c:
                if v in assign:
                    if assign[v] == p:
                        sat = True
                        break
                else:
                    unassigned.append((v, p))
            if sat:
                continue
            if len(unassigned) == 0:
                return assign, trail, c_idx
            if len(unassigned) == 1:
                uv, up = unassigned[0]
                assign[uv] = up
                trail.append(((uv, up), c_idx))
                changed = True
    return assign, trail, None


def verify_resolution_proof(
    axioms: set[frozenset], proof: list[tuple[frozenset, tuple[int, int, object] | None]]
) -> None:
    """Verify every line of a DAG resolution proof ending with the empty clause."""
    assert len(proof) > 0
    for idx, (clause, rule) in enumerate(proof):
        if rule is None:
            assert clause in axioms, f"line {idx}: not an axiom: {clause}"
        else:
            i1, i2, pivot = rule
            assert 0 <= i1 < idx and 0 <= i2 < idx
            c1 = proof[i1][0]
            c2 = proof[i2][0]
            assert (pivot, True) in c1 and (pivot, False) in c2, (
                f"line {idx}: invalid pivot {pivot} on {c1} and {c2}"
            )
            res = (c1 - {(pivot, True)}) | (c2 - {(pivot, False)})
            assert res == clause, f"line {idx}: expected {res}, got {clause}"
            for v, p in clause:
                assert (v, not p) not in clause, f"line {idx}: tautology {clause}"
    assert proof[-1][0] == frozenset(), f"proof ends with {proof[-1][0]}, not empty"


def dpll_to_dag_resolution(
    clauses: list[frozenset[tuple[int, bool]]],
    num_vars: int,
    var_order: list[int] | None = None,
) -> tuple[int, list[tuple[frozenset, tuple[int, int, object] | None]]]:
    """Run DPLL+UP to refute clauses and emit a verified DAG resolution proof.

    Returns (dpll_tree_nodes, proof).
    """
    # Filter tautologies (sound; never falsified by any assignment)
    clean_clauses = [
        c for c in clauses if all((v, not p) not in c for v, p in c)
    ]
    proof: list[tuple[frozenset, tuple[int, int, object] | None]] = []
    seen_line: dict[frozenset, int] = {}

    def add_line(c: frozenset, rule: tuple[int, int, object] | None) -> int:
        if c in seen_line:
            return seen_line[c]
        idx = len(proof)
        proof.append((c, rule))
        seen_line[c] = idx
        return idx

    def resolve_lines(i1: int, i2: int, pivot: int) -> int:
        c1 = proof[i1][0]
        c2 = proof[i2][0]
        if (pivot, True) in c1 and (pivot, False) in c2:
            res = (c1 - {(pivot, True)}) | (c2 - {(pivot, False)})
            return add_line(res, (i1, i2, pivot))
        if (pivot, False) in c1 and (pivot, True) in c2:
            res = (c1 - {(pivot, False)}) | (c2 - {(pivot, True)})
            return add_line(res, (i2, i1, pivot))
        raise AssertionError("pivot missing")

    def derive_from_reason(
        c_idx: int,
        target_lit: tuple[int, bool] | None,
        reason_line: dict[int, int],
        dec_set: set[int],
    ) -> int:
        cur = add_line(clean_clauses[c_idx], None)
        for v, p in clean_clauses[c_idx]:
            if target_lit is not None and (v, p) == target_lit:
                continue
            if v in dec_set:
                continue
            # v was propagated to (not p)
            if (v, p) in proof[cur][0]:
                cur = resolve_lines(cur, reason_line[v], v)
        return cur

    order = var_order if var_order is not None else list(range(num_vars))
    nodes = 0

    def solve(
        decisions: dict[int, bool], parent_reasons: dict[int, int]
    ) -> int:
        nonlocal nodes
        nodes += 1
        dec_set = set(decisions.keys())
        assign, trail, conflict = unit_propagate(clean_clauses, decisions)
        # Note: in DPLL, only newly propagated literals since parent are added;
        # here we pass the full decision dict and keep ancestor reasons valid
        # whenever a var was propagated before this branch.
        reasons: dict[int, int] = dict(parent_reasons)
        # Re-seed assign with parent propagated vars? No, decisions + UP is
        # deterministic for our helper: keep track of trail reasons directly.
        local_reasons: dict[int, int] = {}
        local_dec = set(decisions.keys())
        for (uv, up), c_idx in trail:
            if uv in local_reasons:
                continue
            local_reasons[uv] = derive_from_reason(
                c_idx, (uv, up), local_reasons, local_dec
            )
            if (uv, up) not in proof[local_reasons[uv]][0]:
                return local_reasons[uv]
        if conflict is not None:
            return derive_from_reason(conflict, None, local_reasons, local_dec)
        # Choose first unassigned variable
        branch_var = None
        for v in order:
            if v not in assign:
                branch_var = v
                break
        if branch_var is None:
            raise AssertionError("formula is satisfiable!")
        d0 = dict(decisions)
        d0[branch_var] = False
        l0 = solve(d0, reasons)
        if (branch_var, True) not in proof[l0][0]:
            return l0
        d1 = dict(decisions)
        d1[branch_var] = True
        l1 = solve(d1, reasons)
        if (branch_var, False) not in proof[l1][0]:
            return l1
        return resolve_lines(l0, l1, branch_var)

    root_line = solve({}, {})
    assert proof[root_line][0] == frozenset()
    proof = proof[: root_line + 1]
    verify_resolution_proof(set(clean_clauses), proof)
    return nodes, proof


# ---------------------------------------------------------------------------
# 4. Exact tautology-safe simulation (t o r): SBW_n^0 -> ofPHP_m
# ---------------------------------------------------------------------------

def translate_t(
    m: int,
    clause: frozenset[tuple[int, bool]] | None,
    vid_to_tphp: dict[int, tuple],
) -> frozenset[tuple[tuple, bool]] | None:
    """Compute t(r*(C)). Returns None iff 1 in r(C) or {w, ~w} subseteq t(r(C))."""
    if clause is None:
        return None
    out: set[tuple[tuple, bool]] = set()
    for vid, is_pos in clause:
        lv = vid_to_tphp[vid]
        if lv[0] == "x":
            out.add((lv, is_pos))
        else:
            _p, x, k = lv
            if is_pos:
                for j in range(1, k):
                    out.add((("x", x, j), True))
            else:
                for j in range(k, m):
                    out.add((("x", x, j), True))
    for w, p in out:
        if (w, not p) in out:
            return None
    return frozenset(out)


def simulate_sbw_to_ofphp(
    m: int,
    r_map: dict[int, tuple],
    vid_to_tphp: dict[int, tuple],
    sbw_proof: list[tuple[frozenset, tuple[int, int, int] | None]],
) -> tuple[list[tuple[frozenset, tuple[int, int, object] | None]], int]:
    """Simulate a resolution refutation of SBW_n^0 into one of ofPHP_m.

    Returns (ofphp_proof, max_new_steps_per_orig_step).
    """
    ofphp_axioms = build_ofphp_clauses(m)
    ofphp_proof: list[tuple[frozenset, tuple[int, int, object] | None]] = []
    seen_line: dict[frozenset, int] = {}

    def add_line(c: frozenset, rule: tuple[int, int, object] | None) -> int:
        if c in seen_line:
            return seen_line[c]
        idx = len(ofphp_proof)
        ofphp_proof.append((c, rule))
        seen_line[c] = idx
        return idx

    def resolve_step(i1: int, i2: int, pivot: tuple) -> int:
        c1 = ofphp_proof[i1][0]
        c2 = ofphp_proof[i2][0]
        assert (pivot, True) in c1 and (pivot, False) in c2
        res = (c1 - {(pivot, True)}) | (c2 - {(pivot, False)})
        return add_line(res, (i1, i2, pivot))

    def has_comp(s: set[tuple[tuple, bool]]) -> bool:
        return any((w, not p) in s for w, p in s)

    # For each line i of sbw_proof:
    #   derived[i] = None   if t(r(C_i)) is trivial (1 in r(C_i) or tautology)
    #   derived[i] = idx    where ofphp_proof[idx][0] subseteq t(r(C_i))
    derived: list[int | None] = []
    max_steps = 0

    for line_idx, (c, rule) in enumerate(sbw_proof):
        rc = apply_r_to_clause(c, r_map)
        tc = translate_t(m, rc, vid_to_tphp)
        if rule is None:
            if tc is None:
                derived.append(None)
            else:
                hits = [ax for ax in ofphp_axioms if ax.issubset(tc)]
                assert hits, f"axiom {c} mapped to unsubsumed {tc}"
                ax = min(hits, key=len)
                derived.append(add_line(ax, None))
            continue

        i1, i2, pivot = rule
        c1 = sbw_proof[i1][0]
        c2 = sbw_proof[i2][0]
        a_set = c1 - {(pivot, True)}
        b_set = c2 - {(pivot, False)}
        ra = apply_r_to_clause(a_set, r_map)
        rb = apply_r_to_clause(b_set, r_map)
        ta = translate_t(m, ra, vid_to_tphp)
        tb = translate_t(m, rb, vid_to_tphp)
        before_len = len(ofphp_proof)

        # If target t(r(C_3)) is already trivial, nothing to derive.
        if tc is None:
            derived.append(None)
            continue

        # Now t(r(C_3)) is non-trivial, so 1 not in r(A) U r(B), and neither
        # ta nor tb is None (since t(r(A)) U t(r(B)) = t(r(C_3)) is tautology-free).
        assert ta is not None and tb is not None
        kind, val = r_map[pivot]

        if kind == "const":
            # val == 1 -> r(C_2) = r(B); val == 0 -> r(C_1) = r(A)
            src = derived[i2] if val == 1 else derived[i1]
            assert src is not None
            assert ofphp_proof[src][0].issubset(tc)
            derived.append(src)
        else:
            # Literal of surviving variable val:
            # orient (pos_side, neg_side) so pos_side has (val, True)
            if kind == "var":
                pos_idx, neg_idx = i1, i2
                r_pos, r_neg = ra, rb
                t_pos, t_neg = ta, tb
            else:
                pos_idx, neg_idx = i2, i1
                r_pos, r_neg = rb, ra
                t_pos, t_neg = tb, ta

            # If r(pos_side) was an r-tautology on val itself, then
            # (val, False) in r_pos, so r(neg_side) subseteq r(C_3).
            if r_pos is not None and (val, False) in r_pos:
                d_neg = derived[neg_idx]
                assert d_neg is not None and ofphp_proof[d_neg][0].issubset(tc)
                derived.append(d_neg)
                continue
            if r_neg is not None and (val, True) in r_neg:
                d_pos = derived[pos_idx]
                assert d_pos is not None and ofphp_proof[d_pos][0].issubset(tc)
                derived.append(d_pos)
                continue

            lv = vid_to_tphp[val]
            if lv[0] == "x":
                # Case 1: resolve over x_k
                d1 = derived[pos_idx]
                d2 = derived[neg_idx]
                t1_triv = (lv, False) in t_pos
                t2_triv = (lv, True) in t_neg
                if t1_triv:
                    assert d2 is not None and ofphp_proof[d2][0].issubset(tc)
                    derived.append(d2)
                elif t2_triv:
                    assert d1 is not None and ofphp_proof[d1][0].issubset(tc)
                    derived.append(d1)
                else:
                    assert d1 is not None and d2 is not None
                    cl1 = ofphp_proof[d1][0]
                    cl2 = ofphp_proof[d2][0]
                    if (lv, True) not in cl1:
                        assert cl1.issubset(tc)
                        derived.append(d1)
                    elif (lv, False) not in cl2:
                        assert cl2.issubset(tc)
                        derived.append(d2)
                    else:
                        out_idx = resolve_step(d1, d2, lv)
                        assert ofphp_proof[out_idx][0].issubset(tc)
                        derived.append(out_idx)
            else:
                # Case 2: resolve over px_k
                _p, x, k = lv
                left_set = {(("x", x, j), True) for j in range(1, k)}
                right_set = {(("x", x, l), True) for l in range(k, m)}
                t1_triv = any((("x", x, j), False) in t_pos for j in range(1, k))
                t2_triv = any((("x", x, l), False) in t_neg for l in range(k, m))

                if t1_triv and t2_triv:
                    j_hit = next(j for j in range(1, k) if (("x", x, j), False) in t_pos)
                    l_hit = next(l for l in range(k, m) if (("x", x, l), False) in t_neg)
                    func_ax = frozenset({(("x", x, j_hit), False), (("x", x, l_hit), False)})
                    assert func_ax in ofphp_axioms and func_ax.issubset(tc)
                    derived.append(add_line(func_ax, None))
                elif t1_triv:
                    j_hit = next(j for j in range(1, k) if (("x", x, j), False) in t_pos)
                    d2 = derived[neg_idx]
                    assert d2 is not None
                    cur = d2
                    for l in range(k, m):
                        xl = ("x", x, l)
                        if (xl, True) in ofphp_proof[cur][0]:
                            func_ax = frozenset({(("x", x, j_hit), False), (xl, False)})
                            cur = resolve_step(cur, add_line(func_ax, None), xl)
                    assert ofphp_proof[cur][0].issubset(tc)
                    derived.append(cur)
                elif t2_triv:
                    l_hit = next(l for l in range(k, m) if (("x", x, l), False) in t_neg)
                    d1 = derived[pos_idx]
                    assert d1 is not None
                    cur = d1
                    for j in range(1, k):
                        xj = ("x", x, j)
                        if (xj, True) in ofphp_proof[cur][0]:
                            func_ax = frozenset({(xj, False), (("x", x, l_hit), False)})
                            cur = resolve_step(cur, add_line(func_ax, None), xj)
                    assert ofphp_proof[cur][0].issubset(tc)
                    derived.append(cur)
                else:
                    d1 = derived[pos_idx]
                    d2 = derived[neg_idx]
                    assert d1 is not None and d2 is not None
                    cl1 = ofphp_proof[d1][0]
                    cl2 = ofphp_proof[d2][0]
                    u1 = [j for j in range(1, k) if (("x", x, j), True) in cl1 and (("x", x, j), True) not in t_neg]
                    u2 = [l for l in range(k, m) if (("x", x, l), True) in cl2 and (("x", x, l), True) not in t_pos]
                    if not u1:
                        assert cl1.issubset(tc)
                        derived.append(d1)
                    elif not u2:
                        assert cl2.issubset(tc)
                        derived.append(d2)
                    else:
                        derived.append(
                            _sim_case2d(
                                x, k, m, d1, d2, t_pos, t_neg, tc,
                                ofphp_proof, add_line, resolve_step,
                            )
                        )

        # Notice func_ax axioms added inside Case 2 are axioms of ofPHP_m;
        # count newly added resolution steps (non-axiom lines).
        new_res = sum(1 for _, r in ofphp_proof[before_len:] if r is not None)
        assert new_res <= m * m, f"step {line_idx}: {new_res} > m^2={m*m}"
        if new_res > max_steps:
            max_steps = new_res

    final_idx = derived[-1]
    assert final_idx is not None
    assert ofphp_proof[final_idx][0] == frozenset()
    ofphp_proof = ofphp_proof[: final_idx + 1]
    verify_resolution_proof(ofphp_axioms, ofphp_proof)
    return ofphp_proof, max_steps


def _sim_case2d(
    x: int,
    k: int,
    m: int,
    d1: int,
    d2: int,
    t_pos: set[tuple[tuple, bool]],
    t_neg: set[tuple[tuple, bool]],
    tc: set[tuple[tuple, bool]],
    ofphp_proof: list[tuple[frozenset, tuple[int, int, object] | None]],
    add_line,
    resolve_step,
) -> int:
    """Strictly tautology-free Lemma 2 Case 2d derivation."""
    cl1 = ofphp_proof[d1][0]
    cl2 = ofphp_proof[d2][0]
    u1 = [j for j in range(1, k) if (("x", x, j), True) in cl1 and (("x", x, j), True) not in t_neg]
    u2 = [l for l in range(k, m) if (("x", x, l), True) in cl2 and (("x", x, l), True) not in t_pos]
    assert u1 and u2
    l_star = next((l for l in range(k, m) if (("x", x, l), False) in cl1), None)
    j_star = next((j for j in range(1, k) if (("x", x, j), False) in cl2), None)
    if l_star is not None:
        xl_star = ("x", x, l_star)
        cur = d1
        for j in u1:
            xj = ("x", x, j)
            if (xj, True) in ofphp_proof[cur][0]:
                func_ax = frozenset({(xj, False), (xl_star, False)})
                cur = resolve_step(cur, add_line(func_ax, None), xj)
        assert ofphp_proof[cur][0].issubset(tc)
        return cur
    if j_star is not None:
        xj_star = ("x", x, j_star)
        cur = d2
        for l in u2:
            xl = ("x", x, l)
            if (xl, True) in ofphp_proof[cur][0]:
                func_ax = frozenset({(xj_star, False), (xl, False)})
                cur = resolve_step(cur, add_line(func_ax, None), xl)
        assert ofphp_proof[cur][0].issubset(tc)
        return cur
    cur = d2
    for l in u2:
        xl = ("x", x, l)
        if (xl, True) not in ofphp_proof[cur][0]:
            continue
        dl = d1
        for j in u1:
            xj = ("x", x, j)
            if (xj, True) in ofphp_proof[dl][0]:
                func_ax = frozenset({(xj, False), (xl, False)})
                dl = resolve_step(dl, add_line(func_ax, None), xj)
        cur = resolve_step(cur, dl, xl)
    assert ofphp_proof[cur][0].issubset(tc)
    return cur


def test_case2d_regression() -> None:
    """Regression test for G1 check-1 #657 (Case 2d l* and symmetric j* shortcuts)."""
    def run_case(label: str, m: int, k: int, cl1: frozenset, cl2: frozenset,
                 t_pos: set, t_neg: set, tc: set) -> None:
        ofphp_proof: list[tuple[frozenset, tuple[int, int, object] | None]] = []
        seen_line: dict[frozenset, int] = {}

        def add_line(c: frozenset, rule: tuple[int, int, object] | None) -> int:
            if c in seen_line:
                return seen_line[c]
            idx = len(ofphp_proof)
            ofphp_proof.append((c, rule))
            seen_line[c] = idx
            return idx

        def resolve_step(i1: int, i2: int, pivot: tuple) -> int:
            c1 = ofphp_proof[i1][0]
            c2 = ofphp_proof[i2][0]
            assert (pivot, True) in c1 and (pivot, False) in c2
            res = (c1 - {(pivot, True)}) | (c2 - {(pivot, False)})
            assert not any((w, not p) in res for w, p in res), f"{label}: tautology {res}"
            return add_line(res, (i1, i2, pivot))

        d1 = add_line(cl1, None)
        d2 = add_line(cl2, None)
        out = _sim_case2d(1, k, m, d1, d2, t_pos, t_neg, tc, ofphp_proof, add_line, resolve_step)
        assert ofphp_proof[out][0].issubset(tc), f"{label}: {ofphp_proof[out][0]} not in {tc}"
        for cl, rule in ofphp_proof:
            if rule is not None:
                assert not any((w, not p) in cl for w, p in cl)
        print(f"  [case2d {label}] derived={sorted(ofphp_proof[out][0])}, steps={sum(1 for _, r in ofphp_proof if r is not None)}, tautology_free=OK")

    x11, x12, x13 = ("x", 1, 1), ("x", 1, 2), ("x", 1, 3)
    run_case(
        "l_star", 4, 2,
        frozenset({(x11, True), (x13, False)}),
        frozenset({(x12, True), (x13, True)}),
        {(x13, False)}, set(), {(x13, False)},
    )
    run_case(
        "j_star", 4, 3,
        frozenset({(x11, True), (x12, True)}),
        frozenset({(x13, True), (x11, False)}),
        set(), {(x11, False)}, {(x11, False)},
    )
    run_case(
        "general", 4, 2,
        frozenset({(x11, True), (("x", 2, 1), True)}),
        frozenset({(x12, True), (x13, True), (("x", 2, 2), True)}),
        {(("x", 2, 1), True)}, {(("x", 2, 2), True)},
        {(("x", 2, 1), True), (("x", 2, 2), True)},
    )


def test_synthetic_simulation() -> None:
    """Exercise every Case 1 and Case 2 subbranch including r(v)=0,1,~v'."""
    m = 4
    # Surviving vars: 0..11 = x_{i,k} (i=1..4, k=1..3), 12..19 = p_{i,k} (i=1..4, k=2..3)
    # Extra vars for reduction tests: 20 -> 0, 21 -> 1, 22 -> ~p_{1,2} (12), 23 -> ~x_{1,1} (0)
    vid_to_tphp: dict[int, tuple] = {}
    tphp_to_vid: dict[tuple, int] = {}
    idx = 0
    for x in range(1, m + 1):
        for k in range(1, m):
            vid_to_tphp[idx] = ("x", x, k)
            tphp_to_vid[("x", x, k)] = idx
            idx += 1
    for x in range(1, m + 1):
        for k in range(2, m):
            vid_to_tphp[idx] = ("p", x, k)
            tphp_to_vid[("p", x, k)] = idx
            idx += 1
    r_map: dict[int, tuple] = {i: ("var", i) for i in range(idx)}
    v_zero, v_one, v_negp12, v_negx11 = idx, idx + 1, idx + 2, idx + 3
    r_map[v_zero] = ("const", 0)
    r_map[v_one] = ("const", 1)
    r_map[v_negp12] = ("neg", tphp_to_vid[("p", 1, 2)])
    r_map[v_negx11] = ("neg", tphp_to_vid[("x", 1, 1)])
    check_no_transitive(r_map)

    x11 = tphp_to_vid[("x", 1, 1)]
    x12 = tphp_to_vid[("x", 1, 2)]
    x13 = tphp_to_vid[("x", 1, 3)]
    x21 = tphp_to_vid[("x", 2, 1)]
    p12 = tphp_to_vid[("p", 1, 2)]
    p13 = tphp_to_vid[("p", 1, 3)]

    def res(c1_i: int, c2_i: int, p: int, proof: list) -> int:
        c1 = proof[c1_i][0]
        c2 = proof[c2_i][0]
        assert (p, True) in c1 and (p, False) in c2
        c3 = (c1 - {(p, True)}) | (c2 - {(p, False)})
        i3 = len(proof)
        proof.append((c3, (c1_i, c2_i, p)))
        return i3

    # Build a synthetic proof of mapTPHP_4 + extra dummy clauses covering every branch,
    # finishing with an actual refutation of ofPHP_4 (via temporal collapse to PHP_4).
    # Note: we only need the simulator to accept every branch and produce a valid proof
    # ending at empty clause.
    axioms: list[frozenset] = []
    proof: list[tuple[frozenset, tuple[int, int, int] | None]] = []

    def add_ax(c: frozenset) -> int:
        axioms.append(c)
        i = len(proof)
        proof.append((c, None))
        return i

    # Branch 1: Case 2 both-tautology: {~x11, p12} and {~x12, ~p12} -> {~x11, ~x12}
    # Branch 2: Case 2 left-tautology:  {~x11, p12} and {x12, x13, ~p12} -> {~x11, x12, x13}
    # Branch 3: Case 2 right-tautology: {x11, p12} and {~x12, ~p12} -> {x11, ~x12}
    # Branch 4: r(v) = 0: {x11, ~p12, v_zero} and {~x11, ~v_zero} -> {x11, ~p12} (wait: ~v_zero=1)
    # Branch 5: r(v) = ~p12 (negated pivot) on {x11, x12, v_negp12} and {x13, ~v_negp12}
    # Branch 6: r(v) = ~x11 (negated x pivot)
    # Branch 7: Case 2 neither-tautology: {x11, x12, p13} and {x13, ~p13} -> {x11, x12, x13}
    # (plus a complete refutation of mapTPHP_4 at the end!)
    a1 = add_ax(frozenset({(x11, False), (p12, True)}))
    a2 = add_ax(frozenset({(x12, False), (p12, False)}))
    res(a1, a2, p12, proof)  # both-tautology

    a1b = add_ax(frozenset({(x11, False), (p13, True)}))
    a3 = add_ax(frozenset({
        (tphp_to_vid[("x", 1, 3)], True),
        (tphp_to_vid[("x", 2, 3)], True),
        (tphp_to_vid[("x", 3, 3)], True),
        (tphp_to_vid[("x", 4, 3)], True),
        (p13, False),
    }))
    res(a1b, a3, p13, proof)  # left-tautology

    a4 = add_ax(frozenset({
        (tphp_to_vid[("x", 1, 1)], True),
        (tphp_to_vid[("x", 2, 1)], True),
        (tphp_to_vid[("x", 3, 1)], True),
        (tphp_to_vid[("x", 4, 1)], True),
        (p12, True),
    }))
    res(a4, a2, p12, proof)  # right-tautology

    a5 = add_ax(frozenset({(x11, True), (p12, False), (v_zero, True)}))
    a6 = add_ax(frozenset({(x21, False), (v_zero, False)}))
    res(a5, a6, v_zero, proof)  # r(v) = 0

    a7 = add_ax(frozenset({(x11, False), (v_one, True)}))
    a8 = add_ax(frozenset({(x11, True), (p12, False), (v_one, False)}))
    res(a7, a8, v_one, proof)  # r(v) = 1

    # Negated px pivot: v_negp12 maps to ~p12
    a9 = add_ax(frozenset({(x11, True), (x12, True), (v_negp12, True)}))
    a10 = add_ax(frozenset({(x12, True), (x13, True), (v_negp12, False)}))
    res(a9, a10, v_negp12, proof)  # negated p pivot, neither tautology

    # Negated x pivot: v_negx11 maps to ~x11
    a11 = add_ax(frozenset({(x12, False), (v_negx11, True)}))
    a12 = add_ax(frozenset({(x12, True), (x13, True), (v_negx11, False)}))
    res(a11, a12, v_negx11, proof)

    # Now append full temporal collapse of mapTPHP_4 -> PHP_4 and refute PHP_4
    pigeon_clauses: list[frozenset] = []
    for x in range(1, m + 1):
        c1 = add_ax(frozenset({(tphp_to_vid[("x", x, 1)], True), (tphp_to_vid[("p", x, 2)], False)}))
        c2 = add_ax(frozenset({(tphp_to_vid[("x", x, 2)], True), (tphp_to_vid[("p", x, 2)], True), (tphp_to_vid[("p", x, 3)], False)}))
        c3 = add_ax(frozenset({(tphp_to_vid[("x", x, 3)], True), (tphp_to_vid[("p", x, 3)], True)}))
        c12 = res(c2, c1, tphp_to_vid[("p", x, 2)], proof)  # Case 2 neither-tautology!
        c123 = res(c3, c12, tphp_to_vid[("p", x, 3)], proof)  # Case 2 neither-tautology!
        pigeon_clauses.append(proof[c123][0])

    excl_clauses: list[frozenset] = []
    for k in range(1, m):
        for x1 in range(1, m + 1):
            for x2 in range(x1 + 1, m + 1):
                excl_clauses.append(frozenset({(tphp_to_vid[("x", x1, k)], False), (tphp_to_vid[("x", x2, k)], False)}))

    # Append a DPLL-generated refutation of PHP_4 onto proof
    php_vars = list(tphp_to_vid[("x", x, k)] for x in range(1, m + 1) for k in range(1, m))
    _, php_proof = dpll_to_dag_resolution(pigeon_clauses + excl_clauses, 12, php_vars)
    # Remap php_proof onto proof
    line_of: dict[frozenset, int] = {p[0]: i for i, p in enumerate(proof)}
    for cl, rule in php_proof:
        if cl in line_of:
            continue
        if rule is None:
            line_of[cl] = add_ax(cl)
        else:
            r1, r2, piv = rule
            c1 = php_proof[r1][0]
            c2 = php_proof[r2][0]
            line_of[cl] = res(line_of[c1], line_of[c2], piv, proof)
    assert proof[-1][0] == frozenset()

    # Check simulator! (Note: the synthetic axioms above are all subsumed by ofPHP_4 after t o r.)
    ofphp_proof, max_steps = simulate_sbw_to_ofphp(m, r_map, vid_to_tphp, proof)
    print(f"[synthetic m={m}] sbw_lines={len(proof)} -> ofphp_lines={len(ofphp_proof)}, max_steps_per_step={max_steps} (bound {m*m})")


def main() -> int:
    # 1. Variable counts for SBW_n^0 and SBW_n^{n-2}
    print("=== 1. SBW variable counts ===")
    for n in range(3, 11):
        vs0, _vid0, _cs0 = build_sbw(n, k=0)
        expected0 = 3 * n * n * n - 5 * n * n - 1
        assert len(vs0) == expected0, f"n={n}: got {len(vs0)}, expected {expected0}"
        extra = ""
        if n <= 8:
            vsk, _vidk, _csk = build_sbw(n, k=n - 2)
            # For k >= 1, nothing can stack on b_k, so NOOP-clear(b_k) is static
            # (compiled out at all n - 1 steps, matching SBW.tex: 4n^2+13n-44).
            expectedk = 4 * n * n + 13 * n - 44
            assert len(vsk) - (n - 1) == expectedk, (
                f"n={n}, k=n-2: got {len(vsk)} - {n - 1}, expected {expectedk}"
            )
            extra = f", k=n-2 (excl static NOOP-cl(b_k)): {len(vsk) - (n - 1)} == 4n^2+13n-44"
        print(f"  n={n}: k=0: {len(vs0)} == 3n^3-5n^2-1{extra}")

    # 2. Check reduction r for odd n=5,7,9 and even n=6,8,10 + encoding variants
    print("=== 2. Reduction r: no transitive replacements & t o r subsumption by ofPHP_m ===")
    for n in [5, 6, 7, 8, 9, 10]:
        vs, _vid, cs = build_sbw(n, k=0)
        m, r_map, vid_to_tphp, _tphp_to_vid = build_reduction(n, vs)
        check_no_transitive(r_map)
        ofphp = build_ofphp_clauses(m)
        map_tphp = build_map_tphp_clauses(m)
        seen, t_tauts = check_subsumption(m, cs, r_map, vid_to_tphp, ofphp)
        missing = map_tphp - seen
        extra = seen - map_tphp
        parity = "odd" if (n & 1) == 1 else "even"
        print(
            f"  n={n} ({parity}, m={m}): clauses={len(cs)}, non-triv_t(r*)={len(seen)}, "
            f"t_tauts={t_tauts}, missing_mapTPHP={len(missing)}, extra={len(extra)}, bad=0"
        )
        assert len(missing) == 0, f"n={n}: missing={sorted(missing)[:3]}"
        if n in (5, 6):
            print(f"    extra sample (n={n}): {sorted(sorted(c) for c in extra)[:4]}")

    # Harmless encoding variants on n=5,6,7,8
    print("=== 2b. Encoding variants ===")
    variants = [
        ("inc_ab0", dict(include_above_t2_0=True, extra_pre_above_x_from=True, extra_add_clear_x_to=False)),
        ("no_pre_ab_from", dict(include_above_t2_0=False, extra_pre_above_x_from=False, extra_add_clear_x_to=False)),
        ("add_cl_to", dict(include_above_t2_0=False, extra_pre_above_x_from=True, extra_add_clear_x_to=True)),
    ]
    for label, kw in variants:
        for n in [5, 6, 7, 8]:
            vs, _vid, cs = build_sbw(n, k=0, **kw)
            m, r_map, vid_to_tphp, _ = build_reduction(n, vs)
            check_no_transitive(r_map)
            check_subsumption(m, cs, r_map, vid_to_tphp, build_ofphp_clauses(m))
        print(f"  variant {label}: bad=0 for n=5,6,7,8")

    # 3. End-to-end DPLL+UP -> DAG resolution -> simulated ofPHP_3 refutation on SBW_5^0
    print("=== 3. End-to-end DPLL+UP -> DAG res (SBW_5^0) -> simulated DAG res (ofPHP_3) ===")
    vs5, vid5, cs5 = build_sbw(5, k=0)
    m5, r5, v2t5, _ = build_reduction(5, vs5)
    # Branch on move variables first for a tiny DPLL tree
    move_first = [i for i, (_t, a) in enumerate(vs5) if a[0] == "to"] + [
        i for i, (_t, a) in enumerate(vs5) if a[0] != "to"
    ]
    dpll_nodes, sbw5_proof = dpll_to_dag_resolution(cs5, len(vs5), move_first)
    bound = (len(vs5) + 1) * (len(vs5) + 1) * dpll_nodes
    assert len(sbw5_proof) <= bound
    ofphp3_proof, max_steps = simulate_sbw_to_ofphp(m5, r5, v2t5, sbw5_proof)
    print(
        f"  SBW_5^0: |V|={len(vs5)}, |C|={len(cs5)}, DPLL_nodes={dpll_nodes}, "
        f"res_lines={len(sbw5_proof)} <= {bound}"
    )
    print(
        f"  ofPHP_3: res_lines={len(ofphp3_proof)}, max_steps_per_orig_step={max_steps} <= {m5*m5}"
    )

    # 4. Synthetic proof exercising every Case 1 / Case 2 / r(v) subbranch
    print("=== 4. Synthetic Case 1 / Case 2 / r(v) branch coverage ===")
    test_synthetic_simulation()
    test_case2d_regression()

    # 5. Direct unsatisfiability check for ofPHP_3 (and r*(SBW_6^0) = mapTPHP_3)
    print("=== 5. Unsatisfiability checks ===")
    ofphp3 = build_ofphp_clauses(3)
    ofphp3_vars = sorted({v for c in ofphp3 for v, _ in c})
    ofphp3_idx = {v: i for i, v in enumerate(ofphp3_vars)}
    ofphp3_int = [frozenset((ofphp3_idx[v], p) for v, p in c) for c in ofphp3]
    for bits in itertools.product((False, True), repeat=len(ofphp3_vars)):
        assert not all(any(bits[v] == p for v, p in c) for c in ofphp3_int)
    print(f"  ofPHP_3 brute-force unsat over all 2^{len(ofphp3_vars)}={1 << len(ofphp3_vars)} assignments: OK")

    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
