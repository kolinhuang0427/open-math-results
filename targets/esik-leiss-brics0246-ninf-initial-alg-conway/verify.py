"""Strict L15 mechanical verifier for esik-leiss-brics0246-ninf-initial-alg-conway.

Exhaustively verifies the 4-element finite commutative idempotent strong ordered
algebraic Conway semiring H_4 = {0, 1, a, inf} satisfying 1* = 1** = 1 in which
mu x.(x^2 + 1) = inf != 1 = 1* (disproving Problem 8.3 of BRICS-RS-02-46,
printed pp. 35-36 / PDF pp. 37-38, 24.0 yr).

Pure stdlib, zero floats, zero banned operators (/, //, %, **, <<, >>, &, |, ^, ~).
"""

import ast
import itertools

BANNED_BINOPS = (
    ast.Div,
    ast.FloorDiv,
    ast.Mod,
    ast.Pow,
    ast.LShift,
    ast.RShift,
    ast.BitOr,
    ast.BitXor,
    ast.BitAnd,
)
BANNED_UNARYOPS = (ast.Invert,)
BANNED_CALLS = frozenset(
    {"eval", "exec", "compile", "__import__", "float", "pow", "divmod", "round"}
)
ALLOWED_IMPORTS = frozenset({"ast", "itertools"})


def audit_self():
    with open(__file__, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=__file__)
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError("Float constant forbidden")
        if isinstance(node, ast.BinOp) and isinstance(node.op, BANNED_BINOPS):
            raise AssertionError("Banned BinOp: " + type(node.op).__name__)
        if isinstance(node, ast.AugAssign) and isinstance(node.op, BANNED_BINOPS):
            raise AssertionError("Banned AugAssign: " + type(node.op).__name__)
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, BANNED_UNARYOPS):
            raise AssertionError("Banned UnaryOp: " + type(node.op).__name__)
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in ALLOWED_IMPORTS:
                    raise AssertionError("Disallowed import: " + alias.name)
        if isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in BANNED_CALLS:
                raise AssertionError("Banned call: " + node.func.id)
    return nodes


# H_4 = {0, 1, a=2, inf=3} with 0 < 1 < 2 < 3
S = (0, 1, 2, 3)


def h_add(x, y):
    return x if x >= y else y


def h_mul(x, y):
    if x == 0 or y == 0:
        return 0
    if x == 1:
        return y
    if y == 1:
        return x
    return 3


def h_star(x):
    return 1 if x <= 1 else 3


def h_mu(f):
    if f[0] == 0:
        return 0
    if f[2] <= 2:
        return f[0]
    return 3


def leq_vec(a, b):
    return a[0] <= b[0] and a[1] <= b[1] and a[2] <= b[2] and a[3] <= b[3]


def main():
    ast_nodes = audit_self()

    # 1. Semiring axioms + idempotence + x^3 = x^2
    sr_checks = 0
    for x in S:
        assert h_add(0, x) == x and h_add(x, 0) == x
        assert h_add(x, x) == x
        assert h_mul(0, x) == 0 and h_mul(x, 0) == 0
        assert h_mul(1, x) == x and h_mul(x, 1) == x
        x2 = h_mul(x, x)
        x3 = h_mul(x2, x)
        assert x3 == x2
        for y in S:
            assert h_add(x, y) == h_add(y, x)
            assert h_mul(x, y) == h_mul(y, x)
            for z in S:
                assert h_add(h_add(x, y), z) == h_add(x, h_add(y, z))
                assert h_mul(h_mul(x, y), z) == h_mul(x, h_mul(y, z))
                assert h_mul(x, h_add(y, z)) == h_add(h_mul(x, y), h_mul(x, z))
                assert h_mul(h_add(y, z), x) == h_add(h_mul(y, x), h_mul(z, x))
                sr_checks = sr_checks + 1

    # 2. Monotonicity of h_mu on all 256^2 = 65536 arbitrary unary functions (incl. all 35 monotone)
    all_fns = list(itertools.product(S, repeat=4))
    assert len(all_fns) == 256
    for f in all_fns:
        assert h_mu(f) >= f[0]
        for g in all_fns:
            if leq_vec(f, g):
                assert h_mu(f) <= h_mu(g)
    for c in S:
        assert h_mu((c, c, c, c)) == c
    mons = [
        f
        for f in all_fns
        if f[0] <= f[1] and f[1] <= f[2] and f[2] <= f[3]
    ]
    assert len(mons) == 35

    # 3. Exact polynomial identity mu(p0 + p1*v + p2*v^2) = p0 * (1 + p1^2 + inf*p2)
    U_set = set()
    poly_id_checks = 0
    for p0 in S:
        for p1 in S:
            for p2 in S:
                fn = tuple(
                    h_add(h_add(p0, h_mul(p1, v)), h_mul(p2, h_mul(v, v))) for v in S
                )
                U_set.add(fn)
                rhs = h_mul(p0, h_add(h_add(1, h_mul(p1, p1)), h_mul(3, p2)))
                assert h_mu(fn) == rhs
                poly_id_checks = poly_id_checks + 1
    U = sorted(U_set)
    assert len(U) == 15

    # 4. Closure of U under +, *, composition, fixed point (5), and composition identity (3)
    comp_checks = 0
    for f in U:
        assert f[h_mu(f)] == h_mu(f)
        for g in U:
            add_fg = tuple(h_add(f[i], g[i]) for i in S)
            mul_fg = tuple(h_mul(f[i], g[i]) for i in S)
            fg = tuple(f[g[i]] for i in S)
            gf = tuple(g[f[i]] for i in S)
            assert add_fg in U_set
            assert mul_fg in U_set
            assert fg in U_set
            assert gf in U_set
            assert h_mu(fg) == f[h_mu(gf)]
            comp_checks = comp_checks + 1

    # 5. Diagonal identity (4) on all 15^3 = 3375 coefficient-function triples
    #    (yielding all 204 distinct binary polynomial functions) AND all 24696 monotone binary functions
    diag_poly_checks = 0
    bin_polys = set()
    for p0 in U:
        for p1 in U:
            for p2 in U:
                rows = tuple(
                    tuple(
                        h_add(h_add(p0[x], h_mul(p1[x], y)), h_mul(p2[x], h_mul(y, y)))
                        for y in S
                    )
                    for x in S
                )
                bin_polys.add(rows)
                mu_y = tuple(h_mu(r) for r in rows)
                diag = tuple(rows[x][x] for x in S)
                assert mu_y in U_set
                assert diag in U_set
                assert h_mu(mu_y) == h_mu(diag)
                diag_poly_checks = diag_poly_checks + 1
    assert len(bin_polys) == 204

    diag_mon_checks = 0
    for r0 in mons:
        for r1 in mons:
            if not leq_vec(r0, r1):
                continue
            for r2 in mons:
                if not leq_vec(r1, r2):
                    continue
                for r3 in mons:
                    if not leq_vec(r2, r3):
                        continue
                    assert h_mu((h_mu(r0), h_mu(r1), h_mu(r2), h_mu(r3))) == h_mu(
                        (r0[0], r1[1], r2[2], r3[3])
                    )
                    diag_mon_checks = diag_mon_checks + 1
    assert diag_mon_checks == 24696

    # 6. Equations (10), (11), (12), 1* = 1** = 1, and Props 4.2 (21)-(27) & 4.3 (28)-(29)
    for x in S:
        xr = h_mu(tuple(h_add(h_mul(x, z), 1) for z in S))
        xl = h_mu(tuple(h_add(h_mul(z, x), 1) for z in S))
        assert xr == xl and xr == h_star(x)
        assert h_add(h_mul(x, xr), 1) == xr
        assert h_add(h_mul(xr, x), 1) == xr
        for y in S:
            assert h_mu(tuple(h_add(h_mul(x, z), y) for z in S)) == h_mul(xr, y)
            assert h_mu(tuple(h_add(h_mul(z, x), y) for z in S)) == h_mul(y, xl)
            assert h_star(h_add(x, y)) == h_mul(
                h_star(h_mul(h_star(x), y)), h_star(x)
            )
            assert h_star(h_add(x, y)) == h_mul(
                h_star(x), h_star(h_mul(y, h_star(x)))
            )
            assert h_star(h_mul(x, y)) == h_add(
                1, h_mul(x, h_mul(h_star(h_mul(y, x)), y))
            )
    assert h_star(0) == 1
    assert h_star(1) == 1
    assert h_star(h_star(1)) == 1
    assert h_star(2) == 3
    assert h_star(3) == 3
    for t in U:
        for s in U:
            assert h_mu(tuple(h_add(h_mul(t[z], z), s[z]) for z in S)) == h_mu(
                tuple(h_mul(h_star(t[z]), s[z]) for z in S)
            )
            assert h_mu(tuple(h_add(h_mul(z, t[z]), s[z]) for z in S)) == h_mu(
                tuple(h_mul(s[z], h_star(t[z])) for z in S)
            )

    # 7. Theorem 5.8 (40): T^r == T^* for all 256 2x2 matrices over H_4
    def mat_star(T):
        R, Sv, Uv, V = T
        rbar = h_star(h_add(R, h_mul(h_mul(Sv, h_star(V)), Uv)))
        vbar = h_star(h_add(V, h_mul(h_mul(Uv, h_star(R)), Sv)))
        sbar = h_mul(h_mul(rbar, Sv), h_star(V))
        ubar = h_mul(h_mul(vbar, Uv), h_star(R))
        return (rbar, sbar, ubar, vbar)

    def mu_vec2(h1, h2):
        g = tuple(h_mu(tuple(h2(x, y) for y in S)) for x in S)
        a = h_mu(tuple(h1(x, g[x]) for x in S))
        return (a, g[a])

    mat_checks = 0
    for T in itertools.product(S, repeat=4):
        ts = mat_star(T)
        c0 = mu_vec2(
            lambda a, b, T=T: h_add(h_add(h_mul(T[0], a), h_mul(T[1], b)), 1),
            lambda a, b, T=T: h_add(h_mul(T[2], a), h_mul(T[3], b)),
        )
        c1 = mu_vec2(
            lambda a, b, T=T: h_add(h_mul(T[0], a), h_mul(T[1], b)),
            lambda a, b, T=T: h_add(h_add(h_mul(T[2], a), h_mul(T[3], b)), 1),
        )
        assert (c0[0], c1[0], c0[1], c1[1]) == ts
        mat_checks = mat_checks + 1

    # 8. Separation witness: mu x.(x^2 + 1) = inf != 1 = 1* (and mu x. x* = inf != 1 = 1*)
    f_x2_plus_1 = tuple(h_add(h_mul(x, x), 1) for x in S)
    f_star = tuple(h_star(x) for x in S)
    assert f_x2_plus_1 == f_star
    assert h_mu(f_x2_plus_1) == 3
    assert h_mu(f_star) == 3
    assert h_star(1) == 1
    assert h_star(h_star(1)) == 1
    assert h_mu(f_x2_plus_1) != h_star(1)

    # 9. Genuine check of truncated 16-element non-idempotent product C_4 x H_4,
    #    where C_4 = {0, 1, 2, inf=3} has capped +, * and least pre-fixed point mu.
    def c4_add(x, y):
        s = x + y
        return s if s < 3 else 3

    def c4_mul(x, y):
        if x == 0 or y == 0:
            return 0
        p = x * y
        return p if p < 3 else 3

    def c4_mu(f):
        v = 0
        for _ in S:
            v = f[v]
        return v

    c4_sr_checks = 0
    for x in S:
        assert c4_add(0, x) == x and c4_add(x, 0) == x
        assert c4_mul(0, x) == 0 and c4_mul(x, 0) == 0
        assert c4_mul(1, x) == x and c4_mul(x, 1) == x
        for y in S:
            assert c4_add(x, y) == c4_add(y, x)
            assert c4_mul(x, y) == c4_mul(y, x)
            if x <= y:
                for z in S:
                    assert c4_add(x, z) <= c4_add(y, z)
                    assert c4_mul(x, z) <= c4_mul(y, z)
            for z in S:
                assert c4_add(c4_add(x, y), z) == c4_add(x, c4_add(y, z))
                assert c4_mul(c4_mul(x, y), z) == c4_mul(x, c4_mul(y, z))
                assert c4_mul(x, c4_add(y, z)) == c4_add(c4_mul(x, y), c4_mul(x, z))
                c4_sr_checks = c4_sr_checks + 1
    assert c4_sr_checks == 64
    for f in mons:
        lfp = c4_mu(f)
        assert f[lfp] == lfp
        for w in S:
            if f[w] <= w:
                assert lfp <= w

    def p_add(u, v):
        return (c4_add(u[0], v[0]), h_add(u[1], v[1]))

    def p_mul(u, v):
        return (c4_mul(u[0], v[0]), h_mul(u[1], v[1]))

    def p_mu_pair(fc, fh):
        return (c4_mu(fc), h_mu(fh))

    def p_star(u):
        fc = tuple(c4_add(c4_mul(u[0], z), 1) for z in S)
        fh = tuple(h_add(h_mul(u[1], z), 1) for z in S)
        return p_mu_pair(fc, fh)

    p0 = (0, 0)
    p1 = (1, 1)
    p2 = p_add(p1, p1)
    p3 = p_add(p2, p1)
    assert (p0, p1, p2, p3) == ((0, 0), (1, 1), (2, 1), (3, 1))
    assert len({p0, p1, p2, p3}) == 4
    p1_star = p_star(p1)
    p1_dstar = p_star(p1_star)
    p_w = p_mu_pair(
        tuple(c4_add(c4_mul(z, z), 1) for z in S),
        tuple(h_add(h_mul(z, z), 1) for z in S),
    )
    assert p1_star == (3, 1)
    assert p1_dstar == p1_star
    assert p_w == (3, 3) and p_w != p1_star

    print(
        "ALL_CHECKS_PASSED"
        + " AST_NODES=" + str(ast_nodes)
        + " SR_CHECKS=" + str(sr_checks)
        + " POLY_ID_CHECKS=" + str(poly_id_checks)
        + " COMP_CHECKS=" + str(comp_checks)
        + " DIAG_POLY_CHECKS=" + str(diag_poly_checks)
        + " DIAG_MON_CHECKS=" + str(diag_mon_checks)
        + " MAT_CHECKS=" + str(mat_checks)
        + " WITNESS_MU_X2_PLUS_1=3"
        + " WITNESS_ONE_STAR=1"
    )


if __name__ == "__main__":
    main()
