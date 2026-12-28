"""Exact pure-stdlib verifier for targets/avron-lahav-lmcs2010-constructive-connectives.

Zero floats, complex numbers, division, modulo, exponentiation, bitwise, or shift ops.
Verifies:
  CHECK_1: AST self-audit of this file.
  CHECK_2: Exact Herbrand-bounded coherence checker for (n, k)-ary canonical systems
           (standard forall/exists, bounded forall/exists, weak forall^w / exists~,
           AZ2008 clashing-constant counterexample with/without renaming, AZ2008 (1,2)-ary Q,
           mixed hard/soft incoherent (2,1)-ary pair, and Herbrand-bound ablation).
  CHECK_3: Exhaustive expanding-domain Kripke-style legality, rule-effect equivalence,
           strict non-determinism (forall^w, exists~), and CD / Markov separations.
  CHECK_4: Strong-consistency separation at k=1 (propositional holds, atomic fails).
  CHECK_5: Relational vs. distributional semantics at k=2 (AZ2008 §5 example).
  CHECK_6: Exhaustive soundness check + local-domain negative ablation.
  CHECK_7: First-order LJ validities & quantifier-shift countermodel.
  CHECK_8: Term congruence (~_a) with function symbol and constant on expanding domains.
"""

import ast
import sys


# ---------------------------------------------------------------------------
# CHECK_1: AST self-audit
# ---------------------------------------------------------------------------

def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    allowed_imports = {"ast", "sys"}
    forbidden_binops = (
        ast.Div, ast.FloorDiv, ast.Mod, ast.Pow,
        ast.BitOr, ast.BitAnd, ast.BitXor, ast.LShift, ast.RShift,
    )
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError("forbidden import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("forbidden import-from")
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ in {"float", "complex"}:
                raise AssertionError("forbidden numeric constant")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, forbidden_binops):
            raise AssertionError("forbidden binop: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, forbidden_binops):
            raise AssertionError("forbidden augassign: " + type(node.op).__name__)
        elif isinstance(node, ast.Name) and node.id in {"fl" + "oat", "com" + "plex", "ev" + "al", "ex" + "ec"}:
            raise AssertionError("forbidden name: " + node.id)
    print("AST_SELF_AUDIT=PASS nodes=" + str(nodes))


# ---------------------------------------------------------------------------
# Representation of canonical rules over L^n_k(Con)
#   term   = ("c", name) | ("v", name)
#   atom   = (pred_idx, (term_1, ..., term_k))   # 1-indexed pred_idx in 1..n
#   clause = (frozenset(lhs_atoms), tuple() or (rhs_atom,))
#   right_rule = (n, k, tuple(hard_clauses))
#   left_rule  = (n, k, tuple(hard_clauses), tuple(soft_clauses))
# ---------------------------------------------------------------------------

def term_consts(clauses):
    out = set()
    for lhs, rhs in clauses:
        for _, args in list(lhs) + list(rhs):
            for kind, name in args:
                if kind == "c":
                    out.add(name)
    return sorted(out)


def term_vars(clauses):
    out = set()
    for lhs, rhs in clauses:
        for _, args in list(lhs) + list(rhs):
            for kind, name in args:
                if kind == "v":
                    out.add(name)
    return sorted(out)


def rename_clauses(clauses, c_map, v_map):
    def r_atom(atom):
        pi, args = atom
        nargs = []
        for kind, name in args:
            if kind == "c":
                nargs.append(("c", c_map[name]))
            else:
                nargs.append(("v", v_map[name]))
        return (pi, tuple(nargs))

    out = []
    for lhs, rhs in clauses:
        nlhs = frozenset(r_atom(a) for a in lhs)
        nrhs = tuple(r_atom(a) for a in rhs)
        out.append((nlhs, nrhs))
    return tuple(out)


def rnm_union(clauses1, clauses2):
    c1 = set(term_consts(clauses1))
    v1 = set(term_vars(clauses1))
    c2 = term_consts(clauses2)
    v2 = term_vars(clauses2)
    used_c = set(c1).union(c2)
    used_v = set(v1).union(v2)
    c_map = {}
    idx = 0
    for c in c2:
        if c in c1:
            while ("__rc" + str(idx)) in used_c:
                idx = idx + 1
            fresh = "__rc" + str(idx)
            idx = idx + 1
            c_map[c] = fresh
            used_c.add(fresh)
        else:
            c_map[c] = c
    v_map = {}
    idx = 0
    for v in v2:
        if v in v1:
            while ("__rv" + str(idx)) in used_v:
                idx = idx + 1
            fresh = "__rv" + str(idx)
            idx = idx + 1
            v_map[v] = fresh
            used_v.add(fresh)
        else:
            v_map[v] = v
    return tuple(clauses1) + rename_clauses(clauses2, c_map, v_map)


def all_tuples(items, length):
    res = [()]
    i = 0
    while i < length:
        nxt = []
        for t in res:
            for x in items:
                nxt.append(t + (x,))
        res = nxt
        i = i + 1
    return res


def clause_holds(clause, pred_tables, c_val, v_val):
    lhs, rhs = clause
    for pi, args in lhs:
        key = []
        for kind, name in args:
            key.append(c_val[name] if kind == "c" else v_val[name])
        if not pred_tables[pi][tuple(key)]:
            return True
    if len(rhs) == 0:
        return False
    pi, args = rhs[0]
    key = []
    for kind, name in args:
        key.append(c_val[name] if kind == "c" else v_val[name])
    return bool(pred_tables[pi][tuple(key)])


def find_classical_model(n, k, clauses, max_dom_override=None):
    """Decide classical satisfiability over nonempty domains <= max(1, |Con(clauses)|).

    Returns (domain_size, pred_tables, c_val) if satisfiable, else None.
    """
    consts = term_consts(clauses)
    vars_ = term_vars(clauses)
    for lhs, rhs in clauses:
        if len(lhs) == 0 and len(rhs) == 0:
            return None
    dom_bound = max(1, len(consts))
    if max_dom_override is not None:
        dom_bound = max_dom_override

    d_size = 1
    while d_size <= dom_bound:
        dom = list(range(d_size))
        arg_tuples = all_tuples(dom, k)
        # Symmetry break: assign consts[0] = 0 if non-empty
        if len(consts) == 0:
            c_assigns = [{}]
        else:
            tail_assigns = all_tuples(dom, len(consts) - 1)
            c_assigns = []
            for ta in tail_assigns:
                cm = {consts[0]: 0}
                idx = 1
                while idx < len(consts):
                    cm[consts[idx]] = ta[idx - 1]
                    idx = idx + 1
                c_assigns.append(cm)

        # Backtrack over ground-instantiated clauses as propositional unit/SAT constraints
        for c_val in c_assigns:
            if len(vars_) == 0:
                v_assigns = [{}]
            else:
                v_tuples = all_tuples(dom, len(vars_))
                v_assigns = []
                for vt in v_tuples:
                    vm = {}
                    idx = 0
                    while idx < len(vars_):
                        vm[vars_[idx]] = vt[idx]
                        idx = idx + 1
                    v_assigns.append(vm)

            ground = []
            dead = False
            for lhs, rhs in clauses:
                for v_val in v_assigns:
                    gl = []
                    for pi, args in lhs:
                        key = tuple(c_val[name] if kind == "c" else v_val[name] for kind, name in args)
                        gl.append((pi, key))
                    gr = []
                    for pi, args in rhs:
                        key = tuple(c_val[name] if kind == "c" else v_val[name] for kind, name in args)
                        gr.append((pi, key))
                    # tautology check
                    gset = set(gl)
                    if len(gr) == 1 and gr[0] in gset:
                        continue
                    if len(gset) == 0 and len(gr) == 0:
                        dead = True
                        break
                    ground.append((tuple(sorted(gset)), tuple(gr)))
                if dead:
                    break
            if dead:
                continue

            sol = solve_prop_horn(ground)
            if sol is not None:
                pred_tables = {}
                pi = 1
                while pi <= n:
                    tbl = {}
                    for at in arg_tuples:
                        tbl[at] = sol.get((pi, at), False)
                    pred_tables[pi] = tbl
                    pi = pi + 1
                return (d_size, pred_tables, c_val)
        d_size = d_size + 1
    return None


def solve_prop_horn(ground_clauses):
    """Exact polynomial solver for non-strict single-conclusion Horn clauses!"""
    # Unit propagation for definite clauses with empty lhs:
    assign = {}
    changed = True
    while changed:
        changed = False
        for lhs, rhs in ground_clauses:
            all_true = True
            for lit in lhs:
                if not assign.get(lit, False):
                    all_true = False
                    break
            if all_true:
                if len(rhs) == 0:
                    return None
                r = rhs[0]
                if not assign.get(r, False):
                    assign[r] = True
                    changed = True
    return assign


def check_coherent(right_rules, left_rules, do_rename=True):
    """Return (is_coherent, countermodel_or_None)."""
    for n1, k1, r_cls in right_rules:
        for n2, k2, h_cls, s_cls in left_rules:
            assert n1 == n2 and k1 == k2
            l_cls = h_cls + s_cls
            combined = rnm_union(r_cls, l_cls) if do_rename else (r_cls + l_cls)
            model = find_classical_model(n1, k1, combined)
            if model is not None:
                return (False, model)
    return (True, None)


def A(pi, *terms):
    return (pi, tuple(terms))


def C(name):
    return ("c", name)


def V(name):
    return ("v", name)


def cl(lhs, rhs=()):
    return (frozenset(lhs), tuple(rhs))


# ---------------------------------------------------------------------------
# CHECK_2: Coherence checks + negative ablations
# ---------------------------------------------------------------------------

def check_2_coherence():
    # 1. Intuitionistic forall
    forall_R = [(1, 1, (cl([], [A(1, V("v1"))]),))]
    forall_L = [(1, 1, (), (cl([A(1, C("c"))]),))]
    assert check_coherent(forall_R, forall_L)[0] is True

    # 2. Intuitionistic exists
    exists_R = [(1, 1, (cl([], [A(1, C("c"))]),))]
    exists_L = [(1, 1, (), (cl([A(1, V("v1"))]),))]
    assert check_coherent(exists_R, exists_L)[0] is True

    # 3. Bounded intuitionistic forall
    bforall_R = [(2, 1, (cl([A(1, V("v1"))], [A(2, V("v1"))]),))]
    bforall_L = [(2, 1, (cl([], [A(1, C("c"))]),), (cl([A(2, C("c"))]),))]
    assert check_coherent(bforall_R, bforall_L)[0] is True

    # 4. Bounded intuitionistic exists
    bexists_R = [(2, 1, (cl([], [A(1, C("c"))]), cl([], [A(2, C("c"))])))]
    bexists_L = [(2, 1, (), (cl([A(1, V("v1")), A(2, V("v1"))]),))]
    assert check_coherent(bexists_R, bexists_L)[0] is True

    # 5. Weak universal forall^w (hard negative premise)
    wforall_R = [(1, 1, (cl([], [A(1, V("v1"))]),))]
    wforall_L = [(1, 1, (cl([A(1, C("c"))]),), ())]
    assert check_coherent(wforall_R, wforall_L)[0] is True

    # 6. Weak existential exists~ (hard negative premise with eigenvariable)
    wexists_R = [(1, 1, (cl([], [A(1, C("c"))]),))]
    wexists_L = [(1, 1, (cl([A(1, V("v1"))]),), ())]
    assert check_coherent(wexists_R, wexists_L)[0] is True

    # 7. AZ2008 Remark p. 13: clashing constant c
    clash_R = [(1, 1, (cl([A(1, C("c"))]), cl([], [A(1, C("c1"))])))]
    clash_L = [(1, 1, (cl([A(1, C("c2"))]), cl([], [A(1, C("c"))])), ())]
    assert check_coherent(clash_R, clash_L, do_rename=False)[0] is True   # fake coherence!
    coh, mdl = check_coherent(clash_R, clash_L, do_rename=True)
    assert coh is False and mdl is not None and mdl[0] == 2

    # 8. AZ2008 §5 (1, 2)-ary quantifier
    q2_R = [(1, 2, (cl([A(1, C("c"), V("v1"))]),))]
    q2_L = [(1, 2, (cl([], [A(1, V("v1"), C("d"))]),), ())]
    assert check_coherent(q2_R, q2_L)[0] is True

    # 9. Mixed hard/soft incoherent (2, 1)-ary pair needing both c and v renaming
    mix_R = [(2, 1, (cl([A(1, V("v1"))], [A(2, V("v1"))]), cl([], [A(1, C("c"))])))]
    mix_L = [(2, 1, (cl([A(1, C("c"))]),), (cl([A(2, C("d"))]),))]
    coh_m, mdl_m = check_coherent(mix_R, mix_L, do_rename=True)
    assert coh_m is False and mdl_m is not None
    # Verify returned model actually satisfies Rnm!
    comb_m = rnm_union(mix_R[0][2], mix_L[0][2] + mix_L[0][3])
    d_sz, pt, cv = mdl_m
    vs = term_vars(comb_m)
    for vt in all_tuples(list(range(d_sz)), len(vs)):
        vv = {vs[i]: vt[i] for i in range(len(vs))}
        for c_ in comb_m:
            assert clause_holds(c_, pt, cv, vv)

    # 10. Negative ablation: shrinking Herbrand bound below 2 misses satisfiability of clash pair
    comb_clash = rnm_union(clash_R[0][2], clash_L[0][2] + clash_L[0][3])
    assert find_classical_model(1, 1, comb_clash, max_dom_override=1) is None
    assert find_classical_model(1, 1, comb_clash, max_dom_override=2) is not None

    # 11. Sanity: propositional implication and empty-clause rule
    imp_R = [(2, 0, (cl([A(1)], [A(2)]),))]
    imp_L = [(2, 0, (cl([], [A(1)]),), (cl([A(2)]),))]
    assert check_coherent(imp_R, imp_L)[0] is True
    # Empty clause right rule is coherent with empty-premise left rule
    assert check_coherent([(0, 0, (cl([], []),))], [(0, 0, (), ())])[0] is True
    # Both empty premises -> incoherent (classically satisfiable empty set)
    assert check_coherent([(0, 0, ())], [(0, 0, (), ())])[0] is False

    print("CHECK_2=PASS coherent=8 incoherent=2 ablations=2")


# ---------------------------------------------------------------------------
# Expanding-domain Kripke frame helpers
#   worlds: tuple of world ids, order: dict w -> tuple of b >= w
#   domains: dict w -> tuple of domain elements
#   pred_vals: dict (w, pi, arg_tuple) -> bool
# ---------------------------------------------------------------------------

def rule_fulfilled(rule, is_right, world, order, domains, pred_vals):
    """Exact implementation of Definition 3.3 for a fixed predicate tuple."""
    if is_right:
        n, k, hard = rule
        soft = ()
    else:
        n, k, hard, soft = rule
    consts = term_consts(hard + soft)
    vars_ = term_vars(hard + soft)
    dom_a = domains[world]
    if len(consts) == 0:
        c_assigns = [{}]
    else:
        c_assigns = []
        for ct in all_tuples(dom_a, len(consts)):
            c_assigns.append({consts[i]: ct[i] for i in range(len(consts))})

    def eval_clause_at(clause, b, c_val, v_val):
        lhs, rhs = clause
        for pi, args in lhs:
            key = tuple(c_val[nm] if kd == "c" else v_val[nm] for kd, nm in args)
            if not pred_vals[(b, pi, key)]:
                return True
        if len(rhs) == 0:
            return False
        pi, args = rhs[0]
        key = tuple(c_val[nm] if kd == "c" else v_val[nm] for kd, nm in args)
        return pred_vals[(b, pi, key)]

    for c_val in c_assigns:
        ok = True
        for clause in hard:
            for b in order[world]:
                dom_b = domains[b]
                if len(vars_) == 0:
                    v_assigns = [{}]
                else:
                    v_assigns = [{vars_[i]: vt[i] for i in range(len(vars_))}
                                 for vt in all_tuples(dom_b, len(vars_))]
                for v_val in v_assigns:
                    if not eval_clause_at(clause, b, c_val, v_val):
                        ok = False
                        break
                if not ok:
                    break
            if not ok:
                break
        if not ok:
            continue
        for clause in soft:
            if len(vars_) == 0:
                v_assigns = [{}]
            else:
                v_assigns = [{vars_[i]: vt[i] for i in range(len(vars_))}
                             for vt in all_tuples(dom_a, len(vars_))]
            for v_val in v_assigns:
                if not eval_clause_at(clause, world, c_val, v_val):
                    ok = False
                    break
            if not ok:
                break
        if ok:
            return True
    return False


def enum_persistent_preds(worlds, order, domains, n, k):
    """Enumerate all persistent assignments to n k-ary predicates on an expanding-domain frame."""
    vars_list = []
    for w in worlds:
        for pi in range(1, n + 1):
            for at in all_tuples(domains[w], k):
                vars_list.append((w, pi, at))
    res = []

    def bt(idx, cur):
        if idx == len(vars_list):
            res.append(dict(cur))
            return
        w, pi, at = vars_list[idx]
        # Can be False only if no predecessor world with at in its domain already set True
        # (Since worlds are listed in topological order, predecessors are already assigned.)
        forced_true = False
        for u in worlds:
            if u == w:
                break
            if w in order[u] and (u, pi, at) in cur and cur[(u, pi, at)]:
                forced_true = True
                break
        if not forced_true:
            cur[(w, pi, at)] = False
            bt(idx + 1, cur)
        cur[(w, pi, at)] = True
        bt(idx + 1, cur)
        del cur[(w, pi, at)]

    bt(0, {})
    return res


def enum_persistent_qvals(worlds, order, forced_map):
    """Enumerate all persistent valuations for a single formula Q given forced_map[w] in {None, True, False}."""
    res = []

    def bt(idx, cur):
        if idx == len(worlds):
            res.append(dict(cur))
            return
        w = worlds[idx]
        fval = forced_map[w]
        choices = [False, True] if fval is None else [fval]
        for val in choices:
            if not val:
                bad = False
                for u in worlds:
                    if u == w:
                        break
                    if w in order[u] and cur[u]:
                        bad = True
                        break
                if bad:
                    continue
            cur[w] = val
            bt(idx + 1, cur)
        if w in cur:
            del cur[w]

    bt(0, {})
    return res


def legal_qvals_for_rules(worlds, order, domains, pred_vals, right_rule, left_rule):
    forced = {}
    for w in worlds:
        rf = rule_fulfilled(right_rule, True, w, order, domains, pred_vals)
        lf = rule_fulfilled(left_rule, False, w, order, domains, pred_vals)
        assert not (rf and lf), "coherence conflict at world " + str(w)
        if rf:
            forced[w] = True
        elif lf:
            forced[w] = False
        else:
            forced[w] = None
    return enum_persistent_qvals(worlds, order, forced)


# ---------------------------------------------------------------------------
# CHECK_3: Exhaustive legality, rule-effect equivalence, non-determinism, CD/MP
# ---------------------------------------------------------------------------

def check_3_kripke_semantics():
    worlds = (0, 1)
    order = {0: (0, 1), 1: (1,)}
    domains = {0: (0,), 1: (0, 1)}

    forall_R = (1, 1, (cl([], [A(1, V("v1"))]),))
    forall_L = (1, 1, (), (cl([A(1, C("c"))]),))
    exists_R = (1, 1, (cl([], [A(1, C("c"))]),))
    exists_L = (1, 1, (), (cl([A(1, V("v1"))]),))
    wforall_R = (1, 1, (cl([], [A(1, V("v1"))]),))
    wforall_L = (1, 1, (cl([A(1, C("c"))]),), ())
    wexists_R = (1, 1, (cl([], [A(1, C("c"))]),))
    wexists_L = (1, 1, (cl([A(1, V("v1"))]),), ())

    all_p = enum_persistent_preds(worlds, order, domains, 1, 1)
    assert len(all_p) == 6  # p(0) in {(f,f),(f,t),(t,t)} x p(1) in {f,t}

    # Exact match with standard intuitionistic expanding-domain forall & exists
    for pv in all_p:
        qv_fa = legal_qvals_for_rules(worlds, order, domains, pv, forall_R, forall_L)
        std_fa = {w: all(pv[(b, 1, (d,))] for b in order[w] for d in domains[b]) for w in worlds}
        assert qv_fa == [std_fa]

        qv_ex = legal_qvals_for_rules(worlds, order, domains, pv, exists_R, exists_L)
        std_ex = {w: any(pv[(w, 1, (d,))] for d in domains[w]) for w in worlds}
        assert qv_ex == [std_ex]

        # Weak universal: forall^w x p(x) => ~~p(0) holds everywhere
        qv_wf = legal_qvals_for_rules(worlds, order, domains, pv, wforall_R, wforall_L)
        assert len(qv_wf) >= 1
        for qv in qv_wf:
            for w in worlds:
                nn_p0 = all(any(pv[(c, 1, (0,))] for c in order[b]) for b in order[w])
                if qv[w]:
                    assert nn_p0

        # Weak existential: exists~ x p(x) => ~forall x ~p(x) holds everywhere
        qv_we = legal_qvals_for_rules(worlds, order, domains, pv, wexists_R, wexists_L)
        assert len(qv_we) >= 1
        for qv in qv_we:
            for w in worlds:
                # ~forall x ~p(x) at w <=> for all b >= w, exists c >= b, exists d in D_c with p(c, d)
                not_fa_not_p = all(any(pv[(c, 1, (d,))] for c in order[b] for d in domains[c]) for b in order[w])
                if qv[w]:
                    assert not_fa_not_p

    # Strict non-determinism of forall^w on constant domain {0}
    cdom = {0: (0,), 1: (0,)}
    pv_nd_wf = {(0, 1, (0,)): False, (1, 1, (0,)): True}
    qv_nd_wf = legal_qvals_for_rules(worlds, order, cdom, pv_nd_wf, wforall_R, wforall_L)
    assert {0: False, 1: True} in qv_nd_wf and {0: True, 1: True} in qv_nd_wf
    # Hence forall^w x p(x) => p(c0) is refuted by {0: True, 1: True}!

    # Strict non-determinism of exists~ on expanding domain D0={0}, D1={0,1}
    pv_nd_we = {(0, 1, (0,)): False, (1, 1, (0,)): False, (1, 1, (1,)): True}
    qv_nd_we = legal_qvals_for_rules(worlds, order, domains, pv_nd_we, wexists_R, wexists_L)
    assert {0: False, 1: True} in qv_nd_we and {0: True, 1: True} in qv_nd_we
    # Hence exists~ x p(x) => exists x p(x) is refuted by {0: True, 1: True}!

    # CD refuted on expanding domain, valid on ALL constant-domain 2-world frames
    q_val = {0: False, 1: True}
    pv_cd = {(0, 1, (0,)): True, (1, 1, (0,)): True, (1, 1, (1,)): False}
    fa_p_or_q_0 = all(all((pv_cd[(b, 1, (d,))] or q_val[b]) for d in domains[b]) for b in order[0])
    fa_p_0 = all(all(pv_cd[(b, 1, (d,))] for d in domains[b]) for b in order[0])
    assert fa_p_or_q_0 and (not (fa_p_0 or q_val[0]))

    const_dom = {0: (0, 1), 1: (0, 1)}
    for pv in enum_persistent_preds(worlds, order, const_dom, 1, 1):
        for q0 in (False, True):
            for q1 in (False, True):
                if q0 and not q1:
                    continue
                qv = {0: q0, 1: q1}
                for w in worlds:
                    lhs = all(all((pv[(b, 1, (d,))] or qv[b]) for d in const_dom[b]) for b in order[w])
                    rhs = all(all(pv[(b, 1, (d,))] for d in const_dom[b]) for b in order[w]) or qv[w]
                    if lhs:
                        assert rhs

    # Markov's Principle refuted on expanding domain
    pv_mp = {(0, 1, (0,)): False, (1, 1, (0,)): False, (1, 1, (1,)): True}
    not_fa_not_p_0 = all(any(pv_mp[(c, 1, (d,))] for c in order[b] for d in domains[c]) for b in order[0])
    ex_p_0 = any(pv_mp[(0, 1, (d,))] for d in domains[0])
    assert not_fa_not_p_0 and (not ex_p_0)

    # Branching 3-world poset sanity check for forall, exists, forall^w, exists~
    bw = (0, 1, 2)
    bord = {0: (0, 1, 2), 1: (1,), 2: (2,)}
    bdom = {0: (0,), 1: (0, 1), 2: (0, 2)}
    bp = enum_persistent_preds(bw, bord, bdom, 1, 1)
    assert len(bp) == 20  # p(0,0)=T: 2*2=4; p(0,0)=F: 2^4=16; total=20
    for pv in bp:
        assert len(legal_qvals_for_rules(bw, bord, bdom, pv, forall_R, forall_L)) == 1
        assert len(legal_qvals_for_rules(bw, bord, bdom, pv, exists_R, exists_L)) == 1
        assert len(legal_qvals_for_rules(bw, bord, bdom, pv, wforall_R, wforall_L)) >= 1
        assert len(legal_qvals_for_rules(bw, bord, bdom, pv, wexists_R, wexists_L)) >= 1

    print("CHECK_3=PASS exp_preds=" + str(len(all_p)) + " branch_preds=" + str(len(bp)))


# ---------------------------------------------------------------------------
# CHECK_4: Strong-consistency separation at k=1
# ---------------------------------------------------------------------------

def check_4_strong_consistency_sep():
    clash_R = (1, 1, (cl([A(1, C("c"))]), cl([], [A(1, C("c1"))])))
    clash_L = (1, 1, (cl([A(1, C("c2"))]), cl([], [A(1, C("c"))])), ())

    # On EVERY singleton-domain frame over W={0} and W={0<1}, neither rule can fire!
    for worlds, order in [((0,), {0: (0,)}), ((0, 1), {0: (0, 1), 1: (1,)})]:
        sdom = {w: (0,) for w in worlds}
        for pv in enum_persistent_preds(worlds, order, sdom, 1, 1):
            for w in worlds:
                assert not rule_fulfilled(clash_R, True, w, order, sdom, pv)
                assert not rule_fulfilled(clash_L, False, w, order, sdom, pv)
            # Therefore (=> p1), (p2 =>) are satisfied while => is false!
            qvs = legal_qvals_for_rules(worlds, order, sdom, pv, clash_R, clash_L)
            assert len(qvs) >= 1

    # Meanwhile, on D={0, 1} with W={0}, Theta = Rnm has a classical model AND fires BOTH rules!
    w1 = (0,)
    o1 = {0: (0,)}
    d2 = {0: (0, 1)}
    pv_clash = {(0, 1, (0,)): False, (0, 1, (1,)): True}
    assert rule_fulfilled(clash_R, True, 0, o1, d2, pv_clash)
    assert rule_fulfilled(clash_L, False, 0, o1, d2, pv_clash)
    print("CHECK_4=PASS singleton_vacuous=True two_elem_clash=True")


# ---------------------------------------------------------------------------
# CHECK_5: Relational vs distributional semantics at k=2 (AZ2008 §5)
# ---------------------------------------------------------------------------

def check_5_k2_relational():
    q2_R = (1, 2, (cl([A(1, C("c"), V("v1"))]),))
    q2_L = (1, 2, (cl([], [A(1, V("v1"), C("d"))]),), ())

    # 1. All 16 Boolean relations on {0, 1}^2: zero conflicts; distributional collision witnessed
    w1 = (0,)
    o1 = {0: (0,)}
    d2 = {0: (0, 1)}
    rels = enum_persistent_preds(w1, o1, d2, 1, 2)
    assert len(rels) == 16
    dist_forces = {}
    for pv in rels:
        rf = rule_fulfilled(q2_R, True, 0, o1, d2, pv)
        lf = rule_fulfilled(q2_L, False, 0, o1, d2, pv)
        assert not (rf and lf)
        dist = frozenset(pv[(0, 1, (x, y))] for x in (0, 1) for y in (0, 1))
        if rf:
            dist_forces.setdefault(dist, set()).add(True)
        if lf:
            dist_forces.setdefault(dist, set()).add(False)
    # Confirm distributional 2Nmatrix collision on {False, True}!
    assert dist_forces[frozenset([False, True])] == {False, True}

    # 2. All persistent expanding-domain frames on W={0<1}, D0={0}, D1={0,1}: zero conflicts
    worlds = (0, 1)
    order = {0: (0, 1), 1: (1,)}
    domains = {0: (0,), 1: (0, 1)}
    exp_rels = enum_persistent_preds(worlds, order, domains, 1, 2)
    assert len(exp_rels) == 24
    nondet_count = 0
    for pv in exp_rels:
        qvs = legal_qvals_for_rules(worlds, order, domains, pv, q2_R, q2_L)
        assert len(qvs) >= 1
        if len(qvs) > 1:
            nondet_count = nondet_count + 1
    assert nondet_count >= 1
    print("CHECK_5=PASS rels16=0_conflicts exp24=0_conflicts nondet=" + str(nondet_count))


# ---------------------------------------------------------------------------
# CHECK_6: Bounded soundness + local-domain negative ablation
# ---------------------------------------------------------------------------

def check_6_soundness_and_ablation():
    worlds = (0, 1)
    order = {0: (0, 1), 1: (1,)}
    domains = {0: (0,), 1: (0, 1)}

    bforall_R = (2, 1, (cl([A(1, V("v1"))], [A(2, V("v1"))]),))
    bforall_L = (2, 1, (cl([], [A(1, C("c"))]),), (cl([A(2, C("c"))]),))
    bexists_R = (2, 1, (cl([], [A(1, C("c"))]), cl([], [A(2, C("c"))])))
    bexists_L = (2, 1, (), (cl([A(1, V("v1")), A(2, V("v1"))]),))

    all_p2 = enum_persistent_preds(worlds, order, domains, 2, 1)
    assert len(all_p2) == 36
    for pv in all_p2:
        qv_bf = legal_qvals_for_rules(worlds, order, domains, pv, bforall_R, bforall_L)
        std_bf = {w: all(all((not pv[(b, 1, (d,))]) or pv[(b, 2, (d,))] for d in domains[b]) for b in order[w])
                  for w in worlds}
        assert qv_bf == [std_bf]

        qv_be = legal_qvals_for_rules(worlds, order, domains, pv, bexists_R, bexists_L)
        std_be = {w: any(pv[(w, 1, (d,))] and pv[(w, 2, (d,))] for d in domains[w]) for w in worlds}
        assert qv_be == [std_be]

    # Negative ablation: if a hard negative premise p1(v1) => of exists~ only checked D_a
    # (instead of D_b for all b >= a), it would wrongly declare exists~ x p(x) = f at world 0
    # in pv_nd_we, clashing with exists~ x p(x) = t at world 1 (breaking persistence!).
    pv_nd_we = {(0, 1, (0,)): False, (1, 1, (0,)): False, (1, 1, (1,)): True}
    wrong_local_domain_fires = all(all(not pv_nd_we[(b, 1, (d,))] for b in order[0]) for d in domains[0])
    assert wrong_local_domain_fires is True  # falsely triggers at world 0!
    wexists_R = (1, 1, (cl([], [A(1, C("c"))]),))
    wexists_L = (1, 1, (cl([A(1, V("v1"))]),), ())
    assert rule_fulfilled(wexists_L, False, 0, order, domains, pv_nd_we) is False  # true Def 3.3
    assert rule_fulfilled(wexists_R, True, 1, order, domains, pv_nd_we) is True    # true at world 1!
    # Also check: sound rule forall~ x p(x) => (exists x p(x) =>) fails under wrong local-domain:
    # at world 0, p(y) => is NOT valid (fails at world 1 with d=1), so the rule application is invalid,
    # while for the valid formula Gamma = {forall x ~p(x)}, Gamma, p(y) => IS valid at all worlds b>=0,
    # and indeed at world 0, Gamma holds AND exists~ x p(x) = f!
    assert rule_fulfilled(wexists_L, False, 0, order, domains,
                          {(0, 1, (0,)): False, (1, 1, (0,)): False, (1, 1, (1,)): False}) is True

    # Negative ablation: checking only D_a in (=> forall) wrongly sets forall x p(x) = t at world 0
    # when p(0)=t at 0,1 and p(1)=f at 1, refuting the valid sequent forall x p(x) => p(y) at world 1!
    pv_bad = {(0, 1, (0,)): True, (1, 1, (0,)): True, (1, 1, (1,)): False}
    wrong_fa_0 = all(pv_bad[(b, 1, (d,))] for d in domains[0] for b in order[0])
    assert wrong_fa_0 is True and (not pv_bad[(1, 1, (1,))])

    print("CHECK_6=PASS bforall_bexists=" + str(len(all_p2)) + " ablations=2")


# ---------------------------------------------------------------------------
# CHECK_7: First-order LJ validities & quantifier-shift countermodel
# ---------------------------------------------------------------------------

def check_7_lj_validities():
    worlds = (0, 1)
    order = {0: (0, 1), 1: (1,)}
    domains = {0: (0,), 1: (0, 1)}

    # Valid: forall x (p(x) -> q(x)) => (forall x p(x) -> forall x q(x))
    for pv in enum_persistent_preds(worlds, order, domains, 2, 1):
        for w in worlds:
            fa_imp = all(all(all((not pv[(c, 1, (d,))]) or pv[(c, 2, (d,))] for c in order[b])
                             for d in domains[b]) for b in order[w])
            fa_p_imp_fa_q = all(
                (not all(all(pv[(c, 1, (d,))] for d in domains[c]) for c in order[b]))
                or all(all(pv[(c, 2, (d,))] for d in domains[c]) for c in order[b])
                for b in order[w]
            )
            if fa_imp:
                assert fa_p_imp_fa_q

    # Valid: exists x forall y p(x, y) => forall y exists x p(x, y)
    for pv in enum_persistent_preds(worlds, order, domains, 1, 2):
        for w in worlds:
            lhs = any(all(all(pv[(b, 1, (x, y))] for y in domains[b]) for b in order[w])
                      for x in domains[w])
            rhs = all(all(any(pv[(b, 1, (x, y))] for x in domains[b]) for y in domains[b])
                      for b in order[w])
            if lhs:
                assert rhs

    # Countermodel to converse: forall y exists x p(x, y) => exists x forall y p(x, y)
    pv_conv = {
        (0, 1, (0, 0)): True,
        (1, 1, (0, 0)): True, (1, 1, (0, 1)): False,
        (1, 1, (1, 0)): False, (1, 1, (1, 1)): True,
    }
    lhs_c = all(all(any(pv_conv[(b, 1, (x, y))] for x in domains[b]) for y in domains[b])
                for b in order[0])
    rhs_c = any(all(all(pv_conv[(b, 1, (x, y))] for y in domains[b]) for b in order[0])
                for x in domains[0])
    assert lhs_c and (not rhs_c)
    print("CHECK_7=PASS lj_validities=2 converse_countermodel=1")


# ---------------------------------------------------------------------------
# CHECK_8: Term congruence (~_a) with function symbol f and constant c
# ---------------------------------------------------------------------------

def check_8_term_congruence():
    worlds = (0, 1)
    order = {0: (0, 1), 1: (1,)}
    domains = {0: (0, 1), 1: (0, 1, 2)}
    # Persistent constant c = 0, persistent function f: f(0)=1, f(1)=0, f(2)=2
    c_interp = 0
    f0 = {0: 1, 1: 0}
    f1 = {0: 1, 1: 0, 2: 2}
    # Check persistence of f across D0 -> D1
    for d in domains[0]:
        assert f0[d] == f1[d] and f0[d] in domains[0]
    assert c_interp in domains[0]

    def eval_term(term, f_tbl):
        if term[0] == "d":
            return term[1]
        if term[0] == "c":
            return c_interp
        return f_tbl[eval_term(term[1], f_tbl)]

    # p(f(c)) ~_0 p(1) and p(f(f(c))) ~_0 p(0)
    t_fc = ("f", ("c",))
    t_ffc = ("f", ("f", ("c",)))
    assert eval_term(t_fc, f0) == 1 == eval_term(t_fc, f1)
    assert eval_term(t_ffc, f0) == 0 == eval_term(t_ffc, f1)
    # Soundness of (forall =>) instantiated at t = f(c):
    # forall x p(x) => p(f(c)) holds in every persistent valuation on (W, D, I)
    for pv in enum_persistent_preds(worlds, order, domains, 1, 1):
        for w in worlds:
            f_tbl = f0 if w == 0 else f1
            fa_p = all(all(pv[(b, 1, (d,))] for d in domains[b]) for b in order[w])
            p_fc = pv[(w, 1, (eval_term(t_fc, f_tbl),))]
            if fa_p:
                assert p_fc
    print("CHECK_8=PASS congruence_and_forall_inst=True")


def main():
    ast_self_audit(__file__)
    check_2_coherence()
    check_3_kripke_semantics()
    check_4_strong_consistency_sep()
    check_5_k2_relational()
    check_6_soundness_and_ablation()
    check_7_lj_validities()
    check_8_term_congruence()
    print("ALL_CHECKS_PASSED")
    print("PASS")


if __name__ == "__main__":
    main()
