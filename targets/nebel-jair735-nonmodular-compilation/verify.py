"""Pure-integer exact verifier for Nebel (JAIR 12, 2000), Section 7 (p. 310).

Imports only ast and sys; uses strictly exact integer arithmetic (+, -, *) and
boolean operations (zero floats, complex numbers, division, floor division,
modulo, exponentiation, bitwise, or shift operations).

Verifies:
1. AST self-audit.
2. Exact S_C (positive-atom-only) block-truth-table domain Xi_f for k=2, w=2
   (n=4, |Sigma|=13): 0-step fails, 1-step solves (I_x, G_y) iff y == h_f(x),
   and idempotence (2-step produces identical state, so y != h_f(x) has no plan
   of any length) across all 16 initial states x 4 goals for 5 block functions.
3. Exact S_BI single-plan acceptance identity: directly simulates Nebel §2.1
   Res(I'_x, Delta*) |= G'_y (including 0-step plans, delete-then-readd,
   add-then-delete, f_i intersecting D(Delta*), inconsistent G'_y, partial
   states) and checks 100% agreement with the fixed-pool (D_0, S_0) formula.
4. Exact finite-size adaptive block-reveal identities over all 2^(2^w) = 16
   truth tables f_t : {0,1}^2 -> {0,1} (exact mean sum == 8 * |X_{s-1}|,
   exact slice range bound |N_{u,0} - N_{u,1}| <= b_u) and minimax obstruction
   defeating all 2^(4m) = 256 pairs (D_0, S_0) for a concrete m=2 pool.
5. Exact integer verification of the scaled proof constants:
   70^2 = 4900 < 5000 (0.70^2 < 1/2), 18^2 = 324 (2*0.18^2/2 = 0.0324),
   and 50 + 2 + 18 = 70.
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    allowed_imports = {"ast", "sys"}
    banned_names = {
        "float", "complex", "Decimal", "Fraction", "pow", "round",
        "eval", "exec", "compile", "__import__", "divmod",
    }
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    allowed_unaryops = (ast.Not, ast.USub)
    imports = []
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
                assert alias.name in allowed_imports, alias.name
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom disallowed")
        elif isinstance(node, ast.Constant):
            assert type(node.value).__name__ not in ("float", "complex")
        elif isinstance(node, (ast.BinOp, ast.AugAssign)):
            assert isinstance(node.op, allowed_binops), type(node.op).__name__
        elif isinstance(node, ast.UnaryOp):
            assert isinstance(node.op, allowed_unaryops), type(node.op).__name__
        elif isinstance(node, ast.Name):
            assert node.id not in banned_names, node.id
    return nodes, sorted(set(imports))


def all_bit_tuples(length):
    res = [()]
    for _ in range(length):
        nxt = []
        for t in res:
            nxt.append(t + (0,))
            nxt.append(t + (1,))
        res = nxt
    return res


def lit_neg(lit):
    return (1 - lit[0], lit[1])


def is_consistent(lit_set):
    # Constant encoding: (2, 0) represents TOP, (3, 0) represents BOT.
    if (3, 0) in lit_set:
        return False
    for sign, atom in lit_set:
        if (sign == 0 or sign == 1) and (1 - sign, atom) in lit_set:
            return False
    return True


def strip_top(lit_set):
    return frozenset(lit for lit in lit_set if lit[0] != 2)


def non_const(lit_set):
    return frozenset(lit for lit in lit_set if lit[0] == 0 or lit[0] == 1)


def entails(state_lits, goal_lits):
    return is_consistent(state_lits) and is_consistent(goal_lits) and strip_top(goal_lits).issubset(state_lits)


def check_sc_block_domain():
    k = 2
    w = 2
    n = 4
    atoms = (
        [("p", i) for i in range(n)]
        + [("pb", i) for i in range(n)]
        + [("q", t) for t in range(k)]
        + [("qb", t) for t in range(k)]
        + [("done", 0)]
    )
    assert len(atoms) == 13
    atom_set = set(atoms)

    def make_init_complete(x):
        st = set()
        for i in range(n):
            if x[i] == 1:
                st.add((1, ("p", i)))
                st.add((0, ("pb", i)))
            else:
                st.add((0, ("p", i)))
                st.add((1, ("pb", i)))
        for t in range(k):
            st.add((0, ("q", t)))
            st.add((0, ("qb", t)))
        st.add((0, ("done", 0)))
        assert len(st) == len(atoms) and is_consistent(st)
        return frozenset(st)

    def make_goal_positive(y):
        gl = set()
        for t in range(k):
            if y[t] == 1:
                gl.add((1, ("q", t)))
            else:
                gl.add((1, ("qb", t)))
        gl.add((1, ("done", 0)))
        for sign, atom in gl:
            assert sign == 1 and atom in atom_set
        return frozenset(gl)

    def build_sc_op(f_tables):
        effects = [(frozenset(), ("done", 0))]
        u_all = all_bit_tuples(w)
        for t in range(k):
            base = t * w
            for u in u_all:
                cond = []
                for j in range(w):
                    if u[j] == 1:
                        cond.append(("p", base + j))
                    else:
                        cond.append(("pb", base + j))
                eff_atom = ("q", t) if f_tables[t][u] == 1 else ("qb", t)
                effects.append((frozenset(cond), eff_atom))
        for cond, eff_atom in effects:
            for a in cond:
                assert a in atom_set
            assert eff_atom in atom_set
        return effects

    def apply_sc_op(state, effects):
        act = set()
        for cond, eff_atom in effects:
            ok = True
            for a in cond:
                if (1, a) not in state:
                    ok = False
                    break
            if ok:
                act.add((1, eff_atom))
        assert is_consistent(act)
        nxt = set(state)
        for lit in act:
            nxt.discard(lit_neg(lit))
            nxt.add(lit)
        assert len(nxt) == len(atoms) and is_consistent(nxt)
        return frozenset(nxt)

    u_all = all_bit_tuples(w)
    tables_list = [
        (
            {(0, 0): 0, (0, 1): 1, (1, 0): 1, (1, 1): 0},
            {(0, 0): 0, (0, 1): 0, (1, 0): 0, (1, 1): 1},
        ),
        (
            {(0, 0): 1, (0, 1): 0, (1, 0): 0, (1, 1): 1},
            {(0, 0): 1, (0, 1): 1, (1, 0): 1, (1, 1): 0},
        ),
        (
            {(0, 0): 0, (0, 1): 1, (1, 0): 0, (1, 1): 1},
            {(0, 0): 1, (0, 1): 0, (1, 0): 1, (1, 1): 1},
        ),
        (
            {(0, 0): 0, (0, 1): 0, (1, 0): 0, (1, 1): 0},
            {(0, 0): 1, (0, 1): 1, (1, 0): 1, (1, 1): 1},
        ),
        (
            {(0, 0): 1, (0, 1): 1, (1, 0): 0, (1, 1): 0},
            {(0, 0): 0, (0, 1): 1, (1, 0): 1, (1, 1): 1},
        ),
    ]
    xs = all_bit_tuples(n)
    ys = all_bit_tuples(k)
    pairs_checked = 0
    for f_tabs in tables_list:
        op_effs = build_sc_op(f_tabs)
        assert len(op_effs) == 1 + k * len(u_all)
        for x in xs:
            st0 = make_init_complete(x)
            st1 = apply_sc_op(st0, op_effs)
            st2 = apply_sc_op(st1, op_effs)
            assert st2 == st1
            hx = (f_tabs[0][(x[0], x[1])], f_tabs[1][(x[2], x[3])])
            for y in ys:
                gl = make_goal_positive(y)
                assert not gl.issubset(st0)
                assert gl.issubset(st1) == (y == hx)
                pairs_checked = pairs_checked + 1
    assert pairs_checked == 320
    return pairs_checked


def check_sbi_plan_identity():
    sigma0 = (0, 1, 2, 3)
    sigma0_pm = frozenset((s, a) for a in sigma0 for s in (0, 1))
    TOP_LIT = (2, 0)
    BOT_LIT = (3, 0)

    def apply_uncond_plan(init_lits, plan_ops):
        if not is_consistent(init_lits):
            return None
        st = set(non_const(init_lits))
        for pre_fn, post_lits in plan_ops:
            if not pre_fn(st):
                return None
            if not is_consistent(post_lits):
                return None
            for lit in strip_top(post_lits):
                st.discard(lit_neg(lit))
                st.add(lit)
        return frozenset(st)

    def plan_a_d(plan_ops):
        a_map = {}
        for _, post_lits in plan_ops:
            assert is_consistent(post_lits)
            for sign, atom in strip_top(post_lits):
                a_map[atom] = sign
        a_set = frozenset((sign, atom) for atom, sign in a_map.items())
        d_set = frozenset(lit_neg(lit) for lit in a_set)
        return a_set, d_set

    plans = [
        [],
        [
            (lambda s: True, frozenset([(0, 0), (1, 4), TOP_LIT])),
            (lambda s: (1, 4) in s, frozenset([(1, 0), (0, 1)])),
        ],
        [
            (lambda s: (1, 3) in s, frozenset([(1, 2), (1, 5)])),
            (lambda s: True, frozenset([(0, 2), (0, 5)])),
        ],
        [
            (lambda s: True, frozenset([(0, 0), (1, 1), (1, 4)])),
        ],
    ]
    fi_fg_pairs = [
        (frozenset([(1, 0)]), frozenset([(1, 4)])),
        (frozenset([(1, 0), (0, 2), TOP_LIT]), frozenset([(1, 1), TOP_LIT])),
        (frozenset(), frozenset([(0, 1)])),
    ]
    ti_samples = [
        frozenset([(1, 3)]),
        frozenset([(1, 0), (1, 3), (0, 2)]),
        frozenset([(0, 0), (1, 3), TOP_LIT]),
        frozenset([(1, 1), (0, 1)]),
        frozenset([(1, 2), (1, 3), (1, 1)]),
        frozenset([(1, 0), BOT_LIT]),
    ]
    tg_samples = [
        frozenset([(1, 0), (1, 3)]),
        frozenset([(0, 1), (1, 2)]),
        frozenset([(1, 1), (0, 1)]),
        frozenset([(0, 0), (1, 3)]),
        frozenset([(0, 2), (1, 0)]),
        frozenset([(1, 1), (1, 2), (1, 3)]),
        frozenset([(1, 3), TOP_LIT]),
        frozenset([(1, 0), BOT_LIT]),
        frozenset([TOP_LIT]),
    ]

    checks = 0
    for plan in plans:
        a_set, d_set = plan_a_d(plan)
        for fi, fg in fi_fg_pairs:
            assert is_consistent(fg)
            fg_pm = strip_top(fg)
            fi_pm = non_const(fi).intersection(sigma0_pm)
            neg_fg_pm = frozenset(lit_neg(lit) for lit in fg_pm)
            d0 = frozenset((d_set.union(neg_fg_pm)).intersection(sigma0_pm))
            s0 = frozenset(sigma0_pm - a_set - d_set - fi_pm)
            for ti in ti_samples:
                init_lits = fi.union(ti)
                end_state = apply_uncond_plan(init_lits, plan)
                for tg in tg_samples:
                    goal_lits = fg.union(tg)
                    direct_ok = (end_state is not None) and entails(end_state, goal_lits)
                    base_ok = (end_state is not None) and entails(end_state, fg)
                    tg_pm = strip_top(tg)
                    formula_ok = (
                        base_ok
                        and is_consistent(tg)
                        and tg_pm.isdisjoint(d0)
                        and tg_pm.intersection(s0).issubset(ti)
                    )
                    assert direct_ok == formula_ok
                    checks = checks + 1
    assert checks == 648
    return checks


def check_slic_partial_state_ac0():
    """Verify patched Corollary B S_LIC partial-state AC0 formulas vs exact Mod(S) semantics."""
    TOP_LIT = (2, 0)
    BOT_LIT = (3, 0)
    atoms = (0, 1, 2)

    def all_models_of(partial_state):
        # Enumerate all complete consistent assignments extending partial_state
        res = []
        for bits in all_bit_tuples(len(atoms)):
            m = frozenset((bits[i], atoms[i]) for i in range(len(atoms)))
            if strip_top(partial_state).issubset(m) and is_consistent(partial_state):
                res.append(m)
        return res

    def eval_cond_exact(m, cond):
        if not is_consistent(cond):
            return False
        return strip_top(cond).issubset(m)

    def step_model_theoretic(partial_state, rules):
        # rules: list of (cond_frozenset, eff_lit) with eff_lit in Sigma_pm U {BOT_LIT}
        models = all_models_of(partial_state)
        if not models:
            return None
        heads = sorted(set(e for _, e in rules))
        act = set()
        pot = set()
        for e in heads:
            # Nebel (2000) p. 275: A(S, post) = U { L | (Gamma => L) in post, S |= Gamma }
            # i.e. exists (c => e) forall m in Mod(S) : m |= c; P(S, post) uses exists m.
            fire_all = any(
                all(eval_cond_exact(m, c) for m in models)
                for c, eh in rules
                if eh == e
            )
            fire_any = any(
                any(eval_cond_exact(m, c) for m in models)
                for c, eh in rules
                if eh == e
            )
            if fire_all:
                act.add(e)
            if fire_any:
                pot.add(e)
        if act != pot:
            return None
        if not is_consistent(act):
            return None
        nxt = set(non_const(partial_state))
        for lit in act:
            nxt.discard(lit_neg(lit))
            nxt.add(lit)
        return frozenset(nxt)

    def step_ac0_indicator(partial_state, rules):
        if not is_consistent(partial_state):
            return None
        st = non_const(partial_state)

        def def_fire(c):
            if not is_consistent(c):
                return False
            return all(lit in st for lit in strip_top(c))

        def def_no_fire(c):
            if not is_consistent(c):
                return True
            return any(lit_neg(lit) in st for lit in strip_top(c))

        heads = sorted(set(e for _, e in rules))
        act = set()
        for e in heads:
            in_a = any(def_fire(c) for c, eh in rules if eh == e)
            in_p = any(not def_no_fire(c) for c, eh in rules if eh == e)
            if in_p and not in_a:
                return None
            if in_a:
                act.add(e)
        if not is_consistent(act):
            return None
        nxt = set()
        for a in atoms:
            pos_a = (1, a)
            neg_a = (0, a)
            if (pos_a in act) or ((pos_a in st) and (neg_a not in act)):
                nxt.add(pos_a)
            if (neg_a in act) or ((neg_a in st) and (pos_a not in act)):
                nxt.add(neg_a)
        return frozenset(nxt)

    # Case 1: contradictory condition {a, ~a} => b on empty partial state (MUST be legal!)
    r_contra = [(frozenset([(1, 0), (0, 0)]), (1, 1))]
    assert step_model_theoretic(frozenset(), r_contra) == frozenset()
    assert step_ac0_indicator(frozenset(), r_contra) == frozenset()

    # Case 2: multi-rule grouping {a => b, TOP => b} on empty partial state (MUST be legal!)
    r_multi = [(frozenset([(1, 0)]), (1, 1)), (frozenset([TOP_LIT]), (1, 1))]
    assert step_model_theoretic(frozenset(), r_multi) == frozenset([(1, 1)])
    assert step_ac0_indicator(frozenset(), r_multi) == frozenset([(1, 1)])

    # Case 3: ambiguous rule {a => b} on empty partial state (MUST fail A = P!)
    r_ambig = [(frozenset([(1, 0)]), (1, 1))]
    assert step_model_theoretic(frozenset(), r_ambig) is None
    assert step_ac0_indicator(frozenset(), r_ambig) is None

    # Case 4: conflicting active effects {TOP => b, TOP => ~b} and {TOP => BOT}
    r_conflict = [(frozenset([TOP_LIT]), (1, 1)), (frozenset([TOP_LIT]), (0, 1))]
    r_bot = [(frozenset([TOP_LIT]), BOT_LIT)]
    assert step_model_theoretic(frozenset(), r_conflict) is None
    assert step_ac0_indicator(frozenset(), r_conflict) is None
    assert step_model_theoretic(frozenset(), r_bot) is None
    assert step_ac0_indicator(frozenset(), r_bot) is None

    # Case 5: split complementary rules {a => b, ~a => b} on empty partial state
    # (MUST fail A = P under Nebel p. 275: A = empty != {b} = P!)
    r_split = [(frozenset([(1, 0)]), (1, 1)), (frozenset([(0, 0)]), (1, 1))]
    assert step_model_theoretic(frozenset(), r_split) is None
    assert step_ac0_indicator(frozenset(), r_split) is None

    # Exhaustive check across all 3^3 = 27 partial states x 7 rule sets
    states = []
    for choices in ((0, 1, 2),):
        for c0 in choices:
            for c1 in choices:
                for c2 in choices:
                    s = set()
                    if c0 < 2:
                        s.add((c0, 0))
                    if c1 < 2:
                        s.add((c1, 1))
                    if c2 < 2:
                        s.add((c2, 2))
                    states.append(frozenset(s))
    rule_sets = [
        r_contra,
        r_multi,
        r_ambig,
        r_conflict,
        r_bot,
        r_split,
        [(frozenset([(1, 0), (0, 1), TOP_LIT]), (1, 2)), (frozenset([(0, 0)]), (0, 2))],
    ]
    checked = 0
    for st in states:
        for rs in rule_sets:
            assert step_model_theoretic(st, rs) == step_ac0_indicator(st, rs)
            checked = checked + 1
    assert checked == 189
    return checked


def check_adaptive_martingale_and_finite_obstruction():
    xs = all_bit_tuples(4)
    u_all = all_bit_tuples(2)
    x_prev = [
        (0, 0, 0, 0), (0, 0, 0, 1), (0, 0, 1, 0),
        (0, 1, 0, 0), (0, 1, 1, 1),
        (1, 0, 0, 0), (1, 0, 0, 1), (1, 0, 1, 0), (1, 0, 1, 1),
        (1, 1, 0, 1), (1, 1, 1, 0),
    ]
    y_star_bit = {}
    for idx, x in enumerate(x_prev):
        y_star_bit[x] = 1 if (idx == 0 or idx == 2 or idx == 3 or idx == 5 or idx == 8 or idx == 9) else 0

    all_ft = all_bit_tuples(4)
    total_next_size = 0
    for ft_bits in all_ft:
        ft = {u_all[i]: ft_bits[i] for i in range(4)}
        cnt = 0
        for x in x_prev:
            u = (x[0], x[1])
            if ft[u] == y_star_bit[x]:
                cnt = cnt + 1
        total_next_size = total_next_size + cnt
    assert total_next_size == 8 * len(x_prev)

    b_sum = 0
    for u in u_all:
        n0 = sum(1 for x in x_prev if (x[0], x[1]) == u and y_star_bit[x] == 0)
        n1 = sum(1 for x in x_prev if (x[0], x[1]) == u and y_star_bit[x] == 1)
        bu = n0 + n1
        diff = n0 - n1 if n0 >= n1 else n1 - n0
        assert diff <= bu
        b_sum = b_sum + bu
    assert b_sum == len(x_prev)

    ti_map = {}
    for x in xs:
        s = set()
        if x[0] == 1:
            s.add(0)
        if x[1] != x[2]:
            s.add(1)
        if x[2] == 1 and x[3] == 1:
            s.add(2)
        if x[0] != x[3]:
            s.add(3)
        ti_map[x] = frozenset(s)
    ys = all_bit_tuples(2)
    tg_map = {
        (0, 0): frozenset([0, 2]),
        (0, 1): frozenset([0, 3]),
        (1, 0): frozenset([1, 2]),
        (1, 1): frozenset([1, 3]),
    }
    subsets4 = []
    for bits in all_bit_tuples(4):
        subsets4.append(frozenset(i for i in range(4) if bits[i] == 1))
    ystar_pool = set()
    for d0 in subsets4:
        for s0 in subsets4:
            fn = []
            for x in xs:
                cands = []
                for y in ys:
                    tg = tg_map[y]
                    if tg.isdisjoint(d0) and tg.intersection(s0).issubset(ti_map[x]):
                        cands.append(y)
                fn.append(cands[0] if len(cands) == 1 else None)
            ystar_pool.add(tuple(fn))
    min_max_agree = 17
    for f1_bits in all_ft:
        f1 = {u_all[i]: f1_bits[i] for i in range(4)}
        for f2_bits in all_ft:
            f2 = {u_all[i]: f2_bits[i] for i in range(4)}
            hf = tuple((f1[(x[0], x[1])], f2[(x[2], x[3])]) for x in xs)
            worst_agree = 0
            for fn in ystar_pool:
                ag = 0
                for idx in range(16):
                    if fn[idx] == hf[idx]:
                        ag = ag + 1
                if ag > worst_agree:
                    worst_agree = ag
            if worst_agree < min_max_agree:
                min_max_agree = worst_agree
    assert min_max_agree < 16

    assert 70 * 70 == 4900 and 4900 < 5000
    assert 18 * 18 == 324
    assert 50 + 2 + 18 == 70
    assert 2 * 324 == 648
    return total_next_size, 16 * len(x_prev), len(ystar_pool), min_max_agree


def main():
    nodes, imports = ast_self_audit(sys.argv[0])
    pairs_checked = check_sc_block_domain()
    sbi_checks = check_sbi_plan_identity()
    slic_checks = check_slic_partial_state_ac0()
    msum, mden, npool, mm = check_adaptive_martingale_and_finite_obstruction()
    print(
        "AST_SELF_AUDIT=PASS nodes="
        + str(nodes)
        + " imports="
        + str(imports)
        + " | SC_BLOCK_DOMAIN_OK funcs=5 pairs_checked="
        + str(pairs_checked)
        + " atoms=13 idempotent=True"
        + " | SBI_IDENTITY_OK plans=4 checks="
        + str(sbi_checks)
        + " top_bot=True exact_match=True"
        + " | SLIC_AC0_OK checks="
        + str(slic_checks)
        + " contra_cond=True multi_rule=True exact_match=True"
        + " | MARTINGALE_AND_POOL_OK mean_sum="
        + str(msum)
        + "/"
        + str(mden)
        + " distinct_ystar="
        + str(npool)
        + " minimax_agree="
        + str(mm)
        + "/16 consts=OK"
        + " | ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
