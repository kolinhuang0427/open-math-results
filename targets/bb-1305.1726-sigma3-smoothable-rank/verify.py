#!/usr/bin/env python3
"""Exact pure-stdlib verifier (zero floats) for bb-1305.1726-sigma3-smoothable-rank.

Verifies the constructive counterexample from PROOF.md for m = 1, ..., 6:
1. Step 1: exact upper-triangular witness basis F_i verifying linear independence
   of Phi_0, ..., Phi_m in U^* (dim U = 4m+3, dim W = 3m+3).
2. Step 2: exact closed-immersion witness F (and full matrix rank) verifying
   Phi_0, ..., Phi_{m-1} remain linearly independent modulo I(Z) for length-2
   subschemes Z supported on {0, 1, -1, 2, 3, inf} plus irreducible quadratics.
3. Step 3: exact polynomial identity sum_{a in {0,1,-1}} F(a+s,1) = sum_{j=0}^D Phi_j(F) s^j
   verified for every basis monomial S^k T^{D-k} at exact rational s values.
4. Step 4: exact witness F(S,T) = Q(S,T) S^{m-k0} (S^2-T^2)^{m+1} T^{m-r+k0}
   verifying deg F = D, Q | F, F in W, and Phi_m(F) = (-1)^{m+1} Q_tilde(0,1) != 0
   for every divisor Q of length 1 <= r <= m supported on {0, 1, -1, 2, inf},
   plus irreducible quadratic/cubic test divisors (non-rational closed points).
5. Step 5: exact check that Phi_m vanishes on all of Q_0 * k[S,T]_{D-(3m+3)},
   confirming p in <(m+1)[0] + (m+1)[1] + (m+1)[-1]> and sr_X(p) <= 3m+3.
"""
from fractions import Fraction
from itertools import combinations_with_replacement
import math


def poly_mul(p, q):
    r = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a:
            for j, b in enumerate(q):
                if b:
                    r[i + j] += a * b
    return r


def poly_pow(p, e):
    r = [Fraction(1)]
    for _ in range(e):
        r = poly_mul(r, p)
    return r


def pad(p, length):
    assert len(p) <= length
    return p + [Fraction(0)] * (length - len(p))


def phi_on_monomial(k, j):
    # Phi_j(S^k T^{D-k}) = [u^j] (u^k + (1+u)^k + (-1+u)^k)
    if j > k:
        return Fraction(0)
    total = Fraction(0)
    for a in (Fraction(0), Fraction(1), Fraction(-1)):
        total += Fraction(math.comb(k, j)) * (a ** (k - j))
    return total


def eval_phi(phi_mat, f, j):
    return sum(phi_mat[j][k] * f[k] for k in range(len(f)))


def rank_q(rows):
    if not rows:
        return 0
    nrows = len(rows)
    ncols = len(rows[0])
    A = [list(r) for r in rows]
    rk = 0
    for c in range(ncols):
        piv = next((i for i in range(rk, nrows) if A[i][c] != 0), None)
        if piv is None:
            continue
        A[rk], A[piv] = A[piv], A[rk]
        pv = A[rk][c]
        A[rk] = [x / pv for x in A[rk]]
        for i in range(nrows):
            if i != rk and A[i][c] != 0:
                fac = A[i][c]
                A[i] = [A[i][j] - fac * A[rk][j] for j in range(ncols)]
        rk += 1
    return rk


def check_m(m):
    D = 4 * m + 2
    phi_mat = [[phi_on_monomial(k, j) for k in range(D + 1)] for j in range(m + 1)]
    s2_minus_1_pow = poly_pow([Fraction(-1), Fraction(0), Fraction(1)], m + 1)

    # Step 1: explicit upper-triangular basis F_i = S^i (S^2 - T^2)^{m+1} T^{2m-i}
    U_mat = []
    for i in range(m + 1):
        assert 2 * m - i >= 0
        fi = pad([Fraction(0)] * i + s2_minus_1_pow, D + 1)
        row = [eval_phi(phi_mat, fi, j) for j in range(m + 1)]
        for j in range(i):
            assert row[j] == 0
        assert row[i] == Fraction((-1) ** (m + 1))
        U_mat.append(row)
    assert rank_q(U_mat) == m + 1

    # Step 2: smooth embedding (length-2 divisors Z)
    emb_pts = [Fraction(0), Fraction(1), Fraction(-1), Fraction(2), Fraction(3), None]
    emb_qs = []
    for comb in combinations_with_replacement(emb_pts, 2):
        q = [Fraction(1)]
        for pt in comb:
            if pt is not None:
                q = poly_mul(q, [-pt, Fraction(1)])
        emb_qs.append((set(comb), q))
    # Add irreducible quadratic (over Q): t^2 + 1 and t^2 - 2 (no roots in {0,1,-1})
    emb_qs.append((set(), [Fraction(1), Fraction(0), Fraction(1)]))
    emb_qs.append((set(), [Fraction(-2), Fraction(0), Fraction(1)]))

    for supp, q in emb_qs:
        a = next(x for x in (Fraction(0), Fraction(1), Fraction(-1)) if x not in supp)
        b, c = [x for x in (Fraction(0), Fraction(1), Fraction(-1)) if x != a]
        ell = 2 - (len(q) - 1)
        M_emb = []
        for rr in range(m):
            assert 2 * m - rr >= 0
            f = poly_mul(q, poly_pow([-b, Fraction(1)], m))
            f = poly_mul(f, poly_pow([-c, Fraction(1)], m))
            f = poly_mul(f, poly_pow([-a, Fraction(1)], rr))
            assert D - (len(f) - 1) >= ell
            f = pad(f, D + 1)
            row = [eval_phi(phi_mat, f, j) for j in range(m)]
            for j in range(rr):
                assert row[j] == 0
            assert row[rr] != 0
            M_emb.append(row)
        assert rank_q(M_emb) == m

    # Step 3: exact polynomial identity for all monomials k in 0..D at s in {1/5, -2/7, 3/11}
    for s in (Fraction(1, 5), Fraction(-2, 7), Fraction(3, 11)):
        for k in range(D + 1):
            lhs = s**k + (1 + s) ** k + (-1 + s) ** k
            rhs = sum(phi_on_monomial(k, j) * (s**j) for j in range(k + 1))
            assert lhs == rhs

    # Step 4: explicit witness F for all divisors Q of length 1 <= r <= m
    test_pts = [Fraction(0), Fraction(1), Fraction(-1), Fraction(2), None]
    div_qs = []
    for r in range(1, m + 1):
        for comb in combinations_with_replacement(test_pts, r):
            q = [Fraction(1)]
            for pt in comb:
                if pt is not None:
                    q = poly_mul(q, [-pt, Fraction(1)])
            div_qs.append((r, q))
    if m >= 2:
        div_qs.append((2, [Fraction(1), Fraction(0), Fraction(1)]))
        div_qs.append((2, [Fraction(-2), Fraction(0), Fraction(1)]))
    if m >= 3:
        div_qs.append((3, [Fraction(-2), Fraction(0), Fraction(0), Fraction(1)]))

    for r, q in div_qs:
        ell = r - (len(q) - 1)
        k0 = 0
        while k0 < len(q) and q[k0] == 0:
            k0 += 1
        assert 0 <= k0 <= r <= m
        assert m - k0 >= 0 and m - r + k0 >= 0
        # f(t) = q(t) * t^{m - k0} * (t^2 - 1)^{m+1}, homogenized to degree D with T^{m - r + k0}
        f = [Fraction(0)] * (m - k0) + poly_mul(q, s2_minus_1_pow)
        assert (D - (len(f) - 1)) == m - r + k0 + ell
        assert D - (len(f) - 1) >= ell
        f = pad(f, D + 1)
        vals = [eval_phi(phi_mat, f, j) for j in range(m + 1)]
        assert all(vals[j] == 0 for j in range(m))
        assert vals[m] == Fraction((-1) ** (m + 1)) * q[k0]
        assert vals[m] != 0

    # Cross-check Step 4 via full rank of [Phi_0..Phi_m] on I(R) for a subset (all r <= min(m, 3))
    for r, q in div_qs:
        if r <= 3:
            cols = []
            for e in range(D - r + 1):
                f = pad([Fraction(0)] * e + q, D + 1)
                cols.append([eval_phi(phi_mat, f, j) for j in range(m + 1)])
            rows = [[cols[e][j] for e in range(len(cols))] for j in range(m + 1)]
            assert rank_q(rows) == rank_q(rows[:-1]) + 1

    # Step 5: upper bound p in <(m+1)[0] + (m+1)[1] + (m+1)[-1]> (length 3m+3)
    q_up = [Fraction(0)] * (m + 1) + s2_minus_1_pow
    r_up = 3 * m + 3
    for e in range(D - r_up + 1):
        f = pad([Fraction(0)] * e + q_up, D + 1)
        for j in range(m + 1):
            assert eval_phi(phi_mat, f, j) == 0

    print(
        f"PASS m={m} (D={D}, P^{3*m+2}): "
        f"emb={len(emb_qs)}, div={len(div_qs)}, upper=3m+3={r_up}"
    )


def main():
    for m in range(1, 7):
        check_m(m)
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
