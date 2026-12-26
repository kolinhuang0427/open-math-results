import ast
import sys


# --- Pure exact-integer arithmetic helpers (no /, //, %, **, divmod, shifts, bitwise, floats) ---

def exact_divmod(a, b):
    """Return (q, r) with a = q*b + r, 0 <= r < b, for integers a >= 0, b > 0."""
    if a < 0 or b <= 0:
        raise ValueError("exact_divmod requires a >= 0, b > 0")
    if a < b:
        return 0, a
    pows_b = [b]
    pows_q = [1]
    while pows_b[-1] + pows_b[-1] <= a:
        pows_b.append(pows_b[-1] + pows_b[-1])
        pows_q.append(pows_q[-1] + pows_q[-1])
    q = 0
    r = a
    idx = len(pows_b) - 1
    while idx >= 0:
        if pows_b[idx] <= r:
            r = r - pows_b[idx]
            q = q + pows_q[idx]
        idx = idx - 1
    return q, r


def exact_div_signed(a, b):
    """Exact integer quotient for a divisible by b (b != 0)."""
    neg = False
    if a < 0:
        a = -a
        neg = not neg
    if b < 0:
        b = -b
        neg = not neg
    q, r = exact_divmod(a, b)
    if r != 0:
        raise ValueError("non-exact division")
    return -q if neg else q


def exact_gcd(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        _, r = exact_divmod(a, b)
        a, b = b, r
    return a


def exact_pow(base, exp):
    if exp < 0:
        raise ValueError("negative exponent")
    res = 1
    cur = base
    e = exp
    while e > 0:
        q, r = exact_divmod(e, 2)
        if r == 1:
            res = res * cur
        e = q
        if e > 0:
            cur = cur * cur
    return res


def fact(n):
    res = 1
    i = 2
    while i <= n:
        res = res * i
        i = i + 1
    return res


def comb(n, k):
    if k < 0 or k > n:
        return 0
    return exact_div_signed(fact(n), fact(k) * fact(n - k))


def q_norm(num, den):
    if den == 0:
        raise ValueError("zero denominator")
    if den < 0:
        num = -num
        den = -den
    if num == 0:
        return (0, 1)
    g = exact_gcd(num, den)
    return (exact_div_signed(num, g), exact_div_signed(den, g))


def q_add(a, b):
    return q_norm(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def q_sub(a, b):
    return q_norm(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def q_mul(a, b):
    return q_norm(a[0] * b[0], a[1] * b[1])


def q_div(a, b):
    return q_norm(a[0] * b[1], a[1] * b[0])


def q_abs(a):
    return (-a[0], a[1]) if a[0] < 0 else a


def q_ge(a, b):
    return a[0] * b[1] >= b[0] * a[1]


def q_le(a, b):
    return a[0] * b[1] <= b[0] * a[1]


# --- AST self-audit ---

def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    allowed_imports = {"ast", "sys"}
    banned_names = {
        "float", "complex", "Decimal", "Fraction", "divmod", "pow",
        "round", "eval", "exec", "compile", "__import__",
        "math", "fractions", "decimal",
    }
    banned_ops = (
        ast.Div, ast.FloorDiv, ast.Mod, ast.Pow,
        ast.LShift, ast.RShift, ast.BitOr, ast.BitXor, ast.BitAnd, ast.Invert,
    )
    node_count = 0
    for node in ast.walk(tree):
        node_count = node_count + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError("Disallowed import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("Disallowed ImportFrom")
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ in ("float", "complex"):
                raise AssertionError("Disallowed numeric constant")
        elif isinstance(node, banned_ops):
            raise AssertionError("Disallowed op: " + type(node).__name__)
        elif isinstance(node, ast.Name) and node.id in banned_names:
            raise AssertionError("Disallowed name: " + node.id)
    return node_count


# --- Partitions and set partitions ---

def int_partitions(n, max_part=None):
    if max_part is None:
        max_part = n
    if n == 0:
        return [()]
    res = []
    first = min(n, max_part)
    while first >= 1:
        for tail in int_partitions(n - first, first):
            res.append((first,) + tail)
        first = first - 1
    return res


def mult_prod_fact(lam):
    counts = {}
    for x in lam:
        counts[x] = counts.get(x, 0) + 1
    res = 1
    for v in counts.values():
        res = res * fact(v)
    return res


def set_partitions(elems):
    if not elems:
        return [()]
    head = elems[0]
    rest = set_partitions(elems[1:])
    res = []
    for sp in rest:
        res.append(((head,),) + sp)
        for i in range(len(sp)):
            new_block = (head,) + sp[i]
            res.append(sp[:i] + (new_block,) + sp[i + 1:])
    return res


def sp_refines(a, b):
    """Return True iff set partition a <= b (every block of a is inside a block of b)."""
    b_sets = [set(blk) for blk in b]
    for blk in a:
        s = set(blk)
        found = False
        for bs in b_sets:
            if s.issubset(bs):
                found = True
                break
        if not found:
            return False
    return True


def compute_mobius_hat0(ell):
    """Compute mu(hat0, sigma) directly from the lattice recursion on Pi_ell."""
    elems = tuple(range(ell))
    sps = set_partitions(elems)
    sps.sort(key=lambda sp: -len(sp))
    mu = {}
    for sigma in sps:
        if len(sigma) == ell:
            mu[sigma] = 1
        else:
            total = 0
            for tau in sps:
                if len(tau) > len(sigma) and sp_refines(tau, sigma):
                    total = total + mu[tau]
            mu[sigma] = -total
    return sps, mu


def cumulant_partition_formula(k, c_list):
    """Compute A_k = kappa_{2k} using Theorem 1's partition sum over rational c_list (1-indexed)."""
    total = (0, 1)
    f2k = fact(2 * k)
    for lam in int_partitions(k):
        ell = len(lam)
        denom = 1
        cprod = (1, 1)
        for part in lam:
            denom = denom * fact(2 * part)
            cprod = q_mul(cprod, c_list[part])
        num_coeff = f2k * fact(ell - 1)
        if exact_divmod(ell - 1, 2)[1] == 1:
            num_coeff = -num_coeff
        den_coeff = denom * mult_prod_fact(lam)
        total = q_add(total, q_mul((num_coeff, den_coeff), cprod))
    return total


def series_mul_trunc(a, b, max_deg):
    res = [(0, 1)] * (max_deg + 1)
    for i in range(max_deg + 1):
        if a[i][0] == 0:
            continue
        for j in range(max_deg + 1 - i):
            if b[j][0] == 0:
                continue
            res[i + j] = q_add(res[i + j], q_mul(a[i], b[j]))
    return res


def cumulant_fps_log(k, c_list):
    """Compute A_k = [t^{2k}/(2k)!] ln(1 + sum_{r=1}^k c_r t^{2r}/(2r)!)."""
    max_deg = k
    u = [(0, 1)] * (max_deg + 1)
    for r in range(1, k + 1):
        u[r] = q_div(c_list[r], (fact(2 * r), 1))
    cur = u[:]
    total = (0, 1)
    for m in range(1, k + 1):
        term = q_div(cur[k], (m, 1))
        if exact_divmod(m - 1, 2)[1] == 1:
            term = (-term[0], term[1])
        total = q_add(total, term)
        cur = series_mul_trunc(cur, u, max_deg)
    return q_mul(total, (fact(2 * k), 1))


# --- Check 1: Tangent numbers and even-p cumulants (q = 2, k = 1..6) ---

def check_tangent_and_even_cumulants():
    T = [0, 1]
    for j in range(1, 6):
        s = 0
        for r in range(1, j + 1):
            s = s + comb(2 * j, 2 * r - 1) * T[r] * T[j + 1 - r]
        T.append(s)
    expected_T = [0, 1, 2, 16, 272, 7936, 353792]
    assert T == expected_T, (T, expected_T)
    c_ones = [(1, 1)] * 7
    for k in range(1, 7):
        a_part = cumulant_partition_formula(k, c_ones)
        a_fps = cumulant_fps_log(k, c_ones)
        sign = 1 if exact_divmod(k - 1, 2)[1] == 0 else -1
        expected = (sign * T[k], 1)
        assert a_part == expected, (k, a_part, expected)
        assert a_fps == expected, (k, a_fps, expected)
    print("TANGENT_EVEN_CUMULANTS_OK k=1..6 values=" + str(T[1:]))


# --- Check 2: Mobius inversion, symbolic decomposition, and exact sign enumeration ---

def poly_add(p1, p2):
    res = dict(p1)
    for mon, coeff in p2.items():
        val = q_add(res.get(mon, (0, 1)), coeff)
        if val[0] == 0:
            res.pop(mon, None)
        else:
            res[mon] = val
    return res


def moment_poly_in_power_sums(k, c_list):
    """Express E[Z^{2k}] as a rational polynomial in (p_1, ..., p_k) via Pi_ell Mobius inversion."""
    poly = {}
    f2k = fact(2 * k)
    for lam in int_partitions(k):
        ell = len(lam)
        denom = 1
        cprod = (1, 1)
        for part in lam:
            denom = denom * fact(2 * part)
            cprod = q_mul(cprod, c_list[part])
        outer = q_mul((f2k, denom * mult_prod_fact(lam)), cprod)
        sps, mu = compute_mobius_hat0(ell)
        # Verify closed-form product formula for every sigma in Pi_ell
        for sigma in sps:
            prod_mu = 1
            for blk in sigma:
                bsz = len(blk)
                sgn = 1 if exact_divmod(bsz - 1, 2)[1] == 0 else -1
                prod_mu = prod_mu * sgn * fact(bsz - 1)
            assert mu[sigma] == prod_mu, (ell, sigma, mu[sigma], prod_mu)
            block_sums = []
            for blk in sigma:
                bs = 0
                for idx in blk:
                    bs = bs + lam[idx]
                block_sums.append(bs)
            block_sums.sort(reverse=True)
            mon = tuple(block_sums)
            poly = poly_add(poly, {mon: q_mul(outer, (mu[sigma], 1))})
    return poly


def eval_power_sum_poly(poly, y_list):
    max_r = 0
    for mon in poly:
        for r in mon:
            if r > max_r:
                max_r = r
    ps = [(0, 1)]
    for r in range(1, max_r + 1):
        s = (0, 1)
        for y in y_list:
            yr = (exact_pow(y[0], r), exact_pow(y[1], r))
            s = q_add(s, yr)
        ps.append(s)
    total = (0, 1)
    for mon, coeff in poly.items():
        term = coeff
        for r in mon:
            term = q_mul(term, ps[r])
        total = q_add(total, term)
    return total


def brute_expectation_Z_2k(k, y_list, c_list, sign_vecs):
    """Exact E[Z^{2k}] over given sign_vecs and independent X_i with E[X_i^{2r}] = c_r y_i^r."""
    n = len(y_list)
    total_signs = len(sign_vecs)
    # Sum over tuples of indices in [0..n-1] of length 2k would be slow; use multinomial expansion per sign vector.
    # For each integer tuple (e_0, ..., e_{n-1}) with sum e_i = 2k, group by odd/even e_i.
    def gen_comps(pos, rem, cur):
        if pos == n - 1:
            cur.append(rem)
            yield tuple(cur)
            cur.pop()
            return
        for e in range(rem + 1):
            cur.append(e)
            for t in gen_comps(pos + 1, rem - e, cur):
                yield t
            cur.pop()

    # Exact symmetric distribution assumption: E[X_i^odd] = 0, E[X_i^{2r}] = c_r y_i^r.
    total = (0, 1)
    f2k = fact(2 * k)
    for comp in gen_comps(0, 2 * k, []):
        all_even = True
        denom = 1
        x_exp = (1, 1)
        for i in range(n):
            e = comp[i]
            q_e, r_e = exact_divmod(e, 2)
            if r_e == 1:
                all_even = False
                break
            denom = denom * fact(e)
            if q_e >= 1:
                yr = (exact_pow(y_list[i][0], q_e), exact_pow(y_list[i][1], q_e))
                x_exp = q_mul(x_exp, q_mul(c_list[q_e], yr))
        if not all_even:
            continue
        # Evaluate E[prod sigma_i^{e_i}] over sign_vecs (always 1 when all e_i even, check anyway)
        s_sum = 0
        for sv in sign_vecs:
            prod_s = 1
            for i in range(n):
                if comp[i] > 0:
                    prod_s = prod_s * exact_pow(sv[i], comp[i])
            s_sum = s_sum + prod_s
        term = q_mul((f2k, denom), q_mul((s_sum, total_signs), x_exp))
        total = q_add(total, term)
    return total


def all_sign_vecs(n):
    vecs = [()]
    for _ in range(n):
        nxt = []
        for v in vecs:
            nxt.append(v + (1,))
            nxt.append(v + (-1,))
        vecs = nxt
    return vecs


def even_parity_sign_vecs(n):
    res = []
    for v in all_sign_vecs(n):
        negs = 0
        for x in v:
            if x == -1:
                negs = negs + 1
        if exact_divmod(negs, 2)[1] == 0:
            res.append(v)
    return res


def check_sign_moment_4wise_sharpness():
    """Verify even-parity vectors in {-1,+1}^5 are 4-wise independent but NOT 5-wise."""
    sv5 = even_parity_sign_vecs(5)
    assert len(sv5) == 16
    # Check all products of size 1..4 vanish
    for mask in range(1, 32):
        bits = []
        tmp = mask
        for i in range(5):
            q, r = exact_divmod(tmp, 2)
            if r == 1:
                bits.append(i)
            tmp = q
        s = 0
        for v in sv5:
            p = 1
            for idx in bits:
                p = p * v[idx]
            s = s + p
        if len(bits) <= 4:
            assert s == 0, (bits, s)
        else:
            assert s == 16, (bits, s)


def brute_direct_Z_2k_even_p(k, a_minus_b, sign_vecs):
    """Literally compute avg_sigma (sum_i sigma_i (a_i - b_i))^{2k} with zero expansion shortcuts."""
    total = 0
    for sv in sign_vecs:
        z = 0
        for i in range(len(a_minus_b)):
            z = z + sv[i] * a_minus_b[i]
        total = total + exact_pow(z, 2 * k)
    return q_norm(total, len(sign_vecs))


def check_mobius_and_moment_polys():
    check_sign_moment_4wise_sharpness()
    # Check Mobius inversion & symbolic vs direct sum for k = 1..4
    diffs_5 = [2, -3, 1, 4, -2]
    y_5 = [(d * d, 1) for d in diffs_5]
    sv5_even = even_parity_sign_vecs(5)
    c_ones = [(1, 1)] * 5
    for k in range(1, 5):
        poly = moment_poly_in_power_sums(k, c_ones)
        expected_A = cumulant_fps_log(k, c_ones)
        assert poly[(k,)] == expected_A, (k, poly[(k,)], expected_A)
        for mon in poly:
            assert sum(mon) == k
            if mon != (k,):
                assert len(mon) >= 2 and max(mon) < k
        if k <= 2:
            # 4-wise independent family matches k=1,2 exactly!
            lhs = brute_direct_Z_2k_even_p(k, diffs_5, sv5_even)
            rhs = eval_power_sum_poly(poly, y_5)
            assert lhs == rhs, (k, lhs, rhs)
        # Full {-1,+1}^4 matches k=1..4 exactly!
        diffs_4 = [2, -3, 1, 5]
        y_4 = [(d * d, 1) for d in diffs_4]
        lhs_full = brute_direct_Z_2k_even_p(k, diffs_4, all_sign_vecs(4))
        rhs_full = eval_power_sum_poly(poly, y_4)
        assert lhs_full == rhs_full, (k, lhs_full, rhs_full)
    # Check diluted non-unit moments c'_r = beta^{-(r-1)} * theta_r for k = 2, 3, 4
    beta = (1, 16)
    theta = [(1, 1), (1, 1), (7, 3), (11, 2), (17, 3)]
    c_dil = [(1, 1)]
    for r in range(1, 5):
        inv_b = exact_pow(16, r - 1)
        c_dil.append(q_mul((inv_b, 1), theta[r]))
    y_small = [(2, 1), (3, 1), (5, 1)]
    sv3 = all_sign_vecs(3)
    for k in (2, 3, 4):
        poly_d = moment_poly_in_power_sums(k, c_dil)
        assert poly_d[(k,)] == cumulant_fps_log(k, c_dil)
        assert poly_d[(k,)] == cumulant_partition_formula(k, c_dil)
        # Test exact match with actual Bernoulli(1/16)-diluted X_i = sigma_i * 4 * B_i * W_i for k=2,3!
        if k in (2, 3):
            lhs_e = brute_expectation_Z_2k(k, y_small, c_dil, sv3)
            rhs_e = eval_power_sum_poly(poly_d, y_small)
            assert lhs_e == rhs_e, (k, lhs_e, rhs_e)
    # Explicit direct check for k=2, n=3 with real discrete Bernoulli(1/4) * uniform {-1,+1} * two-point |W|
    # Choose W with Pr(W=1)=3/4, Pr(W=sqrt(2))? Use integer W: Pr(W=1)=3/4, Pr(W=2)=1/4 => E[W^2]=7/4, E[W^4]=19/4,
    # normalize conceptually by E[W^2], here set theta_1=1, theta_2 = (19/4)/(7/4)^2 = 76/49, theta_3 = (67/4)/(7/4)^3.
    # For unnormalized c'_r = beta^{-(r-1)} E[W^{2r}] / E[W^2]^r, verify with c_1 = 7/4, c_2 = 19/4 scaled by beta=1/4:
    # Let B in {0,1} w.p. 1/4, W in {+1,-1} w.p. 3/8 each and {+2,-2} w.p. 1/8 each. Then X = B*W has E[X^2]=7/16, E[X^4]=19/16.
    # So theta_2 = (19/16)/(7/16)^2 = 304/49; check exact discrete sum for y_i=1, n=3!
    sv_b = []
    # Distribution of a single X_i = B_i * W_i: (0, prob 3/4), (+1, 3/32), (-1, 3/32), (+2, 1/32), (-2, 1/32)
    dist = [(0, 24), (1, 3), (-1, 3), (2, 1), (-2, 1)]  # denominator 32
    direct_z4 = 0
    for v1, w1 in dist:
        for v2, w2 in dist:
            for v3, w3 in dist:
                z = v1 + v2 + v3
                direct_z4 = direct_z4 + w1 * w2 * w3 * exact_pow(z, 4)
    # Divide by 32^3 and normalize by (E[X^2])^2 = (7/16)^2
    e_z4_norm = q_div((direct_z4, exact_pow(32, 3)), q_mul((7, 16), (7, 16)))
    poly_bern = moment_poly_in_power_sums(2, [(1, 1), (1, 1), (304, 49)])
    assert e_z4_norm == eval_power_sum_poly(poly_bern, [(1, 1), (1, 1), (1, 1)])
    print("MOBIUS_MOMENT_POLYS_OK k=1..4 direct_4wise_n5=True diluted_bern_n3=True")


# --- Check 3: Dilution domination bound (Lemma 2') and L_1 bound S_r <= L_k ---

def check_dilution_and_L1_bounds():
    for k in range(2, 6):
        # Verify p(k) <= 2^{k-1}
        assert len(int_partitions(k)) <= exact_pow(2, k - 1)
        for Cq in (2, 5, 10):
            bound = 8 * exact_pow(4, k) * fact(2 * k) * fact(k - 1) * exact_pow(Cq, 2 * k)
            b = 0
            p2 = 1
            while p2 < bound:
                p2 = p2 + p2
                b = b + 1
            beta = (1, p2)
            # Adversarial worst-case: theta_k = 1/4 (minimal), theta_r = 2 * Cq^{2r} for 2 <= r < k (maximal)
            theta_adv = [(1, 1), (1, 1)]
            for r in range(2, k):
                theta_adv.append((2 * exact_pow(Cq, 2 * r), 1))
            theta_adv.append((1, 4))
            c_adv = [(1, 1)]
            for r in range(1, k + 1):
                c_adv.append(q_mul((exact_pow(p2, r - 1), 1), theta_adv[r]))
                if r >= 2:
                    assert q_ge(c_adv[r], (1, 1))
            A_k = cumulant_partition_formula(k, c_adv)
            target = q_mul((1, 8), (exact_pow(p2, k - 1), 1))
            assert q_ge(A_k, target), (k, Cq, A_k, target)
            # Also check for all intermediate r = 2..k-1
            for r in range(2, k):
                A_r = cumulant_partition_formula(r, c_adv[:r + 1])
                target_r = q_mul((1, 8), (exact_pow(p2, r - 1), 1))
                assert q_ge(A_r, target_r), (k, r, Cq, A_r, target_r)
            # Check L_1 norm bound S_r <= L_k for k <= 4
            if k <= 4:
                M_star = 2 * p2 * exact_pow(Cq, 2 * k)
                L_k = exact_pow(2, k) * exact_pow(k, k) * fact(k - 1) * fact(2 * k) * exact_pow(M_star, k)
                for r in range(2, k + 1):
                    poly = moment_poly_in_power_sums(r, c_adv[:r + 1])
                    S_r = (0, 1)
                    for mon, coeff in poly.items():
                        if mon != (r,):
                            S_r = q_add(S_r, q_abs(coeff))
                    assert q_le(S_r, (L_k, 1)), (k, r, Cq, S_r, L_k)
    print("DILUTION_DOMINATION_AND_L1_OK k=2..5 Cq=(2,5,10) all_passed=True")


# --- Check 4: Multinomial inequality (k = 1..6) ---

def check_multinomial_inequality():
    checked = 0
    for m in range(1, 7):
        f2m = fact(2 * m)
        fm = fact(m)
        for lam in int_partitions(m):
            den2 = 1
            den1 = 1
            for part in lam:
                den2 = den2 * fact(2 * part)
                den1 = den1 * fact(part)
            lhs = exact_div_signed(f2m, den2)
            rhs = exact_div_signed(fm, den1)
            assert lhs >= rhs, (m, lam, lhs, rhs)
            checked = checked + 1
    print("MULTINOMIAL_INEQUALITY_OK m=1..6 partitions=" + str(checked))


# --- Check 5: Fong-Strauss parameter init, discrepancy pi, homogeneity, periodicity, upper/lower bounds ---

def build_uv(alpha, beta):
    """Build power-of-2 (u, v) with alpha/beta = q/2, u >= 2, v - u >= 25."""
    a, b = alpha, beta
    if a == 1:
        a = 2
        b = b + b
    v = exact_pow(2, b - 1) + exact_pow(2, a - 1)
    u = exact_pow(2, b - 1) - exact_pow(2, a - 1)
    while v - u < 25:
        v, u = v * v + u * u, 2 * u * v
        a = a + a
        b = b + b
    assert u + v == exact_pow(2, b)
    assert v - u == exact_pow(2, a)
    assert u >= 2 and v - u >= 25
    return u, v, a, b


def pi1_string(u, v):
    return [1] * u + [-1] * v


def d_fast_prefix(u, v, C):
    """Exact base-(u+v) computation of d(0, C) = sum_{j=0}^{C-1} pi_j."""
    if C == 0:
        return 0
    base = u + v
    delta = -(v - u)
    p1 = pi1_string(u, v)
    prefix_sums = [0]
    for ch in p1:
        prefix_sums.append(prefix_sums[-1] + ch)
    digits = []
    tmp = C
    while tmp > 0:
        q, r = exact_divmod(tmp, base)
        digits.append(r)
        tmp = q
    total = 0
    sign = 1
    j = len(digits) - 1
    while j >= 0:
        dj = digits[j]
        total = total + sign * prefix_sums[dj] * exact_pow(delta, j)
        sign = sign * p1[dj]
        j = j - 1
    return total


def d_fast(u, v, a, b):
    return d_fast_prefix(u, v, b) - d_fast_prefix(u, v, a)


def check_discrepancy_pi():
    # 1. Parameter init for rational q in {1, 4/3, 3/2, 5/3, 7/4} -> q/2 in {1/2, 2/3, 3/4, 5/6, 7/8}
    for alpha, beta in [(1, 2), (2, 3), (3, 4), (5, 6), (7, 8)]:
        u, v, a, b = build_uv(alpha, beta)
        assert a * beta == alpha * b
        # Check Lemma 6 arithmetic steps for v - u >= 25
        assert 12 * 2 <= v - u - 1
        assert 8 * 3 <= v - u - 1
        assert 2 * (v - 2) >= u + v
    # 2. Exact brute-force pi^(4) for (u=1, v=3), length 256
    u, v = 1, 3
    seq = pi1_string(u, v)
    for _ in range(3):
        nxt = []
        for _ in range(u):
            nxt.extend(seq)
        for _ in range(v):
            nxt.extend([-x for x in seq])
        seq = nxt
    assert len(seq) == 256
    pref = [0]
    for x in seq:
        pref.append(pref[-1] + x)
    for C in range(257):
        assert d_fast_prefix(u, v, C) == pref[C]
    # 3. Exact brute-force pi^(2) for (u=2, v=27), length 841, checking homogeneity, periodicity, upper & Lemma 6 lower bounds!
    u, v = 2, 27
    seq = pi1_string(u, v)
    nxt = []
    for _ in range(u):
        nxt.extend(seq)
    for _ in range(v):
        nxt.extend([-x for x in seq])
    seq = nxt
    assert len(seq) == 841
    pref = [0]
    for x in seq:
        pref.append(pref[-1] + x)
    for C in range(842):
        assert d_fast_prefix(u, v, C) == pref[C]
    # Homogeneity on all a <= b <= 29
    for a in range(30):
        for b in range(a, 30):
            assert d_fast(u, v, 29 * a, 29 * b) == -(v - u) * d_fast(u, v, a, b)
    # Periodicity on all a <= b <= 29 and x in 1..28
    for x in range(1, 29):
        for a in range(30):
            for b in range(a, 30):
                d0 = d_fast(u, v, a, b)
                dx = d_fast(u, v, a + 29 * x, b + 29 * x)
                assert d0 == dx or d0 == -dx
    # Concrete demonstration that a - a' can equal u + v - 1 = 28 > v = 27 in Lemma 6:
    a_ex = 2 * 29 + 28
    a_prime = 2 * 29
    assert a_ex - a_prime == u + v - 1 > v
    # Check Lemma 6 lower bound on S_{0,0} and S_{1,0} for (u=96, v=160) (q = 3/2, a'=12, b'=16, so q/2 = 3/4)
    u3, v3, a3, b3 = build_uv(3, 4)
    assert (u3, v3, a3, b3) == (96, 160, 6, 8)
    base = u3 + v3  # 256
    c2 = 3 * u3 + 3 * v3
    # S_{0,0}: (96, 256)
    val = d_fast(u3, v3, u3, base)
    assert val == -v3
    assert exact_pow(2 * (-val), 4) >= exact_pow(v3, 3)  # |d| >= (1/2) (b-a)^{3/4}
    # Sample pairs across S_{1,0}: a in [96*256, 97*256), b in (255*256, 256*256]
    s10_checked = 0
    for a_off in (0, 1, 127, 255):
        for b_off in (1, 128, 255, 256):
            aa = u3 * base + a_off
            bb = (base - 1) * base + b_off
            dv = d_fast(u3, v3, aa, bb)
            ad = -dv if dv < 0 else dv
            diff = bb - aa
            assert exact_pow(2 * ad, 4) >= exact_pow(diff, 3)
            assert exact_pow(ad, 4) <= exact_pow(c2, 4) * exact_pow(diff, 3)
            s10_checked = s10_checked + 1
    # Verify exact identity for (a=0, b=0) zero-centering
    assert d_fast(u3, v3, 12345, 12345) == 0
    print("DISCREPANCY_PI_OK uv_2_27_len=841 uv_96_160_s10_checked=" + str(s10_checked))


def main():
    nodes = ast_self_audit(__file__)
    print("AST_SELF_AUDIT=PASS nodes=" + str(nodes))
    check_tangent_and_even_cumulants()
    check_mobius_and_moment_polys()
    check_dilution_and_L1_bounds()
    check_multinomial_inequality()
    check_discrepancy_pi()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
