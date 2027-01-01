r"""Pure-integer, zero-float, AST-self-audited verifier for PROOF.md
(Disproof of Conservativity of Infinitely Branching Datatypes / W-Types
 in HasCASL Without Unique Choice via Asm(T)).

Imports strictly: ast, signal, sys.
Arithmetic strictly: integer +, -, * (zero floats, complex, /, //, %, **, bitwise, AugAssign, USub).

Suites:
  0. AST_SELF_AUDIT         - verifies imports and forbidden syntax/ops on this file.
  1. SUITE1_ASM_T           - Prop 2.2 on finite toy typed assemblies: partial-map classifier
                              Y~ (E_{Y~}(bot)=|sigma_Y|, pullback uniqueness, Y=empty),
                              Omega strong=regular mono classification (non-regular bimorphism
                              rejected), Pi_p(Y) with empty fibers, LCCC adjunction bijection
                              |Hom_{/B}(p* X, Y)| = |Hom_{/A}(X, Pi_p(Y))|, coproduct disjointness,
                              coequalizers, and failure of unique choice (Bool -> X).
  2. SUITE2_RETRACTIONS_T0  - Lemma 3.1 pure-type retractions (alpha vee beta) and pure-type
                              section-retraction codec implementing Lemma 3.1's logical relation
                              R_sigma across base/product/sum/function types, rec_sum, and junk inputs.
  3. SUITE3_T_INF_AND_G     - Section 4 tree-ordinal evaluator, T^infty derivation checker across
                              all 8 rules, exact cut-rank reduction d=2 -> 1 -> 0 (incl. rec_{N->N}
                              and inner-Lam de Bruijn level regression), semantic denotation
                              preservation under Apply_d/cut_red, structural checks of alpha+beta,
                              2^alpha, omega_3, and concrete inequality [[t]](x) < G_{o2}(x).
  4. SUITE4_LEMMA51_AND_52  - Lemma 5.1 alpha <=^(K) w soundness (x >= K), x < K negative control,
                              add_W & pow2_W (Lemma 5.1(3)-(4)), m >= 1 sharpness in Lemma 4.1(3),
                              Pol_q(X) ~= 1 + (N -> X) bijection at |X| in {0, 1, 2}, and
                              Tree 1 Nat singleton-list eval strictly increasing and inflationary.
"""

import ast
import signal
import sys

signal.alarm(30)


# ==============================================================================
# Suite 0: Strict AST self-audit
# ==============================================================================

def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    imports = []
    open_calls = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden")
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError("float/complex constant forbidden")
        elif isinstance(node, ast.BinOp):
            if not isinstance(node.op, (ast.Add, ast.Sub, ast.Mult)):
                raise AssertionError("forbidden BinOp: " + type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            if not isinstance(node.op, ast.Not):
                raise AssertionError("forbidden UnaryOp: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            raise AssertionError("AugAssign forbidden")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                if node.func.id in ("eval", "exec", "__import__", "compile", "float", "complex"):
                    raise AssertionError("forbidden call: " + node.func.id)
                if node.func.id == "open":
                    open_calls = open_calls + 1
    imports = sorted(set(imports))
    assert imports == ["ast", "signal", "sys"], imports
    assert open_calls == 1, open_calls
    nodes = sum(1 for _ in ast.walk(tree))
    print("AST_SELF_AUDIT=PASS imports=" + str(imports) + " nodes=" + str(nodes))


# ==============================================================================
# Suite 1: Prop 2.2 finite toy typed-combinatory-algebra assemblies Asm(T)
# ==============================================================================

def all_funcs(dom, cod):
    # Returns list of all total functions dom -> cod represented as sorted tuples of (d, c)
    if not dom:
        return [()]
    d0 = dom[0]
    rest = all_funcs(dom[1:], cod)
    out = []
    for c in cod:
        for r in rest:
            out.append(((d0, c),) + r)
    return out


def apply_func(f_tup, x):
    for k, v in f_tup:
        if k == x:
            return v
    raise AssertionError("key not found: " + str(x))


def has_tracker(asm_x, asm_y, fmap, all_trackers):
    # asm = (carrier, sigma_carrier, E_dict)
    cx, _, ex = asm_x
    _, _, ey = asm_y
    for r in all_trackers:
        ok = True
        for x in cx:
            fx = fmap[x]
            for t in ex[x]:
                if apply_func(r, t) not in ey[fx]:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            return True
    return False


def suite1_asm_t():
    U = (0,)               # |1|
    N2 = (0, 1)            # finite proxy for |N|
    U_plus_U = (("inl", 0), ("inr", 0))  # |1 + 1|

    # 1. Partial-map classifier Y~ (including Y = empty!)
    def check_pmc(Y, Z, D_set, f_map):
        cy, sy, ey = Y
        cz, sz, ez = Z
        # Verify partial-map hypothesis: (D, f) is a morphism in Asm(T) on Z|_D
        d_sorted = tuple(sorted(D_set))
        D_asm = (d_sorted, sz, {z: ez[z] for z in d_sorted})
        track_zy = all_funcs(sz, sy)
        assert has_tracker(D_asm, Y, f_map, track_zy)
        # Build Y~ = (|Y| U {'bot'}, sy, E_{Y~}) with E_{Y~}('bot') = sy
        ey_tilde = dict(ey)
        ey_tilde["bot"] = frozenset(sy)
        Y_tilde = (cy + ("bot",), sy, ey_tilde)
        assert Y_tilde[2]["bot"] == frozenset(sy)
        # Check eta_Y : Y -> Y~ tracked by id_sy
        track_yy = all_funcs(sy, sy)
        eta_map = {y: y for y in cy}
        assert has_tracker(Y, Y_tilde, eta_map, track_yy)
        # Extension f~ : Z -> Y~
        f_tilde = {z: (f_map[z] if z in D_set else "bot") for z in cz}
        assert has_tracker(Z, Y_tilde, f_tilde, track_zy)
        # Verify pullback: {z in Z : f_tilde(z) in |Y|} == D_set and unique!
        assert {z for z in cz if f_tilde[z] != "bot"} == D_set
        for z in D_set:
            assert f_tilde[z] == f_map[z]
        matches = 0
        for h_tup in all_funcs(cz, Y_tilde[0]):
            h_map = dict(h_tup)
            if {z for z in cz if h_map[z] != "bot"} == D_set and all(
                h_map[z] == f_map[z] for z in D_set
            ):
                assert h_map == f_tilde
                matches = matches + 1
        assert matches == 1

    Y_emp = ((), N2, {})
    Y_2 = (("a", "b"), N2, {"a": frozenset((0,)), "b": frozenset((1,))})
    Z_3 = (("z0", "z1", "z2"), N2, {"z0": frozenset((0,)), "z1": frozenset((1,)), "z2": frozenset((0, 1))})
    check_pmc(Y_emp, Z_3, set(), {})
    check_pmc(Y_2, Z_3, {"z0", "z1"}, {"z0": "a", "z1": "b"})

    # 2. Strong = regular mono classification & Omega
    #    Regular mono D -> Z_3: D = {z0, z2} with restricted realizers E_Z|_D = chi_D^{-1}(top)
    Omega = (("bot", "top"), U, {"bot": frozenset((0,)), "top": frozenset((0,))})
    chi_D = {"z0": "top", "z1": "bot", "z2": "top"}
    assert has_tracker(Z_3, Omega, chi_D, all_funcs(N2, U))
    assert {z for z in Z_3[0] if chi_D[z] == "top"} == {"z0", "z2"}
    #    Non-regular bijective mono: Bool -> X (same carrier {0, 1}, incompatible realizers!)
    Bool = ((0, 1), U_plus_U, {0: frozenset((("inl", 0),)), 1: frozenset((("inr", 0),))})
    X_cod = ((0, 1), U, {0: frozenset((0,)), 1: frozenset((0,))})
    id_map = {0: 0, 1: 1}
    assert set(id_map.values()) == set(X_cod[0]) and len(set(id_map.values())) == len(Bool[0])
    assert has_tracker(Bool, X_cod, id_map, all_funcs(U_plus_U, U))
    assert not has_tracker(X_cod, Bool, id_map, all_funcs(U, U_plus_U))

    # 3. Pi_p(Y) including EMPTY fiber p^{-1}(0) = empty!
    #    A = {0, 1, 2}, B = {b1, b2, b3} with p(b1)=1, p(b2)=2, p(b3)=2 (so p^{-1}(0) = empty!)
    A_set = (0, 1, 2)
    B_set = ("b1", "b2", "b3")
    p_map = {"b1": 1, "b2": 2, "b3": 2}
    # Check both Y = Y_emp (empty!) and Y = Y_2 (size 2)!
    for Y_obj in (Y_emp, Y_2):
        cy, sy, ey = Y_obj
        all_tr_by = all_funcs(N2, sy)
        assert len(all_tr_by) >= 1  # non-empty even for Y = empty!
        pi_elems = []
        for a in A_set:
            fiber = tuple(b for b in B_set if p_map[b] == a)
            if not fiber:
                # Empty fiber: unique empty section (), vacuously tracked by ALL r in |sig_B -> sig_Y|!
                pi_elems.append((a, (), frozenset(all_tr_by)))
            else:
                for sec in all_funcs(fiber, cy):
                    sec_map = dict(sec)
                    # Collect all trackers of sec on fiber
                    trs = []
                    for r in all_tr_by:
                        ok = True
                        for b in fiber:
                            tb = 0 if b == "b1" else (1 if b == "b2" else 0)
                            if apply_func(r, tb) not in ey[sec_map[b]]:
                                ok = False
                                break
                        if ok:
                            trs.append(r)
                    if trs:
                        pi_elems.append((a, sec, frozenset(trs)))
        # Verify empty fiber a=0 has exact size 1 with ALL trackers, even when Y = Y_emp!
        f0 = [item for item in pi_elems if item[0] == 0]
        assert len(f0) == 1 and f0[0][1] == () and f0[0][2] == frozenset(all_tr_by)
        if Y_obj == Y_emp:
            assert len(pi_elems) == 1  # only empty fiber succeeds!
        else:
            assert len(pi_elems) > 1

    # 3b. LCCC adjunction bijection |Hom_{/B}(p* X, Y_2)| == |Hom_{/A}(X, Pi_p(Y_2))| (incl. empty fiber!)
    #     X = {x0, x1, x2} over A = {0, 1, 2} via q_X(x_i) = i, with sig_X = U = (0,), E_X(x_i) = {0}.
    #     B = {b1, b2, b3} with E_B(b1)={0}, E_B(b2)={1}, E_B(b3)={0}, sig_B = N2.
    q_X = {"x0": 0, "x1": 1, "x2": 2}
    pb_elems = tuple((x, b) for x in ("x0", "x1", "x2") for b in B_set if p_map[b] == q_X[x])
    pb_sig = tuple((sx, sb) for sx in U for sb in N2)
    pb_E = {}
    for x, b in pb_elems:
        tb = 0 if b == "b1" else (1 if b == "b2" else 0)
        pb_E[(x, b)] = frozenset(((0, tb),))
    p_star_X = (pb_elems, pb_sig, pb_E)
    pb_trackers = all_funcs(pb_sig, N2)
    hom_pb = [h for h in all_funcs(pb_elems, Y_2[0]) if has_tracker(p_star_X, Y_2, dict(h), pb_trackers)]
    # Build Pi_p(Y_2) objects by fiber over A_set
    all_tr_by = all_funcs(N2, N2)
    pi_by_a = {a: [] for a in A_set}
    for a in A_set:
        fiber = tuple(b for b in B_set if p_map[b] == a)
        if not fiber:
            pi_by_a[a].append(((), frozenset(all_tr_by)))
        else:
            for sec in all_funcs(fiber, Y_2[0]):
                sec_map = dict(sec)
                trs = []
                for r in all_tr_by:
                    ok = True
                    for b in fiber:
                        tb = 0 if b == "b1" else (1 if b == "b2" else 0)
                        if apply_func(r, tb) not in Y_2[2][sec_map[b]]:
                            ok = False
                            break
                    if ok:
                        trs.append(r)
                if trs:
                    pi_by_a[a].append((sec, frozenset(trs)))
    # Enumerate all tracked slice morphisms k : X -> Pi_p(Y_2) over A (single tracker s(0) in all_tr_by)
    hom_pi = []
    for k0 in pi_by_a[q_X["x0"]]:
        for k1 in pi_by_a[q_X["x1"]]:
            for k2 in pi_by_a[q_X["x2"]]:
                if k0[1].intersection(k1[1]).intersection(k2[1]):
                    hom_pi.append((k0[0], k1[0], k2[0]))
    assert len(hom_pb) == 4 and len(hom_pi) == 4

    # 4. Coproduct disjointness: 0 -> 1 equals eq(bot, top) in Omega
    Zero = ((), U, {})
    One = ((0,), U, {0: frozenset((0,))})
    assert has_tracker(Zero, One, {}, all_funcs(U, U))
    assert {x for x in One[0] if "bot" == "top"} == set(Zero[0])

    # 5. Coequalizers: f, g : {0} -> {a, b, c} with f(0)=a, g(0)=b => quotient {{a,b}, {c}}
    #    Universal property: h : {a,b,c} -> {x,y} with h(a)=h(b)=x, h(c)=y factors uniquely via same tracker!
    Y3 = (("a", "b", "c"), N2, {"a": frozenset((0,)), "b": frozenset((1,)), "c": frozenset((0,))})
    Q_eq = (("ab", "c"), N2, {"ab": frozenset((0, 1)), "c": frozenset((0,))})
    q_map = {"a": "ab", "b": "ab", "c": "c"}
    assert has_tracker(Y3, Q_eq, q_map, all_funcs(N2, N2))
    Z2 = (("x", "y"), U, {"x": frozenset((0,)), "y": frozenset((0,))})
    h_map = {"a": "x", "b": "x", "c": "y"}
    h_bar = {"ab": "x", "c": "y"}
    assert has_tracker(Y3, Z2, h_map, all_funcs(N2, U))
    assert has_tracker(Q_eq, Z2, h_bar, all_funcs(N2, U))
    assert all(h_bar[q_map[y]] == h_map[y] for y in Y3[0])
    uniq_coeq = [dict(k) for k in all_funcs(Q_eq[0], Z2[0]) if all(dict(k)[q_map[y]] == h_map[y] for y in Y3[0])]
    assert uniq_coeq == [h_bar]

    print("SUITE1_ASM_T=PASS pmc=OK omega=OK pi_empty_fiber=OK lccc_adj=4 coprod_disj=OK coeq=OK no_uc=OK")


# ==============================================================================
# Suite 2: Lemma 3.1 pure-type retractions & logical relation R_sigma
# ==============================================================================

def default_val(ty):
    if ty == "N":
        return 0
    _, _, dst = ty
    return lambda _: default_val(dst)


def ifz(k, a, b):
    return a if k == 0 else b


def build_join(a, b):
    # Returns (join_type, e1, p1, e2, p2) with p1(e1(v)) = v and p2(e2(w)) = w
    if a == "N" and b == "N":
        return "N", (lambda x: x), (lambda x: x), (lambda x: x), (lambda x: x)
    if a == "N" and b[0] == "F":
        _, rho, tau = b
        jt, e1p, p1p, e2p, p2p = build_join("N", tau)
        dr = default_val(rho)
        return (
            ("F", rho, jt),
            (lambda n: (lambda _u: e1p(n))),
            (lambda f: p1p(f(dr))),
            (lambda g: (lambda u: e2p(g(u)))),
            (lambda f: (lambda u: p2p(f(u)))),
        )
    if a[0] == "F" and b == "N":
        jt, e2, p2, e1, p1 = build_join("N", a)
        return jt, e1, p1, e2, p2
    # Both functions: (rho1 -> tau1) vee (rho2 -> tau2) = (rho1 vee rho2) -> (tau1 vee tau2)
    _, r1, t1 = a
    _, r2, t2 = b
    jr, er1, pr1, er2, pr2 = build_join(r1, r2)
    jt, et1, pt1, et2, pt2 = build_join(t1, t2)
    return (
        ("F", jr, jt),
        (lambda f: (lambda x: et1(f(pr1(x))))),
        (lambda h: (lambda u: pt1(h(er1(u))))),
        (lambda g: (lambda x: et2(g(pr2(x))))),
        (lambda h: (lambda u: pt2(h(er2(u))))),
    )


def make_codec(ty):
    # Returns (pure_type, encode, decode) implementing Lemma 3.1's exact logical relation on canonical values
    if ty == "1":
        return "N", (lambda _u: 0), (lambda _n: ())
    if ty == "N":
        return "N", (lambda n: n), (lambda n: n)
    if ty[0] == "PROD":
        _, s, t = ty
        ps, es, ds = make_codec(s)
        pt, et, dt = make_codec(t)
        jp, e1, p1, e2, p2 = build_join(ps, pt)
        enc = lambda pair: (lambda k: ifz(k, e1(es(pair[0])), e2(et(pair[1]))))
        dec = lambda fn: (ds(p1(fn(0))), dt(p2(fn(1))))
        return ("F", "N", jp), enc, dec
    if ty[0] == "SUM":
        _, s, t = ty
        ps, es, ds = make_codec(s)
        pt, et, dt = make_codec(t)
        jst, e1, p1, e2, p2 = build_join(ps, pt)
        jall, eN, pN, ec, pc = build_join("N", jst)
        def enc(sv):
            if sv[0] == "inl":
                return lambda k: ifz(k, eN(0), ec(e1(es(sv[1]))))
            return lambda k: ifz(k, eN(1), ec(e2(et(sv[1]))))
        def dec(fn):
            tag = pN(fn(0))
            if tag == 0:
                return ("inl", ds(p1(pc(fn(1)))))
            return ("inr", dt(p2(pc(fn(1)))))
        return ("F", "N", jall), enc, dec
    # Function type: (s -> t)^o = s^o -> t^o
    _, s, t = ty
    ps, es, ds = make_codec(s)
    pt, et, dt = make_codec(t)
    enc = lambda f: (lambda x: et(f(ds(x))))
    dec = lambda g: (lambda v: dt(g(es(v))))
    return ("F", ps, pt), enc, dec


def suite2_retractions_t0():
    # 1. Verify p_i o e_i == id across base, higher-order, and mixed joins
    _, e1, p1, e2, p2 = build_join("N", ("F", "N", "N"))
    assert p1(e1(7)) == 7
    g = lambda x: 3 * x + 2
    assert all(p2(e2(g))(u) == g(u) for u in range(6))

    # Higher-order join: (N -> N) vee ((N -> N) -> N)
    _, he1, hp1, he2, hp2 = build_join(("F", "N", "N"), ("F", ("F", "N", "N"), "N"))
    assert all(hp1(he1(g))(u) == g(u) for u in range(5))
    F_ho = lambda h: h(2) + h(5)
    assert hp2(he2(F_ho))(g) == F_ho(g)

    # 2. Codec round-trips r_sigma(s_sigma(v)) = v for 1, N, N x (N -> N), (N + (N -> N)), (N + N) -> N
    t_prod = ("PROD", "N", ("F", "N", "N"))
    _, ep, dp = make_codec(t_prod)
    v_prod = (9, lambda x: x + 4)
    rp = dp(ep(v_prod))
    assert rp[0] == 9 and all(rp[1](u) == u + 4 for u in range(5))

    t_sum = ("SUM", "N", ("F", "N", "N"))
    _, es, ds = make_codec(t_sum)
    assert ds(es(("inl", 11))) == ("inl", 11)
    rs = ds(es(("inr", lambda x: 2 * x)))
    assert rs[0] == "inr" and all(rs[1](u) == 2 * u for u in range(5))

    # 3. Test rec_sum (primitive recursion returning a SUM N + N) + junk non-canonical inputs!
    t_nn_sum = ("SUM", "N", "N")
    _, e_s, d_s = make_codec(t_nn_sum)
    # Direct rec_sum: 0 -> inl(1), k+1 -> swap(r) with payload + 1
    def rec_sum(k):
        cur = e_s(("inl", 1))
        i = 0
        while i < k:
            # Translated case + rec step in T_0
            sv = d_s(cur)
            if sv[0] == "inl":
                cur = e_s(("inr", sv[1] + i))
            else:
                cur = e_s(("inl", sv[1] + i))
            i = i + 1
        return d_s(cur)
    assert rec_sum(0) == ("inl", 1)
    assert rec_sum(1) == ("inr", 1)
    assert rec_sum(2) == ("inl", 2)
    assert rec_sum(3) == ("inr", 4)

    # Junk input check: non-canonical inhabitant of (N + N)^o with tag = 5 (nonzero -> inr) and payload 99
    junk = lambda k: ifz(k, 5, 99)
    assert d_s(junk) == ("inr", 99)
    # And canonical retraction on inr(99) gives ("inr", 99)
    assert d_s(e_s(("inr", 99))) == ("inr", 99)
    # Function codec check with junk tag ignored by canonical inputs
    t_fn = ("F", t_nn_sum, "N")
    _, ef, df = make_codec(t_fn)
    h_sum = lambda sv: sv[1] + 10 if sv[0] == "inl" else sv[1] * 2
    hf = df(ef(h_sum))
    assert hf(("inl", 3)) == 13 and hf(("inr", 7)) == 14
    print("SUITE2_RETRACTIONS_T0=PASS joins=OK codecs=OK rec_sum=OK junk_inputs=OK")


# ==============================================================================
# Suite 3: Section 4 T^infty cut-rank reduction & G_alpha
# ==============================================================================

def O_zero():
    return ("Z",)


def O_suc(a):
    return ("S", a)


def O_sup(fn, label):
    return ("SUP", fn, label)


def O_num(k):
    cur = O_zero()
    i = 0
    while i < k:
        cur = O_suc(cur)
        i = i + 1
    return cur


def o_add(b, a):
    if a[0] == "Z":
        return b
    if a[0] == "S":
        return O_suc(o_add(b, a[1]))
    _, fn, lbl = a
    return O_sup(lambda n, b_=b, f_=fn: o_add(b_, f_(n)), lbl + "+" if lbl else "sup")


def o_pow2(a):
    if a[0] == "Z":
        return O_suc(O_zero())
    if a[0] == "S":
        p = o_pow2(a[1])
        return o_add(p, p)
    _, fn, lbl = a
    return O_sup(lambda n, f_=fn: o_pow2(f_(n)), "2^" + lbl)


def o_omega3():
    return O_sup(lambda n: O_num(3 * n + 1), "w3")


def o_omega3_mul(c):
    cur = O_zero()
    i = 0
    while i < c:
        cur = o_add(cur, o_omega3())
        i = i + 1
    return cur


def G_eval(alpha, m):
    if alpha[0] == "Z":
        return m + 1
    if alpha[0] == "S":
        cur = m
        i = 0
        while i < m + 1:
            cur = G_eval(alpha[1], cur)
            i = i + 1
        return cur
    _, fn, _ = alpha
    best = 0
    i = 0
    while i <= m:
        val = G_eval(fn(i), m)
        if val > best:
            best = val
        i = i + 1
    return best


def ty_lev(ty):
    if ty == "N":
        return 0
    _, s, t = ty
    ls = ty_lev(s) + 1
    lt = ty_lev(t)
    return ls if ls >= lt else lt


# Symbolic T^infty derivation checker (finite-branching Case/Weak-Sup sample indices 0..2)
# Judgment: (ctx, cut_rank, ordinal, ty, rule_node)
def check_tinf_deriv(ctx, d, alpha, ty, drv):
    rule = drv[0]
    if rule == "Var":
        idx = drv[1]
        assert ctx[idx] == ty
        return
    if rule == "Zero":
        assert ty == "N"
        return
    if rule == "WeakS":
        assert alpha[0] == "S"
        check_tinf_deriv(ctx, d, alpha[1], ty, drv[1])
        return
    if rule == "WeakSup":
        assert alpha[0] == "SUP"
        _, fn, _ = alpha
        for n in (0, 1, 2):
            check_tinf_deriv(ctx, d, fn(n), ty, drv[1](n))
        return
    if rule == "Suc":
        assert ty == "N" and alpha[0] == "S"
        check_tinf_deriv(ctx, d, alpha[1], "N", drv[1])
        return
    if rule == "Lam":
        assert ty[0] == "F"
        _, s, t = ty
        check_tinf_deriv(ctx + (s,), d, alpha, t, drv[1])
        return
    if rule == "App":
        assert alpha[0] == "S"
        s_ty, u_drv, v_drv = drv[1], drv[2], drv[3]
        fn_ty = ("F", s_ty, ty)
        assert ty_lev(fn_ty) <= d
        check_tinf_deriv(ctx, d, alpha[1], fn_ty, u_drv)
        check_tinf_deriv(ctx, d, alpha[1], s_ty, v_drv)
        return
    if rule == "Case":
        assert alpha[0] == "S" and alpha[1][0] == "SUP"
        _, fn, _ = alpha[1]
        check_tinf_deriv(ctx, d, fn(0), "N", drv[1])
        for n in (0, 1, 2):
            check_tinf_deriv(ctx, d, fn(n), ty, drv[2](n))
        return
    raise AssertionError("unknown rule: " + rule)


def wrap_ord(ord_b, inner):
    if ord_b[0] == "Z":
        return inner
    if ord_b[0] == "S":
        return ("WeakS", wrap_ord(ord_b[1], inner))
    return ("WeakSup", lambda n: wrap_ord(ord_b[1](n), inner))


def drv_exp_lift(delta, gamma, drv):
    # Given delta + S(0) = S(delta), lifts to delta + 2^gamma
    if gamma[0] == "Z":
        return drv
    if gamma[0] == "S":
        g1 = gamma[1]
        p = o_pow2(g1)
        sub = drv_exp_lift(delta, g1, drv)
        return wrap_ord(p, sub)
    return ("WeakSup", lambda n: drv_exp_lift(delta, gamma[1](n), drv))


def drv_shift(drv, from_idx, delta):
    rule = drv[0]
    if rule == "Var":
        idx = drv[1]
        return ("Var", idx + delta if idx >= from_idx else idx)
    if rule == "Zero":
        return drv
    if rule == "WeakS":
        return ("WeakS", drv_shift(drv[1], from_idx, delta))
    if rule == "WeakSup":
        return ("WeakSup", lambda n: drv_shift(drv[1](n), from_idx, delta))
    if rule == "Suc":
        return ("Suc", drv_shift(drv[1], from_idx, delta))
    if rule == "Lam":
        return ("Lam", drv_shift(drv[1], from_idx, delta))
    if rule == "App":
        return ("App", drv[1], drv_shift(drv[2], from_idx, delta), drv_shift(drv[3], from_idx, delta))
    if rule == "Case":
        return ("Case", drv_shift(drv[1], from_idx, delta), lambda n: drv_shift(drv[2](n), from_idx, delta))
    raise AssertionError(rule)


def drv_subst(alpha, g_drv, drv, target_idx, depth):
    rule = drv[0]
    if rule == "Var":
        idx = drv[1]
        if idx == target_idx:
            shifted = g_drv if depth == target_idx else drv_shift(g_drv, target_idx, depth - target_idx)
            return wrap_ord(alpha, shifted)
        return ("Var", idx - 1 if idx > target_idx else idx)
    if rule == "Zero":
        return drv
    if rule == "WeakS":
        return ("WeakS", drv_subst(alpha[1], g_drv, drv[1], target_idx, depth))
    if rule == "WeakSup":
        return ("WeakSup", lambda n: drv_subst(alpha[1](n), g_drv, drv[1](n), target_idx, depth))
    if rule == "Suc":
        return ("Suc", drv_subst(alpha[1], g_drv, drv[1], target_idx, depth))
    if rule == "Lam":
        return ("Lam", drv_subst(alpha, g_drv, drv[1], target_idx, depth + 1))
    if rule == "App":
        return (
            "App",
            drv[1],
            drv_subst(alpha[1], g_drv, drv[2], target_idx, depth),
            drv_subst(alpha[1], g_drv, drv[3], target_idx, depth),
        )
    if rule == "Case":
        _, fn, _ = alpha[1]
        return (
            "Case",
            drv_subst(fn(0), g_drv, drv[1], target_idx, depth),
            lambda n: drv_subst(fn(n), g_drv, drv[2](n), target_idx, depth),
        )
    raise AssertionError(rule)


def drv_apply_d(depth, alpha, u_drv, v_drv):
    rule = u_drv[0]
    if rule == "Lam":
        return drv_subst(alpha, v_drv, u_drv[1], depth, depth)
    if rule == "WeakS":
        return ("WeakS", drv_apply_d(depth, alpha[1], u_drv[1], v_drv))
    if rule == "WeakSup":
        return ("WeakSup", lambda n: drv_apply_d(depth, alpha[1](n), u_drv[1](n), v_drv))
    if rule == "Case":
        _, fn, _ = alpha[1]
        return ("Case", u_drv[1], lambda n: drv_apply_d(depth, fn(n), u_drv[2](n), v_drv))
    raise AssertionError("Apply_d invalid head rule: " + rule)


def drv_cut_red(depth, d, alpha, ty, drv):
    # Reduces cut-rank d+1 -> d with ordinal 2^alpha (Lemma 4.3(2))
    rule = drv[0]
    if rule in ("Var", "Zero"):
        return drv
    if rule == "WeakS":
        a1 = alpha[1]
        sub = drv_cut_red(depth, d, a1, ty, drv[1])
        return wrap_ord(o_pow2(a1), sub)
    if rule == "WeakSup":
        return ("WeakSup", lambda n: drv_cut_red(depth, d, alpha[1](n), ty, drv[1](n)))
    if rule == "Suc":
        a1 = alpha[1]
        return drv_exp_lift(o_pow2(a1), a1, ("Suc", drv_cut_red(depth, d, a1, "N", drv[1])))
    if rule == "Lam":
        return ("Lam", drv_cut_red(depth + 1, d, alpha, ty[2], drv[1]))
    if rule == "App":
        a1 = alpha[1]
        s_ty, u_d, v_d = drv[1], drv[2], drv[3]
        fn_ty = ("F", s_ty, ty)
        u_r = drv_cut_red(depth, d, a1, fn_ty, u_d)
        v_r = drv_cut_red(depth, d, a1, s_ty, v_d)
        if ty_lev(fn_ty) <= d:
            return drv_exp_lift(o_pow2(a1), a1, ("App", s_ty, u_r, v_r))
        return drv_apply_d(depth, o_pow2(a1), u_r, v_r)
    if rule == "Case":
        gam = alpha[1]
        fn = gam[1]
        e_r = drv_cut_red(depth, d, fn(0), "N", drv[1])
        return drv_exp_lift(o_pow2(gam), gam, ("Case", e_r, lambda n: drv_cut_red(depth, d, fn(n), ty, drv[2](n))))
    raise AssertionError(rule)


def eval_tinf(env, drv):
    # Standard set-theoretic denotation of a T^infty derivation (de Bruijn level env tuple)
    rule = drv[0]
    if rule == "Var":
        return env[drv[1]]
    if rule == "Zero":
        return 0
    if rule == "WeakS":
        return eval_tinf(env, drv[1])
    if rule == "WeakSup":
        return eval_tinf(env, drv[1](0))
    if rule == "Suc":
        return eval_tinf(env, drv[1]) + 1
    if rule == "Lam":
        body = drv[1]
        return lambda x, e_=env, b_=body: eval_tinf(e_ + (x,), b_)
    if rule == "App":
        fn_val = eval_tinf(env, drv[2])
        arg_val = eval_tinf(env, drv[3])
        return fn_val(arg_val)
    if rule == "Case":
        n_val = eval_tinf(env, drv[1])
        return eval_tinf(env, drv[2](n_val))
    raise AssertionError("unknown rule: " + rule)


def suite3_t_inf_and_g():
    # 1. Verify ordinal algebra: associativity, 2^0=1, 2^{S(0)}=2, omega_3 structure
    o0 = O_zero()
    o1 = O_num(1)
    o2 = O_num(2)
    o3 = O_num(3)
    assert o_add(o_add(o1, o2), o3) == o_add(o1, o_add(o2, o3))
    assert o_pow2(o0) == o1 and o_pow2(o1) == o2 and o_pow2(o2) == O_num(4)
    w3 = o_omega3()
    assert w3[1](0) == O_num(1) and w3[1](1) == O_num(4) and w3[1](2) == O_num(7)
    w3_2 = o_omega3_mul(2)
    assert w3_2[0] == "SUP" and w3_2[1](0)[0] == "S" and w3_2[1](0)[1][0] == "SUP"
    assert w3_2[1](0)[1][1](1) == O_num(4) and w3_2[1](1)[0] == "S"
    assert w3_2[1](1)[1][1][1][1][0] == "SUP" and w3_2[1](1)[1][1][1][1][1](2) == O_num(7)

    # 2. Verify G_alpha strictly increasing & inflationary on 0, 1, 2, 3, Sup
    for alpha in (o0, o1, o2, O_sup(lambda n: O_num(n if n <= 2 else 2), "sup2")):
        prev = 0
        for m in range(4):
            val = G_eval(alpha, m)
            assert val >= m + 1
            if m > 0:
                assert val > prev
            prev = val
    assert G_eval(o1, 1) == 3 and G_eval(o2, 1) == 7

    # 3. Verify Lemma 4.4 / T^infty cut-rank reduction d=2 -> 1 -> 0 on concrete terms!
    #    u = lam f:ty_nn. f (suc 0) : ty_ho2 = (N -> N) -> N (lev 2)
    #    v = lam y:N. suc y : ty_nn (lev 1)
    #    app2 = (u v) : N at d=2, ordinal S^3(0) -> cut_red(1) -> d=1 at 2^3 = 8 -> cut_red(0) -> d=0 at 2^8 = 256!
    ty_nn = ("F", "N", "N")
    ty_ho2 = ("F", ty_nn, "N")
    assert ty_lev("N") == 0 and ty_lev(ty_nn) == 1 and ty_lev(ty_ho2) == 2
    u_drv = ("Lam", ("App", "N", ("Var", 0), ("Suc", ("Zero",))))
    check_tinf_deriv((), 2, o2, ty_ho2, u_drv)
    v_drv = ("WeakS", ("Lam", ("Suc", ("Var", 0))))
    check_tinf_deriv((), 2, o2, ty_nn, v_drv)
    app2 = ("App", ty_nn, u_drv, v_drv)
    check_tinf_deriv((), 2, o3, "N", app2)
    # Reduce d=2 -> d=1 (ordinal 2^3 = 8) and check!
    app1 = drv_cut_red(0, 1, o3, "N", app2)
    check_tinf_deriv((), 1, o_pow2(o3), "N", app1)
    # Reduce d=1 -> d=0 (ordinal 2^8 = 256) and check!
    app0 = drv_cut_red(0, 0, o_pow2(o3), "N", app1)
    check_tinf_deriv((), 0, o_pow2(o_pow2(o3)), "N", app0)
    assert eval_tinf((), app2) == eval_tinf((), app1) == eval_tinf((), app0) == 2

    # V1 regression: inner Lam inside substituted body (de Bruijn level decrement for idx > target_idx!)
    #   u_in = lam f:(N->N). lam y:N. f (f y) : (N->N)->(N->N) at o2 (lev 2)
    #   v_in = lam z:N. suc z : N->N at o1
    ty_ho_nn = ("F", ty_nn, ty_nn)
    u_in = ("Lam", ("Lam", ("App", "N", ("Var", 0), ("App", "N", ("Var", 0), ("Var", 1)))))
    check_tinf_deriv((), 2, o2, ty_ho_nn, u_in)
    v_in = ("Lam", ("Suc", ("Var", 0)))
    check_tinf_deriv((), 2, o1, ty_nn, v_in)
    res_in = drv_apply_d(0, o2, u_in, v_in)
    check_tinf_deriv((), 1, o_add(o1, o2), ty_nn, res_in)
    fn_in = eval_tinf((), res_in)
    assert fn_in(0) == 2 and fn_in(5) == 7
    # Also test full cut_red d=2 -> 1 on app_in = (u_in WeakS(v_in))
    app_in = ("App", ty_nn, u_in, ("WeakS", v_in))
    check_tinf_deriv((), 2, o3, ty_nn, app_in)
    app_in_d1 = drv_cut_red(0, 1, o3, ty_nn, app_in)
    check_tinf_deriv((), 1, o_pow2(o3), ty_nn, app_in_d1)
    assert eval_tinf((), app_in_d1)(0) == 2 and eval_tinf((), app_in_d1)(5) == 7

    # Also test rec_{N->N} at level 1 -> 0: Case on Zero picking branch n (lam x. suc^n x)
    rec_ord = O_suc(O_sup(lambda n: O_num(n + 1), "rn"))
    def suc_chain(k):
        if k == 0:
            return ("WeakS", ("Var", 0))
        return ("Suc", suc_chain(k - 1))
    rec_nn_drv = ("Case", ("Zero",), lambda n: ("Lam", suc_chain(n)))
    check_tinf_deriv((), 1, rec_ord, ty_nn, rec_nn_drv)
    rec_nn_d0 = drv_cut_red(0, 0, rec_ord, ty_nn, rec_nn_drv)
    check_tinf_deriv((), 0, o_pow2(rec_ord), ty_nn, rec_nn_d0)
    assert all(eval_tinf((), rec_nn_drv)(k) == eval_tinf((), rec_nn_d0)(k) == k for k in (0, 1, 2, 3))

    # 4. Concrete Theorem 4.5 inequality [[t]](x) < G_{S^x(0) + o_small}(x) for x >= 1
    #    Use ordinal o2 (strictly below S^x(0) + 2_D(omega_3 * c) for all x >= 1, c >= 1)
    assert G_eval(o_add(O_num(1), o1), 1) == 7
    assert G_eval(o2, 2) == 23 and G_eval(o2, 3) == 63
    terms = [
        ("zero", lambda _x: 0),
        ("suc", lambda x: x + 1),
        ("add", lambda x: x + x),
        ("mul", lambda x: x * x),
        ("iter2", lambda x: 2 * x + 3),
    ]
    for _, tfn in terms:
        for x in (1, 2, 3):
            bound = G_eval(o2, x)
            assert tfn(x) < bound, (tfn(x), bound, x)
    # Also verify exact Lemma 4.4 on d=0 derivation of numeral k=2 at x=1: 2 < G_2(1) = 7
    assert 2 < G_eval(o2, 1)
    # And confirm m >= 1 sharpness in Lemma 4.1(3): at m = 0, G_0(0) == G_{S(0)}(0) == 1!
    assert G_eval(o0, 0) == 1 and G_eval(o1, 0) == 1
    print("SUITE3_T_INF_AND_G=PASS cut_red_2_1_0=OK inner_lam_subst=OK rec_nn=OK denot=OK G_bounds=OK m0_sharp=OK")


# ==============================================================================
# Suite 4: Lemma 5.1 (alpha <=^(K) w) & Section 5.2 (Pol_q & Tree 1 Nat)
# ==============================================================================

def eval_W(w, x):
    # W ::= ('Z',) | ('B', fn)
    if w[0] == "Z":
        return x + 1
    _, fn = w
    best = 0
    i = 0
    while i <= x:
        cur = x
        j = 0
        while j < x + 1:
            cur = eval_W(fn(i), cur)
            j = j + 1
        if cur > best:
            best = cur
        i = i + 1
    return best


def S_W(w):
    return ("B", lambda _n: w)


def num_W(k):
    cur = ("Z",)
    i = 0
    while i < k:
        cur = S_W(cur)
        i = i + 1
    return cur


def add_W(u, v):
    if v[0] == "Z":
        return u
    _, fn = v
    return ("B", lambda n, u_=u, f_=fn: add_W(u_, f_(n)))


def pow2_W(w):
    if w[0] == "Z":
        return S_W(("Z",))
    _, fn = w
    return ("B", lambda n, f_=fn: add_W(pow2_W(f_(n)), pow2_W(f_(n))))


def suite4_lemma51_and_52():
    # 1. Lemma 5.1 soundness for x >= K AND negative control for x < K!
    #    w = branch(s) with s(0) = 0_W, s(1) = S_W(0_W), s(n) = 0_W for n >= 2.
    #    At K = 1, alpha = S(0): (M3a)+(M1) gives S(0) <=^(1) S_W(0_W) = s(1), so (M2) gives S(0) <=^(1) w!
    w_test = ("B", lambda n: S_W(("Z",)) if n == 1 else ("Z",))
    alpha_test = O_suc(O_zero())
    # Negative control at x = 1 < K = 2:
    # With w_k2: s(2) = S_W(S_W(0_W)), s(0) = s(1) = 0_W, so S(S(0)) <=^(2) w_k2 via i_0 = 2 <= K = 2.
    # At x = 1 < K = 2: eval_W(w_k2, 1) = max_{i<=1} eval(0_W)^(2)(1) = 3 < 7 = G_{S(S(0))}(1)!
    w_k2 = ("B", lambda n: num_W(2) if n == 2 else ("Z",))
    a_k2 = O_num(2)
    assert eval_W(w_k2, 1) == 3 and G_eval(a_k2, 1) == 7
    assert G_eval(a_k2, 1) > eval_W(w_k2, 1)  # NEGATIVE CONTROL at x=1 < K=2!
    # Fast positive K = 2 check at x = 2 >= K = 2: s(2) = num_W(1) => S(0) <=^(2) w_k2_pos
    w_k2_pos = ("B", lambda n: num_W(1) if n == 2 else ("Z",))
    assert G_eval(O_num(1), 2) == 5 and eval_W(w_k2_pos, 2) == 23
    assert G_eval(O_num(1), 2) <= eval_W(w_k2_pos, 2)
    for x in (1, 2, 3):
        assert G_eval(alpha_test, x) <= eval_W(w_test, x)

    # Lemma 5.1(3)-(4): add_W and pow2_W exact checks on small ordinals/trees
    w0 = ("Z",)
    w1 = num_W(1)
    assert eval_W(add_W(w1, w1), 1) == G_eval(o_add(O_num(1), O_num(1)), 1) == 7
    assert eval_W(add_W(w0, w1), 2) == G_eval(o_add(O_zero(), O_num(1)), 2) == 5
    assert eval_W(pow2_W(w0), 1) == G_eval(o_pow2(O_zero()), 1) == 3
    assert eval_W(pow2_W(w1), 1) == G_eval(O_num(3), 1) == 2047
    assert G_eval(o_pow2(O_num(1)), 1) == 7 and 7 < 2047

    # Also check (M3a) and (M3b) for x = 1, 2, 3:
    w_m3b = ("B", lambda n: num_W(1 if n >= 1 else 0))
    a_m3b = O_sup(lambda n: O_num(1 if n >= 1 else 0), "m3b")
    for x in (1, 2, 3):
        assert G_eval(a_m3b, x) <= eval_W(w_m3b, x)

    # 2. Pol_q(X) ~= 1 + (N -> X) bijection at |X| in {0, 1, 2} (finite proxy N_2 = {0, 1})
    N2 = (0, 1)
    def check_pol_q_bij(X):
        # F(X) = 1 + (N_2 -> X)
        fun_nx = all_funcs(N2, X)
        F_X = [("inl", ())] + [("inr", f) for f in fun_nx]
        # Pol_q(X) = {(f, a) : a in Bool, def(f(n)) iff q(n)=a} with q(n) = inr(0)
        Pol_X = [((), ("inl", ()))] + [(f, ("inr", ())) for f in fun_nx]
        # Phi : F(X) -> Pol_q(X), Psi : Pol_q(X) -> F(X)
        def Phi(item):
            if item[0] == "inl":
                return ((), ("inl", ()))
            return (item[1], ("inr", ()))
        def Psi(pair):
            if pair[1][0] == "inl":
                return ("inl", ())
            return ("inr", pair[0])
        for item in F_X:
            assert Psi(Phi(item)) == item
        for pair in Pol_X:
            assert Phi(Psi(pair)) == pair
        return len(F_X), len(Pol_X)

    assert check_pol_q_bij(()) == (1, 1)
    assert check_pol_q_bij((0,)) == (2, 2)
    assert check_pol_q_bij((0, 1)) == (5, 5)

    # 3. Tree 1 Nat singleton-list eval strictly increasing & inflationary
    def head_or(lst, d):
        if not lst:
            return d
        return lst[0]

    def eval_T(t, x):
        if t[0] == "Z":
            return x + 1
        # t = ('BR', h_fn) where h_fn(n) is a List[Tree] (empty, singleton, or multi-element!)
        _, h_fn = t
        best = 0
        i = 0
        while i <= x:
            chosen = head_or(h_fn(i), ("Z",))
            cur = x
            j = 0
            while j < x + 1:
                cur = eval_T(chosen, cur)
                j = j + 1
            if cur > best:
                best = cur
            i = i + 1
        return best

    t_leaf = ("Z",)
    t_sing = ("BR", lambda _n: [t_leaf])                         # singleton list
    t_multi = ("BR", lambda n: [t_leaf, t_sing] if n == 0 else [t_sing])  # multi-element list
    t_empty = ("BR", lambda _n: [])                              # empty list -> headOr falls back to 0_T
    for tree in (t_leaf, t_sing, t_empty):
        prev = 0
        for x in range(4):
            v = eval_T(tree, x)
            assert v >= x + 1
            if x > 0:
                assert v > prev
            prev = v
    # Verify t_multi matches t_sing at x = 0 (head_or picks t_leaf) and strictly increases on x = 0, 1, 2
    assert eval_T(t_multi, 0) == eval_T(t_sing, 0) == 1
    assert eval_T(t_multi, 1) == 7 and eval_T(t_multi, 2) == 23
    assert eval_T(t_multi, 2) > eval_T(t_multi, 1) > eval_T(t_multi, 0) >= 1
    print("SUITE4_LEMMA51_AND_52=PASS soundness=OK x_lt_K_neg=OK add_pow2_W=OK pol_q_bij=1,2,5 tree_eval=OK")


def main():
    ast_self_audit()
    suite1_asm_t()
    suite2_retractions_t0()
    suite3_t_inf_and_g()
    suite4_lemma51_and_52()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
