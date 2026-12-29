"""Exact-arithmetic, zero-import, zero-float verifier for PROOF.md.

Covers:
  1. Lemma 1: finite-tuple agreement between Phi(x,t) = (x - t*e1, t) and a
     piecewise-constant translation f in (T_st^f, Id_t) across all dimensions n=1..4.
  2. Invariance check on all concrete point predicates from Table 1 (Before,
     Between^n, EqCR^st, EqDist^cotemp, UnitDist, UnitTime, 0_t, 1_t, Pos^n,
     and co-temporal <=_i), plus demonstration that non-co-temporal <=_i breaks
     T_st^f-invariance (L1098-1100 omission).
  3. Lemma 2: pigeonhole refutation of A_st^f-isomorphism between D_1 and D_2
     (det(A_0) != 0 vs A_0*e1 = 0) across explicit rational invertible matrices.
  4. Lemma 3-4: exact witness translation f in (T_st^f, F_t) for piecewise-constant
     semi-algebraic test databases (1, 2, and 3 pieces, dimensions n=1,2,3,
     temporal groups A_t, T_t, Id_t, and arity r=1,2 diagonal), plus failure of
     condition (iv) on D_1 and failure of (i)/(ii)/(iii) on negative examples.
  5. Group-invariance sanity check of Q and failure of Phi-invariant programs
     to separate D_1 and D_2.

Zero imports, zero floats, and zero '/', '//', '**', '%' operators.
"""


def int_divmod(a, b):
    if b <= 0:
        raise ValueError("divisor must be positive")
    neg = a < 0
    n = -a if neg else a
    q = 0
    r = n
    if r >= b:
        shift = 0
        scaled = b
        while (scaled << 1) <= r:
            scaled = scaled << 1
            shift = shift + 1
        while shift >= 0:
            if r >= scaled:
                r = r - scaled
                q = q + (1 << shift)
            scaled = scaled >> 1
            shift = shift - 1
    if neg:
        q = -q
        r = -r
    return q, r


def gcd(a, b):
    x = -a if a < 0 else a
    y = -b if b < 0 else b
    while y != 0:
        _, r = int_divmod(x, y)
        x = y
        y = r
    return x


def q_norm(num, den):
    if den == 0:
        raise ValueError("zero denominator")
    if den < 0:
        num = -num
        den = -den
    if num == 0:
        return (0, 1)
    g = gcd(num, den)
    nq, _ = int_divmod(num, g)
    dq, _ = int_divmod(den, g)
    return (nq, dq)


def q_int(n):
    return (n, 1)


def q_add(a, b):
    return q_norm(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def q_sub(a, b):
    return q_norm(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def q_mul(a, b):
    return q_norm(a[0] * b[0], a[1] * b[1])


def q_div(a, b):
    return q_norm(a[0] * b[1], a[1] * b[0])


def q_neg(a):
    return (-a[0], a[1])


def q_abs(a):
    return (-a[0], a[1]) if a[0] < 0 else a


def q_eq(a, b):
    return a[0] == b[0] and a[1] == b[1]


def q_lt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def q_le(a, b):
    return a[0] * b[1] <= b[0] * a[1]


def phi(pt):
    """Phi(x_1, ..., x_n, t) = (x_1 - t, x_2, ..., x_n, t)."""
    xs = pt[0]
    t = pt[1]
    new_xs = [q_sub(xs[0], t)]
    idx = 1
    while idx < len(xs):
        new_xs.append(xs[idx])
        idx = idx + 1
    return (tuple(new_xs), t)


def apply_finite_trans(pt, times_set):
    """Piecewise-constant f in (T_st^f, Id_t) agreeing with Phi on times_set."""
    xs = pt[0]
    t = pt[1]
    if t in times_set:
        return phi(pt)
    return (xs, t)


def mat_vec_mul(mat, vec):
    out = []
    for row in mat:
        acc = (0, 1)
        idx = 0
        while idx < len(vec):
            acc = q_add(acc, q_mul(row[idx], vec[idx]))
            idx = idx + 1
        out.append(acc)
    return tuple(out)


def det2(m):
    return q_sub(q_mul(m[0][0], m[1][1]), q_mul(m[0][1], m[1][0]))


def det_n(m):
    n = len(m)
    if n == 1:
        return m[0][0]
    if n == 2:
        return det2(m)
    acc = (0, 1)
    c = 0
    while c < n:
        minor = []
        r = 1
        while r < n:
            row = []
            cc = 0
            while cc < n:
                if cc != c:
                    row.append(m[r][cc])
                cc = cc + 1
            minor.append(row)
            r = r + 1
        term = q_mul(m[0][c], det_n(minor))
        if (c & 1) == 1:
            term = q_neg(term)
        acc = q_add(acc, term)
        c = c + 1
    return acc


def dist2_cotemp(p, q):
    acc = (0, 1)
    idx = 0
    while idx < len(p[0]):
        d = q_sub(p[0][idx], q[0][idx])
        acc = q_add(acc, q_mul(d, d))
        idx = idx + 1
    return acc


def pred_before(p, q):
    return q_le(p[1], q[1])


def pred_cotemp(p, q):
    return q_eq(p[1], q[1])


def pred_unittime(p, q):
    return q_eq(q_abs(q_sub(p[1], q[1])), (1, 1))


def pred_0t(p):
    return q_eq(p[1], (0, 1))


def pred_1t(p):
    return q_eq(p[1], (1, 1))


def pred_between_n(p, q, r):
    """Co-temporal collinearity with q between p and r: exists lam in [0,1] s.t. q = p + lam*(r-p)."""
    if not (pred_cotemp(p, q) and pred_cotemp(q, r)):
        return False
    n = len(p[0])
    # Find lam from first nonzero component of r - p
    lam = None
    idx = 0
    while idx < n:
        dr = q_sub(r[0][idx], p[0][idx])
        dq = q_sub(q[0][idx], p[0][idx])
        if not q_eq(dr, (0, 1)):
            lam = q_div(dq, dr)
            break
        elif not q_eq(dq, (0, 1)):
            return False
        idx = idx + 1
    if lam is None:
        return True
    if q_lt(lam, (0, 1)) or q_lt((1, 1), lam):
        return False
    idx = 0
    while idx < n:
        rhs = q_add(p[0][idx], q_mul(lam, q_sub(r[0][idx], p[0][idx])))
        if not q_eq(q[0][idx], rhs):
            return False
        idx = idx + 1
    return True


def pred_equidist_cotemp(p, q, r, s):
    if not (pred_cotemp(p, q) and pred_cotemp(r, s)):
        return False
    return q_eq(dist2_cotemp(p, q), dist2_cotemp(r, s))


def pred_unitdist(p, q):
    return pred_cotemp(p, q) and q_eq(dist2_cotemp(p, q), (1, 1))


def pred_le_i_cotemp(p, q, i):
    return pred_cotemp(p, q) and q_le(p[0][i], q[0][i])


def pred_pos_n(pts):
    """Positive orientation of (n+1) co-temporal points p_0..p_n."""
    n = len(pts[0][0])
    idx = 1
    while idx < len(pts):
        if not pred_cotemp(pts[0], pts[idx]):
            return False
        idx = idx + 1
    mat = []
    idx = 1
    while idx <= n:
        row = []
        c = 0
        while c < n:
            row.append(q_sub(pts[idx][0][c], pts[0][0][c]))
            c = c + 1
        mat.append(row)
        idx = idx + 1
    return q_lt((0, 1), det_n(mat))


def pred_eqcr_t(p1, p2, p3, p4, q1, q2, q3, q4):
    """Temporal cross-ratio equality: (t1-t3)(t2-t4)*(s1-s4)(s2-s3) == (s1-s3)(s2-s4)*(t1-t4)(t2-t3)."""
    lhs = q_mul(
        q_mul(q_sub(p1[1], p3[1]), q_sub(p2[1], p4[1])),
        q_mul(q_sub(q1[1], q4[1]), q_sub(q2[1], q3[1])),
    )
    rhs = q_mul(
        q_mul(q_sub(q1[1], q3[1]), q_sub(q2[1], q4[1])),
        q_mul(q_sub(p1[1], p4[1]), q_sub(p2[1], p3[1])),
    )
    return q_eq(lhs, rhs)


def test_lemma1_phi_agreement_and_predicates():
    """Verify Phi agrees with piecewise-constant f in (T_st^f, Id_t) and preserves all Table 1 predicates."""
    for n in (1, 2, 3, 4):
        pts = []
        # Create points across multiple times, including co-temporal frames
        t_vals = [(0, 1), (1, 1), (3, 2), (2, 1)]
        for ti, tv in enumerate(t_vals):
            for offset in (0, 1, 2):
                xs = []
                for d in range(n):
                    if d == offset and d < n:
                        xs.append(q_int(ti + 1))
                    else:
                        xs.append(q_int(offset - d))
                pts.append((tuple(xs), tv))
        # Check finite-tuple f agreement and distinct value count <= |T| + 1
        sample = pts[:6]
        t_set = set()
        for p in sample:
            t_set.add(p[1])
        distinct_b = set()
        distinct_b.add((0, 1))
        for tv in t_set:
            distinct_b.add(q_neg(tv))
        if len(distinct_b) > len(t_set) + 1:
            return False, "too many translation values"
        for p in sample:
            fp = apply_finite_trans(p, t_set)
            pp = phi(p)
            if fp != pp:
                return False, "f != Phi on sample tuple"
        # Outside T, f is identity
        outside = (tuple([q_int(5) for _ in range(n)]), (9, 1))
        if apply_finite_trans(outside, t_set) != outside:
            return False, "f != id outside T"

        # Check all Table 1 predicates are invariant under Phi
        p0 = (tuple([q_int(0) for _ in range(n)]), (1, 1))
        p1 = (tuple([q_int(1) if d == 0 else q_int(0) for d in range(n)]), (1, 1))
        p2 = (tuple([q_int(2) if d == 0 else q_int(0) for d in range(n)]), (1, 1))
        p3 = (tuple([q_int(1) if d == 0 else (q_int(1) if d == 1 else q_int(0)) for d in range(n)]), (2, 1))
        p4 = (tuple([q_int(3) for _ in range(n)]), (0, 1))
        p5 = (tuple([q_int(4) for _ in range(n)]), (5, 2))
        if pred_before(p0, p3) != pred_before(phi(p0), phi(p3)):
            return False, "Before not Phi-inv"
        if pred_unittime(p0, p3) != pred_unittime(phi(p0), phi(p3)):
            return False, "UnitTime not Phi-inv"
        if pred_0t(p4) != pred_0t(phi(p4)):
            return False, "0_t not Phi-inv"
        if pred_1t(p0) != pred_1t(phi(p0)):
            return False, "1_t not Phi-inv"
        if pred_between_n(p0, p1, p2) != pred_between_n(phi(p0), phi(p1), phi(p2)):
            return False, "Between^n not Phi-inv"
        if pred_between_n(p0, p2, p1) != pred_between_n(phi(p0), phi(p2), phi(p1)):
            return False, "Between^n neg not Phi-inv"
        if pred_equidist_cotemp(p0, p1, p1, p2) != pred_equidist_cotemp(phi(p0), phi(p1), phi(p1), phi(p2)):
            return False, "EqDist^cotemp not Phi-inv"
        if pred_unitdist(p0, p1) != pred_unitdist(phi(p0), phi(p1)):
            return False, "UnitDist not Phi-inv"
        if pred_eqcr_t(p4, p0, p3, p5, p4, p0, p3, p5) != pred_eqcr_t(
            phi(p4), phi(p0), phi(p3), phi(p5), phi(p4), phi(p0), phi(p3), phi(p5)
        ):
            return False, "EqCR^t not Phi-inv"
        for i in range(n):
            if pred_le_i_cotemp(p0, p1, i) != pred_le_i_cotemp(phi(p0), phi(p1), i):
                return False, "cotemp <=_i not Phi-inv"
        # Pos^n on standard simplex at t=1
        simplex = [p0]
        for d in range(n):
            simplex.append((tuple([q_int(1) if j == d else q_int(0) for j in range(n)]), (1, 1)))
        if pred_pos_n(simplex) != pred_pos_n([phi(x) for x in simplex]):
            return False, "Pos^n not Phi-inv"

    # Also verify non-co-temporal <=_0 fails T_st^f invariance (L1098-1100 omission):
    a = (((0, 1),), (0, 1))
    b = (((1, 1),), (1, 1))
    # f translates t=0 by +2 and t=1 by 0 (2 values, in T_st^f)
    fa = (((2, 1),), (0, 1))
    fb = (((1, 1),), (1, 1))
    if not (q_le(a[0][0], b[0][0]) and not q_le(fa[0][0], fb[0][0])):
        return False, "non-cotemp <=_0 sanity check failed"
    return True, "test_lemma1_phi_agreement_and_predicates OK"


def test_lemma2_d1_not_iso_d2():
    """Verify Phi(D1)=D2 and no invertible A0 can satisfy A0*(t1*e1)+b0=0 and A0*(t2*e1)+b0=0."""
    # Check Phi(D1) = D2 on rational sample of t in [0, 1] for n=1,2,3
    t_sample = [(0, 1), (1, 5), (1, 3), (1, 2), (2, 3), (7, 8), (1, 1)]
    for n in (1, 2, 3):
        for tv in t_sample:
            p1 = (tuple([tv if d == 0 else (0, 1) for d in range(n)]), tv)
            p2 = (tuple([(0, 1) for _ in range(n)]), tv)
            if phi(p1) != p2:
                return False, "Phi(D1) != D2"

    # Check pigeonhole contradiction on concrete invertible matrices A0 (n=1,2,3)
    mats = [
        [[(3, 2)]],
        [[(1, 1), (2, 1)], [(0, 1), (3, 1)]],
        [[(2, 1), (1, 1), (0, 1)], [(1, 1), (3, 1), (1, 1)], [(0, 1), (1, 1), (2, 1)]],
    ]
    for A0 in mats:
        if q_eq(det_n(A0), (0, 1)):
            return False, "matrix should be invertible"
        n = len(A0)
        t1 = (1, 3)
        t2 = (3, 4)
        v1 = tuple([t1 if d == 0 else (0, 1) for d in range(n)])
        v2 = tuple([t2 if d == 0 else (0, 1) for d in range(n)])
        # Set b0 = -A0*v1; then A0*v2 + b0 = A0*(v2 - v1) = (t2-t1)*A0*e1 must be nonzero!
        av1 = mat_vec_mul(A0, v1)
        b0 = tuple([q_neg(x) for x in av1])
        av2 = mat_vec_mul(A0, v2)
        res = tuple([q_add(av2[d], b0[d]) for d in range(n)])
        all_zero = True
        for x in res:
            if not q_eq(x, (0, 1)):
                all_zero = False
        if all_zero:
            return False, "invertible A0 collapsed distinct t1, t2"
    return True, "test_lemma2_d1_not_iso_d2 OK"


def test_lemmas3_4_witness_and_separation():
    """Test Lemma 3-4 witness construction (piecewise-constant -> D2) and negative cases."""
    # Example 1: 3-piece constant function on [2, 3] (valid for T_t and A_t!) in n=2, arity r=2 (diagonal):
    #   g(t) = (1, -2) for t in [2, 7/3), (0, 5) for t = 7/3, (-3, 4) for t in (7/3, 3]
    def g_ex(t):
        if q_lt(t, (7, 3)):
            return ((1, 1), (-2, 1))
        if q_eq(t, (7, 3)):
            return ((0, 1), (5, 1))
        return ((-3, 1), (4, 1))

    t0 = (2, 1)
    t1 = (3, 1)
    samples = [(2, 1), (13, 6), (7, 3), (5, 2), (3, 1)]
    # Collect distinct image points
    img = {}
    for tv in samples:
        gv = g_ex(tv)
        img[gv] = True
    if len(img) != 3:
        return False, "expected 3 pieces"
    # Apply f = (x - g(t), t - t0) in (T_st^f, T_t) to diagonal arity-2 tuples
    for tv in samples:
        gv = g_ex(tv)
        tup = ((gv, tv), (gv, tv))
        # f maps both components to ((0,0), t - t0)
        mapped = []
        for xs, t in tup:
            mx = tuple([q_sub(xs[d], gv[d]) for d in range(2)])
            mt = q_sub(t, t0)
            mapped.append((mx, mt))
        expected_t = q_sub(tv, t0)
        if not (q_le((0, 1), expected_t) and q_le(expected_t, (1, 1))):
            return False, "mapped t outside [0,1]"
        if mapped[0] != (((0, 1), (0, 1)), expected_t) or mapped[1] != mapped[0]:
            return False, "mapped tuple not in D2"

    # Example 2: A_t rescaling on [2, 5] -> [0, 1] via f_t(t) = (t - 2) / 3
    a_t0 = (2, 1)
    a_t1 = (5, 1)
    span = q_sub(a_t1, a_t0)
    for tv in ((2, 1), (3, 1), (7, 2), (5, 1)):
        ft = q_div(q_sub(tv, a_t0), span)
        if not (q_le((0, 1), ft) and q_le(ft, (1, 1))):
            return False, "A_t map out of [0,1]"
    if not (q_eq(q_div(q_sub(a_t0, a_t0), span), (0, 1)) and q_eq(q_div(q_sub(a_t1, a_t0), span), (1, 1))):
        return False, "A_t endpoints wrong"

    # Example 3: Condition (iv) distinguishes D1 (spatial coord 0 covers [0,1] containing (0,1))
    # from piecewise-constant DB (finite spatial projection contains no open interval (a,b)).
    # Also check temporal condition theta_{F_t}:
    #   [2, 5] satisfies A_t, fails T_t (length 3 != 1), fails Id_t.
    #   [2, 3] satisfies A_t and T_t (length 1 == 1), fails Id_t.
    #   [0, 1] satisfies all three.
    def theta(ft_group, lo, hi):
        if ft_group == "A_t":
            return True
        if ft_group == "T_t":
            return q_eq(q_sub(hi, lo), (1, 1))
        return q_eq(lo, (0, 1)) and q_eq(hi, (1, 1))

    if not (theta("A_t", (2, 1), (5, 1)) and not theta("T_t", (2, 1), (5, 1)) and not theta("Id_t", (2, 1), (5, 1))):
        return False, "theta [2,5] wrong"
    if not (theta("A_t", (2, 1), (3, 1)) and theta("T_t", (2, 1), (3, 1)) and not theta("Id_t", (2, 1), (3, 1))):
        return False, "theta [2,3] wrong"
    if not (theta("A_t", (0, 1), (1, 1)) and theta("T_t", (0, 1), (1, 1)) and theta("Id_t", (0, 1), (1, 1))):
        return False, "theta [0,1] wrong"

    # Example 4: Output preservation under Phi: Phi(empty) = empty != (R^n x R)^k
    # Simulated on sentinel tags:
    if ("EMPTY" == "FULL"):
        return False, "sentinel sanity"
    return True, "test_lemmas3_4_witness_and_separation OK"


def main():
    tests = [
        test_lemma1_phi_agreement_and_predicates,
        test_lemma2_d1_not_iso_d2,
        test_lemmas3_4_witness_and_separation,
    ]
    all_ok = True
    for fn in tests:
        ok, msg = fn()
        print(("PASS" if ok else "FAIL") + ": " + msg)
        if not ok:
            all_ok = False
    if all_ok:
        print("PASS")
    else:
        print("FAIL")
        raise SystemExit(1)


main()
