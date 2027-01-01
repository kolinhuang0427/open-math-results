r"""Independent pure-integer, zero-float, AST-self-audited verifier for
angel-stacs2014.53-speed-scaling-throughput (Angel, Bampis & Chau, STACS 2014, LIPIcs 25:53-62).

Imports strictly: ast, signal, sys.
Arithmetic strictly: integer +, -, * (zero floats, complex, fractions, /, //, %, **,
bitwise ops, AugAssign, USub). Uses exact (num, den) rational tuples reduced by pure_gcd.

Suites:
  0. AST_SELF_AUDIT     - verifies imports, forbidden ops/calls, and single self-open.
  1. SUITE1_ANALYTIC    - Equal-Cardinality Partition reduction & all analytic/N1/Taylor
                          inequalities across alpha = u/v in {2/1, 3/1, 4/1, 3/2, 5/2,
                          11/10, 1001/1000, 10/1} (integrality, positivity, disjoint
                          I_i strictly inside [0, T], rounding MVT error for v<=10,
                          speed lower bound, Case 1/2/3 margins, E_budget > 0).
  2. SUITE2_YDS_EXACT   - exact (num, den) YDS Theorem 1 energy over ALL C(2n, U),
                          C(2n, U+1), ..., C(2n, 2n) subsets for integer alpha in {2, 3, 4}
                          on diverse YES/NO instances (incl. [1,3,2,2], [5,5,5,5],
                          [1,1,1,99], odd-sum [1,2,3,5] & [1,2,4,8], [1,2,3,4],
                          [2,5,6,9], [1,4,5,8], [1,1,1,3], [0,0,0,2], [1,100,97,2],
                          [1,100,99,2], [1,1], [1,3]), plus exact non-solution excess ratio.
  3. SUITE3_DISTINCT_G  - N2 perturbed distinct-G_j instance check (offsets summing to 0)
                          over all C(2n, U)..C(2n, 2n) subsets for alpha in {2, 3}.
"""

import ast
import signal
import sys

signal.alarm(30)


# ==============================================================================
# Suite 0: Strict AST self-audit
# ==============================================================================

def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    imports = []
    open_calls = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden")
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError("float/complex constant forbidden")
        elif isinstance(node, ast.BinOp):
            if not isinstance(node.op, (ast.Add, ast.Sub, ast.Mult)):
                raise AssertionError("forbidden BinOp: " + type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            if not isinstance(node.op, ast.Not):
                raise AssertionError("forbidden UnaryOp: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            raise AssertionError("AugAssign forbidden")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                if node.func.id in ("eval", "exec", "__import__", "compile", "float", "complex"):
                    raise AssertionError("forbidden call: " + node.func.id)
                if node.func.id == "open":
                    open_calls = open_calls + 1
    imports = sorted(set(imports))
    assert imports == ["ast", "signal", "sys"], imports
    assert open_calls == 1, open_calls
    nodes = sum(1 for _ in ast.walk(tree))
    print("AST_SELF_AUDIT=PASS imports=" + str(imports) + " nodes=" + str(nodes))


# ==============================================================================
# Pure-integer & exact (num, den) rational helpers (strictly +, -, *)
# ==============================================================================

def iabs(x):
    return x if x >= 0 else 0 - x


def pure_divmod(a, b):
    assert a >= 0 and b > 0
    if a < b:
        return 0, a
    pows = [b]
    mults = [1]
    cur = b
    m = 1
    while cur + cur <= a:
        cur = cur + cur
        m = m + m
        pows.append(cur)
        mults.append(m)
    q = 0
    rem = a
    idx = len(pows) - 1
    while idx >= 0:
        if rem >= pows[idx]:
            rem = rem - pows[idx]
            q = q + mults[idx]
        idx = idx - 1
    return q, rem


def pure_pow(base, exp):
    assert exp >= 0
    res = 1
    cur = base
    e = exp
    while e > 0:
        q, r = pure_divmod(e, 2)
        if r == 1:
            res = res * cur
        e = q
        if e > 0:
            cur = cur * cur
    return res


def pure_gcd(a, b):
    x = iabs(a)
    y = iabs(b)
    while y != 0:
        _, r = pure_divmod(x, y)
        x = y
        y = r
    return x if x > 0 else 1


def ceil_div(a, b):
    assert b > 0
    if a >= 0:
        q, r = pure_divmod(a, b)
        return q if r == 0 else q + 1
    q, _ = pure_divmod(0 - a, b)
    return 0 - q


def floor_div(a, b):
    assert b > 0
    if a >= 0:
        q, _ = pure_divmod(a, b)
        return q
    q, r = pure_divmod(0 - a, b)
    return (0 - q) if r == 0 else (0 - q - 1)


def q_norm(num, den):
    assert den > 0
    if num == 0:
        return (0, 1)
    g = pure_gcd(num, den)
    if g == 1:
        return (num, den)
    qn, _ = pure_divmod(iabs(num), g)
    qd, _ = pure_divmod(den, g)
    return (qn if num >= 0 else (0 - qn), qd)


def q_add(a, b):
    return q_norm(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def q_sub(a, b):
    return q_norm(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def q_cmp(a, b):
    lhs = a[0] * b[1]
    rhs = b[0] * a[1]
    if lhs < rhs:
        return 0 - 1
    if lhs > rhs:
        return 1
    return 0


def q_ceil(a):
    return ceil_div(a[0], a[1])


def nearest_u_root(target, u, lo_init, hi_init):
    # Exact nearest integer to target^(1/u) via binary search (no float!)
    lo = lo_init
    hi = hi_init
    assert pure_pow(lo, u) <= target and target <= pure_pow(hi, u)
    while lo < hi:
        diff = hi - lo
        half, _ = pure_divmod(diff, 2)
        mid = lo + half + 1
        if pure_pow(mid, u) <= target:
            lo = mid
        else:
            hi = mid - 1
    # Check tie-break: (lo + 1/2)^u <= target  <=>  (2*lo + 1)^u <= 2^u * target
    if pure_pow(2 * lo + 1, u) <= pure_pow(2, u) * target:
        return lo + 1
    return lo


def combs(seq, k):
    if k == 0:
        return [()]
    if len(seq) < k:
        return []
    out = []
    head = seq[0]
    rest = seq[1:]
    for tail in combs(rest, k - 1):
        out.append((head,) + tail)
    for tail in combs(rest, k):
        out.append(tail)
    return out


# ==============================================================================
# Equal-Cardinality Partition reduction builder (PROOF.md Section 3)
# ==============================================================================

def build_reduction(a_list, u, v, g_offsets=None, compute_pi=True):
    assert u > v >= 1
    n = len(a_list)
    assert n >= 2
    r, rem_n = pure_divmod(n, 2)
    assert rem_n == 0
    total_a = sum(a_list)
    B0, rem_b = pure_divmod(total_a, 2)
    assert rem_b == 0 and B0 >= 1
    assert all(x >= 0 for x in a_list)

    s1 = pure_pow(2, v)
    s1_alpha = pure_pow(2, u)
    ceil_alpha = ceil_div(u, v)
    M = 100 * ceil_alpha * s1_alpha * B0
    Q = ceil_div(100 * n * M * s1_alpha * v, u - v)
    Lam = Q * n * v
    eps_num = u * pure_pow(2, u - v)
    eps_den = v
    eps = q_norm(eps_num, eps_den)

    ell = []
    t_pts = [0]
    e_star = []
    p_list = []
    item_jobs = []
    t_cur = 0
    for idx in range(n):
        ai = a_list[idx]
        li = (M + ai) * Lam
        ri = t_cur
        di = t_cur + li
        t_cur = di
        ell.append(li)
        t_pts.append(di)
        ei_star = (s1_alpha * M * v - (u - v) * ai) * Q * n
        assert ei_star > 0
        e_star.append(ei_star)
        if compute_pi:
            # p_i^* = (ell_i^{u-v} * (e_i^*)^v)^{1/u}, bounded in (ell_i, s1 * ell_i]
            target = pure_pow(li, u - v) * pure_pow(ei_star, v)
            pi = nearest_u_root(target, u, li, s1 * li)
            assert 1 <= li <= pi <= s1 * li
            # Exact check |p_i - p_i^*| <= 1: (pi-1)^u <= target <= (pi+1)^u
            assert pure_pow(pi - 1, u) <= target <= pure_pow(pi + 1, u)
            p_list.append(pi)
            item_jobs.append((pi, ri, di))

    T = t_cur
    assert T == (n * M + 2 * B0) * Lam
    B = (r * M + B0) * Lam
    assert T == B + B
    g = (r * M + B0) * Q * v
    assert g * n == B and g >= 1

    global_jobs = []
    if g_offsets is None:
        for _ in range(n):
            global_jobs.append((g, 0, T))
    else:
        assert len(g_offsets) == n and sum(g_offsets) == 0
        for off in g_offsets:
            gj = g + off
            assert gj >= 1
            global_jobs.append((gj, 0, T))

    U = n + r
    E_star = r * s1_alpha * M * v * Q * n - (u - v) * B0 * Q * n + B
    assert E_star > B > 0
    E_budget = q_ceil(q_add((E_star, 1), (n * eps[0], eps[1])))
    assert E_budget >= 1

    return (
        n, r, B0, s1, s1_alpha, ceil_alpha, M, Q, Lam, eps,
        ell, t_pts, e_star, p_list, item_jobs, global_jobs,
        T, B, g, U, E_star, E_budget,
    )


def check_analytic_inequalities(a_list, u, v, compute_pi=True):
    data = build_reduction(a_list, u, v, None, compute_pi)
    (
        n, r, B0, s1, s1_alpha, ceil_alpha, M, Q, Lam, eps,
        ell, t_pts, e_star, p_list, item_jobs, global_jobs,
        T, B, g, U, E_star, E_budget,
    ) = data
    assert len(item_jobs) + len(global_jobs) == 2 * n or not compute_pi
    assert U == n + r and g * n == B and B + B == T
    assert s1 == pure_pow(2, v) and s1 >= 2 and s1_alpha == pure_pow(2, u) and s1_alpha >= 4
    assert r + r == n and t_pts[0] == 0 and t_pts[n] == T
    # Check disjoint I_i strictly inside [0, T]
    for i in range(n):
        assert 0 <= t_pts[i] < t_pts[i + 1] <= T
        assert not (t_pts[i] == 0 and t_pts[i + 1] == T)
    # 1. c = (u - v) / (v * 2^u) <= 1/4
    assert 4 * (u - v) <= v * s1_alpha
    # 2. (u-v) a_i < (1/2) s1^alpha M v and e_i^* > ell_i
    for i in range(n):
        assert 2 * (u - v) * a_list[i] < s1_alpha * M * v
        assert 2 * e_star[i] > s1_alpha * M * Lam
        assert e_star[i] <= s1_alpha * M * Lam <= s1_alpha * ell[i]
        assert e_star[i] > ell[i]
        # e_i^* / (s1^alpha * ell_i) > 1 - 3/(100*ceil_alpha*s1^alpha)
        assert e_star[i] * 100 * ceil_alpha > (100 * ceil_alpha * s1_alpha - 3) * ell[i]
        # N1 exact bound: eps / (s1^alpha * ell_i) <= 1 / (100*ceil_alpha*s1^alpha)
        assert eps[0] * 100 * ceil_alpha <= eps[1] * ell[i]
    # Exact N1 sub-inequality: M * Q * n * v^2 * 2^v >= 100 * ceil_alpha * 2^(2u) * u
    assert M * Q * n * v * v * pure_pow(2, v) >= 100 * ceil_alpha * pure_pow(2, 2 * u) * u
    # 3. M * Lambda >= 10^6 * n * ceil_alpha * eps > 100 * n * eps
    assert M * Lam * eps[1] >= 1000000 * n * ceil_alpha * eps[0]
    assert M * Lam * eps[1] > 100 * n * eps[0]
    # 4. Speed lower bound (e_i^* - eps) / ell_i > (9/10) * s1^alpha
    for i in range(n):
        assert 10 * (e_star[i] * eps[1] - eps[0]) > 9 * s1_alpha * ell[i] * eps[1]
    # 5. For small v <= 10 and computed p_i: verify exact MVT |e_i - e_i^*| <= eps and s_i^alpha > (9/10) s1^alpha
    if compute_pi and v <= 10:
        for i in range(n):
            pi = p_list[i]
            li = ell[i]
            e_lo_lhs = e_star[i] * eps[1] - eps[0]
            e_hi_lhs = e_star[i] * eps[1] + eps[0]
            # e_i^v = p_i^u / ell_i^(u-v)
            pi_u = pure_pow(pi, u)
            li_uv = pure_pow(li, u - v)
            if e_lo_lhs > 0:
                assert pure_pow(e_lo_lhs, v) * li_uv <= pi_u * pure_pow(eps[1], v)
            assert pi_u * pure_pow(eps[1], v) <= pure_pow(e_hi_lhs, v) * li_uv
            assert pure_pow(10, v) * pi_u > pure_pow(9 * s1_alpha, v) * pure_pow(li, u)
    # 6. Auxiliary global bounds
    assert 2 * E_star < (s1_alpha + 1) * T
    assert n * eps[0] > 4 * eps[1]
    assert (E_budget - E_star) * eps[1] < n * eps[0] + eps[1]
    assert T * eps[1] > 100 * n * n * eps[0] > n * eps[0] + eps[1]
    # 7. Case 1 gap: (2/5 s1^alpha - 1/2) * T >= 11/10 * T > n*eps + 1
    assert (4 * s1_alpha - 5) * T >= 11 * T
    assert 11 * T * eps[1] > 10 * (n * eps[0] + eps[1])
    # 8. Case 2 bounds: B/n <= (3/5) M*Lambda, (u-v)*B0*Q*n < (1/100) M*Lambda
    assert 5 * B <= 3 * n * M * Lam
    assert 100 * (u - v) * B0 * Q * n < M * Lam
    assert 2 * M * Lam * eps[1] > 2 * n * eps[0] + eps[1]
    # 9. Case 3 Taylor bound: (1 + 1/(100*alpha))^(alpha+1) < 2 <=> (100u + v)^(u+v) < 2^v * (100u)^(u+v)
    assert pure_pow(100 * u + v, u + v) < pure_pow(2, v) * pure_pow(100 * u, u + v)
    #    And B * (1/4) * alpha*(alpha-1) * (Lam/B)^2 >= 25 * n * eps > 2*n*eps + 1
    assert u * (u - v) * Lam * Lam * eps[1] >= 100 * n * eps[0] * v * v * B
    assert 25 * n * eps[0] > 2 * n * eps[0] + eps[1]
    # 10. Check E^* exactness on r * M + B0
    assert B0 <= M and B <= n * M * Lam
    assert E_star == r * s1_alpha * M * v * Q * n - (u - v) * B0 * Q * n + B


# ==============================================================================
# Exact rational-tuple YDS minimum-energy algorithm (integer alpha >= 2)
# ==============================================================================

def overlap_prefix(a_star, b_star, t):
    if t <= a_star:
        return 0
    if t >= b_star:
        return b_star - a_star
    return t - a_star


def yds_exact_energy(jobs, alpha):
    # jobs: list of (p, r, d) with positive integers; returns exact (num, den)
    rem = list(jobs)
    total_e = (0, 1)
    while rem:
        pts = sorted({j[1] for j in rem}.union({j[2] for j in rem}))
        best_w = 0
        best_len = 1
        best_a = pts[0]
        best_b = pts[1]
        for ia in range(len(pts)):
            a = pts[ia]
            for ib in range(ia + 1, len(pts)):
                b = pts[ib]
                w = 0
                for pj, rj, dj in rem:
                    if rj >= a and dj <= b:
                        w = w + pj
                length = b - a
                if w * best_len > best_w * length:
                    best_w = w
                    best_len = length
                    best_a = a
                    best_b = b
        assert best_w > 0 and best_len > 0
        e_num = pure_pow(best_w, alpha)
        e_den = pure_pow(best_len, alpha - 1)
        total_e = q_add(total_e, q_norm(e_num, e_den))
        # Remove contained jobs and collapse [best_a, best_b)
        nxt_rem = []
        for pj, rj, dj in rem:
            if rj >= best_a and dj <= best_b:
                continue
            r_new = rj - overlap_prefix(best_a, best_b, rj)
            d_new = dj - overlap_prefix(best_a, best_b, dj)
            assert d_new > r_new
            nxt_rem.append((pj, r_new, d_new))
        rem = nxt_rem
    return total_e


def is_ecp_yes(a_list):
    n = len(a_list)
    total = sum(a_list)
    r, rem = pure_divmod(n, 2)
    if rem != 0:
        return False
    B0, b_rem = pure_divmod(total, 2)
    if b_rem != 0:
        return False
    for sub in combs(tuple(range(n)), r):
        if sum(a_list[i] for i in sub) == B0:
            return True
    return False


# ==============================================================================
# Suites 1, 2, 3
# ==============================================================================

def suite1_analytic():
    alphas = [(2, 1), (3, 1), (4, 1), (3, 2), (5, 2), (11, 10), (1001, 1000), (10, 1)]
    test_inputs = ([1, 3, 2, 2], [1, 1, 1, 99], [1, 1])
    checks = 0
    for u, v in alphas:
        comp_pi = (u <= 20)
        for inp in test_inputs:
            check_analytic_inequalities(inp, u, v, compute_pi=comp_pi)
            checks = checks + 1
    print("SUITE1_ANALYTIC=PASS alphas=8 checks=" + str(checks) + " all_N1_taylor=OK")


def check_yds_instance(a_list, alpha, g_offsets=None):
    exp_yes = is_ecp_yes(a_list)
    n = len(a_list)
    total = sum(a_list)
    _, rem = pure_divmod(total, 2)
    if rem != 0:
        # Odd sum is trivially NO in Equal-Cardinality Partition (before constructing reduction)
        assert not exp_yes
        return "ODD_NO", 0
    data = build_reduction(a_list, alpha, 1, g_offsets=g_offsets, compute_pi=True)
    _, r, B0, _, _, _, _, _, _, eps, _, _, _, _, item_jobs, global_jobs, _, _, _, U, E_star, E_budget = data
    all_jobs = item_jobs + global_jobs
    slack = q_add((n * eps[0], eps[1]), (1, 1))
    min_yes_e = None
    min_no_e = None
    checked_subs = 0
    for k in range(U, 2 * n + 1):
        for idxs in combs(tuple(range(2 * n)), k):
            sub_jobs = [all_jobs[i] for i in idxs]
            e_val = yds_exact_energy(sub_jobs, alpha)
            checked_subs = checked_subs + 1
            # Identify if this subset is a valid ECP solution (all n G_j + r items summing to B0)
            sel_items = [i for i in idxs if i < n]
            sel_globs = [i for i in idxs if i >= n]
            is_sol = (len(sel_globs) == n and len(sel_items) == r and sum(a_list[i] for i in sel_items) == B0)
            if is_sol:
                assert q_cmp(e_val, (E_budget, 1)) <= 0, (a_list, alpha, idxs, e_val, E_budget)
                if min_yes_e is None or q_cmp(e_val, min_yes_e) < 0:
                    min_yes_e = e_val
            else:
                assert q_cmp(e_val, (E_budget, 1)) > 0, (a_list, alpha, idxs, e_val, E_budget)
                if min_no_e is None or q_cmp(e_val, min_no_e) < 0:
                    min_no_e = e_val
    assert checked_subs >= 1
    if exp_yes:
        assert min_yes_e is not None and q_cmp(min_yes_e, (E_budget, 1)) <= 0
    else:
        assert min_yes_e is None and min_no_e is not None and q_cmp(min_no_e, (E_budget, 1)) > 0
    # Compute integer floor ratio (min_no_e - E_star) / slack
    if min_no_e is not None:
        diff = q_sub(min_no_e, (E_star, 1))
        ratio_num = diff[0] * slack[1]
        ratio_den = diff[1] * slack[0]
        floor_ratio = floor_div(ratio_num, ratio_den)
        assert floor_ratio >= 1
    else:
        floor_ratio = 0
    return ("YES" if exp_yes else "NO"), floor_ratio


def suite2_yds_exact():
    # Instances requested (note [1,3,2,2] is YES since {1,3}={2,2}=4; odd-sum [1,2,3,5],[1,2,4,8] are NO)
    instances = [
        [1, 3, 2, 2],    # YES ({1,3}, {2,2})
        [5, 5, 5, 5],    # YES (all 6)
        [1, 1, 1, 99],   # NO
        [1, 2, 3, 5],    # NO (odd sum)
        [1, 2, 3, 4],    # YES ({1,4}, {2,3})
        [2, 5, 6, 9],    # YES ({2,9}, {5,6})
        [1, 2, 4, 8],    # NO (odd sum)
        [1, 4, 5, 8],    # YES ({1,8}, {4,5})
        [1, 1, 1, 3],    # NO (even sum)
        [0, 0, 0, 2],    # NO (zeros + even sum)
        [1, 100, 99, 2], # YES ({1,100})
        [1, 100, 97, 2], # NO (even sum, near miss)
        [1, 1],          # YES (n=2)
        [1, 3],          # NO (n=2)
    ]
    min_floor_ratio = None
    total_runs = 0
    for alpha in (2, 3, 4):
        for inp in instances:
            status, fr = check_yds_instance(inp, alpha)
            total_runs = total_runs + 1
            if status != "ODD_NO" and fr > 0:
                if min_floor_ratio is None or fr < min_floor_ratio:
                    min_floor_ratio = fr
    assert min_floor_ratio is not None and min_floor_ratio >= 1
    print("SUITE2_YDS_EXACT=PASS runs=" + str(total_runs) + " min_no_floor_ratio=" + str(min_floor_ratio))


def suite3_distinct_g():
    # N2: Perturbed distinct global jobs (offsets summing to 0)
    offsets4 = [0 - 2, 0 - 1, 1, 2]
    min_fr = None
    for alpha in (2, 3):
        for inp in ([1, 3, 2, 2], [1, 1, 1, 3]):
            _, fr = check_yds_instance(inp, alpha, g_offsets=offsets4)
            if min_fr is None or fr < min_fr:
                min_fr = fr
    assert min_fr is not None and min_fr >= 1
    print("SUITE3_DISTINCT_G=PASS runs=4 min_no_floor_ratio=" + str(min_fr))


def main():
    ast_self_audit()
    suite1_analytic()
    suite2_yds_exact()
    suite3_distinct_g()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
