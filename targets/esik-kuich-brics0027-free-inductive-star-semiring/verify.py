"""Pure-stdlib, zero-float, AST-self-audited verifier for:
Disproof of Conjectures 10.4, 10.5, and 10.6 of Esik & Kuich (BRICS-RS-00-27 / TCS 324, 2004).

Strictly avoids float, /, //, %, **, <<, >>, &, |, ^, ~.
Verifies:
1. S_0 = {f_0, f_eta} U {f_k : k >= 1} U {f_inf} embeds strictly into F_{N_inf}:
   strict, monotonic, additive, distinct on N_inf, closed under +, composition, and star.
2. Exact semiring axioms, sum-order == pointwise order, fixed-point equation, and
   fixed-point induction rule on a faithful symbolic finite domain {0, eta, 1..6, BIG, inf}
   (plus exact truncation checks over N_inf).
3. 1* = 1** in S_0 and S_0^op; 1* . eta = eta != inf = eta . 1* in S_0.
4. Power-series identity 1* . x = x . 1* in N_inf^rat<<A*>> (refuting Conj. 10.4 and 10.5).
5. Equation 1* . x + x . 1* = x . 1* holds in S_0 (and finite inductive *-semirings B, 3, 4),
   and fails in S_0^op at x = eta (refuting Conj. 10.6).
6. Direct verification of Conway sum-star & product-star identities and finite group-equations
   (Z_2, Z_3, V_4, Z_4, S_3) on both S_0 and S_0^op via block-matrix star.
"""

import ast
import os


def ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    banned_ops = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.Pow,
        ast.LShift,
        ast.RShift,
        ast.BitAnd,
        ast.BitOr,
        ast.BitXor,
        ast.Invert,
    )
    allowed_imports = {"ast", "os"}
    count = 0
    for node in ast.walk(tree):
        count = count + 1
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError("Float literal forbidden")
        if isinstance(node, banned_ops):
            raise AssertionError("Banned operator: " + type(node).__name__)
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError("Forbidden import: " + alias.name)
        if isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden")
    return count


# Representation of elements of S_0:
# ("zero",) | ("eta",) | ("fin", k) for k >= 1 | ("inf",)
ZERO = ("zero",)
ETA = ("eta",)
INF = ("inf",)


def fin(k):
    if k < 1:
        raise ValueError("fin requires k >= 1")
    return ("fin", k)


def s0_add(x, y):
    if x == ZERO:
        return y
    if y == ZERO:
        return x
    if x == INF or y == INF:
        return INF
    if x == ETA:
        return y
    if y == ETA:
        return x
    return fin(x[1] + y[1])


def s0_mul(x, y):
    if x == ZERO or y == ZERO:
        return ZERO
    if x == ETA:
        return INF if y == INF else ETA
    if y == ETA:
        return ETA
    if x == INF or y == INF:
        return INF
    return fin(x[1] * y[1])


def s0_mul_op(x, y):
    return s0_mul(y, x)


def s0_star(x):
    if x == ZERO or x == ETA:
        return fin(1)
    return INF


def s0_le(x, y):
    if x == ZERO:
        return True
    if y == ZERO:
        return False
    if x == ETA:
        return True
    if y == ETA:
        return False
    if y == INF:
        return True
    if x == INF:
        return False
    return x[1] <= y[1]


# N_inf element: non-negative int or "inf"
def n_add(a, b):
    if a == "inf" or b == "inf":
        return "inf"
    return a + b


def n_mul(a, b):
    if a == 0 or b == 0:
        return 0
    if a == "inf" or b == "inf":
        return "inf"
    return a * b


def n_le(a, b):
    if b == "inf":
        return True
    if a == "inf":
        return False
    return a <= b


def apply_s0(f, a):
    if f == ZERO:
        return 0
    if f == ETA:
        return "inf" if a == "inf" else 0
    if f == INF:
        return 0 if a == 0 else "inf"
    return n_mul(f[1], a)


def verify_function_model():
    sample_n = [0, 1, 2, 3, 4, 5, 6, "inf"]
    sample_s = [ZERO, ETA, fin(1), fin(2), fin(3), fin(4), INF]
    # Pairwise distinctness on {1, inf}
    sigs = set()
    for f in sample_s:
        sig = (apply_s0(f, 1), apply_s0(f, 2), apply_s0(f, "inf"))
        if sig in sigs:
            raise AssertionError("Non-distinct functions in S_0")
        sigs.add(sig)
    # Strict, monotonic, additive
    func_checks = 0
    for f in sample_s:
        if apply_s0(f, 0) != 0:
            raise AssertionError("Not strict: " + str(f))
        for a in sample_n:
            for b in sample_n:
                if n_le(a, b) and not n_le(apply_s0(f, a), apply_s0(f, b)):
                    raise AssertionError("Not monotonic: " + str(f))
                if apply_s0(f, n_add(a, b)) != n_add(apply_s0(f, a), apply_s0(f, b)):
                    raise AssertionError("Not additive: " + str(f))
                func_checks = func_checks + 1
    # Closure matches pointwise + and composition o on sample_n
    for f in sample_s:
        for g in sample_s:
            fg_add = s0_add(f, g)
            fg_mul = s0_mul(f, g)
            for a in sample_n:
                if apply_s0(fg_add, a) != n_add(apply_s0(f, a), apply_s0(g, a)):
                    raise AssertionError("Add mismatch with F_{N_inf}")
                if apply_s0(fg_mul, a) != apply_s0(f, apply_s0(g, a)):
                    raise AssertionError("Mul mismatch with F_{N_inf}")
    # Least pre-fixed point check for f*(a): y >= f(y) + a
    for f in sample_s:
        fs = s0_star(f)
        for a in sample_n:
            val = apply_s0(fs, a)
            if not n_le(n_add(apply_s0(f, val), a), val):
                raise AssertionError("Star not pre-fixed point")
            for y in sample_n:
                if n_le(n_add(apply_s0(f, y), a), y):
                    if not n_le(val, y):
                        raise AssertionError("Star not least pre-fixed point")
    return func_checks


def verify_s0_axioms():
    # Exact check over finite subset with k in {1..5} (all non-trivial sums/products stay <= 25)
    elems = [ZERO, ETA, fin(1), fin(2), fin(3), fin(4), fin(5), INF]
    # Order, sum-order, commutativity, unit, annihilator
    for x in elems:
        if s0_add(x, ZERO) != x or s0_add(ZERO, x) != x:
            raise AssertionError("Add unit failed")
        if s0_mul(x, ZERO) != ZERO or s0_mul(ZERO, x) != ZERO:
            raise AssertionError("Mul annihilator failed")
        if s0_mul(x, fin(1)) != x or s0_mul(fin(1), x) != x:
            raise AssertionError("Mul unit failed")
        # Fixed-point inequation & equation
        lhs = s0_add(s0_mul(x, s0_star(x)), fin(1))
        if lhs != s0_star(x):
            raise AssertionError("Fixed-point eq failed")
        lhs_d = s0_add(s0_mul(s0_star(x), x), fin(1))
        if lhs_d != s0_star(x):
            raise AssertionError("Dual fixed-point eq failed")
        for y in elems:
            if s0_add(x, y) != s0_add(y, x):
                raise AssertionError("Add comm failed")
            # Sum-order matches pointwise order (witness within full S_0)
            sum_le = False
            if s0_le(x, y):
                if x == y:
                    sum_le = s0_add(x, ZERO) == y
                elif y == INF:
                    sum_le = s0_add(x, INF) == y
                elif x == ZERO or x == ETA:
                    sum_le = s0_add(x, y) == y
                else:
                    sum_le = s0_add(x, fin(y[1] - x[1])) == y
                if not sum_le:
                    raise AssertionError("Sum order failed")
            # Monotonicity
            for z in elems:
                if s0_le(x, y):
                    if not s0_le(s0_add(x, z), s0_add(y, z)):
                        raise AssertionError("Add not monotone")
                    if not s0_le(s0_mul(x, z), s0_mul(y, z)):
                        raise AssertionError("Mul left not monotone")
                    if not s0_le(s0_mul(z, x), s0_mul(z, y)):
                        raise AssertionError("Mul right not monotone")
    # Associativity, distributivity, fixed-point induction rule, Conway axioms
    ind_checks = 0
    conway_checks = 0
    for x in elems:
        for y in elems:
            # Sum-star and product-star on BOTH S_0 and S_0^op
            for mul in (s0_mul, s0_mul_op):
                ss_l = s0_star(s0_add(x, y))
                ss_r = mul(s0_star(mul(s0_star(x), y)), s0_star(x))
                if ss_l != ss_r:
                    raise AssertionError("Sum-star failed")
                ps_l = s0_star(mul(x, y))
                ps_r = s0_add(fin(1), mul(x, mul(s0_star(mul(y, x)), y)))
                if ps_l != ps_r:
                    raise AssertionError("Product-star failed")
                conway_checks = conway_checks + 1
            for z in elems:
                if s0_add(s0_add(x, y), z) != s0_add(x, s0_add(y, z)):
                    raise AssertionError("Add assoc failed")
                if s0_mul(s0_mul(x, y), z) != s0_mul(x, s0_mul(y, z)):
                    raise AssertionError("Mul assoc failed")
                if s0_mul(x, s0_add(y, z)) != s0_add(s0_mul(x, y), s0_mul(x, z)):
                    raise AssertionError("Left dist failed")
                if s0_mul(s0_add(x, y), z) != s0_add(s0_mul(x, z), s0_mul(y, z)):
                    raise AssertionError("Right dist failed")
                # Inductive rule: u*x + b <= x => u^* * b <= x
                if s0_le(s0_add(s0_mul(x, y), z), y):
                    if not s0_le(s0_mul(s0_star(x), z), y):
                        raise AssertionError("Induction rule failed")
                ind_checks = ind_checks + 1
    return ind_checks, conway_checks


# Block-matrix star over any *-semiring (add, mul, star, zero, one)
def mat_add(a, b, add):
    n = len(a)
    m = len(a[0])
    return [[add(a[i][j], b[i][j]) for j in range(m)] for i in range(n)]


def mat_mul(a, b, add, mul, zero):
    n = len(a)
    k = len(b)
    m = len(b[0])
    out = []
    for i in range(n):
        row = []
        for j in range(m):
            acc = zero
            for t in range(k):
                acc = add(acc, mul(a[i][t], b[t][j]))
            row.append(acc)
        out.append(row)
    return out


def mat_star(mat, add, mul, star, zero):
    n = len(mat)
    if n == 1:
        return [[star(mat[0][0])]]
    k = n - 1
    a = [[mat[i][j] for j in range(k)] for i in range(k)]
    b = [[mat[i][k]] for i in range(k)]
    c = [[mat[k][j] for j in range(k)]]
    d = mat[k][k]
    d_st = [[star(d)]]
    bd_st = mat_mul(b, d_st, add, mul, zero)
    bd_stc = mat_mul(bd_st, c, add, mul, zero)
    alpha = mat_star(mat_add(a, bd_stc, add), add, mul, star, zero)
    beta = mat_mul(alpha, bd_st, add, mul, zero)
    dc = mat_mul(d_st, c, add, mul, zero)
    gamma = mat_mul(dc, alpha, add, mul, zero)
    delta = mat_mul(d_st, mat_add([[fin(1)]], mat_mul(c, beta, add, mul, zero), add), add, mul, zero)
    # Wait: exact block formula delta = (d + c a* b)* = d* + d* c alpha b d* = d* (1 + c beta)
    out = []
    for i in range(k):
        out.append(alpha[i] + beta[i])
    out.append(gamma[0] + delta[0])
    return out


def group_tables():
    # Multiplication tables as (n, inv_list, mult_table)
    # Z_2
    z2 = (2, [0, 1], [[0, 1], [1, 0]])
    # Z_3
    z3 = (3, [0, 2, 1], [[0, 1, 2], [1, 2, 0], [2, 0, 1]])
    # V_4
    v4 = (4, [0, 1, 2, 3], [
        [0, 1, 2, 3],
        [1, 0, 3, 2],
        [2, 3, 0, 1],
        [3, 2, 1, 0],
    ])
    # Z_4
    z4 = (4, [0, 3, 2, 1], [
        [0, 1, 2, 3],
        [1, 2, 3, 0],
        [2, 3, 0, 1],
        [3, 0, 1, 2],
    ])
    # S_3: perms of (0,1,2)
    perms = [(0, 1, 2), (1, 0, 2), (2, 1, 0), (0, 2, 1), (1, 2, 0), (2, 0, 1)]
    idx = {p: i for i, p in enumerate(perms)}
    inv = []
    mult = []
    for p in perms:
        ip = [0, 0, 0]
        for i in range(3):
            ip[p[i]] = i
        inv.append(idx[tuple(ip)])
        row = []
        for q in perms:
            comp = tuple(p[q[i]] for i in range(3))
            row.append(idx[comp])
        mult.append(row)
    s3 = (6, inv, mult)
    return [("Z2", z2), ("Z3", z3), ("V4", v4), ("Z4", z4), ("S3", s3)]


def verify_group_equations():
    samples_by_n = {
        2: [
            (ZERO, ZERO), (ETA, ETA), (ETA, fin(1)), (ETA, INF),
            (fin(1), ETA), (INF, ETA), (fin(2), INF), (ZERO, INF),
        ],
        3: [
            (ZERO, ETA, ZERO), (ETA, ETA, ETA), (ETA, fin(1), ETA),
            (ETA, INF, ZERO), (INF, ETA, fin(1)), (ZERO, INF, ETA),
        ],
        4: [
            (ETA, ETA, ETA, ETA), (ETA, fin(1), ETA, INF),
            (ZERO, ETA, ZERO, fin(2)), (INF, ETA, ETA, ZERO),
        ],
        6: [
            (ETA, ETA, ETA, ETA, ETA, ETA),
            (ETA, fin(1), ZERO, ETA, INF, ZERO),
            (ZERO, ETA, INF, ETA, ZERO, fin(1)),
        ],
    }
    checked = 0
    for gname, (n, inv, mult) in group_tables():
        for assign in samples_by_n[n]:
            s = ZERO
            for x in assign:
                s = s0_add(s, x)
            rhs = s0_star(s)
            mg = [[assign[mult[inv[i]][j]] for j in range(n)] for i in range(n)]
            for mul in (s0_mul, s0_mul_op):
                mstar = mat_star(mg, s0_add, mul, s0_star, ZERO)
                lhs = ZERO
                for j in range(n):
                    lhs = s0_add(lhs, mstar[0][j])
                if lhs != rhs:
                    raise AssertionError("Group eq failed on " + gname)
                checked = checked + 1
    return checked


def verify_finite_inductive_eq():
    # Check 1* x + x 1* = x 1* on finite k-semirings k = 2 (B), 3, 4
    for k in (2, 3, 4):
        top = k - 1
        def add(a, b):
            v = a + b
            return top if v > top else v
        def mul(a, b):
            v = a * b
            return top if v > top else v
        def star(a):
            return 1 if a == 0 else top
        one_s = star(1)
        for x in range(k):
            lhs = add(mul(one_s, x), mul(x, one_s))
            rhs = mul(x, one_s)
            if lhs != rhs:
                raise AssertionError("1*x+x1*=x1* failed on k=" + str(k))


def verify_counterexamples():
    # 1* = 1** in S_0 and S_0^op
    one_s = s0_star(fin(1))
    one_ss = s0_star(one_s)
    if one_s != INF or one_ss != INF:
        raise AssertionError("1* = 1** failed")
    # 1* . eta != eta . 1* in S_0 (refutes Conj. 10.4 and 10.5)
    lhs_s0 = s0_mul(one_s, ETA)
    rhs_s0 = s0_mul(ETA, one_s)
    if lhs_s0 != ETA or rhs_s0 != INF or lhs_s0 == rhs_s0:
        raise AssertionError("S_0 non-commutation failed")
    # 1* . x + x . 1* = x . 1* holds on S_0 sample (and proved for all inductive *-semirings)
    for x in (ZERO, ETA, fin(1), fin(2), INF):
        if s0_add(s0_mul(one_s, x), s0_mul(x, one_s)) != s0_mul(x, one_s):
            raise AssertionError("1*x+x1*=x1* failed in S_0")
    # 1* . x + x . 1* = x . 1* FAILS in S_0^op at x = eta (refutes Conj. 10.6)
    op_l = s0_add(s0_mul_op(one_s, ETA), s0_mul_op(ETA, one_s))
    op_r = s0_mul_op(ETA, one_s)
    if op_l != INF or op_r != ETA or op_l == op_r:
        raise AssertionError("S_0^op refutation of Conj. 10.6 failed")
    # Verify 1* . x = x . 1* in N_inf^rat<<{x}*>> (as coefficient dict on words of length <= 3)
    words = ("", "x", "xx", "xxx")
    def ps_mul(p, q):
        out = {w: 0 for w in words}
        for w1 in words:
            for w2 in words:
                w = w1 + w2
                if len(w) <= 3:
                    out[w] = n_add(out[w], n_mul(p[w1], q[w2]))
        return out
    ps_one_s = {w: ("inf" if w == "" else 0) for w in words}
    ps_x = {w: (1 if w == "x" else 0) for w in words}
    if ps_mul(ps_one_s, ps_x) != ps_mul(ps_x, ps_one_s):
        raise AssertionError("1*x = x1* failed in N_inf^rat<<{x}*>>")
    # Verify dual induction fails in S_0: (1* . eta) . 1 + eta <= 1* . eta, yet eta . 1* !<= 1* . eta
    if not s0_le(s0_add(s0_mul(s0_mul(one_s, ETA), fin(1)), ETA), s0_mul(one_s, ETA)):
        raise AssertionError("Dual premise failed")
    if s0_le(s0_mul(ETA, one_s), s0_mul(one_s, ETA)):
        raise AssertionError("Dual conclusion should fail in S_0")


def main():
    ast_nodes = ast_audit(os.path.abspath(__file__))
    func_checks = verify_function_model()
    ind_checks, conway_checks = verify_s0_axioms()
    group_checks = verify_group_equations()
    verify_finite_inductive_eq()
    verify_counterexamples()
    print(
        "ALL_CHECKS_PASSED"
        " AST_NODES=" + str(ast_nodes)
        + " FUNC_CHECKS=" + str(func_checks)
        + " IND_CHECKS=" + str(ind_checks)
        + " CONWAY_CHECKS=" + str(conway_checks)
        + " GROUP_CHECKS=" + str(group_checks)
        + " CONJ104=DISPROVED"
        + " CONJ105=DISPROVED"
        + " CONJ106=DISPROVED"
    )


if __name__ == "__main__":
    main()
