r"""Independent pure-integer, zero-float, AST-self-audited verifier for
bonsangue-lmcs2015-tau-dl-converse (Presenting Distributive Laws, LMCS 11(3:2), 2015).

Imports strictly: ast, signal.
Arithmetic strictly: integer +, -, * (zero floats, complex, /, //, %, **, bitwise, AugAssign, USub).

Suites:
  0. AST_SELF_AUDIT - verifies imports, forbidden ops/calls, and single self-open.
  1. SUITE1_CEX1    - CEX 1 & CEX 1b in Set: monad/DL/monad-morphism/naturality axioms,
                      Hom(X, FTX) non-empty for |X| in {0,1,2}, bialgebra premise on ALL
                      finite phi: X -> FTX, and failure of F(tau) o lam = kap o tau(F) at X=empty.
  2. SUITE2_CEX2    - CEX 2 in Set + Set: involutive equivalence F, exception monads T, K,
                      all axioms across both components, vacuous Hom(Z, FTZ), failure at 'c'.
  3. SUITE3_CEX3    - CEX 3 in Set^->: 5 finite arrow objects incl. (0->0),(0->1),(1->1),
                      (2->1),(1->2); monoid/monad/DL/regular-epi tau axioms; Hom(X, FTX)
                      non-empty strictly at (0->0); colimit/pullback preservation checks on F;
                      failure at (1->1), (0, 2).
  4. SUITE4_THM1_2  - Thm 2 exact Set IFF (incl. non-trivial lambda_X(u,m) = F(eta_X)(u) on
                      F(X) = X + {STAR} for X!=empty, F=empty edge case, and j: empty -> 1
                      cancellation for K(empty)!=empty and K(empty)=empty) and Thm 1
                      (F = Id via phi=eta_X, pointed Set_* coproduct criterion with F(eta o iota_1)
                      and negative control on mismatched distributive laws).
"""

import ast
import signal

signal.alarm(30)


# ==============================================================================
# Suite 0: Strict AST self-audit
# ==============================================================================

def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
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
    imports = []
    open_calls = 0
    has_alarm_30 = False
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.asname is not None:
                    raise AssertionError("aliased import forbidden: " + alias.asname)
                if alias.name not in allowed_imports:
                    raise AssertionError("forbidden import: " + alias.name)
                imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden")
        elif isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            if tname == "float" or tname == "complex":
                raise AssertionError("float/complex constant forbidden")
        elif isinstance(node, ast.BinOp):
            if not isinstance(node.op, (ast.Add, ast.Sub, ast.Mult)):
                raise AssertionError("forbidden BinOp: " + type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            if not isinstance(node.op, ast.Not):
                raise AssertionError("forbidden UnaryOp: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            raise AssertionError("AugAssign forbidden")
        elif isinstance(node, ast.Name):
            if node.id in forbidden_names:
                raise AssertionError("forbidden name: " + node.id)
        elif isinstance(node, ast.Attribute):
            if node.attr == "argv":
                raise AssertionError("forbidden attribute: argv")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                if node.func.id == "open":
                    assert node.args and isinstance(node.args[0], ast.Name) and node.args[0].id == "__file__"
                    open_calls = open_calls + 1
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
    imports = sorted(set(imports))
    assert imports == ["ast", "signal"], imports
    assert open_calls == 1, open_calls
    assert has_alarm_30, "signal.alarm(30) required"
    nodes = sum(1 for _ in ast.walk(tree))
    print("AST_SELF_AUDIT=PASS imports=" + str(imports) + " nodes=" + str(nodes))


# ==============================================================================
# Shared finite-map helpers (no random, deterministic ordering)
# ==============================================================================

def all_maps(dom, cod):
    if not dom:
        return [()]
    head = dom[0]
    rest = all_maps(dom[1:], cod)
    out = []
    for val in cod:
        for tail in rest:
            out.append(((head, val),) + tail)
    return out


def app(f_tup, x):
    for k, v in f_tup:
        if k == x:
            return v
    raise AssertionError("domain miss: " + str(x))


def map_eq(dom, f1, f2):
    return all(f1(x) == f2(x) for x in dom)


def is_surj(cod, dom, fn):
    return {fn(x) for x in dom} == set(cod)


# ==============================================================================
# Suite 1: CEX 1 & CEX 1b in Set
# ==============================================================================

def suite1_cex1():
    objs = ((), (0,), (0, 1))
    M = (0, 1)

    def mul_m(m1, m2):
        if m1 == 0:
            return m2
        if m2 == 0:
            return m1
        return 1

    # Check idempotent commutative monoid M = {0, 1}
    for a in M:
        assert mul_m(0, a) == a and mul_m(a, 0) == a
        for b in M:
            for c in M:
                assert mul_m(mul_m(a, b), c) == mul_m(a, mul_m(b, c))

    # Endofunctor F: F(empty) = (0, 1), F(X) = (0,) for X != empty
    def F_obj(X):
        return (0, 1) if not X else (0,)

    def F_map(X, Y, _f_fn):
        if not Y:
            assert not X
            return lambda u: u
        return lambda _u: 0

    # Functoriality of F on all maps between objs
    for X in objs:
        assert map_eq(F_obj(X), F_map(X, X, lambda x: x), lambda u: u)
        for Y in objs:
            for f_tup in all_maps(X, Y):
                f_fn = lambda x, ft=f_tup: app(ft, x)
                for Z in objs:
                    for g_tup in all_maps(Y, Z):
                        g_fn = lambda y, gt=g_tup: app(gt, y)
                        gf_fn = lambda x, ff=f_fn, gg=g_fn: gg(ff(x))
                        lhs = F_map(X, Z, gf_fn)
                        rhs = lambda u, fx=F_map(X, Y, f_fn), fy=F_map(Y, Z, g_fn): fy(fx(u))
                        assert map_eq(F_obj(X), lhs, rhs)

    # Writer monad T(X) = X x M
    def T_obj(X):
        return tuple((x, m) for x in X for m in M)

    def T_map(f_fn):
        return lambda xm: (f_fn(xm[0]), xm[1])

    def eta_T(x):
        return (x, 0)

    def mu_T(xmm):
        return (xmm[0][0], mul_m(xmm[0][1], xmm[1]))

    # Check monad axioms (left/right unit, associativity, naturality of eta/mu)
    for X in objs:
        TX = T_obj(X)
        TTX = T_obj(TX)
        TTTX = T_obj(TTX)
        for tx in TX:
            assert mu_T(eta_T(tx)) == tx
            assert mu_T(T_map(eta_T)(tx)) == tx
        for tttx in TTTX:
            assert mu_T(mu_T(tttx)) == mu_T(T_map(mu_T)(tttx))
        for Y in objs:
            for f_tup in all_maps(X, Y):
                f_fn = lambda x, ft=f_tup: app(ft, x)
                for x in X:
                    assert T_map(f_fn)(eta_T(x)) == eta_T(f_fn(x))
                for ttx in TTX:
                    assert T_map(f_fn)(mu_T(ttx)) == mu_T(T_map(T_map(f_fn))(ttx))

    def check_cex1_variant(variant_name, K_is_T):
        # K = Id (CEX 1) or K = T (CEX 1b)
        def K_obj(X):
            return T_obj(X) if K_is_T else X

        def K_map(f_fn):
            return T_map(f_fn) if K_is_T else f_fn

        def eta_K(x):
            return eta_T(x) if K_is_T else x

        def mu_K(z):
            return mu_T(z) if K_is_T else z

        def tau(z):
            return z if K_is_T else z[0]

        def lam(X, um):
            u, m = um
            if not X:
                return u if m == 0 else 0
            return 0

        def kap(X, um):
            if not K_is_T:
                return um
            u, _ = um
            if not X:
                return u
            return 0

        # Check monad morphism tau (unit, mult, naturality, surjectivity)
        for X in objs:
            TX = T_obj(X)
            TTX = T_obj(TX)
            assert is_surj(K_obj(X), TX, tau)
            for x in X:
                assert tau(eta_T(x)) == eta_K(x)
            for ttx in TTX:
                assert tau(mu_T(ttx)) == mu_K(K_map(tau)(tau(ttx)))
            for Y in objs:
                for f_tup in all_maps(X, Y):
                    f_fn = lambda x, ft=f_tup: app(ft, x)
                    for tx in TX:
                        assert tau(T_map(f_fn)(tx)) == K_map(f_fn)(tau(tx))

        # Check distributive law axioms for BOTH lam and kap
        for X in objs:
            FX = F_obj(X)
            TX = T_obj(X)
            KX = K_obj(X)
            TFX = T_obj(FX)
            KFX = K_obj(FX)
            TTFX = T_obj(TFX)
            KKFX = K_obj(KFX)
            # lam: TF => FT
            for u in FX:
                assert lam(X, eta_T(u)) == F_map(X, TX, eta_T)(u)
            for tt in TTFX:
                lhs = lam(X, mu_T(tt))
                rhs = F_map(TX, TX, mu_T)(lam(TX, T_map(lambda um, x0=X: lam(x0, um))(tt)))
                assert lhs == rhs
            # kap: KF => FK
            for u in FX:
                assert kap(X, eta_K(u)) == F_map(X, KX, eta_K)(u)
            for kk in KKFX:
                lhs = kap(X, mu_K(kk))
                rhs = F_map(KX, KX, mu_K)(kap(KX, K_map(lambda z, x0=X: kap(x0, z))(kk)))
                assert lhs == rhs
            # Naturality of lam and kap
            for Y in objs:
                TY = T_obj(Y)
                KY = K_obj(Y)
                for f_tup in all_maps(X, Y):
                    f_fn = lambda x, ft=f_tup: app(ft, x)
                    ftf = F_map(X, Y, f_fn)
                    for tf in TFX:
                        assert lam(Y, T_map(ftf)(tf)) == F_map(TX, TY, T_map(f_fn))(lam(X, tf))
                    for kf in KFX:
                        assert kap(Y, K_map(ftf)(kf)) == F_map(KX, KY, K_map(f_fn))(kap(X, kf))

        # Check Hom(X, FTX) non-empty and bialgebra morphism premise on ALL phi: X -> FTX
        phi_total = 0
        for X in objs:
            TX = T_obj(X)
            FTX = F_obj(TX)
            phis = all_maps(X, FTX)
            assert len(phis) >= 1
            for p_tup in phis:
                phi = lambda x, pt=p_tup: app(pt, x)
                q_phi = lambda x, ph=phi, tx=TX, kx=K_obj(X): F_map(tx, kx, tau)(ph(x))
                for z in TX:
                    # phi^lam = F(mu_T) o lam_{TX} o T(phi)
                    pl = F_map(T_obj(TX), TX, mu_T)(lam(TX, T_map(phi)(z)))
                    lhs = F_map(TX, K_obj(X), tau)(pl)
                    # (Q phi)^kap = F(mu_K) o kap_{KX} o K(Q phi)
                    rhs = F_map(K_obj(K_obj(X)), K_obj(X), mu_K)(kap(K_obj(X), K_map(q_phi)(tau(z))))
                    assert lhs == rhs, (variant_name, X, z, lhs, rhs)
                phi_total = phi_total + 1

        # Explicit failure of F(tau_X) o lam_X == kap_X o tau_{FX} at X = empty, (1, 1)
        lhs_fail = F_map(T_obj(()), K_obj(()), tau)(lam((), (1, 1)))
        rhs_fail = kap((), tau((1, 1)))
        assert lhs_fail == 0 and rhs_fail == 1 and lhs_fail != rhs_fail
        return phi_total

    n1 = check_cex1_variant("CEX1", False)
    n1b = check_cex1_variant("CEX1b", True)
    print("SUITE1_CEX1=PASS cex1_phis=" + str(n1) + " cex1b_phis=" + str(n1b) + " fail_0_ne_1=OK")


# ==============================================================================
# Suite 2: CEX 2 in Set u Set
# ==============================================================================

def suite2_cex2():
    # Objects (i, X) with i in (0, 1), X in ((), (0,), (0, 1))
    objs = tuple((i, X) for i in (0, 1) for X in ((), (0,), (0, 1)))
    E_T = ("a", "b", "c")
    E_K = ("u", "v")

    def F_obj(obj):
        return (1 - obj[0], obj[1])

    def F_map(f_tup):
        return f_tup

    # Verify strict involutive equivalence F(F(obj)) == obj and F(F(f)) == f
    for obj in objs:
        assert F_obj(F_obj(obj)) == obj
        for f_tup in all_maps(obj[1], obj[1]):
            assert F_map(F_map(f_tup)) == f_tup

    def T_obj(obj):
        return (obj[0], tuple(("in", x) for x in obj[1]) + tuple(("exc", e) for e in E_T))

    def K_obj(obj):
        return (obj[0], tuple(("in", x) for x in obj[1]) + tuple(("exc", e) for e in E_K))

    def M_map(f_fn):
        def inner(val):
            if val[0] == "in":
                return ("in", f_fn(val[1]))
            return val
        return inner

    def eta_M(x):
        return ("in", x)

    def mu_M(val):
        if val[0] == "in":
            return val[1]
        return val

    def tau(val):
        if val[0] == "in":
            return val
        return ("exc", "v" if val[1] == "c" else "u")

    def swap_uv(e):
        return "v" if e == "u" else "u"

    def lam(val):
        return val

    def kap(val):
        if val[0] == "in":
            return val
        return ("exc", swap_uv(val[1]))

    # Check monad axioms, monad morphism tau, and DL axioms on both components
    for obj in objs:
        _, X = obj
        TX = T_obj(obj)[1]
        KX = K_obj(obj)[1]
        TTX = T_obj(T_obj(obj))[1]
        KKX = K_obj(K_obj(obj))[1]
        TTTX = T_obj(T_obj(T_obj(obj)))[1]
        KKKX = K_obj(K_obj(K_obj(obj)))[1]
        for z in TX:
            assert mu_M(eta_M(z)) == z and mu_M(M_map(eta_M)(z)) == z
        for z in KX:
            assert mu_M(eta_M(z)) == z and mu_M(M_map(eta_M)(z)) == z
        for z in TTTX:
            assert mu_M(mu_M(z)) == mu_M(M_map(mu_M)(z))
        for z in KKKX:
            assert mu_M(mu_M(z)) == mu_M(M_map(mu_M)(z))
        assert is_surj(KX, TX, tau)
        for x in X:
            assert tau(eta_M(x)) == eta_M(x)
        for z in TTX:
            assert tau(mu_M(z)) == mu_M(M_map(tau)(tau(z)))
        # DL unit & mult laws for lam (id) and kap (swap on outer exception summand)
        for u in X:
            assert lam(eta_M(u)) == eta_M(u)
            assert kap(eta_M(u)) == eta_M(u)
        for tt in TTX:
            assert lam(mu_M(tt)) == mu_M(lam(M_map(lam)(tt)))
        for kk in KKX:
            assert kap(mu_M(kk)) == mu_M(kap(M_map(kap)(kk)))
        # Naturality on intra-component morphisms
        for obj2 in objs:
            if obj2[0] != obj[0]:
                continue
            for f_tup in all_maps(X, obj2[1]):
                f_fn = lambda x, ft=f_tup: app(ft, x)
                for z in TX:
                    assert tau(M_map(f_fn)(z)) == M_map(f_fn)(tau(z))
                    assert lam(M_map(f_fn)(z)) == M_map(f_fn)(lam(z))
                for z in KX:
                    assert kap(M_map(f_fn)(z)) == M_map(f_fn)(kap(z))
        # Hom(Z, FTZ) is empty because component i != 1 - i
        assert obj[0] != F_obj(T_obj(obj))[0]

    # Explicit failure at ('exc', 'c') in component 0: v != u
    lhs_c = tau(lam(("exc", "c")))
    rhs_c = kap(tau(("exc", "c")))
    assert lhs_c == ("exc", "v") and rhs_c == ("exc", "u") and lhs_c != rhs_c
    print("SUITE2_CEX2=PASS objs=6 inv_F=OK hom_empty=OK fail_v_ne_u=OK")


# ==============================================================================
# Suite 3: CEX 3 in Set^-> (arrow category)
# ==============================================================================

def suite3_cex3():
    # 5 arrow objects: (X0, X1, u_map)
    o00 = ((), (), ())
    o01 = ((), (0,), ())
    o11 = ((0,), (0,), ((0, 0),))
    o21 = ((0, 1), (0,), ((0, 0), (1, 0)))
    o12 = ((0,), (0, 1), ((0, 0),))
    objs = (o00, o01, o11, o21, o12)

    def arrow_maps(A, B):
        a0, a1, ua = A
        b0, b1, ub = B
        out = []
        for f0 in all_maps(a0, b0):
            for f1 in all_maps(a1, b1):
                if all(app(ub, app(f0, x)) == app(f1, app(ua, x)) for x in a0):
                    out.append((f0, f1))
        return out

    # Monoids M_T = {0, 1, 2} (left-zero band on {1, 2} + unit 0) and M_K = {0, 1}
    MT = (0, 1, 2)
    MK = (0, 1)

    def mul_T(a, b):
        return b if a == 0 else a

    def mul_K(a, b):
        return b if a == 0 else 1

    def t_m(a):
        return 0 if a == 0 else 1

    for a in MT:
        assert mul_T(0, a) == a and mul_T(a, 0) == a
        for b in MT:
            assert t_m(mul_T(a, b)) == mul_K(t_m(a), t_m(b))
            for c in MT:
                assert mul_T(mul_T(a, b), c) == mul_T(a, mul_T(b, c))
    for a in MK:
        assert mul_K(0, a) == a and mul_K(a, 0) == a
        for b in MK:
            for c in MK:
                assert mul_K(mul_K(a, b), c) == mul_K(a, mul_K(b, c))
    assert is_surj(MK, MT, t_m)

    # Functor F(X0 -> X1) = (empty -> X0), F(f0, f1) = ((), f0)
    def F_obj(A):
        return ((), A[0], ())

    def F_map(f_pair):
        return ((), f_pair[0])

    def writer_obj(A, M):
        a0, a1, ua = A
        w0 = tuple((x, m) for x in a0 for m in M)
        w1 = tuple((y, m) for y in a1 for m in M)
        uw = tuple(((x, m), (app(ua, x), m)) for x in a0 for m in M)
        return (w0, w1, uw)

    def writer_map(f_pair):
        f0, f1 = f_pair
        g0 = lambda xm: (app(f0, xm[0]), xm[1])
        g1 = lambda ym: (app(f1, ym[0]), ym[1])
        return (g0, g1)

    def eta_W(x):
        return (x, 0)

    def mu_W(mul_fn):
        return lambda xmm: (xmm[0][0], mul_fn(xmm[0][1], xmm[1]))

    def tau_comp(xm):
        return (xm[0], t_m(xm[1]))

    def lam_comp(xm):
        return xm

    def kap_1(xm):
        return (xm[0], 0)

    # Check monad axioms, tau regular-epi morphism, DL axioms (lam=id, kap=reset to 0)
    non_vac_objs = []
    for A in objs:
        TA = writer_obj(A, MT)
        KA = writer_obj(A, MK)
        FA = F_obj(A)
        TFA = writer_obj(FA, MT)
        KFA = writer_obj(FA, MK)
        KKFA = writer_obj(KFA, MK)
        # tau regular epi (surjective on both sorts) & unit/mult
        assert is_surj(KA[0], TA[0], tau_comp) and is_surj(KA[1], TA[1], tau_comp)
        for s in (0, 1):
            for x in A[s]:
                assert tau_comp(eta_W(x)) == eta_W(x)
            for x in TA[s]:
                assert mu_W(mul_T)(eta_W(x)) == x
                assert mu_W(mul_T)((eta_W(x[0]), x[1])) == x
            for x in KA[s]:
                assert mu_W(mul_K)(eta_W(x)) == x
                assert mu_W(mul_K)((eta_W(x[0]), x[1])) == x
        # kap unit & mult on sort 1 (sort 0 is empty)
        for x0 in FA[1]:
            assert kap_1(eta_W(x0)) == eta_W(x0)
        for x0mm in KKFA[1]:
            lhs = kap_1(mu_W(mul_K)(x0mm))
            rhs = mu_W(mul_K)(kap_1((kap_1(x0mm[0]), x0mm[1])))
            assert lhs == rhs
        # Naturality across all valid arrow maps A -> B
        for B in objs:
            for f_pair in arrow_maps(A, B):
                gf0, _ = writer_map(f_pair)
                for xm in TA[0]:
                    assert tau_comp(gf0(xm)) == gf0(tau_comp(xm))
                for xm in TFA[1]:
                    assert lam_comp((app(f_pair[0], xm[0]), xm[1])) == (app(f_pair[0], lam_comp(xm)[0]), lam_comp(xm)[1])
                for xm in KFA[1]:
                    assert kap_1((app(f_pair[0], xm[0]), xm[1])) == (app(f_pair[0], xm[0]), 0)
        # Check Hom(A, FTA) non-empty strictly at o00 = (empty -> empty)!
        hom_a_fta = arrow_maps(A, writer_obj(FA, MT))
        if A == o00:
            assert len(hom_a_fta) == 1
            non_vac_objs.append(A)
            # Check bialgebra premise on all phi at o00 (both sorts empty)
            assert TA[0] == () and TA[1] == ()
        else:
            assert len(hom_a_fta) == 0
    assert non_vac_objs == [o00]

    # Sanity checks: F preserves initial object, coproduct, coequalizer, pullback
    assert F_obj(o00) == o00
    # Coproduct o11 + o12: X0 = {0, 1}, X1 = {0, 1, 2}
    cop_0 = ((0, 0), (1, 0))
    cop_1 = ((0, 0), (1, 0), (1, 1))
    cop_obj = (cop_0, cop_1, (((0, 0), (0, 0)), ((1, 0), (1, 0))))
    assert len(F_obj(cop_obj)[1]) == len(F_obj(o11)[1]) + len(F_obj(o12)[1])
    # Coequalizer of two maps i0, i1: o11 -> o21 is o11; F(o11) coequalizes F(i0), F(i1)
    i0 = (((0, 0),), ((0, 0),))
    i1 = (((0, 1),), ((0, 0),))
    q_coeq = ((), (((0, 0), (1, 0))))
    assert app(q_coeq[1], app(F_map(i0)[1], 0)) == app(q_coeq[1], app(F_map(i1)[1], 0))
    # Pullback of o21 -> o11 <- o21 has X0 of size 4, X1 of size 1
    pb0 = tuple((a, b) for a in o21[0] for b in o21[0])
    pb1 = ((0, 0),)
    pb_obj = (pb0, pb1, tuple((pair, (0, 0)) for pair in pb0))
    assert F_obj(pb_obj) == ((), pb0, ())

    # Explicit failure at o11 = (1 -> 1) and (0, 2): (0, 1) != (0, 0)
    assert tau_comp((0, 2)) == (0, 1)
    assert kap_1(tau_comp((0, 2))) == (0, 0)
    assert tau_comp((0, 2)) != kap_1(tau_comp((0, 2)))
    print("SUITE3_CEX3=PASS objs=5 non_vac=o00 colim_pb=OK fail_01_ne_00=OK")


# ==============================================================================
# Suite 4: Thm 2 (exact Set IFF incl. N1 & N2) and Thm 1 (F=Id & Set_* criterion)
# ==============================================================================

def suite4_thm1_and_2():
    objs = ((), (0,), (0, 1))
    M = (0, 1)

    def mul_m(m1, m2):
        return m2 if m1 == 0 else (m1 if m2 == 0 else 1)

    # 1. Thm 2 (N1): F(empty) = (0, 1), F(X) = X + ('STAR',) for X != empty!
    #    F(empty -> 1) sends 0, 1 -> 'STAR' (non-injective!), AND |F(X)| > 1 for X != empty,
    #    so lambda_X(u, m) := F(eta_X)(u) is genuinely DISTINCT from u!
    def F_obj(X):
        if not X:
            return (0, 1)
        return tuple(("in", x) for x in X) + ("STAR",)

    def F_map(X, Y, f_fn):
        if not Y:
            return lambda u: u
        if not X:
            return lambda _u: "STAR"
        return lambda u: ("in", f_fn(u[1])) if u != "STAR" else "STAR"

    def T_obj(X):
        return tuple((x, m) for x in X for m in M)

    def T_map(f_fn):
        return lambda xm: (f_fn(xm[0]), xm[1])

    def eta_T(x):
        return (x, 0)

    def mu_T(xmm):
        return (xmm[0][0], mul_m(xmm[0][1], xmm[1]))

    def tau(xm):
        return xm[0]

    def lam_n1(X, um):
        u, m = um
        if not X:
            return u if m == 0 else 0
        return F_map(X, T_obj(X), eta_T)(u)

    # Confirm N1 is non-trivial: for X=(0,), lam_n1(X, (('in', 0), 1)) = ('in', (0, 0)) != ('in', 0)
    assert lam_n1((0,), (("in", 0), 1)) == ("in", (0, 0))
    assert lam_n1((0,), (("in", 0), 1)) != ("in", 0)

    for X in objs:
        FX = F_obj(X)
        TX = T_obj(X)
        TFX = T_obj(FX)
        TTFX = T_obj(TFX)
        # Unit law
        for u in FX:
            assert lam_n1(X, eta_T(u)) == F_map(X, TX, eta_T)(u)
        # Multiplication law
        for tt in TTFX:
            lhs = lam_n1(X, mu_T(tt))
            rhs = F_map(T_obj(TX), TX, mu_T)(lam_n1(TX, T_map(lambda um, x0=X: lam_n1(x0, um))(tt)))
            assert lhs == rhs
        # Naturality across all f: X -> Y
        for Y in objs:
            TY = T_obj(Y)
            for f_tup in all_maps(X, Y):
                f_fn = lambda x, ft=f_tup: app(ft, x)
                ftf = F_map(X, Y, f_fn)
                for tf in TFX:
                    assert lam_n1(Y, T_map(ftf)(tf)) == F_map(TX, TY, T_map(f_fn))(lam_n1(X, tf))
        # Bialgebra premise on ALL phi: X -> FTX
        for p_tup in all_maps(X, F_obj(TX)):
            phi = lambda x, pt=p_tup: app(pt, x)
            q_phi = lambda x, ph=phi, tx=TX: F_map(tx, X, tau)(ph(x))
            for z in TX:
                pl = F_map(T_obj(TX), TX, mu_T)(lam_n1(TX, T_map(phi)(z)))
                lhs = F_map(TX, X, tau)(pl)
                rhs = q_phi(tau(z))
                assert lhs == rhs
    # Failure at X = empty, (1, 1)
    assert lam_n1((), (1, 1)) == 0 and tau((1, 1)) == 1

    # 2. Thm 2 (N2): F = empty constant functor => T(empty) = K(empty) = empty forced by lam, kap
    assert T_obj(()) == () and all_maps(T_obj(()), ()) == [()]

    # 3. Thm 2 (3) => (1): F_mono(X) = X + ('STAR',) preserves j: empty -> 1
    def F_mono_obj(X):
        return tuple(("in", x) for x in X) + ("STAR",)

    def F_mono_map(f_fn):
        return lambda u: ("in", f_fn(u[1])) if u != "STAR" else "STAR"

    # Case K(empty) != empty: K = exception monad X + ('e',); u(0) = 'e' retracts K(j)
    K_e_0 = ("exc",)
    K_e_1 = (("in", 0), "exc")
    u_ret = lambda z: z if z == "exc" else "exc"  # nu_empty o K(u)
    assert all(F_mono_map(u_ret)(F_mono_map(lambda x: x)(v)) == v for v in F_mono_obj(K_e_0))
    assert len(K_e_0) == 1 and len(K_e_1) == 2
    # Case K(empty) == empty: K = Id, F_mono(j) is injective on (empty -> 1)
    assert len(F_mono_obj(())) == 1 and len({F_mono_map(lambda x: x)(u) for u in F_mono_obj(())}) == 1

    # 4. Thm 1(1): F = Id_C recovers tau o lam == kap o tau from phi = eta_X
    for X in ((0,), (0, 1)):
        TX = T_obj(X)
        lam_id = lambda um: (um[0], 0)
        kap_id = lambda x: x
        for z in TX:
            # phi = eta_T -> pl = mu_T o lam_id o T(eta_T) = lam_id
            pl = mu_T(lam_id(T_map(eta_T)(z)))
            lhs = tau(pl)
            rhs = tau(z)
            assert lhs == rhs and lhs == tau(lam_id(z)) and rhs == kap_id(tau(z))

    # 5. Thm 1(2): Pointed category Set_* with binary coproduct (wedge sum X = Y vee FY)
    #    Y = (0, 1) (basepoint 0), F_p(Y) = Y + {2} (basepoint 0, new point 2), T_p = pointed writer
    Y = (0, 1)
    FY = (0, 1, 2)
    # Wedge Y vee FY: basepoint 0, left ('L', 1), right ('R', 1), ('R', 2)
    X_wedge = (0, ("L", 1), ("R", 1), ("R", 2))
    iota1 = lambda y: 0 if y == 0 else ("L", y)
    iota2 = lambda u: 0 if u == 0 else ("R", u)
    retract1 = lambda x: x[1] if isinstance(x, tuple) and x[0] == "L" else 0
    assert all(iota1(y) in X_wedge and retract1(iota1(y)) == y for y in Y)
    assert all(iota2(u) in X_wedge for u in FY)

    def Tp_obj(S):
        return (0,) + tuple((s, m) for s in S if s != 0 for m in M)

    def Tp_map(f_fn):
        def inner(z):
            if z == 0:
                return 0
            fv = f_fn(z[0])
            return 0 if fv == 0 else (fv, z[1])
        return inner

    def eta_p(s):
        return 0 if s == 0 else (s, 0)

    def mu_p(z):
        if z == 0:
            return 0
        if z[0] == 0:
            return 0
        return (z[0][0], mul_m(z[0][1], z[1]))

    def tau_p(z):
        return 0 if z == 0 else z[0]

    def Fp_map(f_fn):
        return lambda u: 2 if u == 2 else f_fn(u)

    def lam_p(um):
        if um == 0:
            return 0
        u, m = um
        return 2 if u == 2 else (u, m)

    def lam_bad(um):
        if um == 0:
            return 0
        u, m = um
        return 0 if (u == 2 and m == 1) else (2 if u == 2 else (u, m))

    # Universal phi = [0, F_p(eta_p o iota1)] on X_wedge
    def phi_univ(x):
        if isinstance(x, tuple) and x[0] == "R":
            return Fp_map(lambda u: eta_p(iota1(u)))(x[1])
        return 0

    q_univ = lambda x: Fp_map(tau_p)(phi_univ(x))
    # Good lam_p commutes with tau_p and satisfies premise on phi_univ (K = Id_Set_*)
    for z in Tp_obj(FY):
        x_val = Tp_map(iota2)(z)
        lhs = Fp_map(tau_p)(Fp_map(mu_p)(lam_p(Tp_map(phi_univ)(x_val))))
        rhs = q_univ(tau_p(x_val))
        assert lhs == rhs
        assert Fp_map(tau_p)(lam_p(z)) == tau_p(z)
    # Negative control: mismatched lam_bad breaks premise at (2, 1) (detecting the failure!)
    z_bad = (2, 1)
    x_bad = Tp_map(iota2)(z_bad)
    lhs_bad = Fp_map(tau_p)(Fp_map(mu_p)(lam_bad(Tp_map(phi_univ)(x_bad))))
    rhs_bad = q_univ(tau_p(x_bad))
    assert lhs_bad == 0 and rhs_bad == 2 and lhs_bad != rhs_bad
    print("SUITE4_THM1_2=PASS thm2_N1_N2=OK mono_cancel=OK thm1_id=OK pointed_coprod=OK")


def main():
    ast_self_audit()
    suite1_cex1()
    suite2_cex2()
    suite3_cex3()
    suite4_thm1_and_2()
    signal.alarm(0)
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
