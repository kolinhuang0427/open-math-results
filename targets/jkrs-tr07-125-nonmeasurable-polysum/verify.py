#!/usr/bin/env python3
"""
Exact zero-float verifier for targets/jkrs-tr07-125-nonmeasurable-polysum/
(ECCC TR07-125 §6 / JKRS 2009: Theorem 17 without measurability fails in ZFC
with k = 1 non-adaptive query).

Note: The main theorem is a transfinite ZFC construction using AC (so no finite
script can enumerate L = {H_{r, alpha}}). This script checks every finite
algebraic and combinatorial lemma in the proof using exact integer arithmetic:
1. Base-(d+1) moment curve q_r = (r, r^{d+1}, ..., r^{(d+1)^{n-1}}) gives exact
   monomial evaluations r^0, ..., r^{D-1} with D = (d+1)^n.
2. Exact Vandermonde determinant != 0 (hence unique intersection of any D distinct
   special hyperplanes H_{r_j, alpha_j}).
3. Claim 1(1) explicit separating polynomial p(x) = alpha + c(x_1 - r) in V.
4. Finite mock of the network-closure / Davies partition / cofinite concentration /
   1-query recovery algorithm logic.
"""
from __future__ import annotations
import itertools


def det_int(mat):
    """Exact integer determinant via Bareiss algorithm (zero floats)."""
    n = len(mat)
    A = [[int(x) for x in row] for row in mat]
    sign = 1
    prev_pivot = 1
    for k in range(n):
        if A[k][k] == 0:
            swap_r = None
            for r in range(k + 1, n):
                if A[r][k] != 0:
                    swap_r = r
                    break
            if swap_r is None:
                return 0
            A[k], A[swap_r] = A[swap_r], A[k]
            sign = -sign
        pivot = A[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                A[i][j] = (A[i][j] * pivot - A[i][k] * A[k][j]) // prev_pivot
            A[i][k] = 0
        prev_pivot = pivot
    return sign * A[n - 1][n - 1]


def moment_point(n, d, r):
    base = d + 1
    return tuple(r ** (base ** i) for i in range(n))


def eval_monomial(exp_tuple, pt):
    val = 1
    for x, e in zip(pt, exp_tuple):
        val *= x ** e
    return val


def main():
    # 1. Verify base-(d+1) moment curve maps monomials bijectively to 1, r, ..., r^{D-1}
    #    and exact Vandermonde determinant matches prod_{i<j}(r_j - r_i) != 0.
    for n, d in [(1, 2), (2, 2), (3, 2), (2, 1), (2, 3), (1, 5)]:
        base = d + 1
        D = base ** n
        assert D >= 2
        exps = []
        for idx in range(D):
            tmp = idx
            digits = []
            for _ in range(n):
                digits.append(tmp % base)
                tmp //= base
            assert tmp == 0
            exps.append(tuple(digits))
        assert len(exps) == len(set(exps)) == D
        # Check m_idx(q_r) == r^idx
        for r in (1, 2, 3, 7):
            pt = moment_point(n, d, r)
            for idx, e in enumerate(exps):
                assert eval_monomial(e, pt) == r ** idx
        # Check Vandermonde determinant for D distinct points r_1..r_D
        if D <= 10:
            rs = list(range(1, D + 1))
            V = [[eval_monomial(e, moment_point(n, d, r)) for e in exps] for r in rs]
            expected = 1
            for i in range(D):
                for j in range(i + 1, D):
                    expected *= rs[j] - rs[i]
            dv = det_int(V)
            assert dv == expected and dv != 0, (n, d, dv, expected)
    print("[OK] base-(d+1) monomial bijection & exact Vandermonde det verified")

    # 2. Verify Claim 1(1) separating polynomial p(x) = alpha + c(x_1 - r) in V (for d >= 1)
    for r, rp, alpha, alphap in [
        (1, 1, 0, 5), (1, 2, 3, 4), (1, 2, 3, 3), (5, 2, -7, -10), (3, 10, 4, 18)
    ]:
        if r == rp:
            assert alpha != alphap
            # constant p === alpha separates
            assert alpha == alpha and alpha != alphap
        else:
            c = 1 if alpha + (rp - r) != alphap else 2
            val_r = alpha + c * (r - r)
            val_rp = alpha + c * (rp - r)
            assert val_r == alpha and val_rp != alphap
    print("[OK] Claim 1(1) explicit separating polynomial verified")

    # 3. Finite sanity model of network closure + tree partition + cofinite concentration
    #    Use polynomials over Z_11 of degree <= 1 (D=2, 1 variable, q_r = r for r in 1..10):
    #    Two distinct lines H_{r,a} and H_{r',a'} intersect in <= 1 poly p(x) = c0 + c1*x.
    p_mod = 11
    D = 2
    V_polys = [(c0, c1) for c0 in range(p_mod) for c1 in range(p_mod)]
    R_pts = list(range(1, p_mod))
    L_all = {(r, a) for r in R_pts for a in range(p_mod)}

    def L_of(poly):
        c0, c1 = poly
        return {(r, (c0 + c1 * r) % p_mod) for r in R_pts}

    def close_net(M):
        cur = set(M)
        while True:
            nxt = set(cur)
            for poly in V_polys:
                lp = L_of(poly)
                if len(cur & lp) >= D:
                    nxt |= lp
            if nxt == cur:
                return cur
            cur = nxt

    # Build a 2-level filtration (analogue of Davies recursion) and check partition + cofinite property
    L_list = sorted(L_all)
    cuts = [20, 40, 60, 80, len(L_list)]
    nets = [close_net(L_list[:c]) for c in cuts]
    assert nets[-1] == L_all
    for i in range(len(nets) - 1):
        assert nets[i] <= nets[i + 1]
    cells = [nets[0]] + [nets[i] - nets[i - 1] for i in range(1, len(nets))]
    # Check partition
    assert set().union(*cells) == L_all
    for i in range(len(cells)):
        for j in range(i + 1, len(cells)):
            assert not (cells[i] & cells[j])
    # Check Claim 4: for every poly, at most D-1 = 1 index r falls below its max cell!
    for poly in V_polys:
        lp = L_of(poly)
        idx_map = {}
        for h in lp:
            for ci, cell in enumerate(cells):
                if h in cell:
                    idx_map[h] = ci
                    break
        max_c = max(idx_map.values())
        below = [h for h, ci in idx_map.items() if ci < max_c]
        assert len(below) <= D - 1, (poly, max_c, below)
        # Check P(nets[max_c]) contains poly
        assert len(nets[max_c] & lp) >= D
    print("[OK] finite Z_11 network-closure, partition, and <= (D-1) exception bound verified")

    # 4. Verify Claim 1(3) exact count on Z_11 for D=2 (all pairs of distinct hyperplanes)
    for h1, h2 in itertools.combinations(sorted(L_all), 2):
        hits = [poly for poly in V_polys if h1 in L_of(poly) and h2 in L_of(poly)]
        assert len(hits) <= 1
    print("[OK] Z_11 pairwise hyperplane intersection <= 1 verified (all pairs)")

    print("PASS")


if __name__ == "__main__":
    main()
