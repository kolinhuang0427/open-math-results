#!/usr/bin/env python3
"""
Exact zero-float verification suite for PROOF.md on Cohen-Tal (arXiv:1404.0654v1 /
APPROX-RANDOM 2015), Open Problem 1.

Uses ONLY exact integer, Fraction, and finite-field arithmetic (ZERO floats).
Prints PASS and exits 0 iff every check across Suites 1-6 succeeds.
"""

import ast
from fractions import Fraction
import itertools
import math
import pathlib
import random
import sys


# ==============================================================================
# Exact Small Finite-Field Arithmetic: F_2, F_3, F_4, F_5, F_7, F_8, F_9
# ==============================================================================

class FiniteField:
    """Exact arithmetic for F_q with q in {2, 3, 4, 5, 7, 8, 9}."""

    def __init__(self, q: int):
        self.q = q
        if q in (2, 3, 5, 7):
            self.p = q
            self.is_prime = True
            self.elems = list(range(q))
        elif q == 4:
            # F_4 = F_2[w]/(w^2 + w + 1): 0, 1, 2=w, 3=w+1
            self.p = 2
            self.is_prime = False
            self.elems = [0, 1, 2, 3]
            self._mul = [
                [0, 0, 0, 0],
                [0, 1, 2, 3],
                [0, 2, 3, 1],
                [0, 3, 1, 2],
            ]
            self._inv = [0, 1, 3, 2]
        elif q == 8:
            # F_8 = F_2[w]/(w^3 + w + 1)
            self.p = 2
            self.is_prime = False
            self.elems = list(range(8))
            self._mul = [[0] * 8 for _ in range(8)]
            for a in range(8):
                for b in range(8):
                    res = 0
                    aa, bb = a, b
                    for _ in range(3):
                        if bb & 1:
                            res ^= aa
                        bb >>= 1
                        aa <<= 1
                        if aa & 8:
                            aa ^= 0b1011
                    self._mul[a][b] = res
            self._inv = [0] * 8
            for a in range(1, 8):
                for b in range(1, 8):
                    if self._mul[a][b] == 1:
                        self._inv[a] = b
        elif q == 9:
            # F_9 = F_3[i]/(i^2 + 1), element = a + 3*b (a, b in {0,1,2})
            self.p = 3
            self.is_prime = False
            self.elems = list(range(9))
            self._add = [[0] * 9 for _ in range(9)]
            self._sub = [[0] * 9 for _ in range(9)]
            self._mul = [[0] * 9 for _ in range(9)]
            for x in range(9):
                ax, bx = x % 3, x // 3
                for y in range(9):
                    ay, by = y % 3, y // 3
                    self._add[x][y] = ((ax + ay) % 3) + 3 * ((bx + by) % 3)
                    self._sub[x][y] = ((ax - ay) % 3) + 3 * ((bx - by) % 3)
                    # (ax + bx i)(ay + by i) = (ax ay - bx by) + (ax by + bx ay) i
                    ra = (ax * ay - bx * by) % 3
                    rb = (ax * by + bx * ay) % 3
                    self._mul[x][y] = ra + 3 * rb
            self._inv = [0] * 9
            for x in range(1, 9):
                for y in range(1, 9):
                    if self._mul[x][y] == 1:
                        self._inv[x] = y
        else:
            raise ValueError(f"Unsupported q={q}")

    def add(self, a: int, b: int) -> int:
        if self.is_prime:
            return (a + b) % self.q
        if self.p == 2:
            return a ^ b
        return self._add[a][b]

    def sub(self, a: int, b: int) -> int:
        if self.is_prime:
            return (a - b) % self.q
        if self.p == 2:
            return a ^ b
        return self._sub[a][b]

    def neg(self, a: int) -> int:
        return self.sub(0, a)

    def mul(self, a: int, b: int) -> int:
        if self.is_prime:
            return (a * b) % self.q
        return self._mul[a][b]

    def inv(self, a: int) -> int:
        if a == 0:
            raise ZeroDivisionError("Inverse of 0")
        if self.is_prime:
            return pow(a, self.q - 2, self.q)
        return self._inv[a]

    def pow(self, a: int, e: int) -> int:
        res = 1
        base = a
        exp = e
        while exp > 0:
            if exp & 1:
                res = self.mul(res, base)
            base = self.mul(base, base)
            exp >>= 1
        return res

    def from_int(self, k: int) -> int:
        return k % self.p


def vec_add(F: FiniteField, u, v):
    return [F.add(a, b) for a, b in zip(u, v)]


def vec_scale(F: FiniteField, c: int, u):
    return [F.mul(c, a) for a in u]


def vec_dot(F: FiniteField, u, v) -> int:
    acc = 0
    for a, b in zip(u, v):
        acc = F.add(acc, F.mul(a, b))
    return acc


def nullspace_fq(F: FiniteField, rows, n: int):
    """Exact Gaussian elimination over F_q returning a basis of {x in F_q^n : A x = 0}."""
    mat = [list(r) for r in rows]
    pivot_list = []
    r_idx = 0
    for col in range(n):
        piv = None
        for r in range(r_idx, len(mat)):
            if mat[r][col] != 0:
                piv = r
                break
        if piv is None:
            continue
        mat[r_idx], mat[piv] = mat[piv], mat[r_idx]
        inv_val = F.inv(mat[r_idx][col])
        mat[r_idx] = [F.mul(inv_val, x) for x in mat[r_idx]]
        for r in range(len(mat)):
            if r != r_idx and mat[r][col] != 0:
                factor = mat[r][col]
                mat[r] = [F.sub(mat[r][c], F.mul(factor, mat[r_idx][c])) for c in range(n)]
        pivot_list.append((r_idx, col))
        r_idx += 1
    pivots = {col: mat[ri] for ri, col in pivot_list}
    free_cols = [c for c in range(n) if c not in pivots]
    basis = []
    for fc in free_cols:
        vec = [0] * n
        vec[fc] = 1
        for pc, prow in pivots.items():
            if prow[fc] != 0:
                vec[pc] = F.neg(prow[fc])
        basis.append(vec)
    return basis


def rref_rank_fq(F: FiniteField, vecs, n: int) -> int:
    return n - len(nullspace_fq(F, vecs, n))


def complement_basis_fq(F: FiniteField, sub_basis, ambient_basis):
    """Given linearly independent sub_basis inside span(ambient_basis), return complement basis."""
    if not ambient_basis:
        return []
    n = len(ambient_basis[0])
    pivots = {}

    def try_insert(vec) -> bool:
        v = list(vec)
        for col in range(n):
            val = v[col]
            if val == 0:
                continue
            if col in pivots:
                prow = pivots[col]
                for c in range(col, n):
                    if prow[c] != 0:
                        v[c] = F.sub(v[c], F.mul(val, prow[c]))
            else:
                inv_val = F.inv(val)
                pivots[col] = [F.mul(inv_val, x) for x in v]
                return True
        return False

    for sv in sub_basis:
        assert try_insert(sv), "sub_basis not linearly independent"
    comp = []
    for w in ambient_basis:
        if try_insert(w):
            comp.append(list(w))
    return comp


# ==============================================================================
# Exact Formal Polynomial Representation & Coefficient Extraction over F_q
# ==============================================================================
# A formal polynomial in n variables is represented as a dict:
#   {sorted_tuple_of_var_indices_with_repetition : nonzero_coeff_in_F_q}
# e.g., x_0^2 * x_2 -> (0, 0, 2). Constant term -> ().

def formal_eval(F: FiniteField, poly: dict, x) -> int:
    acc = 0
    for mon, coeff in poly.items():
        prod = coeff
        for idx in mon:
            prod = F.mul(prod, x[idx])
            if prod == 0:
                break
        acc = F.add(acc, prod)
    return acc


def formal_expand_shift(F: FiniteField, poly: dict, x, vs):
    """
    Compute exact formal coefficients C_alpha(x; v_1, ..., v_m) in F_q[z_1, ..., z_m]
    of f(x + sum_{i=1}^m z_i v_i) without ANY field reduction z_i^q = z_i.
    Returns dict {alpha_tuple : coeff_in_F_q}.
    """
    m = len(vs)
    out = {}
    for mon, coeff in poly.items():
        # Expand prod_{k in mon} (x[k] + sum_{i=0}^{m-1} z_i vs[i][k])
        # Represent partial product as dict {alpha_tuple: val}
        cur = {(0,) * m: coeff}
        for var_idx in mon:
            nxt = {}
            x_val = x[var_idx]
            # Collect nonzero linear terms (index i -> vs[i][var_idx])
            nz_v = [(i, vs[i][var_idx]) for i in range(m) if vs[i][var_idx] != 0]
            for alpha, val in cur.items():
                if x_val != 0:
                    prod = F.mul(val, x_val)
                    nxt[alpha] = F.add(nxt.get(alpha, 0), prod)
                for i, v_val in nz_v:
                    a2 = list(alpha)
                    a2[i] += 1
                    t2 = tuple(a2)
                    prod = F.mul(val, v_val)
                    nxt[t2] = F.add(nxt.get(t2, 0), prod)
            cur = {k: v for k, v in nxt.items() if v != 0}
            if not cur:
                break
        for alpha, val in cur.items():
            new_val = F.add(out.get(alpha, 0), val)
            if new_val == 0:
                out.pop(alpha, None)
            else:
                out[alpha] = new_val
    return out


def H_coeff_linear_form(F: FiniteField, poly_d: dict, gamma_prefix, fixed_vs, n: int):
    """
    Compute exact vector L in F_q^n such that L . w = H_{(gamma_prefix, 1)}(poly_d; fixed_vs, w)
    for all w in F_q^n, where |gamma_prefix| = d - 1.
    """
    m = len(fixed_vs)
    target_d_minus_1 = tuple(gamma_prefix)
    L = [0] * n
    for mon, coeff in poly_d.items():
        # For each position pos in mon, pick w[mon[pos]] from pos and fixed_vs from remaining d-1 positions
        # Faster: expand the remaining factors at fixed_vs
        d_mon = len(mon)
        for pos in range(d_mon):
            w_idx = mon[pos]
            cur = {(0,) * m: coeff}
            for j in range(d_mon):
                if j == pos:
                    continue
                var_idx = mon[j]
                nxt = {}
                nz_v = [(i, fixed_vs[i][var_idx]) for i in range(m) if fixed_vs[i][var_idx] != 0]
                for alpha, val in cur.items():
                    for i, v_val in nz_v:
                        if alpha[i] < target_d_minus_1[i]:
                            a2 = list(alpha)
                            a2[i] += 1
                            t2 = tuple(a2)
                            nxt[t2] = F.add(nxt.get(t2, 0), F.mul(val, v_val))
                cur = {k: v for k, v in nxt.items() if v != 0}
                if not cur:
                    break
            contrib = cur.get(target_d_minus_1, 0)
            if contrib != 0:
                L[w_idx] = F.add(L[w_idx], contrib)
    return L


def H_coeff_val(F: FiniteField, poly_d: dict, gamma, vs) -> int:
    """Compute exact H_gamma(poly_d; vs) = [t^gamma] poly_d(sum t_i v_i)."""
    m = len(vs)
    target = tuple(gamma)
    acc = 0
    for mon, coeff in poly_d.items():
        cur = {(0,) * m: coeff}
        for var_idx in mon:
            nxt = {}
            nz_v = [(i, vs[i][var_idx]) for i in range(m) if vs[i][var_idx] != 0]
            for alpha, val in cur.items():
                for i, v_val in nz_v:
                    if alpha[i] < target[i]:
                        a2 = list(alpha)
                        a2[i] += 1
                        t2 = tuple(a2)
                        nxt[t2] = F.add(nxt.get(t2, 0), F.mul(val, v_val))
            cur = {k: v for k, v in nxt.items() if v != 0}
            if not cur:
                break
        acc = F.add(acc, cur.get(target, 0))
    return acc


def compositions(m: int, total: int, max_part=None):
    """All tuples alpha in Z_{>=0}^m with sum(alpha) == total (and alpha_i <= max_part if given)."""
    if m == 0:
        if total == 0:
            yield ()
        return
    if m == 1:
        if max_part is None or total <= max_part:
            yield (total,)
        return
    hi = total if max_part is None else min(total, max_part)
    for first in range(hi + 1):
        for rest in compositions(m - 1, total - first, max_part):
            yield (first,) + rest


# ==============================================================================
# SUITE 1: Combinatorial Identities, N_4(k) Exact Polynomial, and Theorem 1 Bounds
# ==============================================================================

def suite_1():
    print("[Suite 1] Verifying Lemma 2.1, Corollary 2.2, and Theorem 1 exact bounds...")
    # 1a. Hockey-stick identity in Lemma 2.1
    for s in range(1, 21):
        for r in range(1, 11):
            lhs = 0
            for t in range(1, r + 1):
                j = r - t
                if s == 1:
                    n_cnt = 1 if j == 0 else 0
                else:
                    n_cnt = math.comb(s - 2 + j, j)
                lhs += t * n_cnt
            rhs = math.comb(s + r - 1, r - 1)
            assert lhs == rhs, f"Hockey-stick mismatch at s={s}, r={r}: {lhs} != {rhs}"

    # 1b. Corollary 2.2 bound: (m-1) + C(m+d-1, d-1) < (2m)^(d-1) for all d>=4, m>=1
    for d in range(4, 13):
        for m in range(1, 61):
            lhs = (m - 1) + math.comb(m + d - 1, d - 1)
            rhs = (2 * m) ** (d - 1)
            assert lhs < rhs, f"Cor 2.2 fail at d={d}, m={m}"

    # 1c. Exact N_4(k) polynomial identity from Theorem 1(1)
    def N4_direct(k: int) -> int:
        def N1(j): return j * (j + 1) // 2
        def m1(j): return 40 * j + 39
        def dj(j): return N1(j) + m1(j)
        def Dneed(j):
            d = dj(j)
            return (d - 1) + N1(j) * (d + 1) + j * math.comb(d + 2, 2)
        def qstep(j):
            d = dj(j)
            m = m1(j)
            return N1(j) * d + j * math.comb(m + 1, 2) + 20
        return (k - 1) + Dneed(k - 1) + sum(qstep(j) for j in range(k - 1))

    coeffs_N4 = [
        Fraction(-23, 1),
        Fraction(-2191, 20),
        Fraction(-1157, 8),
        Fraction(723, 8),
        Fraction(1797, 8),
        Fraction(7, 40),
    ]
    for k in range(1, 51):
        direct = N4_direct(k)
        poly_val = sum(coeffs_N4[i] * (k ** i) for i in range(6))
        assert poly_val.denominator == 1 and poly_val.numerator == direct, (
            f"N4 polynomial mismatch at k={k}: {direct} != {poly_val}"
        )
        assert direct < (4 * k) ** 5, f"N4(k) >= (4k)^5 at k={k}"

    # Verify sum of positive coeffs of N_4(k) < 316 < 1024
    pos_sum = coeffs_N4[5] + coeffs_N4[4] + coeffs_N4[3]
    assert pos_sum == Fraction(12607, 40) < Fraction(316, 1) < Fraction(1024, 1)

    # Verify 1024*k^5 - N_4(k) has strictly positive coefficients in y = k - 1
    diff_coeffs = [-c for c in coeffs_N4]
    diff_coeffs[5] += 1024
    shifted = [Fraction(0)] * 6
    for i, c in enumerate(diff_coeffs):
        for j in range(i + 1):
            shifted[j] += c * math.comb(i, j)
    assert all(c > 0 for c in shifted), f"Non-positive shifted coeff: {shifted}"

    # 1d. Floor bound floor((floor(x/4) - 3)/2) >= floor(x/20) for all x >= 0
    for k in range(0, 250):
        # For x in [4k, 4(k+1)), floor(x/4) = k and max floor(x/20) = (4*(k+1)-1)//20
        lhs = max(0, (k - 3) // 2)
        rhs = (4 * (k + 1) - 1) // 20
        assert lhs >= rhs, f"Floor bound fail at k={k}: {lhs} < {rhs}"

    # 1e. Theorem 1(2) exact recurrence sum: beta_d = (1/20) * 4^{-(6/5) * sum_{r=3}^{d-2} 1/r!}
    # Verify exact unrolled exponent matches recurrence beta_d = beta_{d-1} * 4^{-6/(5*(d-2)!)}
    # and satisfies sum_{r=3}^{d-2} 1/r! < 7/32, (6/5)*sum < 21/80 < 1/2, hence beta_d > (1/20)*4^{-1/2} = 1/40.
    assert Fraction(1, 6) + Fraction(1, 24) * Fraction(5, 4) == Fraction(7, 32)
    assert Fraction(6, 5) * Fraction(7, 32) == Fraction(21, 80) < Fraction(1, 2)
    exp_rec = Fraction(0)  # exponent of 4^{-exp_rec} at d=4
    for d in range(4, 25):
        if d >= 5:
            exp_rec += Fraction(6, 5 * math.factorial(d - 2))
        s_unrolled = sum((Fraction(1, math.factorial(r)) for r in range(3, d - 1)), Fraction(0))
        assert exp_rec == Fraction(6, 5) * s_unrolled
        assert s_unrolled < Fraction(7, 32)
        assert exp_rec < Fraction(21, 80) < Fraction(1, 2)
    assert 20 * 2 == 40
    print("  [Suite 1] OK")


# ==============================================================================
# SUITE 2: Characteristic-Free Identities (Lemma 2.4 & Prop 3.1) over F_2,F_3,F_4,F_5
# ==============================================================================

def random_homogeneous_poly(rng, F: FiniteField, n: int, deg: int, num_terms: int):
    poly = {}
    for _ in range(num_terms):
        mon = tuple(sorted(rng.choices(range(n), k=deg)))
        c = rng.choice(F.elems[1:])
        val = F.add(poly.get(mon, 0), c)
        if val == 0:
            poly.pop(mon, None)
        else:
            poly[mon] = val
    return poly


def suite_2():
    print("[Suite 2] Verifying Lemma 2.4 & Prop 3.1 identities over F_2, F_3, F_4, F_5...")
    rng = random.Random(20261129)

    for q in (2, 3, 4, 5):
        F = FiniteField(q)
        n = 7
        f4 = random_homogeneous_poly(rng, F, n, 4, 30)
        f3 = random_homogeneous_poly(rng, F, n, 3, 20)
        f2 = random_homogeneous_poly(rng, F, n, 2, 15)
        f1 = random_homogeneous_poly(rng, F, n, 1, 5)
        f_all = {}
        for part in (f4, f3, f2, f1):
            for mon, c in part.items():
                val = F.add(f_all.get(mon, 0), c)
                if val == 0:
                    f_all.pop(mon, None)
                else:
                    f_all[mon] = val

        m = 3
        vs = [[rng.choice(F.elems) for _ in range(n)] for _ in range(m)]
        x = [rng.choice(F.elems) for _ in range(n)]
        w = [rng.choice(F.elems) for _ in range(n)]
        xw = vec_add(F, x, w)
        zero = [0] * n

        C_x = formal_expand_shift(F, f_all, x, vs)
        C_0 = formal_expand_shift(F, f_all, zero, vs)
        C_xw = formal_expand_shift(F, f_all, xw, vs)

        # Lemma 2.4(1): Degree-4 shift invariance
        for alpha in compositions(m, 4):
            h_val = H_coeff_val(F, f4, alpha, vs)
            assert C_x.get(alpha, 0) == h_val
            assert C_xw.get(alpha, 0) == h_val

        # Lemma 2.4(2): Degree-3 affine shift identity
        for alpha in compositions(m, 3):
            lf = H_coeff_linear_form(F, f4, alpha, vs, n)
            lx = vec_dot(F, lf, x)
            lw = vec_dot(F, lf, w)
            assert C_x.get(alpha, 0) == F.add(C_0.get(alpha, 0), lx)
            assert C_xw.get(alpha, 0) == F.add(C_x.get(alpha, 0), lw)

        # Lemma 2.4(3): Basis expansion for r = 1, 2, 3
        M = 3
        ws = [[rng.choice(F.elems) for _ in range(n)] for _ in range(M)]
        lams = [rng.choice(F.elems) for _ in range(M)]
        u = [0] * n
        for lam, wb in zip(lams, ws):
            u = vec_add(F, u, vec_scale(F, lam, wb))
        for r in (1, 2, 3):
            for beta in compositions(m, 3 - r):
                lhs = H_coeff_val(F, f4, beta + (r, 1), vs + [u, x])
                rhs = 0
                for nu in compositions(M, r):
                    mon_lam = 1
                    for a_i, e_i in enumerate(nu):
                        mon_lam = F.mul(mon_lam, F.pow(lams[a_i], e_i))
                    term = F.mul(mon_lam, H_coeff_val(F, f4, beta + nu + (1,), vs + ws + [x]))
                    rhs = F.add(rhs, term)
                assert lhs == rhs, f"Lemma 2.4(3) mismatch q={q}, r={r}"

        # Lemma 2.4(4): Basis-vector substitution
        for r in (1, 2, 3):
            for beta in compositions(m, 3 - r):
                for nu in compositions(M, r):
                    for i in range(m):
                        lhs = H_coeff_val(F, f4, beta + nu + (1,), vs + ws + [vs[i]])
                        beta_plus = list(beta)
                        beta_plus[i] += 1
                        scale = F.from_int(beta[i] + 1)
                        rhs = F.mul(scale, H_coeff_val(F, f4, tuple(beta_plus) + nu, vs + ws))
                        assert lhs == rhs, f"Lemma 2.4(4) mismatch q={q}, r={r}, i={i}"

        # Lemma 2.4(5) + End-to-End 3-Stage Formal-Zero Construction over F_4 and F_5!
        # Construct f_4 on n=10 variables whose monomials all involve at least one coordinate
        # from {0..5}, so coordinate subspace S = span(e_6, e_7, e_8, e_9) is formally zero
        # for f_4, AND build a concrete phase j=2 -> j=3 transition verifying ALL invariants!
        if q in (4, 5):
            n_t = 12
            # Build f_4 vanishing formally on S = span(e_6..e_11) and having Delta_1=e_0, Delta_2=e_1
            # satisfy Invariant I(2): no degree-4 terms supported on {0,1}x{all} with >=3 from {0,1},
            # and q_beta, c_i vanish formally on S = span(e_6..e_11).
            # Simplest: take arbitrary f4 whose every monomial has at least 2 variables from {2,3,4,5},
            # PLUS arbitrary terms of type (one from {0,1}, one from {2..5}, two from {6..11})? Wait:
            # To make c_i vanish formally on S={6..11}, no monomial has (one from {0,1} and three from {6..11}).
            # To make q_beta vanish formally on S={6..11}, no monomial has (two from {0,1} and two from {6..11}).
            # To make I(2)(4) hold on W_2 (say W_2 = span(e_0, e_1, e_4..e_11)), no monomial has (>=3 from {0,1} and one from W_2).
            # Every OTHER monomial (including degree-4 terms linking {0,1}, {2,3}, and {6..11} that make Stage 1, 2, 3 queries NONTRIVIAL!) IS included!
            f4_t = {}
            for _ in range(120):
                mon = tuple(sorted(rng.choices(range(n_t), k=4)))
                cnt01 = sum(1 for idx in mon if idx in (0, 1))
                cnt6p = sum(1 for idx in mon if idx >= 6)
                cntW2 = sum(1 for idx in mon if idx in (0, 1) or idx >= 4)
                # Enforce I(2)(3)&(4): no mon with cnt01 >= 3 and cntW2 == 4
                if cnt01 >= 3 and cntW2 == 4:
                    continue
                # Enforce q_beta formal zero on S = {6..11}: no mon with cnt01 == 2 and cnt6p == 2
                if cnt01 == 2 and cnt6p == 2:
                    continue
                # Enforce c_i formal zero on S = {6..11}: no mon with cnt01 == 1 and cnt6p == 3
                if cnt01 == 1 and cnt6p == 3:
                    continue
                # Enforce f4 formal zero on K3 = {8,9,10,11} (subset of S): no mon with all 4 in {8..11}
                if all(idx >= 8 for idx in mon):
                    continue
                c = rng.choice(F.elems[1:])
                val = F.add(f4_t.get(mon, 0), c)
                if val == 0:
                    f4_t.pop(mon, None)
                else:
                    f4_t[mon] = val
            # Add random f3, f2, f1 (zeroing out {0,1}-only degree-3 terms for I(2)(3))
            f_t = dict(f4_t)
            for deg in (3, 2, 1):
                for _ in range(40):
                    mon = tuple(sorted(rng.choices(range(n_t), k=deg)))
                    if deg == 3 and all(idx in (0, 1) for idx in mon):
                        continue
                    c = rng.choice(F.elems[1:])
                    val = F.add(f_t.get(mon, 0), c)
                    if val == 0:
                        f_t.pop(mon, None)
                    else:
                        f_t[mon] = val

            Deltas = [[1 if k == i else 0 for k in range(n_t)] for i in (0, 1)]
            S_basis = [[1 if k == idx else 0 for k in range(n_t)] for idx in range(6, 12)]
            # Verify q_beta and c_i vanish formally on S_basis
            for beta in compositions(2, 2):
                for nu in compositions(6, 2):
                    assert H_coeff_val(F, f4_t, beta + nu, Deltas + S_basis) == 0
            for i_idx in range(2):
                ei = (1, 0) if i_idx == 0 else (0, 1)
                for nu in compositions(6, 3):
                    assert H_coeff_val(F, f4_t, ei + nu, Deltas + S_basis) == 0

            # Pick random x_true whose coords (2, 3) are arbitrary (so Stage 1/2/3 queries are non-trivial!)
            # and satisfy I(2)(3) at x_true (since we removed all {0,1}-only cubics, adjust x_true[2]=x_true[3]=0?
            # Wait: for I(2)(3) on A_2, we need C_alpha(x_true; Delta_1, Delta_2) = 0 for |alpha|=3!
            # Since Delta_1=e_0, Delta_2=e_1, just remove any mon in f4_t with cnt01 == 3!)
            # Let's enforce cnt01 <= 2 in f4_t so I(2)(3) holds for EVERY x_true!
            f4_t = {mon: c for mon, c in f4_t.items() if sum(1 for idx in mon if idx in (0, 1)) <= 2}
            f_t = {mon: c for mon, c in f_t.items() if not (len(mon) == 4 and sum(1 for idx in mon if idx in (0, 1)) > 2)}

            x_true = [rng.choice(F.elems) for _ in range(n_t)]
            # W_2 = span(e_0, e_1, e_4..e_11) -> defined by x_2 = b_2, x_3 = b_3
            queried = [
                [1 if k == 2 else 0 for k in range(n_t)],
                [1 if k == 3 else 0 for k in range(n_t)],
            ]

            # Stage 1: query all beta in B_2 (3 multi-indices) x 6 basis vectors of S
            psi_mat = []
            for beta in compositions(2, 2):
                row = []
                for e_s in S_basis:
                    lf = H_coeff_linear_form(F, f4_t, beta + (1,), Deltas + [e_s], n_t)
                    queried.append(lf)
                    # Check Lemma 2.4(4) & (5): lf annihilates Delta_1, Delta_2, and all of S_basis!
                    for dr in Deltas:
                        assert vec_dot(F, lf, dr) == 0
                    for u_s in S_basis:
                        assert vec_dot(F, lf, u_s) == 0
                    # Evaluate C_{(beta,1)}(x_true; Deltas, e_s)
                    c_dict = formal_expand_shift(F, f_t, x_true, Deltas + [e_s])
                    row.append(c_dict.get(beta + (1,), 0))
                psi_mat.append(row)

            # K_1 = ker(psi_mat) inside S (dim >= 6 - 3 = 3)
            k1_coords = nullspace_fq(F, psi_mat, 6)
            assert len(k1_coords) >= 3
            K1_basis = []
            for coords in k1_coords:
                vec = [0] * n_t
                for c, es in zip(coords, S_basis):
                    vec = vec_add(F, vec, vec_scale(F, c, es))
                K1_basis.append(vec)

            # Stage 2: query all i in {0,1} and |nu|=2 on K1_basis
            for i_idx in range(2):
                ei = (1, 0) if i_idx == 0 else (0, 1)
                for nu in compositions(len(K1_basis), 2):
                    lf = H_coeff_linear_form(F, f4_t, ei + nu, Deltas + K1_basis, n_t)
                    queried.append(lf)
                    # Verify lf annihilates Delta_1, Delta_2, and all of S_basis!
                    for dr in Deltas:
                        assert vec_dot(F, lf, dr) == 0
                    for u_s in S_basis:
                        assert vec_dot(F, lf, u_s) == 0

            # Stage 3: on K_3 = span(e_8, e_9, e_10, e_11) (where f_4 vanishes formally)
            K3_basis = [[1 if k == idx else 0 for k in range(n_t)] for idx in range(8, 12)]
            for nu in compositions(4, 3):
                lf = H_coeff_linear_form(F, f4_t, nu, K3_basis, n_t)
                queried.append(lf)
                # Verify lf annihilates Delta_1, Delta_2, AND all of K3_basis!
                for dr in Deltas:
                    assert vec_dot(F, lf, dr) == 0
                for u_k3 in K3_basis:
                    assert vec_dot(F, lf, u_k3) == 0

            # Pick any nonzero delta3 in K1_basis (e.g. K1_basis[0]): verify Invariant I(3)(4) for r=1,2!
            W3 = nullspace_fq(F, queried, n_t)
            for dr in Deltas:
                for lf in queried:
                    assert vec_dot(F, lf, dr) == 0
            delta3 = K1_basis[0]
            for w_vec in W3:
                for beta in compositions(2, 2):
                    assert H_coeff_val(F, f4_t, beta + (1, 1), Deltas + [delta3, w_vec]) == 0
                for i_idx in range(2):
                    ei = (1, 0) if i_idx == 0 else (0, 1)
                    assert H_coeff_val(F, f4_t, ei + (2, 1), Deltas + [delta3, w_vec]) == 0
                # And for any u in K3_basis, H_{(0,0,3,1)} = 0 on W3!
                assert H_coeff_val(F, f4_t, (0, 0, 3, 1), Deltas + [K3_basis[0], w_vec]) == 0

    print("  [Suite 2] OK")


# ==============================================================================
# SUITE 3: End-to-End F_2 Direct d -> d-2 PDT Algorithm (Prop 4.1 & Theorem 2(1))
# ==============================================================================

def bit_dot(a: int, b: int) -> int:
    return bin(a & b).count("1") & 1


def nullspace_f2(rows, n: int):
    pivots = {}
    for r in rows:
        x = r
        while x:
            msb = x.bit_length() - 1
            if msb in pivots:
                x ^= pivots[msb]
            else:
                pivots[msb] = x
                break
    pcols = sorted(pivots.keys())
    for c in pcols:
        for c2 in pcols:
            if c2 > c and ((pivots[c2] >> c) & 1):
                pivots[c2] ^= pivots[c]
    free_cols = [c for c in range(n) if c not in pivots]
    basis = []
    for fc in free_cols:
        vec = 1 << fc
        for pc, prow in pivots.items():
            if (prow >> fc) & 1:
                vec |= (1 << pc)
        basis.append(vec)
    return basis


def eval_f2_poly(monomials, x: int) -> int:
    res = 0
    for mask in monomials:
        if (x & mask) == mask:
            res ^= 1
    return res


def Td_f2_linear_form(mon_d_tuples, fixed_vs, n: int) -> int:
    """
    Exact vector w in F_2^n (as n-bit int) such that w . x = T_d(v_1, ..., v_{d-1}, x)
    where mon_d_tuples is list of d-tuples of variable indices (multilinear deg-d part).
    """
    d_minus_1 = len(fixed_vs)
    w = 0
    # For each monomial (i_0, ..., i_{d-1}), sum over choosing one coord for x and
    # permanent over F_2 (sum over permutations) of the remaining d-1 coords against fixed_vs.
    # Equivalently, use DP over subsets of fixed_vs of size up to d-1!
    for tup in mon_d_tuples:
        d = len(tup)
        # Precompute bitmask of which fixed_vs have bit tup[p] = 1
        col_masks = [0] * d
        for p in range(d):
            bit_p = tup[p]
            m = 0
            for r in range(d_minus_1):
                if (fixed_vs[r] >> bit_p) & 1:
                    m |= (1 << r)
            col_masks[p] = m
        # For each p in 0..d-1, compute mod-2 permanent of remaining d-1 columns
        for p in range(d):
            # DP over subset of rows used: state = bitmask of size 2^{d-1}, mod 2
            dp = 1  # bitmask of reachable subsets with odd count (subset 0 -> count 1)
            for q_idx in range(d):
                if q_idx == p:
                    continue
                cm = col_masks[q_idx]
                if cm == 0:
                    dp = 0
                    break
                nxt = 0
                for r in range(d_minus_1):
                    if (cm >> r) & 1:
                        # shift subsets not containing r by setting bit r
                        # filter dp to states where bit r is 0
                        # small d <= 5: iterate over set bits of dp
                        tmp = dp
                        while tmp:
                            lsb = tmp & -tmp
                            state = lsb.bit_length() - 1
                            if not ((state >> r) & 1):
                                nxt ^= (1 << (state | (1 << r)))
                            tmp ^= lsb
                dp = nxt
                if dp == 0:
                    break
            full = (1 << d_minus_1) - 1
            if (dp >> full) & 1:
                w ^= (1 << tup[p])
    return w


def D_subset_f2(mon_masks, x: int, vs) -> int:
    """Compute (prod_{v in vs} D_v f)(x) = sum_{S subset vs} f(x + sum_{v in S} v)."""
    r = len(vs)
    acc = 0
    for mask in range(1 << r):
        pt = x
        for b in range(r):
            if (mask >> b) & 1:
                pt ^= vs[b]
        acc ^= eval_f2_poly(mon_masks, pt)
    return acc


def run_f2_pdt_path(n: int, d: int, k: int, rng: random.Random, num_deg_d_mons: int):
    # Generate dense random degree-d polynomial over F_2^n
    mon_d_tuples = list({tuple(sorted(rng.sample(range(n), d))) for _ in range(num_deg_d_mons)})
    all_tuples = list(mon_d_tuples)
    for deg in range(1, d):
        cnt = min(math.comb(n, deg), 4 * n)
        all_tuples.extend(list({tuple(sorted(rng.sample(range(n), deg))) for _ in range(cnt)}))
    mon_masks = []
    for tup in all_tuples:
        m = 0
        for idx in tup:
            m |= (1 << idx)
        mon_masks.append(m)

    x_true = rng.getrandbits(n)
    queried_rows = []
    Deltas = []

    for j in range(k):
        W_basis = nullspace_f2(queried_rows, n)
        for dv in Deltas:
            for r in queried_rows:
                assert bit_dot(r, dv) == 0
        # Complement W_j' of span(Deltas) inside W_j
        piv = {}
        def try_add(v):
            xx = v
            while xx:
                b = xx.bit_length() - 1
                if b in piv:
                    xx ^= piv[b]
                else:
                    piv[b] = xx
                    return True
            return False
        for dv in Deltas:
            assert try_add(dv)
        W_prime = [wb for wb in W_basis if try_add(wb)]

        tuples_I = list(itertools.combinations(range(j), d - 2))
        t_j = len(tuples_I)
        d_j = t_j + 1
        assert len(W_prime) > t_j * (t_j + 1), f"W_prime too small: {len(W_prime)} vs {t_j*(t_j+1)}"

        # Build S_j inside W_prime of dimension d_j
        S_basis = []
        m_wp = len(W_prime)
        for s in range(d_j):
            eqs = []
            for I in tuples_I:
                base_vs = [Deltas[idx] for idx in I]
                for prev_e in S_basis:
                    lf = Td_f2_linear_form(mon_d_tuples, base_vs + [prev_e], n)
                    row = 0
                    for col_idx, wp in enumerate(W_prime):
                        if bit_dot(lf, wp):
                            row |= (1 << col_idx)
                    eqs.append(row)
            sol_basis = nullspace_f2(eqs, m_wp)
            spiv = {}
            for e in S_basis:
                xx = e
                while xx:
                    bb = xx.bit_length() - 1
                    if bb in spiv:
                        xx ^= spiv[bb]
                    else:
                        spiv[bb] = xx
                        break
            chosen = None
            for sb in sol_basis:
                vec = 0
                for col_idx in range(m_wp):
                    if (sb >> col_idx) & 1:
                        vec ^= W_prime[col_idx]
                xx = vec
                while xx:
                    bb = xx.bit_length() - 1
                    if bb in spiv:
                        xx ^= spiv[bb]
                    else:
                        chosen = vec
                        break
                if chosen is not None:
                    break
            assert chosen is not None
            S_basis.append(chosen)

        # Query all (I, e_s) and solve ker(psi) inside S_j
        psi_rows = []
        for I in tuples_I:
            base_vs = [Deltas[idx] for idx in I]
            row = 0
            for s, es in enumerate(S_basis):
                lf = Td_f2_linear_form(mon_d_tuples, base_vs + [es], n)
                queried_rows.append(lf)
                val_x = bit_dot(lf, x_true)
                phi_val = D_subset_f2(mon_masks, 0, base_vs + [es])
                if phi_val ^ val_x:
                    row |= (1 << s)
            psi_rows.append(row)

        ker = nullspace_f2(psi_rows, d_j)
        assert len(ker) >= 1
        coeff = ker[0]
        delta_new = 0
        for s in range(d_j):
            if (coeff >> s) & 1:
                delta_new ^= S_basis[s]
        assert delta_new != 0
        Deltas.append(delta_new)

    # Verify all final invariants on leaf A_k = x_true + W_k!
    W_k = nullspace_f2(queried_rows, n)
    for dv in Deltas:
        for r in queried_rows:
            assert bit_dot(r, dv) == 0

    for _ in range(5):
        x = x_true
        for wb in W_k:
            if rng.randint(0, 1):
                x ^= wb
        # Check ALL degree d-1 and degree d Mobius coefficients vanish at x!
        for I in itertools.combinations(range(k), d - 1):
            assert D_subset_f2(mon_masks, x, [Deltas[idx] for idx in I]) == 0
        for I in itertools.combinations(range(k), d):
            assert D_subset_f2(mon_masks, x, [Deltas[idx] for idx in I]) == 0

        # For d == 4, complete Corollary 2.3(2) quadratic partition on x + U_k!
        if d == 4:
            # B(u, v) = f(x + u + v) ^ f(x + u) ^ f(x + v) ^ f(x) on U_k (dim k)
            r_iso = (k + 1) // 2
            iso_vecs = []
            for s in range(r_iso):
                eqs = []
                for prev_u in iso_vecs:
                    row = 0
                    for idx in range(k):
                        b_val = D_subset_f2(mon_masks, x, [prev_u, Deltas[idx]])
                        if b_val:
                            row |= (1 << idx)
                    eqs.append(row)
                sol = nullspace_f2(eqs, k)
                ipiv = {}
                for u in iso_vecs:
                    xx = u
                    while xx:
                        bb = xx.bit_length() - 1
                        if bb in ipiv:
                            xx ^= ipiv[bb]
                        else:
                            ipiv[bb] = xx
                            break
                chosen = None
                for sb in sol:
                    vec = 0
                    for idx in range(k):
                        if (sb >> idx) & 1:
                            vec ^= Deltas[idx]
                    xx = vec
                    while xx:
                        bb = xx.bit_length() - 1
                        if bb in ipiv:
                            xx ^= ipiv[bb]
                        else:
                            chosen = vec
                            break
                    if chosen is not None:
                        break
                assert chosen is not None
                iso_vecs.append(chosen)
            # Restrict affine function f|_{x + span(iso_vecs)} to kernel of its linear part -> dim >= r_iso - 1
            lin_row = 0
            for idx, u in enumerate(iso_vecs):
                if D_subset_f2(mon_masks, x, [u]):
                    lin_row |= (1 << idx)
            flat_ker = nullspace_f2([lin_row] if lin_row else [], r_iso)
            assert len(flat_ker) >= (k - 1) // 2
            flat_basis = []
            for fc in flat_ker[: (k - 1) // 2]:
                vec = 0
                for idx in range(r_iso):
                    if (fc >> idx) & 1:
                        vec ^= iso_vecs[idx]
                flat_basis.append(vec)
            # Check f is IDENTICALLY CONSTANT on all 2^{len(flat_basis)} points of x + span(flat_basis)!
            val0 = eval_f2_poly(mon_masks, x)
            for mask in range(1 << len(flat_basis)):
                pt = x
                for b in range(len(flat_basis)):
                    if (mask >> b) & 1:
                        pt ^= flat_basis[b]
                assert eval_f2_poly(mon_masks, pt) == val0


def suite_3():
    print("[Suite 3] Verifying F_2 d->d-2 PDT algorithm (d=4,5) and Theorem 2(1) bounds...")
    rng = random.Random(14040654)
    # Dense d=4, n=65, k=5 (exact threshold 4 + 56 = 60 < 65)
    for trial in range(4):
        run_f2_pdt_path(65, 4, 5, rng, num_deg_d_mons=400)
    # Dense d=5, n=35, k=5 (exact threshold 4 + 22 = 26 < 35)
    for trial in range(4):
        run_f2_pdt_path(35, 5, 5, rng, num_deg_d_mons=250)

    # Exact threshold inequality: (k-1) + sum_{j=0}^{k-1} C(j,d-2)*(C(j,d-2)+1) < k^(2d-3)
    for d in range(4, 13):
        for k in range(1, 51):
            lhs = (k - 1) + sum(math.comb(j, d - 2) * (math.comb(j, d - 2) + 1) for j in range(k))
            assert lhs < (k ** (2 * d - 3)), f"F2 threshold fail d={d}, k={k}"

    # Sequence a_d inequalities and universal constant gamma_d > 1/12
    a = {1: 1, 2: 1, 3: 2}
    for d in range(4, 31):
        a[d] = (2 * d - 3) * a[d - 2]
        fact = math.factorial(d - 1)
        assert a[d] < fact
        # a_d^2 <= (1/2 - 1/(2d)) * 2^d * (d-1)!  <=> 2*d*a_d^2 <= (d-1)*2^d*(d-1)!
        assert 2 * d * (a[d] ** 2) <= (d - 1) * (2 ** d) * fact
        assert a[d] ** 2 < (2 ** (d - 1)) * fact
    assert a[4] == 5 and a[5] == 14 and a[6] == 45 and a[7] == 154
    # Universal constant check: 12^2 = 144 > 128 = (4 * 2^{3/2})^2
    assert 1 + Fraction(1, 5) * Fraction(9, 8) < Fraction(3, 2)
    assert 12 ** 2 > (4 ** 2) * (2 ** 3)
    print("  [Suite 3] OK")


# ==============================================================================
# SUITE 4: End-to-End F_3 Direct d -> d-2 Algorithm (Prop 4.2 & Theorem 2(2))
# ==============================================================================

def find_cw_root_f3(F: FiniteField, eval_eqs_fn, basis, rng: random.Random):
    """Find a nonzero linear combination in span(basis) annihilating all homogeneous equations."""
    m = len(basis)
    n = len(basis[0])
    # First test single basis vectors and 2-sparse combinations (instant when RREF basis is sparse)
    for bvec in basis:
        if eval_eqs_fn(bvec):
            return bvec
    if m <= 5:
        for coeffs in itertools.product(F.elems, repeat=m):
            if all(c == 0 for c in coeffs):
                continue
            vec = [0] * n
            for c, bvec in zip(coeffs, basis):
                if c != 0:
                    vec = vec_add(F, vec, vec_scale(F, c, bvec))
            if eval_eqs_fn(vec):
                return vec
        raise AssertionError("Chevalley-Warning root not found exhaustively!")
    for i in range(min(m, 30)):
        for j in range(i + 1, min(m, 30)):
            for c in (1, 2):
                vec = vec_add(F, basis[i], vec_scale(F, c, basis[j]))
                if eval_eqs_fn(vec):
                    return vec
    for _ in range(500):
        # Sparse random combinations of 3 basis vectors
        idxs = rng.sample(range(m), min(3, m))
        vec = [0] * n
        for idx in idxs:
            vec = vec_add(F, vec, vec_scale(F, rng.choice((1, 2)), basis[idx]))
        if eval_eqs_fn(vec):
            return vec
    raise AssertionError("Root search did not terminate in budget")


def eval_f3_reduced_degree(F: FiniteField, poly: dict, x, Deltas) -> int:
    """
    Evaluate f(x + sum z_i Delta_i) on ALL 3^k points z in F_3^k and interpolate the
    UNIQUE reduced polynomial in F_3[z_1, ..., z_k] (individual degrees <= 2) to obtain
    its EXACT reduced total degree!
    """
    k = len(Deltas)
    # Build table of values indexed by z in {0,1,2}^k
    vals = {}
    for z in itertools.product((0, 1, 2), repeat=k):
        pt = list(x)
        for zi, dv in zip(z, Deltas):
            if zi != 0:
                pt = vec_add(F, pt, vec_scale(F, zi, dv))
        vals[z] = formal_eval(F, poly, pt)

    # Exact univariate Lagrange basis on F_3 = {0, 1, 2}:
    # L_0(t) = 1 - t^2 = 1 + 2 t^2
    # L_1(t) = 2 t + 2 t^2  (check: at 0->0, at 1->4=1, at 2->4+8=12=0)
    # L_2(t) = t + 2 t^2    (check: at 0->0, at 1->3=0, at 2->2+8=10=1)
    lag = [
        {0: 1, 2: 2},
        {1: 2, 2: 2},
        {1: 1, 2: 2},
    ]
    coeffs = {}
    for z, v in vals.items():
        if v == 0:
            continue
        cur = {(): v}
        for zi in z:
            nxt = {}
            for alpha, val in cur.items():
                for deg_t, c_t in lag[zi].items():
                    t2 = alpha + (deg_t,)
                    nxt[t2] = (nxt.get(t2, 0) + val * c_t) % 3
            cur = {a: c for a, c in nxt.items() if c != 0}
        for alpha, val in cur.items():
            nv = (coeffs.get(alpha, 0) + val) % 3
            if nv == 0:
                coeffs.pop(alpha, None)
            else:
                coeffs[alpha] = nv
    if not coeffs:
        return 0
    return max(sum(alpha) for alpha in coeffs)


def suite_4():
    print("[Suite 4] Verifying F_3 d->d-2 two-stage algorithm (Prop 4.2) and Theorem 2(2) bounds...")
    F = FiniteField(3)
    rng = random.Random(3331404)

    # End-to-end execution of Proposition 4.2 for d=4, k=3 over F_3!
    # Exact threshold: N_{F_3}(3, 4) = 2 + (7 + 3*9 + 2*45) + (0 + 10) = 136 < n = 140.
    for trial in range(3):
        n = 140
        f4 = random_homogeneous_poly(rng, F, n, 4, 35)
        f3 = random_homogeneous_poly(rng, F, n, 3, 40)
        f2 = random_homogeneous_poly(rng, F, n, 2, 40)
        f1 = random_homogeneous_poly(rng, F, n, 1, 20)
        f_all = {}
        for part in (f4, f3, f2, f1):
            for mon, c in part.items():
                val = F.add(f_all.get(mon, 0), c)
                if val == 0:
                    f_all.pop(mon, None)
                else:
                    f_all[mon] = val

        # Ensure polynomial is genuinely degree 4 (with repeated-variable terms!)
        # Add an explicit x_0^2 x_1^2 + x_0^2 x_1 x_2 term to force char-3 cancellation testing!
        for extra_mon in ((0, 0, 1, 1), (0, 0, 1, 2), (0, 1, 1, 3)):
            f4[extra_mon] = F.add(f4.get(extra_mon, 0), 1)
            f_all[extra_mon] = F.add(f_all.get(extra_mon, 0), 1)

        x_true = [rng.choice(F.elems) for _ in range(n)]
        queried = []
        Deltas = []
        k = 3

        for j in range(k):
            W_basis = nullspace_fq(F, queried, n)
            for dr in Deltas:
                for lf in queried:
                    assert vec_dot(F, lf, dr) == 0, "Delta not in W_j!"
            W_prime = complement_basis_fq(F, Deltas, W_basis)

            M1 = list(compositions(j, 2, max_part=2))
            M2 = list(compositions(j, 1, max_part=2))
            N1, N2 = len(M1), len(M2)
            m1 = 2 * N2 + 1
            d_j = N1 + m1

            # Build S_j subset W_prime of dim d_j on which q_beta (beta in M1) and c_gamma (gamma in M2)
            # vanish formally! (Inductive Chevalley-Warning / linear elimination inside W_prime.)
            S_basis = []
            for s in range(d_j):
                # First impose all LINEAR constraints on e_s (deg 1 in e_s) via exact nullspace!
                lin_eqs = []
                # From q_beta(sum_{a<s} lam_a e_a + lam_s w): coeff of lam_a lam_s is H_{(beta, e_a, 1)}
                for beta in M1:
                    for ea in S_basis:
                        lf = H_coeff_linear_form(F, f4, beta + (1,), Deltas + [ea], n)
                        lin_eqs.append(lf)
                # From c_gamma(sum_{a<s} lam_a e_a + lam_s w): coeff of lam^nu lam_s (|nu|=2)
                for gamma in M2:
                    for nu in compositions(len(S_basis), 2):
                        lf = H_coeff_linear_form(F, f4, gamma + nu, Deltas + S_basis, n)
                        lin_eqs.append(lf)
                # Restrict to W_prime and intersect with ker(lin_eqs)
                # Express u = sum c_t W_prime[t]
                m_wp = len(W_prime)
                wp_rows = [[vec_dot(F, lf, wp) for wp in W_prime] for lf in lin_eqs]
                lin_ker_coords = nullspace_fq(F, wp_rows, m_wp)
                lin_ker_vecs = []
                for coords in lin_ker_coords:
                    vec = [0] * n
                    for c, wp in zip(coords, W_prime):
                        if c != 0:
                            vec = vec_add(F, vec, vec_scale(F, c, wp))
                    lin_ker_vecs.append(vec)
                # Take complement of S_basis inside lin_ker_vecs (note S_basis subset lin_ker_vecs!)
                cand_basis = complement_basis_fq(F, S_basis, lin_ker_vecs)

                # Remaining nonlinear equations on e_s in cand_basis:
                # q_beta(e_s) = 0, H_{(gamma, e_a, 2)}(e_s) = 0, c_gamma(e_s) = 0
                def check_nonlin(w_vec):
                    for beta in M1:
                        if H_coeff_val(F, f4, beta + (2,), Deltas + [w_vec]) != 0:
                            return False
                    for gamma in M2:
                        if H_coeff_val(F, f4, gamma + (3,), Deltas + [w_vec]) != 0:
                            return False
                        for ea in S_basis:
                            if H_coeff_val(F, f4, gamma + (1, 2), Deltas + [ea, w_vec]) != 0:
                                return False
                    return True

                e_new = find_cw_root_f3(F, check_nonlin, cand_basis, rng)
                S_basis.append(e_new)

            # Stage 1 queries: all beta in M1, all e_s in S_basis
            psi_mat = []
            for beta in M1:
                row = []
                for es in S_basis:
                    lf = H_coeff_linear_form(F, f4, beta + (1,), Deltas + [es], n)
                    queried.append(lf)
                    # Assert char-3 cancellation & kernel invariance!
                    for dr in Deltas:
                        assert vec_dot(F, lf, dr) == 0, "Stage 1 query failed Delta_r in W!"
                    for u_s in S_basis:
                        assert vec_dot(F, lf, u_s) == 0, "Stage 1 query failed S_j in W!"
                    c_dict = formal_expand_shift(F, f_all, x_true, Deltas + [es])
                    row.append(c_dict.get(beta + (1,), 0))
                psi_mat.append(row)

            k1_coords = nullspace_fq(F, psi_mat, d_j)
            assert len(k1_coords) >= m1
            K1_basis = []
            for coords in k1_coords[:m1]:
                vec = [0] * n
                for c, es in zip(coords, S_basis):
                    if c != 0:
                        vec = vec_add(F, vec, vec_scale(F, c, es))
                K1_basis.append(vec)

            # Stage 2 queries: all gamma in M2, all |nu|=2 on K1_basis
            for gamma in M2:
                for nu in compositions(m1, 2):
                    lf = H_coeff_linear_form(F, f4, gamma + nu, Deltas + K1_basis, n)
                    queried.append(lf)
                    for dr in Deltas:
                        assert vec_dot(F, lf, dr) == 0, "Stage 2 query failed Delta_r in W!"
                    for u_s in S_basis:
                        assert vec_dot(F, lf, u_s) == 0, "Stage 2 query failed S_j in W!"

            # Find nonzero Delta_{j+1} in K_1 killing all Q_gamma (by Chevalley-Warning since dim K_1 = 2*N2+1)
            def check_stage2(u_vec):
                c_dict = formal_expand_shift(F, f_all, x_true, Deltas + [u_vec])
                for gamma in M2:
                    if c_dict.get(gamma + (2,), 0) != 0:
                        return False
                return True

            delta_new = find_cw_root_f3(F, check_stage2, K1_basis, rng)
            Deltas.append(delta_new)

        # Final leaf verification on A_3 = x_true + W_3!
        W_3 = nullspace_fq(F, queried, n)
        for dr in Deltas:
            for lf in queried:
                assert vec_dot(F, lf, dr) == 0
        # Test 4 random shifts x in A_3 and check EXACT REDUCED DEGREE over all 27 points of x + U_3!
        for _ in range(4):
            x = list(x_true)
            for wb in W_3:
                c = rng.choice(F.elems)
                if c != 0:
                    x = vec_add(F, x, vec_scale(F, c, wb))
            red_deg = eval_f3_reduced_degree(F, f_all, x, Deltas)
            assert red_deg <= 2, f"F_3 reduced degree was {red_deg} > 2!"

    # Exact threshold inequality for F_3: N_{F_3}(k, d) < 27 * k^{3d-7} < (2k)^{3d-7}
    for d in range(4, 13):
        # Upper-bound N_1(j) <= C(j+d-3, d-2), N_2(j) <= C(j+d-4, d-3)
        def N1_ub(j): return 0 if j == 0 else math.comb(j + d - 3, d - 2)
        def N2_ub(j): return 0 if j == 0 else math.comb(j + d - 4, d - 3)
        for k in range(1, 35):
            def m1_ub(j): return 2 * N2_ub(j) + 1
            def dj_ub(j): return N1_ub(j) + m1_ub(j)
            def Dneed3(j):
                dj = dj_ub(j)
                return (dj - 1) + N1_ub(j) * (dj + 1) + N2_ub(j) * math.comb(dj + 2, 2)
            def qstep3(j):
                return N1_ub(j) * dj_ub(j) + N2_ub(j) * math.comb(m1_ub(j) + 1, 2)
            nf3 = (k - 1) + Dneed3(k - 1) + sum(qstep3(j) for j in range(k - 1))
            assert nf3 < 27 * (k ** (3 * d - 7)) < ((2 * k) ** (3 * d - 7))

    # Sequence b_d inequalities and universal constant delta_d > 1/96
    b = {1: 1, 2: 1, 3: 2}
    for d in range(4, 31):
        b[d] = (3 * d - 7) * b[d - 2]
        fact = math.factorial(d - 1)
        assert b[d] < fact
        assert 16 * (b[d] ** 2) < (3 ** d) * fact
    assert b[4] == 5 and b[5] == 16 and b[6] == 55 and b[7] == 224
    assert 1 + Fraction(1, 5) * Fraction(11, 10) < Fraction(3, 2)
    assert Fraction(1, 2) + Fraction(1, 16) * Fraction(14, 13) < 1
    # Verify exact d=2 base-case integer floor bounds for Theorem 2(1) and Theorem 2(2)
    for n_chk in range(1, 501):
        assert max(0, (n_chk - 1) // 2) >= n_chk // 4
        assert max(0, (n_chk - 3) // 2) >= n_chk // 6
    print("  [Suite 4] OK")


# ==============================================================================
# SUITE 5: Exhaustive Verification of Exact d = 2 Theorem (Theorem 3)
# ==============================================================================

def find_anisotropic_eps(F: FiniteField) -> int:
    if F.p != 2:
        squares = {F.mul(a, a) for a in F.elems[1:]}
        for e in F.elems[1:]:
            if e not in squares:
                return e
    else:
        im_wp = {F.add(F.mul(a, a), a) for a in F.elems}
        for e in F.elems:
            if e not in im_wp:
                return e
    raise AssertionError("No anisotropic parameter found")


def eval_E2m(F: FiniteField, eps: int, x) -> int:
    n = len(x)
    assert n % 2 == 0
    m = n // 2
    acc = 0
    for i in range(m - 1):
        acc = F.add(acc, F.mul(x[2 * i], x[2 * i + 1]))
    u, v = x[2 * m - 2], x[2 * m - 1]
    if F.p != 2:
        # u^2 - eps * v^2
        tail = F.sub(F.mul(u, u), F.mul(eps, F.mul(v, v)))
    else:
        # u^2 + u*v + eps * v^2
        tail = F.add(F.add(F.mul(u, u), F.mul(u, v)), F.mul(eps, F.mul(v, v)))
    return F.add(acc, tail)


def suite_5():
    print("[Suite 5] Exhaustively verifying Theorem 3 (exact d=2 across F_2..F_9)...")
    # 5a. Anisotropic binary forms over F_3, F_4, F_5, F_7, F_8, F_9
    for q in (3, 4, 5, 7, 8, 9):
        F = FiniteField(q)
        eps = find_anisotropic_eps(F)
        zeros = [(u, v) for u in F.elems for v in F.elems if eval_E2m(F, eps, (u, v)) == 0]
        assert zeros == [(0, 0)], f"Binary form isotropic over F_{q}: {zeros}"

    # 5b. F_2 bent weight formula N_1(m) = 2^{2m-1} - 2^{m-1} for m=1..4
    for m in range(1, 5):
        n = 2 * m
        n1 = 0
        for x in range(1 << n):
            val = 0
            for i in range(m):
                val ^= ((x >> (2 * i)) & 1) & ((x >> (2 * i + 1)) & 1)
            n1 += val
        expected = (1 << (2 * m - 1)) - (1 << (m - 1))
        assert n1 == expected and (n1 % (1 << m)) != 0

    # 5c. Exhaustive origin-forcing & Witt-index check for E_4 over F_3, F_4, F_5
    for q in (3, 4, 5):
        F = FiniteField(q)
        eps = find_anisotropic_eps(F)
        # Enumerate all points of E_4^{-1}(0)
        zeros4 = set()
        for pt in itertools.product(F.elems, repeat=4):
            if eval_E2m(F, eps, pt) == 0:
                zeros4.add(pt)
        assert len(zeros4) > q, f"|E_4^-1(0)| = {len(zeros4)} <= {q}"

        # Enumerate ALL projective directions in F_q^4 \ {0}
        dirs = []
        for v in itertools.product(F.elems, repeat=4):
            if any(c != 0 for c in v):
                first_nz = next(c for c in v if c != 0)
                if first_nz == 1:
                    dirs.append(v)

        # Check every 1-flat u + span(v) contained in E_4^{-1}(0) MUST contain (0,0,0,0)!
        lines_in_zero = 0
        for u in zeros4:
            for v in dirs:
                # Check if u + t*v in zeros4 for all t in F_q
                if all(tuple(vec_add(F, u, vec_scale(F, t, v))) in zeros4 for t in F.elems):
                    lines_in_zero += 1
                    # Must contain origin!
                    assert any(
                        all(c == 0 for c in vec_add(F, u, vec_scale(F, t, v)))
                        for t in F.elems
                    ), f"Found 1-flat in E_4^-1(0) missing 0 over F_{q}: u={u}, v={v}"
        assert lines_in_zero > 0, f"Expected isotropic lines through 0 over F_{q}"

        # Check n = 3 odd witness Q(x1,x2,x3) = alpha(x1,x2) + x3 has NO constant 1-flat (k_q(3,2) = 0)!
        dirs3 = []
        for v in itertools.product(F.elems, repeat=3):
            if any(c != 0 for c in v):
                if next(c for c in v if c != 0) == 1:
                    dirs3.append(v)
        for u in itertools.product(F.elems, repeat=3):
            val0 = F.add(eval_E2m(F, eps, u[:2]), u[2])
            for v in dirs3:
                is_const = all(
                    F.add(eval_E2m(F, eps, vec_add(F, u, vec_scale(F, t, v))[:2]),
                          F.add(u[2], F.mul(t, v[2]))) == val0
                    for t in F.elems
                )
                assert not is_const, f"Found constant line in E_2+x_3 over F_{q}!"

    # 5d. Also exhaustively check Witt index of E_4 over F_3, F_4, F_5 is 1 (no 2-dim linear isotropic subspace)
    for q in (3, 4, 5):
        F = FiniteField(q)
        eps = find_anisotropic_eps(F)
        iso_dirs = [
            v for v in itertools.product(F.elems, repeat=4)
            if any(c != 0 for c in v) and next(c for c in v if c != 0) == 1 and eval_E2m(F, eps, v) == 0
        ]
        # No pair of distinct isotropic lines spans a totally isotropic 2-space
        for i in range(len(iso_dirs)):
            v1 = iso_dirs[i]
            for j in range(i + 1, len(iso_dirs)):
                v2 = iso_dirs[j]
                if all(
                    eval_E2m(F, eps, vec_add(F, vec_scale(F, a, v1), vec_scale(F, b, v2))) == 0
                    for a in F.elems for b in F.elems
                ):
                    raise AssertionError(f"Found 2-dim isotropic subspace of E_4 over F_{q}!")

    print("  [Suite 5] OK")


# ==============================================================================
# SUITE 6: Zero-Float AST Self-Audit
# ==============================================================================

def suite_6():
    print("[Suite 6] Auditing verify.py AST for zero floating-point operations...")
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float constant found at line {node.lineno}: {node.value}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            raise AssertionError(f"float() call found at line {node.lineno}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            raise AssertionError(f"True-division '/' found at line {node.lineno} (use '//' or Fraction)")
    print("  [Suite 6] OK")


def main():
    suite_1()
    suite_2()
    suite_3()
    suite_4()
    suite_5()
    suite_6()
    print("PASS")


if __name__ == "__main__":
    main()
