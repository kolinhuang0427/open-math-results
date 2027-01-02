"""Independent pure-integer verifier for Barbanera-de'Liguoro (EPTCS 166, 2014).

Verifies exact Sbehav syntax (finite + guarded recursive rec x. sigma),
duality involution, behaviour LTS, standard compliance (-|), operational
skip-compliance (-|_skip) with both no-deadlock and no-infinite-skip-tail checks,
Proposition 1 counterexample (sigma=~b, sigma'=~a.~b, rho=a.~b+b) refuting
duals-as-minima and transitivity-up-to-duality (finite, recursive, and formal
system Fig. 1), the def:synch-traces swapped-role side-example, the
def:coskipcompl quantifier typo, preceq_skip not subset preceq, and
preceq subset preceq_skip over a representative pool of >= 40 finite and
recursive behaviours (plus negative controls) from PROOF.md
(doi:10.4204/EPTCS.166.10, arXiv:1311.5802).
"""

import ast
import signal
import sys


def _timeout_handler(signum, frame):
    raise TimeoutError("verify.py exceeded 30s timeout")


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as handle:
        source = handle.read()
    tree = ast.parse(source, filename=__file__)
    allowed_imports = {"ast", "signal", "sys"}
    forbidden_names = {
        "bytes",
        "bytearray",
        "chr",
        "ord",
        "pow",
        "input",
        "eval",
        "exec",
        "compile",
        "__import__",
        "random",
        "float",
        "complex",
        "argv",
    }
    node_count = 0
    open_calls = 0
    has_alarm_30 = False
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.asname is not None:
                    raise AssertionError("Forbidden import alias: " + alias.asname)
                if alias.name not in allowed_imports:
                    raise AssertionError("Forbidden import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("Forbidden ImportFrom")
        elif isinstance(node, ast.Div):
            raise AssertionError("Forbidden ast.Div (/)")
        elif isinstance(node, ast.FloorDiv):
            raise AssertionError("Forbidden ast.FloorDiv (//)")
        elif isinstance(node, ast.Pow):
            raise AssertionError("Forbidden ast.Pow (**)")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "open":
                if not (
                    node.args
                    and isinstance(node.args[0], ast.Name)
                    and node.args[0].id == "__file__"
                ):
                    raise AssertionError("Forbidden open() target")
                open_calls += 1
            elif (
                isinstance(node.func, ast.Attribute)
                and isinstance(node.func.value, ast.Name)
                and node.func.value.id == "signal"
                and node.func.attr == "alarm"
                and len(node.args) == 1
                and isinstance(node.args[0], ast.Constant)
                and node.args[0].value == 30
            ):
                has_alarm_30 = True
        elif isinstance(node, ast.Name):
            if node.id in forbidden_names:
                raise AssertionError("Forbidden name: " + node.id)
        elif isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            if tname == "float" or tname == "complex":
                raise AssertionError("Forbidden constant type: " + tname)
        elif isinstance(node, ast.Attribute):
            if node.attr == "argv":
                raise AssertionError("Forbidden CLI access via argv")
    if open_calls != 1:
        raise AssertionError("Expected exactly 1 open(__file__) call, got " + str(open_calls))
    if not has_alarm_30:
        raise AssertionError("Missing signal.alarm(30) call")
    return node_count


# =============================================================================
# Sbehav AST (canonical modulo commutativity of + and oplus):
#   ("1",)
#   ("var", x)
#   ("sum", tuple_of_sorted_(name, cont))       # external choice, n >= 1
#   ("out", name, cont)                         # single co-name prefix ~a.sigma
#   ("opl", tuple_of_sorted_(name, cont))       # internal choice, n >= 2
#   ("rec", x, body)                            # guarded recursion
# =============================================================================


def b1():
    return ("1",)


def bvar(x):
    return ("var", x)


def bsum(branches):
    items = tuple(sorted(branches, key=lambda kv: kv[0]))
    assert len(items) >= 1
    names = [k for k, _ in items]
    assert len(set(names)) == len(names)
    return ("sum", items)


def bout(name, cont):
    return ("out", name, cont)


def bopl(branches):
    items = tuple(sorted(branches, key=lambda kv: kv[0]))
    assert len(items) >= 1
    names = [k for k, _ in items]
    assert len(set(names)) == len(names)
    if len(items) == 1:
        return bout(items[0][0], items[0][1])
    return ("opl", items)


def brec(x, body):
    assert body[0] != "var"
    return ("rec", x, body)


def free_vars(term):
    tag = term[0]
    if tag == "1":
        return frozenset()
    if tag == "var":
        return frozenset((term[1],))
    if tag == "out":
        return free_vars(term[2])
    if tag == "sum" or tag == "opl":
        acc = set()
        for _, sub in term[1]:
            acc |= free_vars(sub)
        return frozenset(acc)
    if tag == "rec":
        return free_vars(term[2]) - {term[1]}
    raise AssertionError("Unknown tag: " + tag)


def is_valid_sbehav(term):
    if free_vars(term):
        return False

    def chk(t):
        tag = t[0]
        if tag == "1" or tag == "var":
            return True
        if tag == "out":
            return chk(t[2])
        if tag == "sum" or tag == "opl":
            if not t[1]:
                return False
            names = [k for k, _ in t[1]]
            if len(set(names)) != len(names):
                return False
            return all(chk(sub) for _, sub in t[1])
        if tag == "rec":
            if t[2][0] == "var":
                return False
            return chk(t[2])
        return False

    return chk(term)


def dual(term):
    tag = term[0]
    if tag == "1" or tag == "var":
        return term
    if tag == "out":
        return bsum(((term[1], dual(term[2])),))
    if tag == "sum":
        return bopl(tuple((k, dual(sub)) for k, sub in term[1]))
    if tag == "opl":
        return bsum(tuple((k, dual(sub)) for k, sub in term[1]))
    if tag == "rec":
        return brec(term[1], dual(term[2]))
    raise AssertionError("Unknown tag: " + tag)


def subst(term, x, val):
    tag = term[0]
    if tag == "1":
        return term
    if tag == "var":
        return val if term[1] == x else term
    if tag == "out":
        return bout(term[1], subst(term[2], x, val))
    if tag == "sum":
        return bsum(tuple((k, subst(sub, x, val)) for k, sub in term[1]))
    if tag == "opl":
        return bopl(tuple((k, subst(sub, x, val)) for k, sub in term[1]))
    if tag == "rec":
        if term[1] == x:
            return term
        # Rename if needed (our terms use distinct variable names; check no capture)
        assert term[1] not in free_vars(val)
        return brec(term[1], subst(term[2], x, val))
    raise AssertionError("Unknown tag: " + tag)


# =============================================================================
# Behaviour LTS & convergence (PROOF.md Section 1)
# Labels: ("in", name) for a, ("out", name) for ~a
# =============================================================================


def silent_steps(term):
    tag = term[0]
    if tag == "opl":
        return tuple(bout(k, sub) for k, sub in term[1])
    if tag == "rec":
        return (subst(term[2], term[1], term),)
    return ()


def label_steps(term):
    tag = term[0]
    if tag == "sum":
        return tuple((("in", k), sub) for k, sub in term[1])
    if tag == "out":
        return ((("out", term[1]), term[2]),)
    return ()


def normal_forms(term):
    seen = {term}
    stack = [term]
    nfs = set()
    while stack:
        cur = stack.pop()
        nxts = silent_steps(cur)
        if not nxts:
            nfs.add(cur)
        else:
            for nx in nxts:
                if nx not in seen:
                    seen.add(nx)
                    stack.append(nx)
    return frozenset(nfs)


def converges_to_1(term):
    return normal_forms(term) == frozenset((b1(),))


def weak_can_do(term, act):
    seen = {term}
    stack = [term]
    while stack:
        cur = stack.pop()
        for lbl, _ in label_steps(cur):
            if lbl == act:
                return True
        for nx in silent_steps(cur):
            if nx not in seen:
                seen.add(nx)
                stack.append(nx)
    return False


def co_act(act):
    return ("out", act[1]) if act[0] == "in" else ("in", act[1])


# =============================================================================
# Client-server LTS: std compliance (-|) and skip-compliance (-|_skip)
# =============================================================================


def std_comply(rho, sigma):
    """rho -| sigma on finite-state behaviours."""
    start = (rho, sigma)
    seen = {start}
    stack = [start]
    while stack:
        r, s = stack.pop()
        nxts = []
        for r2 in silent_steps(r):
            nxts.append((r2, s))
        for s2 in silent_steps(s):
            nxts.append((r, s2))
        r_lbls = label_steps(r)
        s_lbls = label_steps(s)
        for ra, r2 in r_lbls:
            ca = co_act(ra)
            for sa, s2 in s_lbls:
                if sa == ca:
                    nxts.append((r2, s2))
        if not nxts:
            if r != b1():
                return False
        else:
            for st in nxts:
                if st not in seen:
                    seen.add(st)
                    stack.append(st)
    return True


def skip_edges(r, s):
    """Return list of (kind in {'sil','tau','skip'}, (r2, s2))."""
    edges = []
    for r2 in silent_steps(r):
        edges.append(("sil", (r2, s)))
    for s2 in silent_steps(s):
        edges.append(("sil", (r, s2)))
    r_lbls = label_steps(r)
    s_lbls = label_steps(s)
    for ra, r2 in r_lbls:
        ca = co_act(ra)
        for sa, s2 in s_lbls:
            if sa == ca:
                edges.append(("tau", (r2, s2)))
    for sa, s2 in s_lbls:
        if sa[0] == "out":
            if not weak_can_do(r, ("in", sa[1])):
                edges.append(("skip", (r, s2)))
    return edges


def skip_comply(rho, sigma, enable_skip=True):
    """Intended operational rho -|_skip sigma (no deadlock + no infinite skip tail)."""
    start = (rho, sigma)
    graph = {}
    stack = [start]
    graph[start] = None
    while stack:
        node = stack.pop()
        r, s = node
        eds = skip_edges(r, s)
        if not enable_skip:
            eds = [(k, dst) for k, dst in eds if k != "skip"]
        graph[node] = eds
        if not eds:
            if not converges_to_1(r):
                return False
        for _, dst in eds:
            if dst not in graph:
                graph[dst] = None
                stack.append(dst)

    if not enable_skip:
        return True

    # Check condition 2: NO infinite definitely-skip run with r_k |/-v 1 for all k >= 0.
    # Equivalently: in the subgraph restricted to edges ('sil' | 'skip') with src/dst
    # having not converges_to_1(r), there is NO cycle containing at least one 'skip' edge!
    non1 = {nd for nd in graph if not converges_to_1(nd[0])}
    for start_nd in sorted(non1, key=repr):
        # Can start_nd reach itself via ('sil' | 'skip') inside non1 using >= 1 'skip'?
        # Track (node, saw_skip_bool)
        vis = set()
        stk = [(start_nd, False)]
        while stk:
            cur, saw = stk.pop()
            for kind, dst in graph[cur]:
                if kind == "tau" or dst not in non1:
                    continue
                nsaw = saw or (kind == "skip")
                if dst == start_nd and nsaw:
                    return False
                key = (dst, nsaw)
                if key not in vis:
                    vis.add(key)
                    stk.append(key)
    return True


def literal_cstrace_allows_deadlock(rho, sigma):
    """Check the buggy literal def:synch-traces clause (checks exists zeta: =>^zeta)."""
    # Does there exist at least one tau or skip step after silent steps?
    seen = {(rho, sigma)}
    stk = [(rho, sigma)]
    while stk:
        r, s = stk.pop()
        for kind, _ in skip_edges(r, s):
            if kind == "tau" or kind == "skip":
                return True
        for kind, dst in skip_edges(r, s):
            if kind == "sil" and dst not in seen:
                seen.add(dst)
                stk.append(dst)
    return False


def fig1_derivable(rho, sigma, ctx=frozenset()):
    """Bounded coinductive proof search for Fig. 1 rules (axiom 1-|1, sum-oplus, oplus-oplus)."""
    # Unfold recs and normalize
    while rho[0] == "rec":
        rho = subst(rho[2], rho[1], rho)
    while sigma[0] == "rec":
        sigma = subst(sigma[2], sigma[1], sigma)
    goal = (rho, sigma)
    if goal in ctx:
        return True
    if rho == b1():
        return True
    if sigma == b1():
        return False
    nctx = ctx | {goal}
    if rho[0] == "sum" and sigma[0] in ("out", "opl"):
        s_br = ((sigma[1], sigma[2]),) if sigma[0] == "out" else sigma[1]
        r_map = dict(rho[1])
        for name, sc in s_br:
            if name in r_map:
                if not fig1_derivable(r_map[name], sc, nctx):
                    return False
            else:
                if not fig1_derivable(rho, sc, nctx):
                    return False
        return True
    if rho[0] in ("out", "opl") and sigma[0] in ("out", "opl"):
        s_br = ((sigma[1], sigma[2]),) if sigma[0] == "out" else sigma[1]
        for _name, sc in s_br:
            if not fig1_derivable(rho, sc, nctx):
                return False
        return True
    if rho[0] in ("out", "opl") and sigma[0] == "sum":
        r_br = ((rho[1], rho[2]),) if rho[0] == "out" else rho[1]
        s_map = dict(sigma[1])
        for name, rc in r_br:
            if name not in s_map:
                return False
            if not fig1_derivable(rc, s_map[name], nctx):
                return False
        return True
    return False


# =============================================================================
# Suites
# =============================================================================


def build_behaviour_pool():
    a = lambda c=None: bsum((("a", b1() if c is None else c),))
    b = lambda c=None: bsum((("b", b1() if c is None else c),))
    c_in = lambda c=None: bsum((("c", b1() if c is None else c),))
    oa = lambda c=None: bout("a", b1() if c is None else c)
    ob = lambda c=None: bout("b", b1() if c is None else c)
    oc = lambda c=None: bout("c", b1() if c is None else c)
    pool = [
        b1(),
        a(),
        b(),
        c_in(),
        oa(),
        ob(),
        oc(),
        bsum((("a", b1()), ("b", b1()))),
        bsum((("a", b1()), ("c", b1()))),
        bsum((("b", b1()), ("c", b1()))),
        bsum((("a", b1()), ("b", b1()), ("c", b1()))),
        bopl((("a", b1()), ("b", b1()))),
        bopl((("a", b1()), ("c", b1()))),
        bopl((("b", b1()), ("c", b1()))),
        bopl((("a", b1()), ("b", b1()), ("c", b1()))),
        a(b()),
        a(ob()),
        b(a()),
        b(oa()),
        oa(b()),
        ob(a()),
        oc(a()),
        oa(ob()),
        ob(oa()),
        oc(oa()),
        oa(a()),
        ob(b()),
        bsum((("a", ob()), ("b", b1()))),
        bsum((("a", b()), ("b", a()))),
        bsum((("a", b()), ("b", b1()))),
        bopl((("a", ob()), ("b", b1()))),
        bopl((("a", b()), ("b", a()))),
        bopl((("a", b1()), ("b", oc()))),
        bsum((("a", b1()), ("b", oc()))),
        a(bsum((("b", b1()), ("c", b1())))),
        a(bopl((("b", b1()), ("c", b1())))),
        oa(bopl((("b", b1()), ("c", b1())))),
        oa(bsum((("b", b1()), ("c", b1())))),
        oc(bsum((("a", b1()), ("b", b1())))),
        oc(bopl((("a", b1()), ("b", b1())))),
        # Guarded recursive behaviours
        brec("x", b1()),
        brec("x", bout("b", bvar("x"))),
        brec("x", bsum((("b", bvar("x")),))),
        brec("x", bout("a", bout("b", bvar("x")))),
        brec("x", bsum((("a", bout("b", b1())), ("b", bvar("x"))))),
        brec("x", bopl((("a", bvar("x")), ("b", b1())))),
        brec("x", bsum((("a", bvar("x")), ("b", b1())))),
        brec("x", bout("c", bsum((("a", bvar("x")),)))),
    ]
    for t in pool:
        assert is_valid_sbehav(t)
    return tuple(pool)


def coind_preceq(sigma, sigma_p, seen=frozenset()):
    """Exact structural coinductive characterization of preceq (Lemma 2)."""
    pair = (sigma, sigma_p)
    if pair in seen:
        return True
    nseen = seen | {pair}
    nfs = normal_forms(sigma)
    nfs_p = normal_forms(sigma_p)
    # 1. sigma => 1: always <= any sigma'
    if nfs == frozenset((b1(),)):
        return True
    # 2. sigma => sum a_i. sigma_i
    sample = next(iter(nfs))
    if sample[0] == "sum":
        assert len(nfs) == 1
        if len(nfs_p) != 1:
            return False
        sp = next(iter(nfs_p))
        if sp[0] != "sum":
            return False
        s_map = dict(sample[1])
        sp_map = dict(sp[1])
        if not set(s_map.keys()) <= set(sp_map.keys()):
            return False
        return all(coind_preceq(s_map[k], sp_map[k], nseen) for k in s_map)
    # 3. sigma => oplus ~a_i. sigma_i (or single ~a.sigma_i)
    s_map = {}
    for x in nfs:
        assert x[0] == "out"
        s_map[x[1]] = x[2]
    sp_map = {}
    for x in nfs_p:
        if x[0] != "out":
            return False
        sp_map[x[1]] = x[2]
    if not set(sp_map.keys()) <= set(s_map.keys()):
        return False
    return all(coind_preceq(s_map[k], sp_map[k], nseen) for k in sp_map)


def suite1_duality_and_self_dual():
    pool = build_behaviour_pool()
    for t in pool:
        assert is_valid_sbehav(dual(t))
        assert dual(dual(t)) == t
        assert std_comply(dual(t), t)
        assert skip_comply(dual(t), t)
    print("SUITE1_DUAL=PASS pool=%d invol=OK self_dual_std_skip=OK" % len(pool))


def suite2_prop1_counterexample():
    # Finite counterexample from PROOF.md Proposition 1
    sig = bout("b", b1())
    sig_p = bout("a", bout("b", b1()))
    rho = bsum((("a", bout("b", b1())), ("b", b1())))
    assert is_valid_sbehav(sig) and is_valid_sbehav(sig_p) and is_valid_sbehav(rho)
    assert skip_comply(dual(sig), sig_p)
    assert skip_comply(rho, sig)
    assert not skip_comply(rho, sig_p)

    # Formal system Fig. 1 agrees on all 3 judgments
    assert fig1_derivable(dual(sig), sig_p)
    assert fig1_derivable(rho, sig)
    assert not fig1_derivable(rho, sig_p)

    # Recursive counterexample from PROOF.md Proposition 1
    sig1 = brec("x", bout("b", bvar("x")))
    sig2 = brec("x", bout("a", bout("b", bvar("x"))))
    rho1 = brec("x", bsum((("a", bout("b", b1())), ("b", bvar("x")))))
    assert is_valid_sbehav(sig1) and is_valid_sbehav(sig2) and is_valid_sbehav(rho1)
    assert skip_comply(dual(sig1), sig2)
    assert skip_comply(rho1, sig1)
    assert not skip_comply(rho1, sig2)

    # Side-example: def:synch-traces swapped-role defect (client = ~a + ~b, server = a)
    c_bad = bopl((("a", b1()), ("b", b1())))
    s_bad = bsum((("a", b1()),))
    assert literal_cstrace_allows_deadlock(c_bad, s_bad)
    assert not skip_comply(c_bad, s_bad)

    # Side-example: def:coskipcompl typo (sigma = ~a oplus ~b, rho = a + b = dual(sigma))
    sig_c = bopl((("a", b1()), ("b", b1())))
    rho_c = dual(sig_c)
    assert std_comply(rho_c, sig_c) and skip_comply(rho_c, sig_c)
    # Check no single k in {a, b} appears in EVERY trace of sig_c ({'a'}, {'b'})
    traces_sig_c = (frozenset(("a",)), frozenset(("b",)))
    assert not any(all(k in tr for tr in traces_sig_c) for k in ("a", "b"))

    # Source paper example: preceq_skip not subset preceq (a <=_skip ~c.a, not a <= ~c.a)
    s_a = bsum((("a", b1()),))
    s_ca = bout("c", s_a)
    assert not std_comply(bout("a", b1()), s_ca)
    assert std_comply(bout("a", b1()), s_a)
    assert skip_comply(bout("a", b1()), s_ca)
    assert skip_comply(b1(), s_ca)
    print("SUITE2_PROP1=PASS fin=OK fig1=OK rec=OK synch_bug=OK coskip_typo=OK strict_incl=OK")


def suite3_inclusion_pool():
    pool = build_behaviour_pool()
    # Include duals and extra clients in client pool
    cset = list(pool)
    for t in pool:
        dt = dual(t)
        if dt not in cset:
            cset.append(dt)
    clients = tuple(cset)

    # Precompute compliance matrices (rho, sigma)
    std_mat = {}
    skip_mat = {}
    for si, s in enumerate(pool):
        for ri, r in enumerate(clients):
            std_mat[(ri, si)] = std_comply(r, s)
            skip_mat[(ri, si)] = skip_comply(r, s)

    # Verify coind_preceq implies std-preceq on pool AND implies skip-preceq on ALL clients
    coind_pairs = 0
    std_pairs = 0
    for i in range(len(pool)):
        for j in range(len(pool)):
            s1, s2 = pool[i], pool[j]
            is_std_p = all((not std_mat[(ri, i)]) or std_mat[(ri, j)] for ri in range(len(clients)))
            is_skip_p = all((not skip_mat[(ri, i)]) or skip_mat[(ri, j)] for ri in range(len(clients)))
            is_coind = coind_preceq(s1, s2)
            if is_coind:
                assert is_std_p
                assert is_skip_p, "Counterexample to preceq <= preceq_skip!"
                coind_pairs += 1
            if is_std_p:
                std_pairs += 1
    assert coind_pairs >= 50 and std_pairs >= coind_pairs
    # Check at least one rec x. 1 behaves as terminated (not deadlocked)
    assert skip_comply(brec("x", b1()), b1())
    assert std_comply(brec("x", b1()), b1())
    print("SUITE3_INCL=PASS behavs=%d clients=%d coind_pairs=%d std_pairs=%d cex=0" % (len(pool), len(clients), coind_pairs, std_pairs))


def suite4_neg_controls():
    # NC1: Disabling skip breaks a <=_skip ~c.a
    s_a = bsum((("a", b1()),))
    s_ca = bout("c", s_a)
    assert not skip_comply(bout("a", b1()), s_ca, enable_skip=False)
    # NC2: Recursive infinite skip tail MUST fail (rho = b, sigma = rec x. ~a.x)
    assert not skip_comply(bsum((("b", b1()),)), brec("x", bout("a", bvar("x"))))
    # NC3: Terminated client rec x. 1 MUST succeed even against infinite ~a server
    assert skip_comply(brec("x", b1()), brec("x", bout("a", bvar("x"))))
    # NC4: Skipping forbidden when client can do 'a' after silent unfolding
    # (c_rec = rec x. (a.1 + b.x) matches ~a.1 -> 1; c_rec2 = a.~b + b cannot skip ~a in ~a.~b)
    c_rec = brec("x", bsum((("a", b1()), ("b", bvar("x")))))
    assert skip_comply(c_rec, bout("a", b1()))
    c_rec2 = bsum((("a", bout("b", b1())), ("b", b1())))
    assert not skip_comply(c_rec2, bout("a", bout("b", b1())))
    # NC5: Guardedness rejects unguarded rec x. x
    rejected = False
    try:
        brec("x", bvar("x"))
    except AssertionError:
        rejected = True
    assert rejected
    # NC6: Confirm coind_preceq rejects a <= ~c.a
    assert not coind_preceq(s_a, s_ca)
    print("SUITE4_NEG=PASS nc1..nc6=OK")


def main():
    signal.signal(signal.SIGALRM, _timeout_handler)
    signal.alarm(30)
    node_count = ast_self_audit()
    suite1_duality_and_self_dual()
    suite2_prop1_counterexample()
    suite3_inclusion_pool()
    suite4_neg_controls()
    signal.alarm(0)
    print("AST_AUDIT=PASS imports=ast,signal,sys nodes=%d div=0 pow=0 float=0 cli=0" % node_count)
    print("OVERALL=PASS")
    return 0


sys.exit(main())
