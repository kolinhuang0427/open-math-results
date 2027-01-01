r"""Independent pure-integer, zero-float, AST-self-audited verifier for
diaconescu-metcalfe-schnueriger-lmcs2018-real-valued-modal
(Diaconescu, Metcalfe, and Schnueriger, LMCS 14(1:10), 2018).

Imports strictly: ast, signal, sys (zero ImportFrom).
Arithmetic strictly: integer +, -, * (zero float, complex, /, //, %, **,
bitwise ops, AugAssign, pow, divmod, round, eval, exec, compile, __import__,
input, sys.argv).

Suites:
  0. AST_SELF_AUDIT     - enforces strict purity and single self-open.
  1. SUITE1_MK_ALGEBRA  - tests Lem. 1(1)-(2) (torsion-freeness, lattice
                          scaling, divisible hull G_Q), (V1)-(V5) & HA/K/D_n/
                          meet-Box soundness on Q^d, plus negative controls.
  2. SUITE2_NONARCH_HB  - exact Fourier-Motzkin elimination over Q and
                          non-Archimedean Q x_lex Q; verifies Lem. 2 ((*)_S
                          base, disjoint-pair step, all 6 (mu, mu') cases,
                          exact l-group hom psi >= rho with psi(z) = rho(z)),
                          plus negative controls dropping (P3), (P4), (P5).
  3. SUITE3_KRIPKE_DOAG - exact K(A) evaluator (incl. dead-end Box = 0),
                          validity of C on finite frames, Step 2/3 tree
                          unraveling and DOAG sentence Sigma satisfaction
                          over Q x_lex Q transferred to Q subset R in [-r, r].
  4. SUITE4_NEG_MODALS  - refutes invalid candidates (Box(p v q)->Box p v Box q,
                          T, 4, contraction, Box(p)->Box(p^q), 0->Box p) and
                          verifies D (Box p -> Diamond p) on dead-end & serial.
"""

import ast
import signal
import sys


def _timeout_handler(_signum, _frame):
    raise TimeoutError("verify.py exceeded 30s timeout")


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
            if not isinstance(node.op, (ast.Not, ast.USub)):
                raise AssertionError("forbidden UnaryOp: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            raise AssertionError("AugAssign forbidden")
        elif isinstance(node, ast.Attribute):
            if node.attr == "argv":
                raise AssertionError("sys.argv forbidden")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                if node.func.id in (
                    "eval", "exec", "__import__", "compile",
                    "float", "complex", "pow", "divmod", "round", "input",
                ):
                    raise AssertionError("forbidden call: " + node.func.id)
                if node.func.id == "open":
                    open_calls = open_calls + 1
    imports = sorted(set(imports))
    assert imports == ["ast", "signal", "sys"], imports
    assert open_calls == 1, open_calls
    nodes = sum(1 for _ in ast.walk(tree))
    return nodes


# ==============================================================================
# Exact integer divmod, GCD, Q = (num, den), and Q x_lex Q (strictly +, -, *)
# ==============================================================================

def int_divmod_pos(a, b):
    assert a >= 0 and b > 0
    if a < b:
        return 0, a
    # Build powers of 2 * b strictly by addition
    pows = []
    cur_q = 1
    cur_b = b
    while cur_b <= a:
        pows.append((cur_q, cur_b))
        cur_q = cur_q + cur_q
        cur_b = cur_b + cur_b
    q = 0
    r = a
    idx = len(pows) - 1
    while idx >= 0:
        pq, pb = pows[idx]
        if r >= pb:
            r = r - pb
            q = q + pq
        idx = idx - 1
    return q, r


def int_gcd(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        _, r = int_divmod_pos(a, b)
        a = b
        b = r
    return a


def int_div_exact(a, b):
    assert b > 0
    neg = False
    if a < 0:
        neg = True
        a = -a
    q, r = int_divmod_pos(a, b)
    assert r == 0, (a, b, r)
    if neg:
        return -q
    return q


def q_mk(n, d=1):
    assert d != 0
    if d < 0:
        n = -n
        d = -d
    if n == 0:
        return (0, 1)
    g = int_gcd(n, d)
    if g > 1:
        n = int_div_exact(n, g)
        d = int_div_exact(d, g)
    return (n, d)


Q0 = (0, 1)
Q1 = (1, 1)


def q_add(a, b):
    return q_mk(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def q_neg(a):
    return (-a[0], a[1])


def q_sub(a, b):
    return q_mk(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def q_mul(a, b):
    return q_mk(a[0] * b[0], a[1] * b[1])


def q_div(a, b):
    assert b[0] != 0
    return q_mk(a[0] * b[1], a[1] * b[0])


def q_cmp(a, b):
    lhs = a[0] * b[1]
    rhs = b[0] * a[1]
    if lhs < rhs:
        return -1
    if lhs > rhs:
        return 1
    return 0


def q_min(a, b):
    if q_cmp(a, b) <= 0:
        return a
    return b


def q_max(a, b):
    if q_cmp(a, b) >= 0:
        return a
    return b


def q_abs(a):
    if a[0] < 0:
        return (-a[0], a[1])
    return a


# Non-Archimedean divisible TOAG: H = Q x_lex Q represented as (q1, q2)
H0 = (Q0, Q0)


def h_add(x, y):
    return (q_add(x[0], y[0]), q_add(x[1], y[1]))


def h_neg(x):
    return (q_neg(x[0]), q_neg(x[1]))


def h_sub(x, y):
    return (q_sub(x[0], y[0]), q_sub(x[1], y[1]))


def h_scale(c, x):
    return (q_mul(c, x[0]), q_mul(c, x[1]))


def h_cmp(x, y):
    c0 = q_cmp(x[0], y[0])
    if c0 != 0:
        return c0
    return q_cmp(x[1], y[1])


def h_min(x, y):
    if h_cmp(x, y) <= 0:
        return x
    return y


def h_max(x, y):
    if h_cmp(x, y) >= 0:
        return x
    return y


# Vector helpers over Q^d
def v_zero(d):
    return tuple(Q0 for _ in range(d))


def v_add(u, v):
    return tuple(q_add(a, b) for a, b in zip(u, v))


def v_neg(u):
    return tuple(q_neg(a) for a in u)


def v_sub(u, v):
    return tuple(q_sub(a, b) for a, b in zip(u, v))


def v_scale(c, u):
    return tuple(q_mul(c, a) for a in u)


def v_meet(u, v):
    return tuple(q_min(a, b) for a, b in zip(u, v))


def v_join(u, v):
    return tuple(q_max(a, b) for a, b in zip(u, v))


def v_le(u, v):
    for a, b in zip(u, v):
        if q_cmp(a, b) > 0:
            return False
    return True


def v_nonneg(u):
    return v_le(v_zero(len(u)), u)


# ==============================================================================
# Suite 1: Lemma 1(1)-(2), (V1)-(V5), HA/K/D_n/meet-Box, negative controls
# ==============================================================================

def make_crisp_box(succ_lists):
    def box(x):
        out = []
        for rs in succ_lists:
            if len(rs) == 0:
                out.append(Q0)
            else:
                cur = x[rs[0]]
                for j in rs[1:]:
                    cur = q_min(cur, x[j])
                out.append(cur)
        return tuple(out)
    return box


def suite1_mk_algebra():
    # 1. Lemma 1(1) on Q^3 and Z^2
    samples = [
        (q_mk(0), q_mk(0), q_mk(0)),
        (q_mk(1), q_mk(-1), q_mk(2)),
        (q_mk(-3, 2), q_mk(5, 3), q_mk(0)),
        (q_mk(2), q_mk(0), q_mk(-1, 2)),
        (q_mk(0), q_mk(3), q_mk(1)),
        (q_mk(-2), q_mk(-3), q_mk(4)),
    ]
    ns = (1, 2, 3, 5)
    for x in samples:
        xp = v_join(x, v_zero(3))
        xm = v_join(v_neg(x), v_zero(3))
        assert v_sub(xp, xm) == x
        assert v_meet(xp, xm) == v_zero(3)
        for n in ns:
            qn = q_mk(n)
            nx = v_scale(qn, x)
            if v_nonneg(nx):
                assert v_nonneg(x)
            for y in samples:
                assert v_scale(qn, v_meet(x, y)) == v_meet(nx, v_scale(qn, y))
                assert v_add(v_join(x, y), v_meet(x, y)) == v_add(x, y)
    # Disjoint positive scaling corollary: u ^ v = 0 => (nu u) ^ (nu' v) = 0
    disj_pairs = [
        ((q_mk(1), q_mk(0), q_mk(0)), (q_mk(0), q_mk(2), q_mk(0))),
        ((q_mk(3), q_mk(0), q_mk(1)), (q_mk(0), q_mk(5), q_mk(0))),
    ]
    for u, v in disj_pairs:
        assert v_meet(u, v) == v_zero(3)
        for nu in (q_mk(0), q_mk(1, 3), q_mk(7, 2)):
            for nup in (q_mk(0), q_mk(5, 4), q_mk(2)):
                assert v_meet(v_scale(nu, u), v_scale(nup, v)) == v_zero(3)

    # 2. Lemma 1(2) divisible hull G_Q of Z^3 with non-trivial Box
    #    Frame on 3 worlds: 0->{1,2}, 1->{2}, 2->{} (dead-end!)
    box_f = make_crisp_box(((1, 2), (2,), ()))
    z0 = v_zero(3)
    assert box_f(z0) == z0  # (V1)
    q_scalars = (q_mk(0), q_mk(1, 2), q_mk(2), q_mk(3, 2))
    checks_v = 0
    for x in samples:
        # (V2): 0 <= Box(x v 0)
        assert v_nonneg(box_f(v_join(x, z0)))
        # (V4) & Q>=0 homogeneity
        for q in q_scalars:
            assert box_f(v_scale(q, x)) == v_scale(q, box_f(x))
            checks_v = checks_v + 1
        for y in samples:
            # (V3): Box x + Box y <= Box(x + y)
            assert v_le(v_add(box_f(x), box_f(y)), box_f(v_add(x, y)))
            # (V5): Box(x ^ y) = Box x ^ Box y
            assert box_f(v_meet(x, y)) == v_meet(box_f(x), box_f(y))
            # (K): Box(y - x) <= Box y - Box x
            assert v_le(box_f(v_sub(y, x)), v_sub(box_f(y), box_f(x)))
            checks_v = checks_v + 1

    # 3. Verify HA axioms + (K) + (D_n) + (meet-Box) directly in Q^3
    for x in samples:
        for y in samples:
            for z in samples:
                # (B), (C), (I), (A), (&1), (&2), (0_1), (0_2)
                assert v_nonneg(v_sub(v_sub(v_sub(z, x), v_sub(z, y)), v_sub(y, x)))
                assert v_nonneg(v_sub(v_sub(v_sub(z, x), y), v_sub(v_sub(z, y), x)))
                assert v_nonneg(v_sub(x, x))
                assert v_nonneg(v_sub(x, v_sub(y, v_sub(y, x))))
                assert v_nonneg(v_sub(v_sub(v_add(x, y), y), x))
                assert v_nonneg(v_sub(v_sub(z, v_add(x, y)), v_sub(v_sub(z, y), x)))
                assert v_nonneg(z0)
                assert v_nonneg(v_sub(v_sub(x, z0), x))
                # (meet 1-3), (join 1-3)
                assert v_nonneg(v_sub(x, v_meet(x, y)))
                assert v_nonneg(v_sub(y, v_meet(x, y)))
                assert v_nonneg(v_sub(v_sub(v_meet(y, z), x), v_meet(v_sub(y, x), v_sub(z, x))))
                assert v_nonneg(v_sub(v_join(x, y), x))
                assert v_nonneg(v_sub(v_join(x, y), y))
                assert v_nonneg(v_sub(v_sub(z, v_join(x, y)), v_meet(v_sub(z, x), v_sub(z, y))))
                # (K), (D_2), (D_3), (meet-Box)
                assert v_nonneg(v_sub(v_sub(box_f(y), box_f(x)), box_f(v_sub(y, x))))
                assert v_nonneg(v_sub(v_scale(q_mk(2), box_f(x)), box_f(v_scale(q_mk(2), x))))
                assert v_nonneg(v_sub(v_scale(q_mk(3), box_f(x)), box_f(v_scale(q_mk(3), x))))
                assert v_nonneg(v_sub(box_f(v_meet(x, y)), v_meet(box_f(x), box_f(y))))

    # 4. Negative controls on (V1)-(V5) and Lemma 1(1)
    # NC1: Box(n) = floor(n/2) on Z fails (V4) at x = 1, n = 2
    def box_half_floor(k):
        if k >= 0:
            q, _ = int_divmod_pos(k, 2)
            return q
        q, r = int_divmod_pos(-k, 2)
        if r == 0:
            return -q
        return -q - 1
    assert box_half_floor(2 * 1) == 1 and 2 * box_half_floor(1) == 0
    assert box_half_floor(2 * 1) > 2 * box_half_floor(1)

    # NC2: Box(x0, x1) = ((x0+x1)/2, (x0+x1)/2) satisfies (V1)-(V4) yet fails (V5)
    def box_avg(x):
        m = q_mul(q_mk(1, 2), q_add(x[0], x[1]))
        return (m, m)
    e1 = (Q1, Q0)
    e2 = (Q0, Q1)
    assert box_avg((Q0, Q0)) == (Q0, Q0)
    assert v_nonneg(box_avg(v_join((q_neg(Q1), Q0), (Q0, Q0))))
    assert box_avg(v_meet(e1, e2)) == (Q0, Q0)
    assert v_meet(box_avg(e1), box_avg(e2)) == (q_mk(1, 2), q_mk(1, 2))
    assert box_avg(v_meet(e1, e2)) != v_meet(box_avg(e1), box_avg(e2))

    # NC3: Box(x) = x - 1 fails (V1)
    assert q_sub(Q0, Q1) != Q0
    # NC4: Box(x) = -x fails (V2)
    assert q_cmp(q_neg(Q1), Q0) < 0
    # NC5: Box(x0, x1) = (max(x0, x1), max(x0, x1)) fails (V3) & (V5)
    def box_max(x):
        m = q_max(x[0], x[1])
        return (m, m)
    em1 = (Q1, q_neg(Q1))
    em2 = (q_neg(Q1), Q1)
    assert not v_le(v_add(box_max(em1), box_max(em2)), box_max(v_add(em1, em2)))
    assert box_max(v_meet(e1, e2)) != v_meet(box_max(e1), box_max(e2))
    # NC6: Z/2Z torsion fails 2*1 = 0 => 1 = 0
    _, rem_2 = int_divmod_pos(2, 2)
    assert rem_2 == 0 and 1 != 0

    return checks_v


# ==============================================================================
# Suite 2: Exact Fourier-Motzkin over Q x_lex Q + Lemma 2 ((*)_S & 6 cases)
# ==============================================================================

def fm_solve_h(dim, constraints):
    # Each constraint is (coeffs_tuple_of_Q, rhs_H) representing sum(c_r * y_r) >= rhs.
    # Returns solution tuple of length dim in H = Q x_lex Q, or None if infeasible.
    levels = []
    cur = list(constraints)
    for r in range(dim - 1, -1, -1):
        levels.append(cur)
        pos = []
        neg = []
        zero = []
        for coeffs, rhs in cur:
            c = coeffs[r]
            cmp_c = q_cmp(c, Q0)
            if cmp_c > 0:
                inv_c = q_div(Q1, c)
                pos.append((tuple(q_mul(inv_c, a) for a in coeffs[:r]), h_scale(inv_c, rhs)))
            elif cmp_c < 0:
                inv_nc = q_div(Q1, q_neg(c))
                neg.append((tuple(q_mul(inv_nc, a) for a in coeffs[:r]), h_scale(inv_nc, rhs)))
            else:
                zero.append((coeffs[:r], rhs))
        nxt = list(zero)
        for pc, pr in pos:
            for nc, nr in neg:
                comb_c = tuple(q_add(a, b) for a, b in zip(pc, nc))
                comb_r = h_add(pr, nr)
                # Deduplicate trivial 0 >= h rows
                all_z = True
                for cc in comb_c:
                    if cc[0] != 0:
                        all_z = False
                        break
                if all_z:
                    if h_cmp(comb_r, H0) > 0:
                        return None
                else:
                    nxt.append((comb_c, comb_r))
        # Check existing zero rows of dimension r
        new_cur = []
        for cc, cr in nxt:
            all_z = True
            for val in cc:
                if val[0] != 0:
                    all_z = False
                    break
            if all_z:
                if h_cmp(cr, H0) > 0:
                    return None
            else:
                new_cur.append((cc, cr))
        cur = new_cur

    for cc, cr in cur:
        if h_cmp(cr, H0) > 0:
            return None

    # Back-substitute y_0, y_1, ..., y_{dim-1}
    sol = [H0 for _ in range(dim)]
    for r in range(dim):
        rows = levels[dim - 1 - r]
        lows = []
        highs = []
        for coeffs, rhs in rows:
            c = coeffs[r]
            if c[0] == 0:
                continue
            rem = rhs
            for j in range(r):
                rem = h_sub(rem, h_scale(coeffs[j], sol[j]))
            if c[0] > 0:
                lows.append(h_scale(q_div(Q1, c), rem))
            else:
                highs.append(h_scale(q_div(Q1, c), rem))
        if len(lows) > 0:
            yr = lows[0]
            for lv in lows[1:]:
                yr = h_max(yr, lv)
        elif len(highs) > 0:
            yr = highs[0]
            for hv in highs[1:]:
                yr = h_min(yr, hv)
        else:
            yr = H0
        # Verify bounds hold
        for lv in lows:
            assert h_cmp(yr, lv) >= 0
        for hv in highs:
            assert h_cmp(yr, hv) <= 0
        sol[r] = yr

    # Verify original system
    for coeffs, rhs in constraints:
        lhs = H0
        for a, y in zip(coeffs, sol):
            lhs = h_add(lhs, h_scale(a, y))
        assert h_cmp(lhs, rhs) >= 0
    return tuple(sol)


def dot_h(psi, x):
    acc = H0
    for c, a in zip(psi, x):
        acc = h_add(acc, h_scale(a, c))
    return acc


def solve_dagger(dim, rho, F, z, S):
    # Solve: psi(x) >= rho(x) (x in F), psi(z) = rho(z), psi(s) = 0 (s in S)
    cons = []
    for x in F:
        cons.append((x, rho(x)))
    rz = rho(z)
    cons.append((z, rz))
    cons.append((v_neg(z), h_neg(rz)))
    for s in S:
        cons.append((s, H0))
        cons.append((v_neg(s), H0))
    return fm_solve_h(dim, cons)


def make_nonarch_rho(forms):
    # forms: non-empty tuple of Q-linear maps Q^d -> Q x_lex Q (each is tuple of d H-elements)
    def rho(x):
        cur = dot_h(forms[0], x)
        for f in forms[1:]:
            cur = h_min(cur, dot_h(f, x))
        return cur
    return rho


def check_p1_p5(rho, vectors):
    z = v_zero(len(vectors[0]))
    assert rho(z) == H0  # (P1)
    for x in vectors:
        if v_nonneg(x):
            assert h_cmp(rho(x), H0) >= 0  # (P2)
        for q in (q_mk(0), q_mk(1, 2), q_mk(3, 2)):
            assert rho(v_scale(q, x)) == h_scale(q, rho(x))  # (P4)
        for y in vectors:
            assert h_cmp(rho(v_add(x, y)), h_add(rho(x), rho(y))) >= 0  # (P3)
            assert rho(v_meet(x, y)) == h_min(rho(x), rho(y))  # (P5)


def suite2_nonarch_hb():
    # 1. FM smoke tests (feasible and infeasible over Q x_lex Q)
    f_sol = fm_solve_h(2, [
        ((Q1, Q0), (q_mk(1), q_mk(-1))),
        ((q_neg(Q1), Q0), (q_mk(-1), q_mk(-2))),
        ((Q0, Q1), (Q0, q_mk(3))),
    ])
    assert f_sol is not None
    assert fm_solve_h(1, [((Q1,), (Q0, q_mk(1))), ((q_neg(Q1),), (Q0, Q0))]) is None

    # 2. Non-Archimedean Lemma 2 tests: G = Q^3, H = Q x_lex Q
    #    Each l-group hom Q^3 -> H has the form c_i * x_i (c_i in H_+);
    #    a pointwise meet of such homs satisfies (P1)-(P5) identically on Q^3.
    form_a = ((q_mk(1), q_mk(0)), H0, H0)
    form_b = (H0, (q_mk(1), q_mk(-1)), H0)
    form_c = (H0, H0, (q_mk(1), q_mk(0)))
    rho_na = make_nonarch_rho((form_a, form_b, form_c))

    # Build a diverse finite vector pool including disjoint positive pairs
    vecs_check = []
    for a in (q_mk(0), q_mk(1), q_mk(-1)):
        for b in (q_mk(0), q_mk(1), q_mk(-1)):
            for c in (q_mk(0), q_mk(1), q_mk(-1)):
                vecs_check.append((a, b, c))
    check_p1_p5(rho_na, vecs_check)

    # Disjoint pairs (u, v) in G+ with u ^ v = 0
    disj = [
        ((q_mk(1), q_mk(0), q_mk(0)), (q_mk(0), q_mk(1), q_mk(0))),
        ((q_mk(1), q_mk(0), q_mk(0)), (q_mk(0), q_mk(0), q_mk(1))),
        ((q_mk(0), q_mk(1), q_mk(0)), (q_mk(0), q_mk(0), q_mk(1))),
    ]
    z_list = [
        (q_mk(1), q_mk(1), q_mk(-1)),
        (q_mk(1), q_mk(1), q_mk(1)),
        (q_mk(1), q_mk(2), q_mk(0)),
        (q_mk(-1), q_mk(1), q_mk(1)),
        (q_mk(0), q_mk(0), q_mk(1)),
    ]
    F_base = [
        (q_mk(1), q_mk(0), q_mk(0)),
        (q_mk(0), q_mk(1), q_mk(0)),
        (q_mk(0), q_mk(0), q_mk(1)),
        (q_mk(-1), q_mk(1), q_mk(0)),
        (q_mk(1), q_mk(-1), q_mk(1)),
        (q_mk(1), q_mk(1), q_mk(-1)),
    ]
    # Also test rho_na2 = min((1,0)*x0, (1,-1)*x1) (ignores x2)
    form_d = ((q_mk(1), q_mk(0)), H0, H0)
    form_e = (H0, (q_mk(1), q_mk(-1)), H0)
    rho_na2 = make_nonarch_rho((form_d, form_e))
    check_p1_p5(rho_na2, vecs_check)

    solved_count = 0
    for rho in (rho_na, rho_na2):
        for z in z_list:
            # Verify base S = () is feasible
            F_all = list(F_base) + [z]
            for u, v in disj:
                F_all.append(u)
                F_all.append(v)
            psi0 = solve_dagger(3, rho, F_all, z, [])
            assert psi0 is not None
            solved_count = solved_count + 1

            # Verify induction step: for every S subset built greedily, at least one of
            # S U {u_i}, S U {v_i} is feasible (and full choice yields l-group hom on F_all!)
            chosen = []
            for u, v in disj:
                pu = solve_dagger(3, rho, F_all, z, chosen + [u])
                pv = solve_dagger(3, rho, F_all, z, chosen + [v])
                assert (pu is not None) or (pv is not None), (z, chosen, u, v)
                if pu is not None:
                    chosen.append(u)
                else:
                    chosen.append(v)
            psi = solve_dagger(3, rho, F_all, z, chosen)
            assert psi is not None
            assert dot_h(psi, z) == rho(z)
            for x in F_all:
                assert h_cmp(dot_h(psi, x), rho(x)) >= 0
            for s in chosen:
                assert dot_h(psi, s) == H0
            # Verify l-group meet preservation on every disjoint pair
            for u, v in disj:
                lhs = dot_h(psi, v_meet(u, v))
                rhs = h_min(dot_h(psi, u), dot_h(psi, v))
                assert lhs == rhs == H0
            solved_count = solved_count + 1

    # 3. Verify all 6 (mu, mu') cases of (*)_S cannot jointly fail on concrete
    #    non-Archimedean instances:
    #    (a) rho_na with active weight on w=(0,0,1), z=(1,1,1): rho(w)=(0,0) and
    #        rho(z+w)=rho(1,1,2)=(1,-1)=rho(z).
    #    (b) rho_na2 ignoring w=(0,0,1), z=(1,1,0): rho(w)=(0,0) and
    #        rho(z+w)=(1,-1)=rho(z).
    #    (c) rho_inf with infinitesimal weight (0,1) on x2: z=(1,1,1), w=(0,0,1)
    #        gives rho(z)=(0,1), rho(w)=(0,0), rho(z+w)=(0,1) -- and with
    #        z=(1,1,0), w=(0,0,1) gives rho(z)=(0,0)=rho(z+w).
    z_ok = (q_mk(1), q_mk(1), q_mk(1))
    w_ok = (q_mk(0), q_mk(0), q_mk(1))
    u_ok = (q_mk(1), q_mk(0), q_mk(0))
    v_ok = (q_mk(0), q_mk(1), q_mk(0))
    assert rho_na(w_ok) == H0
    assert rho_na(v_add(z_ok, w_ok)) == rho_na(z_ok) == (q_mk(1), q_mk(-1))
    assert rho_na2(w_ok) == H0
    assert rho_na2(v_add((q_mk(1), q_mk(1), q_mk(0)), w_ok)) == rho_na2((q_mk(1), q_mk(1), q_mk(0)))
    assert v_meet(v_add(w_ok, u_ok), v_add(w_ok, v_ok)) == w_ok
    assert v_meet(v_add(v_add(z_ok, w_ok), u_ok), v_add(v_add(z_ok, w_ok), v_ok)) == v_add(z_ok, w_ok)

    # Check the 6 case identities directly over H = Q x_lex Q
    six_cases = ((0, 0), (1, 1), (-1, -1), (1, -1), (1, 0), (-1, 0))
    for rho_c, z_c in ((rho_na, z_ok), (rho_na2, (q_mk(1), q_mk(1), q_mk(0)))):
        for mu, mup in six_cases:
            a_t = v_sub(v_add(w_ok, u_ok), v_scale(q_mk(mu), z_c))
            b_t = v_sub(v_add(w_ok, v_ok), v_scale(q_mk(mup), z_c))
            val_a = h_add(rho_c(a_t), h_scale(q_mk(mu), rho_c(z_c)))
            val_b = h_add(rho_c(b_t), h_scale(q_mk(mup), rho_c(z_c)))
            assert not (h_cmp(val_a, H0) > 0 and h_cmp(val_b, H0) > 0), (mu, mup, val_a, val_b)

    # Infinitesimal weight test: rho_inf = min((1,0)*x0, (1,1)*x1, (0,1)*x2)
    form_f1 = ((q_mk(1), q_mk(0)), H0, H0)
    form_f2 = (H0, (q_mk(1), q_mk(1)), H0)
    form_f3 = (H0, H0, (q_mk(0), q_mk(1)))
    rho_inf = make_nonarch_rho((form_f1, form_f2, form_f3))
    check_p1_p5(rho_inf, vecs_check)
    z_inf = (q_mk(1), q_mk(1), q_mk(0))
    w_inf = (q_mk(0), q_mk(0), q_mk(1))
    assert rho_inf(w_inf) == H0
    assert rho_inf(v_add(z_inf, w_inf)) == (q_mk(0), q_mk(1))
    assert rho_inf(z_inf) == H0
    # Use w_inf2 = (0, 1, 0) with z_inf2 = (1, 1, 1): rho(w)=0, rho(z)=rho(z+w)=(0,1)!
    w_inf2 = (q_mk(0), q_mk(1), q_mk(0))
    z_inf2 = (q_mk(1), q_mk(1), q_mk(1))
    assert rho_inf(w_inf2) == H0
    assert rho_inf(v_add(z_inf2, w_inf2)) == rho_inf(z_inf2) == (q_mk(0), q_mk(1))
    u_inf = (q_mk(1), q_mk(0), q_mk(0))
    v_inf = (q_mk(0), q_mk(0), q_mk(1))
    for mu, mup in six_cases:
        for t1 in (q_mk(1), q_mk(2)):
            for nu in (q_mk(1), q_mk(1, 2)):
                a_t = v_sub(v_add(v_scale(t1, w_inf2), v_scale(nu, u_inf)), v_scale(q_mk(mu), z_inf2))
                b_t = v_sub(v_add(v_scale(t1, w_inf2), v_scale(nu, v_inf)), v_scale(q_mk(mup), z_inf2))
                va = h_add(rho_inf(a_t), h_scale(q_mk(mu), rho_inf(z_inf2)))
                vb = h_add(rho_inf(b_t), h_scale(q_mk(mup), rho_inf(z_inf2)))
                assert not (h_cmp(va, H0) > 0 and h_cmp(vb, H0) > 0), (mu, mup, t1, nu, va, vb)

    # 4. Negative controls: dropping (P5), (P3), or (P4) breaks Lemma 2!
    # NC-P5: rho(x0, x1) = (x0 + x1)/2 on Q^2, z = (1, 0), disjoint (e1, e2):
    #        Both S={e1} and S={e2} are infeasible in FM!
    def rho_drop_p5(x):
        return (q_mul(q_mk(1, 2), q_add(x[0], x[1])), Q0)
    e1 = (Q1, Q0)
    e2 = (Q0, Q1)
    assert solve_dagger(2, rho_drop_p5, [e1, e2], e1, [e1]) is None
    assert solve_dagger(2, rho_drop_p5, [e1, e2], e1, [e2]) is None

    # NC-P3: rho(x) = 2x if x > 0 else x on Q (satisfies P1, P2, P4, P5; fails P3!)
    def rho_drop_p3(x):
        if x[0][0] > 0:
            return (q_mul(q_mk(2), x[0]), Q0)
        return (x[0], Q0)
    assert h_cmp(rho_drop_p3((Q0,)), h_add(rho_drop_p3((Q1,)), rho_drop_p3((q_neg(Q1),)))) < 0
    assert solve_dagger(1, rho_drop_p3, [(Q1,), (q_neg(Q1),)], (q_neg(Q1),), []) is None

    # NC-P4: rho(x) = floor(x) on Q (satisfies P1, P2, P3, P5; fails P4!)
    #        with z = 1/2: psi(1) >= 1 and psi(1/2) = 0 is infeasible.
    def q_floor(a):
        n, d = a
        if n >= 0:
            q, _ = int_divmod_pos(n, d)
            return q_mk(q)
        q, r = int_divmod_pos(-n, d)
        if r == 0:
            return q_mk(-q)
        return q_mk(-q - 1)
    def rho_drop_p4(x):
        return (q_floor(x[0]), Q0)
    half = (q_mk(1, 2),)
    assert rho_drop_p4((Q1,)) == (Q1, Q0) and rho_drop_p4(half) == H0
    assert h_cmp(rho_drop_p4(v_scale(q_mk(2), half)), h_scale(q_mk(2), rho_drop_p4(half))) != 0
    for xa in (q_mk(-3, 2), q_mk(-1, 2), q_mk(0), q_mk(1, 2), q_mk(3, 2)):
        for xb in (q_mk(-3, 2), q_mk(-1, 2), q_mk(0), q_mk(1, 2), q_mk(3, 2)):
            assert h_cmp(rho_drop_p4((q_add(xa, xb),)), h_add(rho_drop_p4((xa,)), rho_drop_p4((xb,)))) >= 0
            assert rho_drop_p4((q_min(xa, xb),)) == h_min(rho_drop_p4((xa,)), rho_drop_p4((xb,)))
    assert solve_dagger(1, rho_drop_p4, [(Q1,), half], half, []) is None

    return solved_count


# ==============================================================================
# Suite 3: K(A) Kripke evaluator, soundness, tree unraveling & DOAG transfer
# ==============================================================================

# Formula AST constructors
def FVar(name):
    return ("var", name)


def FZero():
    return ("zero",)


def FAnd(a, b):
    return ("and", a, b)


def FOr(a, b):
    return ("or", a, b)


def FAmp(a, b):
    return ("amp", a, b)


def FImp(a, b):
    return ("imp", a, b)


def FNeg(a):
    return FImp(a, FZero())


def FBox(a):
    return ("box", a)


def FDia(a):
    return FNeg(FBox(FNeg(a)))


def md(f):
    tag = f[0]
    if tag == "var" or tag == "zero":
        return 0
    if tag == "box":
        return 1 + md(f[1])
    return max(md(f[1]), md(f[2]))


def subformulas(f):
    out = [f]
    tag = f[0]
    if tag == "box":
        for s in subformulas(f[1]):
            if s not in out:
                out.append(s)
    elif tag in ("and", "or", "amp", "imp"):
        for s in subformulas(f[1]):
            if s not in out:
                out.append(s)
        for s in subformulas(f[2]):
            if s not in out:
                out.append(s)
    return out


def vars_of(f):
    out = []
    for s in subformulas(f):
        if s[0] == "var" and s[1] not in out:
            out.append(s[1])
    return out


def eval_ka_h(f, w, succ, val):
    # val: dict (var, w) -> H = Q x_lex Q
    tag = f[0]
    if tag == "var":
        return val[(f[1], w)]
    if tag == "zero":
        return H0
    if tag == "and":
        return h_min(eval_ka_h(f[1], w, succ, val), eval_ka_h(f[2], w, succ, val))
    if tag == "or":
        return h_max(eval_ka_h(f[1], w, succ, val), eval_ka_h(f[2], w, succ, val))
    if tag == "amp":
        return h_add(eval_ka_h(f[1], w, succ, val), eval_ka_h(f[2], w, succ, val))
    if tag == "imp":
        return h_sub(eval_ka_h(f[2], w, succ, val), eval_ka_h(f[1], w, succ, val))
    assert tag == "box"
    rs = succ[w]
    if len(rs) == 0:
        return H0  # bigwedge_R empty = 0
    cur = eval_ka_h(f[1], rs[0], succ, val)
    for u in rs[1:]:
        cur = h_min(cur, eval_ka_h(f[1], u, succ, val))
    return cur


def eval_ka_q(f, w, succ, val_q):
    tag = f[0]
    if tag == "var":
        return val_q[(f[1], w)]
    if tag == "zero":
        return Q0
    if tag == "and":
        return q_min(eval_ka_q(f[1], w, succ, val_q), eval_ka_q(f[2], w, succ, val_q))
    if tag == "or":
        return q_max(eval_ka_q(f[1], w, succ, val_q), eval_ka_q(f[2], w, succ, val_q))
    if tag == "amp":
        return q_add(eval_ka_q(f[1], w, succ, val_q), eval_ka_q(f[2], w, succ, val_q))
    if tag == "imp":
        return q_sub(eval_ka_q(f[2], w, succ, val_q), eval_ka_q(f[1], w, succ, val_q))
    assert tag == "box"
    rs = succ[w]
    if len(rs) == 0:
        return Q0
    cur = eval_ka_q(f[1], rs[0], succ, val_q)
    for u in rs[1:]:
        cur = q_min(cur, eval_ka_q(f[1], u, succ, val_q))
    return cur


def check_sigma_doag(phi, root, succ, depth, val_h, t_h):
    # Checks EVERY clause of the Step 3 DOAG sentence Sigma over H = Q x_lex Q
    d = md(phi)
    S = subformulas(phi)
    P = vars_of(phi)
    I = []
    for theta in S:
        for w in succ:
            if md(theta) <= d - depth[w]:
                I.append((theta, w))
    assert (phi, root) in I
    for theta, w in I:
        tag = theta[0]
        if tag == "var":
            assert theta[1] in P
            assert t_h[(theta, w)] == val_h[(theta[1], w)]
        elif tag == "zero":
            assert t_h[(theta, w)] == H0
        elif tag == "amp":
            assert t_h[(theta, w)] == h_add(t_h[(theta[1], w)], t_h[(theta[2], w)])
        elif tag == "imp":
            assert t_h[(theta, w)] == h_sub(t_h[(theta[2], w)], t_h[(theta[1], w)])
        elif tag == "and":
            assert t_h[(theta, w)] == h_min(t_h[(theta[1], w)], t_h[(theta[2], w)])
        elif tag == "or":
            assert t_h[(theta, w)] == h_max(t_h[(theta[1], w)], t_h[(theta[2], w)])
        elif tag == "box":
            rs = succ[w]
            assert len(rs) > 0  # md(Box psi) >= 1 guarantees R[w] != empty!
            for u in rs:
                assert (theta[1], u) in I
                assert h_cmp(t_h[(theta, w)], t_h[(theta[1], u)]) <= 0
            hit = False
            for u in rs:
                if t_h[(theta, w)] == t_h[(theta[1], u)]:
                    hit = True
            assert hit
    assert h_cmp(t_h[(phi, root)], H0) < 0
    return I


def transfer_lex_to_q(val_h, t_h, eps):
    # Maps (a, b) in Q x_lex Q -> a + eps * b in Q for a small positive eps
    val_q = {}
    for k, v in val_h.items():
        val_q[k] = q_add(v[0], q_mul(eps, v[1]))
    t_q = {}
    for k, v in t_h.items():
        t_q[k] = q_add(v[0], q_mul(eps, v[1]))
    return val_q, t_q


def suite3_kripke_doag():
    p = FVar("p")
    q = FVar("q")
    # 1. Soundness of C over a frame with dead-end, cycle, and self-loop
    succ_mix = {0: (1, 2), 1: (1, 2), 2: ()}  # 2 is dead-end!
    val_mix = {
        ("p", 0): q_mk(-3, 2), ("p", 1): q_mk(2), ("p", 2): q_mk(-1),
        ("q", 0): q_mk(1, 3), ("q", 1): q_mk(-5, 2), ("q", 2): q_mk(4),
    }
    axioms = [
        FImp(FBox(FImp(p, q)), FImp(FBox(p), FBox(q))),                       # (K)
        FImp(FBox(FAmp(p, p)), FAmp(FBox(p), FBox(p))),                       # (D_2)
        FImp(FBox(FAmp(p, FAmp(p, p))), FAmp(FBox(p), FAmp(FBox(p), FBox(p)))), # (D_3)
        FImp(FAnd(FBox(p), FBox(q)), FBox(FAnd(p, q))),                       # (meet-Box)
        FImp(FBox(FAnd(p, q)), FAnd(FBox(p), FBox(q))),                       # converse
        FImp(FZero(), FBox(FZero())),                                          # Box 0 >= 0
        FImp(FBox(FZero()), FZero()),                                          # Box 0 <= 0
    ]
    for ax in axioms:
        for w in succ_mix:
            assert q_cmp(eval_ka_q(ax, w, succ_mix, val_mix), Q0) >= 0

    # 2. Finite tree unraveling + DOAG sentence Sigma over Q x_lex Q -> Q (bounded [-r, r])
    #    phi_dist: Box(p v q) -> (Box p v Box q) [md = 1, fails on 2-child tree with non-Arch val!]
    phi_dist = FImp(FBox(FOr(p, q)), FOr(FBox(p), FBox(q)))
    succ_t1 = {0: (1, 2), 1: (), 2: ()}
    depth_t1 = {0: 0, 1: 1, 2: 1}
    val_h1 = {
        ("p", 0): H0, ("q", 0): H0,
        ("p", 1): (q_mk(1), q_mk(0)), ("q", 1): (q_mk(0), q_mk(-1)),
        ("p", 2): (q_mk(0), q_mk(1)), ("q", 2): (q_mk(1), q_mk(0)),
    }
    S1 = subformulas(phi_dist)
    t_h1 = {}
    for th in S1:
        for w in succ_t1:
            if md(th) <= md(phi_dist) - depth_t1[w]:
                t_h1[(th, w)] = eval_ka_h(th, w, succ_t1, val_h1)
    # Check: Box(p v q) = min((1,0), (1,0)) = (1,0), Box p = (0,1), Box q = (0,-1),
    # so Box(p v q) -> Box p v Box q = (0,1) - (1,0) = (-1,1) < (0,0)!
    assert t_h1[(phi_dist, 0)] == (q_mk(-1), q_mk(1))
    I1 = check_sigma_doag(phi_dist, 0, succ_t1, depth_t1, val_h1, t_h1)
    # Transfer to Q subset R with eps = 1/1000
    vq1, tq1 = transfer_lex_to_q(val_h1, t_h1, q_mk(1, 1000))
    assert q_cmp(eval_ka_q(phi_dist, 0, succ_t1, vq1), Q0) < 0
    for th, w in I1:
        assert eval_ka_q(th, w, succ_t1, vq1) == tq1[(th, w)]
    # Check boundedness [-r, r]
    r1 = Q0
    for v in vq1.values():
        r1 = q_max(r1, q_abs(v))
    assert q_cmp(r1, q_mk(10)) <= 0

    # 3. Depth-2 tree test: phi_4 = Box p -> Box Box p (fails transitivity)
    phi_4 = FImp(FBox(p), FBox(FBox(p)))
    succ_t2 = {0: (1,), 1: (2,), 2: ()}
    depth_t2 = {0: 0, 1: 1, 2: 2}
    val_h2 = {
        ("p", 0): H0,
        ("p", 1): (q_mk(1), q_mk(0)),
        ("p", 2): (q_mk(0), q_mk(-1)),
    }
    S2 = subformulas(phi_4)
    t_h2 = {}
    for th in S2:
        for w in succ_t2:
            if md(th) <= md(phi_4) - depth_t2[w]:
                t_h2[(th, w)] = eval_ka_h(th, w, succ_t2, val_h2)
    I2 = check_sigma_doag(phi_4, 0, succ_t2, depth_t2, val_h2, t_h2)
    vq2, tq2 = transfer_lex_to_q(val_h2, t_h2, q_mk(1, 1000))
    assert q_cmp(eval_ka_q(phi_4, 0, succ_t2, vq2), Q0) < 0
    for th, w in I2:
        assert eval_ka_q(th, w, succ_t2, vq2) == tq2[(th, w)]

    # 4. Depth-0 formula: phi_0 = p -> 0
    phi_0 = FNeg(p)
    succ_t0 = {0: ()}
    depth_t0 = {0: 0}
    val_h0 = {("p", 0): (q_mk(0), q_mk(1))}
    t_h0 = {(th, 0): eval_ka_h(th, 0, succ_t0, val_h0) for th in subformulas(phi_0)}
    check_sigma_doag(phi_0, 0, succ_t0, depth_t0, val_h0, t_h0)
    vq0, _ = transfer_lex_to_q(val_h0, t_h0, q_mk(1, 1000))
    assert q_cmp(eval_ka_q(phi_0, 0, succ_t0, vq0), Q0) < 0

    return len(I1) + len(I2)


# ==============================================================================
# Suite 4: Negative controls on modal / Abelian-logic candidate axioms
# ==============================================================================

def suite4_neg_modals():
    p = FVar("p")
    q = FVar("q")
    # D axiom (Box p -> Diamond p): VALID on BOTH dead-end and serial frames
    # because bigwedge_R empty = 0 = bigvee_R empty!
    ax_d = FImp(FBox(p), FDia(p))
    for succ, val in [
        ({0: ()}, {("p", 0): q_mk(-5)}),
        ({0: ()}, {("p", 0): q_mk(7)}),
        ({0: (1, 2), 1: (), 2: ()}, {("p", 0): Q0, ("p", 1): q_mk(-3), ("p", 2): q_mk(4)}),
    ]:
        assert q_cmp(eval_ka_q(ax_d, 0, succ, val), Q0) >= 0

    # Invalid formulas refuted explicitly:
    # (1) T: Box p -> p
    assert q_cmp(eval_ka_q(FImp(FBox(p), p), 0, {0: ()}, {("p", 0): q_mk(-1)}), Q0) < 0
    # (2) Contraction: (p & p) -> p (fails in A at p = 1: 1 - 2 = -1 < 0!)
    assert q_cmp(eval_ka_q(FImp(FAmp(p, p), p), 0, {0: ()}, {("p", 0): q_mk(1)}), Q0) < 0
    # (3) 0 -> Box p
    assert q_cmp(eval_ka_q(FImp(FZero(), FBox(p)), 0, {0: (1,), 1: ()}, {("p", 0): Q0, ("p", 1): q_mk(-1)}), Q0) < 0
    # (4) Box p -> Box(p ^ q)
    assert q_cmp(
        eval_ka_q(
            FImp(FBox(p), FBox(FAnd(p, q))), 0, {0: (1,), 1: ()},
            {("p", 0): Q0, ("q", 0): Q0, ("p", 1): q_mk(2), ("q", 1): q_mk(-1)},
        ),
        Q0,
    ) < 0
    # (5) Box(p -> q) -> (Box q -> Box p) (reversed K)
    assert q_cmp(
        eval_ka_q(
            FImp(FBox(FImp(p, q)), FImp(FBox(q), FBox(p))), 0, {0: (1,), 1: ()},
            {("p", 0): Q0, ("q", 0): Q0, ("p", 1): Q0, ("q", 1): q_mk(1)},
        ),
        Q0,
    ) < 0
    # (6) Box(p v q) -> (Box p v Box q)
    assert q_cmp(
        eval_ka_q(
            FImp(FBox(FOr(p, q)), FOr(FBox(p), FBox(q))), 0, {0: (1, 2), 1: (), 2: ()},
            {("p", 0): Q0, ("q", 0): Q0, ("p", 1): Q1, ("q", 1): Q0, ("p", 2): Q0, ("q", 2): Q1},
        ),
        Q0,
    ) < 0
    return 6


def main():
    signal.signal(signal.SIGALRM, _timeout_handler)
    signal.alarm(30)
    nodes = ast_self_audit()
    c1 = suite1_mk_algebra()
    c2 = suite2_nonarch_hb()
    c3 = suite3_kripke_doag()
    c4 = suite4_neg_modals()
    signal.alarm(0)
    print("AST_SELF_AUDIT=PASS imports=['ast', 'signal', 'sys'] nodes=" + str(nodes))
    print("SUITE1_MK_ALGEBRA=PASS v_checks=" + str(c1) + " neg_controls=6")
    print("SUITE2_NONARCH_HB=PASS fm_solved=" + str(c2) + " six_cases=OK neg_p3_p4_p5=OK")
    print("SUITE3_KRIPKE_DOAG=PASS pairs=" + str(c3) + " nonarch_to_q=OK dead_end_box0=OK")
    print("SUITE4_NEG_MODALS=PASS d_valid=OK refuted=" + str(c4))
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
