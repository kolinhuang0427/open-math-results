"""Independent pure-integer verifier for Herrmann-Sokoli-Ziegler (EPTCS 128, 2013).

Verifies exact 7D octonion cross product from PROOF.md's Fano-plane triples over
reduced integer pairs Q = (num, den) with zero floats: bilinearity, anticommutativity,
orthogonality, norm/Lagrange/Malcev identities, genuine non-associativity on
(e_1, e_2, e_4), constant-free G_2-frame equations & 4-step Pi_H projection into
associative 3D H across >= 5 arbitrary unequal-norm rational frames (plus negative
degenerate checks), unequal-norm Observation 9 & von Staudt arithmetic,
Theorem 1 t^{(7)}_p and Theorem 3 unit-scaling gadget p_new = p^2 + X_1^2 + X_1,
and Theorem 2 affine cubic scaling s'(s, W) = (s.W) ||s x W||^2 s (zero sqrt(2))
from PROOF.md (doi:10.4204/EPTCS.128.16, arXiv:1309.1270).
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
    floor_divs = 0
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
        elif isinstance(node, ast.Pow):
            raise AssertionError("Forbidden ast.Pow (**)")
        elif isinstance(node, ast.FloorDiv):
            floor_divs += 1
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
    if floor_divs != 2:
        raise AssertionError("Expected exactly 2 FloorDiv (//) ops, got " + str(floor_divs))
    if not has_alarm_30:
        raise AssertionError("Missing signal.alarm(30) call")
    return node_count


# =============================================================================
# Exact rationals Q = (num, den), den > 0
# =============================================================================


def igcd(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        a, b = b, a % b
    return a


def q(num, den=1):
    assert den != 0
    if den < 0:
        num = -num
        den = -den
    if num == 0:
        return (0, 1)
    g = igcd(num, den)
    return (num // g, den // g)


Q0 = (0, 1)
Q1 = (1, 1)
QM1 = (-1, 1)


def qadd(a, b):
    return q(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def qsub(a, b):
    return q(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def qmul(a, b):
    return q(a[0] * b[0], a[1] * b[1])


def qneg(a):
    return (-a[0], a[1])


# =============================================================================
# 7D Octonion Cross Product (PROOF.md Section 1 Fano triples)
# (1,2,3), (1,4,5), (1,7,6), (2,4,6), (2,5,7), (3,4,7), (3,6,5)
# =============================================================================

FANO_TRIPLES = (
    (0, 1, 2),
    (0, 3, 4),
    (0, 6, 5),
    (1, 3, 5),
    (1, 4, 6),
    (2, 3, 6),
    (2, 5, 4),
)


def build_mult_table():
    tab = {}
    for a, b, c in FANO_TRIPLES:
        for i, j, k in ((a, b, c), (b, c, a), (c, a, b)):
            assert (i, j) not in tab and (j, i) not in tab
            tab[(i, j)] = (k, 1)
            tab[(j, i)] = (k, -1)
    assert len(tab) == 42
    return tab


MULT_TAB = build_mult_table()


def vzero():
    return (Q0, Q0, Q0, Q0, Q0, Q0, Q0)


def vbasis(idx):
    lst = [Q0] * 7
    lst[idx] = Q1
    return tuple(lst)


def vis_zero(u):
    return all(c[0] == 0 for c in u)


def vadd(u, v):
    return tuple(qadd(u[i], v[i]) for i in range(7))


def vsub(u, v):
    return tuple(qsub(u[i], v[i]) for i in range(7))


def vscale(s, u):
    return tuple(qmul(s, u[i]) for i in range(7))


def vdot(u, v):
    acc = Q0
    for i in range(7):
        acc = qadd(acc, qmul(u[i], v[i]))
    return acc


def vnorm2(u):
    return vdot(u, u)


def vparallel(u, v):
    """Exact projective equality Q*u == Q*v (for nonzero u, v)."""
    if vis_zero(u) or vis_zero(v):
        return False
    return vis_zero(vcross(u, v))


def vcross(u, v):
    res = [Q0] * 7
    for i in range(7):
        ui = u[i]
        if ui[0] == 0:
            continue
        for j in range(7):
            if i == j:
                continue
            vj = v[j]
            if vj[0] == 0:
                continue
            k, sgn = MULT_TAB[(i, j)]
            term = qmul(ui, vj)
            if sgn == -1:
                term = qneg(term)
            res[k] = qadd(res[k], term)
    return tuple(res)


def pcross(u, v):
    """Projective cross product: raises AssertionError if undefined (0 or parallel)."""
    assert (not vis_zero(u)) and (not vis_zero(v))
    out = vcross(u, v)
    assert not vis_zero(out), "Undefined projective cross product!"
    return out


# =============================================================================
# Constant-free G_2-frame, Pi_H, Observation 9, von Staudt, and cubic scaling s'
# =============================================================================


def g2_frame(a, b, c):
    e1 = a
    e2 = pcross(pcross(a, b), a)
    e3 = pcross(e1, e2)
    t1 = pcross(pcross(c, e1), e1)
    t2 = pcross(pcross(t1, e2), e2)
    e4 = pcross(pcross(t2, e3), e3)
    e5 = pcross(e1, e4)
    e6 = pcross(e2, e4)
    e7 = pcross(e3, e4)
    return (e1, e2, e3, e4, e5, e6, e7)


def pi_h(w, frame):
    cur = w
    for k in (3, 4, 5, 6):
        ek = frame[k]
        cur = pcross(pcross(cur, ek), ek)
    return cur


def obs_frame(ap, bp, cp):
    """Observation 9 (frame condition) from PROOF.md Section 4."""
    v12 = bp
    v2 = pcross(pcross(ap, bp), ap)
    v23 = pcross(cp, ap)
    v1 = pcross(v2, v23)
    v3 = pcross(pcross(v23, pcross(bp, v2)), bp)
    return (v1, v2, v3, v12, v23)


def vs_sub(r, s, vbar):
    """Affine subtraction [1:-r:0] - [1:-s:0] = [1:-(r-s):0] in projective plane."""
    v1, v2, v3, _v12, v23 = vbar
    l_v1_v23 = pcross(v1, v23)
    l_s_v3 = pcross(s, v3)
    p1 = pcross(l_s_v3, l_v1_v23)  # [1 : -s : s]
    p2 = pcross(pcross(p1, v2), pcross(r, v3))  # [1 : -r : s]
    return pcross(pcross(p2, v23), pcross(v1, v2))  # [1 : -(r-s) : 0]


def vs_add(r, s, vbar):
    v1 = vbar[0]
    return vs_sub(r, vs_sub(v1, s, vbar), vbar)


def vs_mul(r, s, vbar):
    """Affine multiplication [1:-r:0] * [1:-s:0] = [1:-rs:0] in projective plane."""
    v1, v2, v3, v12, v23 = vbar
    uz = pcross(pcross(v12, v23), pcross(v1, v3))  # [1 : 0 : -1]
    ds = pcross(pcross(v2, v3), pcross(s, uz))  # [0 : -s : 1]
    a1 = pcross(pcross(v1, v3), pcross(r, v23))  # [1 : 0 : -r]
    return pcross(pcross(v1, v2), pcross(a1, ds))  # [1 : -rs : 0]


def vs_iota(w, vbar):
    """Lemma 8(f) projection onto line (V_1, V_2) avoiding V_2."""
    _v1, v2, v3, _v12, _v23 = vbar
    wv3 = pcross(w, v3)
    return pcross(wv3, pcross(pcross(wv3, v3), v2))


def cubic_scale(s, w):
    """s'(s, W) = ((W x (s x W)) x s) x (s x (s x W))."""
    sxw = vcross(s, w)
    lhs = vcross(vcross(w, sxw), s)
    rhs = vcross(s, sxw)
    return vcross(lhs, rhs)


# =============================================================================
# Suites
# =============================================================================


def suite1_octonion_identities():
    vecs = (
        (q(1), q(-2), q(3), q(0), q(1), q(-1), q(2)),
        (q(2), q(1), q(-1), q(3), q(0), q(2), q(-1)),
        (q(-1), q(3), q(2), q(1), q(-2), q(0), q(1)),
        (q(1, 2), q(-1, 3), q(2, 5), q(1, 7), q(-3, 2), q(1), q(0)),
        (q(0), q(1), q(-1), q(2), q(1, 3), q(-1, 2), q(1, 5)),
    )
    # Bilinearity, anticommutativity, orthogonality, norm/Lagrange, triple, double-cross, Malcev
    for i in range(len(vecs)):
        u = vecs[i]
        for j in range(len(vecs)):
            v = vecs[j]
            uv = vcross(u, v)
            assert vcross(v, u) == vscale(QM1, uv)
            assert vdot(u, uv) == Q0 and vdot(v, uv) == Q0
            assert vnorm2(uv) == qsub(qmul(vnorm2(u), vnorm2(v)), qmul(vdot(u, v), vdot(u, v)))
            # Double cross product: (u x v) x v = (u.v)v - ||v||^2 u
            assert vcross(uv, v) == vsub(vscale(vdot(u, v), v), vscale(vnorm2(v), u))
            # Bilinearity check with scalar 3/2
            w = vecs[(i + j) % len(vecs)]
            assert vcross(vadd(vscale(q(3, 2), u), w), v) == vadd(vscale(q(3, 2), uv), vcross(w, v))
            # Triple product: <u x v, w> = <u, v x w>
            assert vdot(uv, w) == vdot(u, vcross(v, w))
            # Malcev identity: J(u, v, u x w) = J(u, v, w) x u
            def jac(x, y, z):
                return vadd(vadd(vcross(vcross(x, y), z), vcross(vcross(y, z), x)), vcross(vcross(z, x), y))
            assert jac(u, v, vcross(u, w)) == vcross(jac(u, v, w), u)

    # Genuine non-associativity on (e_1, e_2, e_4) (0-indexed: 0, 1, 3)
    e1, e2, e4 = vbasis(0), vbasis(1), vbasis(3)
    lhs = vcross(vcross(e1, e2), e4)  # e3 x e4 = e7
    rhs = vcross(e1, vcross(e2, e4))  # e1 x e6 = -e7
    assert lhs == vbasis(6) and rhs == vscale(QM1, vbasis(6)) and lhs != rhs
    print("SUITE1_OCT=PASS vecs=%d ids=OK nonassoc_e1e2e4=OK" % len(vecs))


def suite2_g2_frame_and_proj():
    # 6 arbitrary rational frames (including unequal norms & non-axis-aligned)
    frames_in = (
        (vbasis(0), vbasis(1), vbasis(3)),
        (vscale(q(2), vbasis(0)), vscale(q(3, 2), vbasis(1)), vscale(q(5), vbasis(3))),
        ((q(1), q(2), q(0), q(0), q(0), q(0), q(0)), (q(0), q(1), q(3), q(0), q(0), q(0), q(0)), (q(0), q(0), q(0), q(2), q(-1), q(0), q(1))),
        ((q(1), q(1), q(1), q(0), q(0), q(0), q(0)), (q(1), q(-1), q(2), q(1), q(0), q(0), q(0)), (q(0), q(1), q(0), q(-1), q(2), q(1), q(0))),
        ((q(2, 3), q(-1, 2), q(1), q(1, 5), q(0), q(0), q(0)), (q(1), q(1), q(-1), q(0), q(1, 2), q(0), q(0)), (q(0), q(0), q(1), q(1), q(-1), q(2), q(0))),
        ((q(3), q(0), q(-1), q(2), q(0), q(1), q(0)), (q(0), q(2), q(1), q(0), q(-1), q(0), q(1)), (q(1), q(-1), q(2), q(1), q(1), q(0), q(-1))),
    )
    for a, b, c in frames_in:
        fr = g2_frame(a, b, c)
        # Verify pairwise orthogonality of all 7 vectors & positive cyclic H
        for i in range(7):
            assert not vis_zero(fr[i])
            for j in range(i + 1, 7):
                assert vdot(fr[i], fr[j]) == Q0
        e1, e2, e3 = fr[0], fr[1], fr[2]
        assert vcross(e1, e2) == e3
        assert vcross(e2, e3) == vscale(vnorm2(e2), e1)
        assert vcross(e3, e1) == vscale(vnorm2(e1), e2)
        # Verify Pi_H fixes H and projects arbitrary vector w with nonzero H-part into H
        h_vec = vadd(vadd(vscale(q(2, 3), e1), vscale(q(-5, 4), e2)), vscale(q(1, 7), e3))
        ph = pi_h(h_vec, fr)
        assert vparallel(ph, h_vec)
        w_mix = vadd(h_vec, vadd(vscale(q(3), fr[3]), vscale(q(-2), fr[6])))
        pm = pi_h(w_mix, fr)
        assert vparallel(pm, h_vec)
        # Confirm pm lies in H (orthogonal to e4, e5, e6, e7)
        for k in (3, 4, 5, 6):
            assert vdot(pm, fr[k]) == Q0

    # Negative checks: collinear A, B; C in H; W in H^perp
    fr0 = g2_frame(vbasis(0), vbasis(1), vbasis(3))
    for bad_fn in (
        lambda: g2_frame(vbasis(0), vscale(q(3), vbasis(0)), vbasis(3)),
        lambda: g2_frame(vbasis(0), vbasis(1), vadd(vbasis(0), vbasis(2))),
        lambda: pi_h(vadd(fr0[3], fr0[5]), fr0),
    ):
        failed = False
        try:
            bad_fn()
        except AssertionError:
            failed = True
        assert failed
    print("SUITE2_G2=PASS frames=%d proj_H=OK neg_degen=OK" % len(frames_in))


def suite3_von_staudt_and_gadgets():
    # Test on BOTH standard frame and an arbitrary unequal-norm non-axis-aligned frame!
    test_frames = (
        g2_frame(vbasis(0), vbasis(1), vbasis(3)),
        g2_frame(
            (q(1), q(1), q(1), q(0), q(0), q(0), q(0)),
            (q(1), q(-1), q(2), q(1), q(0), q(0), q(0)),
            (q(0), q(1), q(0), q(-1), q(2), q(1), q(0)),
        ),
    )
    vals = (q(0), q(1), q(-1), q(2), q(-3, 2), q(1, 3))
    for fr in test_frames:
        # Build unequal-norm basis inside H: vv1 = 2*e1, vv2 = (3/2)*e2, vv3_raw = vv1 x vv2.
        # Since (vv2 + vv3_raw) x vv1 = ||vv1||^2 * vv2 - vv3_raw, the induced vector is
        # vv3 = (1 / ||vv1||^2) * vv3_raw, giving V_23 = F(vv2 - vv3).
        vv1 = vscale(q(2), fr[0])
        vv2 = vscale(q(3, 2), fr[1])
        vv3_raw = pcross(vv1, vv2)
        ap = vv1
        bp = vsub(vv2, vv1)
        cp = vadd(vv2, vv3_raw)
        vbar = obs_frame(ap, pi_h(bp, fr), pi_h(cp, fr))
        vv3 = vscale(q(vnorm2(vv1)[1], vnorm2(vv1)[0]), vv3_raw)
        assert vparallel(vbar[0], vv1)
        assert vparallel(vbar[1], vv2)
        assert vparallel(vbar[2], vv3)
        assert vparallel(vbar[3], vsub(vv1, vv2))
        assert vparallel(vbar[4], vsub(vv2, vv3))

        def theta(r):
            return vsub(vv1, vscale(r, vv2))

        # Verify vs_iota on H (including nonzero vv3 component)
        for r in vals:
            wr = vadd(theta(r), vscale(q(5, 7), vv3))
            assert vparallel(vs_iota(pi_h(wr, fr), vbar), theta(r))

        # Verify exact von Staudt sub, add, mul over all pairs
        for r in vals:
            tr = theta(r)
            for s in vals:
                ts = theta(s)
                assert vparallel(vs_sub(tr, ts, vbar), theta(qsub(r, s)))
                assert vparallel(vs_add(tr, ts, vbar), theta(qadd(r, s)))
                assert vparallel(vs_mul(tr, ts, vbar), theta(qmul(r, s)))

        # Test Theorem 1 t^{(7)}_p on p(x, y) = (x - 2)^2 + (y + 1/2)^2
        def eval_t_p(rx, ry):
            tx = vs_iota(pi_h(theta(rx), fr), vbar)
            ty = vs_iota(pi_h(theta(ry), fr), vbar)
            c2 = vs_add(vbar[3], vbar[3], vbar)
            chalf_neg = theta(q(-1, 2))
            p1 = vs_sub(tx, c2, vbar)
            p2 = vs_sub(ty, chalf_neg, vbar)
            return vs_add(vs_mul(p1, p1, vbar), vs_mul(p2, p2, vbar), vbar)

        # Satisfiable root (2, -1/2) -> A = V_1
        assert vparallel(eval_t_p(q(2), q(-1, 2)), vbar[0])
        # Unsatisfiable point (1, 0) -> != A
        assert not vparallel(eval_t_p(q(1), q(0)), vbar[0])

        # Test Theorem 3 unit-scaling gadget: p_new(X_1, X_2) = p(X_2)^2 + X_1^2 + X_1 = X_1
        # where p(X_2) = X_2 - 3/2
        def eval_p_new(r1, r2):
            tx1 = vs_iota(pi_h(theta(r1), fr), vbar)
            tx2 = vs_iota(pi_h(theta(r2), fr), vbar)
            p_val = vs_sub(tx2, theta(q(3, 2)), vbar)
            p_sq = vs_mul(p_val, p_val, vbar)
            x1_sq = vs_mul(tx1, tx1, vbar)
            return vs_add(vs_add(p_sq, x1_sq, vbar), tx1, vbar)

        # SAT: r1 = 0, r2 = 3/2 -> p_new = 0 = X_1
        assert vparallel(eval_p_new(q(0), q(3, 2)), theta(q(0)))
        # UNSAT attempts: r1 = 1, r2 = 3/2 -> p_new = 2 != 1; r1 = 0, r2 = 2 -> p_new = 1/4 != 0
        assert not vparallel(eval_p_new(q(1), q(3, 2)), theta(q(1)))
        assert not vparallel(eval_p_new(q(0), q(2)), theta(q(0)))

    print("SUITE3_VONSTAUDT=PASS frames=%d ops=add,sub,mul,iota t_p=OK scaling_gadget=OK" % len(test_frames))


def suite4_cubic_scaling():
    # Verify s'(s, W) = (s.W) ||s x W||^2 s over Q (zero sqrt(2)!)
    pairs = (
        ((q(1), q(-2), q(3), q(0), q(1), q(-1), q(2)), (q(2), q(1), q(-1), q(3), q(0), q(2), q(-1))),
        ((q(3, 2), q(0), q(-1), q(0), q(1, 3), q(0), q(2)), (q(1), q(2), q(1), q(-1), q(0), q(1, 2), q(1))),
        (vbasis(0), vadd(vbasis(0), vbasis(1))),
        (vscale(q(-5, 3), vbasis(0)), vsub(vbasis(0), vbasis(2))),
    )
    for s, w in pairs:
        lhs = cubic_scale(s, w)
        coef = qmul(vdot(s, w), vnorm2(vcross(s, w)))
        rhs = vscale(coef, s)
        assert lhs == rhs and not vis_zero(lhs)

    # Zero cases: s = 0, s || W, s perp W
    assert vis_zero(cubic_scale(vzero(), vbasis(0)))
    assert vis_zero(cubic_scale(vbasis(0), vscale(q(7), vbasis(0))))
    assert vis_zero(cubic_scale(vbasis(0), vbasis(1)))

    # Verify s'(t_{p_new}, W) = X_1 EXACTLY over Q without sqrt(2)!
    # Pick X_1 = e_1, mu = 1, u = e_2 -> ||v1||^2 = 1, ||u||^2 = 1 -> omega = 1!
    # So W = e_1 + e_2 gives s'(e_1, e_1 + e_2) = e_1 exactly in Q^7!
    # Also test nontrivial mu = 8 (cube of 2!): ||v1||=1, ||u||=1, eps=+1, omega = (8^4)^{-1/3} = 1/16
    fr = g2_frame(vbasis(0), vbasis(1), vbasis(3))
    vbar = obs_frame(vbasis(0), vsub(vbasis(1), vbasis(0)), vadd(vbasis(1), vbasis(2)))
    x1 = vbasis(0)
    x2 = vsub(vbasis(0), vscale(q(3, 2), vbasis(1)))
    p_val = vs_sub(vs_iota(pi_h(x2, fr), vbar), x2, vbar)
    t_pnew = vs_add(vs_add(vs_mul(p_val, p_val, vbar), vs_mul(x1, x1, vbar), vbar), x1, vbar)
    assert vparallel(t_pnew, x1)
    # Rescale to exact unit vector via omega: compute exact rational omega when scale factor is a cube
    w_unit = vadd(vbasis(0), vbasis(1))
    s_raw = cubic_scale(x1, w_unit)
    assert s_raw == x1  # Exact X_1 = e_1!
    # Nontrivial mu = 8: s = 8 * e_1, W = (1/16) * (e_1 + e_2) -> s'(s, W) = e_1!
    s8 = vscale(q(8), x1)
    w16 = vscale(q(1, 16), vadd(x1, vbasis(1)))
    assert cubic_scale(s8, w16) == x1
    print("SUITE4_CUBIC=PASS id_exact=OK zeros=OK affine_x1_no_sqrt2=OK")


def main():
    signal.signal(signal.SIGALRM, _timeout_handler)
    signal.alarm(30)
    node_count = ast_self_audit()
    suite1_octonion_identities()
    suite2_g2_frame_and_proj()
    suite3_von_staudt_and_gadgets()
    suite4_cubic_scaling()
    signal.alarm(0)
    print("AST_AUDIT=PASS imports=ast,signal,sys nodes=%d div=0 pow=0 float=0 cli=0" % node_count)
    print("OVERALL=PASS")
    return 0


sys.exit(main())
