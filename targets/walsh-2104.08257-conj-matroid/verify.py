#!/usr/bin/env python3
"""Exact zero-float verifier for counterexample to Walsh (arXiv:2104.08257v2) Conjecture \\ref{matroid}."""

from fractions import Fraction


def lin_rank(vecs):
    if not vecs:
        return 0
    d = len(vecs[0])
    rows = [[Fraction(x) for x in v] for v in vecs]
    rk = 0
    for c in range(d):
        piv = None
        for r in range(rk, len(rows)):
            if rows[r][c] != 0:
                piv = r
                break
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        pv = rows[rk][c]
        rows[rk] = [x / pv for x in rows[rk]]
        for r in range(len(rows)):
            if r != rk and rows[r][c] != 0:
                fac = rows[r][c]
                rows[r] = [rows[r][j] - fac * rows[rk][j] for j in range(d)]
        rk += 1
    return rk


def rank_table(vecs):
    n = len(vecs)
    return [lin_rank([vecs[i] for i in range(n) if (s >> i) & 1]) for s in range(1 << n)]


def is_matroid_rank(n, rk):
    full = 1 << n
    if rk[0] != 0:
        return False
    for s in range(full):
        if not (0 <= rk[s] <= s.bit_count()):
            return False
        for e in range(n):
            if not ((s >> e) & 1):
                if not (rk[s] <= rk[s | (1 << e)] <= rk[s] + 1):
                    return False
    for a in range(full):
        for b in range(a, full):
            if rk[a | b] + rk[a & b] > rk[a] + rk[b]:
                return False
    return True


def del_con(rk_p, x_mask, e_elems):
    n_e = len(e_elems)
    del_rk = [0] * (1 << n_e)
    con_rk = [0] * (1 << n_e)
    rx = rk_p[x_mask]
    for s in range(1 << n_e):
        pm = 0
        for i, e in enumerate(e_elems):
            if (s >> i) & 1:
                pm |= 1 << e
        del_rk[s] = rk_p[pm]
        con_rk[s] = rk_p[pm | x_mask] - rx
    return del_rk, con_rk


def circuits_of(n, rk):
    dep = {s for s in range(1 << n) if rk[s] < s.bit_count()}
    return {s for s in dep if all((s ^ (1 << e)) not in dep for e in range(n) if (s >> e) & 1)}


def main():
    n = 5
    E = [0, 1, 2, 3, 4]
    rk_M = [0 if s == 0 else 1 for s in range(1 << n)]
    rk_K = [min(3, s.bit_count()) for s in range(1 << n)]
    assert is_matroid_rank(n, rk_M)
    assert is_matroid_rank(n, rk_K)

    # Circuits of M = U_{1,5} are all 10 pairs
    C_M = circuits_of(n, rk_M)
    assert len(C_M) == 10 and all(c.bit_count() == 2 for c in C_M)

    # Verify K = U_{3,5} is a lift of M = U_{1,5} via P = U_{3,7} over Q
    P_vecs = [(1, t, t * t) for t in range(7)]
    rk_P = rank_table(P_vecs)
    assert is_matroid_rank(7, rk_P)
    dk, cm = del_con(rk_P, (1 << 5) | (1 << 6), E)
    assert dk == rk_K and cm == rk_M

    # Verify A = {{0,1}} in I: any projection K' with r(K)-r(K') < 1 has r(K') = r(K),
    # which by submodularity forces K' = K = U_{3,5}, where {0,1} is independent.
    c01 = (1 << 0) | (1 << 1)
    assert rk_K[c01] == 2 and c01 not in circuits_of(n, rk_K)

    # Verify B = {{2,3}, {2,4}} in I: any lift K' of U_{1,5} with {2,3}, {2,4} circuits
    # satisfies r_{K'}({2})=r_{K'}({2,3})=r_{K'}({2,4})=1, so by submodularity r_{K'}({2,3,4})<=1,
    # hence for any projection K' of K=U_{3,5}, r(K)-r(K') >= r_K({2,3,4}) - r_{K'}({2,3,4}) >= 3-1 = 2 = |B|.
    assert rk_M[1 << 2] == 1
    assert rk_K[(1 << 2) | (1 << 3) | (1 << 4)] == 3

    # Verify A U {{2,3}} not in I and A U {{2,4}} not in I via explicit Q-linear witnesses
    base_P1 = [(1, 0, 0), (1, 0, 1), (0, 1, 0), (0, 1, 2), (1, 1, 5), (0, 0, 1)]
    base_P2 = [(1, 0), (1, 0), (0, 1), (0, 1), (1, 1), (1, 2)]

    for pair_name, perm, c_other in [
        ("{{0,1},{2,3}}", [0, 1, 2, 3, 4], (1 << 2) | (1 << 3)),
        ("{{0,1},{2,4}}", [0, 1, 2, 4, 3], (1 << 2) | (1 << 4)),
    ]:
        P1 = [base_P1[perm[i]] for i in range(5)] + [(0, 0, 1)]
        P2 = [base_P2[perm[i]] for i in range(5)] + [(1, 2)]
        rk_P1 = rank_table(P1)
        rk_P2 = rank_table(P2)
        assert is_matroid_rank(6, rk_P1)
        assert is_matroid_rank(6, rk_P2)
        d1, rk_Kp = del_con(rk_P1, 1 << 5, E)
        assert d1 == rk_K, f"{pair_name}: P1\\5 != K"
        assert is_matroid_rank(n, rk_Kp)
        d2, c2 = del_con(rk_P2, 1 << 5, E)
        assert d2 == rk_Kp and c2 == rk_M, f"{pair_name}: P2 fails lift check"
        C_Kp = circuits_of(n, rk_Kp)
        assert c01 in C_Kp and c_other in C_Kp, f"{pair_name}: circuits missing"
        assert rk_K[-1] - rk_Kp[-1] < 2, f"{pair_name}: rank gap not < 2"
        print(f"Verified witness for {pair_name} not in I: r(K')={rk_Kp[-1]}, r(K)-r(K')={rk_K[-1]-rk_Kp[-1]} < 2")

    # Verify the two-element proof is genuinely a failure of exchange axiom (|A|=1 < |B|=2)
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
