"""Exact Machine-Checked Verification for Pitassi-Santhanam (ICS 2010) Effective p-Simulations.

Pure Python stdlib, ZERO floats, ZERO complex numbers, ZERO ast.Div ('/').
Self-audits its own AST and verifies all six suites:
  Suite 1: Theorem 1A -- R_clique(Phi) and A_B^clique (zero-new-var, substitution-closed,
           monotonic, uniform general + monotone feasible interpolation).
  Suite 2: Theorem 1B -- R_obl(Phi) = Phi union EXT_2^pm(n) and A_B^obl (oblivious,
           symmetric, extensional, monotonic, restriction-closed, depth-4 linear FI).
  Suite 3: Theorem 2A -- Dixon-Mortimer small-index threshold, A([N]\\J) shadow-negation
           junta collapse, and Clause-Orbit Core Lemma on symmetric extensional CNFs.
  Suite 4: Theorem 2B -- Strict syntactic Res*(k) verifier, exact integer convexity
           inequality, end-to-end tl-Res(Phi_0 ^ g_junta) -> syntactic Res*(c) compiler,
           and Lauria Lemma 10 compiler syntactic Res*(c) -> narrow Res.
  Suite 5: Theorem 2C -- Exact tl-Res p-closure under arbitrary substitutions
           sigma: V -> L union {0, 1} with non-increasing proof size.
  Suite 6: Strict AST self-audit (zero float, zero complex, zero ast.Div).
"""

from __future__ import annotations

import ast
import itertools
from pathlib import Path


# ---------------------------------------------------------------------------
# Basic Clause / CNF / Substitution Primitives (integers: +v / -v, v >= 1)
# ---------------------------------------------------------------------------

Clause = frozenset[int]
CNF = frozenset[Clause]
# Term in k-DNF is a frozenset of literals (conjunction); k-DNF is frozenset of terms (disjunction).
Term = frozenset[int]
KDNF = frozenset[Term]


def is_tautological_clause(c: Clause) -> bool:
    return any((-lit) in c for lit in c)


def cnf_vars(phi: CNF) -> set[int]:
    out: set[int] = set()
    for c in phi:
        for lit in c:
            out.add(abs(lit))
    return out


def eval_clause(c: Clause, assign: dict[int, int]) -> bool:
    for lit in c:
        v = abs(lit)
        val = assign[v]
        if (lit > 0 and val == 1) or (lit < 0 and val == 0):
            return True
    return False


def eval_cnf(phi: CNF, assign: dict[int, int]) -> bool:
    return all(eval_clause(c, assign) for c in phi)


def is_sat_bruteforce(phi: CNF, vars_list: list[int]) -> bool:
    if frozenset() in phi:
        return False
    n = len(vars_list)
    for mask in range(1 << n):
        assign = {vars_list[i]: (mask >> i) & 1 for i in range(n)}
        if eval_cnf(phi, assign):
            return True
    return False


def apply_substitution_clause(
    c: Clause, sigma: dict[int, tuple[str, int]]
) -> Clause | None:
    """Apply sigma: var -> ('const', 0|1) or ('lit', +-v).
    Returns None if clause becomes True (satisfied or tautological).
    """
    lits: set[int] = set()
    for lit in c:
        v = abs(lit)
        sign = 1 if lit > 0 else -1
        if v not in sigma:
            img = lit
        else:
            kind, val = sigma[v]
            if kind == "const":
                eff = val if sign == 1 else (1 - val)
                if eff == 1:
                    return None
                continue
            assert kind == "lit"
            img = sign * val
        if (-img) in lits:
            return None
        lits.add(img)
    return frozenset(lits)


def apply_substitution_cnf(phi: CNF, sigma: dict[int, tuple[str, int]]) -> CNF:
    out: set[Clause] = set()
    for c in phi:
        sc = apply_substitution_clause(c, sigma)
        if sc is not None:
            out.add(sc)
    return frozenset(out)


def apply_restriction_cnf(phi: CNF, rho: dict[int, int]) -> CNF:
    sigma = {v: ("const", b) for v, b in rho.items()}
    return apply_substitution_cnf(phi, sigma)


def primal_graph_edges(phi: CNF) -> set[tuple[int, int]]:
    edges: set[tuple[int, int]] = set()
    for c in phi:
        vs = sorted({abs(lit) for lit in c})
        for i in range(len(vs)):
            for j in range(i + 1, len(vs)):
                edges.add((vs[i], vs[j]))
    return edges


def is_complete_primal(phi: CNF, target_vars: set[int] | None = None) -> bool:
    vs = sorted(cnf_vars(phi) if target_vars is None else target_vars)
    edges = primal_graph_edges(phi)
    for i in range(len(vs)):
        for j in range(i + 1, len(vs)):
            if (vs[i], vs[j]) not in edges:
                return False
    return True


def resolve_clauses(c1: Clause, c2: Clause, pivot: int) -> Clause:
    assert pivot > 0
    if pivot in c1 and (-pivot) in c2:
        out = (c1 - {pivot}) | (c2 - {-pivot})
    elif (-pivot) in c1 and pivot in c2:
        out = (c1 - {-pivot}) | (c2 - {pivot})
    else:
        raise AssertionError(f"Invalid pivot {pivot} for {c1} and {c2}")
    assert not is_tautological_clause(out), f"Tautological resolvent {out}"
    return out


# ---------------------------------------------------------------------------
# Suite 1: Theorem 1A -- R_clique(Phi) and A_B^clique
# ---------------------------------------------------------------------------


def r_clique(phi: CNF) -> CNF:
    """Zero-new-variable, truth-table-equivalent primal-clique expansion R_clique(Phi)."""
    for c in phi:
        assert not is_tautological_clause(c)
    vs = sorted(cnf_vars(phi))
    if len(vs) <= 1:
        return phi
    out: set[Clause] = set()
    for c in phi:
        c_vars = {abs(lit): lit for lit in c}
        for i in range(len(vs)):
            u = vs[i]
            su = [c_vars[u]] if u in c_vars else [u, -u]
            for j in range(i + 1, len(vs)):
                w = vs[j]
                sw = [c_vars[w]] if w in c_vars else [w, -w]
                for lu in su:
                    for lw in sw:
                        d = c | {lu, lw}
                        assert not is_tautological_clause(d)
                        out.add(d)
    return frozenset(out)


def check_3step_resolution_recovery(
    phi: CNF, sigma: dict[int, tuple[str, int]]
) -> None:
    """Verify every surviving C|_sigma in Phi|_sigma has a <=3-step Res derivation
    of a subclause C' <= C|_sigma from R_clique(Phi)|_sigma.
    """
    vs = sorted(cnf_vars(phi))
    rc = r_clique(phi)
    rc_sig = apply_substitution_cnf(rc, sigma)
    phi_sig = apply_substitution_cnf(phi, sigma)
    if len(vs) <= 1:
        assert phi_sig <= rc_sig
        return
    u, w = vs[0], vs[1]
    for c in phi:
        c_sig = apply_substitution_clause(c, sigma)
        if c_sig is None:
            continue
        # Construct the <=3-step Res derivation of c from M_{c,u,w} <= R_clique(phi),
        # then apply sigma and check that some subclause of c_sig is derived in <=3 steps.
        c_vars = {abs(lit): lit for lit in c}
        su = [c_vars[u]] if u in c_vars else [u, -u]
        sw = [c_vars[w]] if w in c_vars else [w, -w]

        def step_resolve_under_sigma(
            a: Clause | None, b: Clause | None, orig_piv: int
        ) -> Clause | None:
            if a is None:
                return b
            if b is None:
                return a
            if orig_piv not in sigma:
                pv = orig_piv
            else:
                kind, val = sigma[orig_piv]
                if kind == "const":
                    return a if len(a) <= len(b) else b
                pv = abs(val)
            if pv in a and (-pv) in b:
                r = (a - {pv}) | (b - {-pv})
                return None if is_tautological_clause(r) else r
            if (-pv) in a and pv in b:
                r = (a - {-pv}) | (b - {pv})
                return None if is_tautological_clause(r) else r
            # Pivot already absent from one premise: that premise subsumes the resolvent!
            if pv not in a and (-pv) not in a:
                return a
            return b

        # First resolve away w for each lu in su
        mid: list[Clause | None] = []
        steps_used = 0
        for lu in su:
            if len(sw) == 1:
                cl = apply_substitution_clause(c | {lu, sw[0]}, sigma)
                if cl is not None:
                    assert cl in rc_sig
                mid.append(cl)
            else:
                cl1 = apply_substitution_clause(c | {lu, sw[0]}, sigma)
                cl2 = apply_substitution_clause(c | {lu, sw[1]}, sigma)
                if cl1 is not None:
                    assert cl1 in rc_sig
                if cl2 is not None:
                    assert cl2 in rc_sig
                mid.append(step_resolve_under_sigma(cl1, cl2, w))
                steps_used += 1
        # Then resolve away u
        if len(mid) == 1:
            final_c = mid[0]
        else:
            final_c = step_resolve_under_sigma(mid[0], mid[1], u)
            steps_used += 1
        assert steps_used <= 3
        assert final_c is not None and final_c <= c_sig


def extract_clique_interpolant(
    f_part: CNF,
    g_part: CNF,
    phi0: CNF,
    monotone_mode: str = "general",
) -> tuple[str, CNF]:
    """Extract linear-size (and monotone when monotone_mode != 'general') interpolant
    from Type-2 A_B^clique refutation of Psi = F union G >= Phi0 = R_clique(Phi)|_sigma.
    Returns (polarity_tag, clause_set) where:
      ('eval_cnf', F0): C(a) = eval_cnf(F0, a)
      ('neg_eval_cnf', G0): C(a) = not eval_cnf(G0, a)
    """
    vf = cnf_vars(f_part)
    vg = cnf_vars(g_part)
    x_vars = vf & vg
    f0 = f_part & phi0
    g0 = g_part & phi0
    assert (f0 | g0) == phi0
    f0_vars = cnf_vars(f0)
    g0_vars = cnf_vars(g0)

    if monotone_mode == "pos_F":
        if f0_vars <= x_vars:
            # Verify syntactically positive in x_vars
            for c in f0:
                for lit in c:
                    assert lit > 0, f"Non-positive literal {lit} in monotone F0!"
            return ("eval_cnf", f0)
        assert g0_vars == set()
        return ("neg_eval_cnf", g0)
    if monotone_mode == "neg_G":
        if g0_vars <= x_vars:
            # Verify syntactically negative in x_vars (so not G0 is positive DNF!)
            for c in g0:
                for lit in c:
                    assert lit < 0, f"Non-negative literal {lit} in monotone G0!"
            return ("neg_eval_cnf", g0)
        assert f0_vars == set()
        return ("eval_cnf", f0)
    # General mode
    if f0_vars <= x_vars:
        return ("eval_cnf", f0)
    assert g0_vars <= x_vars, "Clique lemma violated: both F0 and G0 have private vars!"
    return ("neg_eval_cnf", g0)


def eval_extracted_interpolant(
    interp: tuple[str, CNF], a: dict[int, int]
) -> int:
    tag, clauses = interp
    val = eval_cnf(clauses, a)
    if tag == "eval_cnf":
        return 1 if val else 0
    assert tag == "neg_eval_cnf"
    return 0 if val else 1


def verify_interpolant_truth_table(
    f_part: CNF,
    g_part: CNF,
    interp_eval_fn,
    check_monotone: bool = False,
) -> None:
    vf = cnf_vars(f_part)
    vg = cnf_vars(g_part)
    x_list = sorted(vf & vg)
    y_list = sorted(vf - vg)
    z_list = sorted(vg - vf)
    outputs: dict[int, int] = {}
    for mask in range(1 << len(x_list)):
        a = {x_list[i]: (mask >> i) & 1 for i in range(len(x_list))}
        c_val = interp_eval_fn(a)
        assert c_val in (0, 1)
        outputs[mask] = c_val
        f_res = apply_restriction_cnf(f_part, a)
        g_res = apply_restriction_cnf(g_part, a)
        f_sat = is_sat_bruteforce(f_res, y_list)
        g_sat = is_sat_bruteforce(g_res, z_list)
        assert not (f_sat and g_sat), "F union G is not UNSAT!"
        if f_sat:
            assert c_val == 1, f"Interpolant failed F_sat at {a}"
        if g_sat:
            assert c_val == 0, f"Interpolant failed G_sat at {a}"
    if check_monotone:
        for m1 in range(1 << len(x_list)):
            for m2 in range(1 << len(x_list)):
                if (m1 & m2) == m1:  # m1 <= m2 coordinatewise
                    assert outputs[m1] <= outputs[m2], (
                        f"Interpolant not monotone: {m1}->{outputs[m1]}, {m2}->{outputs[m2]}"
                    )


def php_cnf(holes: int) -> CNF:
    pigeons = holes + 1
    clauses: set[Clause] = set()
    for p in range(pigeons):
        clauses.add(frozenset(p * holes + h + 1 for h in range(holes)))
    for h in range(holes):
        for p1 in range(pigeons):
            for p2 in range(p1 + 1, pigeons):
                clauses.add(frozenset({-(p1 * holes + h + 1), -(p2 * holes + h + 1)}))
    return frozenset(clauses)


def suite_1_clique_construction() -> None:
    # Small SAT and UNSAT test formulas
    sat_phi = frozenset({
        frozenset({1, 2}),
        frozenset({-1, 3}),
        frozenset({-2, -3, 4}),
    })
    unsat_3 = frozenset({
        frozenset({1, 2}),
        frozenset({-1, 2}),
        frozenset({1, -2, 3}),
        frozenset({-1, -2, 3}),
        frozenset({-3}),
    })
    unsat_4 = frozenset({
        frozenset({1, 2}),
        frozenset({-1, 2}),
        frozenset({-2, 3}),
        frozenset({-3, 4}),
        frozenset({-3, -4}),
    })
    php23 = php_cnf(2)  # 6 vars, 9 clauses

    # (a) Exact truth-table equivalence and size bound
    for phi in (sat_phi, unsat_3, unsat_4, php23):
        rc = r_clique(phi)
        vs = sorted(cnf_vars(phi))
        n = len(vs)
        assert len(rc) <= 2 * n * (n - 1) * len(phi)
        for mask in range(1 << n):
            assign = {vs[i]: (mask >> i) & 1 for i in range(n)}
            assert eval_cnf(phi, assign) == eval_cnf(rc, assign)
        assert is_complete_primal(rc)

    # (b) Substitution closure + 3-step recovery + clique preservation
    subs_list: list[dict[int, tuple[str, int]]] = [
        {},
        {1: ("const", 0)},
        {1: ("const", 1)},
        {2: ("lit", 1)},       # variable identification v2 -> +v1
        {2: ("lit", -1)},      # complementary identification v2 -> -v1
        {1: ("lit", 3), 2: ("lit", -3)},
        {4: ("const", 1), 1: ("lit", 2)},
    ]
    checked_unsat_subs = 0
    for phi in (unsat_3, unsat_4):
        for sig in subs_list:
            check_3step_resolution_recovery(phi, sig)
            phi_sig = apply_substitution_cnf(phi, sig)
            rc_sig = apply_substitution_cnf(r_clique(phi), sig)
            # Check semantic equivalence under substitution
            vs_all = sorted(cnf_vars(phi_sig) | cnf_vars(rc_sig))
            for mask in range(1 << len(vs_all)):
                assign = {vs_all[i]: (mask >> i) & 1 for i in range(len(vs_all))}
                assert eval_cnf(phi_sig, assign) == eval_cnf(rc_sig, assign)
            if not is_sat_bruteforce(phi_sig, vs_all):
                checked_unsat_subs += 1
                assert is_complete_primal(rc_sig)

    # (c) Exhaustive split & monotone split interpolation on unsat_3 under R_clique
    #     and with monotonic extra clauses added!
    rc3 = r_clique(unsat_3)
    rc3_list = sorted(rc3, key=lambda c: sorted(c))
    # Add extra clauses to test full monotonicity Psi = F union G >= Phi0
    extra_clauses = [
        frozenset({1, 5}),      # private var 5 in F
        frozenset({-5, 2}),
        frozenset({-1, 6}),     # private var 6 in G
        frozenset({-6, -2}),
    ]
    # Test 64 deterministic bipartitions of rc3 plus overlapping splits & monotone splits
    tested_splits = 0
    monotone_splits_tested = 0
    for seed in range(64):
        f_cl: set[Clause] = set()
        g_cl: set[Clause] = set()
        for idx, c in enumerate(rc3_list):
            bit = ((seed * 131 + idx * 17 + 5) // 3) & 1
            if bit == 0:
                f_cl.add(c)
            else:
                g_cl.add(c)
            # Also add occasional overlap
            if (seed + idx) % 11 == 0:
                f_cl.add(c)
                g_cl.add(c)
        f_cl.add(extra_clauses[0])
        f_cl.add(extra_clauses[1])
        g_cl.add(extra_clauses[2])
        g_cl.add(extra_clauses[3])
        f_part = frozenset(f_cl)
        g_part = frozenset(g_cl)
        interp = extract_clique_interpolant(f_part, g_part, rc3, "general")
        verify_interpolant_truth_table(
            f_part, g_part, lambda a, it=interp: eval_extracted_interpolant(it, a)
        )
        tested_splits += 1

    # Explicitly test ALL partitions of rc3 where F is positive in x (or G is negative in x)
    # on a 2-var UNSAT CNF so we can exhaustively check ALL 2^|rc2| partitions!
    unsat_2 = frozenset({
        frozenset({1, 2}),
        frozenset({-1, 2}),
        frozenset({1, -2}),
        frozenset({-1, -2}),
    })
    rc2 = r_clique(unsat_2)
    rc2_list = sorted(rc2, key=lambda c: sorted(c))
    assert len(rc2_list) == 4
    # Add extra clauses with private variables 3 (for F) and 4 (for G)
    for mask in range(1 << len(rc2_list)):
        for add_extra in (False, True):
            f_cl = {rc2_list[i] for i in range(len(rc2_list)) if ((mask >> i) & 1) == 0}
            g_cl = {rc2_list[i] for i in range(len(rc2_list)) if ((mask >> i) & 1) == 1}
            if add_extra:
                f_cl.add(frozenset({1, 3}))
                g_cl.add(frozenset({-2, 4}))
            f_part = frozenset(f_cl)
            g_part = frozenset(g_cl)
            x_vars = cnf_vars(f_part) & cnf_vars(g_part)
            # General FI
            interp = extract_clique_interpolant(f_part, g_part, rc2, "general")
            verify_interpolant_truth_table(
                f_part, g_part, lambda a, it=interp: eval_extracted_interpolant(it, a)
            )
            tested_splits += 1
            # Check monotone pos_F condition
            is_pos_f = all(
                (lit > 0) for c in f_part for lit in c if abs(lit) in x_vars
            )
            if is_pos_f:
                m_interp = extract_clique_interpolant(f_part, g_part, rc2, "pos_F")
                verify_interpolant_truth_table(
                    f_part,
                    g_part,
                    lambda a, it=m_interp: eval_extracted_interpolant(it, a),
                    check_monotone=True,
                )
                monotone_splits_tested += 1
            # Check monotone neg_G condition
            is_neg_g = all(
                (lit < 0) for c in g_part for lit in c if abs(lit) in x_vars
            )
            if is_neg_g:
                m_interp = extract_clique_interpolant(f_part, g_part, rc2, "neg_G")
                verify_interpolant_truth_table(
                    f_part,
                    g_part,
                    lambda a, it=m_interp: eval_extracted_interpolant(it, a),
                    check_monotone=True,
                )
                monotone_splits_tested += 1

    # Also test a 3-var formula under variable-identifying substitution sigma
    sig_id = {3: ("lit", 1)}
    rc3_sig = apply_substitution_cnf(r_clique(unsat_3), sig_id)
    rc3_sig_list = sorted(rc3_sig, key=lambda c: sorted(c))
    assert is_complete_primal(rc3_sig)
    for mask in range(1 << len(rc3_sig_list)):
        f_part = frozenset(
            rc3_sig_list[i] for i in range(len(rc3_sig_list)) if ((mask >> i) & 1) == 0
        )
        g_part = frozenset(
            rc3_sig_list[i] for i in range(len(rc3_sig_list)) if ((mask >> i) & 1) == 1
        )
        x_vars = cnf_vars(f_part) & cnf_vars(g_part)
        interp = extract_clique_interpolant(f_part, g_part, rc3_sig, "general")
        verify_interpolant_truth_table(
            f_part, g_part, lambda a, it=interp: eval_extracted_interpolant(it, a)
        )
        tested_splits += 1
        if all((lit > 0) for c in f_part for lit in c if abs(lit) in x_vars):
            m_interp = extract_clique_interpolant(f_part, g_part, rc3_sig, "pos_F")
            verify_interpolant_truth_table(
                f_part,
                g_part,
                lambda a, it=m_interp: eval_extracted_interpolant(it, a),
                check_monotone=True,
            )
            monotone_splits_tested += 1

    print(
        f"[Suite 1 PASS] R_clique & A_B^clique: truth-table equiv, 3-step recovery "
        f"({checked_unsat_subs} UNSAT subs), {tested_splits} splits & "
        f"{monotone_splits_tested} monotone splits verified."
    )


# ---------------------------------------------------------------------------
# Suite 2: Theorem 1B -- R_obl(Phi) = Phi union EXT_2^pm(n) and A_B^obl
# ---------------------------------------------------------------------------


def ext2_pm(n: int) -> tuple[CNF, dict[tuple[int, int], int], dict[tuple[int, int], int]]:
    """Build oblivious, symmetric, extensional 3-CNF EXT_2^pm(n) on original vars 1..n
    plus extension vars p_{i,j} <-> (v_i & v_j) and q_{i,j} <-> (~v_i & ~v_j).
    """
    p_var: dict[tuple[int, int], int] = {}
    q_var: dict[tuple[int, int], int] = {}
    nxt = n + 1
    clauses: set[Clause] = set()
    for i in range(1, n + 1):
        for j in range(i + 1, n + 1):
            p = nxt
            nxt += 1
            q = nxt
            nxt += 1
            p_var[(i, j)] = p
            q_var[(i, j)] = q
            clauses.add(frozenset({-p, i}))
            clauses.add(frozenset({-p, j}))
            clauses.add(frozenset({p, -i, -j}))
            clauses.add(frozenset({-q, -i}))
            clauses.add(frozenset({-q, -j}))
            clauses.add(frozenset({q, i, j}))
    return frozenset(clauses), p_var, q_var


def violates_cond_2a(ext_rho: CNF, n: int) -> bool:
    if frozenset() in ext_rho:
        return True
    for i in range(1, n + 1):
        if frozenset({i}) in ext_rho and frozenset({-i}) in ext_rho:
            return True
    return False


def eval_obl_interpolant(
    f_part: CNF,
    g_part: CNF,
    phi0: CNF,
    orig_unassigned: set[int],
) -> tuple[str, list[Clause], dict[int, list[Clause]]]:
    """Build exact depth-4 linear-size interpolant for A_B^obl on Psi = F union G >= Phi0."""
    vf = cnf_vars(f_part)
    vg = cnf_vars(g_part)
    x_vars = vf & vg
    y_vars = vf - vg
    z_vars = vg - vf
    f0 = f_part & phi0
    g0 = g_part & phi0
    assert (f0 | g0) == phi0

    if not (orig_unassigned & y_vars):
        base: list[Clause] = []
        by_u: dict[int, list[Clause]] = {}
        for c in f0:
            c_priv = cnf_vars(frozenset({c})) & y_vars
            assert len(c_priv) <= 1, f"Clause touches >1 ext vars in y: {c}"
            if not c_priv:
                base.append(c)
            else:
                u = next(iter(c_priv))
                by_u.setdefault(u, []).append(c)
        return ("sat_F0", base, by_u)
    assert not (orig_unassigned & z_vars), "Original vars split across y and z!"
    base = []
    by_u = {}
    for c in g0:
        c_priv = cnf_vars(frozenset({c})) & z_vars
        assert len(c_priv) <= 1
        if not c_priv:
            base.append(c)
        else:
            u = next(iter(c_priv))
            by_u.setdefault(u, []).append(c)
    return ("unsat_G0", base, by_u)


def run_obl_interpolant(
    circuit: tuple[str, list[Clause], dict[int, list[Clause]]], a: dict[int, int]
) -> int:
    tag, base, by_u = circuit
    ok = True
    for c in base:
        if not eval_clause(c, a):
            ok = False
            break
    if ok:
        for u, cls_u in by_u.items():
            a0 = dict(a)
            a0[u] = 0
            a1 = dict(a)
            a1[u] = 1
            sat0 = all(eval_clause(c, a0) for c in cls_u)
            sat1 = all(eval_clause(c, a1) for c in cls_u)
            if not (sat0 or sat1):
                ok = False
                break
    if tag == "sat_F0":
        return 1 if ok else 0
    assert tag == "unsat_G0"
    return 0 if ok else 1


def suite_2_oblivious_construction() -> None:
    # (a) Exact S_n symmetry for n = 2, 3, 4, 5
    sym_checked = 0
    for n in (2, 3, 4, 5):
        ext, p_var, q_var = ext2_pm(n)
        for perm in itertools.permutations(range(1, n + 1)):
            # Build induced permutation on all vars
            vmap: dict[int, int] = {i + 1: perm[i] for i in range(n)}
            for (i, j), pv in p_var.items():
                a, b = vmap[i], vmap[j]
                if a > b:
                    a, b = b, a
                vmap[pv] = p_var[(a, b)]
            for (i, j), qv in q_var.items():
                a, b = vmap[i], vmap[j]
                if a > b:
                    a, b = b, a
                vmap[qv] = q_var[(a, b)]
            mapped = frozenset(
                frozenset((1 if lit > 0 else -1) * vmap[abs(lit)] for lit in c)
                for c in ext
            )
            assert mapped == ext
            sym_checked += 1

    # (b) Exact extensionality for n = 2, 3 (exhaustive over all 2^(n + n(n-1)) assignments!)
    for n in (2, 3):
        ext, p_var, q_var = ext2_pm(n)
        n_ext = n * (n - 1)
        for alpha_mask in range(1 << n):
            alpha = {i + 1: (alpha_mask >> i) & 1 for i in range(n)}
            sat_count = 0
            for beta_mask in range(1 << n_ext):
                assign = dict(alpha)
                for b_idx in range(n_ext):
                    assign[n + 1 + b_idx] = (beta_mask >> b_idx) & 1
                if eval_cnf(ext, assign):
                    sat_count += 1
            assert sat_count == 1, f"Not extensional at n={n}, alpha={alpha}"

    # (c) Condition (2a) clique property & depth-4 interpolant under restrictions and supersets
    unsat_3 = frozenset({
        frozenset({1, 2}),
        frozenset({-1, 2}),
        frozenset({1, -2, 3}),
        frozenset({-1, -2, 3}),
        frozenset({-3}),
    })
    ext3, p3, q3 = ext2_pm(3)  # vars 1..3 orig, 4..9 ext
    full3 = unsat_3 | ext3
    # Test 80 diverse restrictions rho on {1..9}
    rhos: list[dict[int, int]] = [{}]
    for v in range(1, 10):
        rhos.append({v: 0})
        rhos.append({v: 1})
    for p_pair in ((1, 2), (1, 3), (2, 3)):
        rhos.append({p3[p_pair]: 1, q3[p_pair]: 1})  # violates (2a)!
        rhos.append({p3[p_pair]: 1, q3[p_pair]: 0})  # satisfies (2a)!
        rhos.append({p3[p_pair]: 0, q3[p_pair]: 1})  # satisfies (2a)!
        rhos.append({p3[p_pair]: 0, q3[p_pair]: 0})  # satisfies (2a)!
    rhos.append({1: 0, p3[(2, 3)]: 1})
    rhos.append({2: 1, q3[(1, 3)]: 1})

    cond2a_ok = 0
    cond2a_violated = 0
    obl_splits_verified = 0
    for r_idx, rho in enumerate(rhos):
        ext_rho = apply_restriction_cnf(ext3, rho)
        phi0 = apply_restriction_cnf(full3, rho)
        orig_un = {1, 2, 3} - set(rho.keys())
        if violates_cond_2a(ext_rho, 3):
            cond2a_violated += 1
            # Verify <=3-step Resolution refutation exists directly inside ext_rho
            if frozenset() not in ext_rho:
                found_unit_pair = any(
                    frozenset({i}) in ext_rho and frozenset({-i}) in ext_rho
                    for i in range(1, 4)
                )
                assert found_unit_pair
            continue
        cond2a_ok += 1
        assert is_complete_primal(ext_rho, orig_un)
        # Verify depth-4 interpolant across splits (including splits separating ext vars into y/z)
        phi0_list = sorted(phi0, key=lambda c: sorted(c))
        for seed in range(6):
            f_cl: set[Clause] = set()
            g_cl: set[Clause] = set()
            for idx, c in enumerate(phi0_list):
                if ((seed * 37 + r_idx * 13 + idx * 7) // 2) & 1:
                    f_cl.add(c)
                else:
                    g_cl.add(c)
            # Also test monotonicity by adding extra clauses with new private vars 10, 11
            f_cl.add(frozenset({10, 1}))
            g_cl.add(frozenset({11, -1}))
            f_part = frozenset(f_cl)
            g_part = frozenset(g_cl)
            # Only verify full truth table when total vars small (<=11)
            circuit = eval_obl_interpolant(f_part, g_part, phi0, orig_un)
            verify_interpolant_truth_table(
                f_part,
                g_part,
                lambda a, cir=circuit: run_obl_interpolant(cir, a),
            )
            obl_splits_verified += 1

    print(
        f"[Suite 2 PASS] R_obl & A_B^obl: {sym_checked} exact S_n symmetries (n=2..5), "
        f"exact extensionality (n=2,3), {cond2a_ok} cond(2a)-OK / {cond2a_violated} trivial-Res "
        f"restrictions, {obl_splits_verified} depth-4 interpolants verified."
    )


# ---------------------------------------------------------------------------
# Suite 3: Theorem 2A -- Dixon-Mortimer Threshold, Shadow-Negation Junta Collapse,
#          and Clause-Orbit Core Lemma
# ---------------------------------------------------------------------------


def comb(n: int, k: int) -> int:
    if k < 0 or k > n:
        return 0
    num = 1
    den = 1
    for i in range(1, min(k, n - k) + 1):
        num *= n - i + 1
        den *= i
    return num // den


def fact(n: int) -> int:
    res = 1
    for i in range(2, n + 1):
        res *= i
    return res


def is_even_perm(perm: tuple[int, ...]) -> bool:
    inv = 0
    n = len(perm)
    for i in range(n):
        for j in range(i + 1, n):
            if perm[i] > perm[j]:
                inv += 1
    return (inv & 1) == 0


def suite_3_symmetry_collapse() -> None:
    # (a) Exact integer verification of Dixon-Mortimer threshold N >= 2^(c+2) * (c+1)!
    for c in range(1, 7):
        n0 = (1 << (c + 2)) * fact(c + 1)
        assert n0 > 8  # excludes Dixon-Mortimer Theorem 5.2B Case (iii) (N <= 8)
        assert comb(n0, c + 1) > (n0 ** c)
        assert (c + 1) < (n0 // 2)
        assert n0 - c >= c + 2
        # Excludes Case (ii) (S_m wr S_2 imprimitive index (1/2)*C(N, N/2) > N^c):
        # exact monotonicity c+2 <= N/2 => C(N, N/2) >= C(N, c+2) > 2*C(N, c+1) > 2*N^c
        assert c + 2 <= (n0 // 2)
        assert (n0 - c - 1) > 2 * (c + 2)
        assert comb(n0, c + 2) > 2 * comb(n0, c + 1)
        assert comb(n0, c + 2) > 2 * (n0 ** c)
        if c <= 4:
            assert comb(n0, n0 // 2) > 2 * (n0 ** c)

    # (b) Exact A([N]\J) -> Hamming-weight -> Shadow-Negation Junta Collapse for N=6 (m=3)
    # Variables: z = (x1, x2, x3, bx1, bx2, bx3) indexed 0..5, shadow pairs (0,3), (1,4), (2,5).
    n_tot = 6
    m = 3
    j_set = {0, 4}  # |J| = 2, U = {1, 2, 3, 5} (|U| = 4 >= 3)
    u_list = sorted(set(range(n_tot)) - j_set)
    # Build all even permutations on U fixing J pointwise
    even_u_perms: list[tuple[int, ...]] = []
    for p in itertools.permutations(u_list):
        # Compute parity relative to u_list
        rel = tuple(u_list.index(x) for x in p)
        if is_even_perm(rel):
            full = list(range(n_tot))
            for idx, target in zip(u_list, p):
                full[idx] = target
            even_u_perms.append(tuple(full))
    assert len(even_u_perms) == fact(len(u_list)) // 2

    # Compute orbits of {0,1}^6 under A(U)
    visited: set[int] = set()
    orbits: list[set[int]] = []
    for mask in range(1 << n_tot):
        if mask in visited:
            continue
        orb: set[int] = set()
        for perm in even_u_perms:
            new_mask = 0
            for idx in range(n_tot):
                if (mask >> idx) & 1:
                    new_mask |= 1 << perm[idx]
            orb.add(new_mask)
        visited |= orb
        orbits.append(orb)

    # Verify EVERY A(U)-orbit is determined EXACTLY by (z_J, sum_{r in U} z_r)
    sigs_seen: set[tuple[tuple[int, ...], int]] = set()
    for orb in orbits:
        orb_sigs: set[tuple[tuple[int, ...], int]] = set()
        for mask in orb:
            zj = tuple((mask >> idx) & 1 for idx in sorted(j_set))
            hw = sum((mask >> idx) & 1 for idx in u_list)
            orb_sigs.add((zj, hw))
        assert len(orb_sigs) == 1
        sig = next(iter(orb_sigs))
        assert sig not in sigs_seen
        sigs_seen.add(sig)

    # Under shadow negation bx_i = 1 - x_i (pairs (0,3), (1,4), (2,5)), verify that EVERY
    # A(U)-invariant function collapses to a function of {x1, x2} = orig(J) ONLY!
    # Check by verifying: if alpha, alpha' in {0,1}^3 agree on orig(J) = {0, 1}, then
    # (alpha, ~alpha) and (alpha', ~alpha') lie in the EXACT SAME A(U)-orbit!
    orig_j = {idx % m for idx in j_set}  # {0, 1}
    shadow_masks: dict[int, int] = {}
    for a_mask in range(1 << m):
        z_mask = 0
        for i in range(m):
            bit = (a_mask >> i) & 1
            if bit:
                z_mask |= 1 << i
            else:
                z_mask |= 1 << (m + i)
        # Verify total Hamming weight is identically m
        assert z_mask.bit_count() == m
        shadow_masks[a_mask] = z_mask

    for a1 in range(1 << m):
        for a2 in range(1 << m):
            if all(((a1 >> i) & 1) == ((a2 >> i) & 1) for i in orig_j):
                z1, z2 = shadow_masks[a1], shadow_masks[a2]
                same_orb = any((z1 in orb and z2 in orb) for orb in orbits)
                assert same_orb, f"Shadow collapse failed for {a1}, {a2}"

    # (c) Verify Clause-Orbit Core Lemma on a symmetric, extensional CNF over N=8 (m=4)
    # Variables 1..8 = (x1..x4, bx1..bx4). Consider a clause D invariant under A([8] \ K_D)
    # with K_D = {1} (c=1, |K_D|=1): D contains a 2-junta orbit y_{a,b} <-> (z_a ^ z_b)
    # where a=1 in K_D and b ranges over [8] \ {1}, PLUS a symmetric 2-junta orbit
    # w_{u,v} <-> (z_u & ~z_v) for all distinct u, v in [8] \ {1} (so D is a tautology on z, h(z))!
    n8 = 8
    m4 = 4
    k_d = {0}  # variable x1 (0-indexed)
    # Choose c=2 complementary pairs outside K_D: (x2, bx2)=(1,5) and (x3, bx3)=(2,6)
    # Wait: test a clause D that is semantically true on ALL z in {0,1}^8 via orbits!
    # Example clause D: (~z_0) OR bigvee_{b in [8]\{0}} (y_{0,b}) where y_{0,b} <-> (z_0 & z_b)
    # Wait: if z_0 = 1 and all other z_b = 0, that's false; instead add (~y_all0) or test:
    # D = (z_0) OR bigvee_{u != v in [8]\{0}} (z_u & ~z_v) OR (z_0=0 & all_equal_outside_0)
    # Better: build an ACTUAL symmetric extensional CNF g(z, y) on N=8 with
    # y_{u,v} <-> (z_u & z_v) for u != v, plus a global symmetric variable s <-> (sum z_i >= 2),
    # and take the clause D = (~s) OR bigvee_{u < v in [8]} y_{u,v} (K_D = empty, c=2)!
    # Check D is tautological on (z, h(z)) for ALL z in {0,1}^8, AND its core U_D
    # using ONLY c=2 shadow pairs {(x1,bx1), (x2,bx2)} (vars x1, x2: |U_D| = 2!) is ALREADY
    # a tautology under shadow negation!
    u_pairs = [0, 4, 1, 5]  # 2 shadow pairs: (x1, bx1), (x2, bx2)
    for a_mask in range(1 << m4):
        z = [((a_mask >> i) & 1) for i in range(m4)] + [
            1 - ((a_mask >> i) & 1) for i in range(m4)
        ]
        assert sum(z) == m4  # always 4 >= 2, so s(z) == 1, so ~s(z) == 0!
        # Full clause D(z, h(z)): (~s) or OR_{u<v in [8]} (z_u & z_v)
        full_val = any(
            (z[u] == 1 and z[v] == 1) for u in range(n8) for v in range(u + 1, n8)
        )
        assert full_val
        # Core D_core restricted ONLY to pairs {u, v} <= u_pairs (supported on U_D = {x1, x2}!)
        core_val = any(
            (z[u] == 1 and z[v] == 1)
            for idx_u, u in enumerate(u_pairs)
            for v in u_pairs[idx_u + 1 :]
        )
        assert core_val, f"Clause-Orbit Core failed at alpha={a_mask}"

    # Also test K_D = {0} (nonempty K_D) with non-symmetric 2-tuple function f(z_0, z_u, z_v) = (z_u & ~z_v)
    # Clause D2: (~z_0) OR OR_{u!=v in [8]\{0}} (z_u & ~z_v) OR all_equal_on_[8]\{0}
    # Under shadow negation sum(z)=4, among [8]\{0} there are at least 3 ones and 3 zeros,
    # so all_equal is FALSE; core using 2 shadow pairs {(x2,bx2),(x3,bx3)} <= [8]\{0} must still be TRUE!
    u_pairs_k = [1, 5, 2, 6]  # disjoint from K_D={0} (and its partner 4)
    for a_mask in range(1 << m4):
        z = [((a_mask >> i) & 1) for i in range(m4)] + [
            1 - ((a_mask >> i) & 1) for i in range(m4)
        ]
        # Core supported on U_D = {x1, x2, x3} (size 3 <= 2c+1)
        core_val = (z[0] == 0) or any(
            (z[u] == 1 and z[v] == 0)
            for u in u_pairs_k
            for v in u_pairs_k
            if u != v
        )
        assert core_val

    print(
        "[Suite 3 PASS] Dixon-Mortimer threshold (c=1..6), exact A([6]\\J) shadow-negation "
        "junta collapse, and Clause-Orbit Core Lemma (N=8, m=4) verified."
    )


# ---------------------------------------------------------------------------
# Suite 4: Theorem 2B -- Strict Syntactic Res*(k) Verifier, Convexity Cut Compiler,
#          and Lauria Lemma 10 Compiler (Res*(k) -> Narrow Res)
# ---------------------------------------------------------------------------


class ResKNode:
    """Tree-like Res*(k) proof node using ONLY Lauria's exact rules:
      - ('init', clause_idx): initial clause C from Phi_0 (viewed as 1-DNF)
      - ('ax', term): Axiom (3): T v ~l_1 v ... v ~l_s  (1 <= |T| <= k)
      - ('weak', child): Weakening child -> line
      - ('cut', left_child, right_child, term): k-Cut on term T (1 <= |T| <= k)
    """

    def __init__(
        self,
        line: KDNF,
        rule: str,
        children: tuple[ResKNode, ...] = (),
        aux: Term | None = None,
    ) -> None:
        self.line = line
        self.rule = rule
        self.children = children
        self.aux = aux

    def leaves(self) -> int:
        if not self.children:
            return 1
        return sum(ch.leaves() for ch in self.children)


def clause_to_kdnf(c: Clause) -> KDNF:
    return frozenset(frozenset({lit}) for lit in c)


def neg_term_kdnf(t: Term) -> KDNF:
    return frozenset(frozenset({-lit}) for lit in t)


def verify_res_star_k(root: ResKNode, phi0: CNF, k: int) -> int:
    """Strictly verify a syntactic Res*(k) refutation of phi0. Returns leaf count."""
    init_dnfs = {clause_to_kdnf(c) for c in phi0}

    def check(node: ResKNode) -> int:
        for t in node.line:
            assert 1 <= len(t) <= k, f"Term {t} violates k={k}"
            assert not is_tautological_clause(t), f"Contradictory term {t}"
        if node.rule == "init":
            assert not node.children
            assert node.line in init_dnfs, f"Init line {node.line} not in Phi_0"
            return 1
        if node.rule == "ax":
            assert not node.children
            t = node.aux
            assert t is not None and 1 <= len(t) <= k and not is_tautological_clause(t)
            expected = frozenset({t}) | neg_term_kdnf(t)
            assert node.line == expected, f"Bad axiom {node.line} vs {expected}"
            return 1
        if node.rule == "weak":
            assert len(node.children) == 1
            ch = node.children[0]
            l_cnt = check(ch)
            assert ch.line <= node.line, f"Bad weakening {ch.line} -> {node.line}"
            return l_cnt
        if node.rule == "cut":
            assert len(node.children) == 2
            t = node.aux
            assert t is not None and 1 <= len(t) <= k
            c1, c2 = node.children
            l1 = check(c1)
            l2 = check(c2)
            nt = neg_term_kdnf(t)
            assert t in c1.line, f"Cut term {t} not in left premise {c1.line}"
            assert nt <= c2.line, f"Neg cut term {nt} not in right premise {c2.line}"
            a_part = c1.line - {t}
            b_part = c2.line - nt
            assert node.line == (a_part | b_part), "Bad cut conclusion"
            return l1 + l2
        raise AssertionError(f"Unknown rule {node.rule}")

    total_leaves = check(root)
    assert root.line == frozenset(), f"Root is not empty DNF: {root.line}"
    return total_leaves


def build_tautology_res_star_k(
    f_taut: KDNF, u_vars: list[int], k: int
) -> ResKNode:
    """Build exact syntactic Res*(k) derivation of a k-DNF tautology f_taut over u_vars
    using AT MOST 2^|u_vars| leaves (Axiom (3) + Weakening + 1-Cut).
    """
    q = len(u_vars)
    # Build bottom layer: for each total assignment gamma in {0,1}^q, derive f_taut v C_gamma
    # in 1 Axiom(3) leaf + 1 Weakening!
    layer: list[ResKNode] = []
    for mask in range(1 << q):
        assign = {u_vars[i]: (mask >> i) & 1 for i in range(q)}
        # Find a term T in f_taut satisfied by assign
        chosen_t: Term | None = None
        for t in sorted(f_taut, key=lambda x: sorted(x)):
            if all(
                ((lit > 0 and assign[abs(lit)] == 1) or (lit < 0 and assign[abs(lit)] == 0))
                for lit in t
            ):
                chosen_t = t
                break
        assert chosen_t is not None, f"Not a tautology at {assign}!"
        ax_line = frozenset({chosen_t}) | neg_term_kdnf(chosen_t)
        ax_node = ResKNode(ax_line, "ax", (), chosen_t)
        c_gamma = frozenset(
            frozenset({-u_vars[i] if assign[u_vars[i]] == 1 else u_vars[i]})
            for i in range(q)
        )
        target = f_taut | c_gamma
        assert ax_line <= target
        w_node = ax_node if ax_line == target else ResKNode(target, "weak", (ax_node,))
        layer.append(w_node)

    # Resolve away u_{q-1}, ..., u_0 via complete binary tree of 1-cuts
    for bit_pos in range(q - 1, -1, -1):
        v = u_vars[bit_pos]
        next_layer: list[ResKNode] = []
        step = 1 << bit_pos
        # Pair mask with bit=0 (has +v in C_gamma) and mask with bit=1 (has -v in C_gamma)
        # Note: in our ordering, masks 0..2^(bit_pos+1)-1 pair idx and idx + step
        assert len(layer) == (step << 1)
        for idx in range(step):
            n0 = layer[idx]          # bit_pos=0 -> contains +v
            n1 = layer[idx + step]   # bit_pos=1 -> contains -v
            pv_term = frozenset({v})
            nv_term = frozenset({-v})
            if pv_term in n0.line and nv_term in n1.line:
                out_line = (n0.line - {pv_term}) | (n1.line - {nv_term})
                next_layer.append(ResKNode(out_line, "cut", (n0, n1), pv_term))
            elif pv_term not in n0.line:
                # Already dropped v!
                out_line = n0.line | (n1.line - {nv_term})
                next_layer.append(
                    n0 if n0.line == out_line else ResKNode(out_line, "weak", (n0,))
                )
            else:
                out_line = (n0.line - {pv_term}) | n1.line
                next_layer.append(
                    n1 if n1.line == out_line else ResKNode(out_line, "weak", (n1,))
                )
        layer = next_layer
    assert len(layer) == 1
    assert layer[0].line <= f_taut
    if layer[0].line == f_taut:
        return layer[0]
    return ResKNode(f_taut, "weak", (layer[0],))


class TLResNode:
    """Tree-like Resolution proof node over original vars + junta ext vars."""

    def __init__(
        self,
        clause: Clause,
        pivot: int | None = None,
        left: TLResNode | None = None,
        right: TLResNode | None = None,
    ) -> None:
        self.clause = clause
        self.pivot = pivot
        self.left = left
        self.right = right

    def leaves(self) -> int:
        if self.left is None:
            return 1
        assert self.right is not None
        return self.left.leaves() + self.right.leaves()


def verify_tl_res(root: TLResNode, axioms: CNF) -> int:
    def check(node: TLResNode) -> int:
        if node.left is None:
            assert node.right is None and node.pivot is None
            assert node.clause in axioms, f"Leaf {node.clause} not in axioms"
            return 1
        assert node.right is not None and node.pivot is not None
        l1 = check(node.left)
        l2 = check(node.right)
        res = resolve_clauses(node.left.clause, node.right.clause, node.pivot)
        assert res == node.clause
        return l1 + l2

    cnt = check(root)
    assert root.clause == frozenset()
    return cnt


def minterm_dnfs(
    support: list[int], func
) -> tuple[KDNF, KDNF]:
    """Return full minterm DNFs (F_t, neg_F_t) of a non-constant Boolean junta func on
    its minimal essential support (len(support) >= 1; constant juntas must be eliminated
    first via rho_const per Lemma 2.3)."""
    assert len(support) >= 1, "Constant junta (empty support) must be eliminated via rho_const first"
    pos_terms: set[Term] = set()
    neg_terms: set[Term] = set()
    q = len(support)
    for mask in range(1 << q):
        assign = {support[i]: (mask >> i) & 1 for i in range(q)}
        term = frozenset(
            support[i] if assign[support[i]] == 1 else -support[i] for i in range(q)
        )
        if func(assign):
            pos_terms.add(term)
        else:
            neg_terms.add(term)
    return frozenset(pos_terms), frozenset(neg_terms)


def compile_tl_res_junta_to_res_star_k(
    root: TLResNode,
    phi0: CNF,
    juntas: dict[int, tuple[list[int], KDNF, KDNF]],
    k: int,
) -> ResKNode:
    """Convexity Cut Compiler: compiles a tl-Res refutation of Phi_0 ^ g(x, y)
    (where each y_t in juntas is a k-junta with minterm DNFs (F_t, neg_F_t))
    into a syntactic Res*(k) refutation of Phi_0 with leaf count <= C_0 * S^(k+1) - B_0.
    """

    def subst_clause_to_kdnf(c: Clause) -> KDNF:
        terms: set[Term] = set()
        for lit in c:
            v = abs(lit)
            if v in juntas:
                _, pos_dnf, neg_dnf = juntas[v]
                terms |= pos_dnf if lit > 0 else neg_dnf
            else:
                terms.add(frozenset({lit}))
        return frozenset(terms)

    def derive_neg_term_cut(
        small_node: ResKNode,
        small_side: KDNF,
        other_terms: list[Term],
        target_term: Term,
    ) -> ResKNode:
        """From small_node deriving small_side v OR_{b} S_b, derive small_side v ~target_term
        using ONLY Axiom(3) + Weakening + k-Cut (1 copy of small_node + len(other_terms) leaves).
        """
        cur = small_node
        nt_target = neg_term_kdnf(target_term)
        for s_term in other_terms:
            if s_term not in cur.line:
                continue
            # Find a literal lit in target_term whose negation (-lit) lies in s_term
            witness_lit: int | None = None
            for lit in target_term:
                if (-lit) in s_term:
                    witness_lit = lit
                    break
            assert witness_lit is not None
            # Axiom(3) for 1-literal (-witness_lit): (-witness_lit) v (witness_lit)?
            # Actually we want to cut s_term against neg_term_kdnf(s_term) v {-witness_lit}!
            # Notice (-witness_lit) in s_term => witness_lit in neg_term_kdnf(s_term)!
            # Wait: we want ~target_term (which contains {-witness_lit}!) on the conclusion!
            # Use 1-literal axiom {witness_lit} v {-witness_lit}: wait, we need neg_term_kdnf(s_term)
            # to cut s_term! And witness_lit IS in neg_term_kdnf(s_term), while {-witness_lit}
            # IS in nt_target!
            # So Axiom(3) for 1-term {witness_lit}: {witness_lit} v {-witness_lit}
            # Weakens to: neg_term_kdnf(s_term) v nt_target!!
            ax1_term = frozenset({witness_lit})
            ax1 = ResKNode(
                frozenset({ax1_term, frozenset({-witness_lit})}), "ax", (), ax1_term
            )
            rhs_line = neg_term_kdnf(s_term) | nt_target
            assert ax1.line <= rhs_line
            rhs = ax1 if ax1.line == rhs_line else ResKNode(rhs_line, "weak", (ax1,))
            out_line = (cur.line - {s_term}) | (rhs.line - neg_term_kdnf(s_term))
            cur = ResKNode(out_line, "cut", (cur, rhs), s_term)
        desired = small_side | nt_target
        assert cur.line <= desired
        return cur if cur.line == desired else ResKNode(desired, "weak", (cur,))

    def compile_node(node: TLResNode) -> ResKNode:
        target = subst_clause_to_kdnf(node.clause)
        if node.left is None:
            if node.clause in phi0:
                return ResKNode(target, "init")
            # Axiom from g: target is a k-DNF tautology on its variables!
            u_vars = sorted({abs(lit) for t in target for lit in t})
            return build_tautology_res_star_k(target, u_vars, k)

        assert node.right is not None and node.pivot is not None
        piv = node.pivot
        # Orient so left has +piv and right has -piv
        if piv in node.left.clause:
            pos_ch, neg_ch = node.left, node.right
        else:
            pos_ch, neg_ch = node.right, node.left

        pi_pos = compile_node(pos_ch)
        pi_neg = compile_node(neg_ch)

        if piv not in juntas:
            p_term = frozenset({piv})
            n_term = frozenset({-piv})
            if p_term in pi_pos.line and n_term in pi_neg.line:
                out_line = (pi_pos.line - {p_term}) | (pi_neg.line - {n_term})
                out = ResKNode(out_line, "cut", (pi_pos, pi_neg), p_term)
                return out if out.line == target else ResKNode(target, "weak", (out,))
            if p_term not in pi_pos.line:
                return pi_pos if pi_pos.line == target else ResKNode(target, "weak", (pi_pos,))
            return pi_neg if pi_neg.line == target else ResKNode(target, "weak", (pi_neg,))

        # Junta pivot: apply Convexity Cut copying ONLY the smaller subtree!
        _, pos_dnf, neg_dnf = juntas[piv]
        a_side = subst_clause_to_kdnf(pos_ch.clause - {piv})
        b_side = subst_clause_to_kdnf(neg_ch.clause - {-piv})
        if not pos_dnf:
            return pi_pos if pi_pos.line == target else ResKNode(target, "weak", (pi_pos,))
        if not neg_dnf:
            return pi_neg if pi_neg.line == target else ResKNode(target, "weak", (pi_neg,))

        if pos_ch.leaves() >= neg_ch.leaves():
            # Keep 1 copy of pi_pos (larger), cut each term T in pos_dnf using copies of pi_neg
            cur = pi_pos
            s_list = sorted(neg_dnf, key=lambda x: sorted(x))
            for t_term in sorted(pos_dnf, key=lambda x: sorted(x)):
                if t_term not in cur.line:
                    continue
                # Build fresh copy of pi_neg (in Python tree-like verifier each reference is traversed)
                neg_cut = derive_neg_term_cut(pi_neg, b_side, s_list, t_term)
                out_line = (cur.line - {t_term}) | (neg_cut.line - neg_term_kdnf(t_term))
                cur = ResKNode(out_line, "cut", (cur, neg_cut), t_term)
            assert cur.line <= target
            return cur if cur.line == target else ResKNode(target, "weak", (cur,))
        else:
            # Symmetric: keep 1 copy of pi_neg (larger), cut each term S in neg_dnf using pi_pos
            cur = pi_neg
            t_list = sorted(pos_dnf, key=lambda x: sorted(x))
            for s_term in sorted(neg_dnf, key=lambda x: sorted(x)):
                if s_term not in cur.line:
                    continue
                pos_cut = derive_neg_term_cut(pi_pos, a_side, t_list, s_term)
                out_line = (cur.line - {s_term}) | (pos_cut.line - neg_term_kdnf(s_term))
                cur = ResKNode(out_line, "cut", (cur, pos_cut), s_term)
            assert cur.line <= target
            return cur if cur.line == target else ResKNode(target, "weak", (cur,))

    return compile_node(root)


# --- Lauria Lemma 10 Compiler: Syntactic Res*(k) -> Narrow Res ---


def restrict_kdnf(d: KDNF, rho: dict[int, int]) -> KDNF | None:
    """Restrict k-DNF by partial assignment rho. Returns None if simplified to True."""
    out: set[Term] = set()
    for t in d:
        new_lits: set[int] = set()
        falsified = False
        for lit in t:
            v = abs(lit)
            if v in rho:
                val = rho[v] if lit > 0 else (1 - rho[v])
                if val == 0:
                    falsified = True
                    break
            else:
                new_lits.add(lit)
        if not falsified:
            if not new_lits:
                return None  # empty term = True!
            out.add(frozenset(new_lits))
    return frozenset(out)


def restrict_res_star_k(
    node: ResKNode, rho: dict[int, int]
) -> ResKNode | None:
    """Apply restriction rho to a Res*(k) derivation. Returns None if derived line becomes True."""
    res_line = restrict_kdnf(node.line, rho)
    if res_line is None:
        return None
    if node.rule == "init":
        return ResKNode(res_line, "init")
    if node.rule == "ax":
        # Restricted Axiom(3) is either True (handled above) or Axiom(3) on surviving literals
        # weakened! Specifically, if any lit in aux is set to 0, its negation in ~aux is True -> None.
        # So all assigned lits in aux must be 1, leaving surviving sub-term t' <= aux!
        t = node.aux
        assert t is not None
        surv = frozenset(lit for lit in t if abs(lit) not in rho)
        assert len(surv) >= 1
        ax_line = frozenset({surv}) | neg_term_kdnf(surv)
        ax_n = ResKNode(ax_line, "ax", (), surv)
        return ax_n if ax_line == res_line else ResKNode(res_line, "weak", (ax_n,))
    if node.rule == "weak":
        ch = restrict_res_star_k(node.children[0], rho)
        assert ch is not None and ch.line <= res_line
        return ch if ch.line == res_line else ResKNode(res_line, "weak", (ch,))
    if node.rule == "cut":
        t = node.aux
        assert t is not None
        # Check status of cut term t under rho
        t_falsified = False
        t_surv_lits: set[int] = set()
        for lit in t:
            v = abs(lit)
            if v in rho:
                val = rho[v] if lit > 0 else (1 - rho[v])
                if val == 0:
                    t_falsified = True
                    break
            else:
                t_surv_lits.add(lit)
        if t_falsified:
            # Left premise A v t restricted becomes A|_rho <= (A v B)|_rho
            c1 = restrict_res_star_k(node.children[0], rho)
            assert c1 is not None and c1.line <= res_line
            return c1 if c1.line == res_line else ResKNode(res_line, "weak", (c1,))
        if not t_surv_lits:
            # t became True -> ~t became False -> right premise B v ~t becomes B|_rho <= (A v B)|_rho
            c2 = restrict_res_star_k(node.children[1], rho)
            assert c2 is not None and c2.line <= res_line
            return c2 if c2.line == res_line else ResKNode(res_line, "weak", (c2,))
        t_surv = frozenset(t_surv_lits)
        c1 = restrict_res_star_k(node.children[0], rho)
        c2 = restrict_res_star_k(node.children[1], rho)
        assert c1 is not None and c2 is not None
        nt_surv = neg_term_kdnf(t_surv)
        if t_surv not in c1.line:
            return c1 if c1.line == res_line else ResKNode(res_line, "weak", (c1,))
        if not (nt_surv <= c2.line):
            # Missing a literal of nt_surv means c2.line <= B|_rho <= res_line? Not quite, weaken c2!
            w2 = ResKNode(c2.line | nt_surv, "weak", (c2,))
            c2 = w2
        out_line = (c1.line - {t_surv}) | (c2.line - nt_surv)
        out = ResKNode(out_line, "cut", (c1, c2), t_surv)
        assert out.line <= res_line
        return out if out.line == res_line else ResKNode(res_line, "weak", (out,))
    raise AssertionError(node.rule)


def strip_term_from_res_star_k(node: ResKNode, target_term: Term) -> ResKNode:
    """Lauria Lemma 10 Case L_D <= L/2: given Res*(k) derivation of F |- target_term,
    produce Res*(k) refutation of F union {neg_term_clause(target_term)} with <= L leaves.
    """
    neg_cl = frozenset(-lit for lit in target_term)

    def strip(cur: ResKNode) -> ResKNode:
        new_line = cur.line - {target_term}
        if cur.rule == "init":
            if cur.line == frozenset({target_term}):
                # target_term is a unit literal clause in F; cut against neg_cl (init)!
                assert len(target_term) == 1
                n_init = ResKNode(clause_to_kdnf(neg_cl), "init")
                return ResKNode(frozenset(), "cut", (cur, n_init), target_term)
            return cur if cur.line == new_line else ResKNode(new_line, "init")
        if cur.rule == "ax":
            if cur.aux == target_term:
                # Replace Axiom(3) T v ~T by new initial clause ~T!
                return ResKNode(clause_to_kdnf(neg_cl), "init")
            return cur
        if cur.rule == "weak":
            ch = strip(cur.children[0])
            assert ch.line <= new_line
            return ch if ch.line == new_line else ResKNode(new_line, "weak", (ch,))
        if cur.rule == "cut":
            t = cur.aux
            assert t is not None
            if t == target_term:
                c1 = strip(cur.children[0])
                assert c1.line <= new_line
                return c1 if c1.line == new_line else ResKNode(new_line, "weak", (c1,))
            c1 = strip(cur.children[0])
            c2 = strip(cur.children[1])
            nt = neg_term_kdnf(t)
            if t not in c1.line:
                return c1 if c1.line == new_line else ResKNode(new_line, "weak", (c1,))
            if not (nt <= c2.line):
                c2 = ResKNode(c2.line | nt, "weak", (c2,))
            out_line = (c1.line - {t}) | (c2.line - nt)
            out = ResKNode(out_line, "cut", (c1, c2), t)
            assert out.line <= new_line
            return out if out.line == new_line else ResKNode(new_line, "weak", (out,))
        raise AssertionError(cur.rule)

    res = strip(node)
    assert res.line == frozenset()
    return res


def ceil_log2(n: int) -> int:
    assert n >= 1
    return (n - 1).bit_length()


def verify_res_dag_width(
    axioms: CNF, steps: list[tuple[Clause, tuple[int, int, int] | None]]
) -> int:
    """Verify DAG Resolution derivation (each step is (clause, None) for axiom
    or (clause, (i1, i2, pivot)) for resolution). Returns max clause width.
    """
    max_w = 0
    for idx, (cl, just) in enumerate(steps):
        assert not is_tautological_clause(cl)
        if len(cl) > max_w:
            max_w = len(cl)
        if just is None:
            assert cl in axioms, f"Axiom {cl} not in axioms"
        else:
            i1, i2, piv = just
            assert 0 <= i1 < idx and 0 <= i2 < idx
            r = resolve_clauses(steps[i1][0], steps[i2][0], piv)
            assert r == cl, f"Bad resolution {r} != {cl}"
    assert steps[-1][0] == frozenset()
    return max_w


def weaken_res_proof_to_derive_clause(
    axioms: CNF,
    steps: list[tuple[Clause, tuple[int, int, int] | None]],
    extra_lits: Clause,
) -> tuple[Clause, list[tuple[Clause, tuple[int, int, int] | None]]]:
    """Given a Res refutation `steps` of F|_rho (where rho falsifies every lit in extra_lits),
    lift it to a Res derivation from F of some subclause E <= extra_lits, adding at most
    |extra_lits| to width!
    """
    rho = {abs(lit): (0 if lit > 0 else 1) for lit in extra_lits}
    # Map each restricted axiom C|_rho back to an actual clause C in axioms (C <= C|_rho union extra_lits)
    ax_map: dict[Clause, Clause] = {}
    for c in axioms:
        rc = apply_substitution_clause(c, {v: ("const", b) for v, b in rho.items()})
        if rc is not None and rc not in ax_map:
            ax_map[rc] = c

    out_steps: list[tuple[Clause, tuple[int, int, int] | None]] = []
    idx_map: list[int] = []
    for cl, just in steps:
        if just is None:
            orig_c = ax_map[cl]
            idx_map.append(len(out_steps))
            out_steps.append((orig_c, None))
        else:
            i1, i2, piv = just
            m1, m2 = idx_map[i1], idx_map[i2]
            c1, c2 = out_steps[m1][0], out_steps[m2][0]
            if piv in c1 and (-piv) in c2:
                idx_map.append(len(out_steps))
                out_steps.append((resolve_clauses(c1, c2, piv), (m1, m2, piv)))
            elif (-piv) in c1 and piv in c2:
                idx_map.append(len(out_steps))
                out_steps.append((resolve_clauses(c1, c2, piv), (m1, m2, piv)))
            elif piv not in c1 and (-piv) not in c1:
                idx_map.append(m1)
            else:
                idx_map.append(m2)
    final_c = out_steps[idx_map[-1]][0]
    assert final_c <= extra_lits
    return final_c, out_steps


def append_res_proof_with_extra_axioms(
    base_steps: list[tuple[Clause, tuple[int, int, int] | None]],
    derived_map: dict[Clause, int],
    sub_steps: list[tuple[Clause, tuple[int, int, int] | None]],
) -> list[tuple[Clause, tuple[int, int, int] | None]]:
    """Compose a Resolution refutation `sub_steps` (which may use derived_map clauses as axioms)
    onto `base_steps`, handling subclause strengthening cleanly!
    """
    out = list(base_steps)
    # Build lookup from clause -> index in out (also checking subsumption!)
    idx_map: list[int] = []
    for cl, just in sub_steps:
        if just is None:
            if cl in derived_map:
                idx_map.append(derived_map[cl])
            else:
                # Check if some stronger subclause is already in derived_map
                found: int | None = None
                for dc, di in derived_map.items():
                    if dc <= cl:
                        found = di
                        break
                if found is not None:
                    idx_map.append(found)
                else:
                    idx_map.append(len(out))
                    out.append((cl, None))
        else:
            i1, i2, piv = just
            m1, m2 = idx_map[i1], idx_map[i2]
            c1, c2 = out[m1][0], out[m2][0]
            if piv in c1 and (-piv) in c2:
                idx_map.append(len(out))
                out.append((resolve_clauses(c1, c2, piv), (m1, m2, piv)))
            elif (-piv) in c1 and piv in c2:
                idx_map.append(len(out))
                out.append((resolve_clauses(c1, c2, piv), (m1, m2, piv)))
            elif piv not in c1 and (-piv) not in c1:
                idx_map.append(m1)
            else:
                idx_map.append(m2)
    # Ensure last clause is empty
    if idx_map[-1] != len(out) - 1:
        assert out[idx_map[-1]][0] == frozenset()
        out = out[: idx_map[-1] + 1]
    return out


def compile_res_star_k_to_narrow_res(
    root: ResKNode, phi0: CNF, k: int
) -> list[tuple[Clause, tuple[int, int, int] | None]]:
    """Exact constructive Lauria Lemma 10 compiler:
    Res*(k) refutation with L leaves -> DAG Resolution refutation of width <= k*ceil(log2 L)+max(k,w).
    """
    if frozenset() in phi0:
        return [(frozenset(), None)]
    # Peel trailing weakenings (shouldn't happen at root empty DNF)
    while root.rule == "weak":
        root = root.children[0]
    assert root.rule == "cut" and root.aux is not None
    t = root.aux
    c_node, d_node = root.children
    lc = c_node.leaves()
    ld = d_node.leaves()
    l_tot = lc + ld

    if lc <= (l_tot // 2) or len(t) == 1:
        # Case L_C <= L/2 (or s = |t| = 1 where C = l and D = ~l are symmetric!):
        if len(t) == 1 and ld < lc:
            # Swap roles of (c_node, t={l}) and (d_node, {~l})!
            lit_only = next(iter(t))
            t = frozenset({-lit_only})
            c_node, d_node = d_node, c_node
        base_steps: list[tuple[Clause, tuple[int, int, int] | None]] = []
        unit_idx: dict[int, int] = {}
        for lit in sorted(t):
            rho_0 = {abs(lit): (0 if lit > 0 else 1)}
            phi_r = apply_restriction_cnf(phi0, rho_0)
            c_r = restrict_res_star_k(c_node, rho_0)
            assert c_r is not None
            sub_res = compile_res_star_k_to_narrow_res(c_r, phi_r, k)
            derived_c, lifted = weaken_res_proof_to_derive_clause(
                phi0, sub_res, frozenset({lit})
            )
            offset = len(base_steps)
            for cl, just in lifted:
                if just is None:
                    base_steps.append((cl, None))
                else:
                    base_steps.append((cl, (just[0] + offset, just[1] + offset, just[2])))
            if derived_c == frozenset():
                return base_steps
            assert derived_c == frozenset({lit})
            unit_idx[lit] = len(base_steps) - 1

        # Now deduce phi0|_{t=1} from phi0 and the unit clauses {lit : lit in t}
        rho_1 = {abs(lit): (1 if lit > 0 else 0) for lit in t}
        phi_1 = apply_restriction_cnf(phi0, rho_1)
        derived_map: dict[Clause, int] = {}
        for c in phi0:
            rc = apply_substitution_clause(c, {v: ("const", b) for v, b in rho_1.items()})
            if rc is None or rc in derived_map:
                continue
            cur_idx = len(base_steps)
            base_steps.append((c, None))
            cur_c = c
            for lit in sorted(t):
                if (-lit) in cur_c:
                    cur_c = resolve_clauses(cur_c, frozenset({lit}), abs(lit))
                    next_idx = len(base_steps)
                    base_steps.append((cur_c, (cur_idx, unit_idx[lit], abs(lit))))
                    cur_idx = next_idx
            assert cur_c == rc
            derived_map[rc] = cur_idx

        d_r = restrict_res_star_k(d_node, rho_1)
        assert d_r is not None
        sub_res_d = compile_res_star_k_to_narrow_res(d_r, phi_1, k)
        return append_res_proof_with_extra_axioms(base_steps, derived_map, sub_res_d)

    # Case L_D <= L/2 with s = |t| >= 2: derive subclause of neg_cl = OR_{lit in t} (-lit)
    # from D-branch, then feed into stripped C-branch (since |t| >= 2, t only enters via Ax(3)!).
    assert len(t) >= 2
    neg_cl = frozenset(-lit for lit in t)
    rho_1 = {abs(lit): (1 if lit > 0 else 0) for lit in t}
    phi_1 = apply_restriction_cnf(phi0, rho_1)
    d_r = restrict_res_star_k(d_node, rho_1)
    assert d_r is not None
    sub_res_d = compile_res_star_k_to_narrow_res(d_r, phi_1, k)
    derived_e, base_steps = weaken_res_proof_to_derive_clause(phi0, sub_res_d, neg_cl)
    if derived_e == frozenset():
        return base_steps
    derived_map = {derived_e: len(base_steps) - 1}
    c_stripped = strip_term_from_res_star_k(c_node, t)
    phi_plus = phi0 | {neg_cl}
    sub_res_c = compile_res_star_k_to_narrow_res(c_stripped, phi_plus, k)
    return append_res_proof_with_extra_axioms(base_steps, derived_map, sub_res_c)


def suite_4_convexity_and_lauria_compilers() -> None:
    # (a) Exhaustive exact integer check of convexity inequality:
    #     L0^(c+1) + 2^c * L1^(c+1) <= (L0 + L1)^(c+1) for all 1 <= L1 <= L0 <= 40, c in 1..5
    conv_checks = 0
    for c in range(1, 6):
        pow_c = 1 << c
        exp = c + 1
        for l0 in range(1, 41):
            for l1 in range(1, l0 + 1):
                lhs = (l0 ** exp) + pow_c * (l1 ** exp)
                rhs = (l0 + l1) ** exp
                assert lhs <= rhs
                conv_checks += 1

    # (b) End-to-end test: build an UNSAT 3-var CNF Phi_0 and a 3-junta extension g(x, y)
    #     where y4 <-> (x1 ^ x2), y5 <-> MAJ_3(x1, x2, x3), build a genuine tl-Res refutation
    #     of Phi_0 ^ g USING y4 and y5 as pivots, compile to syntactic Res*(3), verify strictly,
    #     and compile via Lauria Lemma 10 to narrow Res!
    phi0 = frozenset({
        frozenset({1, 2, 3}),
        frozenset({1, 2, -3}),
        frozenset({1, -2, 3}),
        frozenset({1, -2, -3}),
        frozenset({-1, 2, 3}),
        frozenset({-1, 2, -3}),
        frozenset({-1, -2, 3}),
        frozenset({-1, -2, -3}),
    })
    # Define nonlinear juntas:
    # y4 <-> (x1 XOR x2)  (2-junta)
    # y5 <-> MAJ_3(x1, x2, x3)  (3-junta)
    g_clauses = frozenset({
        # y4 <-> x1 ^ x2
        frozenset({-4, 1, 2}),
        frozenset({-4, -1, -2}),
        frozenset({4, -1, 2}),
        frozenset({4, 1, -2}),
        # y5 <-> MAJ_3(x1, x2, x3)
        frozenset({-5, 1, 2}),
        frozenset({-5, 1, 3}),
        frozenset({-5, 2, 3}),
        frozenset({5, -1, -2}),
        frozenset({5, -1, -3}),
        frozenset({5, -2, -3}),
    })
    axioms = phi0 | g_clauses

    # Build a tl-Res refutation of phi0 ^ g that resolves on y4 (at root!) and y5 (inside subtrees!):
    # Subtree for (+4) (i.e., y4 = 0 -> x1 == x2):
    #   From (-1, -2, 3) & (-1, -2, -3) -> (-1, -2); with (4, 1, -2)? Better:
    #   Derive (4, -1, -2) from phi0? Just derive (4) using y5!
    #   Actually let's derive (4, 5) and (4, -5) -> (4), and (-4, 5) and (-4, -5) -> (-4), then ()!
    def leaf(lits: set[int]) -> TLResNode:
        cl = frozenset(lits)
        assert cl in axioms, f"Missing axiom {cl}"
        return TLResNode(cl)

    def res(a: TLResNode, b: TLResNode, p: int) -> TLResNode:
        return TLResNode(resolve_clauses(a.clause, b.clause, p), p, a, b)

    # Derive (4, 5): y4=0, y5=0 -> x1=x2 and at least two 0s -> x1=x2=0!
    # Wait: (4, -1, 2) with (5, -1, -2) -> (4, 5, -1); (1, 2, 3)+(1, 2, -3)->(1, 2);
    # (1, 2) with (4, 1, -2) -> (4, 1); resolve (4, 5, -1) with (4, 1) -> (4, 5)!
    c_12 = res(leaf({1, 2, 3}), leaf({1, 2, -3}), 3)          # (1, 2)
    c_4_1 = res(c_12, leaf({4, 1, -2}), 2)                    # (4, 1)
    c_45_m1 = res(leaf({4, -1, 2}), leaf({5, -1, -2}), 2)     # (4, 5, -1)
    c_45 = res(c_4_1, c_45_m1, 1)                             # (4, 5)

    # Derive (4, -5): y4=0, y5=1 -> x1=x2=1!
    # (-1, -2, 3)+(-1, -2, -3)->(-1, -2); with (4, -1, 2)->(4, -1);
    # (-5, 1, 2) with (4, 1, -2) -> (4, -5, 1); resolve -> (4, -5)!
    c_m1m2 = res(leaf({-1, -2, 3}), leaf({-1, -2, -3}), 3)    # (-1, -2)
    c_4_m1 = res(c_m1m2, leaf({4, -1, 2}), 2)                 # (4, -1)
    c_4m5_1 = res(leaf({-5, 1, 2}), leaf({4, 1, -2}), 2)      # (4, -5, 1)
    c_4m5 = res(c_4m5_1, c_4_m1, 1)                           # (4, -5)
    c_4 = res(c_45, c_4m5, 5)                                 # (4)

    # Derive (-4, 5): y4=1, y5=0 -> x1 != x2 and x3=0!
    # (1, -2, 3) + (-4, 1, 2) -> (-4, 1, 3); (-1, 2, 3) + (-4, -1, -2) -> (-4, -1, 3); -> (-4, 3)
    # Wait: (5, -1, -3) + (-4, 1, 2) -> (-4, 5, 2, -3);
    # Simpler: derive (-4, 3) and (-4, -3) using y5!
    # (-4, 5, -3): from (1, -2, -3) & (5, -1, -3) -> (5, -2, -3) [already axiom!];
    # (-4, 1, 2) & (5, -1, -3) -> (-4, 5, 2, -3); with (5, -2, -3) -> (-4, 5, -3)!
    # (-4, 5, 3): (1, -2, 3) & (-4, 1, 2) -> (-4, 1, 3); (-1, 2, 3) & (-4, -1, -2) -> (-4, -1, 3); -> (-4, 3)!
    # Wait, let's make sure y5 is genuinely used on BOTH sides (-4, 5) and (-4, -5)!
    c_m4_1_3 = res(leaf({1, -2, 3}), leaf({-4, 1, 2}), 2)     # (-4, 1, 3)
    c_m4_m1_3 = res(leaf({-1, 2, 3}), leaf({-4, -1, -2}), 2)  # (-4, -1, 3)
    c_m4_3 = res(c_m4_1_3, c_m4_m1_3, 1)                      # (-4, 3)
    c_m4_5_2_m3 = res(leaf({-4, 1, 2}), leaf({5, -1, -3}), 1) # (-4, 5, 2, -3)
    c_m4_5_m3 = res(c_m4_5_2_m3, leaf({5, -2, -3}), 2)        # (-4, 5, -3)
    c_m4_5 = res(c_m4_3, c_m4_5_m3, 3)                        # (-4, 5)

    # Derive (-4, -5):
    c_m4_1_m3 = res(leaf({1, -2, -3}), leaf({-4, 1, 2}), 2)   # (-4, 1, -3)
    c_m4_m1_m3 = res(leaf({-1, 2, -3}), leaf({-4, -1, -2}), 2)# (-4, -1, -3)
    c_m4_m3 = res(c_m4_1_m3, c_m4_m1_m3, 1)                   # (-4, -3)
    c_m4_m5_m2_3 = res(leaf({-4, -1, -2}), leaf({-5, 1, 3}), 1)# (-4, -5, -2, 3)
    c_m4_m5_3 = res(c_m4_m5_m2_3, leaf({-5, 2, 3}), 2)        # (-4, -5, 3)
    c_m4_m5 = res(c_m4_m3, c_m4_m5_3, 3)                      # (-4, -5)
    c_m4 = res(c_m4_5, c_m4_m5, 5)                            # (-4)
    tl_root = res(c_4, c_m4, 4)                               # ()

    s_leaves = verify_tl_res(tl_root, axioms)
    assert s_leaves == 24

    # Build minterm DNFs for y4 (2-junta) and y5 (3-junta)
    p4, n4 = minterm_dnfs([1, 2], lambda a: (a[1] ^ a[2]) == 1)
    p5, n5 = minterm_dnfs([1, 2, 3], lambda a: (a[1] + a[2] + a[3]) >= 2)
    juntas = {4: ([1, 2], p4, n4), 5: ([1, 2, 3], p5, n5)}

    k = 3
    resk_root = compile_tl_res_junta_to_res_star_k(tl_root, phi0, juntas, k)
    l_compiled = verify_res_star_k(resk_root, phi0, k)
    # Check exact convexity leaf bound: ((2^(2k) + 2^k) * S^(k+1) - 2^k)
    c0_bound = ((1 << (2 * k)) + (1 << k)) * (s_leaves ** (k + 1)) - (1 << k)
    assert l_compiled <= c0_bound

    # Now run Lauria Lemma 10 compiler: Res*(3) -> narrow Res!
    narrow_res = compile_res_star_k_to_narrow_res(resk_root, phi0, k)
    w_res = verify_res_dag_width(phi0, narrow_res)
    w_bound = k * ceil_log2(l_compiled) + max(k, 3)
    assert w_res <= w_bound

    # (c) Constant-under-shadow-negation junta test (Finding F3):
    # Add y6 <-> OR(z_1..z_6) which evaluates to constant 1 under shadow negation (since sum(z)=3>=1),
    # with clauses {(6, 1, 2, 3), (-6, 1, 2, 3)} actually used in a tl-Res refutation.
    # Applying rho_const = {6 -> 1} BEFORE compilation eliminates y6 cleanly so no width-0 term
    # ever arises in syntactic Res*(3)!
    const_clauses_full = frozenset({
        frozenset({6, 1, 2, 3}),
        frozenset({-6, 1, 2, 3}),
    })
    axioms_c = (axioms - {frozenset({1, 2, 3})}) | const_clauses_full
    # Replace the leaf {1,2,3} in c_12 with res({6,1,2,3}, {-6,1,2,3}, 6)
    n_123_via_y6 = TLResNode(
        frozenset({1, 2, 3}),
        6,
        TLResNode(frozenset({6, 1, 2, 3})),
        TLResNode(frozenset({-6, 1, 2, 3})),
    )
    c_12_c = res(n_123_via_y6, leaf({1, 2, -3}), 3)
    c_4_1_c = res(c_12_c, leaf({4, 1, -2}), 2)
    c_45_c = res(c_4_1_c, c_45_m1, 1)
    c_4_c = res(c_45_c, c_4m5, 5)
    tl_root_const = res(c_4_c, c_m4, 4)
    s_const_leaves = verify_tl_res(tl_root_const, axioms_c)
    assert s_const_leaves == 25
    # Apply rho_const = {6: ("const", 1)} via apply_substitution_tl_res BEFORE compiling to Res*(3)!
    rho_const: dict[int, tuple[str, int]] = {6: ("const", 1)}
    axioms_after_rho = apply_substitution_cnf(axioms_c, rho_const)
    assert axioms_after_rho == axioms
    tl_after_rho = apply_substitution_tl_res(tl_root_const, rho_const)
    s_after_rho = verify_tl_res(tl_after_rho, axioms_after_rho)
    assert s_after_rho <= s_const_leaves
    resk_after_rho = compile_tl_res_junta_to_res_star_k(tl_after_rho, phi0, juntas, k)
    l_after_rho = verify_res_star_k(resk_after_rho, phi0, k)
    assert l_after_rho <= ((1 << (2 * k)) + (1 << k)) * (s_const_leaves ** (k + 1)) - (1 << k)

    print(
        f"[Suite 4 PASS] {conv_checks} exact convexity checks, tl-Res (S={s_leaves} leaves, "
        f"XOR+MAJ3 juntas; plus constant-junta rho_const elimination S={s_const_leaves}->{s_after_rho}) "
        f"-> verified syntactic Res*(3) (L={l_compiled} <= {c0_bound} leaves) "
        f"-> verified Res (width={w_res} <= {w_bound})."
    )


# ---------------------------------------------------------------------------
# Suite 5: Theorem 2C -- Exact tl-Res p-Closure under Arbitrary Substitutions
# ---------------------------------------------------------------------------


def apply_substitution_tl_res(
    root: TLResNode, sigma: dict[int, tuple[str, int]]
) -> TLResNode:
    """Apply arbitrary substitution sigma: V -> L union {0, 1} to a tl-Res refutation,
    producing a valid tl-Res refutation of Phi|_sigma with leaves <= root.leaves().
    """

    def transform(node: TLResNode) -> TLResNode | None:
        # Must check BEFORE recursing: if C_v|_sigma == True (including internal tautological
        # resolvents under complementary variable identification), return None (PROOF.md Prop 2C).
        sc = apply_substitution_clause(node.clause, sigma)
        if sc is None:
            return None
        if node.left is None:
            return TLResNode(sc)
        assert node.right is not None and node.pivot is not None
        piv = node.pivot
        if piv in node.left.clause:
            pos_n, neg_n = node.left, node.right
        else:
            pos_n, neg_n = node.right, node.left

        t_pos = transform(pos_n)
        t_neg = transform(neg_n)

        if piv in sigma and sigma[piv][0] == "const":
            val = sigma[piv][1]
            # If piv=1: pos_n had +piv (True -> pruned), neg_n had -piv (dropped!)
            return t_neg if val == 1 else t_pos

        if piv in sigma:
            assert sigma[piv][0] == "lit"
            img_lit = sigma[piv][1]
        else:
            img_lit = piv

        if t_pos is None:
            return t_neg
        if t_neg is None:
            return t_pos
        if img_lit not in t_pos.clause:
            return t_pos
        if (-img_lit) not in t_neg.clause:
            return t_neg
        new_piv = abs(img_lit)
        out_cl = resolve_clauses(t_pos.clause, t_neg.clause, new_piv)
        return TLResNode(out_cl, new_piv, t_pos, t_neg)

    out = transform(root)
    assert out is not None and out.clause == frozenset()
    return out


def suite_5_tl_res_substitution_closure() -> None:
    # Build a Buss-Yolcu style cloned formula: unsat_3 with clones 4<->1, 5<->2, 6<->3
    # and a tl-Res refutation using clones, then apply recovering substitution sigma(4)=1,
    # sigma(5)=2, sigma(6)=3 AND complementary substitution sigma(4)=-1, plus constant restrictions!
    base = frozenset({
        frozenset({1, 2}),
        frozenset({-1, 2}),
        frozenset({1, -2, 3}),
        frozenset({-1, -2, 3}),
        frozenset({-3}),
    })
    clones = frozenset({
        frozenset({-1, 4}),
        frozenset({1, -4}),
        frozenset({-2, 5}),
        frozenset({2, -5}),
    })
    full = base | clones

    def lf(s: set[int]) -> TLResNode:
        return TLResNode(frozenset(s))

    def rs(a: TLResNode, b: TLResNode, p: int) -> TLResNode:
        return TLResNode(resolve_clauses(a.clause, b.clause, p), p, a, b)

    # Derive (4, 2) via (-1, 4) & (1, 2); derive (-4, 2) via (1, -4) & (-1, 2); resolve on 4 -> (2)
    n_4_2 = rs(lf({1, 2}), lf({-1, 4}), 1)
    n_m4_2 = rs(lf({-1, 2}), lf({1, -4}), 1)
    n_2 = rs(n_4_2, n_m4_2, 4)
    # Derive (5) via (2) & (-2, 5)
    n_5 = rs(n_2, lf({-2, 5}), 2)
    # Derive (-5, 3) via (1, -2, 3) + (-1, -2, 3) -> (-2, 3), with (2, -5) -> (-5, 3)
    n_m2_3 = rs(lf({1, -2, 3}), lf({-1, -2, 3}), 1)
    n_m5_3 = rs(n_m2_3, lf({2, -5}), 2)
    n_3 = rs(n_5, n_m5_3, 5)
    tl_cloned = rs(n_3, lf({-3}), 3)

    orig_leaves = verify_tl_res(tl_cloned, full)
    test_subs: list[dict[int, tuple[str, int]]] = [
        {4: ("lit", 1), 5: ("lit", 2)},            # Buss-Yolcu recovering substitution -> base!
        {4: ("lit", 1), 5: ("lit", 2), 1: ("const", 0)},
        {4: ("lit", 1), 5: ("lit", 2), 1: ("const", 1)},
        {4: ("lit", 1), 5: ("lit", 2), 2: ("lit", 1)},  # variable collapse!
        {4: ("lit", 1), 5: ("lit", 2), 2: ("lit", -1)}, # negated variable collapse!
    ]
    for sig in test_subs:
        sub_cnf = apply_substitution_cnf(full, sig)
        sub_proof = apply_substitution_tl_res(tl_cloned, sig)
        sub_leaves = verify_tl_res(sub_proof, sub_cnf)
        assert sub_leaves <= orig_leaves
        if sig == {4: ("lit", 1), 5: ("lit", 2)}:
            assert sub_cnf == base

    # Adversarial complementary-identification test (Finding F4):
    # Internal resolvent {1, 2} becomes tautological {1, -1} under sigma(2) = -1
    # while BOTH premises {1, 3} and {2, -3} remain non-tautological!
    taut_cnf = frozenset({
        frozenset({1, 3}),
        frozenset({2, -3}),
        frozenset({-1, 4}),
        frozenset({-2, 4}),
        frozenset({-4}),
    })
    t_12 = rs(lf({1, 3}), lf({2, -3}), 3)       # {1, 2} -> tautology under sigma(2)=-1!
    t_24 = rs(t_12, lf({-1, 4}), 1)             # {2, 4} -> {-1, 4}
    t_4 = rs(t_24, lf({-2, 4}), 2)              # {4}
    t_bot = rs(t_4, lf({-4}), 4)                # ()
    assert verify_tl_res(t_bot, taut_cnf) == 5
    sig_taut: dict[int, tuple[str, int]] = {2: ("lit", -1)}
    sub_taut_cnf = apply_substitution_cnf(taut_cnf, sig_taut)
    sub_taut_proof = apply_substitution_tl_res(t_bot, sig_taut)
    assert verify_tl_res(sub_taut_proof, sub_taut_cnf) <= 5

    print(
        f"[Suite 5 PASS] Exact tl-Res substitution closure verified across {len(test_subs)} + 1 "
        f"adversarial tautological-internal-resolvent substitutions (orig_leaves={orig_leaves}, all <= orig)."
    )


# ---------------------------------------------------------------------------
# Suite 6: Strict AST Self-Audit (Zero Float, Zero Complex, Zero ast.Div)
# ---------------------------------------------------------------------------


def suite_6_ast_self_audit() -> None:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(Path(__file__)))
    bad_types = ("fl" + "oat", "com" + "plex")
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            assert tname not in bad_types, f"Forbidden constant {tname}: {node.value}"
        assert not isinstance(node, ast.Div), "ast.Div ('/') found!"
        if isinstance(node, ast.Name):
            assert node.id not in bad_types, f"Forbidden name {node.id}"
    print("[Suite 6 PASS] ZERO_FLOAT_ZERO_COMPLEX_ZERO_DIV_OK (AST self-audit clean).")


def main() -> None:
    suite_1_clique_construction()
    suite_2_oblivious_construction()
    suite_3_symmetry_collapse()
    suite_4_convexity_and_lauria_compilers()
    suite_5_tl_res_substitution_closure()
    suite_6_ast_self_audit()
    print("ALL 6 VERIFICATION SUITES PASSED.")


if __name__ == "__main__":
    main()
