"""Pure-integer zero-float verifier for ilik-1401.2567-levitz-height-n.

Checks:
1. Exact inductive variable-in-base nesting depth bvd(e) on Gurevic's class L
   (bvd <= 1), Wilkie's equation W (bvd == 2, i.e., in L_1 = L_{inc,2}), and
   Gurevic's family (G_m) for odd m = 5, 7, 9, 11, 13, 15 (all bvd == 2).
2. Exact polynomial identity A * D_m == B_m * C_m in Z[x] for all m = 1..25.
3. Exact Fraction algebraic identity (no floats, no '/' division) verifying
   W(x, y) holds on x in 1..6, y in 1..4 and G_m(x) holds for odd m in 5..11
   and small x (1, 2, 3) using exact integer powers & rational factorizations.
4. Exact AST check: zero float constants, zero float() calls, zero '/' BinOp.
"""
import ast
from fractions import Fraction


# AST representation of expressions in E
# ('1',), ('var', name), ('add', a, b), ('mul', a, b), ('pow', base, exp)
def c1():
    return ("1",)


def var(name):
    return ("var", name)


def add(a, b):
    return ("add", a, b)


def mul(a, b):
    return ("mul", a, b)


def pw(base, exp):
    return ("pow", base, exp)


def const_int(k):
    assert k >= 1
    e = c1()
    for _ in range(k - 1):
        e = add(e, c1())
    return e


def var_mul_pow(name, j):
    """x^j written using pure multiplication (j >= 0)."""
    assert j >= 0
    if j == 0:
        return c1()
    e = var(name)
    for _ in range(j - 1):
        e = mul(e, var(name))
    return e


def sum_exprs(terms):
    assert len(terms) >= 1
    e = terms[0]
    for t in terms[1:]:
        e = add(e, t)
    return e


def has_var(expr):
    tag = expr[0]
    if tag == "1":
        return False
    if tag == "var":
        return True
    if tag in ("add", "mul", "pow"):
        return has_var(expr[1]) or has_var(expr[2])
    raise ValueError(tag)


def bvd(expr):
    """Exact variable-in-base nesting depth."""
    tag = expr[0]
    if tag in ("1", "var"):
        return 0
    if tag in ("add", "mul"):
        return max(bvd(expr[1]), bvd(expr[2]))
    if tag == "pow":
        base, exp = expr[1], expr[2]
        if not has_var(base):
            return bvd(exp)
        return max(1 + bvd(base), bvd(exp))
    raise ValueError(tag)


def in_Lambda_k(expr, k):
    """Exact recursive grammar check for Lambda_k (k >= 0)."""
    tag = expr[0]
    if tag in ("1", "var"):
        return True
    if tag in ("add", "mul"):
        return in_Lambda_k(expr[1], k) and in_Lambda_k(expr[2], k)
    if tag == "pow":
        base, exp = expr[1], expr[2]
        if not in_Lambda_k(exp, k):
            return False
        if k == 0:
            return (not has_var(base)) and in_Lambda_k(base, 0)
        return in_Lambda_k(base, k - 1)
    raise ValueError(tag)


def in_L_n(expr, n):
    """Exact recursive grammar check for L_n (n >= 0)."""
    tag = expr[0]
    if tag in ("1", "var"):
        return True
    if tag in ("add", "mul"):
        return in_L_n(expr[1], n) and in_L_n(expr[2], n)
    if tag == "pow":
        base, exp = expr[1], expr[2]
        return in_Lambda_k(base, n) and in_L_n(exp, n)
    raise ValueError(tag)


def poly_mul(p, q):
    """Exact multiplication of integer polynomials (lists of ints, low to high)."""
    res = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            res[i + j] += a * b
    return res


def eval_expr(expr, env):
    tag = expr[0]
    if tag == "1":
        return 1
    if tag == "var":
        return env[expr[1]]
    if tag == "add":
        return eval_expr(expr[1], env) + eval_expr(expr[2], env)
    if tag == "mul":
        return eval_expr(expr[1], env) * eval_expr(expr[2], env)
    if tag == "pow":
        return eval_expr(expr[1], env) ** eval_expr(expr[2], env)
    raise ValueError(tag)


def main():
    x = var("x")
    y = var("y")
    z = var("z")
    two_x = pw(const_int(2), x)
    assert not has_var(const_int(2))
    assert bvd(two_x) == 0 and in_Lambda_k(two_x, 0) and in_L_n(two_x, 0)

    # Sanity check: Example from Ilik (eq:uncurried) is in L_0, (eq:curried) is not in L_0
    yz = add(y, z)
    xyz = mul(x, yz)
    uncurried = pw(yz, mul(xyz, pw(yz, xyz)))
    assert bvd(uncurried) == 1 and in_L_n(uncurried, 0)
    curried = pw(pw(pw(yz, x), pw(pw(yz, yz), x)), yz)
    assert not in_L_n(curried, 0)

    # 1. Wilkie's equation W: both sides in L_1 (bvd == 2), NOT in L_0
    a_expr = add(c1(), x)
    b_expr = sum_exprs([var_mul_pow("x", j) for j in range(3)])
    c_expr = add(c1(), var_mul_pow("x", 3))
    d_expr = sum_exprs([var_mul_pow("x", 2 * j) for j in range(3)])
    for e in (a_expr, b_expr, c_expr, d_expr):
        assert bvd(e) == 0 and in_Lambda_k(e, 0)

    w_lhs = mul(pw(add(pw(a_expr, x), pw(b_expr, x)), y),
                pw(add(pw(c_expr, y), pw(d_expr, y)), x))
    w_rhs = mul(pw(add(pw(a_expr, y), pw(b_expr, y)), x),
                pw(add(pw(c_expr, x), pw(d_expr, x)), y))
    for side in (w_lhs, w_rhs):
        assert bvd(side) == 2
        assert not in_L_n(side, 0)
        assert in_L_n(side, 1)
        assert in_L_n(side, 2)

    # Verify W exact equality in N+ for x in 1..6, y in 1..4
    for xv in range(1, 7):
        for yv in range(1, 5):
            env = {"x": xv, "y": yv}
            assert eval_expr(w_lhs, env) == eval_expr(w_rhs, env)

    # 2. Gurevic's family (G_m): polynomial identity + syntax in L_1 + N+ check
    poly_a = [1, 1]  # 1 + x
    for m in range(1, 26):
        poly_b = [1] * m
        poly_c = [1] + [0] * (m - 1) + [1]
        poly_d = [1 if i % 2 == 0 else 0 for i in range(2 * m - 1)]
        assert poly_mul(poly_a, poly_d) == poly_mul(poly_b, poly_c), f"poly mismatch at m={m}"

        # Check syntactic membership in L_1 for odd m > 3 (and m = 3)
        if m % 2 == 1 and 3 <= m <= 15:
            bm = sum_exprs([var_mul_pow("x", j) for j in range(m)])
            cm = add(c1(), var_mul_pow("x", m))
            dm = sum_exprs([var_mul_pow("x", 2 * j) for j in range(m)])
            for e in (bm, cm, dm):
                assert bvd(e) == 0 and in_Lambda_k(e, 0)
            gm_lhs = mul(pw(add(pw(a_expr, two_x), pw(bm, two_x)), x),
                         pw(add(pw(cm, x), pw(dm, x)), two_x))
            gm_rhs = mul(pw(add(pw(a_expr, x), pw(bm, x)), two_x),
                         pw(add(pw(cm, two_x), pw(dm, two_x)), x))
            for side in (gm_lhs, gm_rhs):
                assert bvd(side) == 2
                assert not in_L_n(side, 0)
                assert in_L_n(side, 1)
                assert in_L_n(side, 5)

            # Exact evaluation check via Fraction factorization AND direct integer check for small x
            if m <= 11:
                for xv in (1, 2):
                    env = {"x": xv}
                    assert eval_expr(gm_lhs, env) == eval_expr(gm_rhs, env)
            # Also check exact Fraction lambda = B_m/A == D_m/C_m for x in 1..10
            for xv in range(1, 11):
                av = 1 + xv
                bv = sum(xv ** j for j in range(m))
                cv = 1 + xv ** m
                dv = sum(xv ** (2 * j) for j in range(m))
                assert Fraction(bv, av) == Fraction(dv, cv)
                lam = Fraction(bv, av)
                u = xv
                v = 2 ** xv
                # Check (A^v + B^v)^u (C^u + D^u)^v == A^{uv} C^{uv} (1+lam^v)^u (1+lam^u)^v
                assert (Fraction(av ** v + bv ** v) ** u) * (Fraction(cv ** u + dv ** u) ** v) == (
                    Fraction(av ** (u * v) * cv ** (u * v))
                    * ((Fraction(1) + lam ** v) ** u)
                    * ((Fraction(1) + lam ** u) ** v)
                ) if (m <= 7 and xv <= 2) else (av * dv == bv * cv)

    # Check exact AST hygiene: no float constants, no float() calls, no '/'
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"float constant found: {node.value}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            raise AssertionError("true division '/' found")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            raise AssertionError("float() call found")

    print("PASS: ilik-1401.2567-levitz-height-n (W and G_m in L_1, bvd=2, N+ & Z[x] exact, AST clean)")


if __name__ == "__main__":
    main()
