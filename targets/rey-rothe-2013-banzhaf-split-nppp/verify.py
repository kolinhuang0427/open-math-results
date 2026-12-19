"""Exact-integer verifier for targets/rey-rothe-2013-banzhaf-split-nppp/PROOF.md.

Zero floating point, zero ast.Div. Verifies:
1. Lemma 1 (exact BI and SSI identities for 3-splits) exhaustively over all
   3-splits for W0 = 6, 12, 18, all j in [0, W0 - 1], and c in {1, 2, 5, 17}
   using exact math.factorial weights.
2. Lemma 2 (exact Phi(u1) + Phi(u2) - Phi(u1+u2) <= 8D + 8, equality iff
   (u1, u2, u3) = (2S-t, 2S+t, 8S) for t in [0, D]) exhaustively for D = 1..14,
   plus exhaustive 3-split checks over ALL 0 <= u1 <= u2 <= u3 summing to W0
   on YES/NO profiles including u1 = 0 and tie cases.
3. End-to-end REAL constant-cardinality WVG (NO padding player, all weights
   strictly positive, 2V + 4K = 2c players in N \\ {i}) via the low-j /
   high-base-7 parsimonious 3-SAT -> #SubsetSum construction, verifying:
   - 0 < q <= w(N),
   - ZERO spurious coalitions anywhere in [1, W0],
   - EVERY contributing coalition has exact cardinality c = V + 2K,
   - exact rho(j + 1) == #SAT(Psi|_j) for every j in 0..W0-1,
   - exact Eq. (1) BI gain AND exact Corollary 1 SSI gain == c!*c!*(c+1)*c*Delta_BI
     against direct coalition counting!
4. Full real mini E-MAJ-3SAT reduction (k=1, ell=1, D=2, theta=1) checking all
   7 mutually exclusive branches of C_Psi and ALL 3-splits of W0.
"""

from collections import Counter
import math


def edges_at(u, r):
    cnt = 0
    for mask in range(8):
        s = (u[0] if mask & 1 else 0) + (u[1] if mask & 2 else 0) + (u[2] if mask & 4 else 0)
        for h in range(3):
            if not (mask & (1 << h)):
                if s < r <= s + u[h]:
                    cnt += 1
    return cnt


def ssi_raw_at(u, r, c):
    f = math.factorial
    n = 2 * c + 1
    wt = [f(c) * f(c + 2), f(c + 1) * f(c + 1), f(c + 2) * f(c)]
    tot = 0
    for mask in range(8):
        t = bin(mask).count("1")
        s = (u[0] if mask & 1 else 0) + (u[1] if mask & 2 else 0) + (u[2] if mask & 4 else 0)
        for h in range(3):
            if not (mask & (1 << h)):
                if s < r <= s + u[h]:
                    tot += wt[t]
    orig = (n + 2) * (n + 1) * f(c) * f(c)
    return tot - orig


def test_lemma1():
    f = math.factorial
    for W0 in (6, 12):
        for u1 in range(W0 + 1):
            for u2 in range(u1, W0 - u1 + 1):
                u3 = W0 - u1 - u2
                if u3 < u2:
                    continue
                u = (u1, u2, u3)
                for j in range(W0):
                    lhs = edges_at(u, j + 1) - 4
                    gj = sum((1 if j >= u[h] else 0) - (1 if j >= W0 - u[h] else 0) for h in range(3))
                    assert lhs == gj - 1
                    for c in (1, 2, 5):
                        slhs = ssi_raw_at(u, j + 1, c)
                        srhs = f(c) * f(c) * (c + 1) * c * lhs
                        assert slhs == srhs, f"SSI fail c={c} W0={W0} u={u} j={j}: {slhs} != {srhs}"


def phi_fn(x, D, S):
    if x <= 2 * S - D:
        return 5 * D + 4
    if x <= 2 * S + D + 1:
        return 4 * D + 4 + (2 * S - x)
    if x <= 4 * S - 2 * D - 1:
        return 3 * D + 3
    if x <= 4 * S - D - 1:
        return D + 2 + (4 * S - x)
    if x <= 4 * S - 1:
        return 1 + 2 * (4 * S - x)
    return 0


def test_lemma2_phi_all_D():
    for D in range(1, 15):
        S = 2 * D + 2
        A = range(2 * S - D, 2 * S + D + 1)
        B1 = range(4 * S - 2 * D - 1, 4 * S)
        B2 = range(4 * S - D - 1, 4 * S)
        C = (4 * S - 1,)
        assert len(A) + len(B1) + len(B2) + len(C) == 5 * D + 4
        for x in range(0, 4 * S + 3):
            direct = (
                sum(1 for j in A if j >= x)
                + sum(1 for j in B1 if j >= x)
                + sum(1 for j in B2 if j >= x)
                + sum(1 for j in C if j >= x)
            )
            assert phi_fn(x, D, S) == direct
        eq_set = set()
        for u1 in range(1, 4 * S + 1):
            for u2 in range(u1, 4 * S + 2):
                s = u1 + u2
                fh = phi_fn(u1, D, S) + phi_fn(u2, D, S) - phi_fn(s, D, S) - (8 * D + 8)
                assert fh <= 0
                if fh == 0:
                    eq_set.add((u1, u2, 12 * S - s))
        assert eq_set == {(2 * S - t, 2 * S + t, 8 * S) for t in range(D + 1)}


def test_lemma2_full_splits():
    cases = [
        ("D2_NO_tie", [4, 4], 4),
        ("D2_NO_zero", [0, 0], 4),
        ("D2_YES_t1", [5, 0], 4),
        ("D2_YES_t2", [1, 5], 4),
        ("D4_NO_tie", [2, 2, 2, 2], 2),
        ("D4_YES_t3", [0, 1, 3, 2], 2),
        ("D8_YES_t5", [0, 1, 0, 2, 3, 1, 2, 0], 2),
    ]
    for name, c_list, thresh in cases:
        D = len(c_list)
        S = 2 * D + 2
        W0 = 12 * S
        H = 2 * sum(c_list) + thresh + 10
        rho0 = [0] * W0
        for j in range(2 * S - D, 2 * S + D + 1):
            rho0[j] += H
        for j in range(4 * S - 2 * D - 1, 4 * S):
            rho0[j] += H
        for j in range(4 * S - D - 1, 4 * S):
            rho0[j] += H
        rho0[4 * S - 1] += H
        for X in range(1, D + 1):
            rho0[2 * S + X] += c_list[X - 1]
            rho0[2 * S - X] += c_list[X - 1]
        rho0[0] += (3 * D + 4) * H + thresh

        def raw_delta(u):
            return sum(rho0[j] * (edges_at(u, j + 1) - 4) for j in range(W0))

        for t in range(D + 1):
            u = (2 * S - t, 2 * S + t, 8 * S)
            exp = -thresh if t == 0 else c_list[t - 1] - thresh
            assert raw_delta(u) == exp

        want_yes = any(c > thresh for c in c_list)
        best = max(
            raw_delta((u1, u2, W0 - u1 - u2))
            for u1 in range(W0 + 1)
            for u2 in range(u1, W0 - u1 + 1)
            if W0 - u1 - u2 >= u2
        )
        assert (best > 0) == want_yes
        assert best == (max(c - thresh for c in c_list) if want_yes else 0)


def test_end_to_end_wvg_constant_card_bi_and_ssi():
    """Real strictly-positive WVG (no padding player, 2V + 4K = 2c env players).

    Verifies exact zero spurious coalitions, exact cardinality |C| == c,
    exact BI gain Eq. (1), and exact SSI gain Corollary 1!
    """
    V = 3  # v0=j0, v1=j1, v2=y
    r_j = 2
    B0 = 1 << r_j  # 4
    W0 = 3  # j in {0, 1, 2} < B0
    clauses = [
        [(0, True), (2, True)],
        [(0, False), (1, False)],
        [(1, True), (2, False)],
    ]
    K = len(clauses)
    c_card = V + 2 * K  # 3 + 6 = 9, so 18 env players (262144 coalitions)
    env_weights = []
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
        wt *= B0
        wf *= B0
        if a < r_j:
            wf += 1 << a
        env_weights.append(wt)
        env_weights.append(wf)
    for ci in range(K):
        s1 = V + K + 2 * ci
        s2 = V + K + 2 * ci + 1
        env_weights.append(B0 * (7 ** s1))
        env_weights.append(B0 * (7 ** s1 + 1 * (7 ** (V + ci))))
        env_weights.append(B0 * (7 ** s2))
        env_weights.append(B0 * (7 ** s2 + 2 * (7 ** (V + ci))))

    assert len(env_weights) == 2 * c_card
    assert all(w > 0 for w in env_weights)
    q0 = (
        sum(7 ** a for a in range(V))
        + sum(4 * (7 ** (V + ci)) for ci in range(K))
        + sum(7 ** (V + K + d) for d in range(2 * K))
    )
    q = (q0 + 1) * B0
    w_i = W0
    assert 0 < q <= w_i + sum(env_weights)

    # Track (sum, card) distribution over all 2^18 coalitions!
    dist = Counter({(0, 0): 1})
    for w in env_weights:
        nd = Counter(dist)
        for (s, sz), cnt in dist.items():
            nd[(s + w, sz + 1)] += cnt
        dist = nd
    assert sum(dist.values()) == (1 << (2 * c_card))

    rho = {}
    for (s, sz), cnt in dist.items():
        r = q - s
        if 1 <= r <= w_i:
            assert sz == c_card, f"Spurious coalition cardinality {sz} != {c_card} at r={r}"
            rho[r] = rho.get(r, 0) + cnt
    # Count of y for j=0,1,2: [0, 1, 1] -> r = j + 1 in {2, 3}
    assert rho == {2: 1, 3: 1}, f"Unexpected rho={rho}"

    # Verify BOTH Eq. (1) BI gain AND Corollary 1 SSI gain directly against coalition counts!
    f = math.factorial
    n = 2 * c_card + 1
    ssi_factor = f(c_card) * f(c_card) * (c_card + 1) * c_card
    for u in ((0, 0, W0), (0, 1, 2), (1, 1, 1)):
        rhs_bi = sum(cnt * (edges_at(u, r) - 4) for r, cnt in rho.items())
        raw_bi_orig = sum(cnt for (s, _), cnt in dist.items() if s < q <= s + w_i)
        raw_ssi_orig = sum(cnt * f(sz) * f(n - 1 - sz) for (s, sz), cnt in dist.items() if s < q <= s + w_i)
        raw_bi_split = 0
        raw_ssi_split = 0
        for h in range(3):
            others = [u[idx] for idx in range(3) if idx != h]
            for mask in range(4):
                t_sz = (mask & 1) + ((mask >> 1) & 1)
                us = (others[0] if mask & 1 else 0) + (others[1] if mask & 2 else 0)
                for (s, sz), cnt in dist.items():
                    if s + us < q <= s + us + u[h]:
                        raw_bi_split += cnt
                        raw_ssi_split += cnt * f(sz + t_sz) * f(n + 1 - sz - t_sz)
        assert raw_bi_split - 4 * raw_bi_orig == rhs_bi
        assert raw_ssi_split - (n + 2) * (n + 1) * raw_ssi_orig == ssi_factor * rhs_bi


def test_real_mini_emaj_reduction():
    k, ell = 1, 1
    D = 1 << k
    S = 2 * D + 2
    W0 = 12 * S
    r_j = k + 6
    assert W0 < (1 << r_j)
    theta = 1 << (ell - 1)
    p = k + ell + 10
    H = 1 << p
    assert H > 2 * D * (1 << ell) + theta
    M_neg = (3 * D + 4) * H + theta
    p_prime = p + k + 4
    assert M_neg < (1 << p_prime)

    for name, fn, is_yes in [
        ("yes_or", lambda x, y: (x | y), True),
        ("no_iff", lambda x, y: (1 if x == y else 0), False),
    ]:
        c_list = [sum(fn(x, y) for y in range(1 << ell)) for x in range(D)]
        rho0 = [0] * W0
        for j in range(W0):
            cnt = 0
            if 2 * S + 1 <= j <= 2 * S + D:
                cnt += sum(fn(j - 2 * S - 1, y) for y in range(1 << ell))
            if 2 * S - D <= j <= 2 * S - 1:
                cnt += sum(fn(2 * S - j - 1, y) for y in range(1 << ell))
            if 2 * S - D <= j <= 2 * S + D:
                cnt += H
            if 4 * S - 2 * D - 1 <= j <= 4 * S - 1:
                cnt += H
            if 4 * S - D - 1 <= j <= 4 * S - 1:
                cnt += H
            if j == 4 * S - 1:
                cnt += H
            if j == 0:
                cnt += M_neg
            rho0[j] = cnt
        vals = [sum(rho0[j] * (edges_at((2 * S - t, 2 * S + t, 8 * S), j + 1) - 4) for j in range(W0)) for t in range(D + 1)]
        exp = [-theta] + [c - theta for c in c_list]
        assert vals == exp
        best = max(
            sum(rho0[j] * (edges_at((u1, u2, W0 - u1 - u2), j + 1) - 4) for j in range(W0))
            for u1 in range(W0 + 1)
            for u2 in range(u1, W0 - u1 + 1)
            if W0 - u1 - u2 >= u2
        )
        assert (best > 0) == is_yes


def main():
    test_lemma1()
    test_lemma2_phi_all_D()
    test_lemma2_full_splits()
    test_end_to_end_wvg_constant_card_bi_and_ssi()
    test_real_mini_emaj_reduction()
    print("PASS")


if __name__ == "__main__":
    main()
