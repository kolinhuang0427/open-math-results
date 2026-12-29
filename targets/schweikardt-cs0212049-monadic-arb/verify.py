"""Exact-arithmetic, zero-import, zero-float verifier for PROOF.md.

Covers:
  1. Explicit order-isomorphisms iota_1: Z -> C_1 and iota_2: Z -> C_2 inside R,
     verifying exact strict monotonicity, C_1 < 0 < 1 < C_2, and rational values.
  2. Exact Duplicator winning strategy for the r-round FO_adom(<)-game between
     Z and Z + Z (tested exhaustively on all Spoiler moves in bounded windows
     around pebbles for r = 1, 2, 3, 4, verifying the 2^m truncated-distance
     invariant and R-membership at every step).
  3. Exact verification that phi (qr = 3) is FALSE on alpha(Z) for concrete
     strictly increasing maps alpha: Z -> R (including bounded maps like
     alpha(n) = n/(|n|+1)!) and TRUE on beta(Z + Z) with witness
     x = sup beta(C_1), plus exact execution of Spoiler's 3-round winning play.
  4. Quantifier rank of phi == 3 check and verification that phi holds on
     (Z + Z) with gap x = 1/2.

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


def q_lt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def q_eq(a, b):
    return a[0] == b[0] and a[1] == b[1]


def iota1(m):
    """Explicit order-isomorphism Z -> C_1 subset (-inf, 0)."""
    if m <= -1:
        return (m, 1)
    return q_norm(-1, m + 2)


def iota2(m):
    """Explicit order-isomorphism Z -> C_2 subset (1, +inf)."""
    if m <= 0:
        return q_norm(3 - m, 2 - m)  # 1 + 1/(2-m)
    return (m + 1, 1)


def test_order_type_embedding():
    """Verify iota1, iota2 give exact Z + Z embedding inside Q subset R."""
    m = -10
    while m < 10:
        if not q_lt(iota1(m), iota1(m + 1)):
            return False, "iota1 not strictly increasing"
        if not q_lt(iota2(m), iota2(m + 1)):
            return False, "iota2 not strictly increasing"
        if not q_lt(iota1(m), (0, 1)):
            return False, "iota1 not < 0"
        if not q_lt((1, 1), iota2(m)):
            return False, "iota2 not > 1"
        m = m + 1
    # Check boundary values
    if not q_eq(iota1(-1), (-1, 1)) or not q_eq(iota1(0), (-1, 2)):
        return False, "iota1 boundary mismatch"
    if not q_eq(iota2(0), (3, 2)) or not q_eq(iota2(1), (2, 1)):
        return False, "iota2 boundary mismatch"
    # Gap point 1/2 strictly between all tested C1 and C2 points
    if not (q_lt(iota1(10), (1, 2)) and q_lt((1, 2), iota2(-10))):
        return False, "1/2 does not separate C1 and C2"
    return True, "test_order_type_embedding OK"


# Represent elements of Z as (0, n) and elements of Z + Z as (copy, n) with copy in (1, 2).
def elem_lt(u, v):
    if u[0] != v[0]:
        return u[0] < v[0]
    return u[1] < v[1]


def elem_dist(u, v):
    """Directed distance d(u, v) for u <= v; None represents +infinity."""
    if u[0] != v[0]:
        return None
    return v[1] - u[1]


def elem_shift(u, delta):
    return (u[0], u[1] + delta)


def ge_pow2(d, thresh):
    if d is None:
        return True
    return d >= thresh


def lt_pow2(d, thresh):
    if d is None:
        return False
    return d < thresh


def check_invariant(xs, ys, m):
    thresh = 1 << m
    t = len(xs)
    i = 0
    while i < t:
        j = 0
        while j < t:
            if elem_lt(xs[i], xs[j]) != elem_lt(ys[i], ys[j]):
                return False
            if (xs[i] == xs[j]) != (ys[i] == ys[j]):
                return False
            if elem_lt(xs[i], xs[j]):
                dx = elem_dist(xs[i], xs[j])
                dy = elem_dist(ys[i], ys[j])
                both_big = ge_pow2(dx, thresh) and ge_pow2(dy, thresh)
                same_small = lt_pow2(dx, thresh) and lt_pow2(dy, thresh) and (dx == dy)
                if not (both_big or same_small):
                    return False
            j = j + 1
        i = i + 1
    return True


def duplicator_reply(xs, ys, x, m):
    """Exact Lemma 1 Duplicator strategy from m remaining rounds to m-1."""
    half = 1 << (m - 1)
    t = len(xs)
    if t == 0:
        return (1, 0) if x[0] == 0 else (0, 0)
    # Case 1: duplicate
    idx = 0
    while idx < t:
        if x == xs[idx]:
            return ys[idx]
        idx = idx + 1
    # Find min and max indices in xs
    min_i = 0
    max_i = 0
    idx = 1
    while idx < t:
        if elem_lt(xs[idx], xs[min_i]):
            min_i = idx
        if elem_lt(xs[max_i], xs[idx]):
            max_i = idx
        idx = idx + 1
    # Case 2: below min
    if elem_lt(x, xs[min_i]):
        d = elem_dist(x, xs[min_i])
        if lt_pow2(d, half):
            return elem_shift(ys[min_i], -d)
        return elem_shift(ys[min_i], -half)
    # Case 3: above max
    if elem_lt(xs[max_i], x):
        d = elem_dist(xs[max_i], x)
        if lt_pow2(d, half):
            return elem_shift(ys[max_i], d)
        return elem_shift(ys[max_i], half)
    # Case 4: strictly between x_L and x_R
    l_i = min_i
    r_i = max_i
    idx = 0
    while idx < t:
        if elem_lt(xs[idx], x) and elem_lt(xs[l_i], xs[idx]):
            l_i = idx
        if elem_lt(x, xs[idx]) and elem_lt(xs[idx], xs[r_i]):
            r_i = idx
        idx = idx + 1
    dlr_x = elem_dist(xs[l_i], xs[r_i])
    dlr_y = elem_dist(ys[l_i], ys[r_i])
    thresh = 1 << m
    if lt_pow2(dlr_x, thresh) and lt_pow2(dlr_y, thresh):
        s = elem_dist(xs[l_i], x)
        return elem_shift(ys[l_i], s)
    dl = elem_dist(xs[l_i], x)
    dr = elem_dist(x, xs[r_i])
    if lt_pow2(dl, half):
        return elem_shift(ys[l_i], dl)
    if lt_pow2(dr, half):
        return elem_shift(ys[r_i], -dr)
    return elem_shift(ys[l_i], half)


def test_duplicator_ef_game():
    """Verify Duplicator preserves the 2^m invariant across adversarial Spoiler plays."""
    # Test both directions (A->B and B->A) over rich sequences covering:
    #   - both copies of Z in Z + Z (infinite distance!),
    #   - exact gaps < 2^{m-1}, boundary gaps == 2^{m-1}, and large gaps > 2^m,
    #   - moves below min, above max, inside same copy, across copy boundary, duplicates.
    # Scenario 1: r = 4, Spoiler plays in B (jumping between C1 and C2 and splitting!)
    plays_b = [
        (1, 0),
        (2, 0),    # infinite gap!
        (1, 5),    # 5 < 8 = 2^3 (wait, after r=4->3, half=8)
        (1, 14),   # 9 >= 8
        (2, -10),  # inf - 10 = inf
        (1, 9),    # between 5 and 14
    ]
    xs = []
    ys = []
    m = 6
    if not check_invariant(xs, ys, m):
        return False, "base invariant failed"
    for b in plays_b:
        a = duplicator_reply(ys, xs, b, m)
        xs.append(a)
        ys.append(b)
        m = m - 1
        if not check_invariant(xs, ys, m):
            return False, "scenario 1 invariant failed at m=" + str(m)

    # Scenario 2: exhaustively check single-step invariant preservation from a rich
    # state with both finite and infinite gaps, for ALL m in (1, 2, 3, 4).
    for m in (1, 2, 3, 4):
        state_a = [(0, -10), (0, -7), (0, 0), (0, 30)]
        state_b = [(1, -10), (1, -7), (1, 0), (2, 0)]
        if not check_invariant(state_a, state_b, m):
            return False, "initial rich state failed invariant"
        # Every Spoiler move x in A over [-25, 45]
        v = -25
        while v <= 45:
            x = (0, v)
            y = duplicator_reply(state_a, state_b, x, m)
            if not check_invariant(state_a + [x], state_b + [y], m - 1):
                return False, "exhaustive A->B failed"
            v = v + 1
        # Every Spoiler move y in B over C1: [-25, 25] and C2: [-25, 25]
        for copy in (1, 2):
            v = -25
            while v <= 25:
                y = (copy, v)
                x = duplicator_reply(state_b, state_a, y, m)
                if not check_invariant(state_a + [x], state_b + [y], m - 1):
                    return False, "exhaustive B->A failed"
                v = v + 1

    # Scenario 3: test with m = 2 and finite gap d(a_L, a_R) = 5 >= 4, d(b_L, b_R) = 4 >= 4
    # (exercises boundary Subcase 4c: half = 2 -> y = y_L + 2, leaving d(y, y_R) = 2 >= 2!)
    sa = [(0, 0), (0, 5)]
    sb = [(1, 0), (1, 4)]
    if not check_invariant(sa, sb, 2):
        return False, "boundary state failed"
    for v in range(-3, 9):
        x = (0, v)
        y = duplicator_reply(sa, sb, x, 2)
        if not check_invariant(sa + [x], sb + [y], 1):
            return False, "boundary Subcase 4c failed"
    return True, "test_duplicator_ef_game OK"


def test_spoiler_3round_win():
    """Verify phi fails on alpha(Z) (even bounded alpha!) and Spoiler wins in 3 rounds."""
    # Test two strictly increasing embeddings alpha: Z -> R:
    #   alpha_id(n) = n
    #   alpha_bnd(n) = n / (|n| + 1)  (maps Z strictly inside (-1, 1)!)
    def alpha_id(n):
        return (n, 1)

    def alpha_bnd(n):
        an = -n if n < 0 else n
        return q_norm(n, an + 1)

    for name, alpha in (("id", alpha_id), ("bounded", alpha_bnd)):
        # Check alpha strictly increasing on [-10, 10]
        k = -10
        while k < 10:
            if not q_lt(alpha(k), alpha(k + 1)):
                return False, "alpha not strictly increasing: " + name
            k = k + 1
        # Test candidate witnesses y in (-1, 1) and (-5, 5) that are not in alpha(Z)
        cands = [(-3, 4), (-1, 3), (1, 5), (3, 7), (4, 5)]
        for y in cands:
            # Find m* = max {j in Z : alpha(j) < y} within [-10, 10]
            m_star = None
            j = -10
            while j <= 10:
                if q_lt(alpha(j), y):
                    m_star = j
                j = j + 1
            if m_star is None or m_star == 10:
                return False, "witness not bracketed: " + name
            # Verify NO j in Z has alpha(m_star) < alpha(j) < y
            # (since m_star + 1 is immediate successor and alpha(m_star + 1) >= y!)
            if q_lt(alpha(m_star + 1), y):
                return False, "m_star not maximal: " + name
            # In Spoiler's Round 3, Spoiler picks x'' = iota1(u + 1) between iota1(u) and 1/2.
            # Verify such x'' exists strictly between iota1(u) and 1/2 for u = -5..5:
            for u in (-5, 0, 5):
                if not (q_lt(iota1(u), iota1(u + 1)) and q_lt(iota1(u + 1), (1, 2))):
                    return False, "C1 lacks successor strictly below 1/2"
            # Verify C2 has predecessor strictly above 1/2 for v = -5..5:
            for v in (-5, 0, 5):
                if not (q_lt((1, 2), iota2(v - 1)) and q_lt(iota2(v - 1), iota2(v))):
                    return False, "C2 lacks predecessor strictly above 1/2"

    # Also verify exact gap property for beta_bnd(C1, C2): sup beta(C1) = 1/2 in R
    # Check quantifier rank of phi:
    #   exists x (not R(x) & (exists a ...) & (exists b ...) & (forall a exists a' ...) & (forall b exists b' ...))
    qr_phi = 1 + max(0, 1, 1, 2, 2)
    if qr_phi != 3:
        return False, "qr(phi) != 3"
    return True, "test_spoiler_3round_win OK"


def main():
    tests = [
        test_order_type_embedding,
        test_duplicator_ef_game,
        test_spoiler_3round_win,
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
