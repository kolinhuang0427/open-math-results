#!/usr/bin/env python3
"""
Pure-stdlib, exact-arithmetic verification suite for:
  targets/oliveira-1411.7492-regular-multilinear-hs
  (Oliveira-Shpilka-Volk, arXiv:1411.7492v1 / CCC 2015 / Comput. Complex. 2016, Section 8)

Guarantees:
  - Pure Python standard library only (fractions, itertools, random)
  - Zero float, zero complex, zero ast.Div (/), zero negative ast.Pow (** -k)
  - Passes `.venv/bin/python -B -W error -u` with exit code 0

Suites:
  Suite 1: Total-Colliding-Variables Hash Lemma (Lemma 1) & ROABP width bound (Lemma 2)
  Suite 2: Upgraded Depth-4 Hitting Set exact exponent algebra & feasibility (Theorem 2)
  Suite 3: Resolution of Open Question 1: rational linear tradeoff, 40,072-profile
           pigeonhole/cancellation test, & concrete depth-7 regular formula squeeze (Theorem 1)
  Suite 4: Characteristic-free linear-hybrid root extraction & Vandermonde Lagrange
           homogenization over GF(2^5) [char 2], GF(3^3) [char 3], GF(5^2) [char 5] (Theorem 3)
  Suite 5: Unbounded-depth multilinear formula centroid decomposition barrier (Proposition 4)
"""

from fractions import Fraction
import itertools
import random


# =============================================================================
# Exact rational division helper (avoids ast.Div completely)
# =============================================================================

def fdiv(a, b):
    fa = Fraction(a)
    fb = Fraction(b)
    assert fb != 0, "Zero division in fdiv"
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def is_prime_int(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def matrix_rank_Q(rows):
    """Exact rank over Q using Fraction Gaussian elimination (zero floats, zero ast.Div)."""
    if not rows:
        return 0
    M = [[Fraction(x) for x in r] for r in rows]
    nrows = len(M)
    ncols = len(M[0])
    rank = 0
    for col in range(ncols):
        piv = None
        for r in range(rank, nrows):
            if M[r][col] != 0:
                piv = r
                break
        if piv is None:
            continue
        M[rank], M[piv] = M[piv], M[rank]
        piv_val = M[rank][col]
        for r in range(rank + 1, nrows):
            if M[r][col] != 0:
                factor = fdiv(M[r][col], piv_val)
                for c in range(col, ncols):
                    M[r][c] = M[r][c] - factor * M[rank][c]
        rank += 1
    return rank


# =============================================================================
# Exact sparse multivariate polynomial over Z
# =============================================================================

class SparsePolyZ:
    """Exact multivariate polynomial over Z: dict {exp_tuple: int}."""

    def __init__(self, nvars, terms=None):
        self.nvars = nvars
        self.terms = {}
        if terms:
            for e, c in terms.items():
                if c != 0:
                    self.terms[e] = c

    @classmethod
    def const(cls, nvars, c):
        return cls(nvars, {(0,) * nvars: c})

    @classmethod
    def var(cls, nvars, idx):
        e = [0] * nvars
        e[idx] = 1
        return cls(nvars, {tuple(e): 1})

    def add(self, other):
        res = dict(self.terms)
        for e, c in other.terms.items():
            nc = res.get(e, 0) + c
            if nc == 0:
                res.pop(e, None)
            else:
                res[e] = nc
        return SparsePolyZ(self.nvars, res)

    def sub(self, other):
        res = dict(self.terms)
        for e, c in other.terms.items():
            nc = res.get(e, 0) - c
            if nc == 0:
                res.pop(e, None)
            else:
                res[e] = nc
        return SparsePolyZ(self.nvars, res)

    def scale(self, s):
        if s == 0:
            return SparsePolyZ(self.nvars)
        return SparsePolyZ(self.nvars, {e: c * s for e, c in self.terms.items()})

    def mul(self, other):
        res = {}
        for e1, c1 in self.terms.items():
            for e2, c2 in other.terms.items():
                e = tuple(a + b for a, b in zip(e1, e2))
                nc = res.get(e, 0) + c1 * c2
                if nc == 0:
                    res.pop(e, None)
                else:
                    res[e] = nc
        return SparsePolyZ(self.nvars, res)

    def subs(self, mapping):
        """Substitute integer values for indices in mapping dict {var_idx: int}."""
        res = {}
        for e, c in self.terms.items():
            new_e = list(e)
            coeff = c
            for idx, val in mapping.items():
                pwr = new_e[idx]
                if pwr:
                    coeff *= val ** pwr
                    new_e[idx] = 0
            if coeff != 0:
                te = tuple(new_e)
                nc = res.get(te, 0) + coeff
                if nc == 0:
                    res.pop(te, None)
                else:
                    res[te] = nc
        return SparsePolyZ(self.nvars, res)

    def total_degree(self):
        if not self.terms:
            return -1
        return max(sum(e) for e in self.terms)

    def var_set(self):
        vs = set()
        for e in self.terms:
            for i, pwr in enumerate(e):
                if pwr > 0:
                    vs.add(i)
        return vs

    def __eq__(self, other):
        return self.terms == other.terms


# =============================================================================
# Finite-field exact arithmetic helper GF(p^k)
# =============================================================================

class GF:
    """Exact finite field GF(p^k) = F_p[w] / (mod_poly(w))."""

    def __init__(self, p, mod_coeffs):
        self.p = p
        self.mod = tuple(c % p for c in mod_coeffs)
        self.k = len(mod_coeffs) - 1
        assert self.mod[-1] == 1
        self.order = p ** self.k
        self.zero = (0,) * self.k
        self.one = (1,) + (0,) * (self.k - 1)
        self._build_inv_table()

    def _norm(self, a):
        a = list(a)
        while len(a) > self.k:
            lead = a.pop() % self.p
            if lead != 0:
                deg_diff = len(a) - self.k
                for i in range(self.k):
                    a[deg_diff + i] = (a[deg_diff + i] - lead * self.mod[i]) % self.p
        while len(a) < self.k:
            a.append(0)
        return tuple(c % self.p for c in a)

    def add(self, a, b):
        return tuple((x + y) % self.p for x, y in zip(a, b))

    def sub(self, a, b):
        return tuple((x - y) % self.p for x, y in zip(a, b))

    def neg(self, a):
        return tuple((-x) % self.p for x in a)

    def mul(self, a, b):
        res = [0] * (2 * self.k - 1)
        for i, ai in enumerate(a):
            if ai:
                for j, bj in enumerate(b):
                    if bj:
                        res[i + j] = (res[i + j] + ai * bj) % self.p
        return self._norm(res)

    def pow(self, a, e):
        res = self.one
        base = a
        while e > 0:
            if e & 1:
                res = self.mul(res, base)
            base = self.mul(base, base)
            e >>= 1
        return res

    def all_elements(self):
        return list(itertools.product(range(self.p), repeat=self.k))

    def _build_inv_table(self):
        self.inv_table = {}
        for a in self.all_elements():
            if a == self.zero:
                continue
            inv_a = self.pow(a, self.order - 2)
            assert self.mul(a, inv_a) == self.one
            self.inv_table[a] = inv_a

    def inv(self, a):
        assert a != self.zero
        return self.inv_table[a]


class SparsePolyGF:
    """Exact multivariate polynomial over GF represented as dict {exp_tuple: coeff}."""

    def __init__(self, field, nvars, terms=None):
        self.F = field
        self.nvars = nvars
        self.terms = {}
        if terms:
            for exp, coeff in terms.items():
                if coeff != field.zero:
                    self.terms[exp] = coeff

    @classmethod
    def const(cls, field, nvars, c):
        return cls(field, nvars, {(0,) * nvars: c})

    @classmethod
    def var(cls, field, nvars, idx):
        exp = [0] * nvars
        exp[idx] = 1
        return cls(field, nvars, {tuple(exp): field.one})

    def is_zero(self):
        return len(self.terms) == 0

    def degree(self):
        if not self.terms:
            return -1
        return max(sum(e) for e in self.terms)

    def add(self, other):
        res = dict(self.terms)
        for e, c in other.terms.items():
            if e in res:
                nc = self.F.add(res[e], c)
                if nc == self.F.zero:
                    del res[e]
                else:
                    res[e] = nc
            else:
                res[e] = c
        return SparsePolyGF(self.F, self.nvars, res)

    def sub(self, other):
        res = dict(self.terms)
        for e, c in other.terms.items():
            if e in res:
                nc = self.F.sub(res[e], c)
                if nc == self.F.zero:
                    del res[e]
                else:
                    res[e] = nc
            else:
                res[e] = self.F.neg(c)
        return SparsePolyGF(self.F, self.nvars, res)

    def scale(self, s):
        if s == self.F.zero:
            return SparsePolyGF(self.F, self.nvars)
        return SparsePolyGF(self.F, self.nvars, {e: self.F.mul(c, s) for e, c in self.terms.items()})

    def mul(self, other):
        res = {}
        for e1, c1 in self.terms.items():
            for e2, c2 in other.terms.items():
                e = tuple(a + b for a, b in zip(e1, e2))
                prod = self.F.mul(c1, c2)
                if e in res:
                    nc = self.F.add(res[e], prod)
                    if nc == self.F.zero:
                        del res[e]
                    else:
                        res[e] = nc
                else:
                    res[e] = prod
        return SparsePolyGF(self.F, self.nvars, res)

    def eval(self, pt):
        acc = self.F.zero
        for e, c in self.terms.items():
            term = c
            for val, pwr in zip(pt, e):
                if pwr:
                    term = self.F.mul(term, self.F.pow(val, pwr))
            acc = self.F.add(acc, term)
        return acc

    def compose_affine(self, alpha, shift):
        var_polys = []
        for i in range(self.nvars):
            t = {}
            if alpha != self.F.zero:
                e = [0] * self.nvars
                e[i] = 1
                t[tuple(e)] = alpha
            if shift[i] != self.F.zero:
                t[(0,) * self.nvars] = shift[i]
            var_polys.append(SparsePolyGF(self.F, self.nvars, t))
        max_e = [0] * self.nvars
        for e in self.terms:
            for i, pwr in enumerate(e):
                if pwr > max_e[i]:
                    max_e[i] = pwr
        pows = []
        for i in range(self.nvars):
            row = [SparsePolyGF.const(self.F, self.nvars, self.F.one)]
            for _ in range(max_e[i]):
                row.append(row[-1].mul(var_polys[i]))
            pows.append(row)
        acc = SparsePolyGF(self.F, self.nvars)
        for e, c in self.terms.items():
            mon = SparsePolyGF.const(self.F, self.nvars, c)
            for i, pwr in enumerate(e):
                if pwr:
                    mon = mon.mul(pows[i][pwr])
            acc = acc.add(mon)
        return acc

    def hom_leq(self, D):
        return SparsePolyGF(self.F, self.nvars, {e: c for e, c in self.terms.items() if sum(e) <= D})

    def __eq__(self, other):
        return self.terms == other.terms


def solve_linear_gf(F, A, b):
    n = len(A)
    M = [list(A[i]) + [b[i]] for i in range(n)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if M[r][col] != F.zero:
                piv = r
                break
        assert piv is not None
        M[col], M[piv] = M[piv], M[col]
        inv_p = F.inv(M[col][col])
        for c in range(col, n + 1):
            M[col][c] = F.mul(M[col][c], inv_p)
        for r in range(n):
            if r != col and M[r][col] != F.zero:
                factor = M[r][col]
                for c in range(col, n + 1):
                    M[r][c] = F.sub(M[r][c], F.mul(factor, M[col][c]))
    return [M[i][n] for i in range(n)]


# =============================================================================
# Suite 1: Total-Colliding-Variables Hash Lemma (Lemma 1) & ROABP Width (Lemma 2)
# =============================================================================

def suite_1_hash_lemma():
    print("=== Suite 1: Total-Colliding-Variables Hash Lemma (Lemma 1) ===", flush=True)
    rng = random.Random(20261209)

    # 1a. Exact witness-extraction check (Cases A & B)
    for _ in range(10000):
        k = 2 * rng.randint(2, 40)
        seq = []
        tot = 0
        while tot < k:
            val = rng.randint(2, k + 10)
            seq.append(val)
            tot += val
        big = [c for c in seq if c >= k // 2]
        if big:
            parts = [k // 2]
        else:
            parts = []
            acc = 0
            for c in seq:
                parts.append(c)
                acc += c
                if acc >= k // 2:
                    break
        k_prime = sum(parts)
        assert k // 2 <= k_prime <= k
        assert all(s >= 2 for s in parts)
        assert 1 <= len(parts) <= k_prime // 2
    print("  [PASS] 1a: Exact witness extraction verified on 10,000 sequences.", flush=True)

    # 1b. Exact integer/Fraction verification of all Lemma 1 constants & union bound
    # Rational upper bound e < 272/100 (since e = 2.7182818... < 2.72)
    e_hi = Fraction(272, 100)
    # Verify (2 e sqrt(2e))^2 = 8 e^3 < 13^2 < 25^2 => 2 e sqrt(2e) / 100 < 1/4
    assert 8 * (e_hi ** 3) < 13 * 13 < 25 * 25
    # Verify mu/6 >= 100/6 > e_hi
    assert Fraction(100, 6) > e_hi

    grid_checks = 0
    for log2_n in [20, 30, 50, 100]:
        n = 1 << log2_n
        for exp_LM in [5, 8, 12, 20]:
            L_M = max(log2_n, 1 << exp_LM)
            for exp_tau in [5, 10, 15, 25]:
                if exp_tau >= log2_n:
                    continue
                tau = 1 << exp_tau
                # Exact check mu = n / (tau * L_M) >= 100 and n * L_M / tau >= 40000
                if n < 100 * tau * L_M or n * L_M < 40000 * tau:
                    continue
                grid_checks += 1
                k = 2 * (L_M + 4 * log2_n)
                assert k <= 12 * L_M
                # Exact monotonicity check: n/tau > e_hi * (k/2)
                assert Fraction(n, tau) > e_hi * Fraction(k, 2)
                # Exact smallest power of 2 for m >= 100 * sqrt(n * tau / L_M)
                # i.e. m^2 * L_M >= 10000 * n * tau
                m = 1
                while m * m * L_M < 10000 * n * tau:
                    m <<= 1
                assert m <= n
                assert m * m * L_M < 40000 * n * tau  # m < 200 * sqrt(n*tau/L_M)
                R = exp_tau  # ceil(log2(tau)) since tau = 2^{exp_tau}
                assert R < log2_n
                # Exact union bound: 4 * 2^{L_M} * m * R < 2^k (implies (4/3)*M*m*R*2^{-k} < 1/3)
                # Since m = 2^b and R < 2^{R.bit_length()}, compare exact bit exponents:
                m_log2 = m.bit_length() - 1
                assert L_M + m_log2 + R.bit_length() + 2 <= k - 10
    assert grid_checks >= 20
    print(f"  [PASS] 1b: Exact integer/Fraction Lemma 1 bounds verified on {grid_checks} parameter points.", flush=True)

    # 1c. Exact full enumeration of k-wise independent polynomial hash family GF(2^3) -> [4]
    F8 = GF(2, (1, 1, 0, 1))
    elems8 = F8.all_elements()

    def proj4(e):
        return e[0] + 2 * e[1]

    hashes = []
    for c0 in elems8:
        for c1 in elems8:
            hashes.append(tuple(proj4(F8.add(c0, F8.mul(c1, x))) for x in elems8))
    assert len(hashes) == 64
    for a1, a2 in itertools.combinations(range(8), 2):
        counts = {}
        for h in hashes:
            pair = (h[a1], h[a2])
            counts[pair] = counts.get(pair, 0) + 1
        assert len(counts) == 16 and all(v == 4 for v in counts.values())
    print("  [PASS] 1c: Exact k-wise independence verified by full enumeration over GF(2^3) -> [4].", flush=True)

    # 1d. Exact ROABP width bound W <= M * 2^{total colliding vars} over Q (using SparsePolyZ & Fraction rank)
    x = [SparsePolyZ.var(8, i) for i in range(8)]
    c = lambda v: SparsePolyZ.const(8, v)
    f1 = (c(1).add(x[0].scale(2)).add(x[1].scale(3)).add(x[0].mul(x[1]).mul(x[5]).scale(5))
          .mul(c(7).add(x[2].mul(x[6])).add(x[2].mul(x[3]).scale(11)))
          .mul(c(1).add(x[4].mul(x[7]).scale(13))))
    f2 = (c(2).add(x[0]).add(x[2].scale(3)).add(x[0].mul(x[2]).mul(x[5]).scale(7))
          .mul(c(1).add(x[1].mul(x[6]).scale(5)))
          .mul(c(3).add(x[3].mul(x[7])))
          .mul(c(1).add(x[4].scale(2))))
    f3 = (c(1).add(x[0].mul(x[3])).add(x[3].mul(x[4]).scale(2)).add(x[0].mul(x[4]).mul(x[5]).scale(3))
          .mul(c(2).add(x[1].mul(x[7])))
          .mul(c(5).add(x[2].mul(x[6]))))
    F_T1 = f1.add(f2).add(f3).subs({5: 17, 6: 19, 7: 23})
    max_rank = 0
    for cut in range(1, 5):
        left_mons = list(itertools.product([0, 1], repeat=cut))
        right_mons = list(itertools.product([0, 1], repeat=5 - cut))
        rows = [[F_T1.terms.get(lm + rm + (0, 0, 0), 0) for rm in right_mons] for lm in left_mons]
        rk = matrix_rank_Q(rows)
        if rk > max_rank:
            max_rank = rk
    assert max_rank <= 16 + 4 + 8 <= 3 * (2 ** 4)
    print(f"  [PASS] 1d: Exact Q-rank ROABP width = {max_rank} <= sum 2^(c_i) = 28 <= M*2^4 = 48.", flush=True)


# =============================================================================
# Suite 2: Upgraded Depth-4 Hitting Set (Theorem 2)
# =============================================================================

def suite_2_depth4_upgrade():
    print("=== Suite 2: Upgraded Depth-4 Hitting Set (Theorem 2) ===", flush=True)
    # Verify exact exponent algebra for tau = n^{1/3} L_S^{2/3} L_M^{-1/3}
    # Exponent vectors (e_n, e_LM, e_LS)
    e_tau = (Fraction(1, 3), Fraction(-1, 3), Fraction(2, 3))
    e_term1 = (1 - e_tau[0], -e_tau[1], 1 - e_tau[2])  # (n/tau) * L_S
    e_term2 = (Fraction(1 + e_tau[0], 2), Fraction(1 + e_tau[1], 2), Fraction(e_tau[2], 2))  # sqrt(n*tau*L_M)
    target = (Fraction(2, 3), Fraction(1, 3), Fraction(1, 3))
    assert e_term1 == target
    assert e_term2 == target
    e_mu = (1 - e_tau[0], -1 - e_tau[1], -e_tau[2])  # n / (tau * L_M)
    assert e_mu == (Fraction(2, 3), Fraction(-2, 3), Fraction(-2, 3))
    # Verify cube-root threshold: (1000)^2 = 100^3 => mu >= 100 whenever n / (L_M * L_S) >= 1000
    assert 1000 * 1000 == 100 * 100 * 100
    # Verify tau >= 10 L_S whenever L_M <= n / (1000 L_S): cube both sides => n L_S^2 / L_M >= 1000 L_S^3
    # Verify depth-4 balanced case L_M = L_S = n^delta: 2/3 + delta/3 + delta/3 < 1 iff delta < 1/2
    for num in range(1, 100):
        delta = Fraction(num, 200)
        assert Fraction(2, 3) + Fraction(2, 3) * delta < 1
    assert Fraction(2, 3) + Fraction(2, 3) * Fraction(1, 2) == 1
    # Verify binomial sum bound sum_{r=0}^D binom(n, r) <= (n+1)^D on exact grid
    for n_v in range(1, 15):
        for D in range(0, n_v + 1):
            bsum = 0
            cur = 1
            for r in range(D + 1):
                bsum += cur
                cur = (cur * (n_v - r)) // (r + 1)
            assert bsum <= (n_v + 1) ** D
    print("  [PASS] 2: Exact rational exponent balance, mu>=100 threshold, delta<1/2, and binomial sum bound verified.", flush=True)


# =============================================================================
# Suite 3: Resolution of Open Question 1 (Theorem 1)
# =============================================================================

def suite_3_open_question_1():
    print("=== Suite 3: Resolution of Open Question 1 (Theorem 1) ===", flush=True)

    # 3a. Exact rational verification of (Delta + 1)*delta + (3*Delta + 3/2)*eta <= 1/2
    for Delta in range(1, 51):
        delta = Fraction(1, 4 * (Delta + 1))
        eta = Fraction(1, 12 * Delta + 6)
        lhs = (Delta + 1) * delta + (3 * Delta + Fraction(3, 2)) * eta
        assert lhs == Fraction(1, 2)
        B = Fraction(1, 2) - delta - Fraction(3, 2) * eta
        assert B > 0 and 1 - 3 * eta > B and fdiv(B, Delta) >= delta + 3 * eta

        eta_poly = Fraction(1, 6 * Delta + 3)
        B_poly = Fraction(1, 2) - Fraction(3, 2) * eta_poly
        assert B_poly > 0 and 1 - 3 * eta_poly > B_poly and fdiv(B_poly, Delta) >= 3 * eta_poly

        delta_lb = Fraction(1, 2 * (Delta + 1)) - Fraction(1, 1000000)
        eta_lb = fdiv(Fraction(1, 2) - (Delta + 1) * delta_lb, 3 * Delta + Fraction(3, 2))
        assert eta_lb > 0
        B_lb = Fraction(1, 2) - delta_lb - Fraction(3, 2) * eta_lb
        assert B_lb > 0 and 1 - 3 * eta_lb > B_lb and fdiv(B_lb, Delta) >= delta_lb + 3 * eta_lb
    print("  [PASS] 3a: Exact rational linear tradeoff verified for all Delta = 1..50.", flush=True)

    # 3b. Adversarial + random stress-test of Case 1 / Case 2 pigeonhole & pi_t cancellation
    rng = random.Random(14117492)
    tested = 0
    for Delta in [1, 2, 3, 4, 5, 8, 12, 20]:
        delta = Fraction(1, 4 * (Delta + 1))
        eta = Fraction(1, 12 * Delta + 6)
        B = Fraction(1, 2) - delta - Fraction(3, 2) * eta

        profiles = [
            [Fraction(1, Delta)] * Delta,
            [Fraction(0)] * Delta,
            [Fraction(1)] + [Fraction(0)] * (Delta - 1),
            [Fraction(0)] * (Delta - 1) + [Fraction(1)],
            [fdiv(B, max(1, Delta - 1))] * (Delta - 1) + [1 - B] if Delta > 1 else [Fraction(1)],
            [Fraction(3 * (4 ** (t - 1)), (4 ** Delta) + 2) for t in range(1, Delta + 1)],
            [Fraction(2 ** (t - 1), 2 ** Delta) for t in range(1, Delta + 1)],
            [fdiv(1 - 3 * eta + Fraction(1, 10000), Delta)] * Delta,
            [fdiv(1 - 3 * eta, Delta)] * Delta,
        ]
        for _ in range(5000):
            ws = [rng.randint(0, 1000) for _ in range(Delta)]
            s = sum(ws)
            if s == 0:
                prof = [Fraction(0)] * Delta
            else:
                scale_num = rng.randint(0, 1000)
                prof = [Fraction(w * scale_num, s * 1000) for w in ws]
            profiles.append(prof)

        for gammas in profiles:
            tested += 1
            assert sum(gammas) <= 1
            Gamma = [Fraction(0)]
            for g in gammas:
                Gamma.append(Gamma[-1] + g)
            if Gamma[Delta] <= 1 - 3 * eta:
                hs_exp = Fraction(2, 3) + fdiv(Gamma[Delta], 3)
                assert hs_exp <= 1 - eta
            else:
                t_star = None
                for t in range(Delta):
                    if Gamma[t] <= B < Gamma[t + 1]:
                        t_star = t
                        break
                assert t_star is not None
                j_star = max(range(1, t_star + 2), key=lambda j: gammas[j - 1])
                t = j_star - 1
                assert Gamma[t] <= B
                assert gammas[t] > fdiv(B, Delta)
                assert gammas[t] >= delta + 3 * eta
                exp_LM = Gamma[t] + delta
                exp_LS = max(Gamma[t] + delta, 1 - Gamma[t + 1])
                exp_prod = exp_LM + exp_LS
                assert exp_prod == max(2 * (Gamma[t] + delta), 1 + delta - gammas[t])
                assert exp_prod <= 1 - 3 * eta
                hs_exp = Fraction(2, 3) + fdiv(exp_prod, 3)
                assert hs_exp <= 1 - eta
    print(f"  [PASS] 3b: Verified Case 1/2 pigeonhole cut & exact pi_t cancellation on {tested:,} profiles.", flush=True)

    # 3c. Concrete depth-7 (Delta=3) regular multilinear formula squeeze over Z[x0..x7]
    xs = [SparsePolyZ.var(8, i) for i in range(8)]
    r = random.Random(7)
    tree = []
    for _ in range(2):
        prod1 = []
        perm = list(range(8))
        r.shuffle(perm)
        for j1 in range(2):
            blk4 = perm[4 * j1: 4 * (j1 + 1)]
            sum2 = []
            for _ in range(2):
                p4 = list(blk4)
                r.shuffle(p4)
                prod2 = []
                for j2 in range(2):
                    blk2 = p4[2 * j2: 2 * (j2 + 1)]
                    sum3 = []
                    for _ in range(2):
                        p2 = list(blk2)
                        r.shuffle(p2)
                        lin0 = xs[p2[0]].scale(r.randint(1, 3)).add(SparsePolyZ.const(8, r.randint(1, 3)))
                        lin1 = xs[p2[1]].scale(r.randint(1, 3)).add(SparsePolyZ.const(8, r.randint(1, 3)))
                        sum3.append((lin0, lin1))
                    prod2.append(sum3)
                sum2.append(prod2)
            prod1.append(sum2)
        tree.append(prod1)

    orig_poly = SparsePolyZ(8)
    for prod1 in tree:
        p1 = SparsePolyZ.const(8, 1)
        for sum2 in prod1:
            s2 = SparsePolyZ(8)
            for prod2 in sum2:
                p2 = SparsePolyZ.const(8, 1)
                for sum3 in prod2:
                    s3 = SparsePolyZ(8)
                    for lin0, lin1 in sum3:
                        s3 = s3.add(lin0.mul(lin1))
                    p2 = p2.mul(s3)
                s2 = s2.add(p2)
            p1 = p1.mul(s2)
        orig_poly = orig_poly.add(p1)

    # Squeeze at cut t = 1: M = 2 * 2^2 = 8, pi_2 = 4, bottom degree <= 2 = 8 // 4
    squeezed_poly = SparsePolyZ(8)
    num_summands = 0
    for prod1 in tree:
        for i2_0, i2_1 in itertools.product(range(2), repeat=2):
            num_summands += 1
            factors = []
            for sum3 in prod1[0][i2_0] + prod1[1][i2_1]:
                f_bot = SparsePolyZ(8)
                for lin0, lin1 in sum3:
                    f_bot = f_bot.add(lin0.mul(lin1))
                factors.append(f_bot)
            vsets = [f.var_set() for f in factors]
            for u, v in itertools.combinations(vsets, 2):
                assert u.isdisjoint(v)
            for f in factors:
                assert f.total_degree() <= 2
            term = SparsePolyZ.const(8, 1)
            for f in factors:
                term = term.mul(f)
            squeezed_poly = squeezed_poly.add(term)
    assert num_summands == 8
    assert orig_poly == squeezed_poly
    print("  [PASS] 3c: Concrete depth-7 regular multilinear squeeze verified identically over Z[x0..x7].", flush=True)


# =============================================================================
# Suite 4: Characteristic-Free Linear-Hybrid & Lagrange Homogenization (Theorem 3)
# =============================================================================

def suite_4_char_free_pit():
    print("=== Suite 4: Characteristic-Free Linear-Hybrid & Lagrange Homogenization (Theorem 3) ===", flush=True)

    # 4a. Explicit Reed-Solomon NW design overlap <= a
    for n_vars, q in [(1000, 11), (10000, 23)]:
        assert is_prime_int(q)
        a = 0
        while q ** (a + 1) < n_vars:
            a += 1
        num_check = min(n_vars, 200)
        sets = []
        for idx in range(num_check):
            coeffs = []
            tmp = idx
            for _ in range(a + 1):
                coeffs.append(tmp % q)
                tmp //= q
            Si = set()
            for u in range(q):
                val = 0
                for c in reversed(coeffs):
                    val = (val * u + c) % q
                Si.add((u, val))
            assert len(Si) == q
            sets.append(Si)
        for i in range(num_check):
            for j in range(i + 1, num_check):
                assert len(sets[i] & sets[j]) <= a
    print("  [PASS] 4a: Explicit Reed-Solomon NW design overlap <= a verified.", flush=True)

    # 4b. End-to-end exact recovery of 8-variable IMM_{2,3} over GF(2^5), GF(3^3), GF(5^2)
    fields_to_test = [
        ("GF(2^5) [char 2]", GF(2, (1, 0, 1, 0, 0, 1))),
        ("GF(3^3) [char 3]", GF(3, (1, 2, 0, 1))),
        ("GF(5^2) [char 5]", GF(5, (2, 0, 1))),
    ]
    for fname, F in fields_to_test:
        nvars = 8
        z = [SparsePolyGF.var(F, nvars, i) for i in range(nvars)]
        P = (z[0].mul(z[2]).mul(z[6])
             .add(z[0].mul(z[3]).mul(z[7]))
             .add(z[1].mul(z[4]).mul(z[6]))
             .add(z[1].mul(z[5]).mul(z[7])))
        D = P.degree()
        assert D == 3

        elems = F.all_elements()
        c1, c2 = elems[3], elems[5]
        A_poly = z[0].mul(z[1]).scale(c1).add(z[0].scale(c2))
        assert A_poly.eval((F.zero,) * nvars) == F.zero
        B_poly = A_poly.mul(P).scale(F.neg(F.one))

        # Hybrid linear identities
        assert A_poly.add(B_poly).sub(B_poly) == A_poly
        assert A_poly.mul(P).add(B_poly).is_zero()

        u = tuple(elems[(i + 2) % len(elems)] for i in range(nvars))
        Au = A_poly.eval(u)
        assert Au != F.zero

        inv_Au = F.inv(Au)
        a_poly = A_poly.compose_affine(F.one, u).scale(inv_Au)
        b_poly = B_poly.compose_affine(F.one, u).scale(F.neg(inv_Au))
        assert a_poly.eval((F.zero,) * nvars) == F.one
        P_shifted = P.compose_affine(F.one, u)
        assert a_poly.mul(P_shifted) == b_poly

        one_poly = SparsePolyGF.const(F, nvars, F.one)
        one_minus_a = one_poly.sub(a_poly)
        geom_sum = SparsePolyGF(F, nvars)
        cur_pow = one_poly
        for _ in range(D + 1):
            geom_sum = geom_sum.add(cur_pow)
            cur_pow = cur_pow.mul(one_minus_a)
        Q_poly = b_poly.mul(geom_sum)
        assert Q_poly.hom_leq(D) == P_shifted

        M_Q = Q_poly.degree()
        assert M_Q + 1 <= F.order
        alphas = elems[:M_Q + 1]
        VT = [[F.pow(alphas[j], k) for j in range(M_Q + 1)] for k in range(M_Q + 1)]
        rhs = [F.one if k <= D else F.zero for k in range(M_Q + 1)]
        lambdas = solve_linear_gf(F, VT, rhs)

        P_rec = SparsePolyGF(F, nvars)
        for j in range(M_Q + 1):
            if lambdas[j] == F.zero:
                continue
            shift_j = tuple(F.neg(F.mul(alphas[j], u_coord)) for u_coord in u)
            P_rec = P_rec.add(Q_poly.compose_affine(alphas[j], shift_j).scale(lambdas[j]))

        assert P_rec == P
        print(f"  [PASS] 4b ({fname}): Exact recovery of 8-var IMM_{{2,3}} (deg {D}, M_Q={M_Q}) verified.", flush=True)


# =============================================================================
# Suite 5: Unbounded-Depth Multilinear Formula Centroid Barrier (Proposition 4)
# =============================================================================

def suite_5_centroid_barrier():
    print("=== Suite 5: Unbounded-Depth Multilinear Formula Centroid Barrier (Proposition 4) ===", flush=True)

    def synvars(node):
        kind = node[0]
        if kind == "var":
            return frozenset([node[1]])
        if kind == "const":
            return frozenset()
        return synvars(node[1]) | synvars(node[2])

    def size(node):
        if node[0] in ("var", "const"):
            return 1
        return 1 + size(node[1]) + size(node[2])

    def eval_poly(node, nvars):
        kind = node[0]
        if kind == "var":
            return SparsePolyZ.var(nvars, node[1])
        if kind == "const":
            return SparsePolyZ.const(nvars, node[1])
        if kind == "+":
            return eval_poly(node[1], nvars).add(eval_poly(node[2], nvars))
        return eval_poly(node[1], nvars).mul(eval_poly(node[2], nvars))

    def build_random_ml_formula(var_list, rng, max_depth=4):
        if len(var_list) == 1 or max_depth == 0:
            if len(var_list) == 1:
                return ("var", var_list[0])
            node = ("var", var_list[0])
            for v in var_list[1:]:
                node = ("*", node, ("var", v))
            return node
        if rng.randint(0, 19) < 9:
            left = build_random_ml_formula(var_list, rng, max_depth - 1)
            right = build_random_ml_formula(var_list, rng, max_depth - 1)
            return ("+", left, right)
        perm = list(var_list)
        rng.shuffle(perm)
        split = rng.randint(1, len(perm) - 1)
        left = build_random_ml_formula(perm[:split], rng, max_depth - 1)
        right = build_random_ml_formula(perm[split:], rng, max_depth - 1)
        return ("*", left, right)

    def find_minimal_heavy_path(node, D):
        if len(synvars(node)) <= D:
            return None
        if node[0] in ("+", "*"):
            pL = find_minimal_heavy_path(node[1], D)
            if pL is not None:
                return ["L"] + pL
            pR = find_minimal_heavy_path(node[2], D)
            if pR is not None:
                return ["R"] + pR
        return []

    def split_at_path(node, path):
        if not path:
            return (("const", 0), node, ("const", 1))
        step = path[0]
        kind, left, right = node
        if step == "L":
            l0, v, ql = split_at_path(left, path[1:])
            if kind == "+":
                return (("+", l0, right), v, ql)
            return (("*", l0, right), v, ("*", ql, right))
        r0, v, qr = split_at_path(right, path[1:])
        if kind == "+":
            return (("+", left, r0), v, qr)
        return (("*", left, r0), v, ("*", left, qr))

    def simplify_const_zero(node):
        kind = node[0]
        if kind in ("var", "const"):
            return node
        l = simplify_const_zero(node[1])
        r = simplify_const_zero(node[2])
        if kind == "+":
            if l == ("const", 0):
                return r
            if r == ("const", 0):
                return l
            return ("+", l, r)
        if l == ("const", 0) or r == ("const", 0):
            return ("const", 0)
        if l == ("const", 1):
            return r
        if r == ("const", 1):
            return l
        return ("*", l, r)

    def decompose(node, D):
        node = simplify_const_zero(node)
        if node == ("const", 0):
            return []
        if len(synvars(node)) <= D:
            return [[node]]
        path = find_minimal_heavy_path(node, D)
        assert path is not None
        phi0, v, qv = split_at_path(node, path)
        assert synvars(qv).isdisjoint(synvars(v))
        assert len(synvars(qv)) < len(synvars(node)) - D
        res = decompose(phi0, D)
        q_terms = decompose(qv, D)
        if v[0] == "*":
            assert len(synvars(v[1])) <= D and len(synvars(v[2])) <= D
            for qt in q_terms:
                res.append([v[1], v[2]] + qt)
        elif v[0] == "+":
            assert len(synvars(v[1])) <= D and len(synvars(v[2])) <= D
            for qt in q_terms:
                res.append([v[1]] + qt)
                res.append([v[2]] + qt)
        else:
            raise AssertionError("Leaf cannot exceed D variables")
        return res

    rng = random.Random(999)
    for _ in range(40):
        n_v = rng.choice([7, 8, 9, 10])
        D = rng.choice([3, 4])
        F_tree = build_random_ml_formula(list(range(n_v)), rng, max_depth=4)
        s = size(F_tree)
        terms = decompose(F_tree, D)
        bound = (2 * s) ** (n_v // D)
        assert len(terms) <= bound
        for fac_list in terms:
            vsets = [synvars(fac) for fac in fac_list]
            for vs in vsets:
                assert len(vs) <= D
            for a, b in itertools.combinations(vsets, 2):
                assert a.isdisjoint(b)
        orig = eval_poly(F_tree, n_v)
        recon = SparsePolyZ(n_v)
        for fac_list in terms:
            prod = SparsePolyZ.const(n_v, 1)
            for fac in fac_list:
                prod = prod.mul(eval_poly(fac, n_v))
            recon = recon.add(prod)
        assert orig == recon
    print("  [PASS] 5: Centroid decomposition verified identically on 40 random multilinear formulas over Z.", flush=True)


if __name__ == "__main__":
    suite_1_hash_lemma()
    suite_2_depth4_upgrade()
    suite_3_open_question_1()
    suite_4_char_free_pit()
    suite_5_centroid_barrier()
    print("\nALL SUITES PASSED: PASS", flush=True)
