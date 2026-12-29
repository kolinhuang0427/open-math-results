"""Exact zero-import, zero-float verifier for Bloom-Fokkink-van Glabbeek (arXiv:cs/0204039v1) L3979-4012."""

ACTIONS = ("a", "b", "c", "d", "e", "f")
ALPHA_MASKS = tuple(range(1 << len(ACTIONS)))


def var_occ_positions(term, var_name, path_is_liquid, lam):
    """Return list of booleans (True = Lambda-liquid occurrence) for var_name in term."""
    kind = term[0]
    if kind == "var":
        if term[1] == var_name:
            return [path_is_liquid]
        return []
    sym = term[1]
    args = term[2]
    out = []
    for i, sub in enumerate(args):
        arg_liq = path_is_liquid and ((sym, i + 1) in lam)
        out.extend(var_occ_positions(sub, var_name, arg_liq, lam))
    return out


def vars_in_term(term):
    if term[0] == "var":
        return {term[1]}
    res = set()
    for sub in term[2]:
        res |= vars_in_term(sub)
    return res


def check_rule_safety(name, src, tgt, pos_prems, neg_prems, lam, reading):
    """Check ntyft, pure, well-founded, bounded lookahead, and RS/RT/R/FT safety.

    pos_prems: list of (lhs_term, act, rhs_var_name)
    neg_prems: list of (lhs_term, act)
    reading: "A" (L1021-1023 verbatim) or "B" (redefined companion to L3983-3985)
    """
    # ntyft check (L936-943): source has 1 function symbol, distinct vars; pos RHS distinct vars not in src
    if src[0] != "app":
        return None, name + ": source is not an app"
    src_vars_list = []
    for sub in src[2]:
        if sub[0] != "var":
            return None, name + ": nested symbol in source"
        src_vars_list.append(sub[1])
    if len(src_vars_list) != len(set(src_vars_list)):
        return None, name + ": repeated var in source"
    src_vars = set(src_vars_list)

    pos_rhs = []
    for lhs, act, rhs in pos_prems:
        if rhs in src_vars:
            return None, name + ": pos RHS in source"
        if rhs in pos_rhs:
            return None, name + ": duplicate pos RHS"
        pos_rhs.append(rhs)
    pos_rhs_set = set(pos_rhs)

    # Pure / no free variables (L955-959)
    all_vars = set(src_vars) | set(vars_in_term(tgt)) | pos_rhs_set
    for lhs, act, rhs in pos_prems:
        all_vars |= vars_in_term(lhs)
    for lhs, act in neg_prems:
        all_vars |= vars_in_term(lhs)
    if all_vars != (src_vars | pos_rhs_set):
        return None, name + ": free variable present"

    # Dependency graph acyclicity (finite rule => acyclic <=> well-founded & bounded lookahead)
    edges = {v: set() for v in all_vars}
    for lhs, act, rhs in pos_prems:
        for v in vars_in_term(lhs):
            edges[v].add(rhs)
    # Detect cycle by DFS coloring
    color = {v: 0 for v in all_vars}

    def has_cycle(u):
        color[u] = 1
        for w in edges[u]:
            if color[w] == 1:
                return True
            if color[w] == 0 and has_cycle(w):
                return True
        color[u] = 2
        return False

    for v in all_vars:
        if color[v] == 0 and has_cycle(v):
            return None, name + ": cycle in dependency graph"

    # Lookahead premises (L3986-3987): positive premise whose RHS occurs in LHS of some premise
    all_prem_lhs_vars = set()
    for lhs, act, rhs in pos_prems:
        all_prem_lhs_vars |= vars_in_term(lhs)
    for lhs, act in neg_prems:
        all_prem_lhs_vars |= vars_in_term(lhs)
    prem_has_lookahead = [rhs in all_prem_lhs_vars for lhs, act, rhs in pos_prems]

    # Check informal L3981 condition: lookahead only on frozen source vars
    for i, (lhs, act, rhs) in enumerate(pos_prems):
        if prem_has_lookahead[i]:
            if lhs[0] != "var" or lhs[1] not in src_vars:
                return None, name + ": lookahead premise LHS not a source var"
            if len(var_occ_positions(src, lhs[1], True, lam)) != 1:
                return None, name + ": lookahead premise var not unique in src"
            if var_occ_positions(src, lhs[1], True, lam)[0]:
                return None, name + ": lookahead premise on liquid source var"

    # Compute propagated / polled occurrences under Reading A or B
    tgt_vars = vars_in_term(tgt)
    pos_is_propagated = [False] * len(pos_prems)
    pos_is_polled = [False] * len(pos_prems)

    if reading == "A":
        for i, (lhs, act, rhs) in enumerate(pos_prems):
            if rhs in tgt_vars:
                pos_is_propagated[i] = True
            else:
                pos_is_polled[i] = True
    elif reading == "B":
        # Exact definition paired with L3983-3985:
        # occ in tgt -> propagated; occ in neg prem LHS -> polled;
        # occ in pos prem LHS with RHS polled or propagated -> propagated;
        # occ in pos prem LHS with RHS neither polled nor propagated -> polled.
        var_is_prop_or_poll = set(tgt_vars)
        for lhs, act in neg_prems:
            var_is_prop_or_poll |= vars_in_term(lhs)
        pos_is_propagated = [False] * len(pos_prems)
        for _ in range(len(pos_prems) + 2):
            for i, (lhs, act, rhs) in enumerate(pos_prems):
                if rhs in var_is_prop_or_poll:
                    pos_is_propagated[i] = True
            var_is_prop_or_poll = set(tgt_vars)
            for lhs, act in neg_prems:
                var_is_prop_or_poll |= vars_in_term(lhs)
            for i, (lhs, act, rhs) in enumerate(pos_prems):
                if pos_is_propagated[i]:
                    var_is_prop_or_poll |= vars_in_term(lhs)
        pos_is_polled = [not fl for fl in pos_is_propagated]
        # Verify fixed-point equation: a pos premise is propagated iff its RHS
        # occurs in target, in a neg premise LHS, or in a pos premise LHS that is
        # propagated or polled (closing the mutually recursive condition).
        changed = True
        while changed:
            changed = False
            active = set(tgt_vars)
            for lhs, act in neg_prems:
                active |= vars_in_term(lhs)
            for i, (lhs, act, rhs) in enumerate(pos_prems):
                if pos_is_propagated[i] or pos_is_polled[i]:
                    active |= vars_in_term(lhs)
            for i, (lhs, act, rhs) in enumerate(pos_prems):
                want_prop = rhs in active
                if pos_is_propagated[i] != want_prop:
                    pos_is_propagated[i] = want_prop
                    pos_is_polled[i] = not want_prop
                    changed = True
    else:
        return None, "bad reading"

    # Lambda-floating variables (L1055-1057)
    floating = set(pos_rhs_set)
    for v in src_vars:
        occs = var_occ_positions(src, v, True, lam)
        if len(occs) == 1 and occs[0]:
            floating.add(v)

    rs_safe = True
    rt_safe = True
    r_safe = True
    ft_safe = True

    for v in floating:
        prop_occs = []  # list of (is_liquid, in_lookahead_pos_prem)
        for is_liq in var_occ_positions(tgt, v, True, lam):
            prop_occs.append((is_liq, False))
        poll_occs = []  # list of (is_liquid, is_positive_prem)
        for i, (lhs, act, rhs) in enumerate(pos_prems):
            for is_liq in var_occ_positions(lhs, v, True, lam):
                if pos_is_propagated[i]:
                    prop_occs.append((is_liq, prem_has_lookahead[i]))
                elif pos_is_polled[i]:
                    poll_occs.append((is_liq, True))
        for lhs, act in neg_prems:
            for is_liq in var_occ_positions(lhs, v, True, lam):
                poll_occs.append((is_liq, False))

        # RS (L3990-3993): only propagated at liquid pos, and not in pos prem with lookahead
        for is_liq, in_la in prop_occs:
            if (not is_liq) or in_la:
                rs_safe = False
        # RT (L3994-3995): moreover propagated at most once, at liquid pos
        if len(prop_occs) > 1:
            rt_safe = False
        # R (L3997-3998): moreover not both propagated and polled
        if len(prop_occs) > 0 and len(poll_occs) > 0:
            r_safe = False
        # FT (L4000-4002): moreover polled at most once, at liquid pos in pos prem
        if len(poll_occs) > 1:
            ft_safe = False
        for is_liq, is_pos in poll_occs:
            if (not is_liq) or (not is_pos):
                ft_safe = False

    rt_safe = rs_safe and rt_safe
    r_safe = rt_safe and r_safe
    ft_safe = r_safe and ft_safe
    return (rs_safe, rt_safe, r_safe, ft_safe), ""


def build_rules_p1():
    def v(nm):
        return ("var", nm)

    def app(sym, args):
        return ("app", sym, tuple(args))

    rules = []
    for alpha in ACTIONS:
        rules.append(("pref_" + alpha, app(alpha, [v("x")]), v("x"), [], []))
        rules.append(("plusL_" + alpha, app("+", [v("x1"), v("x2")]), v("y"), [(v("x1"), alpha, "y")], []))
        rules.append(("plusR_" + alpha, app("+", [v("x1"), v("x2")]), v("y"), [(v("x2"), alpha, "y")], []))
    rules.append((
        "g1",
        app("g1", [v("y")]),
        app("0", []),
        [(v("y"), "b", "u"), (v("u"), "d", "v")],
        [],
    ))
    rules.append((
        "h1",
        app("h1", [v("x")]),
        app("0", []),
        [(v("x"), "a", "y")],
        [(app("g1", [v("y")]), "e")],
    ))
    return rules


def build_rules_p2():
    def v(nm):
        return ("var", nm)

    def app(sym, args):
        return ("app", sym, tuple(args))

    rules = []
    for alpha in ACTIONS:
        rules.append(("pref_" + alpha, app(alpha, [v("x")]), v("x"), [], []))
        rules.append(("plusL_" + alpha, app("+", [v("x1"), v("x2")]), v("y"), [(v("x1"), alpha, "y")], []))
        rules.append(("plusR_" + alpha, app("+", [v("x1"), v("x2")]), v("y"), [(v("x2"), alpha, "y")], []))
    rules.append((
        "g",
        app("g", [v("y")]),
        app("0", []),
        [
            (v("y"), "b", "u1"),
            (v("u1"), "c", "v1"),
            (v("y"), "b", "u2"),
            (v("u2"), "d", "v2"),
        ],
        [],
    ))
    rules.append((
        "h",
        app("h", [v("x")]),
        app("0", []),
        [(v("x"), "a", "y"), (app("g", [v("y")]), "e", "z")],
        [],
    ))
    return rules


# Term constructors for operational semantics evaluation
ZERO = ("0",)


def pref(act, sub):
    return ("pref", act, sub)


def plus(t1, t2):
    return ("plus", t1, t2)


def op1(name, sub):
    return (name, sub)


def eval_transitions(term):
    """Exact ws-provable outgoing transitions (act, target) for stratified TSSs P1 and P2."""
    kind = term[0]
    if kind == "0":
        return set()
    if kind == "pref":
        return {(term[1], term[2])}
    if kind == "plus":
        return eval_transitions(term[1]) | eval_transitions(term[2])
    if kind == "g1":
        y = term[1]
        for a1, u in eval_transitions(y):
            if a1 == "b":
                for a2, vv in eval_transitions(u):
                    if a2 == "d":
                        return {("e", ZERO)}
        return set()
    if kind == "h1":
        x = term[1]
        for a1, y in eval_transitions(x):
            if a1 == "a":
                g1_tr = eval_transitions(op1("g1", y))
                if not any(act == "e" for act, _ in g1_tr):
                    return {("f", ZERO)}
        return set()
    if kind == "g":
        y = term[1]
        has_bc = False
        has_bd = False
        for a1, u in eval_transitions(y):
            if a1 == "b":
                for a2, vv in eval_transitions(u):
                    if a2 == "c":
                        has_bc = True
                    if a2 == "d":
                        has_bd = True
        if has_bc and has_bd:
            return {("e", ZERO)}
        return set()
    if kind == "h":
        x = term[1]
        for a1, y in eval_transitions(x):
            if a1 == "a":
                if any(act == "e" for act, _ in eval_transitions(op1("g", y))):
                    return {("f", ZERO)}
        return set()
    raise ValueError("unknown term kind: " + str(kind))


def initials_mask(term):
    m = 0
    for act, _ in eval_transitions(term):
        m |= 1 << ACTIONS.index(act)
    return m


def collect_states(roots):
    seen = set()
    stack = list(roots)
    while stack:
        t = stack.pop()
        if t in seen:
            continue
        seen.add(t)
        for _, nxt in eval_transitions(t):
            if nxt not in seen:
                stack.append(nxt)
    return seen


def compute_ready_sim(states):
    """Greatest fixed point of ready simulation relation on finite state set."""
    init = {s: initials_mask(s) for s in states}
    trans = {s: eval_transitions(s) for s in states}
    rel = {(s, t) for s in states for t in states if init[s] == init[t]}
    changed = True
    while changed:
        changed = False
        drop = set()
        for s, t in rel:
            for act, s2 in trans[s]:
                if not any((act2 == act and (s2, t2) in rel) for act2, t2 in trans[t]):
                    drop.add((s, t))
                    break
        if drop:
            rel -= drop
            changed = True
    return rel


def ready_traces(root):
    res = set()
    inits = initials_mask(root)

    def dfs(s, cur):
        res.add(cur)
        for act, s2 in eval_transitions(s):
            dfs(s2, cur + (act, initials_mask(s2)))

    dfs(root, (inits,))
    return res


def ready_pairs(root):
    res = set()

    def dfs(s, trace):
        res.add((trace, initials_mask(s)))
        for act, s2 in eval_transitions(s):
            dfs(s2, trace + (act,))

    dfs(root, ())
    return res


def same_failure_traces(root1, root2):
    """Exact equality of failure trace sets over ANY action set A >= ACTIONS.

    A failure trace X_0 a_1 X_1 ... a_n X_n holds of p iff p has a ready trace
    R_0 a_1 R_1 ... a_n R_n with R_i disjoint from X_i (equivalently X_i <= A \\ R_i)
    for every i. Hence FT(p) <= FT(q) iff every ready trace of p is pointwise
    superset-dominated (in initials) by some ready trace of q with the same actions.
    """
    rt1 = ready_traces(root1)
    rt2 = ready_traces(root2)

    def dominated(rset_a, rset_b):
        for seq_a in rset_a:
            found = False
            for seq_b in rset_b:
                if len(seq_a) != len(seq_b):
                    continue
                ok = True
                for k in range(len(seq_a)):
                    if (k & 1) == 1:
                        if seq_a[k] != seq_b[k]:
                            ok = False
                            break
                    else:
                        # A \ init_a <= A \ init_b  <=>  init_b <= init_a
                        if (seq_b[k] & seq_a[k]) != seq_b[k]:
                            ok = False
                            break
                if ok:
                    found = True
                    break
            if not found:
                return False
        return True

    return dominated(rt1, rt2) and dominated(rt2, rt1)


def failure_pairs(root):
    res = set()

    def dfs(s, trace):
        inits = initials_mask(s)
        for ref in ALPHA_MASKS:
            if (inits & ref) == 0:
                res.add((trace, ref))
        for act, s2 in eval_transitions(s):
            dfs(s2, trace + (act,))

    dfs(root, ())
    return res


def main():
    lam = set()  # Lambda = emptyset (all arguments frozen)

    # 1. Verify syntactic safety of P1 and P2 under BOTH Reading A and Reading B
    for tss_name, rules, expect_ft in [
        ("P1", build_rules_p1(), {"h1": False}),
        ("P2", build_rules_p2(), {"h": False}),
    ]:
        for reading in ("A", "B"):
            for rname, src, tgt, pos_p, neg_p in rules:
                flags, err = check_rule_safety(rname, src, tgt, pos_p, neg_p, lam, reading)
                if flags is None:
                    print("FAIL syntax " + tss_name + " (" + reading + "): " + err)
                    return 1
                rs_ok, rt_ok, r_ok, ft_ok = flags
                if not (rs_ok and rt_ok and r_ok):
                    print("FAIL safety " + tss_name + " (" + reading + ") rule " + rname + ": " + str(flags))
                    return 1
                want_ft = expect_ft.get(rname, True)
                if ft_ok != want_ft:
                    print("FAIL FT flag " + tss_name + " (" + reading + ") rule " + rname + ": got " + str(ft_ok))
                    return 1
            print("OK syntax " + tss_name + " reading " + reading + ": all rules RS/RT/R equiv safe")

    # 2. Verify P1 counterexample: p ==_RS q, h1(p) !=_F h1(q)
    bc0 = pref("b", pref("c", ZERO))
    bd0 = pref("b", pref("d", ZERO))
    p1 = plus(pref("a", bc0), pref("a", plus(bc0, bd0)))
    q1 = pref("a", plus(bc0, bd0))
    hp1 = op1("h1", p1)
    hq1 = op1("h1", q1)

    st1 = collect_states([p1, q1, hp1, hq1])
    rs_rel1 = compute_ready_sim(st1)

    # Check explicit witness relation R from COUNTEREXAMPLE.md Section 2
    c0 = pref("c", ZERO)
    d0 = pref("d", ZERO)
    bcbd = plus(bc0, bd0)
    witness_r = {
        (p1, q1),
        (q1, p1),
        (bc0, bcbd),
        (bcbd, bcbd),
        (c0, c0),
        (d0, d0),
        (ZERO, ZERO),
    }
    for s, t in witness_r:
        if initials_mask(s) != initials_mask(t):
            print("FAIL P1 witness initials mismatch")
            return 1
        for act, s2 in eval_transitions(s):
            if not any((act2 == act and (s2, t2) in witness_r) for act2, t2 in eval_transitions(t)):
                print("FAIL P1 witness transition mismatch")
                return 1
    if (p1, q1) not in rs_rel1 or (q1, p1) not in rs_rel1:
        print("FAIL P1 not ready-simulation equivalent")
        return 1
    if ready_traces(p1) != ready_traces(q1):
        print("FAIL P1 ready traces differ")
        return 1
    if ready_pairs(p1) != ready_pairs(q1):
        print("FAIL P1 ready pairs differ")
        return 1
    if not same_failure_traces(p1, q1):
        print("FAIL P1 failure traces differ")
        return 1
    if failure_pairs(p1) != failure_pairs(q1):
        print("FAIL P1 failure pairs differ")
        return 1
    if eval_transitions(hp1) != {("f", ZERO)}:
        print("FAIL P1 h1(p) transitions: " + str(eval_transitions(hp1)))
        return 1
    if eval_transitions(hq1) != set():
        print("FAIL P1 h1(q) transitions: " + str(eval_transitions(hq1)))
        return 1
    if failure_pairs(hp1) == failure_pairs(hq1):
        print("FAIL P1 h1(p) and h1(q) not F-separated")
        return 1
    if same_failure_traces(hp1, hq1):
        print("FAIL P1 h1(p) and h1(q) not FT-separated")
        return 1
    if ready_pairs(hp1) == ready_pairs(hq1):
        print("FAIL P1 h1(p) and h1(q) not R-separated")
        return 1
    if ready_traces(hp1) == ready_traces(hq1):
        print("FAIL P1 h1(p) and h1(q) not RT-separated")
        return 1
    if (hp1, hq1) in rs_rel1 or (hq1, hp1) in rs_rel1:
        print("FAIL P1 h1(p) and h1(q) not RS-separated")
        return 1
    print(
        "OK P1: p ==_RS q (and RT/R/FT/F; |RT|="
        + str(len(ready_traces(p1)))
        + " |R|="
        + str(len(ready_pairs(p1)))
        + " |F|="
        + str(len(failure_pairs(p1)))
        + " FT_eq=True), h1(p)={f->0}, h1(q)=dead => all 5 equivs broken"
    )

    # 3. Verify positive P2 counterexample: p2 ==_RT q2 (and R/FT/F), h(p2) !=_F h(q2)
    p2 = pref("a", plus(bc0, bd0))
    q2 = plus(pref("a", bc0), pref("a", bd0))
    hp2 = op1("h", p2)
    hq2 = op1("h", q2)
    if ready_traces(p2) != ready_traces(q2):
        print("FAIL P2 ready traces differ")
        return 1
    if ready_pairs(p2) != ready_pairs(q2):
        print("FAIL P2 ready pairs differ")
        return 1
    if not same_failure_traces(p2, q2):
        print("FAIL P2 failure traces differ")
        return 1
    if failure_pairs(p2) != failure_pairs(q2):
        print("FAIL P2 failure pairs differ")
        return 1
    if eval_transitions(hp2) != {("f", ZERO)}:
        print("FAIL P2 h(p2) transitions: " + str(eval_transitions(hp2)))
        return 1
    if eval_transitions(hq2) != set():
        print("FAIL P2 h(q2) transitions: " + str(eval_transitions(hq2)))
        return 1
    if failure_pairs(hp2) == failure_pairs(hq2):
        print("FAIL P2 h(p2) and h(q2) not F-separated")
        return 1
    if same_failure_traces(hp2, hq2):
        print("FAIL P2 h(p2) and h(q2) not FT-separated")
        return 1
    print(
        "OK P2 (positive): p2 ==_RT q2 (and R/FT/F; |RT|="
        + str(len(ready_traces(p2)))
        + " |R|="
        + str(len(ready_pairs(p2)))
        + " |F|="
        + str(len(failure_pairs(p2)))
        + " FT_eq=True), h(p2)={f->0}, h(q2)=dead => RT/R/FT/F broken"
    )

    print("PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
