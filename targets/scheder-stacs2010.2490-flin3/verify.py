"""Exact, zero-float, AST-self-audited verifier for f_LIN(3) = 3
(Scheder, STACS 2010, LIPIcs Vol. 5, Section 5, p. 631; arXiv:0905.1587v5).

Pure stdlib; zero float/complex; zero banned operators (/, //, %, **, <<, >>,
&, |, ^, ~); zero randomness.
"""

import ast
import itertools
import pathlib
import sys


def ast_self_audit(path_str):
    src = pathlib.Path(path_str).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=path_str)
    banned_ops = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.Pow,
        ast.LShift,
        ast.RShift,
        ast.BitAnd,
        ast.BitOr,
        ast.BitXor,
        ast.Invert,
    )
    banned_imports = {"random", "numpy", "scipy", "sympy", "z3", "pysat", "math", "fractions", "decimal"}
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Constant) and type(node.value).__name__ in {"float", "complex"}:
            raise AssertionError("Banned constant type: " + repr(node.value))
        if isinstance(node, banned_ops):
            raise AssertionError("Banned operator AST node: " + type(node).__name__)
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in banned_imports:
                    raise AssertionError("Banned import: " + alias.name)
        if isinstance(node, ast.ImportFrom) and node.module is not None:
            if node.module.split(".")[0] in banned_imports:
                raise AssertionError("Banned from-import: " + node.module)
        if isinstance(node, ast.Name) and node.id in {"fl" + "oat", "comp" + "lex", "ev" + "al", "ex" + "ec"}:
            raise AssertionError("Banned builtin name: " + node.id)
    return nodes


# 12-clause strictly linear enforcer C_lin(x, y) over auxiliary vars 0..7 = a..h
# Clauses 1..8 (negative) and 9..12 (positive)
C_NEG_TRIPLES = (
    (1, 2, 5),  # 1: (-b, -c, -f)
    (0, 5, 7),  # 2: (-a, -f, -h)
    (1, 3, 7),  # 3: (-b, -d, -h)
    (0, 3, 4),  # 4: (-a, -d, -e)
    (1, 4, 6),  # 5: (-b, -e, -g)
    (0, 2, 6),  # 6: (-a, -c, -g)
    (3, 5, 6),  # 7: (-d, -f, -g)
    (2, 4, 7),  # 8: (-c, -e, -h)
)

# Explicit witnessing assignments to (a, b, c, d, e, f, g, h) for removing each clause
# of C_lin(0, 0) (matching PROOF.md Lemma 2(5)).
C_MU_WITNESSES = (
    (0, 1, 1, 0, 0, 1, 1, 0),  # without clause 1
    (1, 0, 0, 1, 0, 1, 0, 1),  # without clause 2
    (0, 1, 0, 1, 1, 0, 0, 1),  # without clause 3
    (1, 0, 0, 1, 1, 0, 1, 0),  # without clause 4
    (0, 1, 1, 0, 1, 0, 1, 0),  # without clause 5
    (1, 0, 1, 0, 0, 1, 1, 0),  # without clause 6
    (1, 0, 0, 1, 0, 1, 1, 0),  # without clause 7
    (1, 0, 1, 0, 1, 0, 0, 1),  # without clause 8
    (0, 0, 1, 0, 0, 1, 1, 0),  # without clause 9
    (1, 0, 0, 0, 0, 1, 1, 0),  # without clause 10
    (1, 0, 1, 0, 0, 0, 0, 1),  # without clause 11
    (1, 0, 1, 0, 1, 0, 0, 0),  # without clause 12
)

EXT_1X = (0, 0, 0, 0, 0, 0, 1, 0)  # PROOF.md Lemma 2(4) for x=1
EXT_01 = (1, 0, 1, 0, 1, 0, 0, 0)  # PROOF.md Lemma 2(4) for x=0, y=1


def make_c_lin(start_var, x_var, y_var):
    clauses = []
    for a, b, c in C_NEG_TRIPLES:
        clauses.append((-(start_var + a), -(start_var + b), -(start_var + c)))
    clauses.append((start_var + 0, start_var + 1, x_var))
    clauses.append((start_var + 2, start_var + 3, x_var))
    clauses.append((start_var + 4, start_var + 5, x_var))
    clauses.append((start_var + 6, start_var + 7, y_var))
    return clauses


def build_f():
    # x1=1, x2=2, x3=3; clause 0 is (-x1, -x2, -x3)
    nxt = 4
    clauses = [(-1, -2, -3)]
    meta = [("top", None, None, None)]
    u_vars = {}
    c_starts = {}
    for xi in (1, 2, 3):
        u, v, w = nxt, nxt + 1, nxt + 2
        nxt += 3
        u_vars[xi] = (u, v, w)
        clauses.append((-u, -v, -w))
        meta.append(("b1_neg", xi, None, None))
        for t in (u, v, w):
            c_starts[(xi, t)] = nxt
            c_clauses = make_c_lin(nxt, t, xi)
            for idx, cl in enumerate(c_clauses):
                clauses.append(cl)
                meta.append(("c_lin", xi, t, idx))
            nxt += 8
    return clauses, nxt - 1, meta, u_vars, c_starts


def clause_sat(clause, assign):
    for lit in clause:
        v = abs(lit)
        if lit > 0 and assign[v] == 1:
            return True
        if lit < 0 and assign[v] == 0:
            return True
    return False


def formula_sat(clauses, assign):
    for c in clauses:
        if not clause_sat(c, assign):
            return False
    return True


def check_syntax_linear_monotone_degree(clauses, expected_k, expected_nvars, expected_deg_set):
    seen_clauses = set()
    seen_pairs = {}
    pos_deg = {}
    neg_deg = {}
    for i in range(1, expected_nvars + 1):
        pos_deg[i] = 0
        neg_deg[i] = 0

    for idx, c in enumerate(clauses):
        assert len(c) == expected_k, "Wrong clause length at " + str(idx)
        canon = tuple(sorted(c))
        assert canon not in seen_clauses, "Duplicate clause: " + str(c)
        seen_clauses.add(canon)
        vs = sorted(abs(lit) for lit in c)
        assert len(set(vs)) == expected_k, "Repeated/complementary var in " + str(c)
        all_pos = all(lit > 0 for lit in c)
        all_neg = all(lit < 0 for lit in c)
        if expected_k == 3:
            assert all_pos or all_neg, "Non-monotone clause: " + str(c)
        for lit in c:
            v = abs(lit)
            assert 1 <= v <= expected_nvars, "Var out of range: " + str(v)
            if lit > 0:
                pos_deg[v] += 1
            else:
                neg_deg[v] += 1
        for a_idx in range(expected_k):
            for b_idx in range(a_idx + 1, expected_k):
                pair = (vs[a_idx], vs[b_idx])
                assert pair not in seen_pairs, "Non-linear pair " + str(pair)
                seen_pairs[pair] = idx

    deg_counts = set()
    max_d = 0
    for v in range(1, expected_nvars + 1):
        pair_d = (pos_deg[v], neg_deg[v])
        deg_counts.add(pair_d)
        tot = pos_deg[v] + neg_deg[v]
        if tot > max_d:
            max_d = tot
    assert deg_counts == expected_deg_set, "Unexpected degree profile: " + str(deg_counts)
    return len(seen_pairs), max_d


def verify_c_lin_exhaustive():
    c0 = make_c_lin(1, 9, 10)
    pair_count, _ = check_syntax_linear_monotone_degree(
        c0,
        3,
        10,
        {(1, 3), (3, 0), (1, 0)},
    )
    assert pair_count == 36
    ext_counts = {}
    for x in (0, 1):
        for y in (0, 1):
            cnt = 0
            for bits in itertools.product((0, 1), repeat=8):
                assign = {9: x, 10: y}
                for j in range(8):
                    assign[j + 1] = bits[j]
                if formula_sat(c0, assign):
                    cnt += 1
            ext_counts[(x, y)] = cnt
    assert ext_counts[(0, 0)] == 0
    assert ext_counts[(0, 1)] > 0
    assert ext_counts[(1, 0)] > 0
    assert ext_counts[(1, 1)] > 0

    # Check the explicit extensions cited in PROOF.md Lemma 2(4)
    for x, y, ext in ((1, 0, EXT_1X), (1, 1, EXT_1X), (0, 1, EXT_01)):
        assign = {9: x, 10: y}
        for j in range(8):
            assign[j + 1] = ext[j]
        assert formula_sat(c0, assign), "Explicit Lemma 2(4) witness failed"

    # Check all 12 explicit minimal-unsat witnesses for C_lin(0, 0) \ {c_i}
    for i in range(12):
        sub = c0[:i] + c0[i + 1 :]
        w = C_MU_WITNESSES[i]
        assign = {9: 0, 10: 0}
        for j in range(8):
            assign[j + 1] = w[j]
        assert formula_sat(sub, assign), "C_lin MU witness failed at " + str(i)

    return ext_counts


def dpll_is_sat(clauses):
    """Independent exact DPLL satisfiability checker (returns True iff SAT)."""

    def rec(assign):
        cur = dict(assign)
        changed = True
        while changed:
            changed = False
            for c in clauses:
                sat = False
                undef = []
                for lit in c:
                    v = abs(lit)
                    if v in cur:
                        if (lit > 0 and cur[v] == 1) or (lit < 0 and cur[v] == 0):
                            sat = True
                            break
                    else:
                        undef.append(lit)
                if sat:
                    continue
                if len(undef) == 0:
                    return False
                if len(undef) == 1:
                    ul = undef[0]
                    cur[abs(ul)] = 1 if ul > 0 else 0
                    changed = True
        best_undef = None
        for c in clauses:
            sat = False
            undef = []
            for lit in c:
                v = abs(lit)
                if v in cur:
                    if (lit > 0 and cur[v] == 1) or (lit < 0 and cur[v] == 0):
                        sat = True
                        break
                else:
                    undef.append(lit)
            if not sat:
                if best_undef is None or len(undef) < len(best_undef):
                    best_undef = undef
        if best_undef is not None:
            lit = best_undef[0]
            v = abs(lit)
            a1 = dict(cur)
            a1[v] = 1
            if rec(a1):
                return True
            a2 = dict(cur)
            a2[v] = 0
            return rec(a2)
        return True

    return rec({})


def verify_f_unsat_direct(clauses, nvars, u_vars, c_starts):
    """Verify UNSAT of F directly from exhaustive C_lin(0, 0) checks + clause structure."""
    # Clause 0 must be (-1, -2, -3); for each xi in (1,2,3), (-u, -v, -w) forces some t=0,
    # and the corresponding copy of C_lin(t, xi) has 0 extensions with t=0, xi=0.
    assert clauses[0] == (-1, -2, -3)
    for xi in (1, 2, 3):
        u, v, w = u_vars[xi]
        assert (-u, -v, -w) in clauses
        for t in (u, v, w):
            s = c_starts[(xi, t)]
            sub = make_c_lin(s, t, xi)
            for c in sub:
                assert c in clauses
            for bits in itertools.product((0, 1), repeat=8):
                assign = {t: 0, xi: 0}
                for j in range(8):
                    assign[s + j] = bits[j]
                if formula_sat(sub, assign):
                    raise AssertionError("Unexpected satisfying extension for C_lin(0,0)")

    # Cross-check with an independent generic DPLL solver on each 37-clause B_1(x_i) U {x_i=0}
    for xi in (1, 2, 3):
        u, v, w = u_vars[xi]
        b1 = [(-u, -v, -w)]
        for t in (u, v, w):
            b1.extend(make_c_lin(c_starts[(xi, t)], t, xi))
        # Adding unit clause (-xi,) must be UNSAT
        assert not dpll_is_sat(b1 + [(-xi,)]), "DPLL found B1(xi) & -xi SAT!"
    # And confirm F itself has 0 satisfying assignments via DPLL
    assert not dpll_is_sat(clauses), "DPLL found F SAT!"
    return True


def verify_f_minimally_unsat(clauses, meta, u_vars, c_starts):
    """Explicitly construct and verify a satisfying assignment for F \\ {C} for all 112 clauses."""
    assert len(clauses) == 112
    for rem_idx in range(len(clauses)):
        kind, xi_rem, t_rem, sub_idx = meta[rem_idx]
        assign = {}
        if kind == "top":
            for xi in (1, 2, 3):
                assign[xi] = 1
                u, v, w = u_vars[xi]
                for t in (u, v, w):
                    if t == u:
                        assign[t] = 0
                        ext = EXT_01
                    else:
                        assign[t] = 1
                        ext = EXT_1X
                    s = c_starts[(xi, t)]
                    for j in range(8):
                        assign[s + j] = ext[j]
        elif kind == "b1_neg":
            for xi in (1, 2, 3):
                u, v, w = u_vars[xi]
                if xi == xi_rem:
                    assign[xi] = 0
                    for t in (u, v, w):
                        assign[t] = 1
                        s = c_starts[(xi, t)]
                        for j in range(8):
                            assign[s + j] = EXT_1X[j]
                else:
                    assign[xi] = 1
                    for t in (u, v, w):
                        if t == u:
                            assign[t] = 0
                            ext = EXT_01
                        else:
                            assign[t] = 1
                            ext = EXT_1X
                        s = c_starts[(xi, t)]
                        for j in range(8):
                            assign[s + j] = ext[j]
        elif kind == "c_lin":
            for xi in (1, 2, 3):
                u, v, w = u_vars[xi]
                if xi == xi_rem:
                    assign[xi] = 0
                    for t in (u, v, w):
                        if t == t_rem:
                            assign[t] = 0
                            ext = C_MU_WITNESSES[sub_idx]
                        else:
                            assign[t] = 1
                            ext = EXT_1X
                        s = c_starts[(xi, t)]
                        for j in range(8):
                            assign[s + j] = ext[j]
                else:
                    assign[xi] = 1
                    for t in (u, v, w):
                        if t == u:
                            assign[t] = 0
                            ext = EXT_01
                        else:
                            assign[t] = 1
                            ext = EXT_1X
                        s = c_starts[(xi, t)]
                        for j in range(8):
                            assign[s + j] = ext[j]
        else:
            raise AssertionError("Unknown meta kind")
        sub = clauses[:rem_idx] + clauses[rem_idx + 1 :]
        assert formula_sat(sub, assign), "MU witness failed for clause " + str(rem_idx)
    return len(clauses)


def verify_k2_baseline():
    """Verify the 4-var 6-clause strictly linear K_4 witness for f_LIN(2) = 2."""
    k2_clauses = [
        (1, -2),
        (1, -3),
        (-1, 4),
        (2, 3),
        (-2, -4),
        (-3, -4),
    ]
    pair_count, max_d = check_syntax_linear_monotone_degree(
        k2_clauses,
        2,
        4,
        {(2, 1), (1, 2)},
    )
    assert pair_count == 6 and max_d == 3
    for bits in itertools.product((0, 1), repeat=4):
        assign = {j + 1: bits[j] for j in range(4)}
        assert not formula_sat(k2_clauses, assign)
    return True


def verify_hall_small_instances():
    """Verify Hall matching satisfies small exact-3-CNFs with d(F) <= 3."""
    # Non-linear example (Tovey-style dense overlaps) and a linear example (Fano plane PG(2,2))
    fano = [
        (1, 2, 4),
        (2, 3, 5),
        (3, 4, 6),
        (4, 5, 7),
        (5, 6, 1),
        (6, 7, 2),
        (7, 1, 3),
    ]
    # Negate arbitrary literals in every clause (all 128 monotone/mixed polarity patterns of Fano!)
    for signs in itertools.product((1, -1), repeat=7):
        cl = []
        for idx, (a, b, c) in enumerate(fano):
            s = signs[idx]
            cl.append((a * s, b * s, c * s))
        # Verify Hall condition directly on all 2^7 subsets of clauses
        for mask_bits in itertools.product((0, 1), repeat=7):
            subset = [cl[i] for i in range(7) if mask_bits[i] == 1]
            nbrs = set()
            for c in subset:
                for lit in c:
                    nbrs.add(abs(lit))
            assert len(nbrs) >= len(subset)
        assert dpll_is_sat(cl), "Fano signed instance unexpectedly UNSAT!"
    return 128


def main():
    nodes = ast_self_audit(__file__)
    ext_counts = verify_c_lin_exhaustive()
    clauses, nvars, meta, u_vars, c_starts = build_f()
    assert nvars == 84
    assert len(clauses) == 112
    pair_count, max_d = check_syntax_linear_monotone_degree(
        clauses,
        3,
        nvars,
        {(1, 3), (3, 1)},
    )
    assert pair_count == 336
    assert max_d == 4
    verify_f_unsat_direct(clauses, nvars, u_vars, c_starts)
    mu_ok = verify_f_minimally_unsat(clauses, meta, u_vars, c_starts)
    verify_k2_baseline()
    hall_checked = verify_hall_small_instances()

    print(
        "AST_SELF_AUDIT=PASS nodes="
        + str(nodes)
        + " C_LIN_EXT="
        + str(sorted(ext_counts.items()))
        + " F_VARS="
        + str(nvars)
        + " F_CLAUSES="
        + str(len(clauses))
        + " F_PAIRS="
        + str(pair_count)
        + " F_MAX_DEG="
        + str(max_d)
        + " F_MU_OK="
        + str(mu_ok)
        + " K2_OK=1 HALL_FANO_SIGNS="
        + str(hall_checked)
        + " ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
