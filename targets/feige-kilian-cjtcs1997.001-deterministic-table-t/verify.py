"""Pure-integer exact verifier for deterministic public table T in Feige-Kilian (CJTCS 1997.001).

Verifies every finite combinatorial, algebraic, and integer-arithmetic component of
PROOF.md using strictly pure-integer arithmetic (AST audit: imports=['ast', 'sys'],
froms=[], binops <= {'Add', 'Sub', 'Mult'}, augops <= {'Add', 'Sub'}, unops <= {'Not'},
zero floats, zero div/mod/pow/shifts/bitwise/unary-minus, '__import__' and unintended
'.open' banned):
  1. Exact Vandermonde subspace family (W_1, ..., W_C) in F_q^(a+b) for:
       - c=1:   (a=1, b=1, D=1, C=5,  q=7,  M=49,    s=7,   k=35)   [full C=5D]
       - c=2:   (a=2, b=1, D=2, C=10, q=11, M=1331,  s=11,  k=110)  [full C=5D]
       - c=1/2: (a=1, b=2, D=1, C=5,  q=11, M=1331,  s=121, k=55)   [full C=5D]
       - c=3/2: (a=3, b=2, D=2, C=3,  q=7,  M=16807, s=49,  k=1029) [root-bound check, C=3 < 5D=10]
     Checks |W_j| = q^b, bijective coset reps U = {0}^b x F_q^a, injectivity of w |-> w|_U
     on W_j^perp, and max_{w != 0} |{j : w in W_j^perp}| <= D.
  2. Full brute-force (ceil(k/2), floor(M/2))-disperser subset enumeration for (a=1, b=1)
     at use_zero=True, C=3 < 5D=5 (q=3: 126 subsets; q=5: 6435 subsets), chosen for
     exhaustive tractability.
  3. Exact integer arithmetic checks:
       - Bipartite EML threshold for C = 5D: 400*D < 81*C (D = 1..10).
       - Rounding bound for M >= 10R: 20*|phi^-1(B)| <= 11*M (R = 20..50, M in [10R, 12R]).
       - Bertrand bound: q <= 2*ceil(x) - 1 < 3*x => M = q^(a+b) <= 3^(a+b)*10R.
       - PSD Gabber-Galil W^6 bound: 2 * 50^3 < 64^3, plus exact 8-neighbor symmetry (n=5, 7).
       - Exact Theorem 1 Step 4 power-of-two sizing N' = 2^L (L = ceil((3k/tilde_gamma)^(q_c/p_c))
         via exact integer binary search) and graph-join amplification G' = G^(v 7) |_| K_bar_(N'-7N)
         across rational c = p_c/q_c in {1/2, 2/3, 1, 3/2, 2} and rational gamma brackets in
         (4/5 * tilde_gamma, tilde_gamma), with zero universal vertices and N=0 handling.
       - Exact Corollary 1 deterministic L-search with oscillating integer-valued k_C(2^L) (incl.
         bogus values below n_0=64), t = ceil(2*k_C(2^L)/k), G' = G^(v t) |_| K_bar_(N'-tN),
         N=0 handling, and concrete graph-join checks on C_5^(v 2) |_| K_bar_3, C_5^(v 3), and empty G.
  4. End-to-end toy Phase 2 k-partite clique gap check on YES/NO 2-CSPs using the
     a=1, b=1, C=3, q=3 (use_zero=True) Vandermonde table T (YES=9, NO=2 < 9/4? note
     strictly NO=2 < 3, well below 9/2 = 4.5).
"""
import ast
import sys


def self_audit():
    with open(__file__, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src)
    imports = []
    froms = []
    binops = set()
    augops = set()
    unops = set()
    fconsts = 0
    banned = []
    open_calls = []
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Import):
            for a in node.names:
                imports.append(a.name)
        elif isinstance(node, ast.ImportFrom):
            froms.append(str(node.module))
        elif isinstance(node, ast.BinOp):
            binops.add(type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            augops.add(type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            unops.add(type(node.op).__name__)
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            fconsts += 1
        elif isinstance(node, ast.Name) and node.id in ("__import__", "eval", "exec", "compile"):
            banned.append(node.id)
        elif isinstance(node, ast.Attribute) and node.attr == "open":
            banned.append("attr.open")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "open":
            open_calls.append(node.lineno)
    assert sorted(imports) == ["ast", "sys"], imports
    assert froms == [], froms
    assert binops <= {"Add", "Sub", "Mult"}, binops
    assert augops <= {"Add", "Sub"}, augops
    assert unops <= {"Not"}, unops
    assert fconsts == 0, fconsts
    assert banned == [], banned
    assert len(open_calls) == 1, open_calls
    print(
        "AST_SELF_AUDIT=PASS"
        + " imports=" + str(sorted(imports))
        + " froms=" + str(froms)
        + " binops=" + str(sorted(binops))
        + " augops=" + str(sorted(augops))
        + " unops=" + str(sorted(unops))
        + " fconsts=" + str(fconsts)
        + " banned=" + str(banned)
        + " open_calls=" + str(open_calls)
        + " nodes=" + str(nodes)
    )


def ipow(base, exp):
    r = 1
    for _ in range(exp):
        r = r * base
    return r


def floor_div_pos(num, den):
    # Exact floor(num / den) for num >= 0, den > 0 using doubling subtraction
    assert num >= 0 and den > 0
    q = 0
    rem = num
    step_q = 1
    step_d = den
    steps = []
    while step_d <= rem:
        steps.append((step_q, step_d))
        step_q = step_q + step_q
        step_d = step_d + step_d
    idx = len(steps) - 1
    while idx >= 0:
        if rem >= steps[idx][1]:
            rem = rem - steps[idx][1]
            q = q + steps[idx][0]
        idx -= 1
    return q, rem


def ceil_log2_int(n):
    # Smallest integer L >= 0 such that 2^L >= n (for n >= 1)
    assert n >= 1
    p = 1
    bits = 0
    while p < n:
        p = p + p
        bits += 1
    return bits


def mod_p(x, p):
    r = x
    while r >= p:
        r = r - p
    while r < 0:
        r = r + p
    return r


def mod_p_fast(x, p):
    if x < 0:
        return mod_p(x, p)
    _, rem = floor_div_pos(x, p)
    return rem


def all_tuples(q, dim):
    res = [()]
    for _ in range(dim):
        nxt = []
        for t in res:
            for v in range(q):
                nxt.append(t + (v,))
        res = nxt
    return res


def vandermonde_matrix(nodes, total_dim, q):
    rows = []
    for t in nodes:
        row = []
        cur = 1
        for _ in range(total_dim):
            row.append(cur)
            cur = mod_p_fast(cur * t, q)
        rows.append(row)
    return rows


def dot_mod(u, v, q):
    tot = 0
    for i in range(len(u)):
        tot = tot + u[i] * v[i]
    return mod_p_fast(tot, q)


def build_subspace(mat, q):
    b = len(mat)
    dim = len(mat[0])
    ys = all_tuples(q, b)
    elems = []
    for y in ys:
        vec = []
        for ell in range(dim):
            s = 0
            for i in range(b):
                s = s + y[i] * mat[i][ell]
            vec.append(mod_p_fast(s, q))
        elems.append(tuple(vec))
    return elems


def verify_vandermonde(label, a, b, d_bound, c_cnt, q, use_zero):
    assert q >= c_cnt * b if use_zero else q > c_cnt * b
    dim = a + b
    start = 0 if use_zero else 1
    mats = []
    subs = []
    for j in range(c_cnt):
        nodes = [start + j * b + i for i in range(b)]
        m = vandermonde_matrix(nodes, dim, q)
        mats.append(m)
        wset = set(build_subspace(m, q))
        assert len(wset) == ipow(q, b), (label, j, len(wset))
        subs.append(sorted(wset))
    if ipow(q, dim) <= 2000:
        u_reps = [(0,) * b + t for t in all_tuples(q, a)]
        assert len(u_reps) == ipow(q, a)
        for j in range(c_cnt):
            seen = set()
            for u in u_reps:
                for y in subs[j]:
                    z = tuple(mod_p_fast(u[ell] + y[ell], q) for ell in range(dim))
                    seen.add(z)
            assert len(seen) == ipow(q, dim), (label, "coset", j, len(seen))
    all_w = all_tuples(q, dim)
    max_hits = 0
    seen_proj = [set() for _ in range(c_cnt)]
    for w in all_w:
        is_zero = True
        for x in w:
            if x != 0:
                is_zero = False
                break
        if is_zero:
            continue
        hits = 0
        for j in range(c_cnt):
            perp = True
            for i in range(b):
                if dot_mod(mats[j][i], w, q) != 0:
                    perp = False
                    break
            if perp:
                hits += 1
                proj = w[b:]
                assert proj not in seen_proj[j], (label, "proj_collision", j, w)
                seen_proj[j].add(proj)
        assert hits <= d_bound, (label, "hits", w, hits, d_bound)
        if hits > max_hits:
            max_hits = hits
    for j in range(c_cnt):
        assert len(seen_proj[j]) == ipow(q, a) - 1, (label, "perp_sz", j, len(seen_proj[j]))
    return label + "(max=" + str(max_hits) + "<=" + str(d_bound) + ")"


def check_disperser_bf(a, b, c_cnt, q):
    # Exhaustive check with use_zero=True and C=3 (smaller than 5D=5 for tractability)
    dim = a + b
    all_z = all_tuples(q, dim)
    z_idx = {}
    for i in range(len(all_z)):
        z_idx[all_z[i]] = i
    u_reps = [(0,) * b + t for t in all_tuples(q, a)]
    row_sets = []
    for j in range(c_cnt):
        nodes = [j * b + i for i in range(b)]
        m = vandermonde_matrix(nodes, dim, q)
        wj = build_subspace(m, q)
        for u in u_reps:
            s = set()
            for y in wj:
                z = tuple(mod_p_fast(u[ell] + y[ell], q) for ell in range(dim))
                s.add(z_idx[z])
            row_sets.append(frozenset(s))
    k = len(row_sets)
    m_sz = len(all_z)
    half_k, rem_k = floor_div_pos(k, 2)
    if rem_k > 0:
        half_k += 1
    half_r, _ = floor_div_pos(m_sz, 2)
    checked = 0

    def dfs(idx, chosen, u_set):
        nonlocal checked
        if chosen == half_k:
            checked += 1
            assert len(u_set) > half_r, (k, m_sz, half_k, half_r, len(u_set))
            return
        if idx == k:
            return
        if chosen + (k - idx) < half_k:
            return
        dfs(idx + 1, chosen + 1, u_set.union(row_sets[idx]))
        dfs(idx + 1, chosen, u_set)

    dfs(0, 0, frozenset())
    return "q" + str(q) + "C" + str(c_cnt) + "(chk=" + str(checked) + ")"


def check_mgg_symmetry(n):
    def nbrs(x, y):
        return [
            (mod_p_fast(x + 2 * y, n), y),
            (mod_p_fast(x - 2 * y, n), y),
            (mod_p_fast(x + 2 * y + 1, n), y),
            (mod_p_fast(x - 2 * y - 1, n), y),
            (x, mod_p_fast(y + 2 * x, n)),
            (x, mod_p_fast(y - 2 * x, n)),
            (x, mod_p_fast(y + 2 * x + 1, n)),
            (x, mod_p_fast(y - 2 * x - 1, n)),
        ]
    for x in range(n):
        for y in range(n):
            ns = nbrs(x, y)
            assert len(ns) == 8
            for uv in ns:
                assert (x, y) in nbrs(uv[0], uv[1]), (n, x, y, uv)


def max_clique_general(n_v, adj):
    best = 0
    all_v = frozenset(range(n_v))

    def bt(cand, cur_sz):
        nonlocal best
        if cur_sz > best:
            best = cur_sz
        if cur_sz + len(cand) <= best:
            return
        rem = set(cand)
        for v in sorted(cand):
            if v not in rem:
                continue
            rem.remove(v)
            bt(rem.intersection(adj[v]), cur_sz + 1)

    bt(all_v, 0)
    return best


def max_clique_kpartite(parts, adj):
    k = len(parts)
    best = 0

    def bt(p_idx, cur_sz, allowed):
        nonlocal best
        if cur_sz > best:
            best = cur_sz
        if p_idx == k:
            return
        if cur_sz + (k - p_idx) <= best:
            return
        for v in parts[p_idx]:
            if v in allowed:
                bt(p_idx + 1, cur_sz + 1, allowed.intersection(adj[v]))
        bt(p_idx + 1, cur_sz, allowed)

    all_v = frozenset(v for p in parts for v in p)
    bt(0, 0, all_v)
    return best


def int_pow(base, exp):
    res = 1
    b = base
    e = exp
    while e > 0:
        e_half, e_rem = floor_div_pos(e, 2)
        if e_rem == 1:
            res = res * b
        e = e_half
        if e > 0:
            b = b * b
    return res


def ceil_div_pos(num, den):
    q, rem = floor_div_pos(num, den)
    if rem > 0:
        return q + 1
    return q


def ceil_nth_root_ratio(a, b, pc, qc):
    # Smallest integer L >= 1 such that L^pc * b^qc >= a^qc (exact integer binary search).
    assert a >= 1 and b >= 1 and pc >= 1 and qc >= 1
    rhs = int_pow(a, qc)
    b_qc = int_pow(b, qc)

    def ok(ell):
        return int_pow(ell, pc) * b_qc >= rhs

    hi = 1
    while not ok(hi):
        hi = hi + hi
    lo = 1
    if hi > 1:
        lo, _ = floor_div_pos(hi, 2)
        lo = lo + 1
    while lo < hi:
        mid, _ = floor_div_pos(lo + hi, 2)
        if ok(mid):
            hi = mid
        else:
            lo = mid + 1
    assert ok(lo)
    if lo > 1:
        assert not ok(lo - 1)
    return lo


def floor_rat_pow(g_num, g_den, base_int, pc, qc):
    # Exact floor((g_num / g_den) * base_int^(pc / qc)) via exact integer binary search.
    # m <= (g_num/g_den) * base_int^(pc/qc)  <==>  (m * g_den)^qc <= g_num^qc * base_int^pc.
    assert g_num >= 1 and g_den >= 1 and base_int >= 1 and pc >= 1 and qc >= 1
    rhs = int_pow(g_num, qc) * int_pow(base_int, pc)
    g_den_qc = int_pow(g_den, qc)

    def le(m):
        return int_pow(m, qc) * g_den_qc <= rhs

    hi = 1
    while le(hi):
        hi = hi + hi
    lo, _ = floor_div_pos(hi, 2)
    while lo + 1 < hi:
        mid, _ = floor_div_pos(lo + hi, 2)
        if le(mid):
            lo = mid
        else:
            hi = mid
    assert le(lo)
    assert not le(lo + 1)
    return lo


def build_join_and_isolated(n_v, adj, t_copies, n_total):
    assert t_copies >= 1 and t_copies * n_v <= n_total
    out = [set() for _ in range(n_total)]
    for c1 in range(t_copies):
        off1 = c1 * n_v
        for u in range(n_v):
            for v in adj[u]:
                out[off1 + u].add(off1 + v)
        for c2 in range(c1 + 1, t_copies):
            off2 = c2 * n_v
            for u in range(n_v):
                for v in range(n_v):
                    out[off1 + u].add(off2 + v)
                    out[off2 + v].add(off1 + u)
    return out


def check_step4_join_padding():
    # 1. Theorem 1: exact power-of-two N' = 2^L with rational c = pc/qc and arbitrary
    #    real gamma bracketed by fixed rational tilde_gamma = g1/g2 in (gamma, 5*gamma/4).
    #    Tests c in {1/2, 2/3, 1, 3/2, 2} and tilde_gamma in {1/2, 1, 13/10, 7/5, 2}.
    c_list = ((1, 2), (2, 3), (1, 1), (3, 2), (2, 1))
    tg_list = ((1, 2), (1, 1), (13, 10), (7, 5), (2, 1))
    k_list = (5000, 5001, 10000, 10003)
    thm1_checked = 0
    for pc, qc in c_list:
        for g1, g2 in tg_list:
            for k_val in k_list:
                # L = ceil((3 * k / tilde_gamma)^(qc / pc)) = ceil((3*k*g2 / g1)^(qc / pc))
                ell = ceil_nth_root_ratio(3 * k_val * g2, g1, pc, qc)
                # Worst-case lower bound for ANY real gamma > (4/5)*tilde_gamma:
                #   (4/5) * (g1/g2) * ell^(pc/qc) >= (12/5) * k
                assert int_pow(g1, qc) * int_pow(ell, pc) >= int_pow(3 * k_val * g2, qc)
                kc_lb, _ = floor_div_pos(12 * k_val, 5)
                assert 10 * kc_lb >= 23 * k_val
                # Worst-case upper bound for ANY real gamma < tilde_gamma:
                #   (g1/g2) * ell^(pc/qc) <= (31/10) * k
                assert int_pow(10 * g1, qc) * int_pow(ell, pc) <= int_pow(31 * k_val * g2, qc)
                kc_ub, _ = floor_div_pos(31 * k_val, 10)
                # t = 7 YES/NO inequalities (both N >= 1 and N = 0 where omega(G') = 1)
                assert 7 * k_val > 2 * kc_ub
                assert 7 * k_val < 4 * kc_lb
                assert 1 < kc_lb
                # Also verify concrete gamma values inside ((4/5)*tilde_gamma, tilde_gamma)
                for fn, fd in ((41, 50), (9, 10), (99, 100)):
                    kc_ex = floor_rat_pow(fn * g1, fd * g2, ell, pc, qc)
                    assert kc_lb <= kc_ex and kc_ex <= kc_ub
                    assert 7 * k_val >= 2 * kc_ex
                    assert 7 * k_val < 4 * kc_ex
                    assert 1 < kc_ex
                    thm1_checked += 1

    # 2. Corollary 1: deterministic L-search over L = 1, 2, ... for oscillating integer-valued
    #    k_C(2^L) (with bogus large values for n < n_0 = 16, i.e., L <= 3) across rational
    #    c in {1/2, 1, 2}, N = 0, and large N near boundary.
    cor1_checked = 0
    for pc, qc in ((1, 2), (1, 1), (2, 1)):
        # gamma_1 = 1/2, gamma_2 = 2; n_0 = 16 (L >= 4)
        def eval_kc_osc(ell):
            if ell <= 3:
                return 10  # intentionally violates gamma_2 * ell^c for n < n_0 = 16
            base_lb = floor_rat_pow(1, 2, ell, pc, qc)
            # Oscillate between gamma_1 * ell^c (ceil) and gamma_2 * ell^c (floor)
            _, r_mod = floor_div_pos(ell, 2)
            if r_mod == 0:
                if int_pow(base_lb, qc) * int_pow(2, qc) < int_pow(ell, pc):
                    return base_lb + 1
                return base_lb
            return floor_rat_pow(2, 1, ell, pc, qc)

        # k > max_{n < n_0} k_C(n) = 10 and (1 + (gamma_1/k)^(1/c))^c <= 2
        k_cor_list = (12, 13, 15) if pc == 1 and qc == 2 else (12, 13, 50)
        for k_val in k_cor_list:
            l1 = ceil_nth_root_ratio(2 * k_val, 1, pc, qc)
            assert l1 >= 4
            # Confirm (1 + (1/(2*k))^(1/c))^c <= 2 at l1
            assert int_pow(l1, pc) <= int_pow(4 * k_val, qc)
            t_max = 16  # ceil(4 * gamma_2 / gamma_1) = ceil(4 * 2 / (1/2)) = 16
            # Test N = 0, small N, and N large enough that t_L * N forces L past the first k_C >= k
            n_lim = int_pow(2, l1 - 1)
            n_test_list = (0, 1, 50, ceil_div_pos(n_lim, t_max)) if l1 >= 10 else (0, 1, ceil_div_pos(n_lim, t_max))
            for n_val in n_test_list:
                # Ensure l1 satisfies 2^l1 >= t_max * n_val
                assert int_pow(2, l1) >= t_max * n_val
                ell = 1
                p2 = 2
                while True:
                    kc_val = eval_kc_osc(ell)
                    t_val = ceil_div_pos(2 * kc_val, k_val)
                    if kc_val >= k_val and p2 >= t_val * n_val:
                        break
                    ell += 1
                    p2 = p2 + p2
                assert ell >= 4 and ell <= l1
                assert k_val <= kc_val and kc_val <= 8 * k_val
                assert 2 <= t_val and t_val <= t_max
                assert t_val * k_val >= 2 * kc_val
                assert (t_val - 1) * k_val < 2 * kc_val
                assert t_val * k_val < 4 * kc_val
                assert 1 < kc_val
                assert p2 >= t_val * n_val
                cor1_checked += 1

    # 3. Concrete graph-join checks: C_5^(v 2) |_| K_bar_3 (13v, omega=4), C_5^(v 3) (15v, omega=6),
    #    and empty G (N=0, t=7, N'=20, omega=1).
    c5_adj = [{1, 4}, {0, 2}, {1, 3}, {2, 4}, {3, 0}]
    assert max_clique_general(5, c5_adj) == 2
    j2 = build_join_and_isolated(5, c5_adj, 2, 13)
    assert max_clique_general(13, j2) == 4
    j3 = build_join_and_isolated(5, c5_adj, 3, 15)
    assert max_clique_general(15, j3) == 6
    j0 = build_join_and_isolated(0, [], 7, 20)
    assert max_clique_general(20, j0) == 1

    return "thm1=" + str(thm1_checked) + ",cor1=" + str(cor1_checked) + ",join=4/6/1"


def check_toy_phase2():
    # Toy 2-CSP on 3 boolean vars mapped onto R=9 using a=1, b=1, C=3, q=3 (use_zero=True)
    q = 3
    c_cnt = 3
    all_z = all_tuples(q, 2)
    z_idx = {}
    for i in range(len(all_z)):
        z_idx[all_z[i]] = i
    u_reps = [(0, t) for t in range(q)]
    rows = []
    for j in range(c_cnt):
        m = vandermonde_matrix([j], 2, q)
        wj = build_subspace(m, q)
        for u in u_reps:
            row = []
            for y in wj:
                z = (mod_p_fast(u[0] + y[0], q), mod_p_fast(u[1] + y[1], q))
                row.append(mod_p_fast(z_idx[z], 3))
            rows.append(row)
    c_vars = [(0, 1), (1, 2), (2, 0)]

    def build_and_solve(unsat_last):
        parts = []
        v_assign = []
        vid = 0
        for r_idx in range(len(rows)):
            qvars = set()
            cs = rows[r_idx]
            for c_id in cs:
                qvars.add(c_vars[c_id][0])
                qvars.add(c_vars[c_id][1])
            qlist = sorted(qvars)
            part = []
            for bits in all_tuples(2, len(qlist)):
                asg = {}
                for pos in range(len(qlist)):
                    asg[qlist[pos]] = bits[pos]
                ok = True
                for c_id in cs:
                    va = asg[c_vars[c_id][0]]
                    vb = asg[c_vars[c_id][1]]
                    if unsat_last and c_id == 2:
                        if va == vb:
                            ok = False
                            break
                    else:
                        if va != vb:
                            ok = False
                            break
                if ok:
                    part.append(vid)
                    v_assign.append(asg)
                    vid += 1
            parts.append(part)
        adj = [set() for _ in range(vid)]
        for p1 in range(len(parts)):
            for p2 in range(p1 + 1, len(parts)):
                for u in parts[p1]:
                    au = v_assign[u]
                    for v in parts[p2]:
                        av = v_assign[v]
                        compat = True
                        for key in au:
                            if key in av and au[key] != av[key]:
                                compat = False
                                break
                        if compat:
                            adj[u].add(v)
                            adj[v].add(u)
        return max_clique_kpartite(parts, adj)

    yes_w = build_and_solve(False)
    no_w = build_and_solve(True)
    assert yes_w == 9, yes_w
    assert no_w < 3, no_w
    return "YES=" + str(yes_w) + ",NO=" + str(no_w)


def main():
    self_audit()

    # 1. Exact Vandermonde subspace family verification (4 rational c = a/b cases)
    v1 = verify_vandermonde("c1", 1, 1, 1, 5, 7, False)
    v2 = verify_vandermonde("c2", 2, 1, 2, 10, 11, False)
    v3 = verify_vandermonde("c1_2", 1, 2, 1, 5, 11, False)
    v4 = verify_vandermonde("c3_2", 3, 2, 2, 3, 7, False)

    # 2. Full brute-force disperser verification (use_zero=True, C=3 < 5D=5)
    bf1 = check_disperser_bf(1, 1, 3, 3)
    bf2 = check_disperser_bf(1, 1, 3, 5)

    # 3. Exact integer arithmetic checks
    # 3a. Bipartite EML threshold for C = 5D: 400*D < 81*C
    for d_val in range(1, 11):
        c_val = 5 * d_val
        assert 400 * d_val < 81 * c_val
    # 3b. Rounding bound for M >= 10R: 20*|phi^-1(B)| <= 11*M
    for r_sz in range(20, 51):
        half_r, _ = floor_div_pos(r_sz, 2)
        for m_sz in range(10 * r_sz, 12 * r_sz + 1):
            q_div, rem = floor_div_pos(m_sz, r_sz)
            worst = (q_div + 1) * half_r
            if rem == 0:
                worst = q_div * half_r
            assert 20 * worst <= 11 * m_sz, (r_sz, m_sz, worst)
    # 3c. Bertrand bound check: q <= 2*ceil(x) - 1 < 3*x => M <= 3^(a+b)*10*R
    for x in range(1, 100):
        # For any integer x >= 1, 2*x - 1 < 3*x; for real x >= 1, 2*ceil(x)-1 <= 2*x+1 <= 3*x
        assert 2 * x + 1 <= 3 * x
    # 3d. PSD Gabber-Galil W^6 bound: (5*sqrt(2)/8)^6 = (50/64)^3 < 1/2
    assert 2 * ipow(50, 3) < ipow(64, 3)
    check_mgg_symmetry(5)
    check_mgg_symmetry(7)
    # 3e. Exact Step 4 power-of-two sizing + graph-join amplification (Thm 1 & Cor 1)
    pad_info = check_step4_join_padding()

    # 4. Toy end-to-end Phase 2 clique gap verification (use_zero=True, C=3)
    p2 = check_toy_phase2()

    print(
        "VAND=" + ",".join([v1, v2, v3, v4])
        + " | BF=" + ",".join([bf1, bf2])
        + " | EML_C5D=OK ROUND_10R=OK BERTRAND3=OK MGG6_PSD=OK"
        + " | PAD=" + pad_info
        + " | TOY_P2=" + p2
        + " | FK97_PUSH_OK | ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
