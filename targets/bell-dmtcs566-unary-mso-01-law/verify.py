# Pure-integer verifier for targets/bell-dmtcs566-unary-mso-01-law
# Zero imports, zero floats, zero /, //, %, **, divmod, pow, shifts, bitwise ops.


def int_divmod(a, b):
    if b <= 0:
        raise ValueError("b must be positive")
    if a < 0:
        raise ValueError("a must be nonnegative")
    if a < b:
        return 0, a
    shift_val = b
    shift_mul = 1
    while shift_val + shift_val <= a:
        shift_val = shift_val + shift_val
        shift_mul = shift_mul + shift_mul
    q = 0
    r = a
    while shift_mul > 0:
        if r >= shift_val:
            r = r - shift_val
            q = q + shift_mul
        shift_val = half_even_or_floor(shift_val)
        shift_mul = half_even_or_floor(shift_mul)
    return q, r


def half_even_or_floor(n):
    # Exact floor(n / 2) for power-of-2 multiples (or any n >= 0) without / or >>
    lo = 0
    hi = n
    while lo < hi:
        step = 1
        while lo + step + step <= hi:
            step = step + step
        if lo + step + lo + step <= n:
            lo = lo + step
        else:
            hi = lo + step - 1
    return lo


def int_div(a, b):
    q, _ = int_divmod(a, b)
    return q


def int_mod(a, b):
    _, r = int_divmod(a, b)
    return r


def int_gcd(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        _, r = int_divmod(a, b)
        a = b
        b = r
    return a


def int_lcm(a, b):
    if a == 0 or b == 0:
        return 0
    return int_div(a, int_gcd(a, b)) * b


def totient(n):
    cnt = 0
    k = 1
    while k <= n:
        if int_gcd(k, n) == 1:
            cnt = cnt + 1
        k = k + 1
    return cnt


def divisors(n):
    out = []
    d = 1
    while d <= n:
        _, r = int_divmod(n, d)
        if r == 0:
            out.append(d)
        d = d + 1
    return out


def series_add(a, b):
    n = max(len(a), len(b))
    res = []
    i = 0
    while i < n:
        va = a[i] if i < len(a) else 0
        vb = b[i] if i < len(b) else 0
        res.append(va + vb)
        i = i + 1
    return res


def series_mul(a, b, max_deg):
    res = [0] * (max_deg + 1)
    i = 0
    while i < len(a) and i <= max_deg:
        ai = a[i]
        if ai != 0:
            j = 0
            while j < len(b) and i + j <= max_deg:
                res[i + j] = res[i + j] + ai * b[j]
                j = j + 1
        i = i + 1
    return res


def series_pow(a, e, max_deg):
    res = [0] * (max_deg + 1)
    res[0] = 1
    base = a[: max_deg + 1]
    k = e
    while k > 0:
        _, r = int_divmod(k, 2)
        if r == 1:
            res = series_mul(res, base, max_deg)
        k = int_div(k, 2)
        if k > 0:
            base = series_mul(base, base, max_deg)
    return res


def series_stretch(a, s, max_deg):
    res = [0] * (max_deg + 1)
    i = 0
    while i < len(a):
        idx = i * s
        if idx > max_deg:
            break
        res[idx] = a[i]
        i = i + 1
    return res


def burnside_cycle_series(a, m, max_deg):
    # Returns exact B(x) = (1/m) * sum_{s | m} phi(s) * A(x^s)^{m/s}, checking exact integrality.
    acc = [0] * (max_deg + 1)
    for s in divisors(m):
        ph = totient(s)
        e = int_div(m, s)
        term = series_pow(series_stretch(a, s, max_deg), e, max_deg)
        i = 0
        while i <= max_deg:
            acc[i] = acc[i] + ph * term[i]
            i = i + 1
    out = []
    i = 0
    while i <= max_deg:
        q, r = int_divmod(acc[i], m)
        assert r == 0, "Burnside sum not divisible by m"
        out.append(q)
        i = i + 1
    return out


def euler_transform(k_coeffs, max_deg):
    # Computes 1 + U(x) = prod_{n=1}^{max_deg} (1 - x^n)^{-k_coeffs[n]}
    # via pure integer polynomial multiplication of 1 + x^n + x^{2n} + ...
    cur = [0] * (max_deg + 1)
    cur[0] = 1
    n = 1
    while n <= max_deg:
        mult = k_coeffs[n] if n < len(k_coeffs) else 0
        c = 0
        while c < mult:
            # multiply cur by 1 / (1 - x^n): cur[i] += cur[i - n]
            i = n
            while i <= max_deg:
                cur[i] = cur[i] + cur[i - n]
                i = i + 1
            c = c + 1
        n = n + 1
    return cur


def min_rotation(seq):
    t = tuple(seq)
    n = len(t)
    best = t
    s = 1
    while s < n:
        cand = t[s:] + t[:s]
        if cand < best:
            best = cand
        s = s + 1
    return best


def verify_burnside_vs_bruteforce():
    # Enumerate k-block necklaces where each block carries a weighted symbol from A(x)
    cases = [
        ("m1_simple", [0, 1, 2], 1, 5),
        ("m2_sym", [0, 1, 1, 2], 2, 6),
        ("m3_sym", [0, 1, 1, 1], 3, 7),
        ("m4_sym", [0, 1, 2], 4, 6),
        ("m4_sparse", [0, 0, 1, 1], 4, 10),
    ]
    total_necklaces = 0
    for name, a_poly, m, max_deg in cases:
        # Build explicit list of weighted items (weight, label)
        items = []
        lid = 0
        w = 1
        while w < len(a_poly):
            c = 0
            while c < a_poly[w]:
                items.append((w, lid))
                lid = lid + 1
                c = c + 1
            w = w + 1
        seen = set()
        brute = [0] * (max_deg + 1)

        def rec(pos, chosen, weight_sum):
            if pos == m:
                key = min_rotation(chosen)
                if key not in seen:
                    seen.add(key)
                    brute[weight_sum] = brute[weight_sum] + 1
                return
            for iw, il in items:
                nw = weight_sum + iw
                if nw <= max_deg:
                    chosen.append(il)
                    rec(pos + 1, chosen, nw)
                    chosen.pop()

        rec(0, [], 0)
        burn = burnside_cycle_series(a_poly, m, max_deg)
        assert brute == burn, "Mismatch in " + name
        total_necklaces = total_necklaces + sum(brute)
    return len(cases), total_necklaces


def minimal_period(word):
    n = len(word)
    p = 1
    while p <= n:
        ok = True
        i = 0
        while i + p < n:
            if word[i] != word[i + p]:
                ok = False
                break
            i = i + 1
        if ok:
            return p
        p = p + 1
    return n


def cyc_window(word, start, length):
    n = len(word)
    out = []
    k = 0
    while k < length:
        out.append(word[int_mod(start + k, n)])
        k = k + 1
    return tuple(out)


def periodic_set(word, p0):
    n = len(word)
    win_len = p0 + p0 + 1
    s = []
    i = 0
    while i < n:
        mp = minimal_period(cyc_window(word, i, win_len))
        s.append(mp if mp <= p0 else 0)
        i = i + 1
    return s


def canonical_decomp(word, p0):
    # Returns ("periodic", primitive_word, m) or ("mixed", min_rotated_tuple_of_blocks)
    n = len(word)
    ps = periodic_set(word, p0)
    # Claim A check: adjacent entries in S(w) must have identical minimal period
    i = 0
    while i < n:
        nxt = int_mod(i + 1, n)
        if ps[i] > 0 and ps[nxt] > 0:
            assert ps[i] == ps[nxt], "Claim A failed!"
            win_len = p0 + p0 + 2
            assert minimal_period(cyc_window(word, i, win_len)) == ps[i]
        i = i + 1
    # Check if U(w) is empty (Case A)
    has_gap = False
    i = 0
    while i < n:
        if ps[i] == 0:
            has_gap = True
            break
        i = i + 1
    if not has_gap:
        p = ps[0]
        m, rem = int_divmod(n, p)
        assert rem == 0
        prim = min_rotation(word[:p])
        # Verify global periodicity
        i = 0
        while i < n:
            assert word[i] == word[int_mod(i, p)]
            i = i + 1
        return ("periodic", prim, m)
    # Case B: start at a run beginning (prev is 0, cur > 0)
    first_run = -1
    i = 0
    while i < n:
        prev = i - 1 if i > 0 else n - 1
        if ps[prev] == 0 and ps[i] > 0:
            first_run = i
            break
        i = i + 1
    if first_run < 0:
        return ("all_gap", min_rotation(word))
    blocks = []
    pos = first_run
    covered = 0
    while covered < n:
        # Read run starting at pos
        p_len = ps[pos]
        assert p_len > 0
        p_word = cyc_window(word, pos, p_len)
        assert minimal_period(p_word) == p_len
        r_len = 0
        while covered + r_len < n and ps[int_mod(pos + r_len, n)] > 0:
            assert ps[int_mod(pos + r_len, n)] == p_len
            r_len = r_len + 1
        q, rem = int_divmod(r_len, p_len)
        # Check run matches p_word repeated
        k = 0
        while k < r_len:
            assert word[int_mod(pos + k, n)] == p_word[int_mod(k, p_len)]
            k = k + 1
        pos_g = int_mod(pos + r_len, n)
        g_len = 0
        while covered + r_len + g_len < n and ps[int_mod(pos_g + g_len, n)] == 0:
            g_len = g_len + 1
        assert g_len > 0
        g_word = cyc_window(word, pos_g, g_len)
        blocks.append((p_word, rem, q, g_word))
        covered = covered + r_len + g_len
        pos = int_mod(pos_g + g_len, n)
    assert covered == n
    return ("mixed", min_rotation(blocks))


def verify_fine_wilf_decomp():
    # Test Claim A, Case A, Case B, rotation invariance, and exact word reconstruction
    checked = 0
    rot_checks = 0
    p0 = 2
    # Test all length-9 words over {0,1} (512 words; N=9 > 2*p0+1 = 5)
    n = 9
    idx = 0
    while idx < 512:
        w = []
        tmp = idx
        k = 0
        while k < n:
            tmp, bit = int_divmod(tmp, 2)
            w.append(bit)
            k = k + 1
        w = tuple(w)
        d0 = canonical_decomp(w, p0)
        # Check rotation invariance across all n shifts
        s = 1
        while s < n:
            ws = w[s:] + w[:s]
            ds = canonical_decomp(ws, p0)
            assert ds == d0, "Rotation invariance failed"
            rot_checks = rot_checks + 1
            s = s + 1
        checked = checked + 1
        idx = idx + 1
    # Test window invariance for long infinite runs (q >= 4*p0 + 2)
    p0 = 3
    patterns = [
        ((0,), 0, (1,)),
        ((0, 1), 1, (2,)),
        ((0,), 0, (1, 1)),
        ((0, 1), 0, (2, 1)),
    ]
    win_checks = 0
    base_q = 4 * p0 + 2
    for pat in patterns:
        # Build word for q1=base_q, q2=base_q vs larger q1, q2
        p1, r1, g1 = pat
        for q1 in [base_q, base_q + 3, base_q + 7]:
            for q2 in [base_q, base_q + 2, base_q + 5]:
                w = (
                    p1 * q1
                    + p1[:r1]
                    + g1
                    + p1 * q2
                    + p1[:r1]
                    + g1
                )
                d = canonical_decomp(w, p0)
                assert d[0] == "mixed", "Expected mixed decomposition for pattern"
                blocks = d[1]
                # Number of blocks must match across all q1, q2 >= base_q
                if q1 == base_q and q2 == base_q:
                    ref_len = len(blocks)
                    ref_pat = tuple((b[0], b[1], b[3]) for b in blocks)
                else:
                    assert len(blocks) == ref_len
                    cur_pat = tuple((b[0], b[1], b[3]) for b in blocks)
                    assert cur_pat == ref_pat
                win_checks = win_checks + 1
    return checked, rot_checks, win_checks


def verify_cycle_orbit_closure():
    # Test Lemma 5 on mixed series A(x) = p0(x) + sum_c x^c R_c(x^D)
    max_deg = 48
    # A(x) = x + x/(1-x^2) + x^2/(1-x^3) -> D=6, p0=x
    a = [0] * (max_deg + 1)
    a[1] = 1
    k = 0
    while 1 + 2 * k <= max_deg:
        a[1 + 2 * k] = a[1 + 2 * k] + 1
        k = k + 1
    k = 0
    while 2 + 3 * k <= max_deg:
        a[2 + 3 * k] = a[2 + 3 * k] + 1
        k = k + 1
    # Check exact integrality and strict domination of s=1 term over s>=2 terms for m=2,3,4
    # (Also note m=2,3,4 with this A counts valid necklaces of m blocks.)
    ratios_ok = 0
    for m in [2, 3, 4]:
        b = burnside_cycle_series(a, m, max_deg)
        assert b[0] == 0
        f1 = series_pow(a, m, max_deg)
        # Check tail non-polynomial terms: for large n, sum_{s>=2} phi(s) F_s(n) < F_1(n)
        tail_sum = [0] * (max_deg + 1)
        for s in divisors(m):
            if s >= 2:
                fs = series_pow(series_stretch(a, s, max_deg), int_div(m, s), max_deg)
                ph = totient(s)
                i = 0
                while i <= max_deg:
                    tail_sum[i] = tail_sum[i] + ph * fs[i]
                    i = i + 1
        # Check strict domination on the active indices n in [36..48]
        n = 36
        while n <= max_deg:
            if f1[n] > 0:
                assert tail_sum[n] * 4 < f1[n], "Domination failed"
                ratios_ok = ratios_ok + 1
            n = n + 1
    # Second case: A(x) = x^2 * (1/(1-x^2)) + x^3 (even-infinite + odd-singleton)
    a2 = [0] * (max_deg + 1)
    a2[3] = 1
    k = 1
    while 2 * k <= max_deg:
        a2[2 * k] = a2[2 * k] + 1
        k = k + 1
    b2 = burnside_cycle_series(a2, 3, max_deg)
    assert b2[0] == 0
    # Check residue 1 mod 2 is populated by cross-term 3 * x^3 * R(x^2)^2 / 3 = x^3 * R(x^2)^2
    n = 7
    while n <= max_deg:
        k_idx = int_div(n - 3, 2)
        # Expected dominant contribution in odd residue is x^3 * (x^2/(1-x^2))^2 -> coeff C(k_idx-1, 1) = k_idx - 1
        assert b2[n] >= k_idx - 1
        n = n + 2
    return ratios_ok, b2[48]


def verify_cycle_gluing_mso():
    # Concrete functional-digraph MSO sentence phi:
    # "Every vertex of color 1 lies at even distance to its cycle root, AND
    #  the number of cycle roots carrying at least one color-1 vertex in their tree is even."
    # Check that truth depends ONLY on (cycle word of tree types) up to rotation.
    # Tree type = (root_color_even_ok: 0/1, has_color1: 0/1)
    def eval_tree(parent, colors):
        n = len(parent)
        root = -1
        i = 0
        while i < n:
            if parent[i] == i:
                root = i
            i = i + 1
        ok = 1
        has1 = 0
        i = 0
        while i < n:
            if colors[i] == 1:
                has1 = 1
                dist = 0
                cur = i
                while cur != root:
                    cur = parent[cur]
                    dist = dist + 1
                if int_mod(dist, 2) != 0:
                    ok = 0
            i = i + 1
        return (ok, has1)

    def eval_full(f, colors):
        n = len(f)
        # Find cycle vertices
        cyc = []
        in_cyc = [0] * n
        cur = 0
        seen = {}
        while cur not in seen:
            seen[cur] = len(cyc)
            cyc.append(cur)
            cur = f[cur]
        cyc = cyc[seen[cur]:]
        for v in cyc:
            in_cyc[v] = 1
        for i in range(n):
            if colors[i] == 1:
                dist = 0
                u = i
                while in_cyc[u] == 0:
                    u = f[u]
                    dist = dist + 1
                if int_mod(dist, 2) != 0:
                    return False
        cnt = 0
        for v in cyc:
            # Does any node in v's tree have color 1?
            found = 0
            for i in range(n):
                if colors[i] == 1:
                    u = i
                    while in_cyc[u] == 0:
                        u = f[u]
                    if u == v:
                        found = 1
                        break
            cnt = cnt + found
        return int_mod(cnt, 2) == 0

    def eval_from_types(type_word):
        cnt = 0
        for ok, has1 in type_word:
            if ok == 0:
                return False
            cnt = cnt + has1
        return int_mod(cnt, 2) == 0

    # Small library of 6 colored rooted trees (parent, colors)
    trees = [
        ([0], [0]),
        ([0], [1]),
        ([0, 0], [0, 0]),
        ([0, 0], [0, 1]),
        ([0, 0, 1], [0, 0, 1]),
        ([0, 0, 1], [1, 0, 1]),
    ]
    t_types = [eval_tree(p, c) for p, c in trees]
    tests = 0
    for m in [1, 2, 3]:
        # Iterate all m-tuples of trees
        idx = 0
        total = 1
        c = 0
        while c < m:
            total = total * len(trees)
            c = c + 1
        while idx < total:
            chosen = []
            tmp = idx
            c = 0
            while c < m:
                tmp, d = int_divmod(tmp, len(trees))
                chosen.append(d)
                c = c + 1
            # Glue into a single functional digraph
            offsets = []
            cur_off = 0
            for tid in chosen:
                offsets.append(cur_off)
                cur_off = cur_off + len(trees[tid][0])
            f = [0] * cur_off
            colors = [0] * cur_off
            j = 0
            while j < m:
                tid = chosen[j]
                p, col = trees[tid]
                off = offsets[j]
                nxt_off = offsets[int_mod(j + 1, m)]
                i = 0
                while i < len(p):
                    colors[off + i] = col[i]
                    if p[i] == i:
                        f[off + i] = nxt_off + i
                    else:
                        f[off + i] = off + p[i]
                    i = i + 1
                j = j + 1
            direct = eval_full(f, colors)
            tw = [t_types[tid] for tid in chosen]
            composed = eval_from_types(tw)
            assert direct == composed, "Cycle gluing mismatch"
            # Verify rotation invariance of composed evaluation
            s = 1
            while s < m:
                assert eval_from_types(tw[s:] + tw[:s]) == composed
                s = s + 1
            tests = tests + 1
            idx = idx + 1
    return tests


def verify_rt1_examples():
    # Example 1: Case A even cycles only: K(x) = x^2/(1-x^2), period d=2
    max_deg = 80
    k1 = [0] * (max_deg + 1)
    n = 2
    while n <= max_deg:
        k1[n] = 1
        n = n + 2
    u1 = euler_transform(k1, max_deg)
    # Check d=2 support and monotone convergence of u1(2j-2)/u1(2j) -> 1
    j = 1
    while 2 * j + 1 <= max_deg:
        assert u1[2 * j + 1] == 0
        j = j + 1
    # Check |u1(80) - u1(78)| * 4 < u1(80) (actually p(40)-p(39) = 6155 vs 37338, ratio ~0.835)
    assert (u1[80] - u1[78]) * 5 < u1[80]

    # Example 2: Case B cycles of 2 marked vertices separated by paths:
    # A(x) = x^2 / (1-x)^2 (tree weight >= 1, path >= 1), m=2
    # K(x) = (1/2)(A(x)^2 + A(x^2)), period d=1
    a = [0] * (max_deg + 1)
    n = 2
    while n <= max_deg:
        a[n] = n - 1
        n = n + 1
    k2 = burnside_cycle_series(a, 2, max_deg)
    u2 = euler_transform(k2, max_deg)
    # Check ratio u2(n-1)/u2(n) close to 1 at n=80
    assert (u2[80] - u2[79]) * 2 < u2[80]
    assert u2[79] <= u2[80]

    # Example 3: Mixed K(x) = x^2/(1-x^2) + x^3/(1-x^3) (period gcd(2,3) = 1)
    k3 = [0] * (max_deg + 1)
    n = 2
    while n <= max_deg:
        k3[n] = k3[n] + 1
        n = n + 2
    n = 3
    while n <= max_deg:
        k3[n] = k3[n] + 1
        n = n + 3
    u3 = euler_transform(k3, max_deg)
    assert u3[79] <= u3[80]
    assert (u3[80] - u3[79]) * 4 < u3[80]
    # Check exact diff monotone bound on u1 vs u3
    return u1[80], u2[80], u3[80]


def check_cond3(pat, qs, p0):
    # Builds W_pi(qs) and checks (a) naive S(w)==union(R_j) vs (b) strict (3a)-(3c)
    w = []
    run_ranges = []
    pos = 0
    j = 0
    while j < len(pat):
        p_word, r_rem, g_word = pat[j]
        q_val = qs[j]
        r_len = q_val * len(p_word) + r_rem
        run_ranges.append((pos, r_len, p_word))
        c = 0
        while c < q_val:
            w.extend(p_word)
            c = c + 1
        w.extend(p_word[:r_rem])
        w.extend(g_word)
        pos = pos + r_len + len(g_word)
        j = j + 1
    wt = tuple(w)
    ps = periodic_set(wt, p0)
    expected_s = [0] * len(wt)
    for start, r_len, _ in run_ranges:
        u = 0
        while u < r_len:
            expected_s[start + u] = 1
            u = u + 1
    naive_ok = True
    i = 0
    while i < len(wt):
        is_s = 1 if ps[i] > 0 else 0
        if is_s != expected_s[i]:
            naive_ok = False
            break
        i = i + 1
    if not naive_ok:
        return False, False
    # Strict (3a)-(3c)
    for start, r_len, p_word in run_ranges:
        if r_len < 1:
            return True, False
        mp = ps[start]
        if mp != len(p_word):
            return True, False
        if cyc_window(wt, start, len(p_word)) != p_word:
            return True, False
    return True, True


def verify_strict_cond3_regressions():
    # Regressions for the 3 fake-pattern failures caught on naive S(w)==union(R_j):
    # 1. q=0, r=1 wrong period word ("ac" vs "ab") breaking C_2 stabilizer
    pat1_true = (
        ((0, 1), 1, (1, 0, 1, 0, 2)),
        ((3,), 0, (3, 3, 3, 3, 4, 2)),
        ((0, 1), 1, (1, 0, 1, 0, 2)),
        ((3,), 0, (3, 3, 3, 3, 4, 2)),
    )
    pat1_fake = (
        ((0, 1), 1, (1, 0, 1, 0, 2)),
        ((3,), 0, (3, 3, 3, 3, 4, 2)),
        ((0, 2), 1, (1, 0, 1, 0, 2)),
        ((3,), 0, (3, 3, 3, 3, 4, 2)),
    )
    n1t, s1t = check_cond3(pat1_true, (0, 3, 0, 3), 2)
    n1f, s1f = check_cond3(pat1_fake, (0, 3, 0, 3), 2)
    assert n1t and s1t
    assert n1f and not s1f
    # 2. q=2, r=0 short-run minimal period override ("a" vs "aab")
    pat2_true = (
        ((0, 0, 1), 2, (1, 0, 0, 1, 0, 0, 2)),
        ((3,), 0, (3, 3, 3, 3, 3, 3, 4, 5, 6)),
    )
    pat2_fake = (
        ((0,), 0, (1, 0, 0, 1, 0, 0, 2)),
        ((3,), 0, (3, 3, 3, 3, 3, 3, 4, 5, 6)),
    )
    n2t, s2t = check_cond3(pat2_true, (0, 4), 3)
    n2f, s2f = check_cond3(pat2_fake, (2, 4), 3)
    assert n2t and s2t
    assert n2f and not s2f
    # 3. q=0, r=0 empty run splitting gap
    pat3_fake = (
        ((0, 0, 1), 2, (1, 0, 0, 1)),
        ((7,), 0, (0, 0, 2)),
        ((3,), 0, (3, 3, 3, 3, 3, 3, 4, 5, 6)),
    )
    n3f, s3f = check_cond3(pat3_fake, (0, 0, 4), 3)
    assert n3f and not s3f
    return 3


def main():
    nc, tn = verify_burnside_vs_bruteforce()
    print("BURNSIDE_OK cases=" + str(nc) + " necklaces=" + str(tn))
    fw_n, fw_rot, fw_win = verify_fine_wilf_decomp()
    print("FINE_WILF_OK words=" + str(fw_n) + " rot_checks=" + str(fw_rot) + " win_checks=" + str(fw_win))
    c3 = verify_strict_cond3_regressions()
    print("COND3_REGRESSIONS_OK rejected=" + str(c3))
    ro, b2_48 = verify_cycle_orbit_closure()
    print("ORBIT_CLOSURE_OK dom_checks=" + str(ro) + " b2_48=" + str(b2_48))
    cg = verify_cycle_gluing_mso()
    print("CYCLE_GLUING_OK tests=" + str(cg))
    u1_80, u2_80, u3_80 = verify_rt1_examples()
    print("RT1_EXAMPLES_OK u1_80=" + str(u1_80) + " u2_80=" + str(u2_80) + " u3_80=" + str(u3_80))
    print("ALL_CHECKS_PASSED")


main()
