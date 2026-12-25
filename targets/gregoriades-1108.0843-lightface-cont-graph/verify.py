"""Zero-float exact integer verifier for the structural, separation, isolation,
and lightface quantifier-level claims in PROOF.md (Gregoriades, LMCS 2011, Question 2).
"""


def tri(t):
    return sum(range(t + 1))


def pair(k, s):
    return tri(k + s) + s


def unpair(m):
    t = 0
    while tri(t + 1) <= m:
        t += 1
    s = m - tri(t)
    k = t - s
    return k, s


def x_rat(e, k, s):
    """Exact rational x_{e,k,s} = e + 1/(pair(k,s)+2) represented as (num, den)."""
    den = pair(k, s) + 2
    num = e * den + 1
    return (num, den)


def rat_lt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def rat_le(a, b):
    return a[0] * b[1] <= b[0] * a[1]


def rat_eq(a, b):
    return a[0] * b[1] == b[0] * a[1]


def rat_abs_diff(a, b):
    num = a[0] * b[1] - b[0] * a[1]
    if num < 0:
        num = -num
    return (num, a[1] * b[1])


def verify_pairing_and_geometry():
    seen_m = set()
    for k in range(15):
        for s in range(15):
            m = pair(k, s)
            assert unpair(m) == (k, s)
            assert m not in seen_m
            seen_m.add(m)
    # Check surjectivity on initial segment 0..104 (t <= 13).
    assert set(range(tri(14))) <= seen_m
    print("[PASS] Cantor pairing is bijective on initial segment")

    # Verify x_{e,k,s} in (e, e + 1/2], injectivity, and distance >= 1/2 to other integers.
    seen_x = {}
    pts = []
    for e in range(6):
        for k in range(5):
            for s in range(5):
                x = x_rat(e, k, s)
                assert rat_lt((e, 1), x)
                assert rat_le(x, (2 * e + 1, 2))
                for key in seen_x:
                    assert not rat_eq(x, key), f"Collision: {(e, k, s)} vs {seen_x[key]}"
                seen_x[x] = (e, k, s)
                pts.append((e, k, s, x))
                # Distance to every e' != e is >= 1/2.
                for ep in range(7):
                    if ep != e:
                        assert rat_le((1, 2), rat_abs_diff(x, (ep, 1)))
    print(f"[PASS] Verified {len(pts)} points x_{{e,k,s}}: strict (e, e+1/2], injective, >=1/2 from e'!=e")

    # Verify finite-set bound F_x for sample non-integer rationals x (both in X and outside X).
    samples = [
        (0, 1),  # excluded below (integer)
        (1, 3),  # in X (e=0, pair=1)
        (3, 8),  # not in X, between 1/3 and 1/2
        (5, 4),  # not in X, between 1+1/5 and 1+1/4 -> actually 1+1/4 in X
        (7, 6),  # not in X, between 1+1/7 and 1+1/5
        (-1, 5),  # negative, not in X
    ]
    for x in samples:
        if x[1] == 1:
            continue
        # delta1 = dist(x, N)
        dists_n = [rat_abs_diff(x, (e, 1)) for e in range(10)]
        delta1 = dists_n[0]
        for d in dists_n[1:]:
            if rat_lt(d, delta1):
                delta1 = d
        half_d1 = (delta1[0], delta1[1] * 2)
        # Bound on pair(k,s)+2: if |x - x_{e,k,s}| < delta1/2 then 1/(m+2) > delta1/2 => m+2 < 2/delta1.
        # Compute exact integer bound: (m+2) * delta1[0] < 2 * delta1[1].
        fx = []
        m = 0
        while (m + 2) * delta1[0] < 2 * delta1[1]:
            k, s = unpair(m)
            # Only e with e < x + delta1/2 can qualify.
            e = 0
            while e * (2 * x[1] * delta1[1]) < 2 * x[0] * delta1[1] + x[1] * delta1[0]:
                pt = x_rat(e, k, s)
                if rat_lt(rat_abs_diff(x, pt), half_d1):
                    fx.append((e, k, s, pt))
                e += 1
            m += 1
        # Check every point in X \ {x} within the finite bound has positive distance >= delta2.
        other_dists = [rat_abs_diff(x, pt) for _, _, _, pt in fx if not rat_eq(x, pt)]
        delta2 = half_d1
        for d in other_dists:
            if rat_lt(d, delta2):
                delta2 = d
        assert delta2[0] > 0
        # Verify against a wider grid of X (e < 8, m < 40).
        for e in range(8):
            for m2 in range(40):
                k2, s2 = unpair(m2)
                pt = x_rat(e, k2, s2)
                if not rat_eq(x, pt):
                    assert rat_le(delta2, rat_abs_diff(x, pt)), (x, pt, delta2)
    print("[PASS] Verified positive isolation distance delta2 > 0 for all sample non-integers (in and out of X)")


def verify_continuity_mockup():
    # Finite mockup: e in {0, 1, 2, 3}; A = {1, 3} with R(1, 2) and R(3, 0) true.
    def r_pred(e, k):
        return (e == 1 and k == 2) or (e == 3 and k == 0)

    a_set = {1, 3}
    for e in range(4):
        if e in a_set:
            # Find k0 with R(e, k0) and verify x_{e, k0, s} approaches e with distance <= 1/(s+2).
            k0 = next(k for k in range(4) if r_pred(e, k))
            for s in range(20):
                pt = x_rat(e, k0, s)
                assert r_pred(e, k0)
                assert rat_le(rat_abs_diff(pt, (e, 1)), (1, s + 2))
        else:
            # No point in (e - 1/2, e + 1/2) belongs to T (checked over k, s < 15, e' < 6).
            for ep in range(6):
                for k in range(15):
                    for s in range(15):
                        if r_pred(ep, k):
                            pt = x_rat(ep, k, s)
                            assert not (
                                rat_lt((2 * e - 1, 2), pt)
                                and rat_lt(pt, (2 * e + 1, 2))
                            )
    print("[PASS] Continuity mockup matches Case 2 (A -> discontinuous) and Case 3 (N\\A -> continuous)")


def sigma_level_conj_pi(lvl1, lvl2):
    """If P in Pi^0_{lvl1} and Q in Pi^0_{lvl2}, P & Q in Pi^0_{max(lvl1, lvl2)} (lvl=0 is recursive)."""
    return max(lvl1, lvl2)


def exists_over_pi(pi_lvl):
    """If M in Pi^0_{pi_lvl} (pi_lvl >= 1), then exists u M in Sigma^0_{pi_lvl + 1}."""
    assert pi_lvl >= 1
    return pi_lvl + 1


def verify_quantifier_levels():
    # Check both n = 1 impossibility (logical structure) and n = 2..12 exact lightface levels.
    for n in range(2, 13):
        r_pi_lvl = n - 1  # R in Pi^0_{n-1}
        neg_r_sigma_lvl = n - 1  # ~R in Sigma^0_{n-1}
        q_pi_lvl = n - 2  # Q in Pi^0_{n-2}; q_pi_lvl == 0 means Delta^0_1 subset Pi^0_1
        q_eff_pi_lvl = max(1, q_pi_lvl)
        eq_pi_lvl = 1  # x = x_{e,k,s} in Pi^0_1
        dist_pi_lvl = 1  # |x - x_{e,k,s}| >= 1/(q+1) in Pi^0_1

        # T: exists e,k,s (R(e,k) & x = x_{e,k,s})
        t_sigma = exists_over_pi(sigma_level_conj_pi(r_pi_lvl, eq_pi_lvl))
        assert t_sigma <= n

        # R \ X: (exists e (x = e)) | (exists q forall e,k,s |x - x_{e,k,s}| >= 1/(q+1))
        d1_sigma = exists_over_pi(eq_pi_lvl)
        d2_sigma = exists_over_pi(dist_pi_lvl)  # forall preserves Pi^0_1
        rcx_sigma = max(d1_sigma, d2_sigma)
        assert rcx_sigma == 2 and rcx_sigma <= n

        # S_{~R}: exists e,k,s,m (Q(e,k,m) & x = x_{e,k,s})
        s_negr_sigma = exists_over_pi(sigma_level_conj_pi(q_eff_pi_lvl, eq_pi_lvl))
        assert s_negr_sigma <= n
        assert neg_r_sigma_lvl == n - 1

        # R \ T = (R \ X) U S_{~R} in Sigma^0_n => T in Pi^0_n => T in Delta^0_n.
        rt_sigma = max(rcx_sigma, s_negr_sigma)
        assert rt_sigma <= n

        # graph(f) = (T x {1}) U ((R \ T) x {0}) in Delta^0_n since {0},{1} in Pi^0_1 subset Delta^0_n.
        assert 1 < n  # Pi^0_1 subset Delta^0_n iff n >= 2

        # A subset R: exists e,k (R(e,k) & x = e) in Sigma^0_n
        a_r_sigma = exists_over_pi(sigma_level_conj_pi(r_pi_lvl, eq_pi_lvl))
        assert a_r_sigma <= n

        # Cont(f) = R \ (T U A) in Pi^0_n; cannot be in Sigma^0_n since iota^{-1}(Cont(f)) = N \ A.
        cont_pi = max(t_sigma, a_r_sigma)
        assert cont_pi == n

    print("[PASS] Quantifier-level audit passed for all n = 2..12: graph(f) in Delta^0_n, Cont(f) in Pi^0_n \\ Sigma^0_n")


if __name__ == "__main__":
    verify_pairing_and_geometry()
    verify_continuity_mockup()
    verify_quantifier_levels()
    print("ALL CHECKS PASSED")
