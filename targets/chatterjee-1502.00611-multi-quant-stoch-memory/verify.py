import ast
import sys


def self_audit():
    with open(sys.argv[0], "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)
    imports = set()
    binops = set()
    augops = set()
    unops = set()
    fconsts = 0
    open_calls = 0
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            imports.add(node.module or "")
        elif isinstance(node, ast.BinOp):
            binops.add(type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            augops.add(type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            unops.add(type(node.op).__name__)
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            fconsts = fconsts + 1
        elif isinstance(node, ast.Attribute) and node.attr == "open":
            raise AssertionError("forbidden .open attribute")
        elif isinstance(node, ast.Name) and node.id == "__import__":
            raise AssertionError("forbidden __import__")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == "open":
                open_calls = open_calls + 1
    assert sorted(imports) == ["ast", "sys"], imports
    assert binops.issubset({"Add", "Mult", "Sub"}), binops
    assert not augops, augops
    assert unops.issubset({"Not", "USub"}), unops
    assert fconsts == 0, fconsts
    assert open_calls == 1, open_calls
    return (
        "AST_SELF_AUDIT=PASS"
        + " imports=" + str(sorted(imports))
        + " binops=" + str(sorted(binops))
        + " augops=" + str(sorted(augops))
        + " unops=" + str(sorted(unops))
        + " fconsts=" + str(fconsts)
        + " open_calls=" + str(open_calls)
        + " nodes=" + str(nodes)
    )


# Exact rational arithmetic as reduced integer pairs (num, den) with den > 0,
# using zero division/modulo operators (repeated doubling subtraction only).
def int_divmod(a, b):
    assert b > 0
    neg = False
    if a < 0:
        neg = True
        a = -a
    q = 0
    rem = a
    pows = []
    mults = []
    c = b
    k = 1
    while c <= rem:
        pows.append(c)
        mults.append(k)
        c = c + c
        k = k + k
    idx = len(pows) - 1
    while idx >= 0:
        if rem >= pows[idx]:
            rem = rem - pows[idx]
            q = q + mults[idx]
        idx = idx - 1
    if neg:
        assert rem == 0
        q = -q
    return q, rem


def int_mod_nonneg(a, b):
    assert a >= 0 and b > 0
    _, r = int_divmod(a, b)
    return r


def int_gcd(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        r = int_mod_nonneg(a, b)
        a = b
        b = r
    return a


def q_norm(num, den):
    assert den != 0
    if den < 0:
        num = -num
        den = -den
    if num == 0:
        return (0, 1)
    g = int_gcd(num, den)
    if g > 1:
        num, r1 = int_divmod(num, g)
        den, r2 = int_divmod(den, g)
        assert r1 == 0 and r2 == 0
    return (num, den)


def q_add(a, b):
    return q_norm(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def q_sub(a, b):
    return q_norm(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def q_mul(a, b):
    return q_norm(a[0] * b[0], a[1] * b[1])


def q_div(a, b):
    assert b[0] != 0
    return q_norm(a[0] * b[1], a[1] * b[0])


def q_neg(a):
    return (-a[0], a[1])


def q_lt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def q_le(a, b):
    return a[0] * b[1] <= b[0] * a[1]


def q_ge(a, b):
    return a[0] * b[1] >= b[0] * a[1]


def q_eq(a, b):
    return a[0] * b[1] == b[0] * a[1]


ZERO = (0, 1)
ONE = (1, 1)


def find_nullspace_vector(mat, ncols):
    # Compute one non-zero vector d in Q^ncols with mat * d = 0 using exact RREF.
    # Requires ncols > rank(mat).
    nrows = len(mat)
    a = []
    r = 0
    while r < nrows:
        row = []
        c = 0
        while c < ncols:
            row.append(mat[r][c])
            c = c + 1
        a.append(row)
        r = r + 1
    piv_cols = []
    piv_row = 0
    col = 0
    while col < ncols and piv_row < nrows:
        found = -1
        rr = piv_row
        while rr < nrows:
            if a[rr][col][0] != 0:
                found = rr
                break
            rr = rr + 1
        if found == -1:
            col = col + 1
            continue
        if found != piv_row:
            tmp = a[piv_row]
            a[piv_row] = a[found]
            a[found] = tmp
        pv = a[piv_row][col]
        c = col
        while c < ncols:
            a[piv_row][c] = q_div(a[piv_row][c], pv)
            c = c + 1
        rr = 0
        while rr < nrows:
            if rr != piv_row and a[rr][col][0] != 0:
                fac = a[rr][col]
                c = col
                while c < ncols:
                    a[rr][c] = q_sub(a[rr][c], q_mul(fac, a[piv_row][c]))
                    c = c + 1
            rr = rr + 1
        piv_cols.append(col)
        piv_row = piv_row + 1
        col = col + 1
    if len(piv_cols) == ncols:
        return None
    piv_set = set(piv_cols)
    free_col = -1
    c = 0
    while c < ncols:
        if c not in piv_set:
            free_col = c
            break
        c = c + 1
    assert free_col != -1
    d = [ZERO] * ncols
    d[free_col] = ONE
    rr = 0
    while rr < len(piv_cols):
        pc = piv_cols[rr]
        d[pc] = q_neg(a[rr][free_col])
        rr = rr + 1
    # Verify mat * d == 0
    rr = 0
    while rr < nrows:
        s = ZERO
        c = 0
        while c < ncols:
            s = q_add(s, q_mul(mat[rr][c], d[c]))
            c = c + 1
        assert s == ZERO, (rr, s)
        rr = rr + 1
    return d


def reduce_to_bfs(mat, rhs, x_init):
    # Exact support reduction: while active variables > nrows, find non-zero nullspace
    # vector d on active columns and step x <- x - t*d until at least one positive
    # entry hits zero (exact BFS / Caratheodory pivot).
    nrows = len(mat)
    ncols = len(x_init)
    x = list(x_init)
    # Check feasibility of x_init
    r = 0
    while r < nrows:
        s = ZERO
        c = 0
        while c < ncols:
            assert q_ge(x[c], ZERO)
            s = q_add(s, q_mul(mat[r][c], x[c]))
            c = c + 1
        assert q_eq(s, rhs[r]), (r, s, rhs[r])
        r = r + 1
    while True:
        active = []
        c = 0
        while c < ncols:
            if x[c][0] > 0:
                active.append(c)
            c = c + 1
        if len(active) <= nrows:
            break
        sub_mat = []
        r = 0
        while r < nrows:
            row = []
            for ac in active:
                row.append(mat[r][ac])
            sub_mat.append(row)
            r = r + 1
        d = find_nullspace_vector(sub_mat, len(active))
        assert d is not None
        # Ensure at least one entry of d is strictly positive (negate if needed).
        has_pos = False
        i = 0
        while i < len(active):
            if d[i][0] > 0:
                has_pos = True
                break
            i = i + 1
        if not has_pos:
            i = 0
            while i < len(active):
                d[i] = q_neg(d[i])
                i = i + 1
        # Choose minimum ratio t = x[active[i]] / d[i] over d[i] > 0.
        best_t = None
        i = 0
        while i < len(active):
            if d[i][0] > 0:
                ratio = q_div(x[active[i]], d[i])
                if best_t is None or q_lt(ratio, best_t):
                    best_t = ratio
            i = i + 1
        assert best_t is not None and best_t[0] > 0
        i = 0
        while i < len(active):
            ac = active[i]
            x[ac] = q_sub(x[ac], q_mul(best_t, d[i]))
            assert q_ge(x[ac], ZERO)
            i = i + 1
    # Verify final feasibility and support bound <= nrows
    supp = 0
    c = 0
    while c < ncols:
        assert q_ge(x[c], ZERO)
        if x[c][0] > 0:
            supp = supp + 1
        c = c + 1
    assert supp <= nrows
    r = 0
    while r < nrows:
        s = ZERO
        c = 0
        while c < ncols:
            s = q_add(s, q_mul(mat[r][c], x[c]))
            c = c + 1
        assert q_eq(s, rhs[r]), (r, s, rhs[r])
        r = r + 1
    return x


def check_lp_l_reduction(n, alpha_c, pairs, e_vec, p_vec, joint_p=None):
    # pairs: list of dicts {c: mec_idx, nset: frozenset, u: [q], w: q, yes: bool (if joint)}
    # Verify original LP coupling constraints and reduce via BFS.
    num_mecs = len(alpha_c)
    num_p = len(pairs)
    num_slacks = n + n
    if joint_p is not None:
        num_slacks = num_slacks + 1
    nrows = num_mecs + num_slacks
    ncols = num_p + num_slacks

    # Compute original slacks
    ex_sum = [ZERO] * n
    sat_sum = [ZERO] * n
    joint_sum = ZERO
    c_sum = [ZERO] * num_mecs
    for pr in pairs:
        mc = pr["c"]
        wt = q_mul(alpha_c[mc], pr["w"])
        c_sum[mc] = q_add(c_sum[mc], pr["w"])
        i = 0
        while i < n:
            ex_sum[i] = q_add(ex_sum[i], q_mul(wt, pr["u"][i]))
            if i in pr["nset"]:
                sat_sum[i] = q_add(sat_sum[i], wt)
            i = i + 1
        if joint_p is not None and pr["yes"]:
            joint_sum = q_add(joint_sum, wt)
    mc = 0
    while mc < num_mecs:
        assert q_eq(c_sum[mc], ONE)
        mc = mc + 1
    x_init = []
    for pr in pairs:
        x_init.append(pr["w"])
    i = 0
    while i < n:
        sl = q_sub(ex_sum[i], e_vec[i])
        assert q_ge(sl, ZERO)
        x_init.append(sl)
        i = i + 1
    i = 0
    while i < n:
        sl = q_sub(sat_sum[i], p_vec[i])
        assert q_ge(sl, ZERO)
        x_init.append(sl)
        i = i + 1
    if joint_p is not None:
        sl = q_sub(joint_sum, joint_p)
        assert q_ge(sl, ZERO)
        x_init.append(sl)

    # Build matrix mat * x = rhs
    mat = []
    rhs = []
    mc = 0
    while mc < num_mecs:
        row = [ZERO] * ncols
        j = 0
        while j < num_p:
            if pairs[j]["c"] == mc:
                row[j] = ONE
            j = j + 1
        mat.append(row)
        rhs.append(ONE)
        mc = mc + 1
    i = 0
    while i < n:
        row = [ZERO] * ncols
        j = 0
        while j < num_p:
            row[j] = q_mul(alpha_c[pairs[j]["c"]], pairs[j]["u"][i])
            j = j + 1
        row[num_p + i] = (-1, 1)
        mat.append(row)
        rhs.append(e_vec[i])
        i = i + 1
    i = 0
    while i < n:
        row = [ZERO] * ncols
        j = 0
        while j < num_p:
            if i in pairs[j]["nset"]:
                row[j] = alpha_c[pairs[j]["c"]]
            j = j + 1
        row[num_p + n + i] = (-1, 1)
        mat.append(row)
        rhs.append(p_vec[i])
        i = i + 1
    if joint_p is not None:
        row = [ZERO] * ncols
        j = 0
        while j < num_p:
            if pairs[j]["yes"]:
                row[j] = alpha_c[pairs[j]["c"]]
            j = j + 1
        row[num_p + n + n] = (-1, 1)
        mat.append(row)
        rhs.append(joint_p)

    x_red = reduce_to_bfs(mat, rhs, x_init)
    m_per_mec = [0] * num_mecs
    total_active = 0
    j = 0
    while j < num_p:
        if x_red[j][0] > 0:
            mc = pairs[j]["c"]
            m_per_mec[mc] = m_per_mec[mc] + 1
            total_active = total_active + 1
        j = j + 1
    assert total_active <= num_mecs + num_slacks
    max_m = 0
    mc = 0
    while mc < num_mecs:
        assert m_per_mec[mc] >= 1
        assert m_per_mec[mc] <= num_slacks + 1
        if m_per_mec[mc] > max_m:
            max_m = m_per_mec[mc]
        mc = mc + 1
    # Return (orig_pairs, total_active, max_m, mem_bound = max_m + 1)
    return (num_p, total_active, max_m, max_m + 1)


def pow2(k):
    r = 1
    i = 0
    while i < k:
        r = r + r
        i = i + 1
    return r


def check_mem_comparison():
    n = 3
    while n <= 20:
        assert n + n + 2 < pow2(n) + 1
        assert n + n + 3 < pow2(n + 1) + 1
        n = n + 1
    return True


def verify_transient_switching_formula():
    # Explicit 4-state, 2-MEC MDP with a transient cycle (0 <-> 1) and dead-end zero-switch cycle (not reachable from s0=0):
    # States: 0 (transient, s0=0), 1 (transient), 2 (MEC C0), 3 (MEC C1)
    # Actions from 0: a0 -> {1: 1/2, 2: 1/2}
    # Actions from 1: a1 -> {0: 1/2, 3: 1/2}
    # Flow check: y_{a0} = 4/3, y_{a1} = 2/3, beta_0 = 0, beta_1 = 0, beta_2 = 2/3, beta_3 = 1/3
    # At 0: 1 + (1/2)*(2/3) = 4/3 = y_{a0} + 0. OK!
    # At 1: (1/2)*(4/3) = 2/3 = y_{a1} + 0. OK!
    # At 2: (1/2)*(4/3) = 2/3 = beta_2. OK!
    # At 3: (1/2)*(2/3) = 1/3 = beta_3. OK!
    y_a0 = (4, 3)
    y_a1 = (2, 3)
    beta = [ZERO, ZERO, (2, 3), (1, 3)]
    # Check Eq 1 at all 4 states
    assert q_eq(q_add(ONE, q_mul((1, 2), y_a1)), q_add(y_a0, beta[0]))
    assert q_eq(q_mul((1, 2), y_a0), q_add(y_a1, beta[1]))
    assert q_eq(q_mul((1, 2), y_a0), beta[2])
    assert q_eq(q_mul((1, 2), y_a1), beta[3])
    # Check v^T (I - Q) = q0^T on S+ = {0, 1}:
    # Q = [[0, 1/2], [1/2, 0]], q0 = [1, 0], v = [4/3, 2/3]
    assert q_eq(q_sub(y_a0, q_mul((1, 2), y_a1)), ONE)
    assert q_eq(q_sub(y_a1, q_mul((1, 2), y_a0)), ZERO)
    # Check exact switching probabilities sum to 1 (with 2 slots in C0, 3 slots in C1):
    w_c0 = [(1, 3), (2, 3)]
    w_c1 = [(1, 2), (1, 4), (1, 4)]
    sw_c0 = [q_mul(beta[2], w) for w in w_c0]
    sw_c1 = [q_mul(beta[3], w) for w in w_c1]
    assert q_eq(q_add(sw_c0[0], sw_c0[1]), beta[2])
    assert q_eq(q_add(q_add(sw_c1[0], sw_c1[1]), sw_c1[2]), beta[3])
    assert q_eq(q_add(beta[2], beta[3]), ONE)
    return True


def make_all_subsets(n):
    subs = [frozenset()]
    i = 0
    while i < n:
        extra = []
        for s in subs:
            extra.append(s.union(frozenset([i])))
        for e in extra:
            subs.append(e)
        i = i + 1
    return subs


def main():
    audit = self_audit()
    assert check_mem_comparison()
    assert verify_transient_switching_formula()

    # Case 1: n=3, 1 MEC, ALL 2^3 = 8 subsets active (initially 8 > 2n+1 = 7!)
    n1 = 3
    subs3 = make_all_subsets(n1)
    pairs1 = []
    for s in subs3:
        u = []
        i = 0
        while i < n1:
            u.append(ONE if i in s else ZERO)
            i = i + 1
        pairs1.append({"c": 0, "nset": s, "u": u, "w": (1, 8)})
    e1 = [(1, 2), (1, 2), (1, 2)]
    p1 = [(1, 2), (1, 2), (1, 2)]
    r1 = check_lp_l_reduction(n1, [ONE], pairs1, e1, p1)
    assert r1[0] == 8 and r1[2] <= 7 and r1[3] <= 8

    # Case 2: n=4, 1 MEC, ALL 2^4 = 16 subsets active (initially 16 > 2n+1 = 9!)
    n2 = 4
    subs4 = make_all_subsets(n2)
    pairs2 = []
    for s in subs4:
        u = []
        i = 0
        while i < n2:
            if i in s:
                u.append((2, 1))
            else:
                u.append(ZERO)
            i = i + 1
        pairs2.append({"c": 0, "nset": s, "u": u, "w": (1, 16)})
    e2 = [ONE, ONE, ONE, ONE]
    p2 = [(1, 2), (1, 2), (1, 2), (1, 2)]
    r2 = check_lp_l_reduction(n2, [ONE], pairs2, e2, p2)
    assert r2[0] == 16 and r2[2] <= 9 and r2[3] <= 10

    # Case 3: n=3, 2 MECs (alpha = 2/3, 1/3), 16 active (C, N) pairs (> |M+| + 2n = 8!)
    pairs3 = []
    for mc in [0, 1]:
        for s in subs3:
            u = []
            i = 0
            while i < n1:
                base = (2, 1) if mc == 0 else (3, 1)
                u.append(base if i in s else ZERO)
                i = i + 1
            pairs3.append({"c": mc, "nset": s, "u": u, "w": (1, 8)})
    e3 = [(1, 1), (1, 1), (1, 1)]
    p3 = [(1, 2), (1, 2), (1, 2)]
    r3 = check_lp_l_reduction(n1, [(2, 3), (1, 3)], pairs3, e3, p3)
    assert r3[0] == 16 and r3[1] <= 8 and r3[2] <= 7 and r3[3] <= 8

    # Case 4: multi-quant-conjunctive-joint, n=3, 1 MEC, ALL 2^{n+1} = 16 (N, b) pairs (initially 16 > 2n+2 = 8!)
    pairs4 = []
    for yes in [False, True]:
        for s in subs3:
            u = []
            i = 0
            while i < n1:
                val = (2, 1) if (i in s or yes) else ZERO
                u.append(val)
                i = i + 1
            pairs4.append({"c": 0, "nset": s, "u": u, "w": (1, 16), "yes": yes})
    e4 = [(3, 2), (3, 2), (3, 2)]
    p4 = [(1, 2), (1, 2), (1, 2)]
    r4 = check_lp_l_reduction(n1, [ONE], pairs4, e4, p4, joint_p=(1, 2))
    assert r4[0] == 16 and r4[2] <= 8 and r4[3] <= 9

    # Case 5: multi-quant-conjunctive-joint, n=3, 2 MECs, 32 active triples (> |M+| + 2n + 1 = 9!)
    pairs5 = []
    for mc in [0, 1]:
        for yes in [False, True]:
            for s in subs3:
                u = []
                i = 0
                while i < n1:
                    val = (2, 1) if (i in s or (yes and mc == 0)) else ZERO
                    u.append(val)
                    i = i + 1
                pairs5.append({"c": mc, "nset": s, "u": u, "w": (1, 16), "yes": yes})
    e5 = [(1, 1), (1, 1), (1, 1)]
    p5 = [(1, 2), (1, 2), (1, 2)]
    r5 = check_lp_l_reduction(n1, [(2, 3), (1, 3)], pairs5, e5, p5, joint_p=(1, 2))
    assert r5[0] == 32 and r5[1] <= 9 and r5[2] <= 8 and r5[3] <= 9

    print(
        audit
        + " | LMCS3757_OK c1=" + str(r1)
        + " c2=" + str(r2)
        + " c3=" + str(r3)
        + " c4_cj=" + str(r4)
        + " c5_cj=" + str(r5)
        + " mem_lt_exp_3to20=PASS transient_eq=PASS"
    )


if __name__ == "__main__":
    main()
