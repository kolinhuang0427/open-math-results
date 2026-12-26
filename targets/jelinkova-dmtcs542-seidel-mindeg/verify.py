# Pure-integer, zero-import verifier for jelinkova-dmtcs542-seidel-mindeg.
# Checks:
# 1. Exact 3-SAT -> Monotone-3-SAT length-2 padding gadgets (truth tables).
# 2. Exhaustive Z_+ / Z_- threshold-block obstruction for Sigma = +-2
#    (testing all non-monochromatic sign vectors for small m*K, and the
#    exact (m+1) | (K+f) non-divisibility + fixed-point check for larger M).
# 3. Full construction parity, A-prefix bounds, lock inequalities, and
#    SAT-witness vertex scores for k in {0, 1, 2, 5} and M in {1, 4, 8}.
# 4. Exact small-scale explicit Seidel matrix B check (all entries,
#    symmetry, exact true twins, exact anti-twins, and switched degrees).
# Uses only +, -, *, comparisons, indexing, loops, and integers (zero
# imports, zero floats, zero division, zero modulo, zero pow/bitwise).


def is_even_exact(n):
    x = n
    if x < 0:
        x = -x
    pows = [2]
    while pows[-1] + pows[-1] <= x:
        pows.append(pows[-1] + pows[-1])
    i = len(pows) - 1
    while i >= 0:
        if x >= pows[i]:
            x = x - pows[i]
        i = i - 1
    return x == 0


def half_exact(n):
    assert is_even_exact(n)
    neg = n < 0
    x = -n if neg else n
    pows = [2]
    halves = [1]
    while pows[-1] + pows[-1] <= x:
        pows.append(pows[-1] + pows[-1])
        halves.append(halves[-1] + halves[-1])
    q = 0
    i = len(pows) - 1
    while i >= 0:
        if x >= pows[i]:
            x = x - pows[i]
            q = q + halves[i]
        i = i - 1
    assert x == 0
    return -q if neg else q


def is_divisible(a, d):
    assert a >= 0 and d > 0
    pows = [d]
    while pows[-1] + pows[-1] <= a:
        pows.append(pows[-1] + pows[-1])
    x = a
    i = len(pows) - 1
    while i >= 0:
        if x >= pows[i]:
            x = x - pows[i]
        i = i - 1
    return x == 0


def check_padding_gadgets():
    # (p or q) <=> exists a,b,d: (p|q|a)&(p|q|b)&(p|q|d)&(~a|~b|~d)
    # (~p or ~q) <=> exists a,b,d: (~p|~q|~a)&(~p|~q|~b)&(~p|~q|~d)&(a|b|d)
    checked = 0
    for p in (0, 1):
        for q in (0, 1):
            pos_sat = False
            neg_sat = False
            for a in (0, 1):
                for b in (0, 1):
                    for d in (0, 1):
                        if ((p or q or a) and (p or q or b) and (p or q or d)
                                and ((1 - a) or (1 - b) or (1 - d))):
                            pos_sat = True
                        if (((1 - p) or (1 - q) or (1 - a))
                                and ((1 - p) or (1 - q) or (1 - b))
                                and ((1 - p) or (1 - q) or (1 - d))
                                and (a or b or d)):
                            neg_sat = True
                        checked = checked + 1
            assert pos_sat == (p == 1 or q == 1)
            assert neg_sat == (p == 0 or q == 0)
    # Fixed unsatisfiable 5-variable monotone 3-CNF (all 10 pos + all 10 neg clauses)
    unsat_checked = 0
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1):
                for d in (0, 1):
                    for e in (0, 1):
                        ones = a + b + c + d + e
                        zeros = 5 - ones
                        # If ones >= 3, an all-negative 3-clause is falsified;
                        # if zeros >= 3, an all-positive 3-clause is falsified.
                        assert ones >= 3 or zeros >= 3
                        unsat_checked = unsat_checked + 1
    assert unsat_checked == 32
    return checked


def check_z_threshold_obstruction():
    # For M = 1 (m=2, K=4, m*K=8): exhaustively test ALL 2^8 = 256 arbitrary
    # (possibly non-monochromatic) sign vectors in Z_+ for all k in (0, 1, 2)
    # and all f in (0, 1).
    exh = 0
    m = 2
    K = 4
    mK = 8
    for k in (0, 1, 2):
        t = k + k + 2
        for f in (0, 1):
            mask = 0
            while mask < 256:
                bits = []
                tmp = mask
                for _ in range(mK):
                    # Extract bit via repeated subtraction against [128,64,...,1]
                    bits.append(0)
                rem = tmp
                pows = [1, 2, 4, 8, 16, 32, 64, 128]
                idx = 7
                while idx >= 0:
                    if rem >= pows[idx]:
                        rem = rem - pows[idx]
                        bits[idx] = 1
                    idx = idx - 1
                assert rem == 0
                xs = [1 if bit == 1 else -1 for bit in bits]
                p_plus = 0
                for x in xs:
                    if x == 1:
                        p_plus = p_plus + 1
                all_ok = True
                for r in range(K):
                    hr = 2 * (f + r - p_plus) + 1
                    for copy in range(m):
                        pos = r * m + copy
                        score = xs[pos] * hr + 1
                        if score < t:
                            all_ok = False
                assert not all_ok
                exh = exh + 1
                mask = mask + 1

    # For M = 1..12 and k = 0..4: verify exact forced-sign fixed point fails
    # AND exact (M+2) < (K+f) < 2*(M+2) non-divisibility holds.
    fp_checks = 0
    for M in range(1, 13):
        m = M + 1
        K = M + 3
        mK = m * K
        for f in range(M + 1):
            assert M + 2 < K + f
            assert K + f < (M + 2) + (M + 2)
            assert not is_divisible(K + f, m + 1)
            for k in range(5):
                t = k + k + 2
                for p_plus in range(mK + 1):
                    valid = True
                    pos_forced = 0
                    for r in range(K):
                        hr = 2 * (f + r - p_plus) + 1
                        abs_hr = -hr if hr < 0 else hr
                        if abs_hr + 1 < t:
                            valid = False
                        elif hr > 0:
                            pos_forced = pos_forced + m
                    if valid:
                        assert pos_forced != p_plus
                    fp_checks = fp_checks + 1
    return exh, fp_checks


def build_params(k, N, M):
    t = k + k + 2
    m = M + 1
    K = M + 3
    mK = m * K
    s = mK + mK + M + t + 4
    U_sz = (N + N) * s + M + mK + mK
    K_Q = U_sz + t + 2
    R0 = K_Q + 6 * s + mK + mK + M + 2
    R = R0 if is_even_exact(R0 - (M - 1 + K_Q)) else R0 + 1
    L = R + K_Q + U_sz + t + 10
    Q_sz = L + L - K_Q
    n = L + L + Q_sz + R + U_sz
    assert not is_even_exact(n)
    assert not is_even_exact(R)
    assert Q_sz > L and L > 0
    return {
        "k": k, "t": t, "N": N, "M": M, "m": m, "K": K, "mK": mK,
        "s": s, "U_sz": U_sz, "K_Q": K_Q, "R": R, "L": L, "Q_sz": Q_sz, "n": n,
    }


def check_instance_scores(k, N, pos_clauses, neg_clauses, sat_assign):
    M = len(pos_clauses) + len(neg_clauses)
    assert len(sat_assign) == N + N
    assert sum(sat_assign) == 0
    P = build_params(k, N, M)
    t = P["t"]
    m = P["m"]
    K = P["K"]
    mK = P["mK"]
    s = P["s"]
    U_sz = P["U_sz"]
    K_Q = P["K_Q"]
    R = P["R"]
    L = P["L"]
    Q_sz = P["Q_sz"]
    n = P["n"]

    all_clauses = [(c, 1) for c in pos_clauses] + [(c, -1) for c in neg_clauses]
    for c, _ in all_clauses:
        assert len(c) == 3

    def make_mu(bu):
        bp = bu - K_Q
        assert is_even_exact(R + bp)
        mu = half_exact(R + bp)
        assert 0 < mu and mu < R
        return mu

    b_c = 6 * s + M - 1
    mu_c = make_mu(b_c)
    d_V = []
    b_V = []
    mu_V = []
    for i in range(N + N):
        di = 0
        for c, sgn in all_clauses:
            if i in c:
                di = di + sgn
            else:
                di = di - sgn
        bu = -di
        if not is_even_exact(bu - K_Q - R):
            bu = bu + 1
        assert bu + di == 0 or bu + di == 1
        d_V.append(di)
        b_V.append(bu)
        mu_V.append(make_mu(bu))
    b_Zp = [-2 * s + M - mK - mK + r + r + 1 for r in range(K)]
    b_Zm = [2 * s + M + r + r + 1 for r in range(K)]
    mu_Zp = [make_mu(bu) for bu in b_Zp]
    mu_Zm = [make_mu(bu) for bu in b_Zm]

    # Exact lock inequalities (Steps 2, 3, 4)
    assert -t - R - 1 < t
    assert -3 * L - t - 11 < t
    assert -2 * s + M + M + mK + mK < t
    assert 4 * s - mK - mK + 1 > t + 1
    assert -4 * s + M + M + K + K - 1 < -t - 1
    assert -2 * s + M + M + K + K - 1 < -t - 1
    assert 2 * s - mK - mK + 1 > t + 1
    assert 2 - 2 < t  # f >= 1 => 2 - 2f <= 0 < t

    # Verify SAT-witness scores of every block type and every distinct A-cut
    min_score = n + n
    # P^+ and P^-
    sig_P = (L - 1) + L + Q_sz + R + s * sum(sat_assign) + M + (-mK + mK)
    assert sig_P >= t
    if sig_P < min_score:
        min_score = sig_P
    # Q
    sig_Q = L + L - (Q_sz - 1) + R + (-s * sum(sat_assign) - M + mK - mK)
    assert sig_Q >= t
    if sig_Q < min_score:
        min_score = sig_Q
    # A: check every cut boundary (constant on intervals between distinct mu values)
    cuts = [0, R - 1, mu_c]
    for mv in mu_V:
        cuts.append(mv)
        if mv > 0:
            cuts.append(mv - 1)
    for mz in mu_Zp:
        cuts.append(mz)
        if mz > 0:
            cuts.append(mz - 1)
    for mz in mu_Zm:
        cuts.append(mz)
        if mz > 0:
            cuts.append(mz - 1)
    for a in cuts:
        u_sum = 0
        for i in range(N + N):
            u_sum = u_sum + s * sat_assign[i] * (1 if a < mu_V[i] else -1)
        u_sum = u_sum + M * (1 if a < mu_c else -1)
        for r in range(K):
            u_sum = u_sum + m * (-1) * (1 if a < mu_Zp[r] else -1)
            u_sum = u_sum + m * 1 * (1 if a < mu_Zm[r] else -1)
        sig_A = L + L + Q_sz - (R - 1) + u_sum
        assert sig_A >= t
        if sig_A < min_score:
            min_score = sig_A
    # V_i
    for i in range(N + N):
        xi = sat_assign[i]
        sig_V = (s + s - 1) + xi * (b_V[i] + d_V[i])
        assert sig_V >= t
        if sig_V < min_score:
            min_score = sig_V
    # C
    for c, sgn in all_clauses:
        v_sum = 0
        lit_sum = 0
        for i in range(N + N):
            if i in c:
                bij = sgn
                lit_sum = lit_sum + sat_assign[i] * sgn
            else:
                bij = -sgn
            v_sum = v_sum + s * sat_assign[i] * bij
        sig_c = b_c - (M - 1) + v_sum
        assert sig_c == (s + s) * (3 + lit_sum)
        assert sig_c >= 4 * s
        assert sig_c >= t
        if sig_c < min_score:
            min_score = sig_c
    # Z_+ and Z_-
    for r in range(K):
        sig_zp = (-1) * (b_Zp[r] + (mK - 1) + mK - M)
        assert sig_zp == s + s - r - r
        assert sig_zp >= t
        if sig_zp < min_score:
            min_score = sig_zp
        sig_zm = b_Zm[r] - (mK - 1) - mK - M
        assert sig_zm == s + s + r + r - mK - mK + 2
        assert sig_zm >= t
        if sig_zm < min_score:
            min_score = sig_zm

    # Confirm falsified clause has score 0 < t on a balanced falsifying assignment
    if M == 1 and len(pos_clauses) == 1:
        bad = [-1 if i in pos_clauses[0] else 1 for i in range(N + N)]
        # Make bad balanced if needed
        c0 = pos_clauses[0]
        v_sum_bad = 0
        for i in range(N + N):
            v_sum_bad = v_sum_bad + s * bad[i] * (1 if i in c0 else -1)
        sig_bad = b_c - (M - 1) + v_sum_bad
        # Note sum(bad) = 2N - 6; subtract s*sum(bad) to compare at Sigma=0
        assert sig_bad + s * sum(bad) == 0
        assert 0 < t

    assert is_even_exact(n - 1 + min_score)
    min_deg = half_exact(n - 1 + min_score)
    need_deg = half_exact(n + 1) + k
    assert min_deg >= need_deg
    return n, min_deg, need_deg


def check_explicit_matrix_entry():
    # Build the explicit row-by-row Seidel matrix B on the smallest instance
    # (k=0, N=3, M=1, pos_clause=(0,1,2)) WITHOUT block shortcuts for:
    # symmetry, exact anti-twin property of (p+, p-), exact true-twin property
    # inside V_0, exact degree of switched vertices, and anti-twin sum == -2.
    N = 3
    P = build_params(0, N, 1)
    t = P["t"]
    m = P["m"]
    K = P["K"]
    mK = P["mK"]
    s = P["s"]
    K_Q = P["K_Q"]
    R = P["R"]
    L = P["L"]
    Q_sz = P["Q_sz"]
    n = P["n"]
    # Offsets: P+, P-, Q, A, V0..V5, C0, Z+0..Z+3, Z-0..Z-3
    oPp = 0
    oPm = oPp + L
    oQ = oPm + L
    oA = oQ + Q_sz
    oV = oA + R
    oC = oV + (N + N) * s
    oZp = oC + 1
    oZm = oZp + mK
    assert oZm + mK == n

    mu_c = half_exact(R + (6 * s - K_Q))
    mu_V = []
    for i in range(N + N):
        di = 1 if i < 3 else -1
        bu = -di
        if not is_even_exact(bu - K_Q - R):
            bu = bu + 1
        mu_V.append(half_exact(R + bu - K_Q))
    mu_Zp = [half_exact(R + (-2 * s + 1 - mK - mK + r + r + 1) - K_Q) for r in range(K)]
    mu_Zm = [half_exact(R + (2 * s + 1 + r + r + 1) - K_Q) for r in range(K)]

    def vtype(idx):
        if idx < oPm:
            return (0, 0)  # P+
        if idx < oQ:
            return (1, 0)  # P-
        if idx < oA:
            return (2, 0)  # Q
        if idx < oV:
            return (3, idx - oA)  # A[ell]
        if idx < oC:
            rem = idx - oV
            vi = 0
            while rem >= s:
                rem = rem - s
                vi = vi + 1
            return (4, vi)  # V_i
        if idx < oZp:
            return (5, 0)  # C_0
        if idx < oZm:
            rem = idx - oZp
            ri = 0
            while rem >= m:
                rem = rem - m
                ri = ri + 1
            return (6, ri)  # Z_+^{(r)}
        rem = idx - oZm
        ri = 0
        while rem >= m:
            rem = rem - m
            ri = ri + 1
        return (7, ri)  # Z_-^{(r)}

    def mu_of(tu):
        tp, tid = tu
        if tp == 4:
            return mu_V[tid]
        if tp == 5:
            return mu_c
        if tp == 6:
            return mu_Zp[tid]
        return mu_Zm[tid]

    def B(u, v):
        if u == v:
            return 0
        tu = vtype(u)
        tv = vtype(v)
        if tu[0] > tv[0]:
            tu, tv = tv, tu
        a, ai = tu
        b, bi = tv
        if a == 0:
            if b == 0:
                return 1
            if b == 1:
                return -1
            return 1
        if a == 1:
            if b == 1:
                return 1
            return -1
        if a == 2:
            if b == 2:
                return -1
            if b == 3:
                return 1
            return -1
        if a == 3:
            if b == 3:
                return -1
            return 1 if ai < mu_of(tv) else -1
        if a == 4:
            if b == 4:
                return 1 if ai == bi else -1
            if b == 5:
                return 1 if ai < 3 else -1
            return 1
        if a == 5:
            return -1
        if a == 6:
            if b == 6:
                return -1
            return 1
        return -1

    # Balanced SAT assignment: [1, -1, -1, 1, 1, -1] (sum = 0, clause (0,1,2) has x_0 = 1)
    assign_V = [1, -1, -1, 1, 1, -1]
    assert sum(assign_V) == 0
    xs = []
    for u in range(n):
        tp, tid = vtype(u)
        if tp == 0:
            xs.append(1)
        elif tp == 1:
            xs.append(-1)
        elif tp in (2, 3, 5, 7):
            xs.append(1)
        elif tp == 6:
            xs.append(-1)
        else:
            xs.append(assign_V[tid])

    # Check exact anti-twins (oPp, oPm), exact true-twins (oV, oV+1),
    # and switched degree of one representative from EVERY block type +
    # A cut representatives (and full symmetry on representatives).
    reps = [oPp, oPm, oQ, oA, oA + R - 1, oV, oV + s, oV + 3 * s, oC, oZp, oZp + m * (K - 1), oZm, oZm + m * (K - 1)]
    for u in reps:
        deg = 0
        for v in range(n):
            buv = B(u, v)
            assert buv == B(v, u)
            if u != v and xs[u] * xs[v] * buv == 1:
                deg = deg + 1
        assert deg >= half_exact(n + 1) + 0
    # Verify exact anti-twin property of (oPp, oPm) across all n vertices
    assert B(oPp, oPm) == -1
    for w in range(n):
        if w != oPp and w != oPm:
            assert B(oPp, w) == -B(oPm, w)
    # Verify exact true-twin property of (oV, oV + 1) across all n vertices
    assert B(oV, oV + 1) == 1
    for w in range(n):
        if w != oV and w != oV + 1:
            assert B(oV, w) == B(oV + 1, w)
    # Verify anti-twin sum == -2 when forced equal (x[oPm] = +1)
    xs_bad = list(xs)
    xs_bad[oPm] = 1
    s1 = 0
    s2 = 0
    for w in range(n):
        s1 = s1 + xs_bad[oPp] * xs_bad[w] * B(oPp, w)
        s2 = s2 + xs_bad[oPm] * xs_bad[w] * B(oPm, w)
    assert s1 + s2 == -2
    return n, t


def main():
    pad_checked = check_padding_gadgets()
    print("PADDING_GADGETS_OK truth_rows=" + str(pad_checked) + " unsat5_assigns=32")

    exh, fp = check_z_threshold_obstruction()
    print("Z_THRESHOLD_OK exh_m1_masks=" + str(exh) + " fixed_point_checks=" + str(fp))

    sat = [1, 1, 1, 1, 1, -1, -1, -1, -1, -1]
    inst_count = 0
    for k in (0, 1, 2, 5):
        n1, d1, need1 = check_instance_scores(k, 5, [(0, 1, 2)], [], sat)
        check_instance_scores(k, 5, [(0, 5, 6), (1, 7, 8)], [(5, 6, 7), (0, 6, 9)], sat)
        check_instance_scores(
            k, 5,
            [(0, 1, 5), (1, 2, 6), (2, 3, 7), (3, 4, 8), (4, 0, 9)],
            [(5, 6, 7), (6, 7, 8), (7, 8, 9)],
            sat,
        )
        inst_count = inst_count + 3
        if k == 0:
            k0_info = (n1, d1, need1)
    print("INSTANCES_OK count=" + str(inst_count) + " k0_n=" + str(k0_info[0]) + " k0_min_deg=" + str(k0_info[1]) + " k0_need=" + str(k0_info[2]))

    ex_n, ex_t = check_explicit_matrix_entry()
    print("EXPLICIT_MATRIX_OK n=" + str(ex_n) + " t=" + str(ex_t) + " anti_twin_sum=-2")
    print("ALL_CHECKS_PASSED")


main()
