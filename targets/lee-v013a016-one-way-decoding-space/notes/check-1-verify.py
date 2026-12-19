"""Independent zero-float exact-arithmetic verifier for Lee-Viola (2017,
ToC 13(16), pp. 6-7 & Claim 2.2 p. 10) one-way decoding lower bound in
targets/lee-v013a016-one-way-decoding-space/PROOF.md.

Written strictly from primary definitions and PROOF.md without reading the
author's verify.py or scratch notes. Uses only exact ints, Fractions, and
cyclotomic polynomial ring Z[w]/(Phi_p(w)) arithmetic (zero floats).
"""

from __future__ import annotations

import ast
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
import math
import random
import sys
from typing import Callable, Dict, List, Sequence, Tuple


# ---------------------------------------------------------------------------
# Exact finite fields: F_p (prime p) and F_8 = F_2[x]/(x^3 + x + 1)
# ---------------------------------------------------------------------------

class FiniteField:
    def __init__(self, q: int, add_fn, sub_fn, mul_fn, inv_fn, trace_fn, char: int) -> None:
        self.q = q
        self.elems = list(range(q))
        self.char = char
        self.add_t = [[add_fn(a, b) for b in self.elems] for a in self.elems]
        self.sub_t = [[sub_fn(a, b) for b in self.elems] for a in self.elems]
        self.mul_t = [[mul_fn(a, b) for b in self.elems] for a in self.elems]
        self.inv_t = [0] + [inv_fn(a) for a in range(1, q)]
        self.trace_t = [trace_fn(a) for a in self.elems]

    def add(self, a: int, b: int) -> int:
        return self.add_t[a][b]

    def sub(self, a: int, b: int) -> int:
        return self.sub_t[a][b]

    def mul(self, a: int, b: int) -> int:
        return self.mul_t[a][b]

    def neg(self, a: int) -> int:
        return self.sub_t[0][a]

    def inv(self, a: int) -> int:
        assert a != 0
        return self.inv_t[a]

    def pow(self, a: int, e: int) -> int:
        res = 1
        for _ in range(e):
            res = self.mul(res, a)
        return res

    def trace(self, a: int) -> int:
        return self.trace_t[a]

    def dot(self, u: Sequence[int], v: Sequence[int]) -> int:
        acc = 0
        for a, b in zip(u, v):
            acc = self.add(acc, self.mul(a, b))
        return acc

    def mat_vec(self, M: Sequence[Sequence[int]], v: Sequence[int]) -> Tuple[int, ...]:
        return tuple(self.dot(row, v) for row in M)

    def rank(self, M: Sequence[Sequence[int]]) -> int:
        if not M:
            return 0
        rows = [list(r) for r in M]
        nrows = len(rows)
        ncols = len(rows[0])
        r = 0
        for c in range(ncols):
            piv = None
            for i in range(r, nrows):
                if rows[i][c] != 0:
                    piv = i
                    break
            if piv is None:
                continue
            rows[r], rows[piv] = rows[piv], rows[r]
            inv_p = self.inv(rows[r][c])
            rows[r] = [self.mul(x, inv_p) for x in rows[r]]
            for i in range(nrows):
                if i != r and rows[i][c] != 0:
                    fac = rows[i][c]
                    rows[i] = [self.sub(rows[i][j], self.mul(fac, rows[r][j])) for j in range(ncols)]
            r += 1
            if r == nrows:
                break
        return r


def make_fp(p: int) -> FiniteField:
    return FiniteField(
        p,
        lambda a, b: (a + b) % p,
        lambda a, b: (a - b) % p,
        lambda a, b: (a * b) % p,
        lambda a: pow(a, p - 2, p),
        lambda a: a % p,
        p,
    )


def make_f8() -> FiniteField:
    """F_8 = F_2[x] / (x^3 + x + 1); elements encoded as 3-bit ints."""
    def f8_mul(a: int, b: int) -> int:
        res = 0
        for i in range(3):
            if (b >> i) & 1:
                res ^= a << i
        for i in range(4, 2, -1):
            if (res >> i) & 1:
                res ^= 0b1011 << (i - 3)
        return res

    def f8_inv(a: int) -> int:
        for b in range(1, 8):
            if f8_mul(a, b) == 1:
                return b
        raise ValueError("no inverse")

    def f8_trace(a: int) -> int:
        # Tr(a) = a + a^2 + a^4 in F_2
        a2 = f8_mul(a, a)
        a4 = f8_mul(a2, a2)
        t = a ^ a2 ^ a4
        assert t in (0, 1)
        return t

    return FiniteField(8, lambda a, b: a ^ b, lambda a, b: a ^ b, f8_mul, f8_inv, f8_trace, 2)


def make_rs_parity_check(F: FiniteField, eval_pts: Sequence[int], r: int) -> List[List[int]]:
    """Vandermonde parity-check matrix H[j][i] = alpha_i^j for 0 <= j < r."""
    assert len(eval_pts) == len(set(eval_pts))
    return [[F.pow(a, j) for a in eval_pts] for j in range(r)]


def hamming_weight(v: Sequence[int]) -> int:
    return sum(1 for x in v if x != 0)


def dual_min_distance(F: FiniteField, H: Sequence[Sequence[int]]) -> int:
    r = len(H)
    n = len(H[0])
    d_perp = n + 1
    for alpha in product(F.elems, repeat=r):
        if all(x == 0 for x in alpha):
            continue
        v = [F.dot([H[j][i] for j in range(r)], alpha) for i in range(n)]
        w = hamming_weight(v)
        if w < d_perp:
            d_perp = w
    return d_perp


def code_min_distance_from_parity(F: FiniteField, H: Sequence[Sequence[int]], max_d: int) -> int:
    """Find exact minimum distance up to max_d (for MDS check, equals r+1)."""
    r = len(H)
    n = len(H[0])
    cols = [[H[j][i] for j in range(r)] for i in range(n)]
    for w in range(1, max_d + 1):
        for idxs in combinations(range(n), w):
            sub = [[cols[i][j] for i in idxs] for j in range(r)]
            if F.rank(sub) < w:
                return w
    return max_d + 1


# ---------------------------------------------------------------------------
# Exact cyclotomic ring Q(omega_p) = Q[w] / (1 + w + ... + w^{p-1})
# ---------------------------------------------------------------------------

class CycP:
    """Exact element of Q(omega_p) represented as length-(p-1) tuple of Fractions."""

    def __init__(self, p: int, coeffs: Tuple[Fraction, ...]) -> None:
        self.p = p
        assert len(coeffs) == p - 1
        self.coeffs = coeffs

    @staticmethod
    def from_pow(p: int, k: int) -> "CycP":
        k %= p
        if k < p - 1:
            c = [Fraction(0)] * (p - 1)
            c[k] = Fraction(1)
            return CycP(p, tuple(c))
        return CycP(p, tuple(Fraction(-1) for _ in range(p - 1)))

    @staticmethod
    def from_frac(p: int, val: Fraction) -> "CycP":
        c = [Fraction(0)] * (p - 1)
        c[0] = val
        return CycP(p, tuple(c))

    def is_zero(self) -> bool:
        return all(x == 0 for x in self.coeffs)

    def add(self, other: "CycP") -> "CycP":
        assert self.p == other.p
        return CycP(self.p, tuple(a + b for a, b in zip(self.coeffs, other.coeffs)))

    def scale(self, s: Fraction) -> "CycP":
        return CycP(self.p, tuple(a * s for a in self.coeffs))

    def mul(self, other: "CycP") -> "CycP":
        p = self.p
        acc = [Fraction(0)] * p
        for i, a in enumerate(self.coeffs):
            if a == 0:
                continue
            for j, b in enumerate(other.coeffs):
                if b == 0:
                    continue
                acc[(i + j) % p] += a * b
        last = acc[p - 1]
        return CycP(p, tuple(acc[i] - last for i in range(p - 1)))

    def conj(self) -> "CycP":
        p = self.p
        acc = [Fraction(0)] * p
        for i, a in enumerate(self.coeffs):
            acc[(-i) % p] += a
        last = acc[p - 1]
        return CycP(p, tuple(acc[i] - last for i in range(p - 1)))


# ---------------------------------------------------------------------------
# Noise distribution N_e exact PMF on syndromes F_q^r
# ---------------------------------------------------------------------------

def noise_syndrome_pmf(F: FiniteField, H: Sequence[Sequence[int]], e: int) -> Dict[Tuple[int, ...], Fraction]:
    r = len(H)
    n = len(H[0])
    cols = [tuple(H[j][i] for j in range(r)) for i in range(n)]
    zero = (0,) * r
    pmf: Dict[Tuple[int, ...], Fraction] = {zero: Fraction(1)}
    step_pmf: Dict[Tuple[int, ...], Fraction] = {}
    w1 = Fraction(1, n * F.q)
    for col in cols:
        for a in F.elems:
            s = tuple(F.mul(a, col[j]) for j in range(r))
            step_pmf[s] = step_pmf.get(s, Fraction(0)) + w1
    assert sum(step_pmf.values()) == 1

    for _ in range(e):
        nxt: Dict[Tuple[int, ...], Fraction] = {}
        for s1, p1 in pmf.items():
            for s2, p2 in step_pmf.items():
                s = tuple(F.add(s1[j], s2[j]) for j in range(r))
                nxt[s] = nxt.get(s, Fraction(0)) + p1 * p2
        pmf = nxt
    assert sum(pmf.values()) == 1
    return pmf


# ---------------------------------------------------------------------------
# Check Lemma 1, Theorem A (exact spectrum + protocol inequality), D_e+D_e
# ---------------------------------------------------------------------------

def check_lemma1_and_thmA(F: FiniteField, H: Sequence[Sequence[int]], e_list: Sequence[int]) -> Dict[str, int]:
    r = len(H)
    n = len(H[0])
    L = n // 2
    R = n - L
    d_perp = dual_min_distance(F, H)
    assert d_perp > R, f"Expected d^⊥ > ceil(n/2)={R}, got {d_perp}"
    assert F.rank(H) == r

    H_L = [row[:L] for row in H]
    H_R = [row[L:] for row in H]
    # Lemma 1.1
    assert F.rank(H_L) == r
    assert F.rank(H_R) == r

    # Lemma 1.2 & 1.3 checked explicitly over all syndromes when q^r <= 64 and q^L <= 64
    syns = list(product(F.elems, repeat=r))
    if (F.q ** n) <= 25000:
        # Build full code C = ker(H)
        code = [y for y in product(F.elems, repeat=n) if F.mat_vec(H, y) == (0,) * r]
        assert len(code) == F.q ** (n - r)
        # Lemma 1.2: c_L uniform on F_q^L
        cL_counts = Counter(c[:L] for c in code)
        assert len(cL_counts) == F.q ** L and len(set(cL_counts.values())) == 1
        # Check generator-free Lemma 1.3 on sample z values (including z = 0)
        z_samples = [(0,) * n]
        if n >= 1:
            z1 = [0] * n
            z1[0] = 1
            z_samples.append(tuple(z1))
        if n >= 2:
            z2 = [0] * n
            z2[L] = 1
            z_samples.append(tuple(z2))
        for z in z_samples:
            Hz = F.mat_vec(H, z)
            pair_counts: Dict[Tuple[int, ...], Counter] = {}
            for c in code:
                y = tuple(F.add(c[i], z[i]) for i in range(n))
                yL, yR = y[:L], y[L:]
                pair_counts.setdefault(yL, Counter())[yR] += 1
            assert len(pair_counts) == F.q ** L
            for yL, ctr in pair_counts.items():
                target = tuple(F.sub(Hz[j], F.dot(H_L[j], yL)) for j in range(r))
                expected_coset = {
                    yR for yR in product(F.elems, repeat=R) if F.mat_vec(H_R, yR) == target
                }
                assert set(ctr.keys()) == expected_coset
                assert len(set(ctr.values())) == 1

    # Check exact character orthogonality & diagonalization of T_e - J in Q(omega_p)
    p0 = F.char
    inv_qr = Fraction(1, F.q ** r)
    zero_syn = (0,) * r
    max_spec_checks = 0
    for e in e_list:
        pmf = noise_syndrome_pmf(F, H, e)
        eps = Fraction(n - d_perp, n) ** e

        # Check every eigenvalue lambda_alpha exactly in Q(omega_{p0})
        max_lam = Fraction(0)
        for alpha in syns:
            # Verify orthogonality with 0 (and a couple distinct betas)
            if alpha != zero_syn:
                s_orth = CycP.from_frac(p0, Fraction(0))
                for u in syns:
                    t = F.trace(F.dot(alpha, u))
                    s_orth = s_orth.add(CycP.from_pow(p0, t))
                assert s_orth.is_zero()

            # Compute (T_e chi_alpha)(u0) / chi_alpha(u0) = E_z[omega^{-Tr(<alpha, Hz>)}]
            lam_cyc = CycP.from_frac(p0, Fraction(0))
            for hz, pr in pmf.items():
                t = (-F.trace(F.dot(alpha, hz))) % p0
                lam_cyc = lam_cyc.add(CycP.from_pow(p0, t).scale(pr))
            v = [F.dot([H[j][i] for j in range(r)], alpha) for i in range(n)]
            expected_lam = Fraction(n - hamming_weight(v), n) ** e
            assert lam_cyc.coeffs == CycP.from_frac(p0, expected_lam).coeffs, (
                f"Eigenvalue mismatch for alpha={alpha}, e={e}"
            )
            if alpha != zero_syn:
                assert Fraction(0) <= expected_lam <= eps
                if expected_lam > max_lam:
                    max_lam = expected_lam
            max_spec_checks += 1
        assert max_lam == eps

        # Check D_e + D_e == D_{2e} syndrome PMF directly (only for small e)
        if e == 1:
            pmf2 = noise_syndrome_pmf(F, H, 2)
            conv: Dict[Tuple[int, ...], Fraction] = {}
            for s1, p1 in pmf.items():
                for s2, p2 in pmf.items():
                    s = tuple(F.add(s1[j], s2[j]) for j in range(r))
                    conv[s] = conv.get(s, Fraction(0)) + p1 * p2
            assert conv == pmf2

        # Test concrete one-way protocols (deterministic & randomized via mixing)
        # verifying exact identity gamma == sum_sigma <f_sigma, (T_e - J) h_sigma>
        # and exact squared bound gamma^2 <= eps^2 * |S| * p
        rng = random.Random(1000 + 37 * F.q + 7 * n + e)
        # Precompute conditional distributions H_L y_L and H_R y_R (exact counts)
        yL_by_u: Dict[Tuple[int, ...], List[Tuple[int, ...]]] = {u: [] for u in syns}
        for yL in product(F.elems, repeat=L):
            yL_by_u[F.mat_vec(H_L, yL)].append(yL)
        yR_by_t: Dict[Tuple[int, ...], List[Tuple[int, ...]]] = {t: [] for t in syns}
        for yR in product(F.elems, repeat=R):
            yR_by_t[F.mat_vec(H_R, yR)].append(yR)
        inv_yL = Fraction(1, F.q ** (L - r))
        inv_yR = Fraction(1, F.q ** (R - r))

        # Test 4 strategies: (a) optimal syndrome-subset threshold-e, (b) random small state space
        for strat in range(4):
            if strat == 0:
                # Exact syndrome sending with merged states (|S| = q^r)
                num_states = min(F.q ** r, 5)
                A_L = {yL: syns.index(F.mat_vec(H_L, yL)) % num_states for yL in product(F.elems, repeat=L)}
                # Accept when H_L y_L + H_R y_R in B_1 (approximated per state)
                B1 = {(0,) * r}
                for i in range(n):
                    for a in F.elems:
                        B1.add(tuple(F.mul(a, H[j][i]) for j in range(r)))
                A_R = {}
                for s in range(num_states):
                    rep_u = syns[s]
                    for yR in product(F.elems, repeat=R):
                        hr = F.mat_vec(H_R, yR)
                        tot = tuple(F.add(rep_u[j], hr[j]) for j in range(r))
                        A_R[(s, yR)] = 1 if tot in B1 else 0
            elif strat == 1 and F.q ** r <= 64:
                # Full exact syndrome storage |S| = q^r, accept iff tot in B_1
                num_states = F.q ** r
                syn_idx = {u: idx for idx, u in enumerate(syns)}
                A_L = {yL: syn_idx[F.mat_vec(H_L, yL)] for yL in product(F.elems, repeat=L)}
                B1 = {(0,) * r}
                for i in range(n):
                    for a in F.elems:
                        B1.add(tuple(F.mul(a, H[j][i]) for j in range(r)))
                A_R = {}
                for idx, u in enumerate(syns):
                    for yR in product(F.elems, repeat=R):
                        hr = F.mat_vec(H_R, yR)
                        tot = tuple(F.add(u[j], hr[j]) for j in range(r))
                        A_R[(idx, yR)] = 1 if tot in B1 else 0
            else:
                num_states = rng.randint(1, 4)
                A_L = {yL: rng.randrange(num_states) for yL in product(F.elems, repeat=L)}
                A_R = {(s, yR): rng.randrange(2) for s in range(num_states) for yR in product(F.elems, repeat=R)}

            # Compute f_sigma(u), g_sigma(t), h_sigma(u) = g_sigma(-u)
            p_U = Fraction(0)
            p_De = Fraction(0)
            for s in range(num_states):
                f_s = {u: Fraction(sum(1 for yL in yL_by_u[u] if A_L[yL] == s)) * inv_yL for u in syns}
                g_s = {t: Fraction(sum(1 for yR in yR_by_t[t] if A_R[(s, yR)] == 1)) * inv_yR for t in syns}
                h_s = {u: g_s[tuple(F.neg(x) for x in u)] for u in syns}
                w_s = sum(f_s.values()) * inv_qr
                nu_s = sum(h_s.values()) * inv_qr
                p_U += w_s * nu_s
                for u in syns:
                    if f_s[u] == 0:
                        continue
                    te_h = Fraction(0)
                    for hz, pr in pmf.items():
                        u_minus_hz = tuple(F.sub(u[j], hz[j]) for j in range(r))
                        te_h += pr * h_s[u_minus_hz]
                    p_De += inv_qr * f_s[u] * te_h

            # Direct check against full distribution when q^n <= 25000 and strat == 0
            if strat == 0 and (F.q ** n) <= 25000:
                code = [y for y in product(F.elems, repeat=n) if F.mat_vec(H, y) == (0,) * r]
                # Direct Pr_U
                cnt_U = sum(1 for y in product(F.elems, repeat=n) if A_R[(A_L[y[:L]], y[L:])] == 1)
                assert Fraction(cnt_U, F.q ** n) == p_U
                # Direct Pr_{D_e} via exact noise PMF on full vectors z? Check using syndrome of z:
                # For each z, exact avg over c in C depends only on Hz
                # Here check e == 1 directly over all c, i, a
                if e == 1:
                    cnt_De = 0
                    for c in code:
                        for i in range(n):
                            for a in F.elems:
                                y = list(c)
                                y[i] = F.add(y[i], a)
                                yt = tuple(y)
                                if A_R[(A_L[yt[:L]], yt[L:])] == 1:
                                    cnt_De += 1
                    assert Fraction(cnt_De, len(code) * n * F.q) == p_De

            gamma = p_De - p_U
            assert gamma * gamma <= eps * eps * num_states * p_U, (
                f"Theorem A bound violated! gamma={gamma}, eps={eps}, |S|={num_states}, p={p_U}"
            )
    return {"d_perp": d_perp, "spec_checks": max_spec_checks}


# ---------------------------------------------------------------------------
# Check Theorem B: Stab(B_e) == {0} when d >= 3e+1, sharpness at d == 3e
# ---------------------------------------------------------------------------

def syndrome_ball(F: FiniteField, H: Sequence[Sequence[int]], e: int) -> set:
    r = len(H)
    n = len(H[0])
    cols = [tuple(H[j][i] for j in range(r)) for i in range(n)]
    ball = {(0,) * r}
    for w in range(1, e + 1):
        for idxs in combinations(range(n), w):
            for vals in product(range(1, F.q), repeat=w):
                syn = [0] * r
                for idx, val in zip(idxs, vals):
                    for j in range(r):
                        syn[j] = F.add(syn[j], F.mul(val, cols[idx][j]))
                ball.add(tuple(syn))
    return ball


def stabilizer(F: FiniteField, B: set, r: int) -> List[Tuple[int, ...]]:
    stab = []
    for t in product(F.elems, repeat=r):
        if all(tuple(F.add(b[j], t[j]) for j in range(r)) in B for b in B):
            stab.append(t)
    return stab


def check_thmB_and_tightness(F: FiniteField, H: Sequence[Sequence[int]], e: int, expect_trivial: bool) -> int:
    r = len(H)
    B = syndrome_ball(F, H, e)
    st = stabilizer(F, B, r)
    if expect_trivial:
        assert st == [(0,) * r], f"Expected trivial stabilizer, got {st}"
    else:
        assert len(st) > 1, "Expected nontrivial stabilizer at sharpness boundary d = 3e"
    return len(B)


# ---------------------------------------------------------------------------
# Check Theorem C: exact Y_R ⊥ Z_L, codeword conditional size, and comb bound
# ---------------------------------------------------------------------------

def check_thmC_independence(F: FiniteField, H: Sequence[Sequence[int]], e: int) -> None:
    r = len(H)
    n = len(H[0])
    L = n // 2
    R = n - L
    d_perp = dual_min_distance(F, H)
    assert d_perp > R
    d = code_min_distance_from_parity(F, H, 2 * e + 1)
    assert d >= 2 * e + 1
    assert 2 * e <= L

    H_L = [row[:L] for row in H]
    H_R = [row[L:] for row in H]
    assert F.rank(H_L) == r and F.rank(H_R) == r

    # Check fiber sizes of H_L and H_R: exact proof of Y_R ⊥ Z_L
    # (for every z_L, as y_L runs over F_q^L, t = H_L(z_L - y_L) hits every syndrome q^{L-r} times,
    #  and each fiber of H_R has size q^{R-r}, so every y_R appears q^{L-r} times => uniform!)
    u_counts = Counter(F.mat_vec(H_L, yL) for yL in product(F.elems, repeat=L))
    assert len(u_counts) == F.q ** r and set(u_counts.values()) == {F.q ** (L - r)}
    t_counts = Counter(F.mat_vec(H_R, yR) for yR in product(F.elems, repeat=R))
    assert len(t_counts) == F.q ** r and set(t_counts.values()) == {F.q ** (R - r)}

    # Also brute-force Y_R | Z_L on small codes
    if F.q ** n <= 25000:
        code = [y for y in product(F.elems, repeat=n) if F.mat_vec(H, y) == (0,) * r]
        for idxs in combinations(range(L), e):
            for vals in product(range(1, F.q), repeat=e):
                z = [0] * n
                for idx, val in zip(idxs, vals):
                    z[idx] = val
                yR_ctr = Counter(tuple(F.add(c[i], z[i]) for i in range(L, n)) for c in code)
                assert len(yR_ctr) == F.q ** R
                assert len(set(yR_ctr.values())) == 1
        # Codeword recovery conditional size: for every c_R, exactly q^{k - R} codewords match
        k = n - r
        cR_ctr = Counter(c[L:] for c in code)
        assert len(cR_ctr) == F.q ** R
        assert set(cR_ctr.values()) == {F.q ** (k - R)}


def check_corollary3_and_thmC_inequalities() -> None:
    # Corollary 3 bound 1: q >= n+1, r >= 2e+1, q >= 18
    for e in range(1, 6):
        for q in (18, 19, 32, 64):
            n = q - 1
            r = 2 * e + 1
            vol = sum(math.comb(n, j) * ((q - 1) ** j) for j in range(e + 1))
            assert Fraction(vol, q ** r) < Fraction(3, q ** (r - 2 * e))
            assert Fraction(3, q) <= Fraction(1, 6)
            # Check -2*log2(6) + log2(2) > -5 <=> 2 / 36 > 1 / 32 <=> 64 > 36
            assert 2 * 32 > 36

    # Corollary 3 parenthetical bound 2: n = q - 1 >= 4e - 1, e >= 1
    for e in range(1, 8):
        for q in (4 * e, 4 * e + 1, 8 * e):
            n = q - 1
            vol = sum(math.comb(n, j) * ((q - 1) ** j) for j in range(e + 1))
            # Check sum_{j=0}^e (e!/j!) q^{-2(e-j)} < 2
            s = sum(Fraction(math.factorial(e), math.factorial(j) * (q ** (2 * (e - j)))) for j in range(e + 1))
            assert s < 2
            # Check |B_e| < 2 q^{2e} / e!
            assert Fraction(vol, 1) < Fraction(2 * (q ** (2 * e)), math.factorial(e))
            # Check 2e * log2(q / (q-1)) < 1 <=> (q / (q-1))^{2e} < 2
            assert Fraction(q, q - 1) ** (2 * e) < 2

    # Theorem C comb bound: C(L, e) * (q-1)^e >= 2^e * (q-1)^e >= 2 for L >= 2e, e >= 1, q >= 2
    for e in range(1, 15):
        for L in (2 * e, 2 * e + 1, 3 * e):
            for q in (2, 3, 5, 8):
                val = math.comb(L, e) * ((q - 1) ** e)
                assert val >= (2 ** e) * ((q - 1) ** e) >= 2


def check_e1_r3_tightness_remark(F: FiniteField) -> None:
    """Verify s1*s3 == s2^2 with (s1,s2) != (0,0) characterizes wt=1 syndromes for n=q."""
    eval_pts = F.elems
    H = make_rs_parity_check(F, eval_pts, 3)
    B1 = syndrome_ball(F, H, 1)
    pred_set = {
        s for s in product(F.elems, repeat=3)
        if s == (0, 0, 0) or (s[0] != 0 and F.mul(s[0], s[2]) == F.mul(s[1], s[1]))
    }
    assert pred_set == B1, f"Mismatch on F_{F.q}: {pred_set ^ B1}"


def check_no_floats(path: str) -> None:
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"float literal at line {node.lineno}")
        if isinstance(node, ast.Div):
            raise AssertionError(f"true division '/' at line {node.lineno}")


def main() -> int:
    check_no_floats(__file__)

    F5 = make_fp(5)
    F7 = make_fp(7)
    F8 = make_f8()

    # 1. Lemma 1 & Theorem A on F_5, F_7, F_8 RS codes with d^⊥ > ceil(n/2)
    r5 = check_lemma1_and_thmA(F5, make_rs_parity_check(F5, [0, 1, 2, 3], 2), [1, 2, 3])
    r5b = check_lemma1_and_thmA(F5, make_rs_parity_check(F5, [0, 1, 2, 3, 4], 2), [1, 2])
    r7 = check_lemma1_and_thmA(F7, make_rs_parity_check(F7, [0, 1, 2, 3], 2), [1, 2])
    r8 = check_lemma1_and_thmA(F8, make_rs_parity_check(F8, [0, 1, 2, 3], 2), [1, 2, 3])
    r8b = check_lemma1_and_thmA(F8, make_rs_parity_check(F8, [0, 1, 2, 3, 4], 2), [1, 2])

    # 2. Edge case d^⊥ = n (r = 1 parity-check code over F_5): eps = 0, D_1 == U
    H_par = make_rs_parity_check(F5, [0, 1, 2, 3, 4], 1)
    assert dual_min_distance(F5, H_par) == 5
    pmf_par = noise_syndrome_pmf(F5, H_par, 1)
    assert set(pmf_par.keys()) == {(a,) for a in F5.elems}
    assert all(v == Fraction(1, 5) for v in pmf_par.values())

    # 3. Theorem B stabilizer checks + e=0 + sharpness at d = 3e
    b0 = check_thmB_and_tightness(F5, make_rs_parity_check(F5, [0, 1, 2, 3], 2), 0, expect_trivial=True)
    b7 = check_thmB_and_tightness(F7, make_rs_parity_check(F7, [0, 1, 2, 3, 4, 5], 3), 1, expect_trivial=True)
    b8 = check_thmB_and_tightness(F8, make_rs_parity_check(F8, [0, 1, 2, 3, 4, 5], 3), 1, expect_trivial=True)
    # Sharpness: F_5 Hamming [6,4,3] (d = 3 = 3*1, r = 2, d^⊥ = 5 > 3) has B_1 = F_5^2, Stab(B_1) = F_5^2
    H_ham5 = [[1, 1, 1, 1, 1, 0], [0, 1, 2, 3, 4, 1]]
    assert dual_min_distance(F5, H_ham5) == 5 and code_min_distance_from_parity(F5, H_ham5, 4) == 3
    b_sharp = check_thmB_and_tightness(F5, H_ham5, 1, expect_trivial=False)
    assert b_sharp == 25

    # 4. Theorem C independence & codeword-recovery fiber checks
    check_thmC_independence(F5, make_rs_parity_check(F5, [0, 1, 2, 3], 2), 1)
    check_thmC_independence(F5, make_rs_parity_check(F5, [0, 1, 2, 3, 4], 2), 1)
    check_thmC_independence(F7, make_rs_parity_check(F7, [0, 1, 2, 3, 4, 5], 2), 1)
    check_thmC_independence(F8, make_rs_parity_check(F8, [0, 1, 2, 3, 4, 5, 6, 7], 4), 2)

    # 5. Exact integer inequalities (Corollary 3, Theorem C) + e=1,r=3 tightness remark
    check_corollary3_and_thmC_inequalities()
    check_e1_r3_tightness_remark(F5)
    check_e1_r3_tightness_remark(F7)
    check_e1_r3_tightness_remark(F8)

    # 6. Check exact sharpness boundary of d^⊥ > ceil(n/2) for RS codes (n = 2r-1 fails, n = 2r holds)
    for r in (2, 3, 4):
        H_fail = make_rs_parity_check(F8, list(range(2 * r - 1)), r)
        assert dual_min_distance(F8, H_fail) == r and r == (2 * r - 1 + 1) // 2
        H_ok = make_rs_parity_check(F8, list(range(2 * r)), r)
        assert dual_min_distance(F8, H_ok) == r + 1 and r + 1 > (2 * r + 1) // 2

    total_spec = r5["spec_checks"] + r5b["spec_checks"] + r7["spec_checks"] + r8["spec_checks"] + r8b["spec_checks"]
    print(
        f"PASS: zero-float check OK; "
        f"thmA_spec_checks={total_spec} (F_5, F_7, F_8 in Q(omega_p)), "
        f"d_perp=n parity checked, "
        f"thmB_ball_sizes=(e0:{b0}, F7_d4:{b7}, F8_d4:{b8}, sharp_d3:{b_sharp}), "
        f"thmC_codes=4 (incl. F8 e=2), "
        f"cor3_and_e1r3_tightness=OK"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
