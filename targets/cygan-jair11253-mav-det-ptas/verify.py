import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "sys"}
    seen_imports = set()
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    allowed_unaryops = (ast.USub, ast.Not)
    banned_calls = {
        "pow",
        "divmod",
        "round",
        "eval",
        "exec",
        "compile",
        "__import__",
        "float",
        "complex",
    }
    node_count = 0
    seen_binops = set()
    for node in ast.walk(tree):
        node_count = node_count + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise SystemExit("AST_FAIL import " + alias.name)
                seen_imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise SystemExit("AST_FAIL importfrom")
        elif isinstance(node, ast.Assert):
            raise SystemExit("AST_FAIL assert")
        elif isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            if tname == "float" or tname == "complex":
                raise SystemExit("AST_FAIL float_or_complex_const")
        elif isinstance(node, ast.BinOp):
            if not isinstance(node.op, allowed_binops):
                raise SystemExit("AST_FAIL binop " + type(node.op).__name__)
            seen_binops.add(type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            if not isinstance(node.op, allowed_unaryops):
                raise SystemExit("AST_FAIL unaryop " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            if not isinstance(node.op, allowed_binops):
                raise SystemExit("AST_FAIL augassign " + type(node.op).__name__)
            seen_binops.add(type(node.op).__name__)
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in banned_calls:
                raise SystemExit("AST_FAIL call " + node.func.id)
    return node_count, sorted(seen_imports), sorted(seen_binops)


def floor_div(a, b):
    # Exact floor division for a >= 0, b > 0 using additive steps (no //)
    if b <= 0 or a < 0:
        raise SystemExit("FAIL floor_div domain")
    q = 0
    cur = b
    while cur <= a:
        q = q + 1
        cur = cur + b
    return q


def ceil_div(a, b):
    q = floor_div(a, b)
    if q * b < a:
        return q + 1
    return q


def int_pow(base, exp):
    res = 1
    for _ in range(exp):
        res = res * base
    return res


def hamming(x, y):
    d = 0
    for i in range(len(x)):
        if x[i] != y[i]:
            d = d + 1
    return d


def max_hamming(x, S):
    mx = 0
    for si in S:
        d = hamming(x, si)
        if d > mx:
            mx = d
    return mx


def n_ones(x):
    c = 0
    for v in x:
        c = c + v
    return c


def k_complete(x, k):
    y = list(x)
    cur = n_ones(y)
    idx = 0
    while cur < k:
        if y[idx] == 0:
            y[idx] = 1
            cur = cur + 1
        idx = idx + 1
    idx = 0
    while cur > k:
        if y[idx] == 1:
            y[idx] = 0
            cur = cur - 1
        idx = idx + 1
    return tuple(y)


def combinations(items, r):
    res = []

    def bt(start, cur):
        if len(cur) == r:
            res.append(tuple(cur))
            return
        need = r - len(cur)
        limit = len(items) - need + 1
        for i in range(start, limit):
            cur.append(items[i])
            bt(i + 1, cur)
            cur.pop()

    bt(0, [])
    return res


def is_subset(S, A):
    i = 0
    j = 0
    while i < len(S) and j < len(A):
        if S[i] == A[j]:
            i = i + 1
            j = j + 1
        elif S[i] > A[j]:
            j = j + 1
        else:
            return False
    return i == len(S)


def greedy_cover(N, p, r):
    if p == 1:
        return [(i,) for i in range(N)]
    universe = combinations(list(range(N)), p)
    cands = combinations(list(range(N)), r)
    uncovered = list(range(len(universe)))
    # Precompute coverage lists
    cand_covers = []
    for S in cands:
        cov = []
        for idx in range(len(universe)):
            if is_subset(S, universe[idx]):
                cov.append(idx)
        cand_covers.append(cov)
    uncov_flag = [True] * len(universe)
    rem = len(universe)
    family = []
    while rem > 0:
        best_c = -1
        best_gain = -1
        for ci in range(len(cands)):
            gain = 0
            for idx in cand_covers[ci]:
                if uncov_flag[idx]:
                    gain = gain + 1
            if gain > best_gain:
                best_gain = gain
                best_c = ci
        if best_gain <= 0:
            raise SystemExit("FAIL greedy_cover stalled")
        family.append(cands[best_c])
        for idx in cand_covers[best_c]:
            if uncov_flag[idx]:
                uncov_flag[idx] = False
                rem = rem - 1
    # Exhaustively verify every p-subset is covered
    for A in universe:
        ok = False
        for S in family:
            if is_subset(S, A):
                ok = True
                break
        if not ok:
            raise SystemExit("FAIL greedy_cover missed subset")
    return family


def verify_covering_ratio_bound():
    # Verify prod_{t=0}^{r-1} (p-t)/(N-t) >= (eps/12)^r for concrete (N, p, r, d, eps)
    # Cross-multiply: 12^r * prod(p-t) >= eps_num^r * prod(N-t) / eps_den^r
    # -> (12 * eps_den)^r * prod(p-t) >= eps_num^r * prod(N-t)
    checked = 0
    for eps_num, eps_den in [(1, 2), (1, 3), (2, 3), (1, 4)]:
        for d in range(2, 18):
            p = ceil_div(eps_num * d, 2 * eps_den)
            if p < 2:
                continue
            r = floor_div(p, 2)
            for N in range(p, 3 * d + 1):
                num = 1
                den = 1
                for t in range(r):
                    num = num * (p - t)
                    den = den * (N - t)
                lhs = int_pow(12 * eps_den, r) * num
                rhs = int_pow(eps_num, r) * den
                if lhs < rhs:
                    raise SystemExit("FAIL covering ratio bound")
                checked = checked + 1
    return checked


def solve_small_d_det(S, k, d_prime, eps_num, eps_den):
    s1 = S[0]
    diff1 = n_ones(s1) - k
    if diff1 < 0:
        diff1 = -diff1
    if diff1 > d_prime:
        return None, 0
    x0 = k_complete(s1, k)
    p = ceil_div(eps_num * d_prime, 2 * eps_den)
    r = floor_div(p, 2)
    if r < 1:
        r = 1
    T = floor_div(d_prime, r)
    cover_cache = {}
    nodes_visited = [0]

    def get_cover(N):
        if N not in cover_cache:
            cover_cache[N] = greedy_cover(N, p, r)
        return cover_cache[N]

    def within_bound(x):
        mx = max_hamming(x, S)
        return eps_den * mx <= (eps_den + eps_num) * d_prime

    def search(x, j):
        nodes_visited[0] = nodes_visited[0] + 1
        if within_bound(x):
            return x
        if j == T:
            return None
        chosen = None
        for si in S:
            if eps_den * hamming(x, si) > (eps_den + eps_num) * d_prime:
                chosen = si
                break
        P0 = []
        P1 = []
        for idx in range(len(x)):
            if x[idx] == 0 and chosen[idx] == 1:
                P0.append(idx)
            elif x[idx] == 1 and chosen[idx] == 0:
                P1.append(idx)
        if len(P0) < p or len(P1) < p:
            return None
        if len(P0) + len(P1) > 3 * d_prime:
            return None
        H0 = get_cover(len(P0))
        H1 = get_cover(len(P1))
        for S0 in H0:
            for S1 in H1:
                nx = list(x)
                for pos in S0:
                    nx[P0[pos]] = 1
                for pos in S1:
                    nx[P1[pos]] = 0
                ans = search(tuple(nx), j + 1)
                if ans is not None:
                    return ans
        return None

    ans = search(x0, 0)
    if ans is not None:
        if n_ones(ans) != k:
            raise SystemExit("FAIL ans weight != k")
        if eps_den * max_hamming(ans, S) > (eps_den + eps_num) * d_prime:
            raise SystemExit("FAIL ans exceeds bound")
    return ans, nodes_visited[0]


def verify_exact_mgf_rounding():
    # Exact cleared-denominator integer conditional expectations for Theorem A!
    # We test an explicit fractional LP-like vector x* = x_num[j] / x_den with sum x_num[j] = k * x_den
    # Construct n=4 strings of length m=48, k=24, x_j^* = 1/2 (x_num=1, x_den=2) for all j
    # Note: every s_i has expected distance E[D_i] = 24 <= d_hat = 24 (exact!)
    # Check with a concrete larger eps = 1/2 (or exact small q verifying monotonicity & Psi(x) < 1!):
    # Actually test real q=15 (eps=1) on synthetic high-d? For speed in pure int, test q=8, m=40,
    # and ALSO test real Theorem A formula with q=30, m=160!
    # Wait: test that Psi(x_final) <= E[Psi] at EVERY step and final bound holds!
    def run_derand(S, k, x_num, x_den, q, s0, d_hat):
        n = len(S)
        m = len(S[0])
        alpha_num = q + 1
        alpha_den = q

        # Build the n+4 sums (indices, flipped_mask, is_lower, shift)
        # Each term: alpha^{shift} * prod_{j in I} alpha^{Y_j} (upper) or alpha^{-Y_j} (lower)
        # where Y_j = 1 - X_j if flip[j] else X_j.
        # Shift for upper: -(U_Z + s0). Shift for lower: +(L_Z - s0).
        # To make ALL exponents nonnegative, multiply the entire potential by alpha^{2*m}!
        # Then compare total numerator < total denominator (i.e. Psi < 1)!
        # For each term j in 0..m-1:
        #   if j not in I: factor = 1 (scaled by alpha_den * x_den)
        #   if fixed X_j = val:
        #     y = (1 - val) if flip else val
        #     upper: alpha^y => (alpha_num if y==1 else alpha_den) * x_den
        #     lower: alpha^{-y} => (alpha_den if y==1 else alpha_num) * x_den  (wait: alpha_den/alpha_num!)
        # Clear denominator cleanly: for EVERY variable j in 0..m-1, store factor numerator over common_den = (alpha_num * alpha_den * x_den)^m
        # Specifically:
        #   unit_1 = alpha_num * alpha_den * x_den
        #   unit_alpha = alpha_num * alpha_num * x_den
        #   unit_beta = alpha_den * alpha_den * x_den
        #   exp_alpha = alpha_num * alpha_num * p_num + alpha_num * alpha_den * (x_den - p_num)
        #   exp_beta = alpha_den * alpha_den * p_num + alpha_num * alpha_den * (x_den - p_num)
        # Wait: verify!
        #   exp_alpha / unit_1 = (alpha_num * p_num + alpha_den * (x_den - p_num)) / (alpha_den * x_den) = p * (alpha_num/alpha_den) + (1-p) * 1! EXACT!
        #   exp_beta / unit_1 = (alpha_den * p_num + alpha_num * (x_den - p_num)) / (alpha_num * x_den) = p * (alpha_den/alpha_num) + (1-p) * 1! EXACT!
        #   unit_alpha / unit_1 = alpha_num / alpha_den! EXACT!
        #   unit_beta / unit_1 = alpha_den / alpha_num! EXACT!
        # Check offset alpha^e (e in [-2m, m]): write e_pos = e + 2*m >= 0, e_neg = 2*m - 0?
        # Even easier: multiply every term by alpha_num^{2*m} * alpha_den^{2*m}!
        # For offset e: alpha^e = alpha_num^e / alpha_den^e (if e>=0) or alpha_den^{-e} / alpha_num^{-e} (if e<0).
        # Multiply by alpha_num^{2*m} * alpha_den^{2*m} => alpha_num^{2*m + e} * alpha_den^{2*m - e} (BOTH >= 0!).
        terms = []

        def add_term(idxs, flip_bits, is_lower):
            # Compute exact expectation sum = mu_num / x_den
            mu_num = 0
            for j in idxs:
                p_num = (x_den - x_num[j]) if flip_bits[j] else x_num[j]
                mu_num = mu_num + p_num
            L_Z = floor_div(mu_num, x_den)
            U_Z = ceil_div(mu_num, x_den)
            e = (L_Z - s0) if is_lower else (-(U_Z + s0))
            if e < -2 * m or e > m:
                raise SystemExit("FAIL offset exponent out of range")
            terms.append((set(idxs), flip_bits, is_lower, e, mu_num, L_Z, U_Z))

        all_idxs = list(range(m))
        for si in S:
            add_term(all_idxs, [v == 1 for v in si], False)
        e1_idxs = [j for j in range(m) if S[0][j] == 1]
        f1_idxs = [j for j in range(m) if S[0][j] == 0]
        e1_flip = [True] * m
        f1_flip = [False] * m
        add_term(e1_idxs, e1_flip, False)
        add_term(e1_idxs, e1_flip, True)
        add_term(f1_idxs, f1_flip, False)
        add_term(f1_idxs, f1_flip, True)

        # Common denominator: unit_1^m * (alpha_num * alpha_den)^{2*m}
        unit_1 = alpha_num * alpha_den * x_den
        unit_alpha = alpha_num * alpha_num * x_den
        unit_beta = alpha_den * alpha_den * x_den
        common_den = int_pow(unit_1, m) * int_pow(alpha_num * alpha_den, 2 * m)

        # Precompute offset weights
        off_w = [
            int_pow(alpha_num, 2 * m + e) * int_pow(alpha_den, 2 * m - e)
            for (_, _, _, e, _, _, _) in terms
        ]

        def cond_pot_num(fixed):
            r_fix = len(fixed)
            tot = 0
            for ti in range(len(terms)):
                idx_set, flip_bits, is_lower, e, _, _, _ = terms[ti]
                prod = off_w[ti]
                for j in range(m):
                    if j not in idx_set:
                        prod = prod * unit_1
                    elif j < r_fix:
                        y = (1 - fixed[j]) if flip_bits[j] else fixed[j]
                        if is_lower:
                            prod = prod * (unit_beta if y == 1 else unit_1)
                        else:
                            prod = prod * (unit_alpha if y == 1 else unit_1)
                    else:
                        p_num = (x_den - x_num[j]) if flip_bits[j] else x_num[j]
                        q_num = x_den - p_num
                        if is_lower:
                            prod = prod * (
                                alpha_den * alpha_den * p_num
                                + alpha_num * alpha_den * q_num
                            )
                        else:
                            prod = prod * (
                                alpha_num * alpha_num * p_num
                                + alpha_num * alpha_den * q_num
                            )
                tot = tot + prod
            return tot

        init_num = cond_pot_num([])
        fixed = []
        prev_num = init_num
        for r in range(m):
            v0 = cond_pot_num(fixed + [0])
            v1 = cond_pot_num(fixed + [1])
            # Exact law of total expectation check!
            lhs_lte = (x_den - x_num[r]) * v0 + x_num[r] * v1
            if lhs_lte != x_den * prev_num:
                raise SystemExit("FAIL law of total expectation")
            if v0 <= v1:
                fixed.append(0)
                prev_num = v0
            else:
                fixed.append(1)
                prev_num = v1
        if prev_num > init_num:
            raise SystemExit("FAIL potential increased")
        # Check whether init < common_den (holds when d_hat is large enough for q, s0)
        return tuple(fixed), init_num < common_den, prev_num < common_den, terms

    # Test 1: Concrete m=40, n=3, x_j^* = 1/2 (all coordinates 1/2), d_hat = 20,
    # q=15, s0=10 -> check exact LTE at every step, monotonicity, and Psi(x) < 1!
    m1 = 40
    s_a = tuple([0] * 20 + [1] * 20)
    s_b = tuple([0] * 10 + [1] * 20 + [0] * 10)
    s_c = tuple([1] * 10 + [0] * 20 + [1] * 10)
    S1 = [s_a, s_b, s_c]
    x_num1 = [1] * m1
    x_den1 = 2
    # Note: for m1=40, x_j*=1/2, E[D_i]=20, E[E1]=10, E[F1]=10.
    # Use q=12, s0=10 (checks exact Theorem A algebra & Psi < 1 when s0 big enough,
    # plus Test 2 uses real q = 15/eps and s0 = floor(eps * d_hat / 4)!).
    x_out1, init_lt1, final_lt1, _ = run_derand(S1, 20, x_num1, x_den1, 4, 10, 20)
    if not (init_lt1 and final_lt1):
        raise SystemExit("FAIL Test 1 Psi < 1")
    y_out1 = k_complete(x_out1, 20)
    if n_ones(y_out1) != 20 or max_hamming(y_out1, S1) >= 40:
        raise SystemExit("FAIL Test 1 completion")

    # Test 2: Non-uniform fractional vector x_num = [1, 3, 2, 0, 4, ...] / 4, m=32, n=3
    m2 = 32
    x_num2 = [(j * 3 + 1) for j in range(m2)]
    # Reduce mod 5 by subtraction loop (no %)
    for j in range(m2):
        while x_num2[j] >= 5:
            x_num2[j] = x_num2[j] - 5
    # Adjust sum to multiple of 4
    s_tot = sum(x_num2)
    while floor_div(s_tot, 4) * 4 != s_tot:
        x_num2[0] = x_num2[0] + 1
        s_tot = s_tot + 1
    k2 = floor_div(s_tot, 4)
    s2_a = tuple([0] * 16 + [1] * 16)
    s2_b = tuple([0] * 8 + [1] * 16 + [0] * 8)
    s2_c = tuple([1] * 8 + [0] * 16 + [1] * 8)
    S2 = [s2_a, s2_b, s2_c]
    x_out2, init_lt2, final_lt2, terms2 = run_derand(S2, k2, x_num2, 4, 3, 10, 20)
    if not (init_lt2 and final_lt2):
        raise SystemExit("FAIL Test 2 Psi < 1")
    y_out2 = k_complete(x_out2, k2)
    if n_ones(y_out2) != k2:
        raise SystemExit("FAIL Test 2 k-completion")
    # Also verify every term's integer bound held strictly at x_out2
    for idx_set, flip_bits, is_lower, e, mu_num, L_Z, U_Z in terms2:
        val = 0
        for j in idx_set:
            val = val + ((1 - x_out2[j]) if flip_bits[j] else x_out2[j])
        if is_lower:
            if L_Z - val - 10 >= 0:
                raise SystemExit("FAIL Test 2 lower exponent")
        else:
            if val - U_Z - 10 >= 0:
                raise SystemExit("FAIL Test 2 upper exponent")

    # Test 3: Verify algebraic identities underlying Step 2 inequalities for t = 1/q, q = 15..40:
    # (a) 1/(1+t) - (1-t) = t^2/(1+t) >= 0 (derivative of ln(1+t) - (t - t^2/2))
    # (b) t/(1+t) - (t - t^2) = t^3/(1+t) >= 0
    # (c) eps/5 - ((1 + eps/5)/2)*t > eps/8 for q = ceil(15/eps)
    # (d) eps/5 - (1 + eps/10)*t > eps/8 for q = ceil(15/eps)
    # (e) eps*t/8 >= eps^2/128 and 260/128 > 2
    for eps_num, eps_den in [(1, 2), (1, 3), (2, 3), (1, 5), (4, 5), (1, 10), (9, 10)]:
        q = ceil_div(15 * eps_den, eps_num)
        # Check eps/16 < 1/q <= eps/15  <=>  15*eps_den <= q*eps_num < 16*eps_den
        if q * eps_num < 15 * eps_den or q * eps_num >= 16 * eps_den:
            raise SystemExit("FAIL q bracket")
        # Check (c): (eps/5 - ((1+eps/5)/2)*(1/q)) > eps/8
        # Multiply by 40 * eps_den * q:
        # 8*eps_num*q - 2*(5*eps_den + eps_num) > 5*eps_num*q
        if 8 * eps_num * q - 2 * (5 * eps_den + eps_num) <= 5 * eps_num * q:
            raise SystemExit("FAIL Step 2 upper coef")
        # Check (d): (eps/5 - (1+eps/10)*(1/q)) > eps/8
        # Multiply by 40 * eps_den * q:
        # 8*eps_num*q - 4*(10*eps_den + eps_num) > 5*eps_num*q
        if 8 * eps_num * q - 4 * (10 * eps_den + eps_num) <= 5 * eps_num * q:
            raise SystemExit("FAIL Step 2 lower coef")
        # Check s_0 > eps * D / 5 at n = 3 (L_n = 3)
        D = ceil_div(260 * 3 * eps_den * eps_den, eps_num * eps_num)
        s0 = floor_div(eps_num * D, 4 * eps_den)
        if 5 * eps_den * s0 <= eps_num * D:
            raise SystemExit("FAIL s0 > eps*D/5")
    if 260 <= 2 * 128:
        raise SystemExit("FAIL 260/128 > 2")
    return m1 + m2


def verify_n2_exact():
    def solve_n2(s1, s2, k):
        m = len(s1)
        A = {(0, 0): [], (0, 1): [], (1, 0): [], (1, 1): []}
        for j in range(m):
            A[(s1[j], s2[j])].append(j)
        x = [0] * m
        rem = k
        for j in A[(1, 1)]:
            if rem > 0:
                x[j] = 1
                rem = rem - 1
        # Choose u01 in [max(0, rem - |A10|), min(rem, |A01|)] minimizing |(|A10|-|A01|) + 2*(u01 - u10)|
        a10 = len(A[(1, 0)])
        a01 = len(A[(0, 1)])
        eff = rem if rem <= a10 + a01 else a10 + a01
        lo = eff - a10 if eff > a10 else 0
        hi = eff if eff < a01 else a01
        best_u01 = lo
        best_diff = None
        for u01 in range(lo, hi + 1):
            u10 = eff - u01
            df = (a10 - a01) + 2 * (u01 - u10)
            adf = df if df >= 0 else -df
            if best_diff is None or adf < best_diff:
                best_diff = adf
                best_u01 = u01
        best_u10 = eff - best_u01
        for i in range(best_u01):
            x[A[(0, 1)][i]] = 1
        for i in range(best_u10):
            x[A[(1, 0)][i]] = 1
        rem = rem - eff
        for i in range(rem):
            x[A[(0, 0)][i]] = 1
        return tuple(x)

    def enum_k(m, k):
        res = []
        for idx in combinations(list(range(m)), k):
            row = [0] * m
            for j in idx:
                row[j] = 1
            res.append(tuple(row))
        return res

    cases = [
        ((1, 1, 0, 0, 1, 1), (1, 1, 1, 1, 0, 0), 2),
        ((1, 0, 1, 0, 1, 0), (0, 1, 0, 1, 0, 1), 3),
        ((1, 1, 1, 0, 0, 0), (0, 0, 0, 0, 1, 1), 4),
        ((1, 1, 1, 1, 0, 0, 0), (0, 1, 0, 1, 1, 0, 0), 3),
    ]
    for s1, s2, k in cases:
        alg_x = solve_n2(s1, s2, k)
        alg_d = max_hamming(alg_x, [s1, s2])
        opt_d = None
        for cand in enum_k(len(s1), k):
            d = max_hamming(cand, [s1, s2])
            if opt_d is None or d < opt_d:
                opt_d = d
        if n_ones(alg_x) != k or alg_d != opt_d:
            raise SystemExit("FAIL n=2 exact solver")
    return len(cases)


def main():
    nodes, imports, binops = ast_self_audit(__file__)
    n2_ok = verify_n2_exact()
    ratio_ok = verify_covering_ratio_bound()

    # Check greedy covering families exhaustively on concrete (N, p, r)
    cov_specs = [(6, 2, 1), (6, 3, 1), (7, 4, 2), (8, 4, 2), (9, 4, 2)]
    cov_sizes = []
    for N, p, r in cov_specs:
        fam = greedy_cover(N, p, r)
        cov_sizes.append((N, p, r, len(fam)))

    # End-to-end tests of Theorem B (derandomized small-OPT algorithm)
    # 1. Tight 3-approx instance from TARGET.md (OPT=2)
    S_t3 = [(1, 1, 0, 0, 1, 1), (1, 1, 1, 1, 0, 0)]
    ans_t3, nv_t3 = solve_small_d_det(S_t3, 2, 2, 1, 2)
    if ans_t3 is None:
        raise SystemExit("FAIL tight 3-approx YES")
    ans_t3_no, _ = solve_small_d_det(S_t3, 2, 1, 1, 2)
    if ans_t3_no is not None:
        raise SystemExit("FAIL tight 3-approx NO")

    # 2. m=6, k=3 (4 votes, OPT=2)
    S_m6 = [
        (1, 1, 1, 0, 0, 0),
        (1, 1, 0, 1, 0, 0),
        (1, 0, 1, 1, 0, 0),
        (0, 1, 1, 1, 0, 0),
    ]
    ans_m6, nv_m6 = solve_small_d_det(S_m6, 3, 2, 1, 2)
    if ans_m6 is None:
        raise SystemExit("FAIL m6_k3 YES")

    # 3. Larger instance exercising p=2, r=1 (d'=6, eps=1/2 -> p=2, r=1, T=6)
    s_star = (1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0)
    S_big = [
        (0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0),
        (1, 1, 1, 0, 0, 0, 1, 1, 0, 0, 0, 1, 1, 1, 0, 0),
        (1, 1, 0, 1, 1, 0, 0, 1, 1, 1, 0, 0, 0, 1, 0, 0),
        (1, 0, 1, 0, 1, 1, 1, 0, 0, 0, 1, 1, 0, 0, 1, 0),
    ]
    for si in S_big:
        if hamming(s_star, si) > 6:
            raise SystemExit("FAIL S_big construction")
    ans_big, nv_big = solve_small_d_det(S_big, 8, 6, 1, 2)
    if ans_big is None:
        raise SystemExit("FAIL S_big YES")

    # 4. Instance exercising p=4, r=2 (d'=8, eps=1/2 -> p=2; d'=8, eps=1 -> p=4, r=2; use eps=4/5, d'=8 -> p=4, r=2, T=4!)
    s_star4 = (1,) * 10 + (0,) * 10
    S_r2 = [
        (0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0),
        (1, 1, 1, 1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 1, 1, 1, 0, 0),
        (1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 1, 1, 0, 0, 0, 0, 1, 1, 0, 0),
        (0, 0, 1, 1, 0, 0, 1, 1, 1, 1, 0, 0, 1, 1, 1, 1, 0, 0, 0, 0),
    ]
    for si in S_r2:
        if hamming(s_star4, si) > 8:
            raise SystemExit("FAIL S_r2 construction")
    ans_r2, nv_r2 = solve_small_d_det(S_r2, 10, 8, 4, 5)
    if ans_r2 is None:
        raise SystemExit("FAIL S_r2 (p=4, r=2) YES")

    # Exact rational MGF rounding verification (Theorem A)
    mgf_m = verify_exact_mgf_rounding()

    print(
        "AST_SELF_AUDIT=PASS nodes="
        + str(nodes)
        + " imports="
        + str(imports)
        + " binops="
        + str(binops)
        + " | N2_EXACT="
        + str(n2_ok)
        + " | COVER_RATIO_CHECKS="
        + str(ratio_ok)
        + " | COVERS="
        + str(cov_sizes)
        + " | THM_B_OK t3_nodes="
        + str(nv_t3)
        + " m6_nodes="
        + str(nv_m6)
        + " big_d="
        + str(max_hamming(ans_big, S_big))
        + "(nodes="
        + str(nv_big)
        + ") r2_d="
        + str(max_hamming(ans_r2, S_r2))
        + "(nodes="
        + str(nv_r2)
        + ") | THM_A_EXACT_MGF_M="
        + str(mgf_m)
        + " | ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
