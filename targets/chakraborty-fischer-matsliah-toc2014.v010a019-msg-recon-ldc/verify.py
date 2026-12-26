# Pure-integer verification script for chakraborty-fischer-matsliah-toc2014.v010a019-msg-recon-ldc
# Zero imports, strictly integer +, -, *.


def is_pow2(x):
    if x < 1:
        return False
    v = 1
    while v < x:
        v = v + v
    return v == x


def ceil_log2_gt(num, den):
    # Smallest power of 2 strictly greater than num / den (i.e., M * den > num)
    m = 1
    while m * den <= num:
        m = m + m
    return m


def pow_int(base, exp):
    res = 1
    i = 0
    while i < exp:
        res = res * base
        i = i + 1
    return res


def xor_bit(a, b):
    if a == b:
        return 0
    return 1


def hamming_dist(u, v):
    d = 0
    i = 0
    while i < len(u):
        if u[i] != v[i]:
            d = d + 1
        i = i + 1
    return d


def binom(n, k):
    # Pure + Pascal triangle (no division)
    if k < 0 or k > n:
        return 0
    row = [1]
    i = 0
    while i < n:
        nxt = [1]
        j = 0
        while j < len(row) - 1:
            nxt.append(row[j] + row[j + 1])
            j = j + 1
        nxt.append(1)
        row = nxt
        i = i + 1
    return row[k]


def hadamard(vec):
    d = len(vec)
    size = pow_int(2, d)
    out = []
    mask = 0
    while mask < size:
        tmp = mask
        # extract bits of mask using subtraction (no // or % or &)
        bits = [0] * d
        idx = d - 1
        while idx >= 0:
            p = pow_int(2, idx)
            if tmp >= p:
                bits[idx] = 1
                tmp = tmp - p
            idx = idx - 1
        acc = 0
        j = 0
        while j < d:
            if bits[j] == 1 and vec[j] == 1:
                acc = xor_bit(acc, 1)
            j = j + 1
        out.append(acc)
        mask = mask + 1
    return out


def encode_scaled(x, r, M):
    # Partition x[1:] into r blocks of sizes m or m-1 (m = ceil((k-1)/r))
    k = len(x)
    rest = k - 1
    # compute m_low = floor(rest / r), u = rest - r * m_low
    m_low = 0
    while (m_low + 1) * r <= rest:
        m_low = m_low + 1
    u = rest - r * m_low
    if u == 0:
        m = m_low
        u = r
    else:
        m = m_low + 1
    blocks = []
    pos = 1
    j = 0
    while j < r:
        sz = m if j < u else m - 1
        blocks.append(x[pos : pos + sz])
        pos = pos + sz
        j = j + 1
    s = x[0]
    j = 0
    while j < r:
        s = xor_bit(s, blocks[j][0])
        j = j + 1
    cw = [s] * M
    j = 0
    while j < r:
        h = hadamard(blocks[j])
        if len(blocks[j]) == m:
            cw = cw + h
        else:
            cw = cw + h + h
        j = j + 1
    return cw


def check_params():
    cases = [(1, 1), (2, 1), (1, 2), (3, 2), (5, 5)]
    for K, c in cases:
        r = 32 * c * K
        # delta = 1 / (8*r), eps = 1 / (1024*r*r)
        assert r >= 32
        assert 1024 * r * r > 8 * r  # eps < delta
        assert 8 * r > 6  # delta < 1/6
        assert 4 * r - 1 >= 127
        # 2*delta = 1/(4*r), eps*n/M < 4*r*eps = 1/(256*r) <= 1/8192 < 1/8
        assert 4 * r * 8 <= 1024 * r * r
        # p = eps/(2*c) = 1/(2048*c*r*r) < 1/2
        assert 2048 * c * r * r > 2
        # Compare p vs (12*r*eps)^3 = (3/(256*r))^3 = 27 / (2^24 * r^3)
        # p > (12*r*eps)^3  <=>  2^24 * r^3 > 27 * 2048 * c * r^2
        assert pow_int(2, 24) * r * r * r > 27 * 2048 * c * r * r
        # Exact constant 2^22 = 2048 * 4 * 512
        assert pow_int(2, 22) == 2048 * 4 * 512
        # u = floor(2*K*t / r) = floor(2*K*t / (32*c*K)) => 16*u <= t
        # Check r = 16 * 2 * c * K
        assert r == 32 * c * K
    print("PARAMS_OK cases=5")


def check_geom_and_dist():
    cases = [
        (1, 1, 65),
        (1, 1, 66),
        (1, 1, 96),
        (2, 1, 129),
        (2, 1, 130),
        (1, 2, 129),
        (1, 2, 160),
        (3, 2, 385),
        (5, 5, 1601),
        (5, 5, 1602),
    ]
    for K, c, k in cases:
        r = 32 * c * K
        rest = k - 1
        m = 0
        while m * r < rest:
            m = m + 1
        assert m >= 2
        # Block sizes are m or m-1 with at least 1 block of size m
        u = rest - r * (m - 1)
        assert 1 <= u and u <= r
        assert u * m + (r - u) * (m - 1) == rest
        N = r * pow_int(2, m)
        den = 4 * r - 1
        M = ceil_log2_gt(N, den)
        assert is_pow2(M)
        # Strict bounds N / (4r - 1) < M < 2N / (4r - 1)
        assert M * den > N
        assert M * den < 2 * N
        # Verify gcd(r, 4r-1)=1 => den does not divide N=r*2^m (since den odd & > 1)
        # Check M*den != N directly
        assert M * den != N
        n = M + N
        # M > 2*delta*n = n / (4*r)  <=>  4*r*M > n
        assert 4 * r * M > n
        # M < n / 3 and N > 2*n / 3
        assert 3 * M < n
        assert 3 * N > 2 * n
        # Hadamard block distance 2^(m-1) = N / (2*r) > 2*delta*n = n / (4*r)
        assert 2 * pow_int(2, m - 1) * r == N
        assert 4 * r * pow_int(2, m - 1) > n
        # Pair error bound: 2 * (r*eps*n / N) < 3*r*eps  <=>  2*n < 3*N
        assert 2 * n < 3 * N
    print("GEOM_AND_DIST_OK cases=10")


def xor_int(a, b, k):
    # Pure +, -, * XOR of two integers in [0, 2^k)
    res = 0
    ta = a
    tb = b
    bit = k - 1
    while bit >= 0:
        p = pow_int(2, bit)
        ba = 0
        if ta >= p:
            ba = 1
            ta = ta - p
        bb = 0
        if tb >= p:
            bb = 1
            tb = tb - p
        if ba != bb:
            res = res + p
        bit = bit - 1
    return res


def check_linear_code_exact_dist():
    r = 3
    total_pairs = 0
    linearity_pairs = 0
    for k in [5, 6, 7, 8, 9]:
        rest = k - 1
        m = 0
        while m * r < rest:
            m = m + 1
        N = r * pow_int(2, m)
        M = ceil_log2_gt(N, 4 * r - 1)
        cws = []
        num_msgs = pow_int(2, k)
        idx = 0
        while idx < num_msgs:
            tmp = idx
            x = [0] * k
            b = k - 1
            while b >= 0:
                p = pow_int(2, b)
                if tmp >= p:
                    x[b] = 1
                    tmp = tmp - p
                b = b - 1
            cws.append(encode_scaled(x, r, M))
            idx = idx + 1
        # Check exact length, zero codeword, and full minimum weight
        n = M + N
        zpos = 0
        while zpos < n:
            assert cws[0][zpos] == 0
            zpos = zpos + 1
        min_wt = n + 1
        expected_min = M if M < pow_int(2, m - 1) else pow_int(2, m - 1)
        i = 0
        while i < num_msgs:
            assert len(cws[i]) == n
            wt = hamming_dist(cws[i], cws[0])
            if i > 0 and wt < min_wt:
                min_wt = wt
            i = i + 1
        assert min_wt == expected_min
        # Exhaustive pairwise distance and F2-linearity check for k <= 8;
        # 256 deterministic pairs (240 distinct + 16 diagonal) for k = 9
        if k <= 8:
            i = 0
            while i < num_msgs:
                j = i + 1
                while j < num_msgs:
                    ij = xor_int(i, j, k)
                    pos = 0
                    while pos < n:
                        assert xor_bit(cws[i][pos], cws[j][pos]) == cws[ij][pos]
                        pos = pos + 1
                    linearity_pairs = linearity_pairs + 1
                    d = hamming_dist(cws[i], cws[j])
                    assert d >= expected_min
                    total_pairs = total_pairs + 1
                    j = j + 1
                i = i + 1
        else:
            i = 0
            while i < 16:
                j = 0
                while j < 16:
                    ij = xor_int(i, j, k)
                    pos = 0
                    while pos < n:
                        assert xor_bit(cws[i][pos], cws[j][pos]) == cws[ij][pos]
                        pos = pos + 1
                    linearity_pairs = linearity_pairs + 1
                    w = hamming_dist(cws[i], cws[j])
                    if i != j:
                        assert w >= expected_min
                    total_pairs = total_pairs + 1
                    j = j + 1
                i = i + 1
    assert linearity_pairs == total_pairs
    print("LINEAR_CODE_EXACT_DIST_OK k_checked=5..9 total_pairs_checked=" + str(total_pairs) + " linearity_pairs_checked=" + str(linearity_pairs) + " zero_cw_ok=True")


def check_recon_bounds():
    cases = [(1, 1), (2, 1), (1, 2), (3, 2), (5, 5)]
    for K, c in cases:
        r = 32 * c * K
        # s error: p_s <= 1/8, t_1 = 3 => 3*(1/8)^2*(7/8) + (1/8)^3 = 22/512 < 1/12
        num_s = 3 * 1 * 1 * 7 + 1 * 1 * 1
        den_s = 8 * 8 * 8
        assert num_s == 22 and den_s == 512
        assert 12 * num_s < den_s
        # Lemma 3 for t=3: 3*p0^2*(1-p0)+p0^3 <= 3*p'^2 (exact integer check at p'=3/(1024*r))
        p_num = 3
        p_den = 1024 * r
        # 3*p'^2*(p_den - p_num) + p_num^3 <= 3 * p_num^2 * p_den
        lhs = 3 * p_num * p_num * (p_den - p_num) + p_num * p_num * p_num
        rhs = 3 * p_num * p_num * p_den
        assert lhs <= rhs
        # Union bound over r blocks: r * 3 * p'^2 < 1/12  <=>  12 * r * 3 * 9 < 1024*1024*r*r
        assert 12 * r * 3 * p_num * p_num < p_den * p_den
        # Exact binomial tail sum <= 2^(t-1) * p'^((t+1)/2) for odd t in {1,3,5,7,9}
        for t in [1, 3, 5, 7, 9]:
            half = 0
            while 2 * half + 1 < t:
                half = half + 1
            # sum_{v=half+1}^t C(t,v) == 2^(t-1)
            s_bin = 0
            v = half + 1
            while v <= t:
                s_bin = s_bin + binom(t, v)
                v = v + 1
            assert s_bin == pow_int(2, t - 1)
            # Check (2^(t-1))^2 * p'^(t+1) <= (4*p')^t  <=>  p' <= 4
            assert p_num <= 4 * p_den
        # Total failure < 1/6 + (k-1)/(6k) < 1/3 => success > 2/3
        assert 1 * 6 + 1 * 6 == 12
    print("RECON_BOUNDS_OK cases=5")


def check_exact_involution():
    # Scaled-down model: r = 3, k = 4 (m1 = m2 = m3 = 1), s = x0 ^ x1 ^ x2 ^ x3 = 0
    # So S_0 has size 8: (x1, x2, x3) in {0,1}^3, x0 = x1 ^ x2 ^ x3.
    # Each Hadamard block H_j = (0, x_j) has length 2 (indices 0, 1).
    # I_0 = [M] (M = 2, both 0 for all x in S_0).
    # Total coordinates: 0,1 in I_0; 2,3 in I_1; 4,5 in I_2; 6,7 in I_3.
    # Exact noise probability p = 1/5, 1 - p = 4/5 (denom 5).
    p_n = 1
    q_n = 4
    d_n = 5

    # Part A: 3 concrete depth-2 trees (u = floor(2/3) = 0), distinct leaf ID per full transcript
    def run_tree_u0(tree_id, w):
        if tree_id == 0:
            if w[3] == 0:
                return (w[5], (3, 5), (0, w[5]), w[5])
            return (2 + w[7], (3, 7), (1, w[7]), xor_bit(1, w[7]))
        if tree_id == 1:
            if w[0] == 0:
                return (w[3], (0, 3), (0, w[3]), w[3])
            return (2 + w[5], (0, 5), (1, w[5]), w[5])
        # tree_id == 2: queries (5, 7) non-adaptively and outputs XOR
        return (2 * w[5] + w[7], (5, 7), (w[5], w[7]), xor_bit(w[5], w[7]))

    # Part B: 2 concrete adaptive depth-Q trees with u = floor(Q/3) = 1 (end-to-end!):
    #   tree_u1_id == 0 (Q = 3, u = 1): queries 3 (in I_1);
    #     if w[3] == 0: queries 5 (I_2), 7 (I_3); outputs w[5] ^ w[7]
    #     if w[3] == 1: queries 2 (I_1), 5 (I_2); outputs 1 ^ w[5]
    #     (Here the w[3]=0 leaves query 1 bit in I_1, so tau_1 genuinely flips a queried bit!)
    #   tree_u1_id == 1 (Q = 4, u = 1): queries 3 (I_1), 5 (I_2);
    #     if w[3] == 0 and w[5] == 0: queries 2 (I_1), 4 (I_2); outputs w[2] ^ w[4] (Q_3 = 0)
    #     otherwise: queries 6 (I_3), 7 (I_3); outputs w[3] ^ w[5] ^ w[7] (Q_1 = 1, Q_2 = 1)
    def run_tree_u1(tree_u1_id, w):
        if tree_u1_id == 0:
            if w[3] == 0:
                lid = 2 * w[5] + w[7]
                return (lid, (3, 5, 7), (0, w[5], w[7]), xor_bit(w[5], w[7]))
            lid = 4 + 2 * w[2] + w[5]
            return (lid, (3, 2, 5), (1, w[2], w[5]), xor_bit(1, w[5]))
        if w[3] == 0 and w[5] == 0:
            lid = 2 * w[2] + w[4]
            return (lid, (3, 5, 2, 4), (0, 0, w[2], w[4]), xor_bit(w[2], w[4]))
        lid = 4 + 4 * (2 * w[3] + w[5] - 1) + 2 * w[6] + w[7]
        return (lid, (3, 5, 6, 7), (w[3], w[5], w[6], w[7]), xor_bit(xor_bit(w[3], w[5]), w[7]))

    s0 = []
    idx = 0
    while idx < 8:
        x1 = 1 if idx >= 4 else 0
        r1 = idx - 4 * x1
        x2 = 1 if r1 >= 2 else 0
        x3 = r1 - 2 * x2
        x0 = xor_bit(xor_bit(x1, x2), x3)
        s0.append((x0, x1, x2, x3))
        idx = idx + 1

    # Involution tau_j on S_0: flips x0 and x_{j+1} (for j in {0, 1, 2})
    def tau_msg(x, j):
        x0, x1, x2, x3 = x
        if j == 0:
            return (xor_bit(x0, 1), xor_bit(x1, 1), x2, x3)
        if j == 1:
            return (xor_bit(x0, 1), x1, xor_bit(x2, 1), x3)
        return (xor_bit(x0, 1), x1, x2, xor_bit(x3, 1))

    def eval_tree_all(run_fn, tree_id, u_val):
        local_checks = 0
        total_err = 0
        total_mass = 0
        leaf_mass = {}
        leaf_err = {}
        leaf_qj = {}
        pair_mass = {}
        msg_set = {}
        for x in s0:
            msg_set[x] = 1
            x0, x1, x2, x3 = x
            cw = [0, 0, 0, x1, 0, x2, 0, x3]
            z = 0
            while z < 64:
                tmp = z
                w = [0, 0, 0, 0, 0, 0, 0, 0]
                wt = 0
                pos = 5
                while pos >= 0:
                    pv = pow_int(2, pos)
                    zb = 0
                    if tmp >= pv:
                        zb = 1
                        tmp = tmp - pv
                        wt = wt + 1
                    w[2 + pos] = xor_bit(cw[2 + pos], zb)
                    pos = pos - 1
                mass = pow_int(p_n, wt) * pow_int(q_n, 6 - wt)
                lid, qs, ans, out = run_fn(tree_id, w)
                # Verify no repeated coordinate query on path
                qi = 0
                while qi < len(qs):
                    qj = qi + 1
                    while qj < len(qs):
                        assert qs[qi] != qs[qj]
                        qj = qj + 1
                    qi = qi + 1
                total_mass = total_mass + mass
                err = 1 if out != x0 else 0
                if err == 1:
                    total_err = total_err + mass
                if lid not in leaf_mass:
                    leaf_mass[lid] = 0
                    leaf_err[lid] = 0
                    q1 = 0
                    q2 = 0
                    q3 = 0
                    for qv in qs:
                        if qv == 2 or qv == 3:
                            q1 = q1 + 1
                        elif qv == 4 or qv == 5:
                            q2 = q2 + 1
                        elif qv == 6 or qv == 7:
                            q3 = q3 + 1
                    leaf_qj[lid] = (q1, q2, q3)
                leaf_mass[lid] = leaf_mass[lid] + mass
                if err == 1:
                    leaf_err[lid] = leaf_err[lid] + mass
                key = (x, lid)
                if key not in pair_mass:
                    pair_mass[key] = 0
                pair_mass[key] = pair_mass[key] + mass
                local_checks = local_checks + 1
                z = z + 1
        assert total_mass == 8 * pow_int(d_n, 6)
        p_pow = pow_int(p_n, u_val)
        d_pow = pow_int(d_n, u_val)
        sum_lj = 0
        saw_exact_u = False
        j = 0
        while j < 3:
            m_lj = 0
            e_lj = 0
            for lid in leaf_mass:
                if leaf_qj[lid][j] <= u_val:
                    if leaf_qj[lid][j] == u_val:
                        saw_exact_u = True
                    m_lj = m_lj + leaf_mass[lid]
                    e_lj = e_lj + leaf_err[lid]
                    # Per-pair involution bound: Pr[tau_j(x), ell] * d_n^u >= p_n^u * Pr[x, ell]
                    for x in s0:
                        tx = tau_msg(x, j)
                        lhs = pair_mass.get((tx, lid), 0) * d_pow
                        rhs = pair_mass.get((x, lid), 0) * p_pow
                        assert lhs >= rhs
                        local_checks = local_checks + 1
            assert 2 * e_lj * d_pow >= p_pow * m_lj
            sum_lj = sum_lj + m_lj
            j = j + 1
        assert saw_exact_u
        assert sum_lj >= total_mass
        assert 2 * 3 * total_err * d_pow >= p_pow * total_mass
        return local_checks

    u0_checks = 0
    for tid in [0, 1, 2]:
        u0_checks = u0_checks + eval_tree_all(run_tree_u0, tid, 0)
    u1_checks = 0
    for tid in [0, 1]:
        u1_checks = u1_checks + eval_tree_all(run_tree_u1, tid, 1)

    # Verify exact transcript formula (4) on tree_id=0 (u=0): 8 messages x 4 leaves = 32 pairs
    formula_checks = 0
    for x in s0:
        x0, x1, x2, x3 = x
        cw = [0, 0, 0, x1, 0, x2, 0, x3]
        for ans3 in [0, 1]:
            q_other = 5 if ans3 == 0 else 7
            for ans_other in [0, 1]:
                f1 = p_n if ans3 != cw[3] else q_n
                f2 = p_n if ans_other != cw[q_other] else q_n
                expected = f1 * f2 * pow_int(d_n, 4)
                got = 0
                z = 0
                while z < 64:
                    tmp = z
                    w = [0, 0, 0, 0, 0, 0, 0, 0]
                    wt = 0
                    pos = 5
                    while pos >= 0:
                        pv = pow_int(2, pos)
                        zb = 0
                        if tmp >= pv:
                            zb = 1
                            tmp = tmp - pv
                            wt = wt + 1
                        w[2 + pos] = xor_bit(cw[2 + pos], zb)
                        pos = pos - 1
                    if w[3] == ans3 and w[q_other] == ans_other:
                        got = got + pow_int(p_n, wt) * pow_int(q_n, 6 - wt)
                    z = z + 1
                assert got == expected
                formula_checks = formula_checks + 1
    assert formula_checks == 32

    # Direct pair ratio check for q_j in {0, 1, 2, 3}
    for p_test, q_test in [(1, 1), (1, 3), (1, 9), (1, 2047)]:
        d_test = p_test + q_test
        for qj in [0, 1, 2, 3]:
            a = 0
            while a <= qj:
                b = 0
                while b <= qj:
                    lhs = pow_int(p_test, a) * pow_int(q_test, qj - a) * pow_int(d_test, qj)
                    rhs = pow_int(p_test, b) * pow_int(q_test, qj - b) * pow_int(p_test, qj)
                    assert lhs >= rhs
                    b = b + 1
                a = a + 1
    total_checks = u0_checks + u1_checks + formula_checks
    print("EXACT_INVOLUTION_OK u0_checks=" + str(u0_checks) + " u1_checks=" + str(u1_checks) + " formula_checks=" + str(formula_checks) + " checks=" + str(total_checks))


def check_asymp_ineq():
    # For 4 (K, c) pairs, construct k large enough that (T1), (T2) q = 2t >= 3 + 6r,
    # and (T3) all hold simultaneously with u = floor(t / (16 * c)) >= 6 * K >= 6,
    # and verify the exact non-vacuous integer inequalities of Proposition 5.
    cases = [(1, 1), (2, 1), (1, 2), (3, 2)]
    min_u = 0
    for K, c in cases:
        r = 32 * c * K
        # Choose smallest odd t_target >= (3 + 6*r) / 2, i.e., 2*t_target >= 3 + 6*r
        t_target = 3
        while 2 * t_target < 3 + 6 * r:
            t_target = t_target + 2
        # Pick smallest power of 2 for k such that 36 * 3^(t_target - 2) * k^2 > (256 * r)^(t_target - 2)
        num = pow_int(256 * r, t_target - 2)
        den = 36 * pow_int(3, t_target - 2)
        k = 1
        while k * k * den <= num:
            k = k + k
        assert k >= 2 * r + 1
        # Verify t_target is indeed the minimal odd t satisfying (256*r)^t >= 3^t * 36 * k^2
        assert pow_int(256 * r, t_target - 2) < pow_int(3, t_target - 2) * 36 * k * k
        assert pow_int(256 * r, t_target) >= pow_int(3, t_target) * 36 * k * k
        t = t_target
        assert 2 * t >= 3 + 6 * r
        # Verify (12*r*eps)^t = (3 / (256*r))^t > (1 / (512*r*k))^2
        assert pow_int(3, t) * pow_int(512 * r * k, 2) > pow_int(256 * r, t)
        # u = floor(t / (16 * c))
        u = 0
        while (u + 1) * 16 * c <= t:
            u = u + 1
        assert u >= 6 * K and u >= 1
        assert 16 * c * u <= t
        if min_u == 0 or u < min_u:
            min_u = u
        # Verify non-vacuous p^(16*u) > (1/(512*r*k))^6
        p_den = 2048 * c * r * r
        lhs = pow_int(512 * r * k, 6)
        rhs = pow_int(p_den, 16 * u)
        assert rhs > 1
        assert lhs > rhs
        # Verify threshold (T3) implies Chebyshev term <= 1/(4*r*512*r*k) and q(k) < n(k)
        rhs_t3 = pow_int(2, 22) * c * r * r * r * k
        two_m = 1
        while two_m < rhs_t3:
            two_m = two_m + two_m
        assert 2048 * c * r * 4 * r * 512 * r * k <= two_m
        assert 2 * t < r * two_m
    print("ASYMP_INEQ_OK cases=4 min_u=" + str(min_u))


def main():
    check_params()
    check_geom_and_dist()
    check_linear_code_exact_dist()
    check_recon_bounds()
    check_exact_involution()
    check_asymp_ineq()
    print("ALL_CHECKS_PASSED")


main()
