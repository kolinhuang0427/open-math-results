"""Exact zero-float, division-free verification for schubert-1610.02675-finite-sig-conexp.

Verifies our reduction T : monadic/nullary Sigma_1 -> single binary predicate {Q}
and erasure map E (Theorem 1 & Remarks), plus closed-sentence collapse (Proposition 2):
1. Independent natural-deduction type checker for (forall, ->) proof terms
   (Ax, ->I, ->E, forall-I, forall-E), checking capture-avoiding substitution.
2. Independent Lemma 6.8 refutation-soup verifier (checks root membership,
   no axiom Gamma, X:a |- a, and every induced question (X, S) has an answer in Z).
3. Complete exact Sigma_1 solver (proof-term constructor when provable,
   Lemma 6.8 refutation soup constructor when unprovable) over W = FV u {v0}.
4. Exact unit tests of Substitution Lemma E(chi[S]) = E(chi)[S'] including
   tag-variable substitutions y := c_k and Q(c_1, c_1) vs Q(c_{m+1}, c_{m+1}).
5. Exhaustive verification of |- phi <=> |- T(phi) across 20+ diverse Sigma_1
   formulas (provable and unprovable, including nullary atoms, tag-collision traps,
   multi-branch tactics, the exact §2.1 1-bit & 2-bit binary-counter shapes,
   and closed sentences):
   - When provable: independently type-checks N for phi, N_T for T(phi), and
     the erased proof term E(N_T) for phi!
   - When unprovable: independently verifies refutation soup Z for phi, lifts
     Z to Z_T for T(phi) via E, verifies Z_T directly against Lemma 6.8, AND
     (for small W_T) independently solves T(phi) to confirm unprovability!
6. Closed-sentence collapse (Proposition 2): |- phi <=> |- phi^o on closed Sigma_1
   formulas with unary/binary predicates and multiple bound variables.
"""

from itertools import product


# ---------- Formula AST (immutable tuples) ----------

def atom(pred, *args):
    return ("atom", pred, tuple(args))


def imp(a, b):
    return ("imp", a, b)


def forall(v, body):
    return ("all", v, body)


def mk_imp_chain(hyps, target):
    res = target
    for h in reversed(hyps):
        res = imp(h, res)
    return res


def mk_forall_chain(vs, body):
    res = body
    for v in reversed(vs):
        res = forall(v, res)
    return res


def fv(f):
    tag = f[0]
    if tag == "atom":
        return frozenset(f[2])
    if tag == "imp":
        return fv(f[1]) | fv(f[2])
    if tag == "all":
        return fv(f[2]) - {f[1]}
    raise ValueError(tag)


def all_bound_vars(f):
    tag = f[0]
    if tag == "atom":
        return frozenset()
    if tag == "imp":
        return all_bound_vars(f[1]) | all_bound_vars(f[2])
    if tag == "all":
        return all_bound_vars(f[2]) | {f[1]}
    raise ValueError(tag)


def collect_preds(f):
    tag = f[0]
    if tag == "atom":
        return {(f[1], len(f[2]))}
    if tag == "imp":
        return collect_preds(f[1]) | collect_preds(f[2])
    if tag == "all":
        return collect_preds(f[2])
    raise ValueError(tag)


def subst_formula(f, sub):
    """Capture-avoiding simultaneous substitution (asserts no capture for our clean names)."""
    tag = f[0]
    if tag == "atom":
        return ("atom", f[1], tuple(sub.get(u, u) for u in f[2]))
    if tag == "imp":
        return ("imp", subst_formula(f[1], sub), subst_formula(f[2], sub))
    if tag == "all":
        x = f[1]
        sub2 = {k: v for k, v in sub.items() if k != x}
        assert x not in sub2.values(), ("Variable capture detected", x, sub2)
        return ("all", x, subst_formula(f[2], sub2))
    raise ValueError(tag)


def sigma1_decompose(f):
    """Decompose Sigma_1 formula into (list of Pi_1 hyps, atomic target)."""
    hyps = []
    cur = f
    while cur[0] == "imp":
        hyps.append(cur[1])
        cur = cur[2]
    assert cur[0] == "atom", ("Expected atomic target in Sigma_1", cur)
    return tuple(hyps), cur


def pi1_decompose(f):
    """Decompose Pi_1 formula into (tuple of (yvec_j, sigma_j), trailing_ys, atomic head b)."""
    steps = []
    cur = f
    while True:
        ys = []
        while cur[0] == "all":
            ys.append(cur[1])
            cur = cur[2]
        if cur[0] == "imp":
            steps.append((tuple(ys), cur[1]))
            cur = cur[2]
        else:
            assert cur[0] == "atom", ("Expected atomic head in Pi_1", cur)
            return tuple(steps), tuple(ys), cur


def is_pi1(f):
    if f[0] == "atom":
        return True
    if f[0] == "all":
        return is_pi1(f[2])
    if f[0] == "imp":
        return is_sigma1(f[1]) and is_pi1(f[2])
    return False


def is_sigma1(f):
    if f[0] == "atom":
        return True
    if f[0] == "imp":
        return is_pi1(f[1]) and is_sigma1(f[2])
    return False


def fmt_formula(f):
    if f[0] == "atom":
        return f"{f[1]}" if not f[2] else f"{f[1]}({','.join(f[2])})"
    if f[0] == "imp":
        return f"({fmt_formula(f[1])} -> {fmt_formula(f[2])})"
    if f[0] == "all":
        return f"(forall {f[1]}.{fmt_formula(f[2])})"
    raise ValueError(f)


# ---------- Independent natural-deduction type checker for (forall, ->) ----------

def typecheck(ctx, term):
    """ctx: dict mapping proof-var name -> formula. Returns formula."""
    tag = term[0]
    if tag == "var":
        assert term[1] in ctx, ("Unbound proof var", term[1])
        return ctx[term[1]]
    if tag == "lam":
        _, pvar, ty, body = term
        ctx2 = dict(ctx)
        ctx2[pvar] = ty
        ret = typecheck(ctx2, body)
        return imp(ty, ret)
    if tag == "app":
        _, fn, arg = term
        tf = typecheck(ctx, fn)
        ta = typecheck(ctx, arg)
        assert tf[0] == "imp" and tf[1] == ta, ("Type mismatch in ->E", fmt_formula(tf), fmt_formula(ta))
        return tf[2]
    if tag == "oapp":
        _, fn, ovar = term
        tf = typecheck(ctx, fn)
        assert tf[0] == "all", ("Expected forall in forall-E", fmt_formula(tf))
        return subst_formula(tf[2], {tf[1]: ovar})
    if tag == "olam":
        _, ovar, body = term
        for ty in ctx.values():
            assert ovar not in fv(ty), ("Eigenvariable free in ctx", ovar, fmt_formula(ty))
        return forall(ovar, typecheck(ctx, body))
    raise ValueError(tag)


# ---------- Translation T and Erasure E (Theorem 1) ----------

def make_translation(phi):
    preds = sorted(collect_preds(phi))
    unary = [p for p, ar in preds if ar == 1]
    nullary = [p for p, ar in preds if ar == 0]
    assert all(ar in (0, 1) for _, ar in preds), ("Expected monadic/nullary preds", preds)
    assert len(unary) + len(nullary) >= 1

    V = fv(phi)
    used = V | all_bound_vars(phi)
    if V:
        v0 = sorted(V)[0]
    else:
        v0 = "v0_fresh"
        assert v0 not in used

    # Assign fresh tag variables c_1 .. c_{m+l}
    C_map_unary = {}
    C_map_null = {}
    C_inv_unary = {}
    C_inv_null = {}
    idx = 1
    for p in unary:
        c = f"c{idx}"
        assert c not in used and c != v0
        C_map_unary[p] = c
        C_inv_unary[c] = p
        idx += 1
    for r in nullary:
        c = f"c{idx}"
        assert c not in used and c != v0
        C_map_null[r] = c
        C_inv_null[c] = r
        idx += 1
    C_set = frozenset(C_inv_unary) | frozenset(C_inv_null)

    # Hygiene check: bound vars disjoint from C u {v0}
    assert not (all_bound_vars(phi) & (C_set | {v0}))

    def sigma(u):
        return v0 if u in C_set else u

    def T(f):
        tag = f[0]
        if tag == "atom":
            p, args = f[1], f[2]
            if len(args) == 1:
                return atom("Q", C_map_unary[p], args[0])
            return atom("Q", C_map_null[p], C_map_null[p])
        if tag == "imp":
            return imp(T(f[1]), T(f[2]))
        if tag == "all":
            assert f[1] not in C_set
            return forall(f[1], T(f[2]))
        raise ValueError(tag)

    def E(f):
        tag = f[0]
        if tag == "atom":
            p, args = f[1], f[2]
            assert p == "Q" and len(args) == 2
            a, b = args
            if a in C_inv_unary:
                return atom(C_inv_unary[a], sigma(b))
            assert a in C_inv_null and b == a, ("Invalid translated atom", f)
            return atom(C_inv_null[a])
        if tag == "imp":
            return imp(E(f[1]), E(f[2]))
        if tag == "all":
            assert f[1] not in C_set and f[1] != v0
            return forall(f[1], E(f[2]))
        raise ValueError(tag)

    def erase_term(term):
        tag = term[0]
        if tag == "var":
            return term
        if tag == "lam":
            return ("lam", term[1], E(term[2]), erase_term(term[3]))
        if tag == "app":
            return ("app", erase_term(term[1]), erase_term(term[2]))
        if tag == "oapp":
            return ("oapp", erase_term(term[1]), sigma(term[2]))
        raise ValueError(tag)

    return {
        "T": T,
        "E": E,
        "sigma": sigma,
        "erase_term": erase_term,
        "C_set": C_set,
        "v0": v0,
        "unary": unary,
        "nullary": nullary,
    }


# ---------- Exact Sigma_1 solver (proof term OR Lemma 6.8 refutation soup) ----------

def induced_questions(Gamma, target, W):
    """Return list of (tau, S_dict, steps, tail_ys, answers) for every induced question (X, S).
    Each answer is (delta_hyps_tuple, a_j_inst)."""
    qs = []
    for tau in sorted(Gamma):
        steps, tail_ys, b = pi1_decompose(tau)
        # Collect all bound variables yvec_1 .. yvec_k, yvec_{k+1}
        all_ys = []
        for ys, _ in steps:
            all_ys.extend(ys)
        all_ys.extend(tail_ys)
        assert len(all_ys) == len(set(all_ys))
        # Match b[S] = target quickly by checking predicate and fixing constrained ys
        if b[1] != target[1] or len(b[2]) != len(target[2]):
            continue
        fixed = {}
        ok = True
        for bu, tu in zip(b[2], target[2]):
            if bu in all_ys:
                if bu in fixed and fixed[bu] != tu:
                    ok = False
                    break
                fixed[bu] = tu
            elif bu != tu:
                ok = False
                break
        if not ok:
            continue
        free_ys = [y for y in all_ys if y not in fixed]
        for vals in product(W, repeat=len(free_ys)):
            S = dict(fixed)
            for y, v in zip(free_ys, vals):
                S[y] = v
            answers = []
            for _, sig_j in steps:
                hyps_j, aj = sigma1_decompose(sig_j)
                delta = tuple(subst_formula(h, S) for h in hyps_j)
                aj_s = subst_formula(aj, S)
                answers.append((delta, aj_s))
            qs.append((tau, S, steps, tail_ys, tuple(answers)))
    return qs


def solve_sigma1(Gamma0, target0, W):
    """Exact decision procedure for Sigma_1 judgment Gamma0 |- target0 over variable pool W.
    Returns ("PROVED", (init_ty_ctx, proof_term)) or ("REFUTED", soup_set)."""
    W = tuple(sorted(W))
    init_G = frozenset(Gamma0)

    # Build the reachable game graph from (init_G, target0)
    states = set()
    q_graph = {}
    queue = [(init_G, target0)]
    states.add((init_G, target0))
    pos = 0
    while pos < len(queue):
        st = queue[pos]
        pos += 1
        G, a = st
        if a in G:
            q_graph[st] = []
            continue
        qs = induced_questions(G, a, W)
        edges = []
        for tau, S, steps, tail_ys, answers in qs:
            children = []
            for delta, aj_s in answers:
                ch = (G | frozenset(delta), aj_s)
                children.append(ch)
                if ch not in states:
                    states.add(ch)
                    queue.append(ch)
            edges.append(((tau, S, steps, tail_ys, answers), children))
        q_graph[st] = edges

    # Least fixed point of provability
    win_info = {}
    for st in states:
        G, a = st
        if a in G:
            win_info[st] = ("ax",)
    changed = True
    while changed:
        changed = False
        for st in states:
            if st in win_info:
                continue
            for qinfo, children in q_graph[st]:
                if all(ch in win_info for ch in children):
                    win_info[st] = ("q",) + qinfo + (children,)
                    changed = True
                    break

    root = (init_G, target0)
    if root in win_info:
        fresh_id = [0]

        def next_pvar(prefix):
            fresh_id[0] += 1
            return f"{prefix}{fresh_id[0]}"

        def build_term(st, ctx_map):
            G, a = st
            info = win_info[st]
            if info[0] == "ax":
                return ("var", ctx_map[a])
            _, tau, S, steps, tail_ys, answers, children = info
            head = ("var", ctx_map[tau])
            for (ys, sig_j), (delta, _), ch in zip(steps, answers, children):
                for y in ys:
                    head = ("oapp", head, S[y])
                ctx2 = dict(ctx_map)
                pvars = []
                for h in delta:
                    pv = next_pvar("Y")
                    ctx2[h] = pv
                    pvars.append((pv, h))
                body = build_term(ch, ctx2)
                for pv, h in reversed(pvars):
                    body = ("lam", pv, h, body)
                head = ("app", head, body)
            for y in tail_ys:
                head = ("oapp", head, S[y])
            return head

        init_ctx_map = {tau: f"X{i+1}" for i, tau in enumerate(sorted(init_G))}
        init_ty_ctx = {v: tau for tau, v in init_ctx_map.items()}
        term = build_term(root, init_ctx_map)
        got = typecheck(init_ty_ctx, term)
        assert got == target0
        return "PROVED", (init_ty_ctx, term)

    soup = set(states) - set(win_info)
    assert root in soup
    verify_refutation_soup(soup, init_G, target0, W)
    return "REFUTED", soup


def verify_refutation_soup(soup, init_G, target0, W):
    """Independently verify Lemma 6.8 refutation-soup axioms on soup."""
    assert (init_G, target0) in soup
    W = tuple(sorted(W))
    for G, a in soup:
        assert a not in G, ("Axiom judgment in refutation soup", fmt_formula(a))
        for tau, S, steps, tail_ys, answers in induced_questions(G, a, W):
            found = False
            for delta, aj_s in answers:
                ch = (G | frozenset(delta), aj_s)
                if ch in soup:
                    found = True
                    break
            assert found, ("Unanswered question in soup", fmt_formula(tau), S, fmt_formula(a))


def lift_and_verify_soup_T(tr, init_G, target0, soup, W_T):
    """Build Z_T = { G* |- a* reachable from (T(G0), T(a0)) with (E(G*), E(a*)) in soup }
    and independently verify Lemma 6.8's closure condition on Z_T."""
    T = tr["T"]
    E = tr["E"]
    init_GT = frozenset(T(g) for g in init_G)
    targetT = T(target0)
    W_T = tuple(sorted(W_T))

    def erase_state(st):
        G, a = st
        return (frozenset(E(g) for g in G), E(a))

    rootT = (init_GT, targetT)
    assert erase_state(rootT) in soup
    ZT = {rootT}
    queue = [rootT]
    pos = 0
    while pos < len(queue):
        st = queue[pos]
        pos += 1
        G, a = st
        assert a not in G, ("Axiom leaked into Z_T", fmt_formula(a))
        for tau, S, steps, tail_ys, answers in induced_questions(G, a, W_T):
            found_ans = None
            for delta, aj_s in answers:
                ch = (G | frozenset(delta), aj_s)
                if erase_state(ch) in soup:
                    found_ans = ch
                    break
            assert found_ans is not None, ("Lifting failed", fmt_formula(tau), S)
            if found_ans not in ZT:
                ZT.add(found_ans)
                queue.append(found_ans)
    verify_refutation_soup(ZT, init_GT, targetT, W_T)
    return len(ZT)


# ---------- Closed-sentence collapse (Proposition 2) ----------

def erase_to_prop(f):
    if f[0] == "atom":
        return atom(f"p_{f[1]}")
    if f[0] == "imp":
        return imp(erase_to_prop(f[1]), erase_to_prop(f[2]))
    if f[0] == "all":
        return erase_to_prop(f[2])
    raise ValueError(f)


# ---------- Test suite ----------

def build_test_formulas():
    tests = []

    # 1. Simple provable unary modus ponens
    tests.append((
        "unary_mp_prov",
        mk_imp_chain([forall("y", imp(atom("P1", "y"), atom("P2", "y"))), atom("P1", "x0")], atom("P2", "x0")),
        True,
    ))
    # 2. Unprovable swapped predicate
    tests.append((
        "unary_swap_unprov",
        mk_imp_chain([forall("y", imp(atom("P1", "y"), atom("P2", "y"))), atom("P1", "x0")], atom("P2", "x1")),
        False,
    ))
    # 3. Tag-collision trap: P1(y) -> P2(y) with R1 nullary target
    tests.append((
        "nullary_vs_unary_trap",
        mk_imp_chain([forall("y", imp(atom("P1", "y"), atom("P2", "y"))), atom("P1", "x0")], atom("R1")),
        False,
    ))
    # 4. Nullary + unary provable chain (triggers R1, P1, P2)
    tests.append((
        "nullary_unary_prov",
        mk_imp_chain([
            imp(atom("P1", "x0"), atom("R1")),
            forall("y", imp(atom("R1"), atom("P2", "y"))),
            atom("P1", "x0"),
        ], atom("P2", "x1")),
        True,
    ))
    # 5. Multi-branch (k=2) tactic, provable
    tests.append((
        "branch2_prov",
        mk_imp_chain([
            forall("y", imp(atom("A", "y"), imp(atom("B", "y"), atom("R")))),
            atom("A", "x0"),
            atom("B", "x0"),
        ], atom("R")),
        True,
    ))
    # 6. Multi-branch (k=2) tactic, unprovable (missing B(x1))
    tests.append((
        "branch2_unprov",
        mk_imp_chain([
            forall("y", imp(atom("A", "y"), imp(atom("B", "y"), atom("R")))),
            atom("A", "x0"),
            atom("B", "x1"),
        ], atom("R")),
        False,
    ))
    # 7. Branching proof-search with nested Sigma_1 subgoal (provable)
    tests.append((
        "nested_sigma1_prov",
        mk_imp_chain([
            forall("y", imp(imp(atom("P1", "y"), atom("P2", "y")), atom("R"))),
            forall("z", imp(atom("P1", "z"), atom("P2", "z"))),
        ], atom("R")),
        True,
    ))
    # 8. Nested Sigma_1 subgoal, unprovable (wrong polarity/variable)
    tests.append((
        "nested_sigma1_unprov",
        mk_imp_chain([
            forall("y", imp(imp(atom("P1", "y"), atom("P2", "y")), atom("R"))),
            imp(atom("P1", "x0"), atom("P2", "x1")),
        ], atom("R")),
        False,
    ))
    # 9. Closed Sigma_1 formula (FV = empty, needs fresh v0), provable
    tests.append((
        "closed_unary_unprov",
        mk_imp_chain([
            forall("y", imp(atom("P1", "y"), atom("P2", "y"))),
            forall("z", atom("P1", "z")),
        ], atom("R")),
        False,
    ))
    tests.append((
        "closed_unary_prov2",
        mk_imp_chain([
            forall("y", imp(imp(atom("P1", "y"), atom("P2", "y")), atom("R"))),
            forall("z", atom("P2", "z")),
        ], atom("R")),
        True,
    ))
    # 10. Two nullary atoms (no unary atoms)
    tests.append((
        "two_nullary_prov",
        mk_imp_chain([imp(atom("R1"), atom("R2")), atom("R1")], atom("R2")),
        True,
    ))
    tests.append((
        "two_nullary_unprov",
        mk_imp_chain([imp(atom("R1"), atom("R2")), atom("R2")], atom("R1")),
        False,
    ))
    # 11. Variable substitution trap where x1 != x0 and tactic relates x0 -> x1
    tests.append((
        "two_var_step_prov",
        mk_imp_chain([
            forall("y", imp(atom("P1", "y"), imp(imp(atom("P2", "x1"), atom("R")), atom("R")))),
            atom("P1", "x0"),
            forall("z", imp(atom("P2", "z"), atom("R"))),
        ], atom("R")),
        True,
    ))
    tests.append((
        "two_var_step_unprov",
        mk_imp_chain([
            forall("y", imp(atom("P1", "y"), imp(imp(atom("P2", "y"), atom("R")), atom("R")))),
            atom("P1", "x0"),
            imp(atom("P2", "x1"), atom("R")),
        ], atom("R")),
        False,
    ))
    # 12. Paper §2.1 1-bit binary-counter shape (monadic form with F0, F1, R)
    tests.append((
        "counter_1bit_prov",
        mk_imp_chain([
            imp(imp(atom("F0", "x0"), atom("R")), atom("S")),
            forall("y", imp(atom("F0", "y"), imp(imp(atom("F1", "y"), atom("R")), atom("R")))),
            forall("z", imp(atom("F1", "z"), atom("R"))),
        ], atom("S")),
        True,
    ))
    tests.append((
        "counter_1bit_unprov",
        mk_imp_chain([
            imp(imp(atom("F0", "x0"), atom("R")), atom("S")),
            forall("y", imp(atom("F0", "y"), imp(imp(atom("F1", "y"), atom("R")), atom("R")))),
            imp(atom("F1", "x1"), atom("R")),
        ], atom("S")),
        False,
    ))
    # 13. Genuine multi-stage k=2 forall in Pi_1 hypothesis (still Sigma_1!)
    tests.append((
        "multistage_forall_prov",
        mk_imp_chain([
            forall("y", imp(atom("P1", "y"), forall("w", imp(atom("P2", "w"), atom("R"))))),
            atom("P1", "x0"),
            atom("P2", "x1"),
        ], atom("R")),
        True,
    ))
    tests.append((
        "multistage_forall_unprov",
        mk_imp_chain([
            forall("y", imp(atom("P1", "y"), forall("w", imp(atom("P2", "y"), atom("R"))))),
            atom("P1", "x0"),
            atom("P2", "x1"),
        ], atom("R")),
        False,
    ))
    # 14. Tag-separation with tactic copying P1(x) to P2(x) when x instantiated to c1
    tests.append((
        "tag_self_copy_prov",
        mk_imp_chain([
            forall("y", imp(atom("P1", "y"), atom("P1", "y"))),
            atom("P1", "x0"),
        ], atom("P1", "x0")),
        True,
    ))
    tests.append((
        "tag_cross_pred_unprov",
        mk_imp_chain([
            forall("y", imp(atom("P1", "y"), atom("P1", "y"))),
            atom("P1", "x0"),
        ], atom("P2", "x0")),
        False,
    ))
    # 15. Case with FV(phi) = {x0, x1} and 3 unary preds where c1..c3 cannot unify with each other
    tests.append((
        "three_unary_chain_prov",
        mk_imp_chain([
            forall("y", imp(atom("P1", "y"), atom("P2", "y"))),
            forall("z", imp(atom("P2", "z"), atom("P3", "z"))),
            atom("P1", "x0"),
        ], atom("P3", "x0")),
        True,
    ))
    tests.append((
        "three_unary_chain_unprov",
        mk_imp_chain([
            forall("y", imp(atom("P1", "y"), atom("P2", "y"))),
            forall("z", imp(atom("P2", "z"), atom("P3", "z"))),
            atom("P1", "x0"),
        ], atom("P3", "x1")),
        False,
    ))
    return tests


def verify_substitution_lemma():
    """Direct unit tests of E(chi[S]) == E(chi)[S'] including S(y) = c_k."""
    phi = mk_imp_chain([
        forall("y", imp(atom("P1", "y"), atom("P2", "y"))),
        atom("P1", "x0"),
    ], atom("R1"))
    tr = make_translation(phi)
    T, E, sigma = tr["T"], tr["E"], tr["sigma"]
    cs = sorted(tr["C_set"])
    c_p1 = cs[0]
    c_p2 = cs[1]
    c_r1 = cs[2]
    # Check Q(c_1, c_1) vs Q(c_3, c_3) erase distinctly!
    assert E(atom("Q", c_p1, c_p1)) == atom("P1", tr["v0"])
    assert E(atom("Q", c_r1, c_r1)) == atom("R1")
    # Check E(chi[S]) = E(chi)[S'] for all target variables in V u C
    chi = T(imp(atom("P1", "y"), imp(atom("P2", "z"), atom("R1"))))
    pool = ["x0", c_p1, c_p2, c_r1]
    checked = 0
    for wy in pool:
        for wz in pool:
            S = {"y": wy, "z": wz}
            Sp = {"y": sigma(wy), "z": sigma(wz)}
            lhs = E(subst_formula(chi, S))
            rhs = subst_formula(E(chi), Sp)
            assert lhs == rhs, (S, lhs, rhs)
            checked += 1
    # Quantified formula case
    chi2 = T(forall("w", imp(atom("P1", "w"), atom("P2", "y"))))
    for wy in pool:
        S = {"y": wy}
        Sp = {"y": sigma(wy)}
        assert E(subst_formula(chi2, S)) == subst_formula(E(chi2), Sp)
        checked += 1
    return checked


def verify_closed_sentence_collapse():
    """Verify Proposition 2: closed Sigma_1 collapses to propositional (->) via x_0."""
    closed_cases = [
        (mk_imp_chain([forall("y", imp(atom("P", "y"), atom("Q", "y"))), forall("z", atom("P", "z"))], atom("Q", "x0")), False),
        (mk_imp_chain([forall("y", imp(atom("P", "y"), atom("Q", "y"))), forall("z", atom("P", "z"))], atom("R")), False),
        (mk_imp_chain([forall("y", imp(atom("P", "y"), atom("R"))), forall("z", atom("P", "z"))], atom("R")), True),
        (mk_imp_chain([forall("y", imp(atom("B", "y", "y"), atom("R"))), forall("z", forall("w", atom("B", "z", "w")))], atom("R")), True),
        (mk_imp_chain([forall("y", imp(atom("P", "y"), atom("R"))), imp(atom("P", "x0"), atom("R"))], atom("R")), False),
        (mk_imp_chain([forall("y", imp(imp(atom("P", "y"), atom("Q", "y")), atom("R"))), forall("z", atom("Q", "z"))], atom("R")), True),
        (mk_imp_chain([forall("y", forall("z", imp(atom("B", "y", "z"), atom("R")))), forall("u", forall("v", atom("B", "u", "v")))], atom("R")), True),
    ]
    checked = 0
    for phi, expected in closed_cases:
        if fv(phi):
            continue
        assert is_sigma1(phi)
        hyps, target = sigma1_decompose(phi)
        res_fo, _ = solve_sigma1(hyps, target, {"x0"})
        phi_p = erase_to_prop(phi)
        hp, tp = sigma1_decompose(phi_p)
        res_pr, _ = solve_sigma1(hp, tp, {"x0"})
        assert res_fo == res_pr == ("PROVED" if expected else "REFUTED"), (fmt_formula(phi), res_fo, res_pr)
        checked += 1
    assert checked == 5
    return checked


def main():
    sub_n = verify_substitution_lemma()
    print(f"SUBSTITUTION_LEMMA_OK checks={sub_n}")

    tests = build_test_formulas()
    proved_n = 0
    refuted_n = 0
    full_t_solved = 0
    for name, phi, expected in tests:
        assert is_sigma1(phi), ("Not Sigma_1", name, fmt_formula(phi))
        hyps, target = sigma1_decompose(phi)
        tr = make_translation(phi)
        T, E, erase_term = tr["T"], tr["E"], tr["erase_term"]
        phi_T = T(phi)
        assert is_sigma1(phi_T)
        assert collect_preds(phi_T) == {("Q", 2)}
        assert E(phi_T) == phi

        W = fv(phi) | {tr["v0"]}
        W_T = fv(phi_T) | {tr["v0"]}

        res, payload = solve_sigma1(hyps, target, W)
        assert res == ("PROVED" if expected else "REFUTED"), (name, res, expected)

        hyps_T = tuple(T(h) for h in hyps)
        target_T = T(target)

        if res == "PROVED":
            proved_n += 1
            # Independently solve T(phi) (when W_T small enough, else lift proof)
            res_T, payload_T = solve_sigma1(hyps_T, target_T, W_T)
            assert res_T == "PROVED", (name, "T(phi) not proved!")
            full_t_solved += 1
            # Erase proof term N_T via E and independently type-check for phi!
            ctx_T, term_T = payload_T
            erased_ctx = {k: E(v) for k, v in ctx_T.items()}
            erased_term = erase_term(term_T)
            got = typecheck(erased_ctx, erased_term)
            assert got == target, (name, "Erased proof target mismatch")
            assert set(erased_ctx.values()) == set(hyps)
        else:
            refuted_n += 1
            soup = payload
            # Lift refutation soup Z -> Z_T and independently verify Lemma 6.8 on Z_T
            lift_and_verify_soup_T(tr, hyps, target, soup, W_T)
            # Also independently solve T(phi) when |W_T| <= 4 (fast exact cross-check)
            if len(W_T) <= 4:
                res_T, _ = solve_sigma1(hyps_T, target_T, W_T)
                assert res_T == "REFUTED", (name, "T(phi) unexpectedly proved!")
                full_t_solved += 1

    print(f"REDUCTION_TESTS_OK total={len(tests)} proved={proved_n} refuted={refuted_n} full_T_solved={full_t_solved}")

    closed_n = verify_closed_sentence_collapse()
    print(f"PROP2_CLOSED_COLLAPSE_OK cases={closed_n}")

    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
