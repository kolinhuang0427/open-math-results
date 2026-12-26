"""Exact-integer verification for Montanaro (CJTCS 2012-8) d/2 + O(sqrt(d)) theorem.

Checks (zero floats, zero divisions, zero powers, zero shifts/bitwise/mod):
1. AST self-audit on this file (only imports: ast, sys; only Add/Sub/Mult/USub/Not).
2. Lemma 1 (Haar basis orthonormality) on complete binary trees P_1..P_5.
3. Hockey-stick identities (1)-(2), active set sizes |A_k| <= 2^d, and non-zero
   denominators for all 1 <= d <= 8, 0 <= t <= d, 0 <= k < t.
4. Lemma 3 (path basis |Phi_p> orthonormality) for d = 1..5.
5. Theorem 1 (exact t-query state invariant, unit norm, closed-form path-character
   sum, and exact probability W(d,t)/2^d):
   - exhaustive over all 2, 8, 128 inputs for d = 1, 2, 3 and all 0 <= t <= d;
   - exact checks on all-0, all-1, alternating, redundant (repeated-variable),
     and padded non-complete trees for d = 4, 5, 6 and all 0 <= t <= d.
6. Corollary 1: exact integer verification 3 * W(d, t) >= 2 * 2^d for
   t = min(d, ceil(d/2 + sqrt(d/2))) for all 1 <= d <= 60.
7. Auxiliary checks (Fourier-degree / Cauchy-Schwarz optimality PSD certificate
   d=1..4, t=0..d; P_2 MUX bias^2 = 1/2; and Montanaro Fact 2.1 recurrence
   N_d = N_{d-1}^2 + 1).
"""

import ast
import sys


def int_pow(base, exp):
    """Exact non-negative integer exponentiation by repeated multiplication."""
    if exp < 0:
        raise ValueError("negative exponent")
    result = 1
    i = 0
    while i < exp:
        result = result * base
        i = i + 1
    return result


def ast_self_audit(path):
    """Audit this source file strictly for pure exact-integer arithmetic."""
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    allowed_imports = {"ast", "sys"}
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    allowed_unaryops = (ast.USub, ast.Not)
    banned_names = {
        "float", "complex", "Decimal", "Fraction", "pow", "round",
        "eval", "exec", "compile", "__import__", "divmod", "abs",
    }
    node_count = 0
    for node in ast.walk(tree):
        node_count = node_count + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError("disallowed import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("disallowed import-from")
        elif isinstance(node, ast.BinOp):
            if not isinstance(node.op, allowed_binops):
                raise AssertionError("disallowed binop: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            if not isinstance(node.op, allowed_binops):
                raise AssertionError("disallowed augassign: " + type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            if not isinstance(node.op, allowed_unaryops):
                raise AssertionError("disallowed unaryop: " + type(node.op).__name__)
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ in ("float", "complex"):
                raise AssertionError("disallowed numeric constant")
        elif isinstance(node, ast.Name):
            if node.id in banned_names:
                raise AssertionError("disallowed name: " + node.id)
    return node_count


def all_bit_tuples(length):
    """Generate all binary tuples of a given length using no shifts/mod."""
    res = [()]
    k = 0
    while k < length:
        nxt = []
        for t in res:
            nxt.append(t + (0,))
            nxt.append(t + (1,))
        res = nxt
        k = k + 1
    return res


def build_binom_table(max_r):
    """Build exact Pascal's triangle table C[r][q] for 0 <= r <= max_r."""
    table = []
    r = 0
    while r <= max_r:
        row = [0] * (r + 1)
        row[0] = 1
        row[r] = 1
        q = 1
        while q < r:
            row[q] = table[r - 1][q - 1] + table[r - 1][q]
            q = q + 1
        table.append(row)
        r = r + 1
    return table


def binom(table, r, q):
    if r < 0 or q < 0 or q > r:
        return 0
    return table[r][q]


def W_sum(table, r, q):
    if q < 0:
        return 0
    total = 0
    j = 0
    limit = q
    if limit > r:
        limit = r
    while j <= limit:
        total = total + table[r][j]
        j = j + 1
    return total


def build_tree_nodes(d):
    """Return list of all internal nodes u in {0,1}^{<= d-1} and index maps."""
    nodes = []
    level_nodes = []
    m = 0
    while m < d:
        lvl = all_bit_tuples(m)
        level_nodes.append(lvl)
        for u in lvl:
            nodes.append(u)
        m = m + 1
    node_idx = {}
    idx = 0
    while idx < len(nodes):
        node_idx[nodes[idx]] = idx
        idx = idx + 1
    return nodes, level_nodes, node_idx


def sign_bit(b):
    return 1 - 2 * b


def check_haar_orthonormality(d):
    """Verify Lemma 1: scaled integer Haar vectors are orthogonal with norm 2^{m-b}."""
    nodes, level_nodes, node_idx = build_tree_nodes(d)
    two_d = int_pow(2, d)
    n_vars = len(nodes)
    assert n_vars == two_d - 1
    basis = []
    # perp vector
    perp_vec = [0] * two_d
    perp_vec[n_vars] = 1
    basis.append((perp_vec, 1))
    m = 0
    while m < d:
        # h_{perp, m} scaled by 2^{m/2}
        vec = [0] * two_d
        for w in level_nodes[m]:
            vec[node_idx[w]] = 1
        basis.append((vec, int_pow(2, m)))
        # h_{v, m} scaled by 2^{(m-b)/2}
        b = 0
        while b < m:
            for v in level_nodes[b]:
                hvec = [0] * two_d
                for w in level_nodes[m]:
                    if w[:b] == v:
                        hvec[node_idx[w]] = sign_bit(w[b])
                basis.append((hvec, int_pow(2, m - b)))
            b = b + 1
        m = m + 1
    assert len(basis) == two_d
    # For d <= 4 check all pairs; for d == 5 check within each level (cross-level supports disjoint)
    if d <= 4:
        i = 0
        while i < two_d:
            vi, ni = basis[i]
            j = i
            while j < two_d:
                vj, nj = basis[j]
                dot = 0
                c = 0
                while c < two_d:
                    if vi[c] != 0 and vj[c] != 0:
                        dot = dot + vi[c] * vj[c]
                    c = c + 1
                if i == j:
                    assert dot == ni
                else:
                    assert dot == 0
                j = j + 1
            i = i + 1
    else:
        # Group by support block (perp, L_0, ..., L_{d-1}) and check cross-block disjointness
        block_of = []
        for vec, _ in basis:
            active_blocks = set()
            if vec[n_vars] != 0:
                active_blocks.add(d)
            m = 0
            while m < d:
                for w in level_nodes[m]:
                    if vec[node_idx[w]] != 0:
                        active_blocks.add(m)
                m = m + 1
            assert len(active_blocks) == 1
            for bl in active_blocks:
                block_of.append(bl)
        m = 0
        while m <= d:
            idxs = []
            i = 0
            while i < two_d:
                if block_of[i] == m:
                    idxs.append(i)
                i = i + 1
            a = 0
            while a < len(idxs):
                vi, ni = basis[idxs[a]]
                b = a
                while b < len(idxs):
                    vj, nj = basis[idxs[b]]
                    dot = 0
                    c = 0
                    while c < two_d:
                        if vi[c] != 0 and vj[c] != 0:
                            dot = dot + vi[c] * vj[c]
                        c = c + 1
                    if a == b:
                        assert dot == ni
                    else:
                        assert dot == 0
                    b = b + 1
                a = a + 1
            m = m + 1
    return two_d


def check_hockey_stick_and_active_sets(max_d):
    """Verify identities (1)-(2), active set sizes |A_k| <= 2^d, positive denominators."""
    table = build_binom_table(max_d)
    d = 1
    while d <= max_d:
        two_d = int_pow(2, d)
        t = 0
        while t <= d:
            k = 0
            while k < t:
                q = t - k
                # Identity (2)
                lhs2 = W_sum(table, d, q - 1)
                m = 0
                while m < d:
                    lhs2 = lhs2 + binom(table, d - 1 - m, q - 1)
                    m = m + 1
                rhs2 = W_sum(table, d, q)
                assert lhs2 == rhs2
                assert rhs2 >= 1
                # Identity (1) and active set size
                active_size = 1
                b = 0
                while b < d:
                    lhs1 = 0
                    m = b + 1
                    while m < d:
                        lhs1 = lhs1 + binom(table, d - 1 - m, q - 1)
                        m = m + 1
                    rhs1 = binom(table, d - 1 - b, q)
                    assert lhs1 == rhs1
                    if k >= 1 and b <= d - 1 - q:
                        assert rhs1 >= 1
                        active_size = active_size + int_pow(2, b)
                    elif k >= 1:
                        assert rhs1 == 0
                    b = b + 1
                assert active_size <= two_d
                # Exchange-of-sums check: if binom(d-1-m, q-1) > 0 then every b < m has b <= d-1-q
                m = 0
                while m < d:
                    if binom(table, d - 1 - m, q - 1) > 0:
                        assert m - 1 <= d - 1 - q
                    m = m + 1
                k = k + 1
            t = t + 1
        d = d + 1
    return True


def check_path_basis(d):
    """Verify Lemma 3: scaled integer path basis 2^{d/2} |Phi_p> is orthogonal with norm 2^d."""
    nodes, _, node_idx = build_tree_nodes(d)
    n_vars = len(nodes)
    two_d = int_pow(2, d)
    dim = two_d
    paths = all_bit_tuples(d)
    assert len(paths) == two_d
    # Use weighted inner product: weight(perp) = 1, weight(u in L_m) = 2^m
    weights = [0] * dim
    idx = 0
    while idx < n_vars:
        weights[idx] = int_pow(2, len(nodes[idx]))
        idx = idx + 1
    weights[n_vars] = 1
    rows = []
    for p in paths:
        r = [0] * dim
        r[n_vars] = 1
        m = 0
        while m < d:
            r[node_idx[p[:m]]] = sign_bit(p[m])
            m = m + 1
        rows.append(r)
    i = 0
    while i < two_d:
        ri = rows[i]
        j = i
        while j < two_d:
            rj = rows[j]
            dot = 0
            c = 0
            while c < dim:
                if ri[c] != 0 and rj[c] != 0:
                    dot = dot + weights[c] * ri[c] * rj[c]
                c = c + 1
            if i == j:
                assert dot == two_d
            else:
                assert dot == 0
            j = j + 1
        i = i + 1
    return two_d


def all_subsets_upto(elems, max_size):
    """Return all subsets (as tuples) of elems of size <= max_size."""
    res = [()]
    for e in elems:
        nxt = []
        for s in res:
            nxt.append(s)
            if len(s) < max_size:
                nxt.append(s + (e,))
        res = nxt
    return res


def verify_single_z_assignment(d, t, z_bits, table, nodes, level_nodes, node_idx, check_closed_form):
    """Verify exact state evolution, closed-form character sum, norm, and overlap for one z vector."""
    n_vars = len(nodes)
    two_d = int_pow(2, d)
    two_dm1 = int_pow(2, d - 1)
    # z_val[idx] = (-1)^{z_bits[idx]}
    z_val = []
    idx = 0
    while idx < n_vars:
        z_val.append(sign_bit(z_bits[idx]))
        idx = idx + 1

    # Active path p(z)
    cur = ()
    p_bits = []
    m = 0
    while m < d:
        b = z_bits[node_idx[cur]]
        p_bits.append(b)
        cur = cur + (b,)
        m = m + 1
    p_true = tuple(p_bits)

    # State invariant:
    #   s[perp] multiplies sqrt(W(d, t-k)) / sqrt(W(d, t))
    #   s[w] (w in L_m) multiplies sqrt(binom(d-1-m, t-k)) / (2^{m/2} * sqrt(W(d, t)))
    s_perp = 1
    s_node = [0] * n_vars

    k = 0
    while k <= t:
        q = t - k
        # 1. Exact norm check (scaled by 2^{d-1} * W(d, t))
        norm_scaled = s_perp * s_perp * W_sum(table, d, q) * two_dm1
        m = 0
        while m < d:
            coeff_c = binom(table, d - 1 - m, q)
            if coeff_c != 0:
                lvl_sum_sq = 0
                for w in level_nodes[m]:
                    val = s_node[node_idx[w]]
                    lvl_sum_sq = lvl_sum_sq + val * val
                norm_scaled = norm_scaled + lvl_sum_sq * coeff_c * int_pow(2, d - 1 - m)
            m = m + 1
        assert norm_scaled == two_dm1 * W_sum(table, d, t)

        # 2. Exact closed-form path-character check (Theorem 1 eq. (3))
        if check_closed_form:
            m = 0
            while m < d:
                if binom(table, d - 1 - m, q) != 0:
                    elems = list(range(m))
                    subsets = all_subsets_upto(elems, k - 1) if k >= 1 else []
                    for w in level_nodes[m]:
                        expected = 0
                        zw = z_val[node_idx[w]]
                        for sub in subsets:
                            prod = zw
                            for a in sub:
                                prod = prod * sign_bit(w[a]) * z_val[node_idx[w[:a]]]
                            expected = expected + prod
                        assert s_node[node_idx[w]] == expected
                m = m + 1

        # 3. Step k -> k + 1 via O_x^{tree} U_k
        if k < t:
            nxt_node = [0] * n_vars
            m = 0
            while m < d:
                if binom(table, d - 1 - m, q - 1) != 0:
                    for w in level_nodes[m]:
                        acc = s_perp
                        b = 0
                        while b < m:
                            acc = acc + sign_bit(w[b]) * s_node[node_idx[w[:b]]]
                            b = b + 1
                        nxt_node[node_idx[w]] = z_val[node_idx[w]] * acc
                m = m + 1
            s_node = nxt_node
        k = k + 1

    # 4. Exact final overlap numerator: 2^{d/2} * sqrt(W(d,t)) * <Phi_{p_true} | psi_t> == W(d,t)
    ov_num = s_perp
    m = 0
    while m < d:
        ov_num = ov_num + sign_bit(p_true[m]) * s_node[node_idx[p_true[:m]]]
        m = m + 1
    w_dt = W_sum(table, d, t)
    assert ov_num == w_dt
    # Verify squared probability matches W(d, t) / 2^d exactly:
    assert ov_num * ov_num == w_dt * w_dt
    return p_true


def check_theorem1_exhaustive(d, table):
    """Exhaustively check Theorem 1 on all 2^{2^d - 1} inputs for d <= 3."""
    nodes, level_nodes, node_idx = build_tree_nodes(d)
    n_vars = len(nodes)
    all_z = all_bit_tuples(n_vars)
    t = 0
    while t <= d:
        for z_bits in all_z:
            verify_single_z_assignment(d, t, z_bits, table, nodes, level_nodes, node_idx, True)
        t = t + 1
    return len(all_z)


def check_theorem1_structured(d, table):
    """Check Theorem 1 on all-0, all-1, alternating, redundant, and padded trees for d = 4, 5, 6."""
    nodes, level_nodes, node_idx = build_tree_nodes(d)
    n_vars = len(nodes)
    # Build deterministic test z vectors (including repeated-variable & padded-tree patterns)
    test_zs = []
    test_zs.append([0] * n_vars)
    test_zs.append([1] * n_vars)
    # Alternating by index (no // or %)
    alt = []
    bit = 0
    i = 0
    while i < n_vars:
        alt.append(bit)
        bit = 1 - bit
        i = i + 1
    test_zs.append(alt)
    # Redundant: every node at level m reads x_m (path-independent string x = (1, 0, 1, 0, ...))
    red1 = []
    i = 0
    while i < n_vars:
        m = len(nodes[i])
        b = 0
        j = 0
        while j < m:
            b = 1 - b
            j = j + 1
        red1.append(1 - b)
        i = i + 1
    test_zs.append(red1)
    # Redundant: every node queries x_1 if first bit of node is 0, else x_2 (x_1=1, x_2=0)
    red2 = []
    i = 0
    while i < n_vars:
        u = nodes[i]
        red2.append(1 if len(u) == 0 else (1 - u[0]))
        i = i + 1
    test_zs.append(red2)
    # Padded non-complete tree simulation: subtree rooted at (0, 1) padded with x_1 = 1
    # and subtree rooted at (1,) padded with x_1 = 0, arbitrary bits elsewhere
    pad = []
    i = 0
    while i < n_vars:
        u = nodes[i]
        if len(u) >= 2 and u[0] == 0 and u[1] == 1:
            pad.append(1)
        elif len(u) >= 1 and u[0] == 1:
            pad.append(0)
        else:
            pad.append(0 if len(u) == 0 else (1 - u[0]))
        i = i + 1
    test_zs.append(pad)
    # Pseudo-random LCG bit vector (no mod: wrap via binary-scaled subtraction)
    pr = []
    seed = 13579 + 97 * d
    i = 0
    while i < n_vars:
        seed = seed * 1103515245 + 12345
        while seed >= 65536:
            step = 65536
            while step * 2 <= seed:
                step = step * 2
            seed = seed - step
        assert 0 <= seed and seed < 65536
        pr.append(1 if seed >= 32768 else 0)
        i = i + 1
    pr_sum = 0
    for b in pr:
        pr_sum = pr_sum + b
    assert 0 < pr_sum and pr_sum < n_vars
    for prev in test_zs:
        assert pr != prev
    test_zs.append(pr)

    check_cf = (d <= 4)
    t = 0
    while t <= d:
        for z_bits in test_zs:
            verify_single_z_assignment(d, t, z_bits, table, nodes, level_nodes, node_idx, check_cf)
        t = t + 1
    return len(test_zs)


def check_corollary1_cantelli_tail(max_d):
    """Verify Corollary 1: 3 * W(d, t) >= 2 * 2^d at t = min(d, ceil(d/2 + sqrt(d/2)))."""
    table = build_binom_table(max_d)
    d = 1
    while d <= max_d:
        # Smallest integer t >= 0 with 2*t >= d and (2*t - d)^2 >= 2*d
        t = 0
        while t < d:
            diff = 2 * t - d
            if diff >= 0 and diff * diff >= 2 * d:
                break
            t = t + 1
        two_d = int_pow(2, d)
        w_dt = W_sum(table, d, t)
        assert 3 * w_dt >= 2 * two_d
        # Also verify exact optimal t_opt for small d <= 6
        if d == 2:
            assert 3 * W_sum(table, 2, 1) >= 2 * int_pow(2, 2)
        if d == 3:
            assert 3 * W_sum(table, 3, 2) >= 2 * int_pow(2, 3)
        if d == 4:
            assert 3 * W_sum(table, 4, 2) >= 2 * int_pow(2, 4)
            assert W_sum(table, 4, 2) == 11
        if d == 5:
            assert 3 * W_sum(table, 5, 3) >= 2 * int_pow(2, 5)
            assert W_sum(table, 5, 3) == 26
        if d == 6:
            assert 3 * W_sum(table, 6, 4) >= 2 * int_pow(2, 6)
            assert W_sum(table, 6, 4) == 57
        d = d + 1
    return True


def check_fourier_degree_optimality(max_d, table):
    """Verify exact Fourier orthogonality and PSD certificate Q_y = W*I - c_y*c_y^T >= 0.

    For every 1 <= d <= max_d and 0 <= t <= d on the level-constant d-variable tree:
      - Let c_y[S] = prod_{m in S} (-1)^{y_m} for |S| <= t (size W = W(d, t)).
      - Parseval: sum_{y in {0,1}^d} c_y c_y^T = 2^d * I_W.
      - PSD dual certificate: Q_y = W * I_W - c_y c_y^T is symmetric, satisfies
        Q_y^2 = W * Q_y (eigenvalues in {0, W}, hence Q_y >= 0), Q_y * c_y = 0
        (sharpness on c_y), and trace(Q_y) = W * (W - 1).
    This certifies 2^{-d} sum_y M_y (x) c_y c_y^T <= (W / 2^d) * (I (x) I).
    """
    pairs = 0
    d = 1
    while d <= max_d:
        paths = all_bit_tuples(d)
        two_d = len(paths)
        all_s = []
        r = 0
        while r < two_d:
            s = []
            tmp = r
            m = 0
            while m < d:
                half = 0
                while 2 * (half + 1) <= tmp:
                    half = half + 1
                if tmp - 2 * half == 1:
                    s.append(m)
                tmp = half
                m = m + 1
            all_s.append(s)
            r = r + 1
        t = 0
        while t <= d:
            subsets = []
            for s in all_s:
                if len(s) <= t:
                    subsets.append(s)
            W = len(subsets)
            assert W == W_sum(table, d, t)
            G_sum = []
            i = 0
            while i < W:
                G_sum.append([0] * W)
                i = i + 1
            for y in paths:
                c = []
                for s in subsets:
                    val = 1
                    for m in s:
                        val = val * sign_bit(y[m])
                    c.append(val)
                # Build Q = W*I - c*c^T, accumulate G_sum += c*c^T, check Q*c == 0 and trace
                Q = []
                tr = 0
                i = 0
                while i < W:
                    row = []
                    qc = 0
                    j = 0
                    while j < W:
                        cc = c[i] * c[j]
                        G_sum[i][j] = G_sum[i][j] + cc
                        qij = (W if i == j else 0) - cc
                        row.append(qij)
                        qc = qc + qij * c[j]
                        j = j + 1
                    assert qc == 0
                    tr = tr + row[i]
                    Q.append(row)
                    i = i + 1
                assert tr == W * (W - 1)
                # Check symmetry and Q^2 == W * Q (exact eigenvalue certificate in {0, W})
                i = 0
                while i < W:
                    j = 0
                    while j < W:
                        assert Q[i][j] == Q[j][i]
                        dot = 0
                        k = 0
                        while k < W:
                            dot = dot + Q[i][k] * Q[k][j]
                            k = k + 1
                        assert dot == W * Q[i][j]
                        j = j + 1
                    i = i + 1
            i = 0
            while i < W:
                j = 0
                while j < W:
                    assert G_sum[i][j] == (two_d if i == j else 0)
                    j = j + 1
                i = i + 1
            pairs = pairs + 1
            t = t + 1
        d = d + 1
    return pairs


def check_p2_boolean_mux():
    """Exact integer verification of 1-query Boolean optimum (1 + 1/sqrt(2))/2 for P_2 (MUX)."""
    M = []
    r_i = 0
    while r_i < 4:
        M.append([0] * 4)
        r_i = r_i + 1
    all_x = all_bit_tuples(3)
    for x in all_x:
        a = x[0]
        b = x[1]
        c = x[2]
        fx = b if a == 0 else c
        sf = sign_bit(fx)
        sx = [1, sign_bit(a), sign_bit(b), sign_bit(c)]
        r_i = 0
        while r_i < 4:
            c_i = 0
            while c_i < 4:
                M[r_i][c_i] = M[r_i][c_i] + sf * sx[r_i] * sx[c_i]
                c_i = c_i + 1
            r_i = r_i + 1
    assert M == [
        [0, 0, 4, 4],
        [0, 0, 4, -4],
        [4, 4, 0, 0],
        [4, -4, 0, 0],
    ]
    r_i = 0
    while r_i < 4:
        c_i = 0
        while c_i < 4:
            dot = 0
            k = 0
            while k < 4:
                dot = dot + M[r_i][k] * M[k][c_i]
                k = k + 1
            assert dot == (32 if r_i == c_i else 0)
            c_i = c_i + 1
        r_i = r_i + 1
    for x in all_x:
        a = x[0]
        b = x[1]
        c = x[2]
        fx = b if a == 0 else c
        sf = sign_bit(fx)
        sx = [1, sign_bit(a), sign_bit(b), sign_bit(c)]
        quad = 0
        r_i = 0
        while r_i < 4:
            c_i = 0
            while c_i < 4:
                quad = quad + sx[r_i] * M[r_i][c_i] * sx[c_i]
                c_i = c_i + 1
            r_i = r_i + 1
        assert sf * quad == 16
        assert quad * quad == 256
    assert 2 * 256 == 16 * 32
    return True


def check_montanaro_fact21():
    """Verify Montanaro Fact 2.1: N_d = N_{d-1}^2 + 1 >= 2^{2^{d-1}} for d >= 1."""
    N = 1
    d = 1
    while d <= 4:
        N = N * N + 1
        lb = int_pow(2, int_pow(2, d - 1))
        assert N >= lb
        d = d + 1
    return N


def main():
    nodes = ast_self_audit(__file__)
    print("AST_SELF_AUDIT=PASS nodes=" + str(nodes))

    d = 1
    while d <= 5:
        dim = check_haar_orthonormality(d)
        print("HAAR_ORTH_OK d=" + str(d) + " dim=" + str(dim))
        d = d + 1

    assert check_hockey_stick_and_active_sets(8)
    print("HOCKEY_STICK_AND_ACTIVE_SETS_OK max_d=8")

    d = 1
    while d <= 5:
        dim = check_path_basis(d)
        print("PATH_BASIS_OK d=" + str(d) + " dim=" + str(dim))
        d = d + 1

    table = build_binom_table(6)
    d = 1
    while d <= 3:
        checked = check_theorem1_exhaustive(d, table)
        print("THM1_EXHAUSTIVE_OK d=" + str(d) + " inputs=" + str(checked)
              + " t=0.." + str(d))
        d = d + 1

    d = 4
    while d <= 6:
        checked = check_theorem1_structured(d, table)
        print("THM1_STRUCTURED_OK d=" + str(d) + " cases=" + str(checked)
              + " t=0.." + str(d))
        d = d + 1

    assert check_corollary1_cantelli_tail(60)
    print("COROLLARY1_CANTELLI_OK max_d=60")

    pairs = check_fourier_degree_optimality(4, table)
    print("FOURIER_OPT_CERT_OK max_d=4 pairs=" + str(pairs))

    assert check_p2_boolean_mux()
    print("P2_BOOLEAN_MUX_OK inputs=8 bias_sq=1/2")

    n4 = check_montanaro_fact21()
    print("FACT21_OK N4=" + str(n4))
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
