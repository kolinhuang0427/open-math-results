import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "sys"}
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    banned_unops = (ast.Invert,)
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError("banned import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("banned ImportFrom: " + str(node.module))
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, float) or isinstance(node.value, complex):
                raise AssertionError("banned float/complex constant: " + repr(node.value))
        elif isinstance(node, ast.BinOp):
            if not isinstance(node.op, allowed_binops):
                raise AssertionError("banned BinOp: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            if not isinstance(node.op, allowed_binops):
                raise AssertionError("banned AugAssign: " + type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            if isinstance(node.op, banned_unops):
                raise AssertionError("banned UnaryOp: " + type(node.op).__name__)
    return nodes


def abs_diff(a, b):
    if a >= b:
        return a - b
    return b - a


def scaled_l1(p, q):
    total = 0
    i = 0
    while i < len(p):
        total = total + abs_diff(p[i], q[i])
        i = i + 1
    return total


def check_dist(p, m_denom):
    if min(p) < 0:
        raise AssertionError("negative probability entry")
    if sum(p) != m_denom:
        raise AssertionError("sum mismatch")


def simplex_points(n, total):
    if n == 1:
        return [(total,)]
    out = []
    v = 0
    while v <= total:
        for rest in simplex_points(n - 1, total - v):
            out.append((v,) + rest)
        v = v + 1
    return out


def cluster_cost_exact(dists, idxs, centers):
    best = None
    for c in centers:
        s = 0
        for idx in idxs:
            s = s + scaled_l1(dists[idx], c)
        if best is None or s < best:
            best = s
    return best


def cluster_pair_lb(dists, idxs):
    # For any single center C and any pair {a, b} in idxs,
    # ||a - C||_1 + ||b - C||_1 >= ||a - b||_1 by the triangle inequality.
    # Taking the maximum over all disjoint pairs gives a valid continuous lower bound.
    n = len(idxs)
    best = 0
    i = 0
    while i < n:
        j = i + 1
        while j < n:
            d = scaled_l1(dists[idxs[i]], dists[idxs[j]])
            if d > best:
                best = d
            j = j + 1
        i = i + 1
    return best


def is_clusterable_2_zero(dists):
    seen = []
    for d in dists:
        if d not in seen:
            seen.append(d)
    return len(seen) <= 2


def all_bipartitions(m):
    # Element 0 always in cluster A; generate all 2^(m-1) choices for elements 1..m-1.
    parts = []
    combos = [()]
    i = 1
    while i < m:
        next_combos = []
        for c in combos:
            next_combos.append(c + (0,))
            next_combos.append(c + (1,))
        combos = next_combos
        i = i + 1
    for c in combos:
        a = [0]
        b = []
        j = 1
        while j < m:
            if c[j - 1] == 0:
                a.append(j)
            else:
                b.append(j)
            j = j + 1
        if len(b) > 0:
            parts.append((a, b))
    return parts


def det2(m):
    return m[0][0] * m[1][1] - m[0][1] * m[1][0]


def det3(m):
    return (
        m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
        - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
        + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0])
    )


def det4(m):
    total = 0
    col = 0
    while col < 4:
        sub = []
        r = 1
        while r < 4:
            row = []
            c = 0
            while c < 4:
                if c != col:
                    row.append(m[r][c])
                c = c + 1
            sub.append(row)
            r = r + 1
        term = m[0][col] * det3(sub)
        if col == 0 or col == 2:
            total = total + term
        else:
            total = total - term
        col = col + 1
    return total


def pow_int(base, exp):
    acc = 1
    i = 0
    while i < exp:
        acc = acc * base
        i = i + 1
    return acc


def binom_int(n, k):
    # Exact Pascal triangle, zero division
    row = [1]
    i = 0
    while i < n:
        nxt = [1]
        j = 1
        while j < len(row):
            nxt.append(row[j - 1] + row[j])
            j = j + 1
        nxt.append(1)
        row = nxt
        i = i + 1
    return row[k]


def hankel_from_moments(moms, k):
    mat = []
    a = 0
    while a <= k:
        row = []
        b = 0
        while b <= k:
            row.append(moms[a + b])
            b = b + 1
        mat.append(row)
        a = a + 1
    return mat


def check_theorems_1_and_2():
    # --- Theorem 2, k=1: D+={1/2 w:1}, D-={0 w:1/2, 1 w:1/2}; scale p by 2, w by 2 ---
    # Scaled moments: M_r = sum (2w) * (2p)^r  (true moment = M_r / 2^(r+1))
    dp1 = [(1, 2)]
    dm1 = [(0, 1), (2, 1)]
    r = 0
    while r <= 2:
        mp = 0
        for p, w in dp1:
            mp = mp + w * pow_int(p, r)
        mm = 0
        for p, w in dm1:
            mm = mm + w * pow_int(p, r)
        if r <= 1 and mp != mm:
            raise AssertionError("k=1 moment mismatch at r=" + str(r))
        if r == 2 and not (mp < mm):
            raise AssertionError("k=1 moment 2 should strictly separate")
        r = r + 1

    # --- Theorem 2, k=2: D+={(1/4, 1/2), (3/4, 1/2)}, D-={(0, 1/8), (1/2, 3/4), (1, 1/8)} ---
    # Scale p by 4 (q in {0,1,2,3,4}), w by 8 (W in {1,4,6}). Common denom for r=4: 8*256=2048.
    dp2 = [(1, 4), (3, 4)]
    dm2 = [(0, 1), (2, 6), (4, 1)]
    moms_p2 = []
    moms_m2 = []
    r = 0
    while r <= 4:
        mp = 0
        for p, w in dp2:
            mp = mp + w * pow_int(p, r)
        mm = 0
        for p, w in dm2:
            mm = mm + w * pow_int(p, r)
        scale = pow_int(4, 4 - r)
        moms_p2.append(mp * scale)
        moms_m2.append(mm * scale)
        if r <= 3 and mp != mm:
            raise AssertionError("k=2 raw moment mismatch at r=" + str(r))
        if r == 4 and not (mp == 328 and mm == 352):
            raise AssertionError("k=2 raw moment 4 expected 328/2048=41/256 vs 352/2048=44/256")
        r = r + 1

    # Exact equality of ALL sample patterns (c1, c2) with c1+c2=r for r=0..3
    patterns_checked = 0
    r = 0
    while r <= 3:
        c1 = 0
        while c1 <= r:
            c2 = r - c1
            pp = 0
            for p, w in dp2:
                pp = pp + w * pow_int(p, c1) * pow_int(4 - p, c2)
            pm = 0
            for p, w in dm2:
                pm = pm + w * pow_int(p, c1) * pow_int(4 - p, c2)
            if pp != pm:
                raise AssertionError("k=2 sample prob mismatch")
            patterns_checked = patterns_checked + 1
            c1 = c1 + 1
        r = r + 1
    if patterns_checked != 10:
        raise AssertionError("expected 10 sample patterns for r=0..3")

    # Exact l1-distance from (2,0)-clusterability for D- (scaled by 8*2=16: cost=sum W_a * 2*|p_a - c|)
    # Over all 3 nontrivial bipartitions of 3 atoms, triangle inequality gives min cost 2 (= 1/8 unscaled)
    # Atoms p_0=0 (w=1/8), p_1=1/2 (w=3/4), p_2=1 (w=1/8). Scale p by 2, w by 8 -> l1(a,b)=2*|a-b|.
    pts2 = [0, 1, 2]
    wts2 = [1, 6, 1]
    min_k2_cost = None
    # Merge pairs (0,1), (0,2), (1,2)
    pairs = [(0, 1), (0, 2), (1, 2)]
    for a, b in pairs:
        # Optimal single center for two weighted points {a,b} is the heavier point
        wa = wts2[a]
        wb = wts2[b]
        wmin = wa if wa <= wb else wb
        cost = wmin * 2 * abs_diff(pts2[a], pts2[b])
        if min_k2_cost is None or cost < min_k2_cost:
            min_k2_cost = cost
    if min_k2_cost != 2:
        raise AssertionError("expected scaled k=2 l1 distance 2 (true 2/16 = 1/8)")

    # Theorem 1 Hankel det2/det3 check for k=2 (H_2 is 3x3, exact cleared-denom entries moms_p2, moms_m2)
    hp2 = hankel_from_moments(moms_p2, 2)
    hm2 = hankel_from_moments(moms_m2, 2)
    dp2_det = det3(hp2)
    dm2_det = det3(hm2)
    if dp2_det != 0:
        raise AssertionError("k=2 D+ Hankel det must be 0")
    if dm2_det <= 0 or hm2[0][0] <= 0 or det2([[hm2[0][0], hm2[0][1]], [hm2[1][0], hm2[1][1]]]) <= 0:
        raise AssertionError("k=2 D- Hankel must be strictly PD")

    # --- Theorem 2, k=3: Gauss-Legendre vs Gauss-Lobatto on [-1,1] ---
    # D+: x^2=0 (w=4/9), x^2=3/5 (w=5/9 combined)
    # D-: x^2=1 (w=1/6 combined), x^2=1/5 (w=5/6 combined)
    # Scale x^2 by 5 -> (0, 3) and (5, 1); scale w by 18 -> (8, 10) and (3, 15).
    # Multiply by 5^(3-t) for common denom 18 * 125 = 2250 across centered moments r=0..6.
    dp3_sq = [(0, 8), (3, 10)]
    dm3_sq = [(5, 3), (1, 15)]
    cm_p3 = []
    cm_m3 = []
    r = 0
    while r <= 6:
        if r == 1 or r == 3 or r == 5:
            cm_p3.append(0)
            cm_m3.append(0)
        else:
            t = 0
            if r == 2:
                t = 1
            elif r == 4:
                t = 2
            elif r == 6:
                t = 3
            mp = 0
            for sq, w in dp3_sq:
                mp = mp + w * pow_int(sq, t)
            mm = 0
            for sq, w in dm3_sq:
                mm = mm + w * pow_int(sq, t)
            scale = pow_int(5, 3 - t)
            cm_p3.append(mp * scale)
            cm_m3.append(mm * scale)
            if r <= 5 and mp * scale != mm * scale:
                raise AssertionError("k=3 centered moment mismatch at r=" + str(r))
            if r == 6 and not (mp * scale < mm * scale):
                raise AssertionError("k=3 centered moment 6 should strictly separate")
        r = r + 1

    # Check raw moments of p=(1+x)/2 (scaled by 2^6=64) match for r=0..5 and separate at r=6
    raw_p3 = []
    raw_m3 = []
    r = 0
    while r <= 6:
        rp = 0
        rm = 0
        j = 0
        while j <= r:
            b = binom_int(r, j)
            rp = rp + b * cm_p3[j]
            rm = rm + b * cm_m3[j]
            j = j + 1
        sc = pow_int(2, 6 - r)
        raw_p3.append(rp * sc)
        raw_m3.append(rm * sc)
        if r <= 5 and rp != rm:
            raise AssertionError("k=3 raw moment mismatch at r=" + str(r))
        if r == 6 and not (rp < rm):
            raise AssertionError("k=3 raw moment 6 should strictly separate")
        r = r + 1

    # Exact 4x4 Hankel determinant for k=3 (centered moments: D+ rank 3 -> det4=0; D- rank 4 -> det4>0)
    hp3 = hankel_from_moments(cm_p3, 3)
    hm3 = hankel_from_moments(cm_m3, 3)
    dp3_det = det4(hp3)
    dm3_det = det4(hm3)
    if dp3_det != 0:
        raise AssertionError("k=3 D+ Hankel det4 must be 0")
    if dm3_det <= 0:
        raise AssertionError("k=3 D- Hankel det4 must be strictly positive")

    # --- Theorem 1, n=3, k=2: projection g=(1,-1,0) and moment-expansion identity ---
    g = (1, -1, 0)
    # Distributions scaled by denom 6
    p1 = (4, 1, 1)
    p2 = (1, 4, 1)
    p3 = (2, 2, 2)
    def dot(a, b):
        return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]
    # Verify sum_{j1..jl} prod D(j_u)*g(j_u) == <g, D>^l for l=1..4 on p1
    y1 = dot(g, p1)
    idx_tuples = [()]
    ell = 1
    while ell <= 4:
        nxt = []
        for tup in idx_tuples:
            j = 0
            while j < 3:
                nxt.append(tup + (j,))
                j = j + 1
        idx_tuples = nxt
        s = 0
        for tup in idx_tuples:
            term = 1
            for j in tup:
                term = term * p1[j] * g[j]
            s = s + term
        if s != pow_int(y1, ell):
            raise AssertionError("moment expansion identity failed at l=" + str(ell))
        ell = ell + 1

    # Check det3(H_2(g)) == 0 on 2-clusterable [p1, p1, p2, p2] and > 0 on 3-clusterable [p1, p2, p3]
    ys_2c = [dot(g, p1), dot(g, p1), dot(g, p2), dot(g, p2)]
    moms_2c = []
    ell = 0
    while ell <= 4:
        acc = 0
        for y in ys_2c:
            acc = acc + pow_int(y, ell)
        moms_2c.append(acc)
        ell = ell + 1
    if det3(hankel_from_moments(moms_2c, 2)) != 0:
        raise AssertionError("n=3 2-clusterable Hankel det3 must be 0")

    ys_3c = [dot(g, p1), dot(g, p2), dot(g, p3)]
    moms_3c = []
    ell = 0
    while ell <= 4:
        acc = 0
        for y in ys_3c:
            acc = acc + pow_int(y, ell)
        moms_3c.append(acc)
        ell = ell + 1
    if det3(hankel_from_moments(moms_3c, 2)) <= 0:
        raise AssertionError("n=3 3-distinct Hankel det3 must be strictly positive")

    # Verify Lemma 2 binomial bound k*(k+1) <= 2*k^2 for k=1..20, and 1/6 + 1/4 < 1/2 (5 < 6)
    k = 1
    while k <= 20:
        if k * (k + 1) > 2 * k * k:
            raise AssertionError("binomial bound failed")
        k = k + 1
    if not (2 + 3 < 6):
        raise AssertionError("union bound failed")

    return (
        "THM2_K1_K2_K3=PASS"
        + " | K2_PATTERNS=" + str(patterns_checked)
        + " | K2_L1_COST_SCALED=" + str(min_k2_cost)
        + " | H2_DETS=(" + str(dp2_det) + "," + str(dm2_det) + ")"
        + " | H3_DETS=(" + str(dp3_det) + "," + str(dm3_det) + ")"
        + " | THM1_N3_PROJ=PASS"
    )


def main():
    nodes = ast_self_audit(__file__)
    m_denom = 6
    centers = simplex_points(4, m_denom)
    if len(centers) != 84:
        raise AssertionError("expected C(9,3)=84 simplex points")

    # Test 1: YES instance for (2,0)-clusterability, NO for (1,0)-clusterability.
    e1 = (6, 0, 0, 0)
    e2 = (0, 6, 0, 0)
    e3 = (0, 0, 6, 0)
    e4 = (0, 0, 0, 6)
    yes_coll = [e1, e1, e2, e2]
    for d in yes_coll:
        check_dist(d, m_denom)
    if not is_clusterable_2_zero(yes_coll):
        raise AssertionError("yes_coll must be (2,0)-clusterable")
    yes_1_cost = cluster_cost_exact(yes_coll, [0, 1, 2, 3], centers)
    if yes_1_cost != 24:
        raise AssertionError("expected 1-cluster scaled cost 24 for yes_coll")

    # Test 2: Four disjoint point masses (far from (2,0)-clusterability).
    no_coll = [e1, e2, e3, e4]
    for d in no_coll:
        check_dist(d, m_denom)
    if is_clusterable_2_zero(no_coll):
        raise AssertionError("no_coll must not be (2,0)-clusterable")
    # Verify exact continuous algebraic identity for every nonempty subset S of [4]
    # and every discrete center C in Delta_4(6):
    # sum_{i in S} ||e_i - C||_1 == 2*(|S|-1)*M + 2*sum_{j not in S} C[j].
    subsets = []
    choices = [()]
    k = 0
    while k < 4:
        nxt = []
        for ch in choices:
            nxt.append(ch + (0,))
            nxt.append(ch + (1,))
        choices = nxt
        k = k + 1
    for ch in choices:
        s = []
        k = 0
        while k < 4:
            if ch[k] == 1:
                s.append(k)
            k = k + 1
        if len(s) > 0:
            subsets.append(s)
    for s in subsets:
        for c in centers:
            lhs = 0
            for idx in s:
                lhs = lhs + scaled_l1(no_coll[idx], c)
            outside = 0
            k = 0
            while k < 4:
                if k not in s:
                    outside = outside + c[k]
                k = k + 1
            rhs = 2 * (len(s) - 1) * m_denom + 2 * outside
            if lhs != rhs:
                raise AssertionError("identity failed")
    parts4 = all_bipartitions(4)
    if len(parts4) != 7:
        raise AssertionError("expected 7 nontrivial bipartitions for m=4")
    best_no = None
    for a, b in parts4:
        cost = cluster_cost_exact(no_coll, a, centers) + cluster_cost_exact(no_coll, b, centers)
        if best_no is None or cost < best_no:
            best_no = cost
    if best_no != 24:
        raise AssertionError("expected 2-cluster scaled cost 24 for no_coll")

    # Test 3: Footnote 2 reduction (k=2, n=2 -> 2n=4, m=6, epsilon=1/6).
    d0 = (0, 0, 3, 3)
    fn2_eq = [(4, 2, 0, 0), (4, 2, 0, 0), d0, d0, d0, d0]
    for d in fn2_eq:
        check_dist(d, m_denom)
    if not is_clusterable_2_zero(fn2_eq):
        raise AssertionError("fn2_eq must be (2,0)-clusterable")

    parts6 = all_bipartitions(6)
    if len(parts6) != 31:
        raise AssertionError("expected 31 nontrivial bipartitions for m=6")

    fn2_mid = [(5, 1, 0, 0), (2, 4, 0, 0), d0, d0, d0, d0]
    for d in fn2_mid:
        check_dist(d, m_denom)
    if scaled_l1(fn2_mid[0], fn2_mid[1]) != 6:
        raise AssertionError("expected ||D1*-D2*||_1 = 1 (scaled 6)")
    min_lb_mid = None
    for a, b in parts6:
        lb = cluster_pair_lb(fn2_mid, a) + cluster_pair_lb(fn2_mid, b)
        if min_lb_mid is None or lb < min_lb_mid:
            min_lb_mid = lb
    if min_lb_mid != 6:
        raise AssertionError("expected Footnote 2 lower bound 6 (avg 1/6) for fn2_mid")

    fn2_far = [e1, e2, e3, e3, e3, e3]
    for d in fn2_far:
        check_dist(d, m_denom)
    min_lb_far = None
    for a, b in parts6:
        lb = cluster_pair_lb(fn2_far, a) + cluster_pair_lb(fn2_far, b)
        if min_lb_far is None or lb < min_lb_far:
            min_lb_far = lb
    if min_lb_far != 12:
        raise AssertionError("expected Footnote 2 lower bound 12 (avg 1/3) for fn2_far")

    thm_msg = check_theorems_1_and_2()
    print(
        "AST_SELF_AUDIT=PASS nodes=" + str(nodes)
        + " | SIMPLEX_N4_M6=" + str(len(centers))
        + " | YES_1CLUST_COST=" + str(yes_1_cost)
        + " | NO_4PT_EXACT_MIN=" + str(best_no)
        + " | SUBSET_ID_OK=15x84"
        + " | FN2_MID_LB=" + str(min_lb_mid)
        + " | FN2_FAR_LB=" + str(min_lb_far)
        + " | " + thm_msg
        + " | ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
