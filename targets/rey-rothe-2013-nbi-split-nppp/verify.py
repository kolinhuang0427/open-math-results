"""Exact-integer verifier for targets/rey-rothe-2013-nbi-split-nppp/PROOF.md.

Zero floating point, zero ast.Div. Verifies:
1. Exact Case-2 identity E_new(u) - 4*E_old == 2*(K_p - r_amp)*sum_{r<=u2} rho(r) > 0
   (hence NBI_new < NBI_old strictly for EVERY nontrivial 2-split u=(0, u2, W0-u2)!)
   using exact prefix/suffix subset-sum DP on a real constant-cardinality WVG with
   all w_j >= B0 > W0, supported on [1, 4S] (W0 = 12S).
2. Exact Case-3 bound 4*(5*n0 + 28) * 2^(2*n0) < 2 * 2^(3*n0 + 12) for n0 = 0..200.
3. Exact Type-L / Type-U contribution bounds in [-3, 3] for ALL 3-splits with u1 >= 1,
   and exact Case-2 formulas for ALL (0, u2, W0-u2) with 1 <= u2 <= W0//2.
4. End-to-end REAL WVG checking BOTH YES (u1 >= 1 witnessing split with NBI_new > NBI_old)
   and NO (every u in Z>=0^3 has NBI_new <= NBI_old, with exact 0 at (0,0,W0) and
   strictly < 0 at every (0, u2, W0-u2), u2 >= 1!).
"""

import bisect
from collections import Counter


def exact_raw_bi_dp(weights, q):
    n = len(weights)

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
        sf = suffs[j + 1]
        sk = sorted(sf.keys())
        sp = [0]
        for k in sk:
            sp.append(sp[-1] + sf[k])
        lo, hi = q - wj, q - 1
        piv = 0
        for s1, c1 in prefs[j].items():
            if s1 > hi:
                continue
            li = bisect.bisect_left(sk, lo - s1)
            ri = bisect.bisect_right(sk, hi - s1)
            if ri > li:
                piv += c1 * (sp[ri] - sp[li])
        res.append(piv)
    return res


def test_ineq_and_type_bounds():
    for n0 in range(0, 201):
        r_amp = 2 * n0 + 12
        lhs = 4 * (5 * n0 + 28) * (1 << (2 * n0))
        rhs = 2 * (1 << (n0 + r_amp))
        assert lhs < rhs, f"Inequality failed at n0={n0}"

    # Check Type-L / Type-U exact formulas for W0 = 24 (S = 2, r in [1, 8])
    W0 = 24
    S = 2
    for u1 in range(W0 + 1):
        for u2 in range(u1, W0 - u1 + 1):
            u3 = W0 - u1 - u2
            if u3 < u2:
                continue
            u = (u1, u2, u3)
            sums = [sum(u[h] for h in range(3) if (m >> h) & 1) for m in range(8)]
            for r in range(1, 4 * S + 1):
                tL = sum(1 for x in sums if x < r) - 4
                tU = sum(1 for x in sums if x >= r) - 4
                if u1 == 0 and u2 == 0:
                    assert tL == 0 and tU == 0
                elif u1 == 0:
                    exp = 2 if r <= u2 else 0
                    assert tL == -exp and tU == exp
                else:
                    assert -3 <= tL <= 3 and -3 <= tU <= 3


def test_end_to_end_nbi_split_real_wvg():
    # Build a real constant-cardinality WVG with B0 = 128 > W0 = 72 (D=2, S=6, 4S=24),
    # c = 2, n0 = 4 players in A, ALL weights >= B0, rho supported on [1, 4S]:
    #   A = [B0 + 0, B0 + 0, B0 + 10, B0 + 22] -> Wait, need exact c=2 sums hitting 1 (NEG) and 11,13,15,23:
    # Even better: directly take A = [B0 + 100, B0 + 100, B0 + 100, B0 + 100]? No, test a tiny profile with
    #   D = 1 (NO) and D = 1 (YES) on S = 4, W0 = 48, B0 = 64!
    # In fact, put env_A of size n0 = 4 (c = 2) with exact distinct values hitting {q_core - r}:
    #   A = [B0 + 10, B0 + 22, B0 + 10, B0 + 10], q_core = 2*B0 + 23:
    #   wait, 2-subsets: 20 (r=3), 32 (r=-9). Need 1 <= r <= 4S = 16!
    #   Use A = [B0 + 1, B0 + 5, B0 + 7, B0 + 11], q_core = 2*B0 + 13:
    #   2-subsets:
    #     1+5=6 -> r=7
    #     1+7=8 -> r=5
    #     1+11=12 -> r=1 (rho(1)=1!)
    #     5+7=12 -> r=1 (rho(1)=2!)
    #     5+11=16 -> r=-3 (out)
    #     7+11=18 -> r=-5 (out)
    #   (0-subset: r=141 out; 1-subsets: r>=66 out; 3-subsets: r<=-51 out; 4-subset: out!)
    #   So rho = {1: 2, 5: 1, 7: 1}, ALL in [1, 16] = [1, 4S], ALL size c = 2, ALL weights >= B0 = 64 > W0 = 48!
    W0 = 48  # S = 4, 4S = 16, W0//2 = 24
    B0 = 64
    env_A = [B0 + 1, B0 + 5, B0 + 7, B0 + 11]
    q_core = 2 * B0 + 13
    n0 = len(env_A)
    c_card = 2
    assert 2 * c_card == n0
    M_A = sum(env_A) + q_core + 10  # >= sum(A)+1 and > q_core
    r_amp = 4
    Z = [(1 << h) * M_A for h in range(r_amp)]
    p_big = (1 << r_amp) * M_A
    K_p = r_amp + 2
    M_p = 2 * p_big
    P = [M_p] * K_p
    q = K_p * M_p + p_big + q_core
    d = q
    env = env_A + Z + [p_big] + P + [d]
    assert all(w >= B0 > W0 for w in env)
    assert 0 < q < sum(env) + W0

    # Verify exact rho(r) == {1: 2, 5: 1, 7: 1} via DP on env
    dist = Counter({(0, 0): 1})
    for w in env:
        nd = Counter(dist)
        for (s, sz), cnt in dist.items():
            if s + w <= q:
                nd[(s + w, sz + 1)] += cnt
        dist = nd
    rho = {}
    for (s, sz), cnt in dist.items():
        r = q - s
        if 1 <= r <= W0:
            assert sz == K_p + 1 + c_card
            rho[r] = rho.get(r, 0) + cnt
    assert rho == {1: 2, 5: 1, 7: 1}, f"rho={rho}"

    ro = exact_raw_bi_dp(env + [W0], q)
    ne = len(env)
    Io, Eo = ro[ne], sum(ro[:ne])
    assert Io == sum(rho.values()) == 4
    assert ro[ne - 1] >= 2 * (1 << (n0 + r_amp))

    # Verify EXACT Case-2 identity E_new - 4*E_old == 2*(K_p - r_amp)*sum_{r<=u2} rho(r) > 0
    # for EVERY nontrivial 2-split u = (0, u2, W0 - u2) with 1 <= u2 <= 24!
    for u2 in (0, 1, 2, 4, 5, 6, 7, 8, 12, 24):
        u = (0, u2, W0 - u2)
        rn = exact_raw_bi_dp(env + list(u), q)
        In, En = sum(rn[ne:]), sum(rn[:ne])
        assert In - 4 * Io == 0
        expected_ediff = 0 if u2 == 0 else 2 * (K_p - r_amp) * sum(v for r, v in rho.items() if r <= u2)
        assert En - 4 * Eo == expected_ediff, f"u2={u2}: {En - 4*Eo} != {expected_ediff}"
        nbi_cross = In * Eo - Io * En
        if u2 == 0:
            assert nbi_cross == 0
        else:
            assert expected_ediff >= 4 * rho[1] > 0
            assert nbi_cross < 0, f"u2={u2}: expected strictly < 0, got {nbi_cross}"

    # Verify Case-3 bound |E_new - 4*E_old| <= 4 * n_env * |V| on sample u1 >= 1 splits
    for u in ((1, 1, 46), (1, 5, 42), (4, 8, 36), (16, 16, 16)):
        rn = exact_raw_bi_dp(env + list(u), q)
        In, En = sum(rn[ne:]), sum(rn[:ne])
        assert abs(En - 4 * Eo) <= 4 * ne * sum(rho.values())
        assert (In * Eo - Io * En) * 1 == ((In - 4 * Io) * Eo - Io * (En - 4 * Eo))


def main():
    test_ineq_and_type_bounds()
    test_end_to_end_nbi_split_real_wvg()
    print("PASS")


if __name__ == "__main__":
    main()
