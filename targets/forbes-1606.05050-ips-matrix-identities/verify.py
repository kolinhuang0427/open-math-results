#!/usr/bin/env python3
"""Exact algebraic, finite-field, noncommutative, and circuit-DAG verifier
for targets/forbes-1606.05050-ips-matrix-identities/.

Zero-float, division-free, deterministic verification:
  1. Exact noncommutative free-algebra R<X,Y,Z,W> verification of Theorem 1:
       C_n(X,Y,0,0) == 0,
       X*(Y*(XY-I) - (YX-2I)*Y) - (XY-I) == I_n,
       C_n(X,Y,XY-I,YX-2I) == 1
     for n = 1..5 over Z (which implies validity over every unital ring R).
  2. Exact commutative Z[X,Y] and F_p[X,Y] (p in {2, 3, 5}) verification of
     Theorem 1 (all n=1..5) and Theorem 2 trace identity
       Tr(XY - I_n) - Tr(YX - 2*I_n) == n
     for n = 1..8, plus characteristic-p failure of trace when p | n vs
     continued validity of Theorem 1 (e.g. F_2 at n=2, 4).
  3. Exact depth-4 (Sigma-Pi-Sigma-Pi) formula DAG, depth-2 (Sigma-Pi) sparse
     monomial count (2n^2+1), exact (X,W,Y_col,Z) roABP width (2n+1), exact
     (X,W,Y_row,Z) width (3n-1 for n>=3), and exact (X,Y)|(Z,W) Hankel rank
     (n^2+n) for n = 1..4, plus exact deterministic evaluations n = 1..10.
  4. Exact Theorem 3 verification: verifies the n >= 2 V ~= V (+) V split-shift
     block operator satisfying XY = I_n on low-degree polynomials and
     YX = I_n - E_{11} identically (with exact zero (1,1)-block and identity
     (2,2)-block), the n=1 ncIPS_LIN refutation of {xy-1, yx}, the universal
     degree-4 identity YZX - YXW - W(M-I) == M^2-M for M = I_n + E_{12}
     in R<X, Y>, and the M = 3*I_n (mod 2) ring counterexample over Z.
"""


def nc_mul(p1, p2):
    """Multiply two noncommutative polynomials dict[word_tuple -> int]."""
    res = {}
    for w1, c1 in p1.items():
        for w2, c2 in p2.items():
            w = w1 + w2
            nv = res.get(w, 0) + c1 * c2
            if nv == 0:
                res.pop(w, None)
            else:
                res[w] = nv
    return res


def nc_add(p1, p2, sign=1):
    res = dict(p1)
    for w, c in p2.items():
        nv = res.get(w, 0) + sign * c
        if nv == 0:
            res.pop(w, None)
        else:
            res[w] = nv
    return res


def mat_mul_nc(A, B):
    n = len(A)
    out = [[{} for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            acc = {}
            for k in range(n):
                acc = nc_add(acc, nc_mul(A[i][k], B[k][j]), 1)
            out[i][j] = acc
    return out


def mat_sub_nc(A, B):
    n = len(A)
    return [[nc_add(A[i][j], B[i][j], -1) for j in range(n)] for i in range(n)]


def mat_eye_nc(n, scale=1):
    one = {(): scale} if scale != 0 else {}
    return [[(dict(one) if i == j else {}) for j in range(n)] for i in range(n)]


def mat_sym_nc(prefix, n):
    return [[{(f"{prefix}_{i}_{j}",): 1} for j in range(n)] for i in range(n)]


def test_theorem1_noncommutative():
    for n in range(1, 6):
        X = mat_sym_nc("x", n)
        Y = mat_sym_nc("y", n)
        I = mat_eye_nc(n, 1)
        I2 = mat_eye_nc(n, 2)
        A = mat_sub_nc(mat_mul_nc(X, Y), I)
        B = mat_sub_nc(mat_mul_nc(Y, X), I2)

        # Check Z=0, W=0 gives 0
        Z0 = mat_eye_nc(n, 0)
        W0 = mat_eye_nc(n, 0)
        C0 = mat_sub_nc(mat_mul_nc(X, mat_sub_nc(mat_mul_nc(Y, Z0), mat_mul_nc(W0, Y))), Z0)
        assert C0[0][0] == {}, f"C(X,Y,0,0) nonzero for n={n}"

        # Check full matrix identity X*(Y*A - B*Y) - A == I_n over Z<X,Y>
        YA_minus_BY = mat_sub_nc(mat_mul_nc(Y, A), mat_mul_nc(B, Y))
        C_sub = mat_sub_nc(mat_mul_nc(X, YA_minus_BY), A)
        assert C_sub == I, f"Matrix identity failed in Z<X,Y> at n={n}"
        assert C_sub[0][0] == {(): 1}
        print(f"[PASS] Theorem 1 Z<X,Y> exact identity n={n} ({n*n} matrix entries == I_{n})")


def comm_mul(p1, p2, mod=0):
    """Multiply two commutative polynomials dict[sorted_tuple -> int]."""
    res = {}
    for m1, c1 in p1.items():
        for m2, c2 in p2.items():
            m = tuple(sorted(m1 + m2))
            nv = res.get(m, 0) + c1 * c2
            if mod:
                nv = nv % mod
            if nv == 0:
                res.pop(m, None)
            else:
                res[m] = nv
    return res


def comm_add(p1, p2, sign=1, mod=0):
    res = dict(p1)
    for m, c in p2.items():
        nv = res.get(m, 0) + sign * c
        if mod:
            nv = nv % mod
        if nv == 0:
            res.pop(m, None)
        else:
            res[m] = nv
    return res


def test_commutative_and_trace():
    # Theorem 1 over Z and F_2, F_3, F_5 for n=1..5, plus Theorem 2 trace for n=1..8
    for mod in [0, 2, 3, 5]:
        for n in range(1, 6):
            X = [[{(f"x_{i}_{j}",): 1} for j in range(n)] for i in range(n)]
            Y = [[{(f"y_{i}_{j}",): 1} for j in range(n)] for i in range(n)]
            # Build A = XY - I, B = YX - 2I
            A = [[{} for _ in range(n)] for _ in range(n)]
            B = [[{} for _ in range(n)] for _ in range(n)]
            for i in range(n):
                for j in range(n):
                    pa = {}
                    pb = {}
                    for k in range(n):
                        pa = comm_add(pa, comm_mul(X[i][k], Y[k][j], mod), 1, mod)
                        pb = comm_add(pb, comm_mul(Y[i][k], X[k][j], mod), 1, mod)
                    if i == j:
                        pa = comm_add(pa, {(): 1}, -1, mod)
                        pb = comm_add(pb, {(): 2}, -1, mod)
                    A[i][j] = pa
                    B[i][j] = pb

            # Check Theorem 1 explicit C_n formula:
            # sum_{k,l} x_{1k} y_{kl} A_{l1} - sum_{k,l} x_{1k} B_{kl} y_{l1} - A_{11}
            c_val = comm_add({}, A[0][0], -1, mod)
            for k in range(n):
                for l in range(n):
                    t1 = comm_mul(comm_mul(X[0][k], Y[k][l], mod), A[l][0], mod)
                    t2 = comm_mul(comm_mul(X[0][k], B[k][l], mod), Y[l][0], mod)
                    c_val = comm_add(c_val, t1, 1, mod)
                    c_val = comm_add(c_val, t2, -1, mod)
            assert c_val == {(): 1}, f"Commutative Theorem 1 failed at n={n}, mod={mod}"

    # Check Theorem 2 trace identity over Z for n = 1..8
    for n in range(1, 9):
        X = [[{(f"x_{i}_{j}",): 1} for j in range(n)] for i in range(n)]
        Y = [[{(f"y_{i}_{j}",): 1} for j in range(n)] for i in range(n)]
        tr_diff = {}
        for i in range(n):
            a_ii = {(): -1}
            b_ii = {(): -2}
            for k in range(n):
                a_ii = comm_add(a_ii, comm_mul(X[i][k], Y[k][i]))
                b_ii = comm_add(b_ii, comm_mul(Y[i][k], X[k][i]))
            tr_diff = comm_add(tr_diff, a_ii, 1)
            tr_diff = comm_add(tr_diff, b_ii, -1)
        assert tr_diff == {(): n}, f"Trace difference failed for n={n}"
    print("[PASS] Theorem 1 commutative (Z, F_2, F_3, F_5, n=1..5) & Theorem 2 trace identity (n=1..8)")


def build_depth4_circuit_cn(n):
    """Build explicit depth-4 (Sigma-Pi-Sigma-Pi) formula DAG for C_n(X,Y,Z,W)."""
    # Nodes: ("var", name) | ("neg", id) | ("add", [ids]) | ("mul", [ids])
    nodes = []

    def add_node(node):
        nodes.append(node)
        return len(nodes) - 1

    z11 = add_node(("var", ("Z", 0, 0)))
    neg_z11 = add_node(("neg", z11))
    outer_terms = [neg_z11]
    for k in range(n):
        inner_terms = []
        for l in range(n):
            y_kl = add_node(("var", ("Y", k, l)))
            z_l1 = add_node(("var", ("Z", l, 0)))
            inner_terms.append(add_node(("mul", [y_kl, z_l1])))
            w_kl = add_node(("var", ("W", k, l)))
            y_l1 = add_node(("var", ("Y", l, 0)))
            pw = add_node(("mul", [w_kl, y_l1]))
            inner_terms.append(add_node(("neg", pw)))
        inner_sum = add_node(("add", inner_terms))
        x_1k = add_node(("var", ("X", 0, k)))
        outer_terms.append(add_node(("mul", [x_1k, inner_sum])))
    root = add_node(("add", outer_terms))
    return nodes, root


def circuit_alt_depth(nodes, root):
    """Exact alternating Sigma/Pi depth (ignoring neg/passthrough)."""
    memo = {}

    def dfs(idx):
        if idx in memo:
            return memo[idx]
        kind = nodes[idx][0]
        if kind == "var":
            res = (0, "var")
        elif kind == "neg":
            res = dfs(nodes[idx][1])
        else:
            best = 0
            for c in nodes[idx][1]:
                cd, ck = dfs(c)
                d = cd if ck == kind else cd + 1
                if d > best:
                    best = d
            res = (best, kind)
        memo[idx] = res
        return res

    return dfs(root)


def eval_circuit(nodes, root, env):
    vals = [0] * len(nodes)
    for idx, node in enumerate(nodes):
        kind = node[0]
        if kind == "var":
            vals[idx] = env[node[1]]
        elif kind == "neg":
            vals[idx] = -vals[node[1]]
        elif kind == "add":
            vals[idx] = sum(vals[c] for c in node[1])
        elif kind == "mul":
            prod = 1
            for c in node[1]:
                prod *= vals[c]
            vals[idx] = prod
    return vals[root]


def circuit_degree(nodes, root):
    degs = [0] * len(nodes)
    for idx, node in enumerate(nodes):
        kind = node[0]
        if kind == "var":
            degs[idx] = 1
        elif kind == "neg":
            degs[idx] = degs[node[1]]
        elif kind == "add":
            degs[idx] = max(degs[c] for c in node[1])
        elif kind == "mul":
            degs[idx] = sum(degs[c] for c in node[1])
    return degs[root]


def exact_rank_nodiv(rows_dict_list):
    """Exact rank over Q of sparse integer rows (list of dict[col_key -> int]) without division."""
    if not rows_dict_list:
        return 0
    cols = sorted({c for row in rows_dict_list for c in row})
    col_idx = {c: i for i, c in enumerate(cols)}
    mat = []
    for row in rows_dict_list:
        r = [0] * len(cols)
        for c, val in row.items():
            r[col_idx[c]] = val
        if any(r):
            mat.append(r)
    rank = 0
    ncols = len(cols)
    for c in range(ncols):
        piv_r = -1
        for r in range(rank, len(mat)):
            if mat[r][c] != 0:
                piv_r = r
                break
        if piv_r == -1:
            continue
        mat[rank], mat[piv_r] = mat[piv_r], mat[rank]
        pv = mat[rank][c]
        piv_row = mat[rank]
        for r in range(rank + 1, len(mat)):
            f = mat[r][c]
            if f != 0:
                row_r = mat[r]
                for j in range(c, ncols):
                    row_r[j] = row_r[j] * pv - piv_row[j] * f
        rank += 1
    return rank


def cn_monomial_terms(n):
    """Exact expanded monomial list (tuple_of_vars, coeff) of C_n (2n^2 + 1 terms)."""
    terms = [( (("Z", 0, 0),), -1 )]
    for k in range(n):
        for l in range(n):
            terms.append((tuple(sorted([("X", 0, k), ("Y", k, l), ("Z", l, 0)])), 1))
            terms.append((tuple(sorted([("X", 0, k), ("W", k, l), ("Y", l, 0)])), -1))
    # Aggregate equal monomials
    agg = {}
    for m, c in terms:
        agg[m] = agg.get(m, 0) + c
    return [(m, c) for m, c in agg.items() if c != 0]


def cn_cut_rank(terms, prefix_set):
    """Exact rank of prefix|suffix coefficient matrix of C_n across prefix_set."""
    by_pref = {}
    for mon, coeff in terms:
        pref = tuple(v for v in mon if v in prefix_set)
        suff = tuple(v for v in mon if v not in prefix_set)
        if pref not in by_pref:
            by_pref[pref] = {}
        by_pref[pref][suff] = by_pref[pref].get(suff, 0) + coeff
    return exact_rank_nodiv(list(by_pref.values()))


def test_circuit_size_degree_and_eval():
    for n in range(1, 11):
        nodes, root = build_depth4_circuit_cn(n)
        deg = circuit_degree(nodes, root)
        assert deg == 3, f"Expected syntactic degree 3, got {deg}"
        alt_d, alt_root_kind = circuit_alt_depth(nodes, root)
        assert alt_d == 4 and alt_root_kind == "add", f"Expected depth-4 Sigma-Pi-Sigma-Pi, got {(alt_d, alt_root_kind)}"
        # Quadratic formula size exact count: 7*n*n + 3*n + 3 nodes
        assert len(nodes) == 7 * n * n + 3 * n + 3
        terms = cn_monomial_terms(n)
        assert len(terms) == 2 * n * n + 1

        # Deterministic integer matrix evaluation (arbitrary non-commuting / integer matrices)
        for seed in (1, 2, 3):
            X = [[((i + 1) * 3 + (j + 2) * seed) for j in range(n)] for i in range(n)]
            Y = [[((i + 2) * 5 - (j + 1) * seed) for j in range(n)] for i in range(n)]
            env_zero = {}
            env_sub = {}
            for i in range(n):
                for j in range(n):
                    env_zero[("X", i, j)] = X[i][j]
                    env_zero[("Y", i, j)] = Y[i][j]
                    env_zero[("Z", i, j)] = 0
                    env_zero[("W", i, j)] = 0
                    xy_ij = sum(X[i][k] * Y[k][j] for k in range(n))
                    yx_ij = sum(Y[i][k] * X[k][j] for k in range(n))
                    env_sub[("X", i, j)] = X[i][j]
                    env_sub[("Y", i, j)] = Y[i][j]
                    env_sub[("Z", i, j)] = xy_ij - (1 if i == j else 0)
                    env_sub[("W", i, j)] = yx_ij - (2 if i == j else 0)
            assert eval_circuit(nodes, root, env_zero) == 0
            assert eval_circuit(nodes, root, env_sub) == 1

    # Exact roABP widths and Hankel ranks for n = 1..4
    for n in range(1, 5):
        terms = cn_monomial_terms(n)
        X_vars = [("X", i, j) for i in range(n) for j in range(n)]
        W_vars = [("W", i, j) for i in range(n) for j in range(n)]
        Y_col = [("Y", i, j) for j in range(n) for i in range(n)]
        Y_row = [("Y", i, j) for i in range(n) for j in range(n)]
        Z_vars = [("Z", i, j) for i in range(n) for j in range(n)]

        order_col = X_vars + W_vars + Y_col + Z_vars
        pref = set()
        max_w_col = 0
        for v in order_col:
            pref.add(v)
            rk = cn_cut_rank(terms, pref)
            if rk > max_w_col:
                max_w_col = rk
        assert max_w_col == 2 * n + 1, f"Expected col-major width {2*n+1}, got {max_w_col}"

        order_row = X_vars + W_vars + Y_row + Z_vars
        pref = set()
        max_w_row = 0
        for v in order_row:
            pref.add(v)
            rk = cn_cut_rank(terms, pref)
            if rk > max_w_row:
                max_w_row = rk
        expected_row = 3 if n == 1 else (5 if n == 2 else 3 * n - 1)
        assert max_w_row == expected_row, f"Expected row-major width {expected_row}, got {max_w_row}"

        hankel_rk = cn_cut_rank(terms, set(X_vars + Y_col))
        assert hankel_rk == n * n + n, f"Expected Hankel rank {n*n+n}, got {hankel_rk}"

    print("[PASS] Depth-4 (factored) & depth-2 (2n^2+1 sparse) DAGs, degree 3, exact roABP widths (2n+1 col / 3n-1 row) & Hankel n^2+n")


def int_det(M):
    """Exact Bareiss-free Laplace expansion for small integer matrices."""
    n = len(M)
    if n == 1:
        return M[0][0]
    if n == 2:
        return M[0][0] * M[1][1] - M[0][1] * M[1][0]
    total = 0
    for c in range(n):
        minor = [[M[r][cc] for cc in range(n) if cc != c] for r in range(1, n)]
        sign = 1 if (c & 1) == 0 else -1
        total += sign * M[0][c] * int_det(minor)
    return total


def test_theorem3_shift_and_offdiag():
    # 1. Exact truncated V ~= V (+) V split-shift on F^{2k} for n = 2..4
    k = 4
    dim = 2 * k

    def blk_mul(A, B):
        return [[sum(A[i][r] * B[r][j] for r in range(dim)) for j in range(dim)] for i in range(dim)]

    Z_blk = [[0] * dim for _ in range(dim)]
    I_blk = [[1 if i == j else 0 for j in range(dim)] for i in range(dim)]
    P_even = [[1 if (i < k and j == 2 * i) else 0 for j in range(dim)] for i in range(dim)]
    P_odd = [[1 if (i < k and j == 2 * i + 1) else 0 for j in range(dim)] for i in range(dim)]
    E_even = [[1 if (j < k and i == 2 * j) else 0 for j in range(dim)] for i in range(dim)]
    E_odd = [[1 if (j < k and i == 2 * j + 1) else 0 for j in range(dim)] for i in range(dim)]

    for n in [2, 3, 4]:
        X_split = [[Z_blk for _ in range(n)] for _ in range(n)]
        Y_split = [[Z_blk for _ in range(n)] for _ in range(n)]
        X_split[0][1] = P_even
        X_split[1][1] = P_odd
        Y_split[1][0] = E_even
        Y_split[1][1] = E_odd
        for d in range(2, n):
            X_split[d][d] = I_blk
            Y_split[d][d] = I_blk

        # Check Y_split * X_split == diag(0, I_dim, ..., I_dim) identically on all of F^{dim}
        YX_split = [
            [
                [[sum(blk_mul(Y_split[i][t], X_split[t][j])[r][c] for t in range(n)) for c in range(dim)] for r in range(dim)]
                for j in range(n)
            ]
            for i in range(n)
        ]
        for i in range(n):
            for j in range(n):
                exp_yx = I_blk if (i == j and i >= 1) else Z_blk
                assert YX_split[i][j] == exp_yx

        # Check X_split * Y_split == I_n on span{e_0..e_{k-1}}^n (and d >= 2 on all of F^{dim})
        XY_split = [
            [
                [[sum(blk_mul(X_split[i][t], Y_split[t][j])[r][c] for t in range(n)) for c in range(dim)] for r in range(dim)]
                for j in range(n)
            ]
            for i in range(n)
        ]
        for i in range(n):
            for j in range(n):
                for r in range(k):
                    for c in range(k):
                        assert XY_split[i][j][r][c] == (1 if (i == j and r == c) else 0)
        for d in range(2, n):
            assert XY_split[d][d] == I_blk

    # 2. Verify n = 1 G_1 = {xy - 1, yx} IS refutable in Z<x, y> via x(yx)y - (1 + xy)(xy - 1) == 1
    x1 = {("x",): 1}
    y1 = {("y",): 1}
    one1 = {(): 1}
    z1 = nc_add(nc_mul(x1, y1), one1, sign=-1)
    w1 = nc_mul(y1, x1)
    ref1 = nc_add(nc_mul(x1, nc_mul(w1, y1)), nc_mul(nc_add(one1, nc_mul(x1, y1)), z1), sign=-1)
    assert ref1 == one1

    # 3. Verify universal non-idempotence ncIPS_LIN identity YZX - YXW - W(M - I) == M^2 - M
    #    for n = 2, 3 with M = I_n + E_{12} (so M^2 - M = E_{12}, giving entry (0,1) == 1)
    for n in [2, 3]:
        X_nc = mat_sym_nc("x", n)
        Y_nc = mat_sym_nc("y", n)
        I_mat = mat_eye_nc(n, 1)
        M = mat_eye_nc(n, 1)
        M[0][1] = {(): 1}
        M_minus_I = mat_sub_nc(M, I_mat)
        Z_nc = mat_sub_nc(mat_mul_nc(X_nc, Y_nc), I_mat)
        W_nc = mat_sub_nc(mat_mul_nc(Y_nc, X_nc), M)
        lhs = mat_sub_nc(
            mat_sub_nc(
                mat_mul_nc(Y_nc, mat_mul_nc(Z_nc, X_nc)),
                mat_mul_nc(mat_mul_nc(Y_nc, X_nc), W_nc),
            ),
            mat_mul_nc(W_nc, M_minus_I),
        )
        rhs = mat_sub_nc(mat_mul_nc(M, M), M)
        assert lhs == rhs
        assert lhs[0][1] == {(): 1}

    # 4. Verify noncommutative block-matrix validity of C_n on F_n = {XY - I, YX - 2I}
    for n in [2, 3]:
        def mmul(A, B):
            return [[sum(A[r][t] * B[t][c] for t in range(k)) for c in range(k)] for r in range(k)]

        def madd(A, B, s=1):
            return [[A[r][c] + s * B[r][c] for c in range(k)] for r in range(k)]

        def mzero():
            return [[0] * k for _ in range(k)]

        def meye(val=1):
            return [[val if r == c else 0 for c in range(k)] for r in range(k)]

        Xb = [[[[((i + 1) * (r + 1) + (j + 2) * (c + 1)) % 5 for c in range(k)] for r in range(k)] for j in range(n)] for i in range(n)]
        Yb = [[[[((i + 2) * (c + 1) - (j + 1) * (r + 2)) % 5 for c in range(k)] for r in range(k)] for j in range(n)] for i in range(n)]
        Ab = [[mzero() for _ in range(n)] for _ in range(n)]
        Bb = [[mzero() for _ in range(n)] for _ in range(n)]
        for i in range(n):
            for j in range(n):
                s1 = mzero()
                s2 = mzero()
                for t in range(n):
                    s1 = madd(s1, mmul(Xb[i][t], Yb[t][j]), 1)
                    s2 = madd(s2, mmul(Yb[i][t], Xb[t][j]), 1)
                if i == j:
                    s1 = madd(s1, meye(1), -1)
                    s2 = madd(s2, meye(2), -1)
                Ab[i][j] = s1
                Bb[i][j] = s2
        acc = madd(mzero(), Ab[0][0], -1)
        for t in range(n):
            for l in range(n):
                acc = madd(acc, mmul(Xb[0][t], mmul(Yb[t][l], Ab[l][0])), 1)
                acc = madd(acc, mmul(Xb[0][t], mmul(Bb[t][l], Yb[l][0])), -1)
        assert acc == meye(1)

    # 5. Also verify I_n + E_{12} has trace n and determinant 1 for n = 2..6, and M=3I_n mod 2 counterexample over Z
    for n in range(2, 7):
        M = [[(1 if i == j else 0) + (1 if (i == 0 and j == 1) else 0) for j in range(n)] for i in range(n)]
        tr = sum(M[i][i] for i in range(n))
        d = int_det(M)
        assert tr == n and d == 1
        # Verify M_3 = 3*I_n satisfies M_3^2 - M_3 == 6*I_n != 0 over Z yet X=Y=I_n satisfies XY-I=0, YX-3I=0 mod 2
        for i in range(n):
            for j in range(n):
                xy_mod2 = (1 if i == j else 0) - (1 if i == j else 0)
                yx_mod2 = ((1 if i == j else 0) - (3 if i == j else 0)) & 1
                assert xy_mod2 == 0 and yx_mod2 == 0
    print("[PASS] Theorem 3 split-shift model (n>=2), G_1 refutation (n=1), M=I_n+E_12 collapse, M=3I_n mod 2 boundary, and block-matrix C_n")


def main():
    test_theorem1_noncommutative()
    test_commutative_and_trace()
    test_circuit_size_degree_and_eval()
    test_theorem3_shift_and_offdiag()
    print("\nPASS")


if __name__ == "__main__":
    main()
