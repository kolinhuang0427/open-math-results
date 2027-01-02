"""Independent pure-integer verifier for Nakazawa-Katsumata EPTCS 2012 stream models.

Verifies Orientation A ([S -> D] <| D) collapse identities (Phi_0 o Psi_0)(f)(d') =
Psi(Phi(f(d'))) and (Psi_0 o Phi_0)(d) = Psi(Phi(d)) (including a non-constant
stream-dependent retract case), EP-pair (e_0, p_0) and mixed-variance bifunctor
T(f, h) axioms on finite CPO stages (exhausting all 35 monotone maps f1_d0 -> f1_d0),
Orientation B (D <| [S -> D]) Examples B1 and B2 on D = {0 < 1} with length-3
stream prefixes D_0^3 (20 monotone maps, zero coordinate truncation), and negative
controls including a 5-clause Definition 3.1 item 4 lambda-mu evaluator checking
{const_0} failure vs full monotone closure (doi:10.4204/EPTCS.97.3, arXiv:1210.3116).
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
        elif isinstance(node, (ast.Div, ast.FloorDiv, ast.Pow)):
            raise AssertionError("Forbidden operator: " + type(node).__name__)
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
                and type(node.args[0].value) is int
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
# Finite CPO helpers
# =============================================================================


def all_monotone_maps(dom, cod, dom_le, cod_le):
    """Return tuple of all monotone maps dom -> cod as tuples of outputs."""
    out = []
    cur = [None] * len(dom)

    def rec(i):
        if i == len(dom):
            out.append(tuple(cur))
            return
        for y in cod:
            ok = True
            for j in range(i):
                if dom_le(dom[j], dom[i]) and not cod_le(cur[j], y):
                    ok = False
                    break
                if dom_le(dom[i], dom[j]) and not cod_le(y, cur[j]):
                    ok = False
                    break
            if ok:
                cur[i] = y
                rec(i + 1)

    rec(0)
    return tuple(out)


def fn_le(f, g, cod_le):
    return all(cod_le(a, b) for a, b in zip(f, g))


def suite1_orient_a():
    # 1. Verify exact EP-pair (e_0, p_0) on D_0 = {0 < 1} with S_2 = D_0^2 (4 tuples)
    d0 = (0, 1)
    d0_le = lambda a, b: a <= b
    s2 = ((0, 0), (0, 1), (1, 0), (1, 1))
    s2_le = lambda a, b: a[0] <= b[0] and a[1] <= b[1]

    mono_s2_d0 = all_monotone_maps(s2, d0, s2_le, d0_le)
    assert len(mono_s2_d0) == 6
    non_mono_cnt = 0
    for mask in range(16):
        cand = tuple((mask >> k) & 1 for k in range(4))
        if cand not in mono_s2_d0:
            non_mono_cnt += 1
    assert non_mono_cnt == 10

    fd0 = (None,) + tuple(("up", g) for g in mono_s2_d0)

    def fd0_le(x, y):
        if x is None:
            return True
        if y is None:
            return False
        return fn_le(x[1], y[1], d0_le)

    const_1 = (1, 1, 1, 1)
    e0 = {0: None, 1: ("up", const_1)}
    p0 = {x: (0 if x is None else x[1][0]) for x in fd0}
    for a in d0:
        for b in d0:
            if d0_le(a, b):
                assert fd0_le(e0[a], e0[b])
    for x in fd0:
        for y in fd0:
            if fd0_le(x, y):
                assert d0_le(p0[x], p0[y])
    for a in d0:
        assert p0[e0[a]] == a
    for x in fd0:
        assert fd0_le(e0[p0[x]], x)

    # 2. Verify mixed-variance bifunctor T(X, Y) = (X => Y)_bot and induced EP-pair
    #    F(e_0, p_0) = (T(p_0, e_0), T(e_0, p_0)) across ALL 35 monotone maps h: F1(D_0) -> F1(D_0)
    mono_d0_d0 = all_monotone_maps(d0, d0, d0_le, d0_le)
    assert len(mono_d0_d0) == 3
    f1_d0 = (None,) + tuple(("up", g) for g in mono_d0_d0)

    def f1_le(x, y):
        if x is None:
            return True
        if y is None:
            return False
        return fn_le(x[1], y[1], d0_le)

    e0_1 = {0: None, 1: ("up", (1, 1))}
    p0_1 = {x: (0 if x is None else x[1][0]) for x in f1_d0}
    for a in d0:
        for b in d0:
            if d0_le(a, b):
                assert f1_le(e0_1[a], e0_1[b])
    for x in f1_d0:
        for y in f1_d0:
            if f1_le(x, y):
                assert d0_le(p0_1[x], p0_1[y])
    assert all(p0_1[e0_1[a]] == a for a in d0)
    assert all(f1_le(e0_1[p0_1[x]], x) for x in f1_d0)

    f1_idx = {x: i for i, x in enumerate(f1_d0)}

    def t_apply(f_map, f_dom, h_map, x):
        # T(f, h)(bot) = bot; T(f, h)(up(g)) = up(h o g o f)
        if x is None:
            return None
        g = x[1]
        return ("up", tuple(h_map[g[f_map[z]]] for z in f_dom))

    # F(e_0, p_0)(bot) = bot and F(p_0, e_0)(bot) = bot
    assert t_apply(p0_1, f1_d0, e0_1, None) is None
    assert t_apply(e0_1, d0, p0_1, None) is None
    assert t_apply(e0_1, d0, p0_1, t_apply(p0_1, f1_d0, e0_1, None)) is None
    assert f1_le(t_apply(p0_1, f1_d0, e0_1, t_apply(e0_1, d0, p0_1, None)), None)

    # Check F(p_0)(F(e_0)(up(g))) == up(g) for all 3 g in mono_d0_d0 + monotonicity of F(e_0)
    fe_vals = [None]
    for g in mono_d0_d0:
        fe_g = tuple(e0_1[g[p0_1[y]]] for y in f1_d0)
        for i, y1 in enumerate(f1_d0):
            for j, y2 in enumerate(f1_d0):
                if f1_le(y1, y2):
                    assert f1_le(fe_g[i], fe_g[j])
        fp_fe_g = tuple(p0_1[fe_g[f1_idx[e0_1[a]]]] for a in d0)
        assert fp_fe_g == g
        fe_vals.append(("up", fe_g))
    for i, x1 in enumerate(f1_d0):
        for j, x2 in enumerate(f1_d0):
            if f1_le(x1, x2):
                if fe_vals[i] is not None:
                    assert fe_vals[j] is not None and all(
                        f1_le(a, b) for a, b in zip(fe_vals[i][1], fe_vals[j][1])
                    )

    # Exhaustively enumerate ALL 35 monotone maps h: f1_d0 -> f1_d0; check F(p_0) monotonicity
    # and F(e_0)(F(p_0)(up(h))) <= up(h)
    all_hs = all_monotone_maps(f1_d0, f1_d0, f1_le, f1_le)
    assert len(all_hs) == 35
    fp_list = []
    for h in all_hs:
        fp_h = tuple(p0_1[h[f1_idx[e0_1[a]]]] for a in d0)
        for i, a1 in enumerate(d0):
            for j, a2 in enumerate(d0):
                if d0_le(a1, a2):
                    assert d0_le(fp_h[i], fp_h[j])
        fe_fp_h = tuple(e0_1[fp_h[p0_1[y]]] for y in f1_d0)
        assert all(f1_le(fe_fp_h[i], h[i]) for i in range(len(f1_d0)))
        fp_list.append(fp_h)
    for i, h1 in enumerate(all_hs):
        for j, h2 in enumerate(all_hs):
            if all(f1_le(h1[k], h2[k]) for k in range(len(f1_d0))):
                assert fn_le(fp_list[i], fp_list[j], d0_le)

    # Also verify local monotonicity of mixed-variance T(f, h) on 3-element chain Y = {0<1<2}
    # vs failure of F(e) monotonicity under the EP-order e_1 < e_2 (p_2 < p_1)
    y3 = (0, 1, 2)
    e1 = {0: 0, 1: 1}
    p1 = {0: 0, 1: 1, 2: 1}
    e2 = {0: 0, 1: 2}
    p2 = {0: 0, 1: 0, 2: 1}
    assert all(e1[a] <= e2[a] for a in d0) and all(p2[y] <= p1[y] for y in y3)
    assert e1[p1[1]] == 1 and e2[p2[1]] == 0  # F(e) NOT monotone on EP-order!
    assert e1[p2[1]] <= e2[p2[1]] and e2[p2[1]] <= e2[p1[1]]  # T(f, h) IS monotone in both f and h!

    # 3. Direct check of Theorem 1 collapse identities with consistent tuple streams:
    #    Every stream is a tuple s of elements of D; cons(dp, s) = (dp,) + s.
    #    Explicitly assert Phi(Psi(g)) == g on ALL g in retract image AND on every
    #    h_{d, d'} and g_f passed to Psi (no type mismatches, includes non-constant g & f!).
    def check_collapse(d_vals, g_basis, psi_fn, phi_fn, test_fs, g_check):
        s_len1 = tuple((a,) for a in d_vals)
        s_len2 = tuple((a, b) for a in d_vals for b in d_vals)

        # Verify Phi(Psi(g)) == g on every element of the retract image [S -> D]
        for g_el in g_basis:
            img_d = psi_fn(g_el)
            rt_g = phi_fn(img_d)
            for s in s_len2:
                assert rt_g(s) == g_el(s), ("retraction failed", s, rt_g(s), g_el(s))

        def star(d, s_tup):
            return phi_fn(d)(s_tup)

        def phi0(d):
            res = []
            for dp in d_vals:
                h_fn = lambda s_tail, _d=d, _dp=dp: star(_d, (_dp,) + s_tail)
                assert g_check(h_fn, s_len1), "h_{d,d'} not in [S -> D]"
                rt_h = phi_fn(psi_fn(h_fn))
                for s_t in s_len1:
                    assert rt_h(s_t) == h_fn(s_t)
                res.append(psi_fn(h_fn))
            return tuple(res)

        def psi0(f_tup):
            gf = lambda s_tup: star(f_tup[s_tup[0]], s_tup[1:])
            assert g_check(gf, s_len2), "g_f not in [S -> D]"
            rt_gf = phi_fn(psi_fn(gf))
            for s_t in s_len2:
                assert rt_gf(s_t) == gf(s_t)
            return psi_fn(gf)

        for d in d_vals:
            assert psi0(phi0(d)) == psi_fn(phi_fn(d))
        for f_tup in test_fs:
            res = phi0(psi0(f_tup))
            for dp in d_vals:
                assert res[dp] == psi_fn(phi_fn(f_tup[dp]))
        psi_phi_id = all(psi_fn(phi_fn(d)) == d for d in d_vals)
        phi0_psi0_id = all(all(phi0(psi0(f))[dp] == f[dp] for dp in d_vals) for f in test_fs)
        psi0_phi0_id = all(psi0(phi0(d)) == d for d in d_vals)
        assert psi0_phi0_id == psi_phi_id
        has_id = d_vals in test_fs
        has_all_const = all(tuple(c for _ in d_vals) in test_fs for c in d_vals)
        if has_id or has_all_const:
            assert phi0_psi0_id == psi_phi_id
        return (psi_phi_id, phi0_psi0_id, psi0_phi0_id)

    def mk_const(val):
        return lambda _s: val

    # Retract case 1: D = {0, 1}, G = {const_1}; id_D, c_0, c_1 ALL in [D -> D]
    c1_fn = mk_const(1)
    r_ret = check_collapse(
        (0, 1),
        (c1_fn,),
        lambda g: 1,
        lambda _d: c1_fn,
        ((0, 1), (0, 0), (1, 1)),
        lambda g, ss: all(g(s) == 1 for s in ss),
    )
    assert r_ret == (False, False, False)

    # Retract case 2 (non-constant, genuinely stream-head-dependent!):
    # D = {0, 1, 2, 3}, G = {const_1, const_2, head_12}, head_12(s) = 1 if s[0] in (0,1) else 2.
    # Psi(const_1)=1, Psi(const_2)=2, Psi(head_12)=3; Phi(0)=Phi(1)=const_1, Phi(2)=const_2, Phi(3)=head_12.
    # Non-constant f_* = (0, 0, 2, 2) has g_{f_*}(s) = head_12(s) in G, and Phi_0(Psi_0(f_*))(0) = 1 != 0!
    c2_fn = mk_const(2)
    head_12 = lambda s: 1 if s[0] in (0, 1) else 2

    def g_ok_r2(g, ss):
        vals = [g(s) for s in ss]
        if all(v == 1 for v in vals) or all(v == 2 for v in vals):
            return True
        return all(g(s) == (1 if s[0] in (0, 1) else 2) for s in ss)

    def psi_r2(g):
        v0 = g((0, 0))
        v2 = g((2, 0))
        if v0 == 1 and v2 == 1:
            return 1
        if v0 == 2 and v2 == 2:
            return 2
        assert v0 == 1 and v2 == 2
        return 3

    def phi_r2(d):
        if d in (0, 1):
            return c1_fn
        if d == 2:
            return c2_fn
        return head_12

    f_star = (0, 0, 2, 2)
    r_ret2 = check_collapse(
        (0, 1, 2, 3),
        (c1_fn, c2_fn, head_12),
        psi_r2,
        phi_r2,
        ((0, 0, 0, 0), (1, 1, 1, 1), (2, 2, 2, 2), f_star),
        g_ok_r2,
    )
    assert r_ret2 == (False, False, False)

    # Isomorphism check on D = {0, 1}: G = {const_0, const_1}, Psi(g)=g((0,0)), Phi(d)=const_d
    c0_fn = mk_const(0)
    r_iso = check_collapse(
        (0, 1),
        (c0_fn, c1_fn),
        lambda g: g((0, 0)),
        lambda d: c0_fn if d == 0 else c1_fn,
        ((0, 0), (1, 1)),
        lambda g, ss: all(g(s) == 0 for s in ss) or all(g(s) == 1 for s in ss),
    )
    assert r_iso == (True, True, True)

    print("SUITE1_ORIENT_A=PASS dedekind_M2=6 ep_pair=OK bifunctor_all35=OK collapse_nonconst=FFF iso=TTT")


def suite2_orient_b():
    # Use length-3 stream prefixes D_0^3 (8 tuples, Dedekind M(3) = 20 monotone maps)
    # so Example B2's g_id(t) = Phi(t[0])((t[1], t[2])) evaluates t[2] with ZERO truncation!
    d0 = (0, 1)
    d0_le = lambda a, b: a <= b
    s2 = ((0, 0), (0, 1), (1, 0), (1, 1))
    s2_le = lambda a, b: a[0] <= b[0] and a[1] <= b[1]
    s2_idx = {st: i for i, st in enumerate(s2)}
    s3 = tuple((a, b, c) for a in d0 for b in d0 for c in d0)
    s3_le = lambda x, y: x[0] <= y[0] and x[1] <= y[1] and x[2] <= y[2]
    s3_idx = {st: i for i, st in enumerate(s3)}

    mono_g2 = all_monotone_maps(s2, d0, s2_le, d0_le)
    mono_g3 = all_monotone_maps(s3, d0, s3_le, d0_le)
    mono_g2_set = set(mono_g2)
    mono_g3_set = set(mono_g3)
    mono_f = all_monotone_maps(d0, d0, d0_le, d0_le)
    assert len(mono_g2) == 6 and len(mono_g3) == 20 and len(mono_f) == 3

    def cons_s3(dp, t2):
        return (dp, t2[0], t2[1])

    # Example B1: Phi(d) = const_d, Psi(g) = g(0^omega) [index (0, 0, 0)]
    phi_b1 = {0: tuple(0 for _ in s3), 1: tuple(1 for _ in s3)}
    assert all(phi_b1[d] in mono_g3_set for d in d0)
    psi_b1 = {g: g[s3_idx[(0, 0, 0)]] for g in mono_g3}
    for g1 in mono_g3:
        for g2 in mono_g3:
            if fn_le(g1, g2, d0_le):
                assert d0_le(psi_b1[g1], psi_b1[g2])
    assert all(psi_b1[phi_b1[d]] == d for d in d0)

    def phi0_b1(d):
        return tuple(psi_b1[tuple(phi_b1[d][s3_idx[t]] for t in s3)] for _dp in d0)

    def psi0_b1(f_tup):
        g = tuple(phi_b1[f_tup[t[0]]][s3_idx[(t[1], t[2], 0)]] for t in s3)
        assert g in mono_g3_set
        return psi_b1[g]

    assert all(psi0_b1(phi0_b1(d)) == d for d in d0)
    id_d = (0, 1)
    assert id_d in mono_f
    assert psi0_b1(id_d) == 0
    assert phi0_b1(psi0_b1(id_d))[1] == 0 and id_d[1] == 1

    # Example B2: Phi(0)(s) = s(1), Phi(1)(s) = 1, Psi(g) = g(1 :: 0^omega) [index (1, 0, 0)]
    phi_b2_s2 = {0: tuple(t[1] for t in s2), 1: tuple(1 for _ in s2)}
    phi_b2_s3 = {0: tuple(t[1] for t in s3), 1: tuple(1 for _ in s3)}
    assert all(phi_b2_s2[d] in mono_g2_set for d in d0)
    assert all(phi_b2_s3[d] in mono_g3_set for d in d0)
    assert fn_le(phi_b2_s3[0], phi_b2_s3[1], d0_le)
    psi_b2 = {g: g[s3_idx[(1, 0, 0)]] for g in mono_g3}
    for g1 in mono_g3:
        for g2 in mono_g3:
            if fn_le(g1, g2, d0_le):
                assert d0_le(psi_b2[g1], psi_b2[g2])
    assert all(psi_b2[phi_b2_s3[d]] == d for d in d0)

    def phi0_b2(d):
        out = []
        for dp in d0:
            # h(t) = Phi(d)(dp :: t); on t in s3, (dp :: t)[1] = t[0]
            h = tuple(phi_b2_s3[d][s3_idx[cons_s3(dp, (t[0], t[1]))]] for t in s3)
            assert h in mono_g3_set
            out.append(psi_b2[h])
        return tuple(out)

    def psi0_b2(f_tup):
        # g(t) = Phi(f(t[0]))((t[1], t[2])) — reads t[2] directly with ZERO truncation!
        g = tuple(phi_b2_s2[f_tup[t[0]]][s2_idx[(t[1], t[2])]] for t in s3)
        assert g in mono_g3_set
        return psi_b2[g]

    # Confirm g_id genuinely depends on t[2]
    g_id_b2 = tuple(phi_b2_s2[id_d[t[0]]][s2_idx[(t[1], t[2])]] for t in s3)
    assert g_id_b2[s3_idx[(0, 0, 0)]] == 0 and g_id_b2[s3_idx[(0, 0, 1)]] == 1

    # BOTH identities fail in Example B2!
    assert phi0_b2(0) == (1, 1)
    assert psi0_b2(phi0_b2(0)) == 1 and psi0_b2(phi0_b2(0)) != 0
    assert psi0_b2(id_d) == 1
    assert phi0_b2(psi0_b2(id_d))[0] == 1 and id_d[0] == 0

    print("SUITE2_ORIENT_B=PASS dedekind_M3=20 b2_uses_t2=OK psi_phi_check=OK phi_psi_check=FAIL both_fail=OK")


def suite3_neg_controls():
    # NC1: Evaluate all 5 clauses of Definition 3.1 item 4 (var, lam, app, mu, named)
    #      on D_0 = {0 < 1}, S_2 = D_0^2: show {const_0} fails closure on [[mu a. x]]
    #      at rho(x)=1, whereas the full monotone space M(2)=6 satisfies all 5 clauses.
    d0 = (0, 1)
    d0_le = lambda a, b: a <= b
    s2 = ((0, 0), (0, 1), (1, 0), (1, 1))
    s2_le = lambda a, b: a[0] <= b[0] and a[1] <= b[1]
    s2_idx = {st: i for i, st in enumerate(s2)}
    mono_s2_d0 = set(all_monotone_maps(s2, d0, s2_le, d0_le))
    assert len(mono_s2_d0) == 6

    phi_c = {0: (0, 0, 0, 0), 1: (1, 1, 1, 1)}
    psi_c = lambda g: g[0]  # valid monotone map into D_0

    def check_term(term, rho, cont_rho, allowed_set, phi_map):
        tag = term[0]
        if tag == "var":
            return rho[term[1]]
        if tag == "lam":
            x, body = term[1], term[2]
            g = tuple(
                phi_map[check_term(body, dict(rho, **{x: s[0]}), cont_rho, allowed_set, phi_map)][s2_idx[(s[1], 0)]]
                for s in s2
            )
            assert g in allowed_set, ("lam arg not in [S->D]", term, g)
            return psi_c(g)
        if tag == "app":
            m, n = term[1], term[2]
            vm = check_term(m, rho, cont_rho, allowed_set, phi_map)
            vn = check_term(n, rho, cont_rho, allowed_set, phi_map)
            g = tuple(phi_map[vm][s2_idx[(vn, s[0])]] for s in s2)
            assert g in allowed_set, ("app arg not in [S->D]", term, g)
            return psi_c(g)
        if tag == "mu":
            alpha, cmd = term[1], term[2]
            g = tuple(check_term(cmd, rho, dict(cont_rho, **{alpha: s}), allowed_set, phi_map) for s in s2)
            assert g in allowed_set, ("mu arg not in [S->D]", term, g)
            return psi_c(g)
        if tag == "named":
            alpha, body = term[1], term[2]
            vb = check_term(body, rho, cont_rho, allowed_set, phi_map)
            return phi_map[vb][s2_idx[cont_rho[alpha]]]
        raise AssertionError(tag)

    # Full monotone space passes ALL 5 term clauses across all env assignments
    terms = (
        ("var", "x"),
        ("lam", "x", ("var", "x")),
        ("app", ("lam", "x", ("var", "x")), ("var", "y")),
        ("mu", "a", ("named", "a", ("var", "x"))),
        ("lam", "x", ("lam", "y", ("app", ("var", "x"), ("var", "y")))),
    )
    for term in terms:
        for rx in d0:
            for ry in d0:
                for sa in s2:
                    check_term(term, {"x": rx, "y": ry}, {"a": sa}, mono_s2_d0, phi_c)

    # {const_0} with valid phi_small: (mu a. [a] x) succeeds, while unguarded
    # Saurin (mu a. x) at rho(x) = 1 genuinely fails by passing const_1 not in {const_0}.
    small_set = {(0, 0, 0, 0)}
    phi_small = {0: (0, 0, 0, 0), 1: (0, 0, 0, 0)}
    assert all(phi_small[d] in small_set for d in d0)
    assert check_term(("mu", "a", ("named", "a", ("var", "x"))), {"x": 1}, {}, small_set, phi_small) == 0
    failed_mu = False
    try:
        check_term(("mu", "a", ("var", "x")), {"x": 1}, {}, small_set, phi_small)
    except AssertionError:
        failed_mu = True
    assert failed_mu

    # NC2: Non-monotone candidate g(s0, s1) = 1 - s0 rejected by CPO monotonicity
    bad_g = tuple(1 - s[0] for s in s2)
    assert bad_g[0] > bad_g[2]

    # NC3: Non-retraction Phi(d)=const_0, Psi(g)=g(0,0) fails Psi o Phi = id_D at d=1
    phi_nr = {0: (0, 0, 0, 0), 1: (0, 0, 0, 0)}
    psi_nr = lambda g: g[0]
    assert psi_nr(phi_nr[0]) == 0 and psi_nr(phi_nr[1]) != 1

    print("SUITE3_NEG=PASS nc1_def31_5clauses=OK nc1_small_fails=OK nc2_nonmono=OK nc3_nonretract=OK")


def main():
    signal.signal(signal.SIGALRM, _timeout_handler)
    signal.alarm(30)
    node_count = ast_self_audit()
    suite1_orient_a()
    suite2_orient_b()
    suite3_neg_controls()
    signal.alarm(0)
    print("AST_AUDIT=PASS imports=ast,signal,sys nodes=%d div=0 pow=0 float=0 cli=0" % node_count)
    print("OVERALL=PASS")
    return 0


sys.exit(main())
