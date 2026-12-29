"""Pure-integer verification for Shuchat-Shull-Trenk (2011) AMC 159 §4 Q1.

Verifies computationally (zero floats, zero division/modulo/power operators):
1. Hardened AST self-audit (strict import, operator, constant, call, and name checks).
2. Trivial edge cases: n=1 singleton (p=0, m=0) and 2-chain (n=2, m=1, p=0).
3. Exhaustive BFS enumeration via exact integer Cramer determinants on 5 small posets:
   1+1, 1+1+1, 2+1, 2+2, and N — confirming every BFS has u_e in Z_{>=0} and
   paired side flows (s_ij, s_ji) in {(1,0), (0,1), (1/2, 1/2)}, and exact rank n-1+p.
4. Poset Y (Fig. 2, 4, 5): exact 20x14 Fig. 4 matrix match; primal labels (tw=3 vs 4);
   rank 13 for both covering U_1 and full U (det13 = 2); Fig. 5 dual balance, H^T s = 1,
   sum u = 3, complementary slackness, and exact 12x12 minor det12 = -4 proving linear
   independence of the 12 positive columns (degenerate BFS exhibiting flow 1/2 on the
   two pairs {a1, a4} and {a5, a6}).
5. Exact affine bijection Phi/Psi identities in doubled-integer coords (2*s = 1 +- y)
   for all 3^8 = 6561 vectors y in {-1, 0, 1}^8 on poset Y.
6. Poset Z (Fig. 1, n=7): primal tw=9 and matching dual circulation sum=9.
7. Explicit cycle-perturbation witnesses z +- eps*delta inside Q (pulling back to D
   with support strictly inside supp(u, s)) for:
   - all-1/2 non-BFS on 1+1+1 (disproving the converse),
   - fractional up+side non-BFS on 2+1 (u_01 = 1/3, y_02 = -1/3, y_12 = 1/3),
   - fractional side-only non-BFS on Y (triangle {a1, a4, a5}, scale=3).
"""

import ast
import sys


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)
    imports = set()
    binops = set()
    augops = set()
    unops = set()
    fconsts = 0
    cconsts = 0
    open_calls = 0
    banned_names = {
        "eval",
        "exec",
        "compile",
        "__import__",
        "getattr",
        "setattr",
        "delattr",
        "globals",
        "locals",
        "vars",
        "float",
        "complex",
        "round",
        "pow",
        "divmod",
        "Fraction",
        "Decimal",
        "math",
        "fractions",
        "decimal",
        "numpy",
        "scipy",
        "sympy",
    }
    banned_attrs = {"system", "popen", "eval", "exec", "from_float"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            imports.add(node.module)
        elif isinstance(node, ast.BinOp):
            binops.add(type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            augops.add(type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            unops.add(type(node.op).__name__)
        elif isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            if tname == "float":
                fconsts = fconsts + 1
            elif tname == "complex":
                cconsts = cconsts + 1
        elif isinstance(node, ast.Name) and node.id in banned_names:
            raise AssertionError("banned name: " + node.id)
        elif isinstance(node, ast.Attribute) and node.attr in banned_attrs:
            raise AssertionError("banned attr: " + node.attr)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == "open":
                open_calls = open_calls + 1
    assert imports == {"ast", "sys"}, imports
    assert binops <= {"Add", "Mult", "Sub"}, binops
    assert augops == set(), augops
    assert unops <= {"Not", "USub"}, unops
    assert fconsts == 0 and cconsts == 0, (fconsts, cconsts)
    assert open_calls == 1, open_calls
    print(
        "AST_OK imports="
        + str(sorted(imports))
        + " binops="
        + str(sorted(binops))
        + " augops=[]"
        + " unops="
        + str(sorted(unops))
        + " fconsts=0 cconsts=0 open_calls=1"
    )


def int_abs(x):
    if x < 0:
        return -x
    return x


def int_quot_rem(num, den):
    """Exact integer quotient and remainder for den > 0 without /, //, or %."""
    assert den > 0
    neg = False
    if num < 0:
        neg = True
        num = -num
    powers = []
    p_val = den
    p_two = 1
    while p_val <= num:
        powers.append((p_two, p_val))
        p_val = p_val + p_val
        p_two = p_two + p_two
    q = 0
    r = num
    idx = len(powers) - 1
    while idx >= 0:
        two_k, val_k = powers[idx]
        if val_k <= r:
            r = r - val_k
            q = q + two_k
        idx = idx - 1
    if neg and r != 0:
        q = -(q + 1)
        r = den - r
    elif neg:
        q = -q
    assert q * den + r == (-num if neg else num)
    assert 0 <= r < den
    return q, r


def det_exact(mat):
    """Exact integer determinant via memoized Laplace expansion on column tuples."""
    n = len(mat)
    assert all(len(row) == n for row in mat)
    if n == 0:
        return 1
    memo = {}

    def rec(row_idx, cols):
        if row_idx == n:
            return 1
        key = (row_idx, cols)
        if key in memo:
            return memo[key]
        total = 0
        row = mat[row_idx]
        pos = 0
        k = len(cols)
        while pos < k:
            c = cols[pos]
            val = row[c]
            if val != 0:
                sub = cols[:pos] + cols[pos + 1 :]
                term = val * rec(row_idx + 1, sub)
                tmp = pos
                while tmp >= 2:
                    tmp = tmp - 2
                if tmp == 1:
                    total = total - term
                else:
                    total = total + term
            pos = pos + 1
        memo[key] = total
        return total

    return rec(0, tuple(range(n)))


def choose_indices(n, k):
    """Return all sorted k-subsets of range(n)."""
    res = []

    def backtrack(start, chosen):
        need = k - len(chosen)
        if need == 0:
            res.append(tuple(chosen))
            return
        if n - start < need:
            return
        idx = start
        while idx <= n - need:
            backtrack(idx + 1, chosen + [idx])
            idx = idx + 1

    backtrack(0, [])
    return res


def build_poset_closure(n, covers):
    """Return sorted full up pairs U, covering pairs U1, and unordered incomp pairs."""
    reach = [[False] * n for _ in range(n)]
    for u, v in covers:
        reach[u][v] = True
    mid = 0
    while mid < n:
        i = 0
        while i < n:
            if reach[i][mid]:
                j = 0
                while j < n:
                    if reach[mid][j]:
                        reach[i][j] = True
                    j = j + 1
            i = i + 1
        mid = mid + 1
    i = 0
    while i < n:
        assert not reach[i][i], "cycle in poset"
        i = i + 1
    up_full = []
    up_cov = []
    incomp = []
    i = 0
    while i < n:
        j = 0
        while j < n:
            if reach[i][j]:
                up_full.append((i, j))
                is_cov = True
                c = 0
                while c < n:
                    if reach[i][c] and reach[c][j]:
                        is_cov = False
                        break
                    c = c + 1
                if is_cov:
                    up_cov.append((i, j))
            elif i < j and not reach[j][i]:
                incomp.append((i, j))
            j = j + 1
        i = i + 1
    return up_full, up_cov, incomp


def build_dual_matrix(n, up_arcs, incomp):
    """Return (K, rhs, var_labels) where K has n + p rows and m + 2p columns."""
    m = len(up_arcs)
    p = len(incomp)
    cols = m + p + p
    rows = n + p
    K = [[0] * cols for _ in range(rows)]
    labels = []
    c = 0
    for i, j in up_arcs:
        K[i][c] = 1
        K[j][c] = -1
        labels.append(("u", i, j))
        c = c + 1
    pair_idx = 0
    for i, j in incomp:
        K[i][c] = 1
        K[j][c] = -1
        K[n + pair_idx][c] = 1
        labels.append(("s", i, j))
        c = c + 1
        K[i][c] = -1
        K[j][c] = 1
        K[n + pair_idx][c] = 1
        labels.append(("s", j, i))
        c = c + 1
        pair_idx = pair_idx + 1
    rhs = [0] * n + [1] * p
    col = 0
    while col < cols:
        s = 0
        r = 0
        while r < n:
            s = s + K[r][col]
            r = r + 1
        assert s == 0
        col = col + 1
    return K, rhs, labels


def build_primal_matrix(n, up_arcs, incomp):
    """Return [A 0; B -H] for comparison with Figure 4 of the source paper."""
    p = len(incomp)
    mat = []
    for i, j in up_arcs:
        row = [0] * (n + p)
        row[i] = 1
        row[j] = -1
        mat.append(row)
    idx = 0
    for i, j in incomp:
        r1 = [0] * (n + p)
        r1[i] = 1
        r1[j] = -1
        r1[n + idx] = -1
        mat.append(r1)
        r2 = [0] * (n + p)
        r2[i] = -1
        r2[j] = 1
        r2[n + idx] = -1
        mat.append(r2)
        idx = idx + 1
    return mat


def check_trivial_edge_cases():
    """Verify n=1 (singleton) and n=2 chain (p=0): unique BFS is the zero vector."""
    # n = 1, m = 0, p = 0.
    K1, rhs1, labels1 = build_dual_matrix(1, [], [])
    assert len(K1) == 1 and len(labels1) == 0 and rhs1 == [0]
    # n = 2 chain, m = 1, p = 0: u_01 - u_01 = 0, unique solution u_01 = 0.
    up_full, up_cov, inc = build_poset_closure(2, [(0, 1)])
    assert up_full == [(0, 1)] and up_cov == [(0, 1)] and inc == []
    K2, rhs2, labels2 = build_dual_matrix(2, up_cov, inc)
    K2_red = K2[:1]
    assert len(K2_red) == 1 and len(labels2) == 1
    d = det_exact(K2_red)
    assert d == 1
    num = det_exact([[rhs2[0]]])
    assert num == 0
    print("TRIVIAL_OK singleton_rank=0 chain2_rank=1 unique_zero=True")


def check_all_bfs(name, n, up_arcs, incomp):
    """Enumerate every basis of K with last node row removed and verify integrality."""
    K, rhs, labels = build_dual_matrix(n, up_arcs, incomp)
    m = len(up_arcs)
    p = len(incomp)
    K_red = K[: n - 1] + K[n:]
    rhs_red = rhs[: n - 1] + rhs[n:]
    r = len(K_red)
    ncols = len(labels)
    assert r == (n - 1) + p
    bases = choose_indices(ncols, r)
    nonsing = 0
    bfs_set = set()
    half_bases = 0
    for basis in bases:
        M = [[K_red[row][col] for col in basis] for row in range(r)]
        d = det_exact(M)
        if d == 0:
            continue
        nonsing = nonsing + 1
        sign = 1
        if d < 0:
            d = -d
            sign = -1
        nums = []
        feasible = True
        pos = 0
        while pos < r:
            Mc = [M[row][:] for row in range(r)]
            row = 0
            while row < r:
                Mc[row][pos] = rhs_red[row]
                row = row + 1
            num = sign * det_exact(Mc)
            if num < 0:
                feasible = False
                break
            nums.append(num)
            pos = pos + 1
        if not feasible:
            continue
        full_scaled = [(0, 1)] * ncols
        pos = 0
        has_half = False
        while pos < r:
            col = basis[pos]
            num = nums[pos]
            kind = labels[col][0]
            if kind == "u":
                q, rem = int_quot_rem(num, d)
                assert rem == 0 and q >= 0, (name, basis, col, num, d)
                full_scaled[col] = (q, 1)
            else:
                two_num = num + num
                assert two_num == 0 or two_num == d or two_num == d + d, (
                    name,
                    basis,
                    col,
                    num,
                    d,
                )
                if two_num == 0:
                    full_scaled[col] = (0, 1)
                elif two_num == d:
                    full_scaled[col] = (1, 2)
                    has_half = True
                else:
                    full_scaled[col] = (1, 1)
            pos = pos + 1
        w2 = []
        for nu, de in full_scaled:
            if de == 1:
                w2.append(nu + nu)
            else:
                assert de == 2 and nu == 1
                w2.append(1)
        row = 0
        while row < len(K):
            acc = 0
            col = 0
            while col < ncols:
                acc = acc + K[row][col] * w2[col]
                col = col + 1
            assert acc == rhs[row] + rhs[row], (name, row, acc, rhs[row])
            row = row + 1
        col = m
        while col < ncols:
            pair = (w2[col], w2[col + 1])
            assert pair in ((2, 0), (0, 2), (1, 1)), (name, pair)
            col = col + 2
        if has_half:
            half_bases = half_bases + 1
        bfs_set.add(tuple(w2))
    assert nonsing > 0
    assert len(bfs_set) > 0
    print(
        "BFS_EXHAUSTIVE "
        + name
        + " n="
        + str(n)
        + " m="
        + str(m)
        + " p="
        + str(p)
        + " rank="
        + str(r)
        + " bases="
        + str(len(bases))
        + " nonsing="
        + str(nonsing)
        + " distinct_bfs="
        + str(len(bfs_set))
        + " half_bases="
        + str(half_bases)
    )
    return bfs_set


def verify_poset_y_and_bijection():
    """Verify poset Y Fig. 4 matrix, Fig. 2/5 optimality, BFS property, and 3^8 bijection."""
    n = 6
    cov_y = [(0, 1), (1, 2), (3, 1), (4, 1)]
    up_full, up_cov, incomp = build_poset_closure(n, cov_y)
    assert up_cov == [(0, 1), (1, 2), (3, 1), (4, 1)]
    assert up_full == [(0, 1), (0, 2), (1, 2), (3, 1), (3, 2), (4, 1), (4, 2)]
    assert incomp == [
        (0, 3),
        (0, 4),
        (0, 5),
        (1, 5),
        (2, 5),
        (3, 4),
        (3, 5),
        (4, 5),
    ]
    fig4_expected = [
        [1, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 1, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, -1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, -1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [1, 0, 0, -1, 0, 0, -1, 0, 0, 0, 0, 0, 0, 0],
        [-1, 0, 0, 1, 0, 0, -1, 0, 0, 0, 0, 0, 0, 0],
        [1, 0, 0, 0, -1, 0, 0, -1, 0, 0, 0, 0, 0, 0],
        [-1, 0, 0, 0, 1, 0, 0, -1, 0, 0, 0, 0, 0, 0],
        [1, 0, 0, 0, 0, -1, 0, 0, -1, 0, 0, 0, 0, 0],
        [-1, 0, 0, 0, 0, 1, 0, 0, -1, 0, 0, 0, 0, 0],
        [0, 1, 0, 0, 0, -1, 0, 0, 0, -1, 0, 0, 0, 0],
        [0, -1, 0, 0, 0, 1, 0, 0, 0, -1, 0, 0, 0, 0],
        [0, 0, 1, 0, 0, -1, 0, 0, 0, 0, -1, 0, 0, 0],
        [0, 0, -1, 0, 0, 1, 0, 0, 0, 0, -1, 0, 0, 0],
        [0, 0, 0, 1, -1, 0, 0, 0, 0, 0, 0, -1, 0, 0],
        [0, 0, 0, -1, 1, 0, 0, 0, 0, 0, 0, -1, 0, 0],
        [0, 0, 0, 1, 0, -1, 0, 0, 0, 0, 0, 0, -1, 0],
        [0, 0, 0, -1, 0, 1, 0, 0, 0, 0, 0, 0, -1, 0],
        [0, 0, 0, 0, 1, -1, 0, 0, 0, 0, 0, 0, 0, -1],
        [0, 0, 0, 0, -1, 1, 0, 0, 0, 0, 0, 0, 0, -1],
    ]
    assert build_primal_matrix(n, up_cov, incomp) == fig4_expected

    def eval_labeling(x, up_arcs, inc):
        for i, j in up_arcs:
            assert x[i] + 1 <= x[j]
        total = 0
        for i, j in inc:
            total = total + int_abs(x[i] - x[j])
        return total

    assert eval_labeling([0, 1, 2, 0, 0, 1], up_full, incomp) == 4
    assert eval_labeling([0, 1, 2, 0, 0, 0], up_full, incomp) == 3

    K_cov, rhs_cov, labels_cov = build_dual_matrix(n, up_cov, incomp)
    K_full, rhs_full, labels_full = build_dual_matrix(n, up_full, incomp)
    assert len(K_cov) == 14 and len(labels_cov) == 20
    assert len(K_full) == 14 and len(labels_full) == 23
    assert rhs_cov == rhs_full

    # Exact 13x13 minor = 2 (1 doubled pair {a1, a6} contributes det[[1,-1],[1,1]] = 2).
    rank_cols = [0, 1, 2, 3, 4, 6, 8, 9, 10, 12, 14, 16, 18]
    K_cov_red = K_cov[:5] + K_cov[6:]
    M13 = [[K_cov_red[r][c] for c in rank_cols] for r in range(13)]
    det13 = det_exact(M13)
    assert det13 == 2, det13
    rank_cols_full = [0, 2, 3, 5, 7, 9, 11, 12, 13, 15, 17, 19, 21]
    K_full_red = K_full[:5] + K_full[6:]
    M13_full = [[K_full_red[r][c] for c in rank_cols_full] for r in range(13)]
    det13_full = det_exact(M13_full)
    assert det13_full == 2, det13_full

    # Exact Fig. 5 doubled flow vector:
    # up: u_12=2 (4), u_23=1 (2), u_42=0, u_52=0
    # side: (1,4)=(1,1), (1,5)=(0,2), (1,6)=(0,2), (2,6)=(2,0),
    #       (3,6)=(2,0), (4,5)=(2,0), (4,6)=(0,2), (5,6)=(1,1)
    w2_fig5 = [4, 2, 0, 0, 1, 1, 0, 2, 0, 2, 2, 0, 2, 0, 2, 0, 0, 2, 1, 1]
    assert len(w2_fig5) == 20
    row = 0
    while row < len(K_cov):
        acc = 0
        col = 0
        while col < 20:
            acc = acc + K_cov[row][col] * w2_fig5[col]
            col = col + 1
        assert acc == rhs_cov[row] + rhs_cov[row], (row, acc, rhs_cov[row])
        row = row + 1
    assert w2_fig5[0] + w2_fig5[1] + w2_fig5[2] + w2_fig5[3] == 6

    x_opt = [0, 1, 2, 0, 0, 0]
    col = 0
    while col < 20:
        if w2_fig5[col] > 0:
            kind, i, j = labels_cov[col]
            if kind == "u":
                assert x_opt[j] == x_opt[i] + 1
            else:
                assert x_opt[i] >= x_opt[j]
        col = col + 1

    # 12 positive columns of Fig. 5 have exact 12x12 minor det = -4
    # (2 doubled pairs {a1, a4} and {a5, a6}, each giving a det-2 block).
    supp = [c for c in range(20) if w2_fig5[c] > 0]
    assert len(supp) == 12
    assert (labels_cov[4], labels_cov[5]) == (("s", 0, 3), ("s", 3, 0))
    assert (labels_cov[18], labels_cov[19]) == (("s", 4, 5), ("s", 5, 4))
    found_det12 = 0
    for rset in choose_indices(13, 12):
        M12 = [[K_cov_red[r][c] for c in supp] for r in rset]
        d12 = det_exact(M12)
        if d12 != 0:
            found_det12 = d12
            break
    assert found_det12 == -4, found_det12

    p = len(incomp)
    checked = 0

    def rec_y(idx, y_vec):
        nonlocal checked
        if idx == p:
            s2 = []
            for yv in y_vec:
                s_ij = 1 + yv
                s_ji = 1 - yv
                assert s_ij >= 0 and s_ji >= 0 and s_ij + s_ji == 2
                assert (s_ij, s_ji) in ((2, 0), (1, 1), (0, 2))
                assert s_ij - s_ji == yv + yv
                s2.append(s_ij)
                s2.append(s_ji)
            node = 0
            while node < n:
                lhs = 0
                rhs_val = 0
                pair_k = 0
                while pair_k < p:
                    i, j = incomp[pair_k]
                    coeff = 0
                    if i == node:
                        coeff = 1
                    elif j == node:
                        coeff = -1
                    lhs = lhs + coeff * s2[pair_k + pair_k] - coeff * s2[pair_k + pair_k + 1]
                    rhs_val = rhs_val + coeff * y_vec[pair_k]
                    pair_k = pair_k + 1
                assert lhs == rhs_val + rhs_val
                node = node + 1
            checked = checked + 1
            return
        for val in (-1, 0, 1):
            rec_y(idx + 1, y_vec + [val])

    rec_y(0, [])
    assert checked == 6561
    print(
        "POSET_Y_OK fig4_match=20x14 det13_cov="
        + str(det13)
        + " det13_full="
        + str(det13_full)
        + " fig5_tw=3 fig5_supp=12 det12="
        + str(found_det12)
        + " bijection_3pow8="
        + str(checked)
    )


def verify_poset_z():
    """Verify poset Z (Fig. 1, n=7) primal tw=9 and matching dual circulation sum=9."""
    n = 7
    cov_z = [(0, 1), (2, 1), (2, 3), (3, 4), (5, 4), (5, 6)]
    up_full, up_cov, incomp = build_poset_closure(n, cov_z)
    assert up_cov == cov_z
    x_z = [1, 2, 0, 1, 2, 1, 2]
    for i, j in up_full:
        assert x_z[i] + 1 <= x_z[j]
    total = 0
    for i, j in incomp:
        total = total + int_abs(x_z[i] - x_z[j])
    assert total == 9

    u_val = {(0, 1): 1, (2, 1): 0, (2, 3): 3, (3, 4): 3, (5, 4): 0, (5, 6): 2}
    pos_side = {
        (3, 0),
        (4, 0),
        (6, 0),
        (0, 2),
        (5, 2),
        (6, 2),
        (1, 3),
        (6, 3),
        (3, 5),
        (0, 5),
        (1, 5),
        (4, 1),
        (4, 6),
    }
    half_side = {(1, 6)}
    bal = [0] * n
    up_sum = 0
    for (i, j), val in u_val.items():
        bal[i] = bal[i] + (val + val)
        bal[j] = bal[j] - (val + val)
        up_sum = up_sum + val
        if val > 0:
            assert x_z[j] == x_z[i] + 1
    assert up_sum == 9
    for i, j in incomp:
        if (i, j) in pos_side:
            s2_ij, s2_ji = 2, 0
            assert x_z[i] >= x_z[j]
        elif (j, i) in pos_side:
            s2_ij, s2_ji = 0, 2
            assert x_z[j] >= x_z[i]
        else:
            assert (i, j) in half_side
            s2_ij, s2_ji = 1, 1
            assert x_z[i] == x_z[j]
        bal[i] = bal[i] + s2_ij - s2_ji
        bal[j] = bal[j] + s2_ji - s2_ij
    assert bal == [0] * n, bal
    print("POSET_Z_OK n=7 m_cov=6 p=" + str(len(incomp)) + " tw=9 dual_sum=9")


def verify_cycle_perturbation(
    name, n, up_arcs, incomp, scale, u_num, y_num, cycle, eps_num, require_nonint_q
):
    """Verify exact non-BFS cycle perturbation z +- eps*delta in Q and pullback to D."""
    m = len(up_arcs)
    p = len(incomp)
    assert len(u_num) == m and len(y_num) == p
    assert eps_num > 0 and scale > 0
    edge_map = {}
    idx = 0
    for i, j in up_arcs:
        edge_map[(i, j)] = ("u", idx, 1)
        edge_map[(j, i)] = ("u", idx, -1)
        idx = idx + 1
    idx = 0
    for i, j in incomp:
        edge_map[(i, j)] = ("y", idx, 1)
        edge_map[(j, i)] = ("y", idx, -1)
        idx = idx + 1

    def check_q(uv, yv):
        bal = [0] * n
        k = 0
        while k < m:
            i, j = up_arcs[k]
            assert uv[k] >= 0
            bal[i] = bal[i] + uv[k]
            bal[j] = bal[j] - uv[k]
            k = k + 1
        k = 0
        while k < p:
            i, j = incomp[k]
            assert -scale <= yv[k] <= scale
            bal[i] = bal[i] + yv[k]
            bal[j] = bal[j] - yv[k]
            k = k + 1
        assert bal == [0] * n, (name, bal)

    check_q(u_num, y_num)
    du = [0] * m
    dy = [0] * p
    L = len(cycle)
    assert L >= 3
    q = 0
    while q < L:
        nxt = q + 1
        if nxt == L:
            nxt = 0
        a = cycle[q]
        b = cycle[nxt]
        kind, e_idx, sgn = edge_map[(a, b)]
        if kind == "u":
            if require_nonint_q:
                _, rem = int_quot_rem(u_num[e_idx], scale)
                assert rem != 0
            du[e_idx] = sgn
        else:
            if require_nonint_q:
                _, rem = int_quot_rem(y_num[e_idx], scale)
                assert rem != 0
            dy[e_idx] = sgn
        q = q + 1

    u_plus = [u_num[k] + eps_num * du[k] for k in range(m)]
    u_minus = [u_num[k] - eps_num * du[k] for k in range(m)]
    y_plus = [y_num[k] + eps_num * dy[k] for k in range(p)]
    y_minus = [y_num[k] - eps_num * dy[k] for k in range(p)]
    check_q(u_plus, y_plus)
    check_q(u_minus, y_minus)
    assert [u_plus[k] + u_minus[k] for k in range(m)] == [u_num[k] + u_num[k] for k in range(m)]
    assert [y_plus[k] + y_minus[k] for k in range(p)] == [y_num[k] + y_num[k] for k in range(p)]
    k = 0
    while k < m:
        if du[k] != 0:
            assert u_num[k] > 0
        k = k + 1
    k = 0
    while k < p:
        if dy[k] != 0:
            assert scale + y_num[k] > 0 and scale - y_num[k] > 0
        k = k + 1
    print(
        "CYCLE_PERTURB_OK "
        + name
        + " scale="
        + str(scale)
        + " eps_num="
        + str(eps_num)
        + " cycle_len="
        + str(L)
    )


def main():
    ast_self_audit()
    check_trivial_edge_cases()

    for name, n, cov in [
        ("1+1", 2, []),
        ("1+1+1", 3, []),
        ("2+1", 3, [(0, 1)]),
        ("2+2", 4, [(0, 1), (2, 3)]),
        ("N", 4, [(0, 1), (2, 1), (2, 3)]),
    ]:
        _, up_cov, incomp = build_poset_closure(n, cov)
        check_all_bfs(name, n, up_cov, incomp)

    verify_poset_y_and_bijection()
    verify_poset_z()

    _, up_a3, inc_a3 = build_poset_closure(3, [])
    verify_cycle_perturbation(
        "1+1+1_all_half", 3, up_a3, inc_a3, 1, [], [0, 0, 0], [0, 1, 2], 1, False
    )
    _, up_21, inc_21 = build_poset_closure(3, [(0, 1)])
    verify_cycle_perturbation(
        "2+1_frac_up_side", 3, up_21, inc_21, 3, [1], [-1, 1], [0, 1, 2], 1, True
    )
    _, up_y, inc_y = build_poset_closure(6, [(0, 1), (1, 2), (3, 1), (4, 1)])
    verify_cycle_perturbation(
        "Y_frac_side_triangle",
        6,
        up_y,
        inc_y,
        3,
        [6, 3, 0, 0],
        [-1, -2, -3, 3, 3, 2, -3, 0],
        [0, 3, 4],
        1,
        True,
    )

    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
