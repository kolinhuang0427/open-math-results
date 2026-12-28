"""Pure-integer self-check for aceto-fokkink-ingolfsdottir-luttik-lmcs2005-ccsh-obs-cong-finite-ax.

Verifies:
1. AST self-audit (pure stdlib ast+sys, zero floats, single open, Add/Sub/Mult only).
2. Original Table 1 / Table 2 strong split-2 checks (non-interleaving, Table 2 axioms, e_n).
3. Proposition 1: non-congruence of naive rooted weak bisimilarity (~=_c and ~=_{2S,c}) for |/ under Table 1.
4. Theorem 1 (Question 2, Table 1): soundness of E_c^H mod ~=^H_c, coarsest-congruence witness
   (incl. single-name alphabet), executable E_c^H normalization, and concrete E_c^H check of e_0..e_3.
5. Theorem 2 (Question 1, Table 1 split-2): soundness of E_{2S,c}^H mod ~=^H_{2S,c}, weak split-2
   cancellation & balance checks, and executable E_{2S,c}^H normalization.
6. Theorem 3 (weak-sync variant): congruence of ~=_{w,c}, soundness of HM1/HM3-HM6/M/T1-T3, explicit HM2
   failure witnesses mod ~=_{w} and ~=_{w,c}, e_0..e_3 soundness, E_split invariance of I_n, and sigma' zeroing check.
"""
import ast
import sys


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)
    imports = []
    open_calls = 0
    nodes = 0
    allowed_bin = (ast.Add, ast.Sub, ast.Mult)
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom disallowed")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "open":
                open_calls = open_calls + 1
        elif isinstance(node, ast.BinOp):
            if not isinstance(node.op, allowed_bin):
                raise AssertionError("Disallowed BinOp: " + type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            if not isinstance(node.op, (ast.UAdd, ast.USub, ast.Invert, ast.Not)):
                raise AssertionError("Disallowed UnaryOp: " + type(node.op).__name__)
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, float) or isinstance(node.value, complex):
                raise AssertionError("Non-integer numeric constant")
    assert sorted(imports) == ["ast", "sys"], imports
    assert open_calls == 1, open_calls
    print("AST_SELF_AUDIT=PASS nodes=" + str(nodes))


# Actions encoded as ints: 0 = tau, 1 = a, 2 = a_bar, 3 = b, 4 = b_bar
# Split-2 events: (0, mu) for mu in A, (1, a) for S(a), (2, a) for F(a)
TAU = 0
ACT_A = 1
ACT_ABAR = 2
ACT_B = 3
ACT_BBAR = 4
TAU_EV = (0, TAU)

ZERO = (0,)


def pre(mu, p):
    return (1, mu, p)


def pre_s(a, p):
    return (2, a, p)


def plus(p, q):
    return (3, p, q)


def par(p, q):
    return (4, p, q)


def hmerge(p, q):
    return (5, p, q)


def comp(a):
    if a == ACT_A:
        return ACT_ABAR
    if a == ACT_ABAR:
        return ACT_A
    if a == ACT_B:
        return ACT_BBAR
    if a == ACT_BBAR:
        return ACT_B
    raise AssertionError("not visible action")


def split2_steps(s):
    """Exact Table 1 SOS rules (p. 4) over S."""
    k = s[0]
    if k == 0:
        return []
    if k == 1:
        mu = s[1]
        p = s[2]
        res = [((0, mu), p)]
        if mu != TAU:
            res.append(((1, mu), pre_s(mu, p)))
        return res
    if k == 2:
        return [((2, s[1]), s[2])]
    if k == 3:
        return split2_steps(s[1]) + split2_steps(s[2])
    if k == 4:
        l_steps = split2_steps(s[1])
        r_steps = split2_steps(s[2])
        res = []
        for e, s2 in l_steps:
            res.append((e, par(s2, s[2])))
        for e, t2 in r_steps:
            res.append((e, par(s[1], t2)))
        for e1, s2 in l_steps:
            if e1[0] == 0 and e1[1] != TAU:
                ca = comp(e1[1])
                for e2, t2 in r_steps:
                    if e2[0] == 0 and e2[1] == ca:
                        res.append((TAU_EV, par(s2, t2)))
        return res
    if k == 5:
        l_steps = split2_steps(s[1])
        r_steps = split2_steps(s[2])
        res = []
        for e, s2 in l_steps:
            res.append((e, par(s2, s[2])))
        for e1, p2 in l_steps:
            if e1[0] == 0 and e1[1] != TAU:
                ca = comp(e1[1])
                for e2, q2 in r_steps:
                    if e2[0] == 0 and e2[1] == ca:
                        res.append((TAU_EV, par(p2, q2)))
        return res
    raise AssertionError("unknown state tag")


def std_steps(p):
    """Exact Table 1 SOS restricted to atomic actions A."""
    k = p[0]
    if k == 0:
        return []
    if k == 1:
        return [(p[1], p[2])]
    if k == 3:
        return std_steps(p[1]) + std_steps(p[2])
    if k == 4:
        l_steps = std_steps(p[1])
        r_steps = std_steps(p[2])
        res = [(e, par(s2, p[2])) for e, s2 in l_steps]
        res = res + [(e, par(p[1], t2)) for e, t2 in r_steps]
        for e1, s2 in l_steps:
            if e1 != TAU:
                ca = comp(e1)
                for e2, t2 in r_steps:
                    if e2 == ca:
                        res.append((TAU, par(s2, t2)))
        return res
    if k == 5:
        l_steps = std_steps(p[1])
        r_steps = std_steps(p[2])
        res = [(e, par(s2, p[2])) for e, s2 in l_steps]
        for e1, p2 in l_steps:
            if e1 != TAU:
                ca = comp(e1)
                for e2, q2 in r_steps:
                    if e2 == ca:
                        res.append((TAU, par(p2, q2)))
        return res
    raise AssertionError("unknown term tag")


def tau_closure(s, step_fn, tau_lbl):
    seen = {s}
    stack = [s]
    while stack:
        u = stack.pop()
        for e, v in step_fn(u):
            if e == tau_lbl and v not in seen:
                seen.add(v)
                stack.append(v)
    return frozenset(seen)


def weak_step(s, e, step_fn, tau_lbl):
    if e == tau_lbl:
        return tau_closure(s, step_fn, tau_lbl)
    out = set()
    for s1 in tau_closure(s, step_fn, tau_lbl):
        for e1, s2 in step_fn(s1):
            if e1 == e:
                out.update(tau_closure(s2, step_fn, tau_lbl))
    return frozenset(out)


def weak_nonempty_tau(s, step_fn, tau_lbl):
    out = set()
    for e, s1 in step_fn(s):
        if e == tau_lbl:
            out.update(tau_closure(s1, step_fn, tau_lbl))
    return frozenset(out)


def weak_hm_steps(p):
    """Weak-sync variant: p ->^a p', q =>^a_bar q' ==> p |/ q ->^tau p' | q'."""
    k = p[0]
    if k == 0:
        return []
    if k == 1:
        return [(p[1], p[2])]
    if k == 3:
        return weak_hm_steps(p[1]) + weak_hm_steps(p[2])
    if k == 4:
        l_steps = weak_hm_steps(p[1])
        r_steps = weak_hm_steps(p[2])
        res = [(e, par(s2, p[2])) for e, s2 in l_steps]
        res = res + [(e, par(p[1], t2)) for e, t2 in r_steps]
        for e1, s2 in l_steps:
            if e1 != TAU:
                ca = comp(e1)
                for e2, t2 in r_steps:
                    if e2 == ca:
                        res.append((TAU, par(s2, t2)))
        return res
    if k == 5:
        l_steps = weak_hm_steps(p[1])
        res = [(e, par(s2, p[2])) for e, s2 in l_steps]
        for e1, p2 in l_steps:
            if e1 != TAU:
                ca = comp(e1)
                for q2 in weak_step(p[2], ca, weak_hm_steps, TAU):
                    res.append((TAU, par(p2, q2)))
        return res
    raise AssertionError("unknown term tag")


def reachable(roots, step_fn):
    seen = set(roots)
    stack = list(roots)
    while stack:
        u = stack.pop()
        for _, v in step_fn(u):
            if v not in seen:
                seen.add(v)
                stack.append(v)
    return seen


def weak_bisim_rel(roots, step_fn, tau_lbl):
    states = list(reachable(roots, step_fn))
    tc = {s: tau_closure(s, step_fn, tau_lbl) for s in states}
    ws = {}
    for s in states:
        d = {tau_lbl: tc[s]}
        lbls = set()
        for s1 in tc[s]:
            for e, _ in step_fn(s1):
                if e != tau_lbl:
                    lbls.add(e)
        for e in lbls:
            d[e] = weak_step(s, e, step_fn, tau_lbl)
        ws[s] = d
    rel = {(s, t) for s in states for t in states}
    changed = True
    while changed:
        changed = False
        new_rel = set()
        for s, t in rel:
            ok = True
            for e, s1 in step_fn(s):
                targs = ws[t].get(e, frozenset())
                if not any((s1, t1) in rel for t1 in targs):
                    ok = False
                    break
            if ok:
                for e, t1 in step_fn(t):
                    targs = ws[s].get(e, frozenset())
                    if not any((s1, t1) in rel for s1 in targs):
                        ok = False
                        break
            if ok:
                new_rel.add((s, t))
            else:
                changed = True
        rel = new_rel
    return rel


def is_wb(p, q, step_fn, tau_lbl):
    return (p, q) in weak_bisim_rel([p, q], step_fn, tau_lbl)


def is_rooted_weak(p, q, step_fn, tau_lbl):
    wb = weak_bisim_rel([p, q], step_fn, tau_lbl)

    def match(u, v):
        for e, u1 in step_fn(u):
            if e == tau_lbl:
                targs = weak_nonempty_tau(v, step_fn, tau_lbl)
            else:
                targs = weak_step(v, e, step_fn, tau_lbl)
            if not any((u1, v1) in wb for v1 in targs):
                return False
        return True

    return match(p, q) and match(q, p)


def is_cong_h(p, q, step_fn, tau_lbl):
    """Exact (C1')+(C2): strong visible start + weak tau tail; nonempty weak tau."""
    wb = weak_bisim_rel([p, q], step_fn, tau_lbl)

    def match(u, v):
        for e, u1 in step_fn(u):
            if e == tau_lbl:
                targs = weak_nonempty_tau(v, step_fn, tau_lbl)
            else:
                targs = set()
                for e1, v1 in step_fn(v):
                    if e1 == e:
                        targs.update(tau_closure(v1, step_fn, tau_lbl))
            if not any((u1, v2) in wb for v2 in targs):
                return False
        return True

    return match(p, q) and match(q, p)


def make_strong_bisim(step_fn):
    memo = {}

    def bisim(s, t):
        key = (s, t)
        if key in memo:
            return memo[key]
        ss = step_fn(s)
        ts = step_fn(t)
        for e, s2 in ss:
            if not any(e2 == e and bisim(s2, t2) for e2, t2 in ts):
                memo[key] = False
                return False
        for e, t2 in ts:
            if not any(e2 == e and bisim(s2, t2) for e2, s2 in ss):
                memo[key] = False
                return False
        memo[key] = True
        return True

    return bisim


def a_pow(n):
    t = ZERO
    for _ in range(n):
        t = pre(ACT_A, t)
    return t


def sum_list(items):
    if not items:
        return ZERO
    acc = items[0]
    for item in items[1:]:
        acc = plus(acc, item)
    return acc


def p_n(n):
    return sum_list([pre(ACT_ABAR, a_pow(i)) for i in range(n + 1)])


def e_n_pair(n):
    pn = p_n(n)
    lhs = hmerge(pre(ACT_A, ZERO), pn)
    rhs = plus(pre(ACT_A, pn), sum_list([pre(TAU, a_pow(i)) for i in range(n + 1)]))
    return lhs, rhs


def norm_nf1(p):
    """Executable E_c^H normalization to prefix-sum normal form NF_1."""
    k = p[0]
    if k == 0:
        return ()
    if k == 1:
        return ((p[1], norm_nf1(p[2])),)
    if k == 3:
        return norm_nf1(p[1]) + norm_nf1(p[2])
    if k == 4:
        return norm_hm1(norm_nf1(p[1]), norm_nf1(p[2])) + norm_hm1(norm_nf1(p[2]), norm_nf1(p[1]))
    if k == 5:
        return norm_hm1(norm_nf1(p[1]), norm_nf1(p[2]))
    raise AssertionError("unknown term tag")


def nf1_to_term(nf):
    return sum_list([pre(mu, nf1_to_term(q)) for mu, q in nf])


def norm_hm1(nq, nr):
    out = []
    for mu, q1 in nq:
        if mu == TAU:
            out.append((TAU, norm_hm1(q1, nr) + norm_hm1(nr, q1)))
        else:
            out.append((mu, norm_hm1(q1, nr) + norm_hm1(nr, q1)))
            ca = comp(mu)
            for nu, r1 in nr:
                if nu == ca:
                    out.append((TAU, norm_hm1(q1, r1) + norm_hm1(r1, q1)))
    return tuple(out)


def norm_nf2s(p):
    """Executable E_{2S,c}^H normalization to NF_{2S}."""
    k = p[0]
    if k == 0:
        return ()
    if k == 1:
        mu = p[1]
        sub = norm_nf2s(p[2])
        if mu == TAU:
            return ((TAU, sub),)
        return ((mu, sub, ()),)
    if k == 3:
        return norm_nf2s(p[1]) + norm_nf2s(p[2])
    if k == 4:
        n1 = norm_nf2s(p[1])
        n2 = norm_nf2s(p[2])
        return norm_hm2s(n1, n2) + norm_hm2s(n2, n1)
    if k == 5:
        return norm_hm2s(norm_nf2s(p[1]), norm_nf2s(p[2]))
    raise AssertionError("unknown term tag")


def nf2s_to_term(nf):
    items = []
    for s in nf:
        if s[0] == TAU:
            items.append(pre(TAU, nf2s_to_term(s[1])))
        else:
            items.append(hmerge(pre(s[0], nf2s_to_term(s[1])), pre(TAU, nf2s_to_term(s[2]))))
    return sum_list(items)


def norm_par2s(n1, n2):
    return norm_hm2s(n1, n2) + norm_hm2s(n2, n1)


def norm_hm2s(nq, nr):
    out = []
    for s in nq:
        if s[0] == TAU:
            out.append((TAU, norm_par2s(s[1], nr)))
        else:
            a_act, p1, q1 = s
            rhat = norm_par2s(((TAU, q1),), nr)
            out.append((a_act, p1, rhat))
            ca = comp(a_act)
            for t in rhat:
                if t[0] == ca:
                    _, rj, wj = t
                    out.append((TAU, norm_par2s(p1, norm_par2s(rj, ((TAU, wj),)))))
    return tuple(out)


def check_strong_baseline():
    b2s = make_strong_bisim(split2_steps)
    bstd = make_strong_bisim(std_steps)
    a = pre(ACT_A, ZERO)
    b = pre(ACT_B, ZERO)
    assert not b2s(par(a, b), plus(par(a, b), pre(ACT_A, b)))
    assert not b2s(par(a, b), plus(pre(ACT_A, b), pre(ACT_B, a)))
    assert bstd(par(a, b), plus(pre(ACT_A, b), pre(ACT_B, a)))
    for n in range(4):
        lhs, rhs = e_n_pair(n)
        assert bstd(lhs, rhs)
        assert not b2s(lhs, rhs)
    print("CHECK_1_STRONG_BASELINE=PASS e_n=0..3")


def check_prop1_non_congruence():
    s1 = plus(pre(TAU, pre(ACT_ABAR, ZERO)), pre(ACT_ABAR, ZERO))
    s2 = pre(TAU, pre(ACT_ABAR, ZERO))
    assert is_rooted_weak(s1, s2, std_steps, TAU)
    assert is_rooted_weak(s1, s2, split2_steps, TAU_EV)
    lhs = hmerge(pre(ACT_A, ZERO), s1)
    rhs = hmerge(pre(ACT_A, ZERO), s2)
    assert not is_wb(lhs, rhs, std_steps, TAU)
    assert not is_wb(lhs, rhs, split2_steps, TAU_EV)
    # Single-name alphabet {tau, a, a_bar} coarseness witnesses
    assert not is_wb(hmerge(plus(pre(ACT_A, ZERO), a_pow(3)), s1),
                     hmerge(plus(pre(ACT_A, ZERO), a_pow(3)), s2), std_steps, TAU)
    p_a = plus(pre(TAU, pre(ACT_A, ZERO)), pre(ACT_A, ZERO))
    q_a = pre(TAU, pre(ACT_A, ZERO))
    assert not is_wb(hmerge(plus(pre(ACT_ABAR, ZERO), a_pow(3)), p_a),
                     hmerge(plus(pre(ACT_ABAR, ZERO), a_pow(3)), q_a), std_steps, TAU)
    print("CHECK_2_PROP1_NONCONG=PASS")


def check_thm1_ec_h():
    a = pre(ACT_A, ZERO)
    abar = pre(ACT_ABAR, ZERO)
    b = pre(ACT_B, ZERO)
    tau = pre(TAU, ZERO)
    pool = [ZERO, a, abar, b, tau, pre(TAU, abar), plus(abar, a), plus(abar, tau)]
    checks = 0
    for x in pool:
        assert is_cong_h(plus(x, x), x, std_steps, TAU)  # A3
        assert is_cong_h(plus(x, ZERO), x, std_steps, TAU)  # A4
        assert is_cong_h(hmerge(x, ZERO), x, std_steps, TAU)  # HM3
        assert is_cong_h(hmerge(ZERO, x), ZERO, std_steps, TAU)  # HM4
        assert is_cong_h(pre(ACT_A, pre(TAU, x)), pre(ACT_A, x), std_steps, TAU)  # T1
        assert is_cong_h(pre(TAU, pre(TAU, x)), pre(TAU, x), std_steps, TAU)  # T1_tau
        checks = checks + 6
    for x in pool[:6]:
        for y in pool[:6]:
            assert is_cong_h(plus(x, y), plus(y, x), std_steps, TAU)  # A1
            assert is_cong_h(hmerge(pre(TAU, x), y), pre(TAU, par(x, y)), std_steps, TAU)  # HM5
            assert is_cong_h(par(x, y), plus(hmerge(x, y), hmerge(y, x)), std_steps, TAU)  # M
            assert is_cong_h(pre(ACT_A, plus(x, pre(TAU, y))),
                             plus(pre(ACT_A, plus(x, pre(TAU, y))), pre(ACT_A, y)), std_steps, TAU)  # T3
            assert is_cong_h(pre(TAU, plus(x, pre(TAU, y))),
                             plus(pre(TAU, plus(x, pre(TAU, y))), pre(TAU, y)), std_steps, TAU)  # T3_tau
            checks = checks + 5
    for z in pool[:5]:
        for x in pool[:5]:
            assert is_cong_h(pre(ACT_A, plus(z, plus(pre(TAU, x), x))),
                             pre(ACT_A, plus(z, pre(TAU, x))), std_steps, TAU)  # T2_sub
            assert is_cong_h(pre(TAU, plus(z, plus(pre(TAU, x), x))),
                             pre(TAU, plus(z, pre(TAU, x))), std_steps, TAU)  # T2_sub_tau
            checks = checks + 2
    for z in pool[:4]:
        for y1 in pool[:4]:
            for y2 in pool[:4]:
                assert is_cong_h(plus(plus(z, y1), y2), plus(z, plus(y1, y2)), std_steps, TAU)  # A2
                assert is_cong_h(hmerge(plus(z, y1), y2), plus(hmerge(z, y2), hmerge(y1, y2)), std_steps, TAU)  # HM1
                assert is_cong_h(
                    hmerge(z, plus(y1, y2)),
                    plus(hmerge(z, plus(y1, pre(TAU, plus(y1, y2)))),
                         hmerge(z, plus(y2, pre(TAU, plus(y1, y2))))),
                    std_steps, TAU,
                )  # E_split
                checks = checks + 3
    for z in pool[:3]:
        for y1 in pool[:3]:
            for y2 in pool[:3]:
                for w in pool[:3]:
                    assert is_cong_h(
                        hmerge(z, plus(plus(y1, y2), pre(TAU, plus(plus(y1, y2), w)))),
                        plus(hmerge(z, plus(y1, pre(TAU, plus(plus(y1, y2), w)))),
                             hmerge(z, plus(y2, pre(TAU, plus(plus(y1, y2), w))))),
                        std_steps, TAU,
                    )  # E_peel
                    checks = checks + 1
    for x in pool[:4]:
        for y in pool[:4]:
            for w in pool[:4]:
                assert is_cong_h(
                    hmerge(pre(ACT_A, x), plus(pre(ACT_ABAR, y), pre(TAU, plus(pre(ACT_ABAR, y), w)))),
                    plus(pre(ACT_A, par(x, plus(pre(ACT_ABAR, y), w))), pre(TAU, par(x, y))),
                    std_steps, TAU,
                )  # E_elim_eq
                assert is_cong_h(
                    hmerge(pre(ACT_A, x), plus(pre(ACT_B, y), pre(TAU, plus(pre(ACT_B, y), w)))),
                    pre(ACT_A, par(x, plus(pre(ACT_B, y), w))),
                    std_steps, TAU,
                )  # E_elim_neq
                assert is_cong_h(
                    hmerge(pre(ACT_A, x), plus(pre(TAU, y), pre(TAU, plus(pre(TAU, y), w)))),
                    pre(ACT_A, par(x, plus(pre(TAU, y), w))),
                    std_steps, TAU,
                )  # E_elim_tau
                checks = checks + 3
    # Executable E_c^H normalization check incl. e_0..e_3
    norm_terms = [
        hmerge(a, p_n(0)),
        hmerge(a, p_n(1)),
        hmerge(a, p_n(2)),
        hmerge(a, p_n(3)),
        hmerge(hmerge(a, abar), a),
        par(hmerge(a, abar), plus(a, pre(TAU, abar))),
    ]
    for t in norm_terms:
        nt = nf1_to_term(norm_nf1(t))
        assert is_cong_h(t, nt, std_steps, TAU)
    for n in range(4):
        lhs, rhs = e_n_pair(n)
        assert is_cong_h(lhs, rhs, std_steps, TAU)
    # T2 fails in ~=^H_c
    assert not is_cong_h(plus(pre(TAU, abar), abar), pre(TAU, abar), std_steps, TAU)
    print("CHECK_3_THM1_EC_H=PASS ax_checks=" + str(checks) + " norm_terms=" + str(len(norm_terms)))


def check_thm2_e2s_c_h():
    a = pre(ACT_A, ZERO)
    abar = pre(ACT_ABAR, ZERO)
    b = pre(ACT_B, ZERO)
    tau = pre(TAU, ZERO)
    pool = [ZERO, a, abar, b, tau, pre(TAU, abar), plus(abar, a), plus(abar, tau)]
    checks = 0
    for x in pool[:6]:
        assert is_cong_h(hmerge(pre(ACT_A, x), pre(TAU, ZERO)), pre(ACT_A, x), split2_steps, TAU_EV)  # HM3_tau
        assert is_cong_h(pre(ACT_A, pre(TAU, x)), pre(ACT_A, x), split2_steps, TAU_EV)  # T1
        assert is_cong_h(pre(TAU, pre(TAU, x)), pre(TAU, x), split2_steps, TAU_EV)  # T1_tau
        checks = checks + 3
    for x in pool[:5]:
        for y in pool[:5]:
            assert is_cong_h(pre(TAU, plus(x, pre(TAU, y))),
                             plus(pre(TAU, plus(x, pre(TAU, y))), pre(TAU, y)), split2_steps, TAU_EV)  # T3_t
            assert is_cong_h(pre(ACT_A, plus(x, plus(pre(TAU, y), y))),
                             pre(ACT_A, plus(x, pre(TAU, y))), split2_steps, TAU_EV)  # T2_sub
            checks = checks + 2
    for x in pool[:4]:
        for y in pool[:4]:
            for w in pool[:4]:
                assert is_cong_h(
                    hmerge(pre(ACT_A, x), pre(TAU, plus(y, pre(TAU, w)))),
                    plus(hmerge(pre(ACT_A, x), pre(TAU, plus(y, pre(TAU, w)))),
                         hmerge(pre(ACT_A, x), pre(TAU, w))),
                    split2_steps, TAU_EV,
                )  # T3_s2
                assert is_cong_h(
                    hmerge(x, plus(y, w)),
                    plus(hmerge(x, plus(y, pre(TAU, plus(y, w)))),
                         hmerge(x, plus(w, pre(TAU, plus(y, w))))),
                    split2_steps, TAU_EV,
                )  # E_split
                assert is_cong_h(
                    hmerge(pre(ACT_A, x), plus(pre(TAU, y), pre(TAU, plus(pre(TAU, y), w)))),
                    hmerge(pre(ACT_A, x), pre(TAU, plus(pre(TAU, y), w))),
                    split2_steps, TAU_EV,
                )  # E_elim_tau_2S
                checks = checks + 3
    for x in pool[:3]:
        for y in pool[:3]:
            for u in [ZERO, pre(TAU, ZERO), abar]:
                for w in [ZERO, b]:
                    assert is_cong_h(
                        hmerge(pre(ACT_A, x), plus(hmerge(pre(ACT_ABAR, y), u),
                                                   pre(TAU, plus(hmerge(pre(ACT_ABAR, y), u), w)))),
                        plus(hmerge(pre(ACT_A, x), pre(TAU, plus(hmerge(pre(ACT_ABAR, y), u), w))),
                             pre(TAU, par(x, par(y, u)))),
                        split2_steps, TAU_EV,
                    )  # E_elim_eq_2S
                    assert is_cong_h(
                        hmerge(pre(ACT_A, x), plus(hmerge(pre(ACT_B, y), u),
                                                   pre(TAU, plus(hmerge(pre(ACT_B, y), u), w)))),
                        hmerge(pre(ACT_A, x), pre(TAU, plus(hmerge(pre(ACT_B, y), u), w))),
                        split2_steps, TAU_EV,
                    )  # E_elim_neq_2S
                    checks = checks + 2
    # Executable E_{2S,c}^H normalization checks
    norm_terms = [
        hmerge(a, p_n(0)),
        hmerge(a, p_n(1)),
        hmerge(a, p_n(2)),
        par(a, b),
        hmerge(hmerge(a, abar), b),
    ]
    for t in norm_terms:
        nt = nf2s_to_term(norm_nf2s(t))
        assert is_cong_h(t, nt, split2_steps, TAU_EV)
    # Weak split-2 cancellation check (Lemma 3.3)
    cpool = [ZERO, a, abar, pre(TAU, a), plus(a, pre(TAU, b))]
    c_checks = 0
    for p in cpool[:4]:
        for q in cpool[:4]:
            for p1 in cpool:
                for q1 in cpool:
                    if is_wb(par(pre_s(ACT_A, p), p1), par(pre_s(ACT_A, q), q1), split2_steps, TAU_EV):
                        assert is_wb(p, q, split2_steps, TAU_EV)
                        assert is_wb(p1, q1, split2_steps, TAU_EV)
                    c_checks = c_checks + 1
    # Prime-swap witness showing ~=^H_{2S,c} != ~=^*_{2S,c}
    t_bc = hmerge(pre(ACT_A, pre(ACT_B, ZERO)), pre(TAU, pre(ACT_ABAR, ZERO)))
    t_cb = hmerge(pre(ACT_A, pre(ACT_ABAR, ZERO)), pre(TAU, pre(ACT_B, ZERO)))
    ps = plus(plus(t_bc, t_cb), pre(TAU, t_bc))
    qs = plus(t_cb, pre(TAU, t_bc))
    assert not is_cong_h(ps, qs, split2_steps, TAU_EV)
    assert is_wb(ps, qs, split2_steps, TAU_EV)
    # Check ps, qs satisfy (C1'_V) + (C2) as well!
    wb_pq = weak_bisim_rel([ps, qs], split2_steps, TAU_EV)
    for u, v in [(ps, qs), (qs, ps)]:
        for e, u1 in split2_steps(u):
            if e == TAU_EV:
                targs = weak_nonempty_tau(v, split2_steps, TAU_EV)
            elif e[0] == 0:
                targs = set()
                for e1, v1 in split2_steps(v):
                    if e1 == e:
                        targs.update(tau_closure(v1, split2_steps, TAU_EV))
            else:
                targs = weak_step(v, e, split2_steps, TAU_EV)
            assert any((u1, v2) in wb_pq for v2 in targs)
    print("CHECK_4_THM2_E2SC_H=PASS ax_checks=" + str(checks) + " cancel_checks=" + str(c_checks))


def check_thm3_weak_hm():
    a = pre(ACT_A, ZERO)
    abar = pre(ACT_ABAR, ZERO)
    b = pre(ACT_B, ZERO)
    tau = pre(TAU, ZERO)
    s1 = plus(pre(TAU, abar), abar)
    s2 = pre(TAU, abar)
    # 1. ~=_{w,c} IS a congruence for |/ on test pairs
    pool = [ZERO, a, abar, b, tau, pre(TAU, a), pre(TAU, abar), s1, plus(pre(TAU, a), a)]
    assert is_rooted_weak(s1, s2, weak_hm_steps, TAU)
    for p in pool:
        assert is_rooted_weak(hmerge(p, s1), hmerge(p, s2), weak_hm_steps, TAU)
        assert is_rooted_weak(hmerge(s1, p), hmerge(s2, p), weak_hm_steps, TAU)
    # 2. e_0..e_3 sound modulo ~=_{w,c}
    for n in range(4):
        lhs, rhs = e_n_pair(n)
        assert is_rooted_weak(lhs, rhs, weak_hm_steps, TAU)
    # 3. HM1, HM3-HM6, M, T1-T3 sound modulo ~=_{w,c}; HM2 FAILS modulo ~=_{w} and ~=_{w,c}!
    for x in pool[:6]:
        for y in pool[:6]:
            assert is_rooted_weak(hmerge(pre(TAU, x), y), pre(TAU, par(x, y)), weak_hm_steps, TAU)  # HM5
            assert is_rooted_weak(hmerge(x, pre(TAU, y)), hmerge(x, y), weak_hm_steps, TAU)  # tau-right
            for w_term in pool[:3]:
                for z_term in pool[:3]:
                    hm6_l = hmerge(pre(ACT_A, x), plus(hmerge(pre(ACT_ABAR, y), w_term), z_term))
                    hm6_r = plus(hm6_l, pre(TAU, par(x, par(y, w_term))))
                    assert is_rooted_weak(hm6_l, hm6_r, weak_hm_steps, TAU)  # Table 2 HM6
            assert is_rooted_weak(par(x, y), plus(hmerge(x, y), hmerge(y, x)), weak_hm_steps, TAU)  # M
            assert is_rooted_weak(pre(ACT_A, plus(x, pre(TAU, y))),
                                  plus(pre(ACT_A, plus(x, pre(TAU, y))), pre(ACT_A, y)), weak_hm_steps, TAU)  # T3
        assert is_rooted_weak(hmerge(x, ZERO), x, weak_hm_steps, TAU)  # HM3
        assert is_rooted_weak(hmerge(ZERO, x), ZERO, weak_hm_steps, TAU)  # HM4
        assert is_rooted_weak(pre(ACT_A, pre(TAU, x)), pre(ACT_A, x), weak_hm_steps, TAU)  # T1
        assert is_rooted_weak(plus(pre(TAU, x), x), pre(TAU, x), weak_hm_steps, TAU)  # T2
    for x in pool[:4]:
        for y in pool[:4]:
            for z in pool[:4]:
                assert is_rooted_weak(hmerge(plus(x, y), z), plus(hmerge(x, z), hmerge(y, z)), weak_hm_steps, TAU)  # HM1
    # Explicit HM2 counterexamples mod ~=_{w} and ~=_{w,c} (|Lambda|=1 and |Lambda|>=2)
    bbar = pre(ACT_BBAR, ZERO)
    hm2_l1 = hmerge(hmerge(a, abar), pre(ACT_A, abar))
    hm2_r1 = hmerge(a, par(abar, pre(ACT_A, abar)))
    assert not is_wb(hm2_l1, hm2_r1, weak_hm_steps, TAU)
    assert not is_rooted_weak(hm2_l1, hm2_r1, weak_hm_steps, TAU)
    hm2_l2 = hmerge(hmerge(a, b), pre(ACT_BBAR, abar))
    hm2_r2 = hmerge(a, par(b, pre(ACT_BBAR, abar)))
    assert not is_wb(hm2_l2, hm2_r2, weak_hm_steps, TAU)
    assert not is_rooted_weak(hm2_l2, hm2_r2, weak_hm_steps, TAU)
    # 4. E_split preserves I_n in weak_hm: a0 |/ (A0 + t(p_2)) still hits ALL 3 tau-derivatives a^0, a^1, a^2!
    p2 = p_n(2)
    q_half = plus(pre(ACT_ABAR, ZERO), pre(TAU, p2))
    assert is_wb(q_half, p2, weak_hm_steps, TAU)
    u_half = hmerge(a, q_half)
    wb_u = weak_bisim_rel([u_half, a_pow(0), a_pow(1), a_pow(2)], weak_hm_steps, TAU)
    hit = set()
    for m, s in weak_hm_steps(u_half):
        if m == TAU:
            for i in range(3):
                if (s, a_pow(i)) in wb_u:
                    hit.add(i)
    assert hit == {0, 1, 2}, hit
    # Contrast: under Table 1 std_steps, u_half hits ONLY {0}!
    wb_s = weak_bisim_rel([u_half, a_pow(0), a_pow(1), a_pow(2)], std_steps, TAU)
    hit_std = set()
    for m, s in std_steps(u_half):
        if m == TAU:
            for i in range(3):
                if (s, a_pow(i)) in wb_s:
                    hit_std.add(i)
    assert hit_std == {0}, hit_std
    # 5. Concrete sigma' zeroing witness: (a0 |/ p_2) + z  vs  a p_2 + z  with sigma(z) = tau a^0 + tau a^1 + tau a^2
    z_val = sum_list([pre(TAU, a_pow(i)) for i in range(3)])
    assert is_rooted_weak(plus(hmerge(a, p2), z_val), plus(pre(ACT_A, p2), z_val), weak_hm_steps, TAU)
    assert not is_rooted_weak(plus(hmerge(a, p2), ZERO), plus(pre(ACT_A, p2), ZERO), weak_hm_steps, TAU)
    print("CHECK_5_THM3_WEAK_HM=PASS e_n=0..3 sw_whm=3 sw_std=1")


def main():
    ast_self_audit()
    check_strong_baseline()
    check_prop1_non_congruence()
    check_thm1_ec_h()
    check_thm2_e2s_c_h()
    check_thm3_weak_hm()
    print("ALL_CHECKS_PASSED")
    print("PASS")


if __name__ == "__main__":
    main()
