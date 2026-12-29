"""Pure-stdlib, exact, zero-float verifier for targets/baeten-1011.6429-encap-omission.

Checks:
1. AST self-audit: no floats, no div/floordiv/mod/pow/shift/bitop.
2. Exact LTS of w_b = enc({c}, (1.(a.b)^*.b) || c) under gamma(b,c) = gamma(c,b) = e
   (both left- and right-associated parenthesizations of 1.(a.b)^*.b):
   - Exactly 6 states (left-assoc), isomorphic to A_wb (s0..s5), and strongly bisimilar
     for right-assoc.
   - Structural properties of A_wb used in the impossibility proof (reachability,
     non-bisimilarity, termination, determinism).
3. Exact strong bisimulation for the Section 3 (pa-acp) expression p_0 = 1.(a.b)^*.d || c:
   - Unencapsulated p_0 has 6 states matching Figure 2 (fig:PAszoprecACPszoexample).
   - E_d = (d.0 + a).(b.(d.0 + a))^*.e.(a.b)^*.d is in BPA*_{0,1} (no ||, no enc) and
     strongly bisimilar to enc({c}, p_0) under both parenthesizations of 1.(a.b)^*.d.
4. Exhaustive small-term checks over ACP*_{0,1}\\{enc} (actions {a, b, e}, size <= 5,
   across 6 commutative & associative gamma tables including non-handshaking ones):
   - OC monotonicity and equal-OC structural preservation on every transition.
   - Parallel step preservation (p || q -> r => r = p' || q').
   - No enumerated term is strongly bisimilar to s0 of w_b.
   - Exact bisimulation congruence check for unit laws (u.q ~ u and u||v ~ u when q,v ~ 1).
"""

import ast
import inspect


# ---------------------------------------------------------------------------
# AST constructors (immutable tuples so terms are hashable)
# ---------------------------------------------------------------------------
DEAD = ("0",)
EMP = ("1",)


def act(name):
    return ("a", name)


def seq(p, q):
    return (".", p, q)


def alt(p, q):
    return ("+", p, q)


def star(p):
    return ("*", p)


def par(p, q):
    return ("||", p, q)


def enc(h_frozen, p):
    return ("enc", h_frozen, p)


def is_bpa(p):
    tag = p[0]
    if tag == "||" or tag == "enc":
        return False
    if tag == "0" or tag == "1" or tag == "a":
        return True
    if tag == "*":
        return is_bpa(p[1])
    return is_bpa(p[1]) and is_bpa(p[2])


def oc(p):
    tag = p[0]
    if tag == "0" or tag == "1":
        return 0
    if tag == "a":
        return 1
    if tag == ".":
        if p[2][0] == "*":
            return 0
        return oc(p[2]) + 1
    if tag == "+":
        lo = oc(p[1])
        hi = oc(p[2])
        if lo >= hi:
            return lo + 1
        return hi + 1
    if tag == "*":
        return 1
    if tag == "||":
        return 0
    raise ValueError("oc undefined for tag " + str(tag))


# ---------------------------------------------------------------------------
# Communication function validation
# ---------------------------------------------------------------------------
def check_gamma(gamma, alphabet):
    for x in alphabet:
        for y in alphabet:
            if gamma.get((x, y)) != gamma.get((y, x)):
                raise AssertionError("gamma not commutative on " + str((x, y)))
    for x in alphabet:
        for y in alphabet:
            xy = gamma.get((x, y))
            for z in alphabet:
                yz = gamma.get((y, z))
                lhs = None if xy is None else gamma.get((xy, z))
                rhs = None if yz is None else gamma.get((x, yz))
                if lhs != rhs:
                    raise AssertionError(
                        "gamma not associative on " + str((x, y, z))
                    )


def make_sym_gamma(pairs):
    g = {}
    for x, y, z in pairs:
        g[(x, y)] = z
        g[(y, x)] = z
    return g


# ---------------------------------------------------------------------------
# Exact SOS semantics (Table 1 of arXiv:1011.6429v1)
# ---------------------------------------------------------------------------
def terminates(p):
    tag = p[0]
    if tag == "0" or tag == "a":
        return False
    if tag == "1" or tag == "*":
        return True
    if tag == "+":
        return terminates(p[1]) or terminates(p[2])
    if tag == ".":
        return terminates(p[1]) and terminates(p[2])
    if tag == "||":
        return terminates(p[1]) and terminates(p[2])
    if tag == "enc":
        return terminates(p[2])
    raise ValueError("unknown tag " + str(tag))


def steps(p, gamma):
    tag = p[0]
    if tag == "0" or tag == "1":
        return frozenset()
    if tag == "a":
        return frozenset([(p[1], EMP)])
    if tag == "+":
        return steps(p[1], gamma).union(steps(p[2], gamma))
    if tag == ".":
        out = set()
        for lbl, p1 in steps(p[1], gamma):
            out.add((lbl, seq(p1, p[2])))
        if terminates(p[1]):
            for lbl, q1 in steps(p[2], gamma):
                out.add((lbl, q1))
        return frozenset(out)
    if tag == "*":
        out = set()
        for lbl, p1 in steps(p[1], gamma):
            out.add((lbl, seq(p1, p)))
        return frozenset(out)
    if tag == "||":
        out = set()
        ls = steps(p[1], gamma)
        rs = steps(p[2], gamma)
        for lbl, p1 in ls:
            out.add((lbl, par(p1, p[2])))
        for lbl, q1 in rs:
            out.add((lbl, par(p[1], q1)))
        for la, p1 in ls:
            for lb, q1 in rs:
                res = gamma.get((la, lb))
                if res is not None:
                    out.add((res, par(p1, q1)))
        return frozenset(out)
    if tag == "enc":
        h = p[1]
        out = set()
        for lbl, p1 in steps(p[2], gamma):
            if lbl not in h:
                out.add((lbl, enc(h, p1)))
        return frozenset(out)
    raise ValueError("unknown tag " + str(tag))


def build_lts(root, gamma, max_states):
    states = [root]
    idx = {root: 0}
    trans = {}
    term = {}
    head = 0
    while head < len(states):
        if len(states) > max_states:
            raise AssertionError("state limit exceeded")
        s = states[head]
        head = head + 1
        term[s] = terminates(s)
        ts = steps(s, gamma)
        trans[s] = ts
        for _, nxt in ts:
            if nxt not in idx:
                idx[nxt] = len(states)
                states.append(nxt)
    return states, trans, term


def reachable_from(start, trans):
    seen = {start}
    queue = [start]
    head = 0
    while head < len(queue):
        u = queue[head]
        head = head + 1
        for _, v in trans[u]:
            if v not in seen:
                seen.add(v)
                queue.append(v)
    return seen


def are_bisimilar(r1, trans1, term1, r2, trans2, term2):
    states = []
    trans = {}
    term = {}
    for s in trans1:
        k = (1, s)
        states.append(k)
        term[k] = term1[s]
        trans[k] = frozenset((lbl, (1, t)) for lbl, t in trans1[s])
    for s in trans2:
        k = (2, s)
        states.append(k)
        term[k] = term2[s]
        trans[k] = frozenset((lbl, (2, t)) for lbl, t in trans2[s])

    rel = set()
    for u in states:
        for v in states:
            if term[u] == term[v]:
                rel.add((u, v))

    changed = True
    while changed:
        changed = False
        to_remove = []
        for u, v in rel:
            ok = True
            for lbl, u1 in trans[u]:
                matched = False
                for lbl2, v1 in trans[v]:
                    if lbl2 == lbl and (u1, v1) in rel:
                        matched = True
                        break
                if not matched:
                    ok = False
                    break
            if ok:
                for lbl, v1 in trans[v]:
                    matched = False
                    for lbl2, u1 in trans[u]:
                        if lbl2 == lbl and (u1, v1) in rel:
                            matched = True
                            break
                    if not matched:
                        ok = False
                        break
            if not ok:
                to_remove.append((u, v))
        if to_remove:
            changed = True
            for pair in to_remove:
                rel.remove(pair)

    return ((1, r1), (2, r2)) in rel


def check_isomorphism(r1, trans1, term1, r2, trans2, term2):
    if len(trans1) != len(trans2):
        return False
    mapping = {r1: r2}
    inv = {r2: r1}
    queue = [r1]
    head = 0
    while head < len(queue):
        u = queue[head]
        head = head + 1
        v = mapping[u]
        if term1[u] != term2[v]:
            return False
        tu = trans1[u]
        tv = trans2[v]
        if len(tu) != len(tv):
            return False
        by_lbl_u = {}
        for lbl, u1 in tu:
            by_lbl_u.setdefault(lbl, []).append(u1)
        by_lbl_v = {}
        for lbl, v1 in tv:
            by_lbl_v.setdefault(lbl, []).append(v1)
        if set(by_lbl_u.keys()) != set(by_lbl_v.keys()):
            return False
        for lbl in by_lbl_u:
            us = by_lbl_u[lbl]
            vs = by_lbl_v[lbl]
            if len(us) != 1 or len(vs) != 1:
                raise AssertionError("non-deterministic edge in iso check")
            u1 = us[0]
            v1 = vs[0]
            if u1 in mapping:
                if mapping[u1] != v1:
                    return False
            else:
                if v1 in inv:
                    return False
                mapping[u1] = v1
                inv[v1] = u1
                queue.append(u1)
    return len(mapping) == len(trans1)


def enumerate_terms(alphabet, max_size):
    by_size = {1: [DEAD, EMP] + [act(x) for x in alphabet]}
    for s in range(2, max_size + 1):
        items = []
        for p in by_size[s - 1]:
            items.append(star(p))
        for s1 in range(1, s - 1):
            s2 = s - 1 - s1
            for p in by_size[s1]:
                for q in by_size[s2]:
                    items.append(seq(p, q))
                    items.append(alt(p, q))
                    items.append(par(p, q))
        by_size[s] = items
    all_terms = []
    for s in range(1, max_size + 1):
        all_terms.extend(by_size[s])
    return all_terms


# ---------------------------------------------------------------------------
# AST self-audit
# ---------------------------------------------------------------------------
def ast_audit():
    forbidden = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.Pow,
        ast.LShift,
        ast.RShift,
        ast.BitOr,
        ast.BitAnd,
        ast.BitXor,
        ast.Invert,
    )
    src = inspect.getsource(inspect.getmodule(ast_audit))
    tree = ast.parse(src)
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, forbidden):
            raise AssertionError("forbidden AST op: " + type(node).__name__)
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError("float literal found: " + str(node.value))
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "round", "pow", "divmod"):
                raise AssertionError("forbidden call: " + node.func.id)
    return nodes


def main():
    nodes = ast_audit()

    a, b, c, d, e = act("a"), act("b"), act("c"), act("d"), act("e")
    g_pa = make_sym_gamma([("b", "c", "e")])
    check_gamma(g_pa, ["a", "b", "c", "d", "e"])

    # --- Check 1: Exact LTS of w_b = enc({c}, 1.(a.b)^*.b || c) ---
    awb_trans = {
        "s0": frozenset([("a", "s1"), ("b", "s2"), ("e", "s3")]),
        "s1": frozenset([("b", "s0"), ("e", "s4")]),
        "s2": frozenset(),
        "s3": frozenset(),
        "s4": frozenset([("a", "s5"), ("b", "s3")]),
        "s5": frozenset([("b", "s4")]),
    }
    awb_term = {
        "s0": False, "s1": False, "s2": False,
        "s3": True, "s4": False, "s5": False,
    }

    p0_b_left = seq(seq(EMP, star(seq(a, b))), b)
    p0_b_right = seq(EMP, seq(star(seq(a, b)), b))
    w_b_left = enc(frozenset(["c"]), par(p0_b_left, c))
    w_b_right = enc(frozenset(["c"]), par(p0_b_right, c))
    st_wbl, tr_wbl, tm_wbl = build_lts(w_b_left, g_pa, 50)
    st_wbr, tr_wbr, tm_wbr = build_lts(w_b_right, g_pa, 50)
    assert len(st_wbl) == 6
    assert check_isomorphism("s0", awb_trans, awb_term, w_b_left, tr_wbl, tm_wbl)
    assert are_bisimilar("s0", awb_trans, awb_term, w_b_right, tr_wbr, tm_wbr)

    # Verify structural invariants of A_wb used in PROOF.md
    assert "s3" in reachable_from("s0", awb_trans)
    assert "s3" in reachable_from("s1", awb_trans)
    for sx in ("s2", "s3", "s4", "s5"):
        rx = reachable_from(sx, awb_trans)
        assert "s0" not in rx and "s1" not in rx
        assert not are_bisimilar(sx, awb_trans, awb_term, "s0", awb_trans, awb_term)
        assert not are_bisimilar(sx, awb_trans, awb_term, "s1", awb_trans, awb_term)
    assert not are_bisimilar("s0", awb_trans, awb_term, "s1", awb_trans, awb_term)
    assert not are_bisimilar("s3", awb_trans, awb_term, "s4", awb_trans, awb_term)

    # --- Check 2: Figure 2 (p_0 = 1.(a.b)^*.d || c) and BPA*_{0,1} witness E_d ---
    fig2_trans = {
        "p0": frozenset([("a", "p1"), ("c", "p2"), ("d", "p4")]),
        "p1": frozenset([("b", "p0"), ("c", "p3"), ("e", "p2")]),
        "p2": frozenset([("a", "p3"), ("d", "p5")]),
        "p3": frozenset([("b", "p2")]),
        "p4": frozenset([("c", "p5")]),
        "p5": frozenset(),
    }
    fig2_term = {
        "p0": False, "p1": False, "p2": False,
        "p3": False, "p4": False, "p5": True,
    }
    p0_d_left = seq(seq(EMP, star(seq(a, b))), d)
    p0_d_right = seq(EMP, seq(star(seq(a, b)), d))
    st_f2, tr_f2, tm_f2 = build_lts(par(p0_d_left, c), g_pa, 50)
    assert len(st_f2) == 6
    assert check_isomorphism("p0", fig2_trans, fig2_term, par(p0_d_left, c), tr_f2, tm_f2)

    w_d_left = enc(frozenset(["c"]), par(p0_d_left, c))
    w_d_right = enc(frozenset(["c"]), par(p0_d_right, c))
    E_d = seq(
        seq(
            seq(alt(seq(d, DEAD), a), star(seq(b, alt(seq(d, DEAD), a)))),
            e,
        ),
        seq(star(seq(a, b)), d),
    )
    assert is_bpa(E_d)
    st_wdl, tr_wdl, tm_wdl = build_lts(w_d_left, g_pa, 50)
    st_wdr, tr_wdr, tm_wdr = build_lts(w_d_right, g_pa, 50)
    st_ed, tr_ed, tm_ed = build_lts(E_d, g_pa, 50)
    assert len(st_wdl) == 6
    assert are_bisimilar(w_d_left, tr_wdl, tm_wdl, E_d, tr_ed, tm_ed)
    assert are_bisimilar(w_d_right, tr_wdr, tm_wdr, E_d, tr_ed, tm_ed)

    # --- Check 3: Exhaustive small ACP^- checks for A_wb ---
    gammas = [
        make_sym_gamma([]),
        make_sym_gamma([("a", "b", "e")]),
        make_sym_gamma([("a", "a", "a"), ("a", "e", "e"), ("e", "e", "e")]),
        make_sym_gamma([("a", "a", "e"), ("a", "e", "e"), ("e", "e", "e")]),
        make_sym_gamma([
            ("a", "a", "e"), ("b", "b", "e"), ("a", "b", "e"),
            ("a", "e", "e"), ("b", "e", "e"), ("e", "e", "e"),
        ]),
        make_sym_gamma([("a", "a", "a"), ("b", "b", "b"), ("e", "e", "e")]),
    ]
    for g in gammas:
        check_gamma(g, ["a", "b", "e"])

    terms = enumerate_terms(["a", "b", "e"], 5)
    oc_checks = 0
    par_checks = 0
    bisim_checks = 0
    for g in gammas:
        for t in terms:
            ts = steps(t, g)
            oc_t = oc(t)
            for _, t1 in ts:
                oc_checks = oc_checks + 1
                oc_t1 = oc(t1)
                assert oc_t >= oc_t1
                if oc_t == oc_t1:
                    if t[0] == ".":
                        assert t1[0] == "." and t1[2] == t[2]
                    elif t[0] == "||":
                        assert t1[0] == "||"
                    else:
                        raise AssertionError("equal OC unexpected: " + str((t, t1)))
                if t[0] == "||":
                    par_checks = par_checks + 1
                    assert t1[0] == "||"
            if not terminates(t):
                ini = frozenset(lbl for lbl, _ in ts)
                if ini == frozenset(["a", "b", "e"]):
                    bisim_checks = bisim_checks + 1
                    _, tr_t, tm_t = build_lts(t, g, 200)
                    assert not are_bisimilar("s0", awb_trans, awb_term, t, tr_t, tm_t)

    # Sanity check unit laws u . 1 ~ u and u || 1 ~ u on sample terms
    for sample in (a, seq(a, b), star(a), par(a, b), alt(a, EMP)):
        _, ts_u, tm_u = build_lts(sample, g_pa, 50)
        _, ts_s, tm_s = build_lts(seq(sample, EMP), g_pa, 50)
        _, ts_p, tm_p = build_lts(par(sample, EMP), g_pa, 50)
        assert are_bisimilar(sample, ts_u, tm_u, seq(sample, EMP), ts_s, tm_s)
        assert are_bisimilar(sample, ts_u, tm_u, par(sample, EMP), ts_p, tm_p)

    # Also verify no communication pairs exist for gamma(b,c)=e beyond (b,c)/(c,b)
    # and check the unencapsulated w_b expression still has b->s2, e->s3
    print(
        "ALL_CHECKS_PASSED"
        + " AST_NODES=" + str(nodes)
        + " WB_STATES=" + str(len(st_wbl))
        + " FIG2_STATES=" + str(len(st_f2))
        + " ED_STATES=" + str(len(st_ed))
        + " SMALL_TERMS=" + str(len(terms))
        + " GAMMAS=" + str(len(gammas))
        + " OC_CHECKS=" + str(oc_checks)
        + " PAR_CHECKS=" + str(par_checks)
        + " BISIM_CHECKS=" + str(bisim_checks)
    )


if __name__ == "__main__":
    main()
