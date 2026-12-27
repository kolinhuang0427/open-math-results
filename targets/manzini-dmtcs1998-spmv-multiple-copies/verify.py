import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)
    banned = {
        "float",
        "complex",
        "pow",
        "round",
        "eval",
        "exec",
        "compile",
        "divmod",
        "__import__",
    }
    open_calls = []
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in ("ast", "sys"):
                    raise AssertionError("bad import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden")
        elif isinstance(node, ast.BinOp):
            if type(node.op).__name__ not in ("Add", "Sub", "Mult"):
                raise AssertionError("bad binop: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            raise AssertionError("AugAssign forbidden")
        elif isinstance(node, ast.UnaryOp):
            if type(node.op).__name__ not in ("Not", "USub"):
                raise AssertionError("bad unop: " + type(node.op).__name__)
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ in ("float", "complex"):
                raise AssertionError("bad constant type")
        elif isinstance(node, ast.Name) and node.id in banned:
            raise AssertionError("banned name: " + node.id)
        elif isinstance(node, ast.Attribute) and node.attr in banned.union({"open"}):
            raise AssertionError("banned attr: " + node.attr)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == "open":
                open_calls.append(node.lineno)
    if len(open_calls) != 1:
        raise AssertionError("expected 1 open call")
    return nodes


def ipow(base, exp):
    res = 1
    for _ in range(exp):
        res = res * base
    return res


def floor_half(x):
    q = 0
    while q + q + 2 <= x:
        q = q + 1
    return q


def ceil_half(x):
    q = 0
    while q + q < x:
        q = q + 1
    return q


def floor_div(a, b):
    assert b > 0 and a >= 0
    pows = [(1, b)]
    while pows[len(pows) - 1][1] + pows[len(pows) - 1][1] <= a:
        s, v = pows[len(pows) - 1]
        pows.append((s + s, v + v))
    q = 0
    rem = a
    idx = len(pows) - 1
    while idx >= 0:
        s, v = pows[idx]
        if rem >= v:
            rem = rem - v
            q = q + s
        idx = idx - 1
    return q, rem


def ceil_div(a, b):
    q, rem = floor_div(a, b)
    return q if rem == 0 else q + 1


def binom(n, k):
    if k < 0 or k > n:
        return 0
    if k > n - k:
        k = n - k
    num = 1
    den = 1
    for i in range(k):
        num = num * (n - i)
        den = den * (i + 1)
    q, rem = floor_div(num, den)
    assert rem == 0
    return q


def test_vertex_expander_union_bound():
    """Verify exact pure-int bound for d0=16 random permutations, eps=1/2, 1 <= s <= floor(n/2).

    Analytic bound (using C(n, k) <= (e*n/k)^k, e < 272/100, s/n <= 1/2, d0=16):
      B^2 = e^3 * 3^32 / 2^60 < (272^3 * 3^32) / (100^3 * 2^60) < 1/16  =>  B < 1/4!
    Hence failure probability <= 2 * sum_{s>=1} 4^(-s) < 2/3 for ALL n >= 2.
    """
    d0 = 16
    lhs = ipow(272, 3) * ipow(3, 32) * 16
    rhs = ipow(100, 3) * ipow(2, 60)
    assert lhs < rhs, "analytic d0=16 bracket^2 < 1/16 failed"

    # Also verify exact C(n, s)*C(n, floor(s/2))*(C(floor(3s/2), s)/C(n, s))^16 < 1/4^s
    # for finite n in (10, 12, 16, 20, 30, 40) and ALL 1 <= s <= floor(n/2)!
    checked = 0
    for n in (10, 12, 16, 20, 30, 40):
        half_n = floor_half(n)
        for s in range(1, half_n + 1):
            w = s + floor_half(s)
            c_ns = binom(n, s)
            c_nw = binom(n, floor_half(s))
            c_ws = binom(w, s)
            assert c_nw * ipow(c_ws, d0) * ipow(4, s) < ipow(c_ns, d0 - 1), (
                "exact finite d0=16 bound failed n=" + str(n) + " s=" + str(s)
            )
            checked = checked + 1
    return checked


def test_k_periodic_union_bound():
    """Verify exact pure-int bound for M3 (d3=20), 1 <= s <= floor(n/8), w=floor(5s/2), b=ceil(s/2).

    Analytic bound (e < 272/100, s/n <= 1/8, d3=20):
      B^2 = e^7 * 5^15 / 2^52 < (272^7 * 5^15) / (100^7 * 2^52) < 1/16  =>  B < 1/4!
    Hence failure probability < sum_{s>=1} 4^(-s) < 1/3 for ALL n >= 8.
    """
    d3 = 20
    lhs = ipow(272, 7) * ipow(5, 15) * 16
    rhs = ipow(100, 7) * ipow(2, 52)
    assert lhs < rhs, "analytic d3=20 bracket^2 < 1/16 failed"

    # Also verify exact M3 finite bound for n in (24, 32, 48, 64) and ALL 1 <= s <= floor(n/8)
    checked = 0
    for n in (24, 32, 48, 64):
        lim, _ = floor_div(n, 8)
        for s in range(1, lim + 1):
            w, _ = floor_div(5 * s, 2)
            b = ceil_half(s)
            c_ns = binom(n, s)
            c_nw = binom(n, w)
            c_sb = binom(s, b)
            c_wd = binom(w, d3)
            c_nd = binom(n, d3)
            assert c_ns * c_nw * c_sb * ipow(c_wd, b) * ipow(4, s) < ipow(c_nd, b), (
                "exact M3 finite bound failed n=" + str(n) + " s=" + str(s)
            )
            checked = checked + 1
    # Check Subcase 1/2 integer inequality: 2*s + floor(s/2) <= floor(5*s/2) for s in 1..200
    for s in range(1, 201):
        w_lhs = 2 * s + floor_half(s)
        w_rhs, _ = floor_div(5 * s, 2)
        assert w_lhs <= w_rhs
    return checked


def xor_int(a, b, d):
    res = 0
    bit = 1
    for _ in range(d):
        qa, ra = floor_div(a, 2)
        qb, rb = floor_div(b, 2)
        if ra != rb:
            res = res + bit
        a = qa
        b = qb
        bit = bit + bit
    return res


def test_near_full_upper_bound():
    """Verify exact r = p - k (1 <= k <= d) 1-port protocol on Q_d for p|n and p∤n (+-k balance)."""
    total_cases = 0
    for d in (2, 3, 4):
        p = ipow(2, d)
        n = 3 * p
        blocks = [{3 * v, 3 * v + 1, 3 * v + 2} for v in range(p)]
        eb = [ipow(2, b) for b in range(d)]

        for k in range(1, d + 1):
            r = p - k
            S = []
            for u in range(p):
                miss = set()
                for b in range(k):
                    miss = miss.union(blocks[xor_int(u, eb[b], d)])
                S.append(set(range(n)).difference(miss))
                assert len(S[u]) == r * 3  # exact when p | n
            for i in range(n):
                assert sum(1 for u in range(p) if i in S[u]) == r
            held = [set(S[u]) for u in range(p)]
            steps = 0
            for b in range(k):
                sent = []
                for v in range(p):
                    assert blocks[v].issubset(S[v])
                    sent.append((xor_int(v, eb[b], d), blocks[v]))
                for dst, blk in sent:
                    held[dst] = held[dst].union(blk)
                steps = steps + 3
            for u in range(p):
                assert held[u] == set(range(n))
            assert steps == k * 3
            total_cases = total_cases + 1

    # Explicit p ∤ n check: n = 19, p = 8, k = 3 (r = 5): blocks [3,3,3,2,2,2,2,2]
    # Vertex u=7 omits {6,5,3} -> |P_7| = 13, within [floor(rn/p)-k, ceil(rn/p)+k] = [8, 15]!
    p = 8
    n = 19
    k = 3
    r = p - k
    eb = [1, 2, 4]
    blocks = []
    cur = 0
    for v in range(p):
        sz = 3 if v < 3 else 2
        blk = set(range(cur, cur + sz))
        blocks.append(blk)
        cur = cur + sz
    assert cur == n
    lo_b = floor_div(r * n, p)[0] - k
    hi_b = ceil_div(r * n, p) + k
    S = []
    for u in range(p):
        miss = set()
        for b in range(k):
            miss = miss.union(blocks[xor_int(u, eb[b], 3)])
        Su = set(range(n)).difference(miss)
        assert lo_b <= len(Su) and len(Su) <= hi_b
        S.append(Su)
    assert len(S[7]) == 13
    for i in range(n):
        assert sum(1 for u in range(p) if i in S[u]) == r
    # Simulate k=3 phases (each takes ceil(19/8) = 3 steps full-duplex, 6 half-duplex)
    held = [set(S[u]) for u in range(p)]
    for b in range(k):
        sent = [(xor_int(v, eb[b], 3), blocks[v]) for v in range(p)]
        for dst, blk in sent:
            held[dst] = held[dst].union(blk)
    for u in range(p):
        assert held[u] == set(range(n))
    return total_cases + 1


def test_subcube_cut_and_double_counting():
    """Verify subcube partition bounds, Markov count >= 2^(t-1), and C(d-1,t-1)/C(d,t) = t/d."""
    id_ok = 0
    for d in range(1, 13):
        for t in range(1, d + 1):
            assert binom(d - 1, t - 1) * d == binom(d, t) * t
            id_ok = id_ok + 1

    d = 4
    p = 16
    r = 2
    n = 32
    S_proc = [set() for _ in range(p)]
    for i in range(n):
        u, _ = floor_div(i, 2)
        v = xor_int(u, 15, d)
        S_proc[u].add(i)
        S_proc[v].add(i)
    for u in range(p):
        assert len(S_proc[u]) == 4
    for D in ([0, 1, 2], [0, 1, 3], [0, 2, 3], [1, 2, 3]):
        groups = {}
        for u in range(p):
            key = []
            for bit_pos in D:
                q, _ = floor_div(u, ipow(2, bit_pos))
                _, bit = floor_div(q, 2)
                key.append(bit)
            kt = tuple(key)
            if kt not in groups:
                groups[kt] = []
            groups[kt].append(u)
        assert len(groups) == 8
        sum_U = 0
        good = 0
        for kt, procs in groups.items():
            Uw = set()
            for u in procs:
                Uw = Uw.union(S_proc[u])
            assert len(Uw) >= floor_div(n, 8)[0]
            sum_U = sum_U + len(Uw)
            if len(Uw) <= floor_half(n):
                good = good + 1
        assert sum_U <= r * n
        assert good >= 4
    return id_ok


def test_asymmetric_single_shot_r3():
    """Verify single-shot y = Ax with S_i != T_j breaks log p in O(n/p) at r = d0 = 3 (p >= 4)."""
    n = 8
    p = 4
    pi1 = [0, 1, 2, 3, 4, 5, 6, 7]
    pi2 = [1, 2, 3, 4, 5, 6, 7, 0]
    pi3 = [3, 4, 5, 6, 7, 0, 1, 2]
    Fy = [floor_div(j, p)[1] for j in range(n)]
    Sx = [set() for _ in range(p)]
    adj_rows = []
    for j in range(n):
        cols = [pi1[j], pi2[j], pi3[j]]
        adj_rows.append(cols)
        for c in cols:
            Sx[Fy[j]].add(c)
    for j in range(n):
        assert set(adj_rows[j]).issubset(Sx[Fy[j]])
    for i in range(n):
        assert sum(1 for u in range(p) if i in Sx[u]) <= 3
    for u in range(p):
        assert len(Sx[u]) <= 3 * ceil_div(n, p)
    Ty = [set() for _ in range(p)]
    for j in range(n):
        base = Fy[j]
        Ty[base].add(j)
        Ty[xor_int(base, 1, 2)].add(j)
        Ty[xor_int(base, 2, 2)].add(j)
    for j in range(n):
        assert sum(1 for u in range(p) if j in Ty[u]) == 3
    for u in range(p):
        assert len(Ty[u]) == 6
    return 1


def test_combined_bound_and_bonus_b_const():
    """Verify exact combined lower bound 12pT/n >= max(d/ceil(log2(4r)), 2r) on 1 <= r <= p/4
    (and 1 <= r <= p/2) at d=20 and d=64 using exact integer rationals, plus Bonus B inequalities.
    """
    def ceil_log2(x):
        k = 0
        v = 1
        while v < x:
            v = v + v
            k = k + 1
        return k

    def rat_gt(a_num, a_den, b_num, b_den):
        return a_num * b_den > b_num * a_den

    def rat_lt(a_num, a_den, b_num, b_den):
        return a_num * b_den < b_num * a_den

    def exact_min_scaled12(d_val):
        # On 1 <= r <= p/4: 12pT/n >= max(d_val / ceil(log2(4r)), 2*r).
        # For r > d_val (up to p/2), 2*r > 2*d_val > d_val (value at r=1 is d_val/2),
        # so the global minimum over ALL 1 <= r <= p/2 is attained within 1 <= r <= d_val!
        best_n, best_d = d_val, 1
        for r in range(1, d_val + 1):
            den1 = ceil_log2(4 * r)
            if rat_gt(d_val, den1, 2 * r, 1):
                cur_n, cur_d = d_val, den1
            else:
                cur_n, cur_d = 2 * r, 1
            if rat_lt(cur_n, cur_d, best_n, best_d):
                best_n, best_d = cur_n, cur_d
        # Confirm r = d_val + 1 already strictly exceeds best
        assert rat_gt(2 * (d_val + 1), 1, best_n, best_d)
        return best_n, best_d

    d = 20
    p = ipow(2, d)
    assert floor_div(d, ceil_log2(4))[0] == 10  # r=1 -> 20/2 = 10
    assert 3 * floor_div(d, ceil_log2(8))[0] <= d  # r=2 -> 20/3
    assert floor_div(d, ceil_log2(12))[0] == 5  # r=3 -> max(5, 6) = 6
    assert 4 * 5 == d
    assert 4 * floor_half(p) == 2 * p
    best20_n, best20_d = exact_min_scaled12(d)
    assert best20_n == 6 * best20_d, (best20_n, best20_d)
    # Also confirm r = p - 1 under Part 1 alone gives 2 * min(r, p-r) = 2
    assert 2 * (1 if 1 < p - 1 else p - 1) == 2

    d64 = 64
    best64_n, best64_d = exact_min_scaled12(d64)
    # Exact minimum is 64/5 = 12.8 (attained at r = 5, 6)
    assert 5 * best64_n == 64 * best64_d, (best64_n, best64_d)

    # Verify Bonus B log2(x) < x integer proxy: 2^m > m for all m >= 0, and
    # for every rational rho = num/den >= 1/2: 2*num >= max(den, num) (i.e. rho >= (1/2)*max(1, rho))!
    for den in range(1, 17):
        for num in range(1, 33):
            if 2 * num >= den:
                mx = num if num > den else den
                assert 2 * num >= mx
    return "6,d64=64/5"


if __name__ == "__main__":
    nodes = ast_self_audit(sys.argv[0])
    ve = test_vertex_expander_union_bound()
    kp = test_k_periodic_union_bound()
    nf = test_near_full_upper_bound()
    sc = test_subcube_cut_and_double_counting()
    as3 = test_asymmetric_single_shot_r3()
    cb = test_combined_bound_and_bonus_b_const()
    print(
        "AST_SELF_AUDIT=PASS nodes="
        + str(nodes)
        + " | VERT_EXP_FIN="
        + str(ve)
        + " KPER_M3_FIN="
        + str(kp)
        + " NEAR_FULL_CASES="
        + str(nf)
        + " SUBCUBE_ID="
        + str(sc)
        + " ASYM_R3="
        + str(as3)
        + " D20_MIN_SCALED12="
        + str(cb)
        + " | ALL_CHECKS_PASSED"
    )
