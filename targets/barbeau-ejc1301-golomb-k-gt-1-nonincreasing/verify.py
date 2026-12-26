"""Pure-integer verification for Barbeau-Chew-Tanny (1997), p. 10 (k >= 2).

Checks:
1. Self-audit: AST uses only pure-integer arithmetic (no floats, no /, //,
   %, **, pow, divmod, round, or complex; AugAssign ops checked too;
   imports restricted to ast and pathlib).
2. Exact integer computation of f_k(n) = floor(n * rho) where
   rho = (2 - k + sqrt(k^2 + 4)) / 2, via binary search comparing
   (2m + n(k-2))^2 < n^2(k^2 + 4) < (2m + 2 + n(k-2))^2.
3. Exact verification of Lemma 1 (initial values f_k(1)=1, f_k(2)=2,
   differences in {1,2}, two-step <= 3, g_k gaps >= k+1 >= 3,
   f_k(g_k(n)) = 2*f_k(n) + k*n) for k = 2..8 and n = 1..200.
4. Exact integer verification of the settlement index J_k satisfying
   3 * (2 - rho)^J < 1, using exact expansion of (k + 2 - sqrt(k^2+4))^J
   in Z[sqrt(k^2+4)], for k = 2..8.
5. Exact verification of Lemma 2 and Theorem 1 for the first m = 1..3 seeds
   of k = 2..5 (and m = 1..2 for k = 6..8):
   - strict ordering of u_{m,j} (0 <= j <= J_k) and separation by x_{m+1}, u_m-1;
   - error bounds -3 < delta_{m,j} < 0 in Z[sqrt(k^2+4)] (via exact squares);
   - settlement v_{m,j} == f_k(u_{m,j}) for j = J_k..J_k+3;
   - u_{m,j} not in I_k whenever v_{m,j} != f_k(u_{m,j});
   - exact decrease b(u_m) == b(u_m - 1) - 1;
   - full verification of b(b(n) + k*n) == 2*b(n) + k*n for all n in [1..2000]
     for k = 2..5 (and n in [1..1000] for k = 6..8).
"""

import ast
import pathlib


def ast_self_audit() -> None:
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)
    allowed_imports = {"ast", "pathlib"}
    forbidden_names = {"pow", "divmod", "float", "round", "complex"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"Disallowed import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError(f"Disallowed from-import: {node.module}")
        elif isinstance(node, ast.AugAssign) and isinstance(
            node.op, (ast.Div, ast.FloorDiv, ast.Mod, ast.Pow)
        ):
            raise AssertionError(f"Disallowed augassign op: {type(node.op).__name__}")
        elif isinstance(node, (ast.Div, ast.FloorDiv, ast.Mod, ast.Pow)):
            raise AssertionError(f"Disallowed operator: {type(node).__name__}")
        elif isinstance(node, ast.Constant) and type(node.value).__name__ in {"float", "complex"}:
            raise AssertionError(f"Disallowed constant: {node.value!r}")
        elif isinstance(node, ast.Name) and node.id in forbidden_names:
            raise AssertionError(f"Disallowed name: {node.id}")
    print("AST_SELF_AUDIT=PASS")


def f_beatty(k: int, n: int) -> int:
    """Exact floor(n * rho) where rho = (2 - k + sqrt(k^2 + 4)) / 2, k >= 2."""
    d_disc = k * k + 4
    rhs = n * n * d_disc
    lo = n
    hi = 2 * n
    while lo < hi:
        mid = lo + ((hi - lo + 1) >> 1)
        lhs = 2 * mid + n * (k - 2)
        if lhs * lhs < rhs:
            lo = mid
        else:
            hi = mid - 1
    # Confirm strict bracket (irrationality of rho)
    l_ok = 2 * lo + n * (k - 2)
    r_ok = 2 * (lo + 1) + n * (k - 2)
    assert l_ok > 0 and l_ok * l_ok < rhs < r_ok * r_ok
    return lo


def g_succ(k: int, x: int) -> int:
    return k * x + f_beatty(k, x)


def in_image_gk(k: int, val: int) -> bool:
    """Exact test whether val == g_k(x) for some integer x >= 1."""
    lo = 1
    hi = val
    while lo < hi:
        mid = lo + ((hi - lo) >> 1)
        if g_succ(k, mid) < val:
            lo = mid + 1
        else:
            hi = mid
    return g_succ(k, lo) == val


def find_J(k: int) -> int:
    """Least J >= 1 such that 3 * (2 - rho)^J < 1.

    Note 2 * (2 - rho) = (k + 2) - sqrt(k^2 + 4). We maintain
    (k + 2 - sqrt(D))^j = a - b * sqrt(D) with integers a, b > 0, and test
    3 * (a - b * sqrt(D)) < 2^j, i.e., 3*a - 2^j < 3*b*sqrt(D).
    """
    d_disc = k * k + 4
    a = 1
    b = 0
    two_j = 1
    for j in range(1, 50):
        # Multiply (a - b*sqrt(D)) by ((k+2) - sqrt(D))
        na = a * (k + 2) + b * d_disc
        nb = a + b * (k + 2)
        a, b = na, nb
        two_j = two_j * 2
        lhs = 3 * a - two_j
        if lhs < 0:
            return j
        if lhs * lhs < 9 * b * b * d_disc:
            return j
    raise AssertionError(f"J not found for k={k}")


def check_delta_bounds(k: int, u: int, v: int, upper_bound: int) -> None:
    """Verify exact inequality upper_bound < v - rho * u < 0 (upper_bound in {-3, -1})."""
    # v - rho * u = (2*v + (k-2)*u - u*sqrt(D)) / 2
    d_disc = k * k + 4
    rhs = u * u * d_disc
    s_top = 2 * v + (k - 2) * u
    # v - rho*u < 0  <=>  s_top < u*sqrt(D)
    assert s_top < 0 or s_top * s_top < rhs, (k, u, v)
    # v - rho*u > upper_bound  <=>  s_top - 2*upper_bound > u*sqrt(D)
    s_bot = s_top - 2 * upper_bound
    assert s_bot > 0 and s_bot * s_bot > rhs, (k, u, v, upper_bound)


def check_delta_lt_minus_one(k: int, u: int, v: int) -> bool:
    d_disc = k * k + 4
    s = 2 * (v + 1) + (k - 2) * u
    if s <= 0:
        return True
    return s * s < u * u * d_disc


def test_lemma1() -> None:
    for k in range(2, 9):
        assert (k + 1) * (k + 1) > k * k + 4 > k * k
        assert f_beatty(k, 1) == 1
        assert f_beatty(k, 2) == 2
        for n in range(1, 201):
            fn = f_beatty(k, n)
            fn1 = f_beatty(k, n + 1)
            fn2 = f_beatty(k, n + 2)
            assert fn >= n
            assert fn1 - fn in (1, 2)
            assert fn2 - fn <= 3
            gn = g_succ(k, n)
            gn1 = g_succ(k, n + 1)
            assert gn1 - gn >= k + 1 and gn1 - gn >= 3
            assert gn > n
            assert f_beatty(k, gn) == 2 * fn + k * n
    print("LEMMA1_OK k=2..8 n=1..200")


def test_k(k: int, num_seeds: int, check_recurrence_n: int) -> None:
    j_settle = find_J(k)
    x = 2
    overrides: dict[int, int] = {}
    prev_end = 1
    seeds: list[tuple[int, int]] = []
    for _ in range(num_seeds):
        wm = g_succ(k, x) + 1
        if f_beatty(k, wm) - f_beatty(k, wm - 1) == 1:
            um = wm
        else:
            um = wm + 1
            assert f_beatty(k, um) - f_beatty(k, um - 1) == 1
        vm = f_beatty(k, um) - 2
        assert um >= 7 and vm >= 5
        assert prev_end < x < g_succ(k, x) <= um - 1 < um
        assert not in_image_gk(k, um)
        seeds.append((um, vm))

        u_cur, v_cur = um, vm
        for j in range(j_settle + 4):
            assert u_cur >= 7 and v_cur >= 5
            check_delta_bounds(k, u_cur, v_cur, -3)
            fu = f_beatty(k, u_cur)
            if j <= j_settle:
                assert u_cur not in overrides, (k, u_cur, j)
                overrides[u_cur] = v_cur
            if j >= j_settle:
                check_delta_bounds(k, u_cur, v_cur, -1)
                assert v_cur == fu, (k, um, j, u_cur, v_cur, fu)
                if u_cur in overrides:
                    assert overrides[u_cur] == fu
            else:
                if v_cur != fu:
                    assert check_delta_lt_minus_one(k, u_cur, v_cur)
                    assert not in_image_gk(k, u_cur), (k, um, j, u_cur)
                if j >= 1 and v_cur != fu:
                    # Verify exact sandwich g_k(u_{j-1}-1) < u_j < g_k(u_{j-1})
                    assert g_succ(k, u_prev - 1) < u_cur < g_succ(k, u_prev)
            if j == j_settle:
                prev_end = u_cur
                x = u_cur + 1
            u_prev = u_cur
            u_cur, v_cur = k * u_cur + v_cur, k * u_cur + 2 * v_cur

    def b_val(n: int) -> int:
        if n in overrides:
            return overrides[n]
        return f_beatty(k, n)

    assert b_val(1) == 1 and b_val(2) == 2
    for um, vm in seeds:
        assert (um - 1) not in overrides
        assert b_val(um) == vm
        assert b_val(um - 1) == f_beatty(k, um - 1)
        assert b_val(um) == b_val(um - 1) - 1

    # Verify (1) for all n in [1..check_recurrence_n] (covering every non-settled
    # override and surrounding g_k points)!
    for n in range(1, check_recurrence_n + 1):
        bn = b_val(n)
        nxt = bn + k * n
        assert b_val(nxt) == 2 * bn + k * n, (k, n, bn, nxt, b_val(nxt))

    print(f"K_OK k={k} J={j_settle} seeds={num_seeds} u1={seeds[0][0]} u2={seeds[1][0]} rec_n={check_recurrence_n}")


def main() -> None:
    ast_self_audit()
    test_lemma1()
    for k in range(2, 6):
        test_k(k, 3, 2000)
    for k in range(6, 9):
        test_k(k, 2, 1000)
    print("ALL_CHECKS=PASS")


if __name__ == "__main__":
    main()
