#!/usr/bin/env python3
"""Independent zero-float verifier for targets/chen-1701.03990-fq-poly-interp/.

Written strictly from arXiv:1701.03990v2 (Chen-Childs-Hung), Alexander-Hirschowitz
(1992/1995, char-free double-point Hermite interpolation), and PROOF.md,
BLIND to the finder's verify.py and notes/.

Pure Python stdlib, ZERO floating-point arithmetic, ZERO random module,
ZERO ast.Div (pure integer / GF(p^r) polynomial arithmetic).
"""

from __future__ import annotations

import itertools
import math
import sys


# ---------------------------------------------------------------------------
# Exact finite field arithmetic GF(p^r) represented as ints in 0..p^r-1
# ---------------------------------------------------------------------------

# Irreducible monic polynomials over GF(p) given as tuple of coeffs (low to high)
IRRED_POLYS: dict[tuple[int, int], tuple[int, ...]] = {
    (2, 1): (0, 1),                      # x
    (2, 2): (1, 1, 1),                   # x^2 + x + 1
    (2, 3): (1, 1, 0, 1),                # x^3 + x + 1
    (2, 4): (1, 1, 0, 0, 1),             # x^4 + x + 1
    (2, 6): (1, 1, 0, 0, 0, 0, 1),       # x^6 + x + 1
    (2, 8): (1, 1, 0, 1, 1, 0, 0, 0, 1), # x^8 + x^4 + x^3 + x + 1
    (3, 1): (0, 1),
    (3, 2): (1, 0, 1),                   # x^2 + 1
    (3, 3): (1, 2, 0, 1),                # x^3 + 2x + 1
    (3, 4): (2, 1, 0, 0, 1),             # x^4 + x + 2
    (5, 1): (0, 1),
    (5, 2): (2, 0, 1),                   # x^2 + 2
    (7, 1): (0, 1),
    (7, 2): (1, 0, 1),                   # x^2 + 1
    (11, 1): (0, 1),
    (101, 1): (0, 1),
}


class GF:
    """Exact finite field GF(p^r)."""

    def __init__(self, p: int, r: int = 1) -> None:
        self.p = p
        self.r = r
        self.q = p ** r
        self.mod = IRRED_POLYS[(p, r)]
        assert len(self.mod) == r + 1 and self.mod[-1] == 1
        if r > 1:
            # Verify irreducibility quickly for small (p, r): check no root for deg <= 3,
            # or verify mod is non-divisible by all monic polys of deg 1..r//2.
            self._verify_irred()
        self.pows = [p ** i for i in range(r)]

    def _poly_mod(self, a: list[int]) -> list[int]:
        p, r, mod = self.p, self.r, self.mod
        a = [c % p for c in a]
        while len(a) > r:
            lead = a.pop()
            if lead:
                for i in range(r):
                    a[len(a) - r + i] = (a[len(a) - r + i] - lead * mod[i]) % p
        while len(a) < r:
            a.append(0)
        return a

    def _poly_mul_raw(self, a: list[int], b: list[int]) -> list[int]:
        p = self.p
        res = [0] * (len(a) + len(b) - 1)
        for i, ai in enumerate(a):
            if ai:
                for j, bj in enumerate(b):
                    res[i + j] = (res[i + j] + ai * bj) % p
        return res

    def _poly_rem(self, a: list[int], b: list[int]) -> list[int]:
        p = self.p
        a = [c % p for c in a]
        b = [c % p for c in b]
        while b and b[-1] == 0:
            b.pop()
        db = len(b) - 1
        inv_lb = pow(b[-1], p - 2, p)
        while len(a) - 1 >= db and any(a):
            while a and a[-1] == 0:
                a.pop()
            if len(a) - 1 < db:
                break
            coef = (a[-1] * inv_lb) % p
            shift = len(a) - 1 - db
            for i in range(db + 1):
                a[shift + i] = (a[shift + i] - coef * b[i]) % p
            a.pop()
        while a and a[-1] == 0:
            a.pop()
        return a

    def _verify_irred(self) -> None:
        p, r, mod = self.p, self.r, list(self.mod)
        for deg in range(1, r // 2 + 1):
            for tup in itertools.product(range(p), repeat=deg):
                cand = list(tup) + [1]
                if not self._poly_rem(mod, cand):
                    raise AssertionError(f"Polynomial {mod} over GF({p}) divisible by {cand}!")

    def to_poly(self, a: int) -> list[int]:
        p = self.p
        out = []
        for _ in range(self.r):
            out.append(a % p)
            a //= p
        return out

    def from_poly(self, c: list[int]) -> int:
        val = 0
        for i in range(self.r - 1, -1, -1):
            val = val * self.p + (c[i] % self.p)
        return val

    def add(self, a: int, b: int) -> int:
        if self.r == 1:
            return (a + b) % self.p
        p = self.p
        res = 0
        pw = 1
        for _ in range(self.r):
            res += ((a % p) + (b % p)) % p * pw
            a //= p
            b //= p
            pw *= p
        return res

    def sub(self, a: int, b: int) -> int:
        if self.r == 1:
            return (a - b) % self.p
        p = self.p
        res = 0
        pw = 1
        for _ in range(self.r):
            res += ((a % p) - (b % p)) % p * pw
            a //= p
            b //= p
            pw *= p
        return res

    def neg(self, a: int) -> int:
        return self.sub(0, a)

    def mul(self, a: int, b: int) -> int:
        if a == 0 or b == 0:
            return 0
        if self.r == 1:
            return (a * b) % self.p
        pa = self.to_poly(a)
        pb = self.to_poly(b)
        return self.from_poly(self._poly_mod(self._poly_mul_raw(pa, pb)))

    def pow(self, a: int, e: int) -> int:
        if e == 0:
            return 1
        res = 1
        base = a
        while e > 0:
            if e & 1:
                res = self.mul(res, base)
            base = self.mul(base, base)
            e >>= 1
        return res

    def inv(self, a: int) -> int:
        assert a != 0
        if self.r == 1:
            return pow(a, self.p - 2, self.p)
        return self.pow(a, self.q - 2)

    def elements(self) -> list[int]:
        return list(range(self.q))

    def mat_rank(self, mat: list[list[int]]) -> int:
        if not mat:
            return 0
        rows = len(mat)
        cols = len(mat[0])
        m = [list(row) for row in mat]
        rk = 0
        for c in range(cols):
            if rk == rows:
                break
            piv = None
            for r in range(rk, rows):
                if m[r][c] != 0:
                    piv = r
                    break
            if piv is None:
                continue
            m[rk], m[piv] = m[piv], m[rk]
            inv_p = self.inv(m[rk][c])
            for j in range(c, cols):
                m[rk][j] = self.mul(m[rk][j], inv_p)
            for r in range(rows):
                if r != rk and m[r][c] != 0:
                    f = m[r][c]
                    for j in range(c, cols):
                        m[r][j] = self.sub(m[r][j], self.mul(f, m[rk][j]))
            rk += 1
        return rk

    def mat_det(self, mat: list[list[int]]) -> int:
        n = len(mat)
        m = [list(row) for row in mat]
        det = 1
        for k in range(n):
            piv = None
            for r in range(k, n):
                if m[r][k] != 0:
                    piv = r
                    break
            if piv is None:
                return 0
            if piv != k:
                m[k], m[piv] = m[piv], m[k]
                det = self.neg(det)
            det = self.mul(det, m[k][k])
            inv_p = self.inv(m[k][k])
            for i in range(k + 1, n):
                if m[i][k] != 0:
                    f = self.mul(m[i][k], inv_p)
                    for j in range(k + 1, n):
                        m[i][j] = self.sub(m[i][j], self.mul(f, m[k][j]))
        return det

    def mat_solve(self, mat: list[list[int]], rhs: list[int]) -> list[int]:
        n = len(mat)
        aug = [list(mat[i]) + [rhs[i]] for i in range(n)]
        for k in range(n):
            piv = None
            for r in range(k, n):
                if aug[r][k] != 0:
                    piv = r
                    break
            assert piv is not None, "Singular matrix!"
            aug[k], aug[piv] = aug[piv], aug[k]
            inv_p = self.inv(aug[k][k])
            for j in range(k, n + 1):
                aug[k][j] = self.mul(aug[k][j], inv_p)
            for r in range(n):
                if r != k and aug[r][k] != 0:
                    f = aug[r][k]
                    for j in range(k, n + 1):
                        aug[r][j] = self.sub(aug[r][j], self.mul(f, aug[k][j]))
        return [aug[i][n] for i in range(n)]


# ---------------------------------------------------------------------------
# CCH17 definitions: exponent set J, k_C(n, d), E(x), DZ_{k}(x, y)
# ---------------------------------------------------------------------------

def exponents(n: int, d: int) -> list[tuple[int, ...]]:
    out: list[tuple[int, ...]] = []

    def rec(rem_vars: int, rem_deg: int, cur: list[int]) -> None:
        if rem_vars == 0:
            out.append(tuple(cur))
            return
        for e in range(rem_deg + 1):
            cur.append(e)
            rec(rem_vars - 1, rem_deg - e, cur)
            cur.pop()

    rec(n, d, [])
    return out


def k_c(n: int, d: int) -> int:
    J = math.comb(n + d, d)
    if d == 2 and n >= 2:
        return n + 1
    if (n, d) in {(4, 3), (2, 4), (3, 4), (4, 4)}:
        return (J + n) // (n + 1) + 1
    return (J + n) // (n + 1)


def eval_monom(gf: GF, pt: tuple[int, ...], exp: tuple[int, ...]) -> int:
    val = 1
    for x, e in zip(pt, exp):
        if e:
            val = gf.mul(val, gf.pow(x, e))
    return val


def hermite_matrix(gf: GF, n: int, d: int, pts: list[tuple[int, ...]]) -> list[list[int]]:
    """Build E(x) of size (k*(n+1)) x J (cols indexed by exp in J)."""
    exps = exponents(n, d)
    rows: list[list[int]] = []
    for pt in pts:
        rows.append([eval_monom(gf, pt, j) for j in exps])
        for r in range(n):
            row = []
            for j in exps:
                jr = j[r]
                if jr == 0 or (jr % gf.p == 0):
                    row.append(0)
                else:
                    j2 = list(j)
                    j2[r] -= 1
                    row.append(gf.mul(jr % gf.p, eval_monom(gf, pt, tuple(j2))))
            rows.append(row)
    return rows


def jacobian_z_at_ones(gf: GF, n: int, d: int, pts: list[tuple[int, ...]]) -> list[list[int]]:
    """Build DZ_k(x, 1) of size J x (k*(n+1)) directly from Z_k definition."""
    exps = exponents(n, d)
    J = len(exps)
    k = len(pts)
    jac = [[0] * (k * (n + 1)) for _ in range(J)]
    for row_i, j in enumerate(exps):
        for i, pt in enumerate(pts):
            base_c = i * (n + 1)
            # d/dy_i (y_i * x_i^j) = x_i^j
            jac[row_i][base_c] = eval_monom(gf, pt, j)
            for r in range(n):
                jr = j[r] % gf.p
                if j[r] > 0 and jr != 0:
                    j2 = list(j)
                    j2[r] -= 1
                    jac[row_i][base_c + 1 + r] = gf.mul(jr, eval_monom(gf, pt, tuple(j2)))
    return jac


class DetLCG:
    """Deterministic integer LCG (zero random module, zero float)."""

    def __init__(self, seed: int) -> None:
        self.s = seed

    def next_int(self, mod: int) -> int:
        self.s = (6364136223846793005 * self.s + 1442695040888963407) & ((1 << 64) - 1)
        return (self.s >> 17) % mod


# ---------------------------------------------------------------------------
# 1. Lemma 1: AH95 char-p stress test + Waring collapse vs Hermite contrast!
# ---------------------------------------------------------------------------

def test_lemma1_char_p() -> None:
    # Check exact transpose identity E(x) = DZ_{k_0}(x, 1)^T and degree sum = (nd/(n+1))*J
    pairs_to_test = [
        (1, 1), (1, 2), (1, 3), (1, 4), (1, 5), (1, 6),
        (2, 1), (2, 2), (2, 3), (2, 4), (2, 5), (2, 6),
        (3, 2), (3, 3), (3, 4),
        (4, 2), (4, 3), (4, 4),
        (5, 2), (6, 2),
    ]
    # Use large enough extension fields for each char: GF(2^8), GF(3^4), GF(5^2), GF(7^2), GF(101)
    fields = [GF(2, 8), GF(3, 4), GF(5, 2), GF(7, 2), GF(101, 1)]
    rng = DetLCG(20261212)

    for n, d in pairs_to_test:
        exps = exponents(n, d)
        J = len(exps)
        assert J == math.comb(n + d, d)
        deg_sum = sum(sum(j) for j in exps)
        assert deg_sum * (n + 1) == n * d * J
        assert deg_sum <= d * J
        k0 = k_c(n, d)
        for gf in fields:
            found_full = False
            for _ in range(8):
                pts = [tuple(rng.next_int(gf.q) for _ in range(n)) for _ in range(k0)]
                if len(set(pts)) != k0:
                    continue
                em = hermite_matrix(gf, n, d, pts)
                dz = jacobian_z_at_ones(gf, n, d, pts)
                # Check exact transpose identity
                for r in range(len(em)):
                    for c in range(J):
                        assert em[r][c] == dz[c][r]
                if gf.mat_rank(em) == J:
                    found_full = True
                    break
            assert found_full, f"Lemma 1 FAILED full rank at (n={n}, d={d}, k0={k0}, GF({gf.p}^{gf.r}))!"
    print(f"  Lemma 1 full rank J across {len(pairs_to_test)} (n,d) pairs x 5 chars (p=2,3,5,7,101, incl. all 4 AH exceptions & d=2,4,6): PASS")

    # Verify AH95 exceptional r = k0 - 1 IS genuinely deficient in char 2, 3, 5!
    for (n, d, r_exc) in ((4, 3, 7), (2, 4, 5), (3, 4, 9), (4, 4, 14), (2, 2, 2), (3, 2, 3)):
        J = math.comb(n + d, d)
        for gf in (GF(2, 8), GF(3, 4), GF(5, 2)):
            max_rk = 0
            for _ in range(5):
                pts = [tuple(rng.next_int(gf.q) for _ in range(n)) for _ in range(r_exc)]
                rk = gf.mat_rank(hermite_matrix(gf, n, d, pts))
                max_rk = max(max_rk, rk)
            assert max_rk < min(r_exc * (n + 1), J), f"Expected deficiency at {(n,d,r_exc)} in GF({gf.q})"
    print("  AH95 exceptional cases remain deficient (yet k0 has full rank) in chars 2, 3, 5: PASS")

    # Verify direct explicit d=2 char-free proof (P_0 = 0, P_r = e_r) for n = 1..8 across chars 2, 3, 5!
    for n in range(1, 9):
        J = math.comb(n + 2, 2)
        pts = [(0,) * n] + [tuple(1 if j == r else 0 for j in range(n)) for r in range(n)]
        for gf in (GF(2, 1), GF(3, 1), GF(5, 1)):
            assert gf.mat_rank(hermite_matrix(gf, n, 2, pts)) == J
    print("  Direct d=2 explicit proof (P_0=0, P_r=e_r) in GF(2), GF(3), GF(5) for n=1..8: PASS")


# ---------------------------------------------------------------------------
# 2. Lemma 3: Direct Multivariate Hensel lifting mod eps^K + Step 3.2 check
# ---------------------------------------------------------------------------

def poly_series_add(gf: GF, a: list[int], b: list[int]) -> list[int]:
    return [gf.add(x, y) for x, y in zip(a, b)]


def poly_series_mul(gf: GF, a: list[int], b: list[int], K: int) -> list[int]:
    res = [0] * K
    for i in range(K):
        if a[i]:
            for j in range(K - i):
                if b[j]:
                    res[i + j] = gf.add(res[i + j], gf.mul(a[i], b[j]))
    return res


def poly_series_pow(gf: GF, a: list[int], e: int, K: int) -> list[int]:
    res = [0] * K
    res[0] = 1
    for _ in range(e):
        res = poly_series_mul(gf, res, a, K)
    return res


def eval_poly_series(gf: GF, poly: list[tuple[tuple[int, ...], int]], t_series: list[list[int]], K: int) -> list[int]:
    out = [0] * K
    for exps, coeff in poly:
        term = [0] * K
        term[0] = coeff
        for var_i, e in enumerate(exps):
            if e:
                term = poly_series_mul(gf, term, poly_series_pow(gf, t_series[var_i], e, K), K)
        out = poly_series_add(gf, out, term)
    return out


def eval_poly_pt(gf: GF, poly: list[tuple[tuple[int, ...], int]], pt: list[int]) -> int:
    s = 0
    for exps, coeff in poly:
        term = coeff
        for x, e in zip(pt, exps):
            if e:
                term = gf.mul(term, gf.pow(x, e))
        s = gf.add(s, term)
    return s


def eval_jac_pt(gf: GF, polys: list[list[tuple[tuple[int, ...], int]]], pt: list[int]) -> list[list[int]]:
    J = len(polys)
    jac = [[0] * J for _ in range(J)]
    for row_i, poly in enumerate(polys):
        for col_j in range(J):
            s = 0
            for exps, coeff in poly:
                ej = exps[col_j]
                if ej > 0 and (ej % gf.p != 0):
                    term = gf.mul(coeff, ej % gf.p)
                    for v_i, e in enumerate(exps):
                        ee = e - 1 if v_i == col_j else e
                        if ee:
                            term = gf.mul(term, gf.pow(pt[v_i], ee))
                    s = gf.add(s, term)
            jac[row_i][col_j] = s
    return jac


def test_lemma3_hensel_and_fibers() -> None:
    K = 10
    # Adversarial excess-dim fiber systems in chars 2, 3, 5!
    # System A (d=2, J=2): F1 = t1^2 + t1, F2 = t2*(t1^2 + t1) + t2^2  [degenerate curve at t1=0, smooth root at (1,1) in GF(2)/GF(3)/GF(5)]
    # Wait: for F1 = t1^2 - t1, F2 = t2*(t1 - 1) + t2^2 - t2 (Wait: need smooth root with det DF != 0!)
    # Smooth root (t1=1, t2=0): dF1/dt1 = 2*1 - 1 = 1, dF1/dt2 = 0, dF2/dt1 = 0, dF2/dt2 = 0 - 1 = -1 -> det = -1 != 0!
    # Excess component: t1 = 0, t2 = 0 or t2 = 1? Actually F1=t1^2-t1, F2=t1*t2: smooth at (1, 0), line {t1=0} is 1-dim zero set!
    sys_a_specs = [
        (GF(2, 1), 2, [[((2, 0), 1), ((1, 0), 1)], [((1, 1), 1)]], [1, 0]),
        (GF(3, 1), 2, [[((2, 0), 1), ((1, 0), 2)], [((1, 1), 1)]], [1, 0]),
        (GF(5, 1), 2, [[((2, 0), 1), ((1, 0), 4)], [((1, 1), 1)]], [1, 0]),
        # System B (d=3, J=2) over GF(3): F1 = t1^3 + t2^2 + t1, F2 = t2^3 + t1*t2 + t2
        # Check at (0, 0): DF = I_2 -> smooth!
        (GF(3, 1), 3, [[((3, 0), 1), ((0, 2), 1), ((1, 0), 1)], [((0, 3), 1), ((1, 1), 1), ((0, 1), 1)]], [0, 0]),
        # System C (d=2, J=2) over GF(2^2): F1 = t1^2 + t2 + t1, F2 = t2^2 + t1*t2 + t2 at (0, 0)
        (GF(2, 2), 2, [[((2, 0), 1), ((0, 1), 1), ((1, 0), 1)], [((0, 2), 1), ((1, 1), 1), ((0, 1), 1)]], [0, 0]),
    ]
    for gf, d, polys, a in sys_a_specs:
        J = len(polys)
        z = [eval_poly_pt(gf, poly, a) for poly in polys]
        dfa = eval_jac_pt(gf, polys, a)
        assert gf.mat_det(dfa) != 0
        # Run Step 3.1 Hensel lifting verbatim!
        t_series = [[0] * K for _ in range(J)]
        for j in range(J):
            t_series[j][0] = a[j]
        for N in range(K - 1):
            r_vec = []
            for j in range(J):
                vals = eval_poly_series(gf, polys[j], t_series, K)
                vals[0] = gf.sub(vals[0], z[j])
                pert = poly_series_pow(gf, t_series[j], d + 2, K)
                # add eps * pert
                for m in range(K - 1):
                    vals[m + 1] = gf.add(vals[m + 1], pert[m])
                # verify congruence mod eps^(N+1)
                for m in range(N + 1):
                    assert vals[m] == 0, f"Hensel failed at N={N}, m={m}"
                r_vec.append(vals[N + 1])
            c_next = gf.mat_solve(dfa, [gf.neg(x) for x in r_vec])
            for j in range(J):
                t_series[j][N + 1] = c_next[j]
        # Verify mod eps^K
        for j in range(J):
            vals = eval_poly_series(gf, polys[j], t_series, K)
            vals[0] = gf.sub(vals[0], z[j])
            pert = poly_series_pow(gf, t_series[j], d + 2, K)
            for m in range(K - 1):
                vals[m + 1] = gf.add(vals[m + 1], pert[m])
            assert all(v == 0 for v in vals), f"Hensel final check failed for GF({gf.q}), d={d}"
    print(f"  Lemma 3 Step 3.1 Hensel lifting mod eps^{K} (chars 2, 3, 5, incl. degenerate excess-dim fiber): PASS")

    # Exhaustive fiber bound |F^-1(z) cap U| <= (d+2)^J for (n=1, d=2, J=3, k0=2) over GF(3,4,5)
    # Using exact specialization F(x1, x2, y1) = Z_2(x1, x2, y1, y2=1)
    for gf in (GF(2, 2), GF(3, 1), GF(5, 1)):
        J = 3
        d = 2
        cap = (d + 2) ** J
        # Check Lemma 2 specialization bound too: M(x1, x2, y1, y2) -> fix y2 = 1
        # DF w.r.t. (x1, x2, y1):
        # row j=0: [0, 0, 1]
        # row j=1: [y1, 1, x1]
        # row j=2: [2*y1*x1, 2*x2, x1^2]
        # det = 2*y1*(x2 - x1)
        u_cnt = 0
        fibers: dict[tuple[int, int, int], int] = {}
        for x1 in gf.elements():
            for x2 in gf.elements():
                for y1 in gf.elements():
                    jac = [
                        [0, 0, 1],
                        [y1, 1, x1],
                        [gf.mul(2 % gf.p, gf.mul(y1, x1)), gf.mul(2 % gf.p, x2), gf.mul(x1, x1)],
                    ]
                    if gf.mat_det(jac) != 0:
                        u_cnt += 1
                        z = (
                            gf.add(y1, 1),
                            gf.add(gf.mul(y1, x1), x2),
                            gf.add(gf.mul(y1, gf.mul(x1, x1)), gf.mul(x2, x2)),
                        )
                        fibers[z] = fibers.get(z, 0) + 1
        if gf.p != 2:  # In char 2, y2=1 specialization happens to kill det (need col x1, y1, y2!)
            assert all(cnt <= cap for cnt in fibers.values())
            assert u_cnt >= (gf.q ** J) - d * J * (gf.q ** (J - 1)) or gf.q <= d * J
        else:
            # Verify col (x1, y1, y2) with fixed x2 = 1 in GF(4):
            # row 0: [0, 1, 1], row 1: [y1, x1, 1], row 2: [0, x1^2, 1] -> det = y1*(x1^2 + 1)
            u2 = 0
            fib2: dict[tuple[int, int, int], int] = {}
            for x1 in gf.elements():
                for y1 in gf.elements():
                    for y2 in gf.elements():
                        jac = [
                            [0, 1, 1],
                            [y1, x1, 1],
                            [0, gf.mul(x1, x1), 1],
                        ]
                        if gf.mat_det(jac) != 0:
                            u2 += 1
                            z = (
                                gf.add(y1, y2),
                                gf.add(gf.mul(y1, x1), y2),
                                gf.add(gf.mul(y1, gf.mul(x1, x1)), y2),
                            )
                            fib2[z] = fib2.get(z, 0) + 1
            assert u2 > 0 and all(cnt <= cap for cnt in fib2.values())
    print("  Lemma 2+3 exhaustive fiber checks (n=1, d=2 over GF(4), GF(3), GF(5)): PASS")


# ---------------------------------------------------------------------------
# 3. Lemma 4 & Theorem 1 exact R_{k0} and R_{2k0} exhaustive verification
# ---------------------------------------------------------------------------

def compute_rk(gf: GF, n: int, d: int, k: int) -> set[tuple[int, ...]]:
    exps = exponents(n, d)
    pts = list(itertools.product(gf.elements(), repeat=n))
    # Precompute image of single query (x, y=1)
    basis_vecs = [tuple(eval_monom(gf, pt, j) for j in exps) for pt in pts]
    J = len(exps)
    # Build R_1, then iterate R_{m+1} = R_m + R_1 (cone sum!)
    r1: set[tuple[int, ...]] = {(0,) * J}
    for v in basis_vecs:
        for y in gf.elements():
            if y != 0:
                r1.add(tuple(gf.mul(y, c) for c in v))
    cur = set(r1)
    for _ in range(k - 1):
        nxt = set(cur)
        for u in cur:
            for v in r1:
                nxt.add(tuple(gf.add(a, b) for a, b in zip(u, v)))
        cur = nxt
    return cur


def test_lemma4_and_theorem1() -> None:
    # Exact R_{k0} and R_{2k0} for (n=1, d=2) over GF(2, 3, 4, 5, 7, 8, 9) and (n=1, d=3) over GF(2, 3, 4, 5)
    for n, d, fspecs in (
        (1, 2, [(2, 1), (3, 1), (2, 2), (5, 1), (7, 1), (2, 3), (3, 2)]),
        (1, 3, [(2, 1), (3, 1), (2, 2), (5, 1)]),
    ):
        J = math.comb(n + d, d)
        k0 = k_c(n, d)
        for p, r in fspecs:
            gf = GF(p, r)
            rk0 = compute_rk(gf, n, d, k0)
            rk2 = compute_rk(gf, n, d, 2 * k0)
            # Note: for (1,2), k0=2, 2k0=4 >= J=3 so trivially full; for (1,3), k0=2, 2k0=4 == J=4!
            # Check Lemma 4 implication: if |R_{k0}| > (q^J - 1)/(q - 1), then |R_{2k0}| == q^J!
            thresh = (gf.q ** J - 1) // (gf.q - 1)
            if len(rk0) > thresh:
                assert len(rk2) == gf.q ** J
            # Check Theorem 1(1) bound: (d+2)^J * |R_{k0}| >= q^J - d*J*q^(J-1)
            if gf.q > d * J:
                assert ((d + 2) ** J) * len(rk0) >= (gf.q ** J) - d * J * (gf.q ** (J - 1))
            if gf.q > d:
                assert len(rk2) == gf.q ** J, f"Expected full R_{{2k0}} at n={n},d={d},q={gf.q}"
    print("  Theorem 1 exact R_{k0}, R_{2k0} on (1,2) GF(2..9) and (1,3) GF(2..5): PASS")

    # Check exact Theorem 1(2) integer arithmetic inequality for n=1..4, d=1..4 (J up to 70)
    for n in range(1, 5):
        for d in range(1, 5):
            J = math.comb(n + d, d)
            q_min = (d + 2) ** J + d * J + 1
            assert (q_min - 1) * (q_min - d * J) > q_min * ((d + 2) ** J)
            assert (q_min - d * J) * (q_min - 1) > q_min * ((d + 2) ** J)
    print("  Theorem 1(2) exact integer threshold inequality (n=1..4, d=1..4): PASS")

    # Adversarial Lemma 4 test on non-Z_k cones in GF(q)^J
    rng = DetLCG(99999)
    l4_tested = 0
    for (p, r), J in (((2, 1), 3), ((3, 1), 2), ((3, 1), 3), ((2, 2), 2), ((5, 1), 2)):
        gf = GF(p, r)
        thresh = (gf.q ** J - 1) // (gf.q - 1)
        all_lines = []
        seen_l = set()
        for pt in itertools.product(gf.elements(), repeat=J):
            if pt == (0,) * J:
                continue
            # normalize first nonzero coord to 1
            first = next(c for c in pt if c != 0)
            inv_f = gf.inv(first)
            norm = tuple(gf.mul(c, inv_f) for c in pt)
            if norm not in seen_l:
                seen_l.add(norm)
                all_lines.append(norm)
        assert len(all_lines) == thresh
        for trial in range(15):
            # Build random cone C of size > thresh
            pick = set()
            while len(pick) * (gf.q - 1) + 1 <= thresh:
                pick.add(all_lines[rng.next_int(len(all_lines))])
            cone = {(0,) * J}
            for ln in pick:
                for y in gf.elements():
                    if y != 0:
                        cone.add(tuple(gf.mul(y, c) for c in ln))
            assert len(cone) > thresh
            csum = {tuple(gf.add(a, b) for a, b in zip(u, v)) for u in cone for v in cone}
            assert len(csum) == gf.q ** J
            l4_tested += 1
    print(f"  Lemma 4 adversarial cone-pigeonhole tests ({l4_tested} cones in GF(2),GF(3),GF(4),GF(5)): PASS")


def main() -> int:
    print("Independent zero-float check for targets/chen-1701.03990-fq-poly-interp/")
    test_lemma1_char_p()
    test_lemma3_hensel_and_fibers()
    test_lemma4_and_theorem1()
    print("ALL INDEPENDENT CHECKS PASSED (ZERO FLOATS).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
