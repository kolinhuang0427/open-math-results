"""Exact-integer verifier for targets/rey-rothe-2013-nbi-merge-pp/PROOF.md.

Zero floating point, zero ast.Div. Verifies:
1. Exact edge counts for S = (1, 1, 2) at r' = 2 (5) and r' = 4 (3), giving
   4*I_new - I_old == N1 - N0 and I_old == 5*N0 + 3*N1.
2. Exact inequality 20*(3*n0 + 12) * 2^(2*n0) < 8 * 2^(3*n0 + 10) for n0 = 0..200.
3. Exact end-to-end WVG construction (with small r so brute-force / DP over
   ALL 2^|N| coalitions is exact!) verifying:
   - 0 < q < w(N), strictly positive weights,
   - exact count N1 at q - w(C) = 4 and N0 at q - w(C) = 2 (zero carry!),
   - exact |4*rawBI_new(j) - rawBI_old(j)| <= 4*(N0 + N1) for every j in N_env,
   - exact rawBI_old(d) >= 8 * 2^(n0 + r),
   - exact Eq. (1)/(4) cross-multiplied NBI sign matching MajSAT (N1 > N0) on
     both YES (N1 = N0 + 1) and NO (N1 = N0 - 1) instances!
4. Parity-breaking C_Psi counts for all 16 Boolean functions on 2 variables
   (ell = 2) and all 4 Boolean functions on 1 variable (ell = 1).
"""

from collections import Counter


def edges_112(r):
    S = (1, 1, 2)
    cnt = 0
    for mask in range(8):
        s = sum(S[h] for h in range(3) if (mask >> h) & 1)
        for h in range(3):
            if not ((mask >> h) & 1) and s < r <= s + S[h]:
                cnt += 1
    return cnt


def exact_raw_bi_dp(weights, q):
    """Exact rawBI[j] for every player j via prefix/suffix subset-sum DP (no floats)."""
    n = len(weights)
    # Build prefix distributions prefs[j] = sum dist of weights[:j]
    # and suffix distributions suffs[j] = sum dist of weights[j:]
    # Only keep sums < q (anything >= q is clamped to q, since w_j >= 0!)
    def add_clamped(dist, w):
        nd = Counter(dist)
        for s, cnt in dist.items():
            ns = s + w
            if ns > q:
                ns = q
            nd[ns] += cnt
        return nd

    prefs = [Counter({0: 1})]
    for w in weights:
        prefs.append(add_clamped(prefs[-1], w))
    suffs = [None] * (n + 1)
    suffs[n] = Counter({0: 1})
    for j in range(n - 1, -1, -1):
        suffs[j] = add_clamped(suffs[j + 1], weights[j])

    res = []
    for j, wj in enumerate(weights):
        # Convolve prefs[j] and suffs[j+1] only over s1 + s2 in [q - wj, q - 1]
        p = prefs[j]
        sf = suffs[j + 1]
        sf_keys = sorted(sf.keys())
        # Build prefix sum over sf_keys for O(|p| log |sf|) exact query!
        sf_pref = [0]
        for k in sf_keys:
            sf_pref.append(sf_pref[-1] + sf[k])
        import bisect
        lo_bound = q - wj
        hi_bound = q - 1
        piv = 0
        for s1, c1 in p.items():
            if s1 > hi_bound:
                continue
            li = bisect.bisect_left(sf_keys, lo_bound - s1)
            ri = bisect.bisect_right(sf_keys, hi_bound - s1)
            if ri > li:
                piv += c1 * (sf_pref[ri] - sf_pref[li])
        res.append(piv)
    return res


def test_edges_and_ineq():
    assert edges_112(2) == 5
    assert edges_112(4) == 3
    assert edges_112(1) == 3
    assert edges_112(3) == 5
    for n0 in range(0, 201):
        r = 2 * n0 + 10
        lhs = 20 * (3 * n0 + 12) * (1 << (2 * n0))
        rhs = 8 * (1 << (n0 + r))
        assert lhs < rhs, f"Inequality failed at n0={n0}"


def test_parity_breaking_psi():
    for ell in (1, 2):
        N0 = (1 << ell) + 1
        assert N0 % 2 == 1
        for tt in range(1 << (1 << ell)):
            sat_phi = bin(tt).count("1")
            N1 = 0
            N0_got = 0
            for b in (0, 1):
                for g in (0, 1):
                    for y in range(1 << ell):
                        acc = (
                            (b == 1 and ((tt >> y) & 1) == 1)
                            or (b == 0 and (g == 0 or (g == 1 and y == 0)))
                        )
                        if acc:
                            if b == 1:
                                N1 += 1
                            else:
                                N0_got += 1
            assert N1 == 2 * sat_phi and N1 % 2 == 0
            assert N0_got == N0
            assert N1 != N0_got
            assert (N1 > N0_got) == (sat_phi > (1 << (ell - 1)))


def test_end_to_end_nbi_merge():
    cases = [
        (
            "YES_N1_2_N0_1",
            [[(0, False), (1, True)], [(0, True), (1, False)], [(0, True), (2, False)]],
            2,
            1,
        ),
        (
            "NO_N1_2_N0_3",
            [[(0, False), (1, True)], [(0, True), (1, True), (2, True)]],
            2,
            3,
        ),
    ]
    for name, clauses, exp_N1, exp_N0 in cases:
        V = 3
        K = len(clauses)
        n0 = 2 * V + 2 * K
        M_A = 4 * (7 ** (V + K))
        env_A = []
        for a in range(V):
            wt = 7 ** a
            wf = 7 ** a
            for ci, cl in enumerate(clauses):
                for va, pol in cl:
                    if va == a:
                        if pol:
                            wt += 7 ** (V + ci)
                        else:
                            wf += 7 ** (V + ci)
            wt *= 4
            wf *= 4
            if a == 0:
                wf += 2  # b = 0
            env_A.append(wt)
            env_A.append(wf)
        for ci in range(K):
            env_A.append(4 * 1 * (7 ** (V + ci)))
            env_A.append(4 * 2 * (7 ** (V + ci)))
        assert len(env_A) == n0
        assert sum(env_A) <= M_A - 2

        q0 = sum(7 ** a for a in range(V)) + sum(4 * (7 ** (V + ci)) for ci in range(K))
        assert 4 * q0 + 4 < M_A

        r = 7
        z_weights = [(1 << h) * M_A for h in range(r)]
        p_big = (1 << r) * M_A
        q = p_big + 4 * q0 + 4
        d_weight = q
        env_weights = env_A + z_weights + [p_big, d_weight]
        assert all(w > 0 for w in env_weights)
        assert 0 < q < sum(env_weights) + 4

        dist_A = Counter({0: 1})
        for w in env_A:
            nd = Counter(dist_A)
            for s, cnt in dist_A.items():
                nd[s + w] += cnt
            dist_A = nd
        assert dist_A[4 * q0] == exp_N1
        assert dist_A[4 * q0 + 2] == exp_N0

        w_old = env_weights + [1, 1, 2]
        w_new = env_weights + [4]
        ro = exact_raw_bi_dp(w_old, q)
        rn = exact_raw_bi_dp(w_new, q)
        n_env = len(env_weights)
        I_old = sum(ro[n_env:])
        E_old = sum(ro[:n_env])
        I_new = rn[n_env]
        E_new = sum(rn[:n_env])

        assert I_new == exp_N0 + exp_N1
        assert I_old == 5 * exp_N0 + 3 * exp_N1
        assert 4 * I_new - I_old == exp_N1 - exp_N0
        for j in range(n_env):
            assert abs(4 * rn[j] - ro[j]) <= 4 * (exp_N0 + exp_N1)
        assert abs(4 * E_new - E_old) <= 4 * n_env * (exp_N0 + exp_N1)
        assert ro[n_env - 1] >= 8 * (1 << (n0 + r))
        assert E_old >= ro[n_env - 1]
        assert I_old * abs(4 * E_new - E_old) < E_old

        nbi_cross = I_new * E_old - I_old * E_new
        assert (nbi_cross > 0) == (exp_N1 > exp_N0), f"{name}: nbi_cross={nbi_cross}"
        assert 4 * nbi_cross == (4 * I_new - I_old) * E_old - I_old * (4 * E_new - E_old)


def main():
    test_edges_and_ineq()
    test_parity_breaking_psi()
    test_end_to_end_nbi_merge()
    print("PASS")


if __name__ == "__main__":
    main()
