"""Pure-integer, zero-float, zero-division, zero-bitwise AST-audited verifier
for the complete complexity classification of destructive cw-manipulation
in the randomized cup protocol (arXiv:cs/0307003v1, Table 2, p. 13):
  - m in {2, 3, 4, 5, 6} (all balanced binary trees, incl. both shapes at m=6): in P
    via identical-vote dominance (for any fixed pairwise tie-breaking rule).
  - every fixed m >= 7 (size-balanced binary trees T_m): NP-complete
    via PARTITION -> Paley tournament QR_7 + (m - 7) universally beaten dummies.
"""

import ast
import sys


def audit_self():
    with open(__file__, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=__file__)
    allowed_imports = {"ast", "sys"}
    seen_imports = set()
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                seen_imports.add(alias.name)
                if alias.name not in allowed_imports:
                    raise AssertionError("Disallowed import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("Disallowed ImportFrom")
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, float) or isinstance(node.value, complex):
                raise AssertionError("Disallowed float/complex constant")
        elif isinstance(node, ast.BinOp):
            if not isinstance(node.op, allowed_binops):
                raise AssertionError("Disallowed BinOp: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            if not isinstance(node.op, allowed_binops):
                raise AssertionError("Disallowed AugAssign: " + type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            if isinstance(node.op, ast.Invert):
                raise AssertionError("Disallowed bitwise Invert")
    if seen_imports != allowed_imports:
        raise AssertionError("Unexpected imports: " + str(seen_imports))
    print("AST_AUDIT_OK nodes=" + str(nodes))


def pow2(k):
    res = 1
    for _ in range(k):
        res = res * 2
    return res


def gen_perms(items):
    if len(items) <= 1:
        return [tuple(items)]
    out = []
    for i in range(len(items)):
        head = items[i]
        rest = items[:i] + items[i + 1 :]
        for p in gen_perms(rest):
            out.append((head,) + p)
    return out


def gen_subsets_of_size(items, k):
    if k == 0:
        return [()]
    if k > len(items):
        return []
    out = []
    for i in range(len(items) - k + 1):
        head = items[i]
        for tail in gen_subsets_of_size(items[i + 1 :], k - 1):
            out.append((head,) + tail)
    return out


def eval_labeled_tree(shape, perm, W):
    if isinstance(shape, int):
        return perm[shape]
    l = eval_labeled_tree(shape[0], perm, W)
    r = eval_labeled_tree(shape[1], perm, W)
    if W[l][r]:
        return l
    return r


def tree_size(t):
    if t == (1,):
        return 1
    return t[0]


def wedderburn_keys(n):
    if n == 1:
        return [(1,)]
    out = []
    a = 1
    while a + a <= n:
        b = n - a
        la = wedderburn_keys(a)
        lb = wedderburn_keys(b)
        if a < b:
            for x in la:
                for y in lb:
                    out.append((n, x, y) if x <= y else (n, y, x))
        else:
            for i in range(len(la)):
                x = la[i]
                for j in range(i, len(lb)):
                    y = lb[j]
                    out.append((n, x, y) if x <= y else (n, y, x))
        a = a + 1
    return out


def win_counts_dp(tkey, m, W):
    memo = {}

    def rec(t, subset):
        key = (t, subset)
        if key in memo:
            return memo[key]
        res = [0] * m
        if t == (1,):
            res[subset[0]] = 1
            memo[key] = res
            return res
        ls = t[1]
        rs = t[2]
        a = tree_size(ls)
        sset = set(subset)
        for left in gen_subsets_of_size(subset, a):
            lset = set(left)
            right = tuple(x for x in subset if x not in lset)
            lc = rec(ls, left)
            rc = rec(rs, right)
            for u in left:
                lu = lc[u]
                if lu:
                    su = 0
                    Wu = W[u]
                    for v in right:
                        if Wu[v]:
                            su = su + rc[v]
                    res[u] = res[u] + lu * su
            for u in right:
                ru = rc[u]
                if ru:
                    su = 0
                    Wu = W[u]
                    for v in left:
                        if Wu[v]:
                            su = su + lc[v]
                    res[u] = res[u] + ru * su
        memo[key] = res
        return res

    return rec(tkey, tuple(range(m)))


def build_W_from_bits(m, pairs, bits, killers):
    W = [[0] * m for _ in range(m)]
    h = m - 1
    for i in range(h):
        if killers[i]:
            W[i][h] = 1
        else:
            W[h][i] = 1
    for idx in range(len(pairs)):
        u = pairs[idx][0]
        v = pairs[idx][1]
        if bits[idx]:
            W[u][v] = 1
        else:
            W[v][u] = 1
    return W


def verify_identical_vote_dominance(m, tkey, labeled_shape, check_all_k):
    h = m - 1
    pairs = []
    for u in range(h):
        for v in range(u + 1, h):
            pairs.append((u, v))
    p = len(pairs)
    num_t = pow2(p)
    all_bits = []
    for idx in range(num_t):
        bits = [0] * p
        x = idx
        # extract base-2 digits without // or % using repeated subtraction
        val = pow2(p - 1) if p > 0 else 1
        for j in range(p - 1, -1, -1):
            if x >= val:
                bits[j] = 1
                x = x - val
            if j > 0:
                val = 0
                # compute pow2(j - 1)
                val = pow2(j - 1)
        all_bits.append(tuple(bits))

    perms_h = gen_perms(list(range(h)))
    ord_bits = set()
    for L in perms_h:
        pos = [0] * h
        for i in range(h):
            pos[L[i]] = i
        ob = []
        for u, v in pairs:
            ob.append(1 if pos[u] < pos[v] else 0)
        ord_bits.add(tuple(ob))
    ord_bits = list(ord_bits)

    # Choose killer subsets: all for m<=5, representative sizes 0..h for m=6 (by S_5 symmetry)
    killer_list = []
    if check_all_k:
        nk = pow2(h)
        for ki in range(nk):
            kb = [0] * h
            x = ki
            for j in range(h - 1, -1, -1):
                pw = pow2(j)
                if x >= pw:
                    kb[j] = 1
                    x = x - pw
            killer_list.append(tuple(kb))
    else:
        for ksz in range(h + 1):
            kb = [1 if i < ksz else 0 for i in range(h)]
            killer_list.append(tuple(kb))

    # Precompute all subsets of pairs of size >= 3 (sizes 0, 1, 2 are always acyclic)
    var_subsets = []
    for sz in range(3, p + 1):
        for sv in gen_subsets_of_size(list(range(p)), sz):
            var_subsets.append(sv)

    # Cross-check DP against full permutation enumeration on representative tournaments
    perms_m = gen_perms(list(range(m)))
    sample_indices = [0, num_t - 1]
    if num_t > 4:
        sample_indices.append(1)
    sample_k = killer_list[0]
    if len(killer_list) > 1:
        sample_k = killer_list[1]
    for si in sample_indices:
        Ws = build_W_from_bits(m, pairs, all_bits[si], sample_k)
        dp_c = win_counts_dp(tkey, m, Ws)
        bf_c = [0] * m
        for pm in perms_m:
            w = eval_labeled_tree(labeled_shape, pm, Ws)
            bf_c[w] = bf_c[w] + 1
        assert dp_c == bf_c, "DP vs BF mismatch at m=" + str(m)

    # Exhaustive check using exact min_L hw(base U L|_{sv}) <= min_{t matching base} hw(t)
    cases = 0
    for killers in killer_list:
        hw = [0] * num_t
        for ti in range(num_t):
            Wt = build_W_from_bits(m, pairs, all_bits[ti], killers)
            hw[ti] = win_counts_dp(tkey, m, Wt)[h]
        for sv in var_subsets:
            sv_set = set(sv)
            fixed_idx = tuple(i for i in range(p) if i not in sv_set)
            # Group tournaments by their fixed-edge pattern
            min_t_by_base = {}
            for ti in range(num_t):
                b = all_bits[ti]
                base = tuple(b[i] for i in fixed_idx)
                val = hw[ti]
                if base not in min_t_by_base or val < min_t_by_base[base]:
                    min_t_by_base[base] = val
            # Precompute unique order patterns restricted to sv
            lp_set = set()
            for ob in ord_bits:
                lp_set.add(tuple(ob[i] for i in sv))
            lp_list = list(lp_set)
            # Build map bits -> index (simple base-2 sum)
            pweights = [pow2(j) for j in range(p)]
            for base, best_t in min_t_by_base.items():
                base_idx = 0
                for j in range(len(fixed_idx)):
                    if base[j]:
                        base_idx = base_idx + pweights[fixed_idx[j]]
                best_l = None
                for lp in lp_list:
                    idx = base_idx
                    for j in range(len(sv)):
                        if lp[j]:
                            idx = idx + pweights[sv[j]]
                    v = hw[idx]
                    if best_l is None or v < best_l:
                        best_l = v
                assert best_l <= best_t, "Dominance failed at m=" + str(m)
                cases = cases + 1
    return cases


def make_qr7_variant(abc_edges):
    # 0=a, 1=b, 2=c, 3=d, 4=e, 5=f, 6=h
    W = [[0] * 7 for _ in range(7)]
    cyc = ((0, 1), (1, 2), (2, 0))
    # d > f > e > d
    W[3][5] = 1
    W[5][4] = 1
    W[4][3] = 1
    # cross edges: a>{d,e}, b>{e,f}, c>{f,d}; f>a, d>b, e>c
    W[0][3] = 1
    W[0][4] = 1
    W[5][0] = 1
    W[1][4] = 1
    W[1][5] = 1
    W[3][1] = 1
    W[2][5] = 1
    W[2][3] = 1
    W[4][2] = 1
    # h beats {a,b,c}, loses to {d,e,f}
    for i in range(3):
        W[6][i] = 1
        W[3 + i][6] = 1
    for u, v in abc_edges:
        W[u][v] = 1
        W[v][u] = 0
    # Verify tournament completeness
    for u in range(7):
        assert W[u][u] == 0
        for v in range(u + 1, 7):
            assert W[u][v] + W[v][u] == 1
    return W


def verify_qr7_and_all_m_ge_7():
    # 1) Explicit isomorphism to Paley QR_7 on Z_7: u -> v iff v - u in {1,2,4} mod 7
    iso = (1, 2, 4, 5, 3, 6, 0)  # a=1, b=2, c=4, d=5, e=3, f=6, h=0
    qr_diffs = {1, 2, 4, -6, -5, -3}
    W_c1 = make_qr7_variant(((0, 1), (1, 2), (2, 0)))
    for u in range(7):
        for v in range(7):
            if u == v:
                continue
            in_qr = 1 if (iso[v] - iso[u]) in qr_diffs else 0
            assert W_c1[u][v] == in_qr

    # 2) Verify all 11 unordered full binary trees on 7 leaves
    trees7 = wedderburn_keys(7)
    assert len(trees7) == 11
    t1_edges = ((0, 1), (1, 2), (0, 2))
    t2_edges = ((1, 0), (1, 2), (0, 2))
    c2_edges = ((1, 0), (2, 1), (0, 2))
    all_t1 = (((0, 1), (1, 2), (0, 2)), ((1, 0), (1, 2), (2, 0)), ((0, 1), (2, 1), (2, 0)))
    all_t2 = (((1, 0), (1, 2), (0, 2)), ((0, 1), (2, 1), (0, 2)), ((1, 0), (2, 1), (2, 0)))
    W_t1 = make_qr7_variant(t1_edges)
    W_t2 = make_qr7_variant(t2_edges)
    W_c2 = make_qr7_variant(c2_edges)
    Ws_t1 = [make_qr7_variant(e) for e in all_t1]
    Ws_t2 = [make_qr7_variant(e) for e in all_t2]

    # Full 7! = 5040 permutation cross-check on balanced tree T_7 = ((2,1),(2,2))
    t7_bal_key = (7, (3, (1,), (2, (1,), (1,))), (4, (2, (1,), (1,)), (2, (1,), (1,))))
    assert t7_bal_key in trees7
    t7_labeled = ((0, (1, 2)), ((3, 4), (5, 6)))
    perms7 = gen_perms([0, 1, 2, 3, 4, 5, 6])
    assert len(perms7) == 5040
    for W_chk, expected in ((W_c1, 720), (W_t1, 736), (W_t2, 752), (W_c2, 768)):
        bf = 0
        for pm in perms7:
            if eval_labeled_tree(t7_labeled, pm, W_chk) == 6:
                bf = bf + 1
        assert bf == expected
        assert win_counts_dp(t7_bal_key, 7, W_chk)[6] == expected

    diffs = {}
    for tk in trees7:
        v1 = win_counts_dp(tk, 7, W_c1)[6]
        assert v1 == 720
        vt1 = win_counts_dp(tk, 7, W_t1)[6]
        vt2 = win_counts_dp(tk, 7, W_t2)[6]
        vc2 = win_counts_dp(tk, 7, W_c2)[6]
        for Wo in Ws_t1:
            assert win_counts_dp(tk, 7, Wo)[6] == vt1
        for Wo in Ws_t2:
            assert win_counts_dp(tk, 7, Wo)[6] == vt2
        diffs[tk] = (vt1 - 720, vt2 - 720, vc2 - 720)
    print("QR7_SYMMETRY_AND_TREES_OK trees=11 bf_5040=True orbits=True")

    # 3) Precompute binomial coefficients C[n][k] for n <= 2401, k <= 7 using only +
    N0 = 1200
    MAX_N = 2400
    C = [[0] * 8 for _ in range(MAX_N + 2)]
    for n in range(MAX_N + 2):
        C[n][0] = 1
        lim = n if n < 7 else 7
        for k in range(1, lim + 1):
            C[n][k] = C[n - 1][k - 1] + C[n - 1][k]

    # 4) Exact pure-integer DP for size-balanced trees n=1..2399, k=1..7 (NO // used!)
    dist_memo = {}
    dist_memo[(1, 1)] = {(1,): 1}

    # Store floor(n/2) incrementally without // or %
    floor_half = [0] * (MAX_N + 2)
    hval = 0
    for n in range(2, MAX_N + 2):
        if hval + hval + 2 <= n:
            hval = hval + 1
        floor_half[n] = hval

    for n in range(2, MAX_N):
        a = floor_half[n]
        b = n - a
        assert a == b or a + 1 == b
        lim_k = n if n < 7 else 7
        for k in range(1, lim_k + 1):
            out = {}
            # ka = 0 (all in b)
            if k <= b:
                for tb, cb in dist_memo[(b, k)].items():
                    out[tb] = out.get(tb, 0) + cb
            # kb = 0 (all in a)
            if k <= a:
                for ta, ca in dist_memo[(a, k)].items():
                    out[ta] = out.get(ta, 0) + ca
            # split: 1 <= ka <= k-1
            for ka in range(1, k):
                kb = k - ka
                if ka <= a and kb <= b:
                    da = dist_memo[(a, ka)]
                    db = dist_memo[(b, kb)]
                    for ta, ca in da.items():
                        for tb, cb in db.items():
                            tt = (k, ta, tb) if ta <= tb else (k, tb, ta)
                            out[tt] = out.get(tt, 0) + ca * cb
            dist_memo[(n, k)] = out

    # Check ALL m in [7, 1199] have strictly positive exact gap for all 3 orbits
    for m in range(7, N0):
        dm = dist_memo[(m, 7)]
        tot = 0
        for v in dm.values():
            tot = tot + v
        assert tot == C[m][7]
        for j in range(3):
            gap = 0
            for t, cnt in dm.items():
                gap = gap + cnt * diffs[t][j]
            assert gap > 0, "Negative/zero gap at m=" + str(m)

    # 5) Verify the exact rational certificate (L0, U0) scaled by S = 10^12 at N0 = 1200!
    S = 1000000000000
    keys_by_k = {}
    for k in range(1, 8):
        keys_by_k[k] = wedderburn_keys(k)

    L_cert = {
        1: [S],
        2: [995019369503],
        3: [988412518859],
        4: [559052865173, 420692935081],
        5: [183471280516, 138063994144, 647692233226],
        6: [34714234899, 26122812847, 122548555083, 264451671256, 199002557179, 310151996177],
        7: [3737266490, 2812330831, 13193337248, 28470348610, 21424225266, 33390356019, 59358052911, 44667535139, 209546419156, 300452642417, 226093652077],
    }
    U_cert = {
        1: [S],
        2: [1001669449082],
        3: [1005017646761],
        4: [577591279576, 432471068808],
        5: [194252081523, 145446110918, 677131729362],
        6: [38086297611, 28517088844, 132762750154, 283588189411, 212336459556, 330064791542],
        7: [4307865138, 3225511026, 15016529798, 32076094324, 24016953313, 37332970066, 66024436907, 49435751207, 230150641332, 328290005725, 245806913427],
    }

    L_map = {}
    U_map = {}
    for k in range(1, 8):
        assert len(keys_by_k[k]) == len(L_cert[k]) == len(U_cert[k])
        L_map[k] = {}
        U_map[k] = {}
        for i in range(len(keys_by_k[k])):
            tk = keys_by_k[k][i]
            L_map[k][tk] = L_cert[k][i]
            U_map[k][tk] = U_cert[k][i]
            assert 0 <= L_cert[k][i] <= U_cert[k][i]

    # Exact q_lo(k, a) = nlo_num / dhi_den and q_hi(k, a) = nhi_num / dlo_den
    # All share the same denominator per k!
    def q_lo_hi(k):
        # N0^k
        N0k = 1
        for _ in range(k):
            N0k = N0k * N0
        p2k = pow2(k)
        # same_lo = 2 * prod_{r=0}^{k-1}(N0 - 2r - 1) / (2^k * N0^k)
        prod_odd = 1
        for r in range(k):
            prod_odd = prod_odd * (N0 - 2 * r - 1)
        dhi_num = p2k * N0k - 2 * prod_odd
        # den_hi = dhi_num / (p2k * N0k)
        # fall_lo = prod_{r=0}^{k-1}(N0 - r) / N0^k
        prod_fall = 1
        for r in range(k):
            prod_fall = prod_fall * (N0 - r)
        dlo_num = p2k * prod_fall - 2 * N0k
        # den_lo = dlo_num / (p2k * N0k)
        # num_lo(a) = C(k,a) * prod_{i=0}^{a-1}(N0 - 2i - 1) * prod_{j=0}^{b-1}(N0 - 2j - 1) / (p2k * N0k)
        # => q_lo(a) = C(k,a) * prod_i * prod_j / dhi_num  (since p2k*N0k cancels!)
        # num_hi(a) = C(k,a) * N0k / (p2k * N0k)
        # => q_hi(a) = C(k,a) * N0k / dlo_num             (since p2k*N0k cancels!)
        assert dhi_num > 0 and dlo_num > 0
        qlo = {}
        qhi = {}
        for a in range(1, k):
            b = k - a
            pa = 1
            for i in range(a):
                pa = pa * (N0 - 2 * i - 1)
            pb = 1
            for j in range(b):
                pb = pb * (N0 - 2 * j - 1)
            qlo[a] = C[k][a] * pa * pb
            qhi[a] = C[k][a] * N0k
        return qlo, dhi_num, qhi, dlo_num

    # Check step invariant L_cert[k][t] <= L_step[k][t] and U_step[k][t] <= U_cert[k][t]
    # Note: L_step[k][t] / S = sum_{a,ta,tb} (qlo[a]/dhi_num) * (L_map[a][ta]/S) * (L_map[b][tb]/S)
    # Cross-multiply by (S * S * dhi_num):
    #   L_map[k][t] * S * dhi_num <= sum qlo[a] * L_map[a][ta] * L_map[b][tb]
    #   sum qhi[a] * U_map[a][ta] * U_map[b][tb] <= U_map[k][t] * S * dlo_num
    for k in range(2, 8):
        qlo, dhi_num, qhi, dlo_num = q_lo_hi(k)
        l_acc = {tk: 0 for tk in keys_by_k[k]}
        u_acc = {tk: 0 for tk in keys_by_k[k]}
        for a in range(1, k):
            b = k - a
            for ta in keys_by_k[a]:
                for tb in keys_by_k[b]:
                    tt = (k, ta, tb) if ta <= tb else (k, tb, ta)
                    l_acc[tt] = l_acc[tt] + qlo[a] * L_map[a][ta] * L_map[b][tb]
                    u_acc[tt] = u_acc[tt] + qhi[a] * U_map[a][ta] * U_map[b][tb]
        for tk in keys_by_k[k]:
            assert L_map[k][tk] * S * dhi_num <= l_acc[tk], "L_step fail k=" + str(k)
            assert u_acc[tk] <= U_map[k][tk] * S * dlo_num, "U_step fail k=" + str(k)

        # Also check base interval n in [1200, 2399]
        for n in range(N0, MAX_N):
            dm = dist_memo[(n, k)]
            tot = C[n][k]
            for tk in keys_by_k[k]:
                cnt = dm.get(tk, 0)
                assert L_map[k][tk] * tot <= S * cnt, "L_base fail"
                assert S * cnt <= U_map[k][tk] * tot, "U_base fail"

    # Verify q_lo <= q_n <= q_hi explicitly at n in {1200, 1201, 2400, 2401}
    for n in (N0, N0 + 1, MAX_N, MAX_N + 1):
        x = floor_half[n]
        y = n - x
        for k in range(2, 8):
            qlo, dhi_num, qhi, dlo_num = q_lo_hi(k)
            den = C[n][k] - C[x][k] - C[y][k]
            for a in range(1, k):
                num = C[x][a] * C[y][k - a]
                assert qlo[a] * den <= num * dhi_num
                assert num * dlo_num <= qhi[a] * den

    # Verify strictly positive lower bound on all 3 gaps for ALL m >= 1200
    final_gaps = []
    for j in range(3):
        g = 0
        for tk in trees7:
            d = diffs[tk][j]
            if d >= 0:
                g = g + d * L_map[7][tk]
            else:
                g = g + d * U_map[7][tk]
        assert g > 0
        final_gaps.append(g)
    print("M_GE_7_ALL_BALANCED_OK base_checked=7..2399 cert_gaps=" + str(final_gaps))


def mcgarvey_from_half(m, half_d):
    # target_d[u][v] = 1 + 2 * half_d[u][v] for u < v
    votes = [(1, tuple(range(m)))]
    for u in range(m):
        for v in range(u + 1, m):
            q = half_d[u][v]
            if q == 0:
                continue
            rest = [x for x in range(m) if x != u and x != v]
            rev_rest = list(reversed(rest))
            if q > 0:
                votes.append((q, tuple([u, v] + rest)))
                votes.append((q, tuple(rev_rest + [u, v])))
            else:
                w = -q
                votes.append((w, tuple([v, u] + rest)))
                votes.append((w, tuple(rev_rest + [v, u])))
    # Verify exact pairwise margins in S
    D = [[0] * m for _ in range(m)]
    for w, ord_v in votes:
        pos = [0] * m
        for i in range(m):
            pos[ord_v[i]] = i
        for u in range(m):
            for v in range(u + 1, m):
                if pos[u] < pos[v]:
                    D[u][v] = D[u][v] + w
                    D[v][u] = D[v][u] - w
                else:
                    D[u][v] = D[u][v] - w
                    D[v][u] = D[v][u] + w
    for u in range(m):
        for v in range(u + 1, m):
            assert D[u][v] == 1 + 2 * half_d[u][v]
    return votes, D


def build_partition_instance(m, ks, K):
    # Verify sum(ks) == 2*K and all ks[i] >= 1
    s = 0
    for k in ks:
        assert k >= 1
        s = s + k
    assert s == 2 * K
    # Target margins D_S[u][v] = 1 + 2 * half_d[u][v]:
    #   (0,1) = +1 -> half = 0
    #   (1,2) = -4K + 1 -> half = -2K
    #   (0,2) = -1 (since (2,0) = +1) -> half = -1
    #   all other fixed u -> v: +4K + 1 (if u < v: half = +2K; if u > v: D_S(v,u) = -4K-1 -> half = -2K-1)
    W_base = make_qr7_variant(((0, 1), (1, 2), (2, 0)))
    W = [[0] * m for _ in range(m)]
    for u in range(7):
        for v in range(7):
            W[u][v] = W_base[u][v]
    for x in range(7, m):
        for u in range(7):
            W[u][x] = 1
        for y in range(x + 1, m):
            W[x][y] = 1
    half_d = [[0] * m for _ in range(m)]
    for u in range(m):
        for v in range(u + 1, m):
            if (u, v) == (0, 1):
                half_d[u][v] = 0
            elif (u, v) == (1, 2):
                half_d[u][v] = -2 * K
            elif (u, v) == (0, 2):
                half_d[u][v] = -1
            else:
                if W[u][v]:
                    half_d[u][v] = 2 * K
                else:
                    half_d[u][v] = -2 * K - 1
    votes_S, D_S = mcgarvey_from_half(m, half_d)
    weights_T = [2 * k for k in ks]
    return votes_S, D_S, weights_T


def eval_profile_margins(m, D_S, weights_T, ballots_T):
    D = [row[:] for row in D_S]
    for idx in range(len(weights_T)):
        w = weights_T[idx]
        ord_v = ballots_T[idx]
        pos = [0] * m
        for i in range(m):
            pos[ord_v[i]] = i
        for u in range(m):
            for v in range(u + 1, m):
                if pos[u] < pos[v]:
                    D[u][v] = D[u][v] + w
                    D[v][u] = D[v][u] - w
                else:
                    D[u][v] = D[u][v] - w
                    D[v][u] = D[v][u] + w
    W = [[0] * m for _ in range(m)]
    for u in range(m):
        for v in range(u + 1, m):
            assert D[u][v] != 0, "Tie occurred!"
            if D[u][v] > 0:
                W[u][v] = 1
            else:
                W[v][u] = 1
    return W, D


def verify_partition_reduction():
    # YES instance: [3, 1, 1, 2, 2, 1], sum=10, K=5; partition {0, 1, 2} (sum 5) vs {3, 4, 5} (sum 5)
    t7_key = (7, (3, (1,), (2, (1,), (1,))), (4, (2, (1,), (1,)), (2, (1,), (1,))))
    t8_key = (8, (4, (2, (1,), (1,)), (2, (1,), (1,))), (4, (2, (1,), (1,)), (2, (1,), (1,))))
    for m, tkey, exp_c1 in ((7, t7_key, 720), (8, t8_key, 5760)):
        ks = [3, 1, 1, 2, 2, 1]
        K = 5
        votes_S, D_S, wT = build_partition_instance(m, ks, K)
        # Check vote count <= m*(m-1) + 1
        assert len(votes_S) <= m * (m - 1) + 1
        dummies = list(range(7, m))
        bA = tuple([0, 1, 2, 3, 4, 5, 6] + dummies)
        bB = tuple([1, 2, 0, 3, 4, 5, 6] + dummies)
        ballots = [bA, bA, bA, bB, bB, bB]
        W, D = eval_profile_margins(m, D_S, wT, ballots)
        assert W[0][1] == 1 and W[1][2] == 1 and W[2][0] == 1
        hw = win_counts_dp(tkey, m, W)[6]
        assert hw == exp_c1
        assert hw < exp_c1 + 1

    # NO instance: [3, 3, 2], sum=8, K=4; exhaustively test ALL 6^3 = 216 orderings of {a,b,c}
    votes_S, D_S, wT = build_partition_instance(7, [3, 3, 2], 4)
    ords3 = gen_perms([0, 1, 2])
    min_hw = None
    for o0 in ords3:
        for o1 in ords3:
            for o2 in ords3:
                bs = [o0 + (3, 4, 5, 6), o1 + (3, 4, 5, 6), o2 + (3, 4, 5, 6)]
                W, _ = eval_profile_margins(7, D_S, wT, bs)
                hw = win_counts_dp(t7_key, 7, W)[6]
                assert not (W[0][1] and W[1][2] and W[2][0])
                assert hw >= 721
                if min_hw is None or hw < min_hw:
                    min_hw = hw
    assert min_hw == 736
    print("MCGARVEY_PARTITION_OK yes_m=7,8 no_profiles_checked=216 min_no_hw=736")


def main():
    audit_self()

    # m = 3: ((0,1), 2)
    c3 = verify_identical_vote_dominance(
        3, (3, (1,), (2, (1,), (1,))), ((0, 1), 2), True
    )
    # m = 4: ((0,1), (2,3))
    c4 = verify_identical_vote_dominance(
        4, (4, (2, (1,), (1,)), (2, (1,), (1,))), ((0, 1), (2, 3)), True
    )
    # m = 5: (((0,1),2), (3,4))
    c5 = verify_identical_vote_dominance(
        5, (5, (2, (1,), (1,)), (3, (1,), (2, (1,), (1,)))), (((0, 1), 2), (3, 4)), True
    )
    # m = 6 Shape A: (((0,1),2), ((3,4),5))
    c6a = verify_identical_vote_dominance(
        6,
        (6, (3, (1,), (2, (1,), (1,))), (3, (1,), (2, (1,), (1,)))),
        (((0, 1), 2), ((3, 4), 5)),
        False,
    )
    # m = 6 Shape B: (((0,1),(2,3)), (4,5))
    c6b = verify_identical_vote_dominance(
        6,
        (6, (2, (1,), (1,)), (4, (2, (1,), (1,)), (2, (1,), (1,)))),
        (((0, 1), (2, 3)), (4, 5)),
        False,
    )
    print(
        "M_LE_6_DOMINANCE_OK m3=" + str(c3)
        + " m4=" + str(c4)
        + " m5=" + str(c5)
        + " m6A=" + str(c6a)
        + " m6B=" + str(c6b)
    )

    verify_qr7_and_all_m_ge_7()
    verify_partition_reduction()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
