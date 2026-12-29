"""Exact zero-float verifier for yamada-1403.0406-steinbach-npc.

Checks our linear-size reduction from CNF-SAT / 3-SAT to ground orientability
under Steinbach's AC-KBO >_S (arXiv:1403.0406v2, paper.tex lines 331-400,
448-456, 2093-2098), using pure-stdlib integer arithmetic and zero floats.
"""

from itertools import product
import random


# Term representation: tuple (symbol, (child1, child2, ...))


def app(sym, *args):
    return (sym, args)


def chain_unary(syms, base):
    t = base
    for s in reversed(syms):
        t = app(s, t)
    return t


def is_ground(t):
    return len(t) == 2 and all(is_ground(c) for c in t[1])


def term_weight(t, w):
    sym, args = t
    return w[sym] + sum(term_weight(c, w) for c in args)


def top_flatten(t, f_ac):
    sym, args = t
    if sym != f_ac:
        return [t]
    out = []
    for a in args:
        out.extend(top_flatten(a, f_ac))
    return out


def ac_canon(t, ac_syms):
    sym, args = t
    cargs = [ac_canon(a, ac_syms) for a in args]
    if sym in ac_syms:
        flat = []
        for ca in cargs:
            if ca[0] == sym:
                flat.extend(ca[1])
            else:
                flat.append(ca)
        flat.sort()
        return (sym, tuple(flat))
    return (sym, tuple(cargs))


def ac_equal(s, t, ac_syms):
    return ac_canon(s, ac_syms) == ac_canon(t, ac_syms)


def check_admissible_and_minimal(prec_gt, w, w0, syms, unary_syms, const_syms, ac_syms):
    """Check strict partial order, AC minimality, weight bounds, and admissibility."""
    assert w0 > 0
    for c in const_syms:
        assert w[c] >= w0, (c, w[c], w0)
    for f in syms:
        assert isinstance(w[f], int) and w[f] >= 0, (f, w[f])
    # Irreflexive and transitive check (prec_gt is set of (a, b) with a > b).
    for f in syms:
        assert (f, f) not in prec_gt
    for a, b in prec_gt:
        for c, d in prec_gt:
            if b == c:
                assert (a, d) in prec_gt, f"not transitive: {a}>{b}>{d}"
    # AC minimality: no a in ac_syms has a > g.
    for a in ac_syms:
        for g in syms:
            assert (a, g) not in prec_gt, f"AC symbol {a} not minimal ({a}>{g})"
    # Admissibility: unary f with w(f) == 0 satisfies f > g for all g != f.
    for f in unary_syms:
        if w[f] == 0:
            for g in syms:
                if g != f:
                    assert (f, g) in prec_gt, f"zero-weight unary {f} not > {g}"


def gt_steinbach(s, t, prec_gt, w, w0, ac_syms):
    """Exact ground Steinbach AC-KBO >_S evaluator (Definition def:Steinbach)."""
    ws = term_weight(s, w)
    wt = term_weight(t, w)
    if ws > wt:
        return True
    if ws < wt:
        return False
    fs, sargs = s
    ft, targs = t
    # Case 1: fs > ft
    if (fs, ft) in prec_gt:
        return True
    if fs != ft:
        return False
    # Case 2: same non-AC symbol, lex extension modulo =_AC
    if fs not in ac_syms:
        if len(sargs) != len(targs):
            return False
        for sa, ta in zip(sargs, targs):
            if ac_equal(sa, ta, ac_syms):
                continue
            return gt_steinbach(sa, ta, prec_gt, w, w0, ac_syms)
        return False
    # Case 3: same AC symbol, multiset extension of >_S modulo =_AC
    ms = [ac_canon(x, ac_syms) for x in top_flatten(s, fs)]
    mt = [ac_canon(x, ac_syms) for x in top_flatten(t, ft)]
    # Remove common elements modulo =_AC.
    rem_s = list(ms)
    rem_t = []
    for y in mt:
        if y in rem_s:
            rem_s.remove(y)
        else:
            rem_t.append(y)
    if not rem_s:
        return False
    # Every y in rem_t must have some x in rem_s with x >_S y.
    for y in rem_t:
        if not any(gt_steinbach(x, y, prec_gt, w, w0, ac_syms) for x in rem_s):
            return False
    return True


def total_prec_to_pairs(order):
    pairs = set()
    for i in range(len(order)):
        for j in range(i + 1, len(order)):
            pairs.add((order[i], order[j]))
    return pairs


def maximal_steinbach_prec(non_ac_order, ac_syms):
    """Maximal valid Steinbach precedence: total on non_ac_order, all non-AC > all AC, AC pairwise incomparable."""
    pairs = total_prec_to_pairs(non_ac_order)
    for f in non_ac_order:
        for a in ac_syms:
            pairs.add((f, a))
    return pairs


def lit_sym(lit):
    # lit is (var_idx_1based, is_pos)
    v, pos = lit
    return f"p{v}" if pos else f"n{v}"


def build_trs(num_vars, clauses):
    """Build (rules, syms, unary_syms, const_syms, ac_syms) for CNF-SAT instance."""
    d = app("d")
    ac_syms = {"+"}
    const_syms = {"d"}
    unary_syms = {"H", "L", "M", "D", "E"}
    for j in range(1, num_vars + 1):
        unary_syms.add(f"p{j}")
        unary_syms.add(f"n{j}")
    syms = set(ac_syms) | set(const_syms) | set(unary_syms)

    if len(clauses) == 0:
        return [], syms, unary_syms, const_syms, ac_syms
    if any(len(c) == 0 for c in clauses):
        return [(d, d)], syms, unary_syms, const_syms, ac_syms

    rules = [
        # (B1)-(B11)
        (chain_unary(["H", "L", "L"], d), chain_unary(["L", "H", "H"], d)),
        (chain_unary(["H", "H"], d), chain_unary(["L", "L"], d)),
        (chain_unary(["H", "M"], d), chain_unary(["M", "H"], d)),
        (chain_unary(["H", "D"], d), chain_unary(["D", "H"], d)),
        (chain_unary(["H", "E"], d), chain_unary(["E", "H"], d)),
        (chain_unary(["M", "D"], d), chain_unary(["D", "M"], d)),
        (chain_unary(["M", "E"], d), chain_unary(["E", "M"], d)),
        (chain_unary(["H", "D", "E"], d), chain_unary(["L", "M", "M"], d)),
        (chain_unary(["H", "M", "M"], d), chain_unary(["L", "D", "E"], d)),
        (chain_unary(["H", "D"], d), chain_unary(["L", "E"], d)),
        (app("+", app("D", d), app("E", d)), app("+", app("M", d), app("M", d))),
    ]

    for j in range(1, num_vars + 1):
        pj, nj = f"p{j}", f"n{j}"
        rules.extend([
            (chain_unary(["H", pj], d), chain_unary([pj, "H"], d)),
            (chain_unary(["H", nj], d), chain_unary([nj, "H"], d)),
            (chain_unary(["H", pj, nj], d), chain_unary(["L", "D", "E"], d)),
            (chain_unary(["H", "D", "E"], d), chain_unary(["L", pj, nj], d)),
            (chain_unary(["H", "D"], d), chain_unary(["L", pj], d)),
            (chain_unary(["H", "D"], d), chain_unary(["L", nj], d)),
            (chain_unary([pj, "D"], d), chain_unary(["D", pj], d)),
            (chain_unary([nj, "D"], d), chain_unary(["D", nj], d)),
            (app("+", app(pj, d), app(nj, d)), app("+", app("D", d), app("E", d))),
        ])

    for cl in clauses:
        k = len(cl)
        lhs = chain_unary(["H"] + [lit_sym(lit) for lit in cl], d)
        rhs = chain_unary(["L", "D"] + ["E"] * (k - 1), d)
        rules.append((lhs, rhs))

    return rules, syms, unary_syms, const_syms, ac_syms


def sat_bruteforce(num_vars, clauses):
    for vals in product((False, True), repeat=num_vars):
        ok = True
        for cl in clauses:
            if not any((vals[v - 1] if pos else (not vals[v - 1])) for v, pos in cl):
                ok = False
                break
        if ok:
            return vals
    return None


def make_witness(num_vars, alpha, w0, w_plus):
    order = ["H", "M"]
    for j in range(1, num_vars + 1):
        order.extend([f"p{j}", f"n{j}"])
    order.extend(["D", "E", "d", "L", "+"])
    prec_gt = total_prec_to_pairs(order)
    w = {"+": w_plus, "d": w0, "H": 1, "L": 1, "M": 2, "D": 3, "E": 1}
    for j in range(1, num_vars + 1):
        if alpha[j - 1]:
            w[f"p{j}"] = 3
            w[f"n{j}"] = 1
        else:
            w[f"p{j}"] = 1
            w[f"n{j}"] = 3
    return prec_gt, w


def run_suite_1():
    # Named SAT & UNSAT CNF instances (incl. m=0, empty clause, unit, 2-CNF, 3-CNF, repeated lits).
    cases = [
        ("empty_formula", 2, []),
        ("empty_clause", 1, [[]]),
        ("unit_sat", 1, [[(1, True)]]),
        ("unit_unsat", 1, [[(1, True)], [(1, False)]]),
        ("dup_lit_sat", 2, [[(1, True), (1, True), (2, False)], [(1, False), (2, False), (2, False)]]),
        ("xor_sat", 2, [[(1, True), (2, True)], [(1, False), (2, False)]]),
        ("all_2_unsat", 2, [[(1, True), (2, True)], [(1, True), (2, False)], [(1, False), (2, True)], [(1, False), (2, False)]]),
        ("3sat_sat", 3, [[(1, True), (2, False), (3, True)], [(1, False), (2, False), (3, False)], [(1, True), (2, True), (3, False)]]),
        ("3sat_unsat", 3, [[(a, sa), (b, sb), (c, sc)] for sa in (False, True) for sb in (False, True) for sc in (False, True) for a, b, c in [(1, 2, 3)]]),
    ]
    sat_checked = 0
    for name, nv, cls in cases:
        rules, syms, unary_syms, const_syms, ac_syms = build_trs(nv, cls)
        if cls and all(len(c) > 0 for c in cls):
            assert len(syms) == 2 * nv + 7
            assert len(rules) == 11 + 9 * nv + len(cls)
        for lhs, rhs in rules:
            assert is_ground(lhs) and is_ground(rhs)
        alpha = sat_bruteforce(nv, cls)
        if alpha is not None:
            for w0, wp in ((1, 0), (1, 1), (2, 0), (2, 3)):
                prec_gt, w = make_witness(nv, alpha, w0, wp)
                check_admissible_and_minimal(prec_gt, w, w0, syms, unary_syms, const_syms, ac_syms)
                for lhs, rhs in rules:
                    assert gt_steinbach(lhs, rhs, prec_gt, w, w0, ac_syms), (name, w0, wp, lhs, rhs)
            sat_checked += 1
        elif name == "empty_clause":
            prec_gt = total_prec_to_pairs(["H", "M", "p1", "n1", "D", "E", "d", "L", "+"])
            w = {"+": 0, "d": 1, "H": 1, "L": 1, "M": 2, "D": 3, "E": 1, "p1": 3, "n1": 1}
            assert not gt_steinbach(rules[0][0], rules[0][1], prec_gt, w, 1, ac_syms)
    print(f"SUITE 1 PASS: {len(cases)} named/edge CNF cases ({sat_checked} SAT verified across all 4 (w0,w+) modes)")


def run_suite_2():
    # Exhaustive converse check on base rules (B1)-(B11) and 1-variable rules (V1)-(V9) over small integer weights!
    rules_1, syms, unary_syms, const_syms, ac_syms = build_trs(1, [[(1, True)]])
    base_rules = rules_1[:11]
    var_rules = rules_1[11:20]
    d = app("d")

    # Test ALL precedence orderings consistent with base/var forced pairs and ALL weight tuples in ranges.
    # Base forced: H>L, H>M, H>D, H>E, M>D, M>E, all > +.
    # Test that NO weight assignment with w(D) <= w(E) or w(D) + w(E) != 2*w(M) or w(H) != w(L) satisfies base_rules!
    valid_base_count = 0
    bad_base_refuted = 0
    base_order_good = ["H", "M", "D", "E", "d", "L", "+"]
    base_syms = {"H", "M", "D", "E", "d", "L", "+"}
    base_un = {"H", "M", "D", "E", "L"}
    base_prec = total_prec_to_pairs(base_order_good)
    # Also test violating precedences: M swapped with D, H swapped with L.
    for prec_list in (
        ["H", "M", "D", "E", "d", "L", "+"],
        ["H", "D", "M", "E", "d", "L", "+"],
        ["L", "M", "D", "E", "d", "H", "+"],
        ["H", "M", "E", "D", "d", "L", "+"],
    ):
        pg = total_prec_to_pairs(prec_list)
        for wh in (1, 2):
            for wl in (1, 2):
                for wm in (1, 2):
                    for wd in (1, 2, 3):
                        for we in (1, 2, 3):
                            w = {"+": 0, "d": 1, "H": wh, "L": wl, "M": wm, "D": wd, "E": we}
                            ok = all(gt_steinbach(a, b, pg, w, 1, ac_syms) for a, b in base_rules)
                            if ok:
                                assert wh == wl and wd + we == 2 * wm and wd > wm > we
                                assert ("H", "L") in pg and ("M", "D") in pg and ("M", "E") in pg
                                valid_base_count += 1
                            elif prec_list == base_order_good and wh == wl and wd + we == 2 * wm and wd == we:
                                bad_base_refuted += 1
    assert valid_base_count > 0 and bad_base_refuted > 0

    # Variable rules check: for fixed valid base weights w(H)=w(L)=1, w(M)=2, w(D)=3, w(E)=1,
    # check ALL (w(p1), w(n1)) in {0..4}^2 (incl. intermediate (2,2), (0,4), (1,2), etc.)!
    var_order = ["H", "M", "p1", "n1", "D", "E", "d", "L", "+"]
    vp = total_prec_to_pairs(var_order)
    valid_var_pairs = set()
    for wp1 in range(0, 5):
        for wn1 in range(0, 5):
            w = {"+": 0, "d": 1, "H": 1, "L": 1, "M": 2, "D": 3, "E": 1, "p1": wp1, "n1": wn1}
            if wp1 == 0 or wn1 == 0:
                # Violates admissibility because H > p1 and H > n1.
                continue
            if all(gt_steinbach(a, b, vp, w, 1, ac_syms) for a, b in base_rules + var_rules):
                valid_var_pairs.add((wp1, wn1))
    assert valid_var_pairs == {(3, 1), (1, 3)}, valid_var_pairs

    # Also test intermediate (2, 2) specifically with D > p1, D > n1 and p1 > D, n1 > D!
    for ord_test in (["H", "M", "p1", "n1", "D", "E", "d", "L", "+"], ["H", "M", "D", "p1", "n1", "E", "d", "L", "+"]):
        pg = total_prec_to_pairs(ord_test)
        w22 = {"+": 0, "d": 1, "H": 1, "L": 1, "M": 2, "D": 3, "E": 1, "p1": 2, "n1": 2}
        assert not gt_steinbach(
            app("+", app("p1", d), app("n1", d)),
            app("+", app("D", d), app("E", d)),
            pg, w22, 1, ac_syms,
        )

    print(
        f"SUITE 2 PASS: base_exhaustive(valid={valid_base_count}, equal_DE_refuted={bad_base_refuted}); "
        f"var_pairs={sorted(valid_var_pairs)} (exact {{(1,3),(3,1)}})"
    )


def run_suite_3():
    # 60 deterministic random 3-SAT formulas (n=3..5, m=2..14):
    # - if SAT, verify witness orients ALL rules for w+=0 and w+=1;
    # - if UNSAT, verify NO dichotomy weight assignment {w(D), w(E)} satisfies all clause rules
    #   even for arbitrary w(D) > w(E) >= 1 (here (1, 3) and (10, 17)).
    rng = random.Random(20261222)
    sat_cnt = 0
    unsat_cnt = 0
    for _ in range(60):
        nv = rng.randrange(3, 6)
        m = rng.randrange(2, 15)
        clauses = []
        for _ in range(m):
            k = rng.randrange(1, 4)
            cl = [(rng.randrange(1, nv + 1), bool(rng.randrange(2))) for _ in range(k)]
            clauses.append(cl)
        rules, syms, unary_syms, const_syms, ac_syms = build_trs(nv, clauses)
        alpha = sat_bruteforce(nv, clauses)
        if alpha is not None:
            sat_cnt += 1
            for wp in (0, 1):
                pg, w = make_witness(nv, alpha, 1, wp)
                check_admissible_and_minimal(pg, w, 1, syms, unary_syms, const_syms, ac_syms)
                for lhs, rhs in rules:
                    assert gt_steinbach(lhs, rhs, pg, w, 1, ac_syms)
        else:
            unsat_cnt += 1
            for we, wm, wd in ((1, 2, 3), (10, 14, 18)):
                assert 2 * wm == we + wd
                # Verify no dichotomy assignment satisfies all clause rules.
                for vals in product((False, True), repeat=nv):
                    w = {"+": 0, "d": 1, "H": 1, "L": 1, "M": wm, "D": wd, "E": we}
                    for j in range(1, nv + 1):
                        w[f"p{j}"] = wd if vals[j - 1] else we
                        w[f"n{j}"] = we if vals[j - 1] else wd
                    # At least one clause rule must fail strictly in weight (w(LHS) < w(RHS)).
                    assert any(term_weight(lhs, w) < term_weight(rhs, w) for lhs, rhs in rules[11 + 9 * nv :])
    assert sat_cnt > 0 and unsat_cnt > 0

    # Monotonicity sanity check for NP membership: extending a partial precedence to a total one preserves >_S.
    ac_syms = {"+"}
    d = app("d")
    w = {"+": 0, "d": 1, "H": 1, "L": 1, "M": 2, "D": 3, "E": 1, "p1": 3, "n1": 1}
    partial = {("H", "L"), ("H", "M"), ("H", "D"), ("H", "E"), ("H", "p1"), ("H", "n1"), ("M", "D"), ("M", "E"), ("p1", "D"), ("n1", "D")}
    tot = total_prec_to_pairs(["H", "M", "p1", "n1", "D", "E", "d", "L", "+"])
    assert partial <= tot
    rules, syms, unary_syms, const_syms, _ = build_trs(1, [[(1, True)]])
    check_admissible_and_minimal(partial, w, 1, syms, unary_syms, const_syms, ac_syms)
    check_admissible_and_minimal(tot, w, 1, syms, unary_syms, const_syms, ac_syms)
    for lhs, rhs in rules:
        assert gt_steinbach(lhs, rhs, partial, w, 1, ac_syms)
        assert gt_steinbach(lhs, rhs, tot, w, 1, ac_syms)

    print(f"SUITE 3 PASS: 60 random CNF instances (sat={sat_cnt}, unsat={unsat_cnt}) + partial->total monotonicity check")


def run_suite_4():
    # Regression checks for Part 1 (NP membership) when |F_AC| >= 2 and when F \ F_AC = empty.
    d = app("d")
    ac2 = {"+", "*"}

    # 1. Counterexample with |F_AC| = 2 and w(+) = w(*) = 0: {+(d, d) -> *(d, d)} is UNORIENTABLE.
    syms_1 = {"+", "*", "d"}
    prec_valid = maximal_steinbach_prec(["d"], ac2)
    w_zero = {"+": 0, "*": 0, "d": 1}
    check_admissible_and_minimal(prec_valid, w_zero, 1, syms_1, set(), {"d"}, ac2)
    assert ("+", "*") not in prec_valid and ("*", "+") not in prec_valid
    assert not gt_steinbach(app("+", d, d), app("*", d, d), prec_valid, w_zero, 1, ac2)
    assert not gt_steinbach(app("*", d, d), app("+", d, d), prec_valid, w_zero, 1, ac2)

    # Confirm an invalid total precedence on all of F (d > + > *) fails AC minimality
    # even though it would falsely orient +(d, d) -> *(d, d).
    prec_bad = total_prec_to_pairs(["d", "+", "*"])
    assert gt_steinbach(app("+", d, d), app("*", d, d), prec_bad, w_zero, 1, ac2)
    caught = False
    try:
        check_admissible_and_minimal(prec_bad, w_zero, 1, syms_1, set(), {"d"}, ac2)
    except AssertionError:
        caught = True
    assert caught

    # 2. Unrestricted-AC-weight version: (B1)-(B2) + H(+(d,d)) -> L(*(d,d)) + H(*(d,d)) -> L(+(d,d)) + +(d,d) -> *(d,d)
    #    forces w(H) = w(L) and w(+) = w(*), so +(d, d) -> *(d, d) is unorientable under EVERY valid Steinbach prec.
    syms_2 = {"+", "*", "d", "H", "L"}
    un_2 = {"H", "L"}
    rules_2 = [
        (chain_unary(["H", "L", "L"], d), chain_unary(["L", "H", "H"], d)),
        (chain_unary(["H", "H"], d), chain_unary(["L", "L"], d)),
        (app("H", app("+", d, d)), app("L", app("*", d, d))),
        (app("H", app("*", d, d)), app("L", app("+", d, d))),
        (app("+", d, d), app("*", d, d)),
    ]
    non_ac_orders = [
        ["H", "d", "L"], ["H", "L", "d"], ["d", "H", "L"],
        ["d", "L", "H"], ["L", "H", "d"], ["L", "d", "H"],
    ]
    for order in non_ac_orders:
        pg = maximal_steinbach_prec(order, ac2)
        for wp in range(4):
            for wm in range(4):
                w = {"+": wp, "*": wm, "d": 1, "H": 1, "L": 1}
                check_admissible_and_minimal(pg, w, 1, syms_2, un_2, {"d"}, ac2)
                assert not all(gt_steinbach(a, b, pg, w, 1, ac2) for a, b in rules_2)

    # 3. Monotonicity with |F_AC| = 2: partial AC-minimal precedence extends to maximal_steinbach_prec.
    partial_2 = {("H", "L")}
    ext_2 = maximal_steinbach_prec(["H", "d", "L"], ac2)
    assert partial_2 <= ext_2
    w_ok = {"+": 0, "*": 0, "d": 1, "H": 1, "L": 1}
    check_admissible_and_minimal(partial_2, w_ok, 1, syms_2, un_2, {"d"}, ac2)
    check_admissible_and_minimal(ext_2, w_ok, 1, syms_2, un_2, {"d"}, ac2)
    for lhs, rhs in rules_2[:4]:
        assert gt_steinbach(lhs, rhs, partial_2, w_ok, 1, ac2)
        assert gt_steinbach(lhs, rhs, ext_2, w_ok, 1, ac2)

    # 4. Degenerate case F \ F_AC = empty: maximal Steinbach precedence is empty and admissible.
    prec_empty = maximal_steinbach_prec([], ac2)
    assert prec_empty == set()
    check_admissible_and_minimal(prec_empty, {"+": 0, "*": 0}, 1, ac2, set(), set(), ac2)

    print("SUITE 4 PASS: |F_AC|=2 soundness regression (w_AC=0 & unrestricted), monotonicity, and F\\F_AC=empty verified")


def main():
    run_suite_1()
    run_suite_2()
    run_suite_3()
    run_suite_4()
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
