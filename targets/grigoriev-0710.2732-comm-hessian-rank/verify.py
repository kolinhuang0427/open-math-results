"""Pure-integer zero-float verifier for the disproof of Grigoriev (2007)
arXiv:0710.2732v1 §1 p. 3: c(g) cannot be bounded by any function of rk(H(g)).

AST-audited: imports only ast and sys; uses only integer +, -, *
(no /, //, %, **, shifts, bitwise ops, or floats).
"""
import ast
import sys


def ast_audit(path):
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "sys"}
    banned_ops = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.Pow,
        ast.LShift,
        ast.RShift,
        ast.BitOr,
        ast.BitXor,
        ast.BitAnd,
        ast.Invert,
    )
    banned_calls = frozenset(
        {"eval", "exec", "compile", "__import__", "float", "complex", "pow", "divmod", "round"}
    )
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError("Disallowed import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("Disallowed from-import")
        elif isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Float/complex constant disallowed")
        elif isinstance(node, banned_ops):
            raise AssertionError("Banned op: " + type(node).__name__)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in banned_calls:
                raise AssertionError("Banned call: " + node.func.id)


# Sparse multivariate polynomials over Z: dict mapping exponent tuple -> nonzero int coeff.

def p_mon(exps, coeff=1):
    if coeff == 0:
        return {}
    return {exps: coeff}


def p_add(a, b):
    res = dict(a)
    for k, v in b.items():
        nv = res.get(k, 0) + v
        if nv == 0:
            if k in res:
                del res[k]
        else:
            res[k] = nv
    return res


def p_sub(a, b):
    res = dict(a)
    for k, v in b.items():
        nv = res.get(k, 0) - v
        if nv == 0:
            if k in res:
                del res[k]
        else:
            res[k] = nv
    return res


def p_neg(a):
    return {k: -v for k, v in a.items()}


def p_mul(a, b):
    if not a or not b:
        return {}
    res = {}
    for ea, ca in a.items():
        for eb, cb in b.items():
            e = tuple(ea[i] + eb[i] for i in range(len(ea)))
            nv = res.get(e, 0) + ca * cb
            if nv == 0:
                if e in res:
                    del res[e]
            else:
                res[e] = nv
    return res


def p_diff(a, var_idx):
    res = {}
    for e, c in a.items():
        p = e[var_idx]
        if p > 0:
            ne = e[:var_idx] + (p - 1,) + e[var_idx + 1 :]
            nv = res.get(ne, 0) + c * p
            if nv == 0:
                if ne in res:
                    del res[ne]
            else:
                res[ne] = nv
    return res


def p_hasse(a, var_idx, k):
    """Exact Hasse derivative (1/k!) * d^k / dx_{var_idx}^k using pure integer math."""
    res = {}
    for e, c in a.items():
        p = e[var_idx]
        if p >= k:
            # binom(p, k) computed by Pascal's triangle (pure +)
            coef = binom(p, k)
            ne = e[:var_idx] + (p - k,) + e[var_idx + 1 :]
            nv = res.get(ne, 0) + c * coef
            if nv == 0:
                if ne in res:
                    del res[ne]
            else:
                res[ne] = nv
    return res


_BINOM_CACHE = {}


def binom(n, k):
    if k < 0 or k > n:
        return 0
    if k == 0 or k == n:
        return 1
    key = (n, k)
    if key in _BINOM_CACHE:
        return _BINOM_CACHE[key]
    val = binom(n - 1, k - 1) + binom(n - 1, k)
    _BINOM_CACHE[key] = val
    return val


def p_eval(a, vals):
    total = 0
    for e, c in a.items():
        term = c
        for idx, p in enumerate(e):
            if p > 0:
                v = vals[idx]
                for _ in range(p):
                    term = term * v
        total = total + term
    return total


def p_is_zero(a):
    return len(a) == 0


def p_var(num_vars, idx):
    e = [0] * num_vars
    e[idx] = 1
    return {tuple(e): 1}


def p_var_pow(num_vars, idx, power):
    e = [0] * num_vars
    e[idx] = power
    return {tuple(e): 1}


def p_swap_xy(a, n_x, n_y):
    assert n_x == n_y
    return {e[n_x:] + e[:n_x]: c for e, c in a.items()}


def p_compose(P, args):
    """Evaluate polynomial P(args[0], ..., args[m-1]) where args are polynomials."""
    if not P:
        return {}
    n_out = 0
    for arg in args:
        if arg:
            n_out = len(next(iter(arg.keys())))
            break
    zero_exp = tuple([0] * n_out)
    res = {}
    for e, c in P.items():
        term = {zero_exp: c}
        for idx, power in enumerate(e):
            if power > 0:
                base = args[idx]
                for _ in range(power):
                    term = p_mul(term, base)
        res = p_add(res, term)
    return res


def mixed_hessian(g, n_x, n_y):
    """Return n_x x n_y matrix of polynomials d^2 g / (dX_i dY_j)."""
    H = []
    for i in range(n_x):
        row = []
        di = p_diff(g, i)
        for j in range(n_y):
            row.append(p_diff(di, n_x + j))
        H.append(row)
    return H


def det_poly(mat):
    """Laplace expansion determinant for polynomial matrices (pure +, -, *)."""
    n = len(mat)
    if n == 0:
        return {(): 1}
    if n == 1:
        return mat[0][0]
    if n == 2:
        return p_sub(p_mul(mat[0][0], mat[1][1]), p_mul(mat[0][1], mat[1][0]))
    res = {}
    sign = 1
    for col in range(n):
        elem = mat[0][col]
        if elem:
            sub = [row[:col] + row[col + 1 :] for row in mat[1:]]
            d = det_poly(sub)
            if d:
                term = p_mul(elem, d)
                if sign == 1:
                    res = p_add(res, term)
                else:
                    res = p_sub(res, term)
        sign = -sign
    return res


def det_int(mat):
    """Pure-integer determinant via Laplace expansion with zero-skipping (no division!)."""
    n = len(mat)
    if n == 0:
        return 1
    if n == 1:
        return mat[0][0]
    if n == 2:
        return mat[0][0] * mat[1][1] - mat[0][1] * mat[1][0]
    # Pick row with most zeros to keep small n fast
    best_row = 0
    best_zeros = -1
    for r in range(n):
        z = 0
        for val in mat[r]:
            if val == 0:
                z = z + 1
        if z > best_zeros:
            best_zeros = z
            best_row = r
    total = 0
    for col in range(n):
        val = mat[best_row][col]
        if val != 0:
            sub = []
            for r in range(n):
                if r != best_row:
                    sub.append(mat[r][:col] + mat[r][col + 1 :])
            # parity of best_row + col without %
            s = best_row + col
            sign = 1
            while s >= 2:
                s = s - 2
            if s == 1:
                sign = -1
            total = total + sign * val * det_int(sub)
    return total


def eval_mat(mat, vals):
    return [[p_eval(cell, vals) for cell in row] for row in mat]


def submat(mat, rows, cols):
    return [[mat[r][c] for c in cols] for r in rows]


def combos(items, k):
    if k == 0:
        return [[]]
    if len(items) < k:
        return []
    res = []
    for i in range(len(items) - k + 1):
        head = items[i]
        for tail in combos(items[i + 1 :], k - 1):
            res.append([head] + tail)
    return res


def assert_all_minors_zero_poly(mat, k):
    n_r = len(mat)
    n_c = len(mat[0]) if n_r > 0 else 0
    if n_r < k or n_c < k:
        return
    for rs in combos(list(range(n_r)), k):
        for cs in combos(list(range(n_c)), k):
            d = det_poly(submat(mat, rs, cs))
            assert p_is_zero(d), "Nonzero minor of size " + str(k) + " at " + str((rs, cs))


def assert_structural_rank_le(H, keep_rows, keep_cols, bound):
    """Prove rk(H) <= len(keep_rows) + len(keep_cols) by verifying H[i][j] == 0
    whenever i not in keep_rows and j not in keep_cols.
    """
    assert len(keep_rows) + len(keep_cols) <= bound
    rset = set(keep_rows)
    cset = set(keep_cols)
    for i, row in enumerate(H):
        if i in rset:
            continue
        for j, cell in enumerate(row):
            if j in cset:
                continue
            assert p_is_zero(cell), "Expected zero block at " + str((i, j))


def M_X_matrix(g, n_x, y_diff_var, m, x_cols):
    """Entries M[k-1][idx] = (1/k!) * d^{k+1} g / (dX_{x_cols[idx]} dY_{y_diff_var}^k)."""
    M = []
    for k in range(1, m + 1):
        hk = p_hasse(g, y_diff_var, k)
        row = []
        for xi in x_cols:
            row.append(p_diff(hk, xi))
        M.append(row)
    return M


def M_Y_matrix(g, n_x, x_diff_var, m, y_cols):
    """Entries M[k-1][idx] = (1/k!) * d^{k+1} g / (dY_{y_cols[idx]} dX_{x_diff_var}^k)."""
    M = []
    for k in range(1, m + 1):
        hk = p_hasse(g, x_diff_var, k)
        row = []
        for yj in y_cols:
            row.append(p_diff(hk, n_x + yj))
        M.append(row)
    return M


def check_family_1():
    """g_n^{(1)}(X_1, Y_1, ..., Y_n) = sum_{j=1}^n X_1^j Y_j."""
    for n in range(1, 9):
        n_x = 1
        n_y = n
        nv = n_x + n_y
        g = {}
        for j in range(1, n + 1):
            g = p_add(g, p_mul(p_var_pow(nv, 0, j), p_var(nv, 1 + (j - 1))))

        # Verify upper-bound protocol P(a_1, b_1, ..., b_n) == g
        args = [p_var(nv, 0)] + [p_var(nv, 1 + j) for j in range(n)]
        P = {}
        for j in range(1, n + 1):
            P = p_add(P, p_mul(p_var_pow(1 + n, 0, j), p_var(1 + n, j)))
        assert p_compose(P, args) == g

        # Verify H(g) is 1 x n with entry (0, j-1) = j * X_1^{j-1}, rank = 1
        H = mixed_hessian(g, n_x, n_y)
        assert len(H) == 1 and len(H[0]) == n
        assert p_eval(H[0][0], [0] * nv) == 1
        for j in range(1, n + 1):
            expected = {}
            e = [0] * nv
            e[0] = j - 1
            expected[tuple(e)] = j
            assert H[0][j - 1] == expected

        # Verify M_X (1x1) nonzero and M_Y (nxn) upper triangular with 1s on diag
        MX = M_X_matrix(g, n_x, 1, 1, [0])
        assert not p_is_zero(MX[0][0])
        MY = M_Y_matrix(g, n_x, 0, n, list(range(n)))
        assert det_int(eval_mat(MY, [0] * nv)) == 1
        for r in range(n):
            for c in range(n):
                if r > c:
                    assert p_is_zero(MY[r][c])
                elif r == c:
                    assert MY[r][c] == {tuple([0] * nv): 1}
        if n <= 6:
            assert det_poly(MY) == {tuple([0] * nv): 1}


def build_g_n(n):
    nv = n + n
    g = p_mul(p_var(nv, 0), p_var(nv, n))
    for i in range(2, n + 1):
        g = p_add(g, p_mul(p_var(nv, i - 1), p_var_pow(nv, n, i)))
    for j in range(2, n + 1):
        g = p_add(g, p_mul(p_var_pow(nv, 0, j), p_var(nv, n + j - 1)))
    return g


def check_family_2():
    """g_n(X, Y) = X_1 Y_1 + sum_{i=2}^n X_i Y_1^i + sum_{j=2}^n X_1^j Y_j."""
    for n in range(2, 9):
        nv = n + n
        g = build_g_n(n)
        assert p_swap_xy(g, n, n) == g

        # Upper-bound protocol check
        args = [p_var(nv, k) for k in range(nv)]
        assert p_compose(g, args) == g

        # Mixed Hessian rank == 2
        H = mixed_hessian(g, n, n)
        assert_structural_rank_le(H, [0], [0], 2)
        if n <= 5:
            assert_all_minors_zero_poly(H, 3)
        # Top-left 2x2 minor == -4 X_1 Y_1
        m2 = det_poly(submat(H, [0, 1], [0, 1]))
        expected_m2 = p_neg(p_mul(p_mon(tuple([0] * nv), 4), p_mul(p_var(nv, 0), p_var(nv, n))))
        assert m2 == expected_m2
        # Pointwise witness
        pt = [1] + [2 + i for i in range(n - 1)] + [3] + [5 + j for j in range(n - 1)]
        assert p_eval(m2, pt) == -12

        # Check exact matrix entries of H
        assert H[0][0] == {tuple([0] * nv): 1}
        for j in range(2, n + 1):
            e = [0] * nv
            e[0] = j - 1
            assert H[0][j - 1] == {tuple(e): j}
        for i in range(2, n + 1):
            e = [0] * nv
            e[n] = i - 1
            assert H[i - 1][0] == {tuple(e): i}

        # Check M_X is upper triangular with 1s on diagonal
        MX = M_X_matrix(g, n, n, n, list(range(n)))
        for r in range(n):
            for c in range(n):
                if r > c:
                    assert p_is_zero(MX[r][c])
                elif r == c:
                    assert MX[r][c] == {tuple([0] * nv): 1}
                else:
                    # 0 <= r < c (so c >= 1): expect binom(c+1, r+1) * Y_1^{c-r}
                    e = [0] * nv
                    e[n] = c - r
                    assert MX[r][c] == {tuple(e): binom(c + 1, r + 1)}
        assert det_int(eval_mat(MX, pt)) == 1
        assert det_int(eval_mat(MX, [0] * nv)) == 1
        if n <= 5:
            assert det_poly(MX) == {tuple([0] * nv): 1}

        # Check M_Y via symmetry
        MY = M_Y_matrix(g, n, 0, n, list(range(n)))
        assert det_int(eval_mat(MY, pt)) == 1

        # Sanity check chain rule on a nontrivial nonlinear invertible polynomial rep for n = 3:
        # a_1 = X_1, a_2 = X_2 + X_1^2, a_3 = X_3 + X_1 X_2
        # b_1 = Y_1, b_2 = Y_2 + Y_1^2, b_3 = Y_3 + Y_1 Y_2
        if n == 3:
            a1 = p_var(6, 0)
            a2 = p_add(p_var(6, 1), p_var_pow(6, 0, 2))
            a3 = p_add(p_var(6, 2), p_mul(p_var(6, 0), p_var(6, 1)))
            b1 = p_var(6, 3)
            b2 = p_add(p_var(6, 4), p_var_pow(6, 3, 2))
            b3 = p_add(p_var(6, 5), p_mul(p_var(6, 3), p_var(6, 4)))
            # Invert in (u_1, u_2, u_3, v_1, v_2, v_3)
            u1, u2, u3 = p_var(6, 0), p_var(6, 1), p_var(6, 2)
            v1, v2, v3 = p_var(6, 3), p_var(6, 4), p_var(6, 5)
            ix1 = u1
            ix2 = p_sub(u2, p_var_pow(6, 0, 2))
            ix3 = p_sub(u3, p_mul(ix1, ix2))
            iy1 = v1
            iy2 = p_sub(v2, p_var_pow(6, 3, 2))
            iy3 = p_sub(v3, p_mul(iy1, iy2))
            P = p_compose(g, [ix1, ix2, ix3, iy1, iy2, iy3])
            assert p_compose(P, [a1, a2, a3, b1, b2, b3]) == g
            # Q(u_1, u_2, u_3, t) in 4 vars (indices 0, 1, 2 = u, index 3 = t = Y_1)
            y2_0, y3_0 = pt[4], pt[5]
            t_var = p_var(4, 3)
            tb1 = t_var
            tb2 = p_add(p_mon((0, 0, 0, 0), y2_0), p_var_pow(4, 3, 2))
            tb3 = p_add(p_mon((0, 0, 0, 0), y3_0), p_mul(t_var, p_mon((0, 0, 0, 0), y2_0)))
            Q = p_compose(P, [p_var(4, 0), p_var(4, 1), p_var(4, 2), tb1, tb2, tb3])
            a_list = [a1, a2, a3]
            u0 = [p_eval(ak, pt) for ak in a_list]
            ut0 = u0 + [pt[3]]
            A = []
            for k in range(1, 4):
                qk = p_hasse(Q, 3, k)
                A.append([p_eval(p_diff(qk, l_idx), ut0) for l_idx in range(3)])
            B = [[p_eval(p_diff(a_list[l_idx], i_idx), pt) for i_idx in range(3)] for l_idx in range(3)]
            assert B != [[1 if r == c else 0 for c in range(3)] for r in range(3)]
            MX_val = eval_mat(MX, pt)
            prod = [
                [sum(A[r][k] * B[k][c] for k in range(3)) for c in range(3)]
                for r in range(3)
            ]
            assert prod == MX_val


def check_family_3():
    """g_{n, r} = g_{n-r+2}(X_1..X_{m0}, Y_1..Y_{m0}) + sum_{t=m0+1}^n X_t Y_t."""
    for r in range(2, 6):
        for n in range(r, r + 4):
            m0 = n - r + 2
            nv = n + n
            g_small = build_g_n(m0)
            g = {}
            for e, c in g_small.items():
                ne = e[:m0] + tuple([0] * (n - m0)) + e[m0:] + tuple([0] * (n - m0))
                g[ne] = c
            for t in range(m0, n):
                g = p_add(g, p_mul(p_var(nv, t), p_var(nv, n + t)))

            assert p_swap_xy(g, n, n) == g
            H = mixed_hessian(g, n, n)
            # Check block-diagonal structure
            for i in range(m0):
                for j in range(m0, n):
                    assert p_is_zero(H[i][j]) and p_is_zero(H[j][i])
            for i in range(m0, n):
                for j in range(m0, n):
                    if i == j:
                        assert H[i][j] == {tuple([0] * nv): 1}
                    else:
                        assert p_is_zero(H[i][j])
            assert_structural_rank_le(H, [0] + list(range(m0, n)), [0], r)
            # r x r minor using indices [0, 1, m0, ..., n-1]
            idx = [0, 1] + list(range(m0, n))
            pt = [1] + [2 + i for i in range(n - 1)] + [3] + [5 + j for j in range(n - 1)]
            d = det_int(eval_mat(submat(H, idx, idx), pt))
            assert d == -12, "Unexpected minor for r=" + str(r) + " n=" + str(n) + ": " + str(d)

            # Combined M_X matrix: rows 1..m0 via Hasse_k(Y_1), rows m0+1..n via d/dY_t
            M = M_X_matrix(g, n, n, m0, list(range(n)))
            for t in range(m0, n):
                dt = p_diff(g, n + t)
                M.append([p_diff(dt, i) for i in range(n)])
            assert det_int(eval_mat(M, pt)) == 1


def check_family_4():
    """Homogeneous g_n^{hom} of total degree n+1, rank 2, min(r1,r2) = n."""
    for n in range(2, 8):
        nv = n + n
        g = p_mul(p_var_pow(nv, 0, n), p_var(nv, n))
        g = p_add(g, p_mul(p_var(nv, 0), p_var_pow(nv, n, n)))
        for i in range(2, n + 1):
            term = p_mul(p_var(nv, i - 1), p_var_pow(nv, 0, n - i))
            term = p_mul(term, p_var_pow(nv, n, i))
            g = p_add(g, term)
        for j in range(2, n + 1):
            term = p_mul(p_var_pow(nv, 0, j), p_var(nv, n + j - 1))
            term = p_mul(term, p_var_pow(nv, n, n - j))
            g = p_add(g, term)

        assert p_swap_xy(g, n, n) == g
        # Check exact homogeneity of total degree n + 1
        for e in g:
            assert sum(e) == n + 1

        H = mixed_hessian(g, n, n)
        assert_structural_rank_le(H, [0], [0], 2)
        if n <= 5:
            assert_all_minors_zero_poly(H, 3)

        # Top-left 2x2 minor == -4 X_1^{n-1} Y_1^{n-1}
        m2 = det_poly(submat(H, [0, 1], [0, 1]))
        e_exp = [0] * nv
        e_exp[0] = n - 1
        e_exp[n] = n - 1
        assert m2 == {tuple(e_exp): -4}

        # Check M_X at x*=(1,0,...,0), y*=(0,...,0) is lower triangular with diag(n, 1, ..., 1) and (n-1, 0)=1
        MX = M_X_matrix(g, n, n, n, list(range(n)))
        xstar = [1] + [0] * (n - 1) + [0] * n
        MX_star = eval_mat(MX, xstar)
        for r in range(n):
            for c in range(n):
                if r == c:
                    assert MX_star[r][c] == (n if r == 0 else 1)
                elif r == n - 1 and c == 0:
                    assert MX_star[r][c] == 1
                else:
                    assert MX_star[r][c] == 0
        assert det_int(MX_star) == n

        # Also check nonvanishing at a generic nonzero integer point
        pt = [2] + [1 + i for i in range(n - 1)] + [1] + [3 + j for j in range(n - 1)]
        assert det_int(eval_mat(MX, pt)) != 0


def check_family_5():
    """Bihomogeneous g_n^{bihom} of bidegree (n, n) in n+1 vars per party, rank <= 4."""
    for n in range(2, 8):
        n_x = n + 1
        n_y = n + 1
        nv = n_x + n_y
        # X_0=0, X_1=1, ..., X_n=n; Y_0=n+1, Y_1=n+2, ..., Y_n=2n+1
        y0 = n_x
        y1 = n_x + 1
        g = p_mul(p_mul(p_var_pow(nv, 1, n), p_var(nv, y1)), p_var_pow(nv, y0, n - 1))
        g = p_add(g, p_mul(p_mul(p_var(nv, 1), p_var_pow(nv, 0, n - 1)), p_var_pow(nv, y1, n)))
        for i in range(2, n + 1):
            tx = p_mul(p_mul(p_var(nv, i), p_var_pow(nv, 0, i - 1)), p_var_pow(nv, 1, n - i))
            ty = p_mul(p_var_pow(nv, y1, i), p_var_pow(nv, y0, n - i))
            g = p_add(g, p_mul(tx, ty))
        for j in range(2, n + 1):
            tx = p_mul(p_var_pow(nv, 1, j), p_var_pow(nv, 0, n - j))
            ty = p_mul(p_mul(p_var(nv, n_x + j), p_var_pow(nv, y0, j - 1)), p_var_pow(nv, y1, n - j))
            g = p_add(g, p_mul(tx, ty))

        assert p_swap_xy(g, n_x, n_y) == g
        # Check exact bidegree (n, n)
        for e in g:
            assert sum(e[:n_x]) == n
            assert sum(e[n_x:]) == n

        H = mixed_hessian(g, n_x, n_y)
        assert_structural_rank_le(H, [0, 1], [0, 1], 4)
        if n <= 4:
            assert_all_minors_zero_poly(H, 5)

        # Check n x n submatrix S (k=1..n, i=1..n, diff wrt Y_1) at x*=(1,1,0..0), y*=(1,0..0)
        S = M_X_matrix(g, n_x, y1, n, list(range(1, n + 1)))
        pt_star = [1, 1] + [0] * (n - 1) + [1] + [0] * n
        S_star = eval_mat(S, pt_star)
        for r in range(n):
            for c in range(n):
                if r == c:
                    assert S_star[r][c] == (n if r == 0 else 1)
                elif r == n - 1 and c == 0:
                    assert S_star[r][c] == 1
                else:
                    assert S_star[r][c] == 0
        assert det_int(S_star) == n

        # Generic nonzero integer point check
        pt = [1, 2] + [1 + i for i in range(n - 1)] + [1, 3] + [2 + j for j in range(n - 1)]
        assert det_int(eval_mat(S, pt)) != 0


def check_char_p_note():
    """Verify H(g_n) top-left 2x2 (n=2) vanishes mod 2 while n=3 has minor -9 X_1^2 Y_1^2 == X_1^2 Y_1^2 mod 2."""
    g2 = build_g_n(2)
    H2 = mixed_hessian(g2, 2, 2)
    m2 = det_poly(submat(H2, [0, 1], [0, 1]))
    # coefficient is -4 (divisible by 2)
    for c in m2.values():
        assert c == -4

    g3 = build_g_n(3)
    H3 = mixed_hessian(g3, 3, 3)
    m3 = det_poly(submat(H3, [0, 2], [0, 2]))
    # coefficient is -9 (odd, nonzero mod 2; and divisible by 3, while n=3 uses (0,1) giving -4 nonzero mod 3)
    for c in m3.values():
        assert c == -9
    m3_01 = det_poly(submat(H3, [0, 1], [0, 1]))
    for c in m3_01.values():
        assert c == -4


    assert p_compose({(0, 1): 1}, [{}, {(1,): 1}]) == {(1,): 1}
    assert det_poly([]) == {(): 1}
    assert det_int([]) == 1


def main():
    ast_audit(__file__)
    check_family_1()
    check_family_2()
    check_family_3()
    check_family_4()
    check_family_5()
    check_char_p_note()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
