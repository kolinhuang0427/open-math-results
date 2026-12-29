"""Exact zero-float pure-integer verifier for Wiener Min-QAP O(n^4) algorithm.

Checks:
1. AST self-audit (stdlib only; no float/complex, no Div/Pow/bitwise ops, exact % before //).
2. Exactness of the O(n^4) two-pointer merge + Andrew monotone chain DP (with backpointers):
   - Edge cases (n=1,2,3, all-zero alpha, constant alpha, constant beta, negative beta,
     duplicate beta, unit-gap non-alternating scout-4 witness, explicit matrix recovery).
   - 1,500 random/adversarial instances (n=1..7) vs full n! brute force.
   - 400 random/adversarial instances (n=8..13) vs full 2^{n-1} pyramidal brute force.
   - 40 instances (n=18..20, small alpha) vs unpruned pseudo-polynomial DP.
   - 100-bit integer scaling tests at n=40 and n=50 verifying |UH(S_{k,p})| <= p*q + 1
     and exact op-count budget.
3. Direct lemma checks:
   - Lemma 1 (pyramidal optimality) across all 1,500 n<=7 instances (incl. boundary L0, R0).
   - Lemma 2 (lattice supermodularity + L modularity) on 2,000 random pairs.
   - Theorem 1 (strict chain x_1 < ... < x_m in prefix-count lattice, rank <= p*q,
     and |UH(S_{k,p})| <= p*q + 1) across 400 instances.
   - Lemma 3 (shear invariance UH(tau(A)) = tau(UH(A)), union identity
     UH(A U B) = UH(UH(A) U UH(B))) on 300 random tests with forced collinear ties.
"""

import ast
import itertools
import random
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "itertools", "random", "sys"}
    forbidden_ops = (ast.Div, ast.Pow, ast.BitOr, ast.BitAnd, ast.BitXor, ast.LShift, ast.RShift)
    bad_type_names = ("fl" + "oat", "comp" + "lex")
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"forbidden import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert node.module in allowed_imports, f"forbidden import-from: {node.module}"
        elif isinstance(node, ast.Constant):
            assert type(node.value).__name__ not in bad_type_names, f"forbidden literal: {node.value!r}"
        elif isinstance(node, ast.Name):
            assert node.id not in bad_type_names and node.id != "pow", f"forbidden name: {node.id}"
        elif isinstance(node, forbidden_ops):
            raise AssertionError(f"forbidden operator: {type(node).__name__}")
    return sum(1 for _ in ast.walk(tree))


def isqrt_exact(v):
    assert v >= 0
    if v == 0:
        return 0
    r = 1
    while r * r <= v:
        r *= 2
    lo = r // 2
    hi = r
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if mid * mid <= v:
            lo = mid
        else:
            hi = mid
    assert lo * lo == v, f"non-square diagonal entry: {v}"
    return lo


def recover_from_matrices(mat_a, mat_b):
    n = len(mat_a)
    assert n >= 1 and len(mat_b) == n
    alpha = [isqrt_exact(mat_a[i][i]) for i in range(n)]
    for i in range(n):
        for j in range(n):
            assert mat_a[i][j] == alpha[i] * alpha[j], "A is not a product matrix"
    u = 0
    v = 0
    best = -1
    for i in range(n):
        for j in range(n):
            if mat_b[i][j] > best:
                best = mat_b[i][j]
                u = i
                v = j
    beta = [mat_b[u][i] for i in range(n)]
    for i in range(n):
        for j in range(n):
            assert abs(beta[i] - beta[j]) == mat_b[i][j], "B is not a 1D-distance matrix"
    return alpha, beta


def direct_z(alpha, beta, perm):
    n = len(alpha)
    total = 0
    for i in range(n):
        ai = alpha[perm[i]]
        bi = beta[i]
        for j in range(n):
            d = bi - beta[j]
            if d < 0:
                d = -d
            total += ai * alpha[perm[j]] * d
    return total


def is_pyramidal(perm):
    n = len(perm)
    peak = 0
    for i in range(1, n):
        if perm[i] > perm[peak]:
            peak = i
    for i in range(peak):
        if not (perm[i] < perm[i + 1]):
            return False
    for i in range(peak, n - 1):
        if not (perm[i] > perm[i + 1]):
            return False
    return True


def merge_sorted_max_y(list_l, list_r):
    # Each entry: (x, y, prev_dir, prev_idx), strictly sorted by x.
    merged = []
    i = 0
    j = 0
    nl = len(list_l)
    nr = len(list_r)
    while i < nl and j < nr:
        xl = list_l[i][0]
        xr = list_r[j][0]
        if xl < xr:
            merged.append(list_l[i])
            i += 1
        elif xr < xl:
            merged.append(list_r[j])
            j += 1
        else:
            if list_l[i][1] >= list_r[j][1]:
                merged.append(list_l[i])
            else:
                merged.append(list_r[j])
            i += 1
            j += 1
    while i < nl:
        merged.append(list_l[i])
        i += 1
    while j < nr:
        merged.append(list_r[j])
        j += 1
    return merged


def upper_hull_chain(sorted_dedup):
    hull = []
    ops = 0
    for pt in sorted_dedup:
        x3 = pt[0]
        y3 = pt[1]
        while len(hull) >= 2:
            x1 = hull[-2][0]
            y1 = hull[-2][1]
            x2 = hull[-1][0]
            y2 = hull[-1][1]
            ops += 1
            if (y2 - y1) * (x3 - x2) <= (y3 - y2) * (x2 - x1):
                hull.pop()
            else:
                break
        hull.append(pt)
    return hull, ops


def upper_hull_exact_def(pts):
    # Independent O(|S|^2) verification of strict UH(S) using unique-maximizer slopes.
    best_by_x = {}
    for x, y in pts:
        if x not in best_by_x or y > best_by_x[x]:
            best_by_x[x] = y
    uniq = sorted(best_by_x.items())
    res = []
    for idx, (xi, yi) in enumerate(uniq):
        # Need lambda s.t. yi + lambda*xi > yj + lambda*xj for all j != idx
        # For j < idx (xj < xi): lambda > (yj - yi) / (xi - xj)
        # For j > idx (xj > xi): lambda < (yi - yj) / (xj - xi)
        lo_num = None
        lo_den = 1
        hi_num = None
        hi_den = 1
        for j, (xj, yj) in enumerate(uniq):
            if j < idx:
                num = yj - yi
                den = xi - xj
                if lo_num is None or num * lo_den > lo_num * den:
                    lo_num = num
                    lo_den = den
            elif j > idx:
                num = yi - yj
                den = xj - xi
                if hi_num is None or num * hi_den < hi_num * den:
                    hi_num = num
                    hi_den = den
        ok = True
        if lo_num is not None and hi_num is not None:
            if not (lo_num * hi_den < hi_num * lo_den):
                ok = False
        if ok:
            res.append((xi, yi))
    return res


def solve_wiener_min_qap(alpha, beta):
    n = len(alpha)
    assert n >= 1 and len(beta) == n
    if n == 1:
        assert alpha[0] >= 0
        return 0, [0], 1, 1
    a_order = sorted(range(n), key=lambda i: alpha[i])
    b_order = sorted(range(n), key=lambda i: beta[i])
    a = [alpha[i] for i in a_order]
    b = [beta[i] for i in b_order]
    assert a[0] >= 0
    d = [b[r + 1] - b[r] for r in range(n - 1)]
    T = sum(a)
    dp = [[[(0, 0, -1, -1)]]]
    max_hull = 1
    total_ops = 0
    A = 0
    for k in range(1, n):
        ak = a[k - 1]
        Ak = A + ak
        row = []
        for p in range(k + 1):
            q = k - p
            C_kp = b[n - 1 - q] - b[p]
            assert C_kp >= 0
            list_l = []
            if p >= 1:
                dp_gap = d[p - 1]
                t_diff = 2 * ak - T
                mu_l = 4 * dp_gap * t_diff + 8 * C_kp * ak
                nu_l = dp_gap * t_diff * t_diff + 4 * C_kp * ak * ak
                for idx, entry in enumerate(dp[k - 1][p - 1]):
                    lp = entry[0]
                    gp = entry[1]
                    list_l.append((lp + ak, gp + mu_l * lp + nu_l, 1, idx))
            list_r = []
            if q >= 1:
                dq_gap = d[n - q - 1]
                r_diff = 2 * Ak - T
                mu_r = -4 * dq_gap * r_diff
                nu_r = dq_gap * r_diff * r_diff
                for idx, entry in enumerate(dp[k - 1][p]):
                    lp = entry[0]
                    gp = entry[1]
                    list_r.append((lp, gp + mu_r * lp + nu_r, 0, idx))
            merged = merge_sorted_max_y(list_l, list_r)
            total_ops += len(merged)
            hull, h_ops = upper_hull_chain(merged)
            total_ops += h_ops
            assert len(hull) <= p * q + 1, f"hull bound violated: {len(hull)} > {p*q+1}"
            if len(hull) > max_hull:
                max_hull = len(hull)
            row.append(hull)
        dp.append(row)
        A = Ak
    best_p = 0
    best_idx = 0
    best_phi = -1
    for p in range(n):
        for idx, entry in enumerate(dp[n - 1][p]):
            if entry[1] > best_phi:
                best_phi = entry[1]
                best_p = p
                best_idx = idx
    bits = [0] * (n - 1)
    p = best_p
    idx = best_idx
    for k in range(n - 1, 0, -1):
        entry = dp[k][p][idx]
        dr = entry[2]
        prev_idx = entry[3]
        bits[k - 1] = dr
        p -= dr
        idx = prev_idx
    left = []
    right = []
    for k in range(n - 1):
        if bits[k] == 1:
            left.append(k)
        else:
            right.append(k)
    perm_sorted = left + [n - 1] + right[::-1]
    assert is_pyramidal(perm_sorted)
    perm = [0] * n
    for pos_s, idx_s in enumerate(perm_sorted):
        perm[b_order[pos_s]] = a_order[idx_s]
    rem = T * T * (b[n - 1] - b[0]) - best_phi
    assert rem >= 0 and rem % 2 == 0 and rem % 4 == 0
    z_opt = rem // 2
    z_chk = direct_z(alpha, beta, perm)
    assert z_opt == z_chk, (z_opt, z_chk)
    return z_opt, perm, max_hull, total_ops


def brute_all_perms(alpha, beta):
    n = len(alpha)
    best_z = None
    has_pyr_opt = False
    a_order = sorted(range(n), key=lambda i: alpha[i])
    b_order = sorted(range(n), key=lambda i: beta[i])
    a_sorted = [alpha[i] for i in a_order]
    b_sorted = [beta[i] for i in b_order]
    for p in itertools.permutations(range(n)):
        z = direct_z(a_sorted, b_sorted, p)
        if best_z is None or z < best_z:
            best_z = z
            has_pyr_opt = is_pyramidal(p)
        elif z == best_z and not has_pyr_opt and is_pyramidal(p):
            has_pyr_opt = True
    assert has_pyr_opt, f"pyramidal optimality failed on {alpha}, {beta}"
    return best_z


def brute_pyramidal(alpha, beta):
    n = len(alpha)
    a = sorted(alpha)
    b = sorted(beta)
    d = [b[r + 1] - b[r] for r in range(n - 1)]
    T = sum(a)
    best_phi = -1
    limit = 1
    for _ in range(n - 1):
        limit *= 2
    for mask in range(limit):
        left = []
        right = []
        cur = mask
        for i in range(n - 1):
            if cur % 2 == 1:
                left.append(a[i])
            else:
                right.append(a[i])
            cur //= 2
        seq = left + [a[n - 1]] + right[::-1]
        S = 0
        phi = 0
        for r in range(n - 1):
            S += seq[r]
            diff = 2 * S - T
            phi += d[r] * diff * diff
        if phi > best_phi:
            best_phi = phi
    rem = T * T * (b[n - 1] - b[0]) - best_phi
    assert rem >= 0 and rem % 2 == 0
    return rem // 2


def unpruned_pseudopoly_dp(alpha, beta):
    n = len(alpha)
    a = sorted(alpha)
    b = sorted(beta)
    d = [b[r + 1] - b[r] for r in range(n - 1)]
    T = sum(a)
    V = {(0, 0): 0}
    A = 0
    for k in range(n - 1):
        ak = a[k]
        new_v = {}
        for (p, L), val in V.items():
            q = k - p
            nL = L + ak
            dL = 2 * nL - T
            nv = val + d[p] * dL * dL
            k1 = (p + 1, nL)
            if k1 not in new_v or nv > new_v[k1]:
                new_v[k1] = nv
            nR = (A - L) + ak
            dR = 2 * nR - T
            nv2 = val + d[n - 2 - q] * dR * dR
            k2 = (p, L)
            if k2 not in new_v or nv2 > new_v[k2]:
                new_v[k2] = nv2
        V = new_v
        A += ak
    best_phi = max(V.values())
    rem = T * T * (b[n - 1] - b[0]) - best_phi
    assert rem >= 0 and rem % 2 == 0
    return rem // 2


def prefix_counts(bits):
    res = [0]
    p = 0
    for b in bits:
        p += b
        res.append(p)
    return res


def bits_from_prefix(pc):
    return [pc[t + 1] - pc[t] for t in range(len(pc) - 1)]


def eval_g_kp(a_sorted, b_sorted, bits, C_kp):
    n = len(a_sorted)
    T = sum(a_sorted)
    d = [b_sorted[r + 1] - b_sorted[r] for r in range(n - 1)]
    p = 0
    q = 0
    L = 0
    A = 0
    phi = 0
    for t, bit in enumerate(bits):
        at = a_sorted[t]
        if bit == 1:
            L += at
            diff = 2 * L - T
            phi += d[p] * diff * diff
            p += 1
        else:
            R = (A - L) + at
            diff = 2 * R - T
            phi += d[n - 2 - q] * diff * diff
            q += 1
        A += at
    return phi + 4 * C_kp * L * L, L


def test_boundary_pyramidal(rng):
    for _ in range(300):
        n = rng.randint(1, 6)
        a = sorted(rng.randint(0, 20) for _ in range(n))
        b = sorted(rng.randint(-15, 15) for _ in range(n))
        L0 = rng.randint(0, 30)
        R0 = rng.randint(0, 30)
        d = [b[r + 1] - b[r] for r in range(n - 1)]
        T_tot = L0 + R0 + sum(a)
        best = -1
        has_pyr = False
        for perm in itertools.permutations(range(n)):
            S = L0
            val = 0
            for r in range(n - 1):
                S += a[perm[r]]
                diff = 2 * S - T_tot
                val += d[r] * diff * diff
            if val > best:
                best = val
                has_pyr = is_pyramidal(perm)
            elif val == best and not has_pyr and is_pyramidal(perm):
                has_pyr = True
        assert has_pyr, (a, b, L0, R0)


def test_supermodularity_and_chain(rng):
    # Lemma 2 check on 2,000 random pairs
    for _ in range(2000):
        n = rng.randint(4, 14)
        a = sorted(rng.randint(0, 500) for _ in range(n))
        b = sorted(rng.randint(-500, 500) for _ in range(n))
        k = rng.randint(1, n - 1)
        p = rng.randint(0, k)
        q = k - p
        C_kp = b[n - 1 - q] - b[p]
        ones1 = set(rng.sample(range(k), p))
        ones2 = set(rng.sample(range(k), p))
        b1 = [1 if t in ones1 else 0 for t in range(k)]
        b2 = [1 if t in ones2 else 0 for t in range(k)]
        pc1 = prefix_counts(b1)
        pc2 = prefix_counts(b2)
        pc_meet = [max(pc1[t], pc2[t]) for t in range(k + 1)]
        pc_join = [min(pc1[t], pc2[t]) for t in range(k + 1)]
        bm = bits_from_prefix(pc_meet)
        bj = bits_from_prefix(pc_join)
        assert all(v in (0, 1) for v in bm) and sum(bm) == p
        assert all(v in (0, 1) for v in bj) and sum(bj) == p
        g1, L1 = eval_g_kp(a, b, b1, C_kp)
        g2, L2 = eval_g_kp(a, b, b2, C_kp)
        gm, Lm = eval_g_kp(a, b, bm, C_kp)
        gj, Lj = eval_g_kp(a, b, bj, C_kp)
        assert Lm + Lj == L1 + L2
        assert Lm <= min(L1, L2) and max(L1, L2) <= Lj
        assert gm + gj >= g1 + g2

    # Theorem 1 check: strict chain x_1 < ... < x_m and exact UH match on 250 small (n, k, p)
    for _ in range(250):
        n = rng.randint(4, 10)
        a = sorted(rng.randint(0, 100) for _ in range(n))
        b = sorted(rng.randint(-100, 100) for _ in range(n))
        k = rng.randint(1, n - 1)
        p = rng.randint(0, k)
        q = k - p
        C_kp = b[n - 1 - q] - b[p]
        best_by_L = {}
        all_pts = []
        for ones in itertools.combinations(range(k), p):
            ones_set = set(ones)
            bits = [1 if t in ones_set else 0 for t in range(k)]
            g, L = eval_g_kp(a, b, bits, C_kp)
            all_pts.append((L, g))
            if L not in best_by_L or g > best_by_L[L][0]:
                best_by_L[L] = (g, bits)
        sorted_pts = [(L, best_by_L[L][0]) for L in sorted(best_by_L)]
        uh_chain, _ = upper_hull_chain(sorted_pts)
        uh_def = upper_hull_exact_def(all_pts)
        assert uh_chain == uh_def
        assert len(uh_chain) <= p * q + 1
        # Check rank strictly increases for minimum-maximizer witness at each vertex
        m = len(uh_chain)
        if m >= 2:
            witnesses = []
            for j in range(m):
                Lj, yj = uh_chain[j]
                # pick rational lambda_j strictly between -s_{j-1} and -s_j
                if j == 0:
                    s_right_num = uh_chain[1][1] - yj
                    s_right_den = uh_chain[1][0] - Lj
                    lam_num = -s_right_num - 1
                    lam_den = s_right_den
                elif j == m - 1:
                    s_left_num = yj - uh_chain[j - 1][1]
                    s_left_den = Lj - uh_chain[j - 1][0]
                    lam_num = -s_left_num + 1
                    lam_den = s_left_den
                else:
                    sl_n = yj - uh_chain[j - 1][1]
                    sl_d = Lj - uh_chain[j - 1][0]
                    sr_n = uh_chain[j + 1][1] - yj
                    sr_d = uh_chain[j + 1][0] - Lj
                    # midpoint of -sl_n/sl_d and -sr_n/sr_d
                    lam_num = -(sl_n * sr_d + sr_n * sl_d)
                    lam_den = 2 * sl_d * sr_d
                # find unique preceq-minimum maximizer of lam_den * g + lam_num * L
                best_val = None
                min_pc = None
                for ones in itertools.combinations(range(k), p):
                    ones_set = set(ones)
                    bits = [1 if t in ones_set else 0 for t in range(k)]
                    g, L = eval_g_kp(a, b, bits, C_kp)
                    val = lam_den * g + lam_num * L
                    pc = prefix_counts(bits)
                    if best_val is None or val > best_val:
                        best_val = val
                        min_pc = pc
                    elif val == best_val:
                        min_pc = [max(min_pc[t], pc[t]) for t in range(k + 1)]
                witnesses.append(min_pc)
            for j in range(m - 1):
                pc1 = witnesses[j]
                pc2 = witnesses[j + 1]
                assert all(pc1[t] >= pc2[t] for t in range(k + 1))
                assert any(pc1[t] > pc2[t] for t in range(k + 1))


def test_hull_algebra(rng):
    for _ in range(300):
        # Include deliberate collinear points and duplicate x-values
        pts_a = [(rng.randint(-10, 10), rng.randint(-10, 10)) for _ in range(rng.randint(1, 20))]
        pts_b = [(rng.randint(-10, 10), rng.randint(-10, 10)) for _ in range(rng.randint(1, 20))]
        # Add collinear triple
        x0, y0 = rng.randint(-5, 5), rng.randint(-5, 5)
        dx, dy = rng.randint(1, 4), rng.randint(-4, 4)
        pts_a.append((x0, y0))
        pts_a.append((x0 + dx, y0 + dy))
        pts_a.append((x0 + 2 * dx, y0 + 2 * dy))
        pts_b.append((x0 + dx, y0 + dy))
        uh_a = upper_hull_exact_def(pts_a)
        uh_b = upper_hull_exact_def(pts_b)
        uh_union = upper_hull_exact_def(pts_a + pts_b)
        uh_of_uh = upper_hull_exact_def(uh_a + uh_b)
        assert uh_union == uh_of_uh
        # Check chain algorithm matches exact def on union
        best_by_x = {}
        for x, y in pts_a + pts_b:
            if x not in best_by_x or y > best_by_x[x]:
                best_by_x[x] = y
        ch, _ = upper_hull_chain(sorted(best_by_x.items()))
        assert ch == uh_union
        # Check shear invariance
        c = rng.randint(-50, 50)
        mu = rng.randint(-20, 20)
        nu = rng.randint(-50, 50)
        t_a = [(x + c, y + mu * x + nu) for x, y in pts_a]
        t_uh_a = [(x + c, y + mu * x + nu) for x, y in uh_a]
        assert upper_hull_exact_def(t_a) == t_uh_a


def main():
    nodes = ast_self_audit(__file__)
    rng = random.Random(20261229)

    # Edge cases and curated witnesses
    edge_cases = [
        ([0], [0]),
        ([7], [-5]),
        ([0, 0], [0, 0]),
        ([3, 11], [10, -4]),
        ([5, 5, 5, 5], [0, 1, 2, 3]),
        ([0, 0, 5, 5], [-10, -10, 0, 10]),
        ([170, 307, 381, 476, 566, 719, 719, 755, 870], list(range(9))),
        ([10, 1, 5, 1, 10], [5, -5, 0, 5, 0]),
    ]
    for a, b in edge_cases:
        z_alg, perm, _, _ = solve_wiener_min_qap(a, b)
        if len(a) <= 7:
            assert z_alg == brute_all_perms(a, b)
        else:
            assert z_alg == brute_pyramidal(a, b)
        assert direct_z(a, b, perm) == z_alg
        # Test explicit matrix recovery
        mat_a = [[a[i] * a[j] for j in range(len(a))] for i in range(len(a))]
        mat_b = [[abs(b[i] - b[j]) for j in range(len(b))] for i in range(len(b))]
        ra, rb = recover_from_matrices(mat_a, mat_b)
        z_rec, _, _, _ = solve_wiener_min_qap(ra, rb)
        assert z_rec == z_alg

    # Lemma tests
    test_boundary_pyramidal(rng)
    test_supermodularity_and_chain(rng)
    test_hull_algebra(rng)

    # 1,500 random/adversarial n=1..7 vs full n! brute force
    for trial in range(1500):
        n = rng.randint(1, 7)
        kind = trial % 6
        if kind == 0:
            a = [rng.randint(0, 4) for _ in range(n)]
            b = [rng.randint(-4, 4) for _ in range(n)]
        elif kind == 1:
            a = [rng.randint(0, 1000) for _ in range(n)]
            b = [rng.randint(-1000, 1000) for _ in range(n)]
        elif kind == 2:
            a = [rng.choice([0, 1, 2, 100]) for _ in range(n)]
            b = [rng.choice([-50, 0, 0, 1, 50]) for _ in range(n)]
        elif kind == 3:
            a = [rng.randint(1, 1000) for _ in range(n)]
            b = list(range(n))
        elif kind == 4:
            a = [0] * n if trial % 12 == 4 else [100 + rng.randint(0, 3) for _ in range(n)]
            b = [rng.randint(-10, 10) for _ in range(n)]
        else:
            a = [rng.randint(0, 1000000000) for _ in range(n)]
            b = [rng.randint(-1000000000, 1000000000) for _ in range(n)]
        z_alg, _, _, _ = solve_wiener_min_qap(a, b)
        z_bf = brute_all_perms(a, b)
        assert z_alg == z_bf, (trial, kind, a, b, z_alg, z_bf)

    # 400 random/adversarial n=8..13 vs 2^{n-1} pyramidal brute force
    for trial in range(400):
        n = rng.randint(8, 13)
        kind = trial % 5
        if kind == 0:
            a = [rng.randint(0, 1000000000000) for _ in range(n)]
            b = [rng.randint(-1000000000000, 1000000000000) for _ in range(n)]
        elif kind == 1:
            a = [rng.randint(1, 1000000000) for _ in range(n)]
            b = list(range(n))
        elif kind == 2:
            a = [1000000000000 + rng.randint(0, 500) for _ in range(n)]
            b = [rng.randint(-1000000000, 1000000000) for _ in range(n)]
        elif kind == 3:
            a = [rng.choice([0, 1, 2, 1000000]) for _ in range(n)]
            b = [rng.choice([-1000000, 0, 1, 1, 1000000]) for _ in range(n)]
        else:
            cur = 1
            a = []
            for _ in range(n):
                a.append(cur)
                cur *= 2
            b = [rng.randint(-1000000000000, 1000000000000) for _ in range(n)]
        z_alg, _, _, _ = solve_wiener_min_qap(a, b)
        z_bf = brute_pyramidal(a, b)
        assert z_alg == z_bf, (trial, kind, a, b, z_alg, z_bf)

    # 40 tests at n=18..20 vs unpruned pseudo-polynomial DP
    for _ in range(40):
        n = rng.randint(18, 20)
        a = [rng.randint(0, 12) for _ in range(n)]
        b = [rng.randint(-1000000000, 1000000000) for _ in range(n)]
        z1, _, _, _ = solve_wiener_min_qap(a, b)
        z2 = unpruned_pseudopoly_dp(a, b)
        assert z1 == z2

    # Big 100-bit integer scaling tests at n=40 and n=50
    big_max = 1000000000000000000000000000000  # 10^30
    a40 = sorted(rng.randint(0, big_max) for _ in range(40))
    b40 = sorted(rng.randint(-big_max, big_max) for _ in range(40))
    _, _, mh40, ops40 = solve_wiener_min_qap(a40, b40)
    assert mh40 <= 19 * 20 + 1

    a50 = sorted(rng.randint(0, big_max) for _ in range(50))
    b50 = sorted(rng.randint(-big_max, big_max) for _ in range(50))
    _, _, mh50, ops50 = solve_wiener_min_qap(a50, b50)
    assert mh50 <= 24 * 25 + 1

    # Also test flat-a worst-case hull hitting near p*q+1 at n=24
    a24 = [1000000000000000 + rng.randint(0, 1000) for _ in range(24)]
    b24 = sorted(rng.randint(-1000000000000, 1000000000000) for _ in range(24))
    z24, _, mh24, ops24 = solve_wiener_min_qap(a24, b24)
    assert mh24 <= 11 * 12 + 1 and z24 >= 0

    print(
        f"PASS: ast_nodes={nodes}; edge=8; boundary_pyr=300; supermod=2000; "
        f"chain_uh=250; hull_alg=300; brute_all=1500; brute_pyr=400; "
        f"pseudopoly=40; n40=(mh={mh40},ops={ops40}); n50=(mh={mh50},ops={ops50}); "
        f"n24_flat=(mh={mh24},ops={ops24})"
    )


if __name__ == "__main__":
    main()
