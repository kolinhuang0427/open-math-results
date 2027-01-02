"""Independent pure-integer verifier for Trcka QFM'09 / EPTCS 13 MRC counterexample.

Verifies exact rational (num, den) generator/collector/distributor axioms,
Q^2 = -rQ and (Q_f - Pi) invertibility ergodic-projection identities, all three
Definition 4.4 (Branching bisimulation-MRC) equations across a parametric grid
of distributors U (stochastic and non-stochastic), simultaneous failure of all
three Definition 4.3 (Weak bisimulation-MRC) equations, t=0+ commuting-diagram
obstruction, the 4-state Pi^(V) Q_f V != 0 variant, Q_s = 0 variant, and
negative controls (including rank-1 singular Q_f - P witness) from
COUNTEREXAMPLE.md (arXiv:0912.1902, Section 4, pp. 62-64).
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
    floor_div_count = 0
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
            floor_div_count += 1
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
    if floor_div_count != 2:
        raise AssertionError("Expected exactly 2 FloorDiv ops, got " + str(floor_div_count))
    if not has_alarm_30:
        raise AssertionError("Missing signal.alarm(30) call")
    return node_count


# =============================================================================
# Exact rational matrix arithmetic: reduced (n, d) with d > 0
# =============================================================================


def igcd(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        a, b = b, a % b
    return a


def rq(n, d=1):
    if d == 0:
        raise ZeroDivisionError("Zero denominator")
    if d < 0:
        n = -n
        d = -d
    if n == 0:
        return (0, 1)
    g = igcd(n, d)
    return (n // g, d // g)


def r_add(a, b):
    return rq(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def r_sub(a, b):
    return rq(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def r_mul(a, b):
    return rq(a[0] * b[0], a[1] * b[1])


def r_eq(a, b):
    return a[0] == b[0] and a[1] == b[1]


def r_ge(a, b):
    return a[0] * b[1] >= b[0] * a[1]


def r_gt(a, b):
    return a[0] * b[1] > b[0] * a[1]


def m_from_int(rows):
    return tuple(tuple(rq(x) for x in row) for row in rows)


def m_eye(n):
    return tuple(tuple(rq(1 if i == j else 0) for j in range(n)) for i in range(n))


def m_zero(r, c):
    return tuple(tuple(rq(0) for _ in range(c)) for _ in range(r))


def m_add(a, b):
    return tuple(tuple(r_add(a[i][j], b[i][j]) for j in range(len(a[0]))) for i in range(len(a)))


def m_sub(a, b):
    return tuple(tuple(r_sub(a[i][j], b[i][j]) for j in range(len(a[0]))) for i in range(len(a)))


def m_scale(s, a):
    return tuple(tuple(r_mul(s, x) for x in row) for row in a)


def m_mul(a, b):
    r = len(a)
    k = len(a[0])
    c = len(b[0])
    assert k == len(b)
    out = []
    for i in range(r):
        row = []
        for j in range(c):
            acc = rq(0)
            for t in range(k):
                acc = r_add(acc, r_mul(a[i][t], b[t][j]))
            row.append(acc)
        out.append(tuple(row))
    return tuple(out)


def m_eq(a, b):
    if len(a) != len(b) or len(a[0]) != len(b[0]):
        return False
    for i in range(len(a)):
        for j in range(len(a[0])):
            if not r_eq(a[i][j], b[i][j]):
                return False
    return True


def is_generator(q):
    n = len(q)
    if len(q[0]) != n:
        return False
    for i in range(n):
        s = rq(0)
        for j in range(n):
            if i != j and not r_ge(q[i][j], rq(0)):
                return False
            s = r_add(s, q[i][j])
        if not r_eq(s, rq(0)):
            return False
    return True


def is_stochastic(m):
    for row in m:
        s = rq(0)
        for x in row:
            if not r_ge(x, rq(0)):
                return False
            s = r_add(s, x)
        if not r_eq(s, rq(1)):
            return False
    return True


def is_collector(v):
    n = len(v)
    k = len(v[0])
    col_sums = [0] * k
    for i in range(n):
        ones = 0
        for j in range(k):
            if r_eq(v[i][j], rq(1)):
                ones += 1
                col_sums[j] += 1
            elif not r_eq(v[i][j], rq(0)):
                return False
        if ones != 1:
            return False
    return all(c >= 1 for c in col_sums)


def is_distributor(u, v):
    k = len(u)
    n = len(u[0])
    assert len(v) == n and len(v[0]) == k
    for row in u:
        s = rq(0)
        for x in row:
            s = r_add(s, x)
        if not r_eq(s, rq(1)):
            return False
    return m_eq(m_mul(u, v), m_eye(k))


def extract_qfv(q_f, v):
    n = len(q_f)
    # States i, j share a block iff v[i] == v[j]
    rows = []
    for i in range(n):
        row = [rq(0)] * n
        off_sum = rq(0)
        for j in range(n):
            if i != j and v[i] == v[j]:
                row[j] = q_f[i][j]
                off_sum = r_add(off_sum, q_f[i][j])
        row[i] = rq(-off_sum[0], off_sum[1])
        rows.append(tuple(row))
    return tuple(rows)


def rows_equal_on_blocks(mat, v):
    n = len(v)
    for i in range(n):
        for j in range(i + 1, n):
            if v[i] == v[j] and mat[i] != mat[j]:
                return False
    return True


# =============================================================================
# Suites
# =============================================================================


def suite1_3state():
    sigma = ((rq(1, 3), rq(1, 3), rq(1, 3)),)
    q_f = m_from_int(((-2, 1, 1), (0, 0, 0), (0, 0, 0)))
    q_s = m_from_int(((0, 0, 0), (0, -1, 1), (0, 1, -1)))
    rho = m_from_int(((1,), (1,), (2,)))
    v = m_from_int(((1, 0), (1, 0), (0, 1)))

    assert is_stochastic(sigma) and all(r_gt(x, rq(0)) for x in sigma[0])
    assert all(r_gt(row[0], rq(0)) for row in rho)
    assert is_generator(q_f) and is_generator(q_s) and is_collector(v)

    q_fv = extract_qfv(q_f, v)
    assert m_eq(q_fv, m_from_int(((-1, 1, 0), (0, 0, 0), (0, 0, 0))))
    assert m_eq(m_mul(q_fv, q_fv), m_scale(rq(-1), q_fv))
    pi_v = m_add(m_eye(3), q_fv)
    assert m_eq(pi_v, m_from_int(((0, 1, 0), (0, 1, 0), (0, 0, 1))))
    assert m_eq(m_mul(pi_v, q_fv), m_zero(3, 3))
    assert m_eq(m_mul(q_fv, pi_v), m_zero(3, 3))
    assert m_eq(m_mul(pi_v, pi_v), pi_v)
    assert is_stochastic(pi_v)

    assert m_eq(m_mul(q_f, q_f), m_scale(rq(-2), q_f))
    pi = m_add(m_eye(3), m_scale(rq(1, 2), q_f))
    assert m_eq(pi, ((rq(0), rq(1, 2), rq(1, 2)), (rq(0), rq(1), rq(0)), (rq(0), rq(0), rq(1))))
    assert m_eq(m_mul(pi, q_f), m_zero(3, 3))
    assert m_eq(m_mul(q_f, pi), m_zero(3, 3))
    assert m_eq(m_mul(pi, pi), pi)
    assert is_stochastic(pi)

    b1 = m_mul(m_mul(pi_v, q_f), v)
    b2 = m_mul(m_mul(pi_v, q_s), v)
    b3 = m_mul(pi_v, rho)
    assert m_eq(b1, m_zero(3, 2))
    assert m_eq(b2, m_from_int(((-1, 1), (-1, 1), (1, -1))))
    assert m_eq(b3, m_from_int(((1,), (1,), (2,))))
    assert rows_equal_on_blocks(b1, v) and rows_equal_on_blocks(b2, v) and rows_equal_on_blocks(b3, v)

    w1 = m_mul(pi, v)
    w2 = m_mul(m_mul(m_mul(pi, q_s), pi), v)
    w3 = m_mul(pi, rho)
    assert m_eq(w1, ((rq(1, 2), rq(1, 2)), (rq(1), rq(0)), (rq(0), rq(1))))
    assert m_eq(w2, m_from_int(((0, 0), (-1, 1), (1, -1))))
    assert m_eq(w3, ((rq(3, 2),), (rq(1),), (rq(2),)))
    assert not rows_equal_on_blocks(w1, v)
    assert not rows_equal_on_blocks(w2, v)
    assert not rows_equal_on_blocks(w3, v)

    # Check explicitly across parametric grid of distributors U (stochastic and non-stochastic)
    u_vals = (rq(-2), rq(-1, 2), rq(0), rq(1, 4), rq(1, 2), rq(1), rq(3))
    for uv in u_vals:
        u = ((uv, r_sub(rq(1), uv), rq(0)), (rq(0), rq(0), rq(1)))
        assert is_distributor(u, v)
        vu = m_mul(v, u)
        assert m_eq(m_mul(vu, b1), b1)
        assert m_eq(m_mul(vu, b2), b2)
        assert m_eq(m_mul(vu, b3), b3)
        assert not m_eq(m_mul(vu, w1), w1)
        assert not m_eq(m_mul(vu, w2), w2)
        assert not m_eq(m_mul(vu, w3), w3)

    # t=0+ commuting-diagram obstruction
    s1 = m_from_int(((1, 0, 0),))
    s2 = m_from_int(((0, 1, 0),))
    assert m_eq(m_mul(s1, v), m_mul(s2, v))
    assert m_eq(m_mul(s1, w3), ((rq(3, 2),),))
    assert m_eq(m_mul(s2, w3), ((rq(1),),))
    print("SUITE1_3STATE=PASS u_grid=%d all_B=PASS all_W=FAIL diag_obst=3/2!=1" % len(u_vals))


def suite2_4state():
    sigma = ((rq(1, 4), rq(1, 4), rq(1, 4), rq(1, 4)),)
    q_f = m_from_int(((-4, 1, 1, 2), (0, -2, 1, 1), (0, 0, 0, 0), (0, 0, 0, 0)))
    q_s = m_from_int(((0, 0, 0, 0), (0, 0, 0, 0), (0, 0, -1, 1), (0, 0, 1, -1)))
    rho = m_from_int(((1,), (1,), (2,), (3,)))
    v = m_from_int(((1, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)))
    assert is_stochastic(sigma) and is_generator(q_f) and is_generator(q_s) and is_collector(v)

    q_fv = extract_qfv(q_f, v)
    assert m_eq(q_fv, m_from_int(((-1, 1, 0, 0), (0, 0, 0, 0), (0, 0, 0, 0), (0, 0, 0, 0))))
    assert m_eq(m_mul(q_fv, q_fv), m_scale(rq(-1), q_fv))
    pi_v = m_add(m_eye(4), q_fv)
    assert m_eq(m_mul(pi_v, q_fv), m_zero(4, 4)) and m_eq(m_mul(pi_v, pi_v), pi_v)

    pi = (
        (rq(0), rq(0), rq(3, 8), rq(5, 8)),
        (rq(0), rq(0), rq(1, 2), rq(1, 2)),
        (rq(0), rq(0), rq(1), rq(0)),
        (rq(0), rq(0), rq(0), rq(1)),
    )
    assert m_eq(m_mul(pi, q_f), m_zero(4, 4))
    assert m_eq(m_mul(q_f, pi), m_zero(4, 4))
    assert m_eq(m_mul(pi, pi), pi)
    assert is_stochastic(pi)
    # Certify rank(Q_f) + rank(Pi) = 4 via explicit inverse of upper-triangular (Q_f - Pi)
    qf_minus_pi = m_sub(q_f, pi)
    inv_4 = (
        (rq(-1, 4), rq(-1, 8), rq(-7, 32), rq(-13, 32)),
        (rq(0), rq(-1, 2), rq(-1, 4), rq(-1, 4)),
        (rq(0), rq(0), rq(-1), rq(0)),
        (rq(0), rq(0), rq(0), rq(-1)),
    )
    assert m_eq(m_mul(qf_minus_pi, inv_4), m_eye(4))
    assert m_eq(m_mul(inv_4, qf_minus_pi), m_eye(4))

    # Negative check: wrong rank-1 matrix P (every row (0,0,1,0)) satisfies P Q_f = Q_f P = 0,
    # P^2 = P, and is_stochastic(P), yet (Q_f - P) is singular (kernel vector (5, 4, 0, 8)^T)
    p_wrong = tuple((rq(0), rq(0), rq(1), rq(0)) for _ in range(4))
    assert m_eq(m_mul(p_wrong, q_f), m_zero(4, 4))
    assert m_eq(m_mul(q_f, p_wrong), m_zero(4, 4))
    assert m_eq(m_mul(p_wrong, p_wrong), p_wrong)
    assert is_stochastic(p_wrong)
    assert not m_eq(p_wrong, pi)
    v_ker = m_from_int(((5,), (4,), (0,), (8,)))
    assert m_eq(m_mul(m_sub(q_f, p_wrong), v_ker), m_zero(4, 1))

    b1 = m_mul(m_mul(pi_v, q_f), v)
    b2 = m_mul(m_mul(pi_v, q_s), v)
    b3 = m_mul(pi_v, rho)
    assert not m_eq(b1, m_zero(4, 3))
    assert m_eq(b1, m_from_int(((-2, 1, 1), (-2, 1, 1), (0, 0, 0), (0, 0, 0))))
    assert m_eq(b2, m_from_int(((0, 0, 0), (0, 0, 0), (0, -1, 1), (0, 1, -1))))
    assert m_eq(b3, m_from_int(((1,), (1,), (2,), (3,))))

    w1 = m_mul(pi, v)
    w2 = m_mul(m_mul(m_mul(pi, q_s), pi), v)
    w3 = m_mul(pi, rho)
    assert m_eq(w1, ((rq(0), rq(3, 8), rq(5, 8)), (rq(0), rq(1, 2), rq(1, 2)), (rq(0), rq(1), rq(0)), (rq(0), rq(0), rq(1))))
    assert m_eq(w2, ((rq(0), rq(1, 4), rq(-1, 4)), (rq(0), rq(0), rq(0)), (rq(0), rq(-1), rq(1)), (rq(0), rq(1), rq(-1))))
    assert m_eq(w3, ((rq(21, 8),), (rq(5, 2),), (rq(2),), (rq(3),)))

    for uv in (rq(-1), rq(0), rq(1, 3), rq(1), rq(2)):
        u = ((uv, r_sub(rq(1), uv), rq(0), rq(0)), (rq(0), rq(0), rq(1), rq(0)), (rq(0), rq(0), rq(0), rq(1)))
        assert is_distributor(u, v)
        vu = m_mul(v, u)
        assert m_eq(m_mul(vu, b1), b1) and m_eq(m_mul(vu, b2), b2) and m_eq(m_mul(vu, b3), b3)
        assert not m_eq(m_mul(vu, w1), w1) and not m_eq(m_mul(vu, w2), w2) and not m_eq(m_mul(vu, w3), w3)
    print("SUITE2_4STATE=PASS pi_v_qf_v_nonzero=True pi_unique_inv=OK rank1_singular=OK all_B=PASS all_W=FAIL")


def suite3_qs0_and_neg():
    # Q_s = 0 variant
    q_f = m_from_int(((-2, 1, 1), (0, 0, 0), (0, 0, 0)))
    q_s0 = m_zero(3, 3)
    rho0 = m_from_int(((0,), (0,), (1,)))
    v = m_from_int(((1, 0), (1, 0), (0, 1)))
    pi_v = m_add(m_eye(3), extract_qfv(q_f, v))
    pi = m_add(m_eye(3), m_scale(rq(1, 2), q_f))
    assert rows_equal_on_blocks(m_mul(m_mul(pi_v, q_f), v), v)
    assert rows_equal_on_blocks(m_mul(m_mul(pi_v, q_s0), v), v)
    assert rows_equal_on_blocks(m_mul(pi_v, rho0), v)
    assert not rows_equal_on_blocks(m_mul(pi, v), v)
    assert not rows_equal_on_blocks(m_mul(pi, rho0), v)

    # NC1: Irreducible Q_f -> rank-1 Pi satisfies all 3 (W) equations automatically;
    # certify uniqueness of Pi_irr via explicit inverse of (Q_irr - Pi_irr)
    q_irr = m_from_int(((-1, 1, 0), (0, -1, 1), (1, 0, -1)))
    pi_irr = ((rq(1, 3), rq(1, 3), rq(1, 3)), (rq(1, 3), rq(1, 3), rq(1, 3)), (rq(1, 3), rq(1, 3), rq(1, 3)))
    assert is_generator(q_irr)
    assert m_eq(m_mul(pi_irr, q_irr), m_zero(3, 3))
    assert m_eq(m_mul(q_irr, pi_irr), m_zero(3, 3))
    assert m_eq(m_mul(pi_irr, pi_irr), pi_irr)
    assert is_stochastic(pi_irr)
    inv_irr = (
        (rq(-2, 3), rq(-1, 3), rq(0)),
        (rq(0), rq(-2, 3), rq(-1, 3)),
        (rq(-1, 3), rq(0), rq(-2, 3)),
    )
    q_irr_minus_pi = m_sub(q_irr, pi_irr)
    assert m_eq(m_mul(q_irr_minus_pi, inv_irr), m_eye(3))
    assert m_eq(m_mul(inv_irr, q_irr_minus_pi), m_eye(3))
    u = ((rq(1, 2), rq(1, 2), rq(0)), (rq(0), rq(0), rq(1)))
    vu = m_mul(v, u)
    q_s = m_from_int(((0, 0, 0), (0, -1, 1), (0, 1, -1)))
    rho = m_from_int(((1,), (1,), (2,)))
    assert m_eq(m_mul(vu, m_mul(pi_irr, v)), m_mul(pi_irr, v))
    assert m_eq(m_mul(vu, m_mul(m_mul(m_mul(pi_irr, q_s), pi_irr), v)), m_mul(m_mul(m_mul(pi_irr, q_s), pi_irr), v))
    assert m_eq(m_mul(vu, m_mul(pi_irr, rho)), m_mul(pi_irr, rho))

    # NC2: Bad generator rejected
    assert not is_generator(m_from_int(((-1, -1, 2), (0, 0, 0), (0, 0, 0))))
    assert not is_generator(m_from_int(((-1, 2, 0), (0, 0, 0), (0, 0, 0))))

    # NC3: Setting Q_f[1,3] = 0 makes V a genuine weak bisimulation (Pi == Pi^(V))
    q_fix = m_from_int(((-1, 1, 0), (0, 0, 0), (0, 0, 0)))
    pi_fix = m_add(m_eye(3), q_fix)
    assert m_eq(pi_fix, pi_v)
    assert m_eq(m_mul(vu, m_mul(pi_fix, v)), m_mul(pi_fix, v))
    assert m_eq(m_mul(vu, m_mul(pi_fix, rho)), m_mul(pi_fix, rho))
    assert m_eq(m_mul(vu, m_mul(m_mul(m_mul(pi_fix, q_s), pi_fix), v)), m_mul(m_mul(m_mul(pi_fix, q_s), pi_fix), v))
    print("SUITE3_QS0_NEG=PASS qs0=OK nc1_irred_inv=OK nc2_bad_gen=OK nc3_q13_zero=OK")


def main():
    signal.signal(signal.SIGALRM, _timeout_handler)
    signal.alarm(30)
    node_count = ast_self_audit()
    suite1_3state()
    suite2_4state()
    suite3_qs0_and_neg()
    signal.alarm(0)
    print("AST_AUDIT=PASS imports=ast,signal,sys nodes=%d div=0 pow=0 float=0 cli=0" % node_count)
    print("OVERALL=PASS")
    return 0


sys.exit(main())
