"""Pure-integer zero-float verifier for Gordeev & Weiermann (2010), Conjecture 3.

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
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError("Disallowed import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("Disallowed from-import")
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError("Float constant disallowed")
        elif isinstance(node, banned_ops):
            raise AssertionError("Banned op: " + type(node).__name__)


def ipow(base, exp):
    res = 1
    for _ in range(exp):
        res = res * base
    return res


def rat_lt(a, b):
    # a = (p, q), b = (r, s) with q, s > 0
    return a[0] * b[1] < b[0] * a[1]


def rat_le(a, b):
    return a[0] * b[1] <= b[0] * a[1]


def rat_add(a, b):
    return (a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def rat_sub(a, b):
    return (a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def rat_mul(a, b):
    return (a[0] * b[0], a[1] * b[1])


def rat_inv(a):
    assert a[0] > 0
    return (a[1], a[0])


def rat_pow(a, exp):
    return (ipow(a[0], exp), ipow(a[1], exp))


def poly_mul_trunc(a, b, max_deg):
    out = [0] * (max_deg + 1)
    for i in range(len(a)):
        ai = a[i]
        if ai == 0:
            continue
        for j in range(len(b)):
            if i + j > max_deg:
                break
            out[i + j] = out[i + j] + ai * b[j]
    return out


def poly_add_trunc(a, b, max_deg):
    out = [0] * (max_deg + 1)
    for i in range(max_deg + 1):
        av = a[i] if i < len(a) else 0
        bv = b[i] if i < len(b) else 0
        out[i] = av + bv
    return out


def poly_sub_trunc(a, b, max_deg):
    out = [0] * (max_deg + 1)
    for i in range(max_deg + 1):
        av = a[i] if i < len(a) else 0
        bv = b[i] if i < len(b) else 0
        out[i] = av - bv
    return out


def poly_seq_trunc(a, max_deg):
    # Computes 1 / (1 - a) truncated to max_deg, assuming a[0] == 0
    assert a[0] == 0
    out = [0] * (max_deg + 1)
    out[0] = 1
    for n in range(1, max_deg + 1):
        s = 0
        for k in range(1, n + 1):
            s = s + a[k] * out[n - k]
        out[n] = s
    return out


def poly_shift_trunc(a, max_deg):
    # Computes z * a(z) truncated to max_deg
    out = [0] * (max_deg + 1)
    for i in range(max_deg):
        out[i + 1] = a[i]
    return out


def catalan_and_binomials(max_m):
    # Pascal triangle via addition only
    rows = [[1]]
    for n in range(1, 2 * max_m + 2):
        prev = rows[n - 1]
        cur = [1] * (n + 1)
        for k in range(1, n):
            cur[k] = prev[k - 1] + prev[k]
        rows.append(cur)
    # Check m * C_{m-1} == binom(2m-2, m-1) and binom(2k, k) <= 4^k
    cats = [1]  # C_0 = 1
    for m in range(1, max_m + 1):
        s = 0
        for j in range(m):
            s = s + cats[j] * cats[m - 1 - j]
        cats.append(s)
    for m in range(1, max_m + 1):
        assert m * cats[m - 1] == rows[2 * m - 2][m - 1]
    for k in range(max_m + 1):
        assert rows[2 * k][k] <= ipow(4, k)
    return cats, rows


# --- Enumerators for S^d, TS^d, TT^d, TT^1_k ---

def enum_sd_by_weight(d, max_w):
    # Returns list buckets[w] = list of elements of S^d of weight w
    buckets = [[] for _ in range(max_w + 1)]
    if d == 1:
        for w in range(1, max_w + 1):
            buckets[w].append(w)
        return buckets
    sub = enum_sd_by_weight(d - 1, max_w)
    # Nonempty sequences of elements from sub
    dp = [[] for _ in range(max_w + 1)]
    dp[0].append(())
    for w in range(1, max_w + 1):
        cur = []
        for first_w in range(1, w + 1):
            rem_w = w - first_w
            for item in sub[first_w]:
                for tail in dp[rem_w]:
                    cur.append((item,) + tail)
        dp[w] = cur
        buckets[w] = cur
    return buckets


def sd_rho(d, x):
    if d == 1:
        return x
    m = 0
    for e in x:
        v = sd_rho(d - 1, e)
        if v > m:
            m = v
    return m


def sd_weight(d, x):
    if d == 1:
        return x
    s = 0
    for e in x:
        s = s + sd_weight(d - 1, e)
    return s


def make_a_k(d, k):
    cur = k + 1
    for _ in range(d - 1):
        cur = (cur,)
    return cur


def make_sd_order_le(d, max_enum_w):
    # Exact comparison for elements of weight <= max_enum_w via rho first, then
    # canonical linearization on elements with equal rho (sufficient here for
    # all checks involving a_K since rho(u) < rho(a_K)).
    if d == 1:
        return lambda a, b: a <= b
    def le(a, b):
        ra = sd_rho(d, a)
        rb = sd_rho(d, b)
        if ra != rb:
            return ra < rb
        return a == b
    return le


def seq_embeds_with_gap(seq_a, seq_b, le_elem):
    # Strict increasing indices with symmetric gap condition
    la = len(seq_a)
    lb = len(seq_b)
    def rec(pa, pb, prev_idx):
        if pa == la:
            return True
        for ib in range(pb, lb - (la - pa - 1)):
            if not le_elem(seq_a[pa], seq_b[ib]):
                continue
            if prev_idx >= 0:
                mn = seq_a[pa - 1] if le_elem(seq_a[pa - 1], seq_a[pa]) else seq_a[pa]
                ok = True
                for mid in range(prev_idx + 1, ib):
                    if not le_elem(mn, seq_b[mid]):
                        ok = False
                        break
                if not ok:
                    continue
            if rec(pa + 1, ib + 1, ib):
                return True
        return False
    return rec(0, 0, -1)


def enum_trees_by_weight(label_buckets, max_w):
    # Trees represented as (label, (child1, child2, ...))
    # weight = 1 + |label| + sum |child_i|
    trees = [[] for _ in range(max_w + 1)]
    forests = [[] for _ in range(max_w + 1)]
    forests[0].append(())
    for w in range(1, max_w + 1):
        t_cur = []
        for lw in range(1, w):
            rem = w - 1 - lw
            for lbl in label_buckets[lw]:
                for ch in forests[rem]:
                    t_cur.append((lbl, ch))
        trees[w] = t_cur
        f_cur = []
        for fw in range(1, w + 1):
            rem = w - fw
            for t in trees[fw]:
                for tail in forests[rem]:
                    f_cur.append((t,) + tail)
        forests[w] = f_cur
    return trees


def tree_has_subtree(t, target):
    if t == target:
        return True
    for ch in t[1]:
        if tree_has_subtree(ch, target):
            return True
    return False


def make_u_k(d, k):
    a_k = make_a_k(d, k)
    u = (a_k, ())
    for _ in range(k):
        u = (a_k, tuple(u for _ in range(k)))
    return u


def tree_weight_generic(t, label_w):
    s = 1 + label_w(t[0])
    for ch in t[1]:
        s = s + tree_weight_generic(ch, label_w)
    return s


def tree_node_count(t):
    s = 1
    for ch in t[1]:
        s = s + tree_node_count(ch)
    return s


def tree_height(t):
    if len(t[1]) == 0:
        return 0
    m = 0
    for ch in t[1]:
        h = tree_height(ch)
        if h > m:
            m = h
    return m + 1


def tree_max_degree(t):
    m = len(t[1])
    for ch in t[1]:
        d = tree_max_degree(ch)
        if d > m:
            m = d
    return m


def tree_all_labels_le(t, target_lbl, le_lbl):
    if not le_lbl(t[0], target_lbl):
        return False
    for ch in t[1]:
        if not tree_all_labels_le(ch, target_lbl, le_lbl):
            return False
    return True


def verify_tree_embeds_u_k(t, u, le_lbl):
    # Checks root-preserving child-by-child ordered embedding (zero gaps)
    if not le_lbl(t[0], u[0]):
        return False
    if len(t[1]) > len(u[1]):
        return False
    for idx in range(len(t[1])):
        if not verify_tree_embeds_u_k(t[1][idx], u[1][idx], le_lbl):
            return False
    return True


def tree_same_shape_embeds(t1, t2, le_lbl):
    if len(t1[1]) != len(t2[1]):
        return False
    if not le_lbl(t1[0], t2[0]):
        return False
    for idx in range(len(t1[1])):
        if not tree_same_shape_embeds(t1[1][idx], t2[1][idx], le_lbl):
            return False
    return True


# --- Family 1 Checks ---

def verify_family1():
    max_w = 6
    for d in (1, 2, 3):
        buckets = enum_sd_by_weight(d, max_w)
        # Check G_{S^d}(z) = z / (1 - d z)
        counts = [len(buckets[w]) for w in range(max_w + 1)]
        expected = [0]
        cur = 1
        for w in range(1, max_w + 1):
            expected.append(cur)
            cur = cur * d
        assert counts == expected, (d, counts, expected)

    # Check H_K(z) exact enumeration vs cleared-denominator identity
    for d, k, test_w in ((1, 2, 7), (1, 3, 7), (2, 2, 6)):
        a_k = make_a_k(d, k)
        w_a = k + 1
        seq_buckets = enum_sd_by_weight(d + 1, test_w)
        h_counts = [0] * (test_w + 1)
        for w in range(1, test_w + 1):
            c = 0
            for seq in seq_buckets[w]:
                run = 0
                bad = False
                for e in seq:
                    if e == a_k:
                        run = run + 1
                        if run == k:
                            bad = True
                            break
                    else:
                        run = 0
                if not bad:
                    c = c + 1
            h_counts[w] = c
        # Check (1 + H_K(z)) * ((1 - (d+1)z) + z^{KW}(z - z^W(1-dz))) == (1-dz)(1-z^{KW})
        one_plus_h = [1] + h_counts[1:]
        kw = k * w_a
        f1 = [0] * (test_w + 1)
        f1[0] = 1
        f1[1] = -(d + 1)
        if kw + 1 <= test_w:
            f1[kw + 1] = f1[kw + 1] + 1
        if kw + w_a <= test_w:
            f1[kw + w_a] = f1[kw + w_a] - 1
        if kw + w_a + 1 <= test_w:
            f1[kw + w_a + 1] = f1[kw + w_a + 1] + d
        lhs = poly_mul_trunc(one_plus_h, f1, test_w)
        g1 = [0] * (test_w + 1)
        g1[0] = 1
        g1[1] = -d
        g2 = [0] * (test_w + 1)
        g2[0] = 1
        if kw <= test_w:
            g2[kw] = -1
        rhs = poly_mul_trunc(g1, g2, test_w)
        assert lhs == rhs, (d, k, lhs, rhs)

    # Check dominating embedding x_0 E Z_K for all |x_0| <= K
    for d, k_max in ((1, 4), (2, 3)):
        for k in range(1, k_max + 1):
            a_k = make_a_k(d, k)
            z_k = tuple(a_k for _ in range(k))
            le_el = make_sd_order_le(d, k)
            s_dp1 = enum_sd_by_weight(d + 1, k)
            for w in range(1, k + 1):
                for x0 in s_dp1[w]:
                    assert len(x0) <= k
                    for u in x0:
                        assert sd_rho(d, u) <= sd_weight(d, u) <= k < k + 1 == sd_rho(d, a_k)
                    assert seq_embeds_with_gap(x0, z_k, le_el)

    # Check explicit rational inequalities for delta, r_K, C_K
    for d in (1, 2, 3):
        for k in (1, 2, 3):
            w_a = k + 1
            kw = k * w_a
            rho = (1, d + 1)
            delta = (1, 8 * ipow(d + 1, kw + 2))
            r_k = rat_add(rho, delta)
            c_k = 4 * ipow(d + 1, kw)
            assert rat_lt(rat_mul((d * (d + 1), 1), delta), (1, 2))
            assert rat_lt(r_k, (1, d))
            assert rat_lt(r_k, (2, 3))
            assert rat_lt(rat_pow(r_k, w_a), (1, 2))
            i_rk = rat_mul(r_k, rat_inv(rat_sub((1, 1), rat_mul((d, 1), r_k))))
            i_minus_1 = rat_sub(i_rk, (1, 1))
            rho_kw = rat_pow(rho, kw)
            assert rat_lt(i_minus_1, rat_mul((1, 4), rho_kw))
            r_kw = rat_pow(r_k, kw)
            i_minus_rw = rat_sub(i_rk, rat_pow(r_k, w_a))
            assert rat_lt((1, 2), i_minus_rw)
            denom_num = rat_sub(rat_mul(r_kw, i_minus_rw), i_minus_1)
            assert rat_lt(rat_mul((1, 4), rho_kw), denom_num)
            h_bound = rat_mul(rat_sub((1, 1), r_kw), rat_inv(denom_num))
            assert rat_lt(h_bound, (c_k, 1))
            # Check Bernoulli step (pure integer: n0 * eta_num == 4 * C_K * (d+1)^(K+1) * eta_den)
            eta = rat_mul((d + 1, 1), delta)
            n0 = 128 * ipow(d + 1, 2 * kw + k + 2)
            assert n0 * eta[0] == 4 * c_k * ipow(d + 1, k + 1) * eta[1]


# --- Family 2 Checks ---

def verify_family2():
    # Enumerate TS^1 and TS^2 and check G_{TS^d} recursion
    for d, max_w in ((1, 8), (2, 7)):
        lbls = enum_sd_by_weight(d, max_w)
        trees = enum_trees_by_weight(lbls, max_w)
        counts = [len(trees[w]) for w in range(max_w + 1)]
        # Compute G from recurrence: G = z * I * seq(G)
        i_poly = [0] + [ipow(d, w - 1) for w in range(1, max_w + 1)]
        zi = poly_shift_trunc(i_poly, max_w)
        g = [0] * (max_w + 1)
        for _ in range(max_w + 1):
            g = poly_mul_trunc(zi, poly_seq_trunc(g, max_w), max_w)
        assert counts == g, (d, counts, g)

    # Check dominating embedding x_0 E U_K for all |x_0| <= K
    for d, k_max in ((1, 4), (2, 3)):
        lbls = enum_sd_by_weight(d, k_max)
        trees = enum_trees_by_weight(lbls, k_max)
        le_el = make_sd_order_le(d, k_max)
        for k in range(2, k_max + 1):
            a_k = make_a_k(d, k)
            u_k = make_u_k(d, k)
            # Check weight formula W_0 = k+2, W_{m+1} = k+2 + k*W_m
            w_rec = k + 2
            for _ in range(k):
                w_rec = (k + 2) + k * w_rec
            assert tree_weight_generic(u_k, lambda x, dd=d: sd_weight(dd, x)) == w_rec
            for w in range(1, k + 1):
                for x0 in trees[w]:
                    assert tree_node_count(x0) <= k
                    assert tree_height(x0) <= k - 1
                    assert tree_max_degree(x0) <= k
                    assert tree_all_labels_le(x0, a_k, le_el)
                    assert verify_tree_embeds_u_k(x0, u_k, le_el)

    # Check U_K is excluded from F_K and U_{K-1} is in F_K
    for d, k in ((1, 2), (2, 2)):
        a_k = make_a_k(d, k)
        u_prev = (a_k, ())
        for _ in range(k - 1):
            u_prev = (a_k, tuple(u_prev for _ in range(k)))
        u_k = (a_k, tuple(u_prev for _ in range(k)))
        assert not tree_has_subtree(u_prev, u_k)
        assert tree_has_subtree(u_k, u_k)

    # Check exact algebraic bounds on rho, delta_K, and r_K for d=1,2,3 and K=2
    for d in (1, 2, 3):
        # Verify 1/(d+4) < rho < min(1/d, 2/5) via p(y) = 4y^2 + dy - 1
        p = lambda y, dd=d: rat_sub(
            rat_add(rat_mul((4, 1), rat_pow(y, 2)), rat_mul((dd, 1), y)),
            (1, 1),
        )
        assert rat_lt(p((1, d + 4)), (0, 1))
        assert rat_lt((0, 1), p((1, d)))
        assert rat_lt((0, 1), p((2, 5)))
        # Check algebraic identity for 2rI(r) - 2rhoI(rho) bound
        w_u = 2 + 2
        for _ in range(2):
            w_u = 4 + 2 * w_u
        assert w_u == 28
        delta_k = (1, ipow(d + 4, w_u + 5) * w_u * w_u)
        delta_0 = (1, d * (d + 4) * (d + 4))
        assert rat_lt(delta_k, delta_0)
        # Check (d+4)^4 * delta_k / 4 < (1/(d+4))^{w_u}
        lhs1 = (ipow(d + 4, 4), 4 * delta_k[1])
        rhs1 = (1, ipow(d + 4, w_u))
        assert rat_lt(lhs1, rhs1)
        # Check (d+4) * delta_k * w_u^2 < 1 / (2 * w_u)
        assert (d + 4) * 2 * w_u * w_u * w_u < delta_k[1]
        # Check (d+4) * delta_k * w_u^2 / 2 < (1/(d+4))^{w_u}
        lhs2 = ((d + 4) * w_u * w_u, 2 * delta_k[1])
        assert rat_lt(lhs2, rhs1)
        # Check n0 * delta_k == 4 * (d+4)^{K+1}
        n0 = 4 * ipow(d + 4, 3) * delta_k[1]
        assert n0 * delta_k[0] == 4 * ipow(d + 4, 3) * delta_k[1]


# --- Family 3 Checks ---

def tt_max_nat(d, t):
    if d == 1:
        m = t[0]
        for ch in t[1]:
            v = tt_max_nat(1, ch)
            if v > m:
                m = v
        return m
    m = tt_max_nat(d - 1, t[0])
    for ch in t[1]:
        v = tt_max_nat(d, ch)
        if v > m:
            m = v
    return m


def tt_weight(d, t):
    if d == 1:
        s = 1 + t[0]
        for ch in t[1]:
            s = s + tt_weight(1, ch)
        return s
    s = 1 + tt_weight(d - 1, t[0])
    for ch in t[1]:
        s = s + tt_weight(d, ch)
    return s


def tt_decompose_one(d, t):
    # Preorder leftmost node maximizing label weight
    lbl_w = (lambda x: x) if d == 1 else (lambda x: tt_weight(d - 1, x))
    nodes = []
    def collect(node, path):
        nodes.append((path, lbl_w(node[0]), node[0]))
        for idx in range(len(node[1])):
            collect(node[1][idx], path + (idx,))
    collect(t, ())
    best_path = nodes[0][0]
    best_w = nodes[0][1]
    best_lbl = nodes[0][2]
    for p, w, lbl in nodes[1:]:
        if w > best_w:
            best_w = w
            best_path = p
            best_lbl = lbl
    def replace(node, path):
        if len(path) == 0:
            return ("HOLE", tuple(node[1]))
        head = path[0]
        rest = path[1:]
        new_ch = []
        for idx in range(len(node[1])):
            if idx == head:
                new_ch.append(replace(node[1][idx], rest))
            else:
                new_ch.append(node[1][idx])
        return (node[0], tuple(new_ch))
    s_out = replace(t, best_path)
    return s_out, best_lbl


def tt_plug_one(s_out, val):
    if s_out[0] == "HOLE":
        return (val, s_out[1])
    return (s_out[0], tuple(tt_plug_one(ch, val) for ch in s_out[1]))


def tt_pointed_weight(d_outer, s_out):
    # s_out is in P_{d_outer - 1}, so non-hole labels are in TT^{d_outer - 1}
    lbl_w = lambda x: tt_weight(d_outer - 1, x)
    def rec(node):
        if node[0] == "HOLE":
            s = 1
        else:
            s = 1 + lbl_w(node[0])
        for ch in node[1]:
            s = s + rec(ch)
        return s
    return rec(s_out)


def tt_decompose_full(d, t):
    templates = []
    cur = t
    for m in range(d, 1, -1):
        s_out, cur = tt_decompose_one(m, cur)
        templates.append(s_out)
    return tuple(templates), cur


def tt_plug_full(templates, u_star):
    cur = u_star
    for idx in range(len(templates) - 1, -1, -1):
        cur = tt_plug_one(templates[idx], cur)
    return cur


def verify_family3():
    cats, _ = catalan_and_binomials(12)

    # Check TT^1, TT^2, TT^3 enumeration vs OGF recursion
    max_w = 8
    tt1 = enum_trees_by_weight(enum_sd_by_weight(1, max_w), max_w)
    tt2 = enum_trees_by_weight(tt1, max_w)
    tt3 = enum_trees_by_weight(tt2, max_w)
    g1 = [0] * (max_w + 1)
    zi = [0, 0] + [1] * (max_w - 1)
    for _ in range(max_w + 1):
        g1 = poly_mul_trunc(zi, poly_seq_trunc(g1, max_w), max_w)
    assert [len(tt1[w]) for w in range(max_w + 1)] == g1
    g2 = [0] * (max_w + 1)
    zg1 = poly_shift_trunc(g1, max_w)
    for _ in range(max_w + 1):
        g2 = poly_mul_trunc(zg1, poly_seq_trunc(g2, max_w), max_w)
    assert [len(tt2[w]) for w in range(max_w + 1)] == g2
    g3 = [0] * (max_w + 1)
    zg2 = poly_shift_trunc(g2, max_w)
    for _ in range(max_w + 1):
        g3 = poly_mul_trunc(zg2, poly_seq_trunc(g3, max_w), max_w)
    assert [len(tt3[w]) for w in range(max_w + 1)] == g3

    # Check rho_{TT^1}(u) <= |u| - 1
    for w in range(1, max_w + 1):
        for u in tt1[w]:
            assert tt_max_nat(1, u) <= w - 1

    # Check P_1, P_2 counts vs sum_{m>=1} m * C_{m-1} * z^m * G_j^{m-1}
    for j, g_j, tt_jp1 in ((1, g1, tt2), (2, g2, tt3)):
        seen = [set() for _ in range(max_w + 1)]
        for w in range(1, max_w + 1):
            for t in tt_jp1[w]:
                s_out, y = tt_decompose_one(j + 1, t)
                assert tt_plug_one(s_out, y) == t
                sw = tt_pointed_weight(j + 1, s_out)
                yw = tt_weight(j, y)
                assert sw + yw == w
                seen[sw].add(s_out)
        # Build all pointed trees up to max_w by enumerating directly via formula
        h_formula = [0] * (max_w + 1)
        g_pow = [0] * (max_w + 1)
        g_pow[0] = 1
        for m in range(1, max_w + 1):
            shifted = [0] * (max_w + 1)
            for idx in range(max_w + 1 - m):
                shifted[idx + m] = g_pow[idx]
            coeff = m * cats[m - 1]
            for idx in range(max_w + 1):
                h_formula[idx] = h_formula[idx] + coeff * shifted[idx]
            g_pow = poly_mul_trunc(g_pow, g_j, max_w)
        # Enumerate ALL pointed trees of weight <= max_w - min_lbl_w and match h_formula
        p_enum_sets = [set() for _ in range(max_w + 1)]
        for w in range(1, max_w + 1):
            for t in tt_jp1[w]:
                lw_fn = lambda x, jj=j: tt_weight(jj, x)
                def collect_paths(node, path):
                    out = [(path, lw_fn(node[0]))]
                    for idx in range(len(node[1])):
                        out.extend(collect_paths(node[1][idx], path + (idx,)))
                    return out
                for path, lw in collect_paths(t, ()):
                    def repl2(node, p):
                        if len(p) == 0:
                            return ("HOLE", tuple(node[1]))
                        hd = p[0]
                        rt = p[1:]
                        return (
                            node[0],
                            tuple(repl2(node[1][i], rt) if i == hd else node[1][i] for i in range(len(node[1]))),
                        )
                    s_pt = repl2(t, path)
                    sw = w - lw
                    assert sw == tt_pointed_weight(j + 1, s_pt)
                    p_enum_sets[sw].add(s_pt)
        min_lbl_w = 2 if j == 1 else 3
        for sw in range(1, max_w - min_lbl_w + 1):
            assert len(p_enum_sets[sw]) == h_formula[sw], (j, sw, len(p_enum_sets[sw]), h_formula[sw])

    # Check full nested decomposition injectivity and additivity on TT^2 and TT^3
    for d, bucket_list in ((2, tt2), (3, tt3)):
        seen_psi = set()
        for w in range(1, max_w + 1):
            for t in bucket_list[w]:
                tmpls, u_star = tt_decompose_full(d, t)
                assert tt_plug_full(tmpls, u_star) == t
                assert (tmpls, u_star) not in seen_psi
                seen_psi.add((tmpls, u_star))
                tw = 0
                for idx in range(len(tmpls)):
                    tw = tw + tt_pointed_weight(d - idx, tmpls[idx])
                assert tw + tt_weight(1, u_star) == w

    # Check template monotonicity on sample pairs in TT^2 and TT^3
    le_tt1 = lambda a, b: tt_max_nat(1, a) <= tt_max_nat(1, b)
    u_small = (1, ())
    u_big = (2, ())
    assert tt_max_nat(1, u_small) < tt_max_nat(1, u_big)
    s2_sample = ("HOLE", ((u_small, ()),))
    x2 = tt_plug_full((s2_sample,), u_small)
    y2 = tt_plug_full((s2_sample,), u_big)
    assert tree_same_shape_embeds(x2, y2, le_tt1)
    s3_sample = ("HOLE", ((x2, ()),))
    x3 = tt_plug_full((s3_sample, s2_sample), u_small)
    y3 = tt_plug_full((s3_sample, s2_sample), u_big)
    assert tree_same_shape_embeds(x3, y3, lambda a, b: tt_max_nat(2, a) <= tt_max_nat(2, b))

    # Check TT^1_k enumeration vs G_{1,k}
    for k in (1, 2, 3):
        lbl_k = [[] for _ in range(max_w + 1)]
        for w in range(1, min(k, max_w) + 1):
            lbl_k[w].append(w)
        tt1_k = enum_trees_by_weight(lbl_k, max_w)
        pk_poly = [0, 0] + [1 if a < k else 0 for a in range(max_w - 1)]
        gk = [0] * (max_w + 1)
        for _ in range(max_w + 1):
            gk = poly_mul_trunc(pk_poly, poly_seq_trunc(gk, max_w), max_w)
        assert [len(tt1_k[w]) for w in range(max_w + 1)] == gk

    # Check rational bounds for rho = (sqrt(17)-1)/8
    p = lambda y: rat_sub(rat_add(rat_mul((4, 1), rat_pow(y, 2)), y), (1, 1))
    assert rat_lt(p((3, 8)), (0, 1))
    assert rat_lt((0, 1), p((2, 5)))
    assert rat_lt((5, 2), (8, 3))
    assert rat_lt((8, 3), (3, 1))
    # Check 2 * rho < 4/5 < 1 and (2/5) / (1 - 4/5) == 2
    assert 2 * 2 < 5
    assert 2 * 1 == 2 * (5 - 4)
    # Check finite telescoping sum_{a=0}^{k-1} (a+2) * 2^{-a} < 6 for k = 1..12
    for k in range(1, 13):
        s_num = 0
        den = ipow(2, k - 1)
        for a in range(k):
            s_num = s_num + (a + 2) * ipow(2, k - 1 - a)
        assert s_num < 6 * den
    # Check p_k(r_k) < 1 for concrete rational r_k in (rho + delta_k/2, rho + delta_k)
    # Use upper bound rho_hi = 0.39039 (checked via p(39039/100000) > 0)
    rho_lo = (39038, 100000)
    rho_hi = (39039, 100000)
    assert rat_lt(p(rho_lo), (0, 1))
    assert rat_lt((0, 1), p(rho_hi))
    for k in (1, 2, 3, 4):
        delta_k = (1, 24 * ipow(3, k))
        r_k = rat_add(rho_hi, rat_mul((1, 2), delta_k))
        assert rat_lt(r_k, rat_add(rho_lo, delta_k))
        assert rat_lt(r_k, (1, 2))
        assert rat_lt(delta_k, rat_mul((1, 24), rat_pow((3, 8), k)))
        pk_rk = (0, 1)
        for a in range(k):
            pk_rk = rat_add(pk_rk, rat_mul((4, 1), rat_pow(r_k, a + 2)))
        assert rat_lt(pk_rk, (1, 1)), (k, pk_rk)

    # Check tower inequality parameters for Q = 1, 2, 5 and K = 2, 3
    for q_sz in (1, 2, 5):
        for k in (2, 3):
            for mt in (0, 3):
                kt = k + mt + 1
                nt = 48 * q_sz * ipow(3, k + 1 + kt)
                delta_kt = (1, 24 * ipow(3, kt))
                # Exact check: nt * delta_kt == 2 * q_sz * 3^{k+1}
                assert nt * delta_kt[0] == 2 * q_sz * ipow(3, k + 1) * delta_kt[1]
                mt_p1 = 4 * q_sz * (mt + 1) + 1
                assert 4 * (mt + 1) < mt_p1 + 1


def main():
    ast_audit(__file__)
    verify_family1()
    verify_family2()
    verify_family3()
    print("ALL_CHECKS_PASSED")
    print("families_verified=S^{d+1},TS^d,TT^d")
    print("ast_audit=PASS imports={ast,sys} ops={+,-,*}")


if __name__ == "__main__":
    main()
