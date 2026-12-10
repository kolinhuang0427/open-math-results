#!/usr/bin/env python3
"""
Exact rational (pure-stdlib int / Fraction) verification suite for
targets/ambainis-0305179-mod-elem-dist/PROOF.md.

ZERO float, complex, ast.Div ('/'), negative exponents, random, or non-stdlib imports.
"""

from fractions import Fraction
from functools import lru_cache
import itertools
import math


# =============================================================================
# Exact integer & rational helpers (zero float, zero '/')
# =============================================================================

def fdiv(a, b):
    """Exact Fraction division a / b without using the '/' operator."""
    fa = a if isinstance(a, Fraction) else Fraction(a, 1)
    fb = b if isinstance(b, Fraction) else Fraction(b, 1)
    if fb.numerator == 0:
        raise ZeroDivisionError("fdiv by zero")
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def floor_cbrt_sq(n):
    """Exact integer floor(n^{2/3}) = max {K >= 0 : K^3 <= n^2}."""
    target = n * n
    lo, hi = 0, n
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if mid * mid * mid <= target:
            lo = mid
        else:
            hi = mid - 1
    assert lo * lo * lo <= target < (lo + 1) * (lo + 1) * (lo + 1)
    return lo


def ceil_8_r_32(r):
    """Exact integer ceil(8 * r^{3/2}) = min {m >= 0 : m^2 >= 64 * r^3}."""
    target = 64 * r * r * r
    s = math.isqrt(target)
    if s * s < target:
        s += 1
    assert s * s >= target and (s - 1) * (s - 1) < target
    return s


# =============================================================================
# Exact Symmetric Group Characters (Murnaghan-Nakayama) & Hook-Length Formula
# =============================================================================

def cycle_type(perm):
    n = len(perm)
    vis = [False] * n
    cycles = []
    for i in range(n):
        if not vis[i]:
            c = 0
            j = i
            while not vis[j]:
                vis[j] = True
                j = perm[j]
                c += 1
            cycles.append(c)
    return tuple(sorted(cycles, reverse=True))


def rim_hooks(lam, k):
    if not lam:
        return
    m = len(lam)
    betas = [lam[i] + (m - 1 - i) for i in range(m)]
    bset = set(betas)
    for b in betas:
        nb = b - k
        if nb >= 0 and nb not in bset:
            ht = sum(1 for x in betas if nb < x < b)
            new_betas = sorted([x for x in betas if x != b] + [nb], reverse=True)
            new_lam = tuple(x for x in (new_betas[i] - (m - 1 - i) for i in range(m)) if x > 0)
            yield new_lam, ht


@lru_cache(maxsize=None)
def chi_Sn(lam, mu):
    if not mu:
        return 1 if not lam else 0
    k, rest = mu[0], mu[1:]
    total = 0
    for nl, ht in rim_hooks(lam, k):
        if ht % 2 == 1:
            total -= chi_Sn(nl, rest)
        else:
            total += chi_Sn(nl, rest)
    return total


def hook_dim(lam):
    """Exact integer dimension of S_n irrep lam via hook-length formula."""
    if not lam:
        return 1
    n = sum(lam)
    rows = len(lam)
    cols = lam[0]
    col_h = [sum(1 for r in range(rows) if lam[r] > c) for c in range(cols)]
    denom = 1
    for r in range(rows):
        for c in range(lam[r]):
            denom *= (lam[r] - c) + (col_h[c] - r) - 1
    num = math.factorial(n)
    assert num % denom == 0
    return num // denom


def partitions_of(m, max_part=None):
    if max_part is None:
        max_part = m
    if m == 0:
        yield ()
        return
    for first in range(min(m, max_part), 0, -1):
        for rest in partitions_of(m - first, first):
            yield (first,) + rest


def sub_partitions(eta):
    seen = set()
    for i in range(len(eta)):
        if i == len(eta) - 1 or eta[i] > eta[i + 1]:
            t = list(eta)
            t[i] -= 1
            tp = tuple(x for x in t if x > 0)
            if tp not in seen:
                seen.add(tp)
                yield tp


def sup_partitions(eta):
    seen = set()
    for i in range(len(eta)):
        if i == 0 or eta[i] < eta[i - 1]:
            z = list(eta)
            z[i] += 1
            zp = tuple(z)
            if zp not in seen:
                seen.add(zp)
                yield zp
    zp = eta + (1,)
    if zp not in seen:
        yield zp


# =============================================================================
# Fast Exact Indexed Group Algebra Q[S_N]
# Element represented as (vec: list[int] of length N!, denom: int)
# =============================================================================

class SymAlgebra:
    def __init__(self, N):
        self.N = N
        self.perms = list(itertools.permutations(range(N)))
        self.M = len(self.perms)
        self.idx = {p: i for i, p in enumerate(self.perms)}
        self.e_idx = self.idx[tuple(range(N))]
        # Precompute inverse table
        self.inv = [0] * self.M
        for i, p in enumerate(self.perms):
            q = [0] * N
            for a, b in enumerate(p):
                q[b] = a
            self.inv[i] = self.idx[tuple(q)]
        # Precompute multiplication table: mul[i][j] = idx[compose(p_i, p_j)]
        # where compose(p1, p2)[k] = p1[p2[k]] (matching V_{p1} V_{p2} = V_{p1 p2})
        self.mul = [[0] * self.M for _ in range(self.M)]
        idx = self.idx
        perms = self.perms
        for i, p1 in enumerate(perms):
            row = self.mul[i]
            for j, p2 in enumerate(perms):
                row[j] = idx[tuple(p1[x] for x in p2)]
        self._idem_cache = {}

    def _reduce(self, vec, denom):
        if denom < 0:
            denom = -denom
            vec = [-c for c in vec]
        g = denom
        for c in vec:
            if c != 0:
                g = math.gcd(g, abs(c))
                if g == 1:
                    break
        if g > 1:
            denom //= g
            vec = [c // g for c in vec]
        if all(c == 0 for c in vec):
            return [0] * self.M, 1
        return vec, denom

    def zero(self):
        return [0] * self.M, 1

    def ident(self):
        v = [0] * self.M
        v[self.e_idx] = 1
        return v, 1

    def perm_elem(self, pi):
        v = [0] * self.M
        v[self.idx[tuple(pi)]] = 1
        return v, 1

    def scale(self, A, frac):
        f = frac if isinstance(frac, Fraction) else Fraction(frac, 1)
        if f.numerator == 0:
            return self.zero()
        va, da = A
        num = f.numerator
        return self._reduce([c * num for c in va], da * f.denominator)

    def add(self, A, B, sign_b=1):
        va, da = A
        vb, db = B
        g = math.gcd(da, db)
        ma = db // g
        mb = (da // g) * sign_b
        return self._reduce([va[i] * ma + vb[i] * mb for i in range(self.M)], (da // g) * db)

    def sub(self, A, B):
        return self.add(A, B, sign_b=-1)

    def mult(self, A, B):
        va, da = A
        vb, db = B
        a_nz = [(i, c) for i, c in enumerate(va) if c != 0]
        b_nz = [(j, c) for j, c in enumerate(vb) if c != 0]
        if not a_nz or not b_nz:
            return self.zero()
        out = [0] * self.M
        mul = self.mul
        for i, c1 in a_nz:
            row = mul[i]
            for j, c2 in b_nz:
                out[row[j]] += c1 * c2
        return self._reduce(out, da * db)

    def adj(self, A):
        va, da = A
        inv = self.inv
        return [va[inv[i]] for i in range(self.M)], da

    def conj(self, pi, A):
        va, da = A
        p_idx = self.idx[tuple(pi)]
        pinv_idx = self.inv[p_idx]
        mul = self.mul
        row_p = mul[p_idx]
        out = [0] * self.M
        for i, c in enumerate(va):
            if c != 0:
                out[row_p[mul[i][pinv_idx]]] += c
        return out, da

    def eq(self, A, B):
        va, da = A
        vb, db = B
        if da == db:
            return va == vb
        return all(va[i] * db == vb[i] * da for i in range(self.M))

    def delta(self, coord, A):
        va, da = A
        perms = self.perms
        return self._reduce([va[i] if perms[i][coord] != coord else 0 for i in range(self.M)], da)

    def trace(self, A):
        va, da = A
        return Fraction(self.M * va[self.e_idx], da)

    def trace_prod(self, A, B):
        va, da = A
        vb, db = B
        inv = self.inv
        s = 0
        for i, c in enumerate(va):
            if c != 0:
                s += c * vb[inv[i]]
        return Fraction(self.M * s, da * db)

    def central_idempotent(self, subset, lam):
        key = (subset, lam)
        if key in self._idem_cache:
            return self._idem_cache[key]
        k = len(subset)
        assert sum(lam) == k
        d = hook_dim(lam)
        fact = math.factorial(k)
        v = [0] * self.M
        idx = self.idx
        N = self.N
        for sub_p in itertools.permutations(range(k)):
            ch = chi_Sn(lam, cycle_type(sub_p))
            if ch == 0:
                continue
            full_pi = list(range(N))
            for a, b in enumerate(sub_p):
                full_pi[subset[a]] = subset[b]
            v[idx[tuple(full_pi)]] += ch * d
        res = self._reduce(v, fact)
        self._idem_cache[key] = res
        return res

    def to_matrix(self, A):
        """Convert A in Q[S_N] to an M x M matrix of Fractions acting on Y."""
        va, da = A
        M = self.M
        mat = [[Fraction(0, 1)] * M for _ in range(M)]
        # (y_pi)[i] = y[pi^{-1}(i)]. As bijection y in S_N, y_pi = y o pi^{-1},
        # which in our compose(p1, p2) = p1 o p2 is compose(y, pi^{-1})!
        inv = self.inv
        mul = self.mul
        for p_idx, c in enumerate(va):
            if c == 0:
                continue
            val = Fraction(c, da)
            pinv = inv[p_idx]
            for col in range(M):
                mat[mul[col][pinv]][col] += val
        return mat


# =============================================================================
# SUITE 1: Exact Q[S_N] Group-Algebra & Representation Identities
# =============================================================================

def run_suite_1():
    print("=== SUITE 1: Exact Q[S_N] Group-Algebra & Representation Identities ===")
    cases = [(4, 2), (4, 3), (5, 2), (5, 3), (5, 4), (6, 2), (6, 3), (6, 4)]
    algebras = {N: SymAlgebra(N) for N in (4, 5, 6)}
    overlap_checks = 0
    block_checks = 0
    schur_checks = 0

    for N, r in cases:
        alg = algebras[N]
        all_c = tuple(range(N))
        c_2N = tuple(range(1, N))
        c_rN = tuple(range(r, N))
        c_r1N = tuple(range(r + 1, N))
        c_id_r = tuple(range(r))
        c_id_2r = tuple(range(1, r))

        Pi_id_r = alg.central_idempotent(c_id_r, (r,))
        Pi_id_2r = alg.central_idempotent(c_id_2r, (r - 1,)) if r > 2 else alg.ident()

        T = alg.zero()
        for j in range(1, r):
            pi = list(range(N))
            pi[0], pi[j] = pi[j], pi[0]
            T = alg.add(T, alg.perm_elem(pi))

        # Eq. (8): Delta_1^Y o Pi_id_[r] == (1/r) Pi_id_{2..r} T
        assert alg.eq(alg.delta(0, Pi_id_r), alg.scale(alg.mult(Pi_id_2r, T), Fraction(1, r)))

        # Eq. (12): T^2 Pi_id_{2..r} == ((r-1)I + (r-2)T) Pi_id_{2..r}
        lhs12 = alg.mult(alg.mult(T, T), Pi_id_2r)
        rhs12 = alg.mult(alg.add(alg.scale(alg.ident(), r - 1), alg.scale(T, r - 2)), Pi_id_2r)
        assert alg.eq(lhs12, rhs12)

        max_k = 2 if N >= 6 else 1
        B_primes = []
        for k in range(max_k + 1):
            for eta in partitions_of(k):
                if N - r - k < (eta[0] if eta else 0):
                    continue
                bar_eta = (N - k,) + eta
                bar_eta_1 = (N - 1 - k,) + eta
                bar_eta_r = (N - r - k,) + eta

                P_be = alg.central_idempotent(all_c, bar_eta)
                P_be1 = alg.central_idempotent(c_2N, bar_eta_1)
                P_ber = alg.central_idempotent(c_rN, bar_eta_r)

                P_comb = alg.mult(P_ber, P_be1)
                P_top = alg.mult(P_be, P_ber)

                # Eq. (4) & (5)
                assert alg.eq(alg.mult(Pi_id_2r, P_comb), P_comb)
                assert alg.eq(alg.mult(Pi_id_r, P_top), P_top)
                assert alg.eq(alg.mult(P_top, Pi_id_r), P_top)

                # Eq. (2) & Lemma 4 symmetries
                M_eta = alg.sub(alg.scale(alg.mult(P_comb, Pi_id_r), r), alg.scale(P_top, r - 1))
                assert alg.eq(alg.mult(Pi_id_2r, M_eta), M_eta)
                assert alg.eq(alg.mult(M_eta, Pi_id_r), M_eta)

                # Prop 1 Step 1: Delta_1^Y equivalence & exact bar_eta cancellation (Eq. 9)
                Bp_eta = alg.sub(alg.mult(P_comb, T), alg.scale(P_top, r - 1))
                assert alg.eq(alg.delta(0, Bp_eta), alg.delta(0, M_eta))
                assert alg.eq(alg.mult(P_be, Bp_eta), alg.zero())
                B_primes.append(Bp_eta)
                block_checks += 1

                # Prop 1 Step 3: Exact Schur-averaged Gram matrix over R' (Eq. 13-14)
                if N - 2 - k >= k + 1:
                    Bp_sq = alg.mult(alg.adj(Bp_eta), Bp_eta)
                    Rp_sum = alg.zero()
                    for comb in itertools.combinations(range(1, N), r - 1):
                        rest = [t for t in range(1, N) if t not in comb]
                        pi = (0,) + comb + tuple(rest)
                        Rp_sum = alg.add(Rp_sum, alg.conj(pi, Bp_sq))
                    pred_schur = alg.zero()
                    card_Rp = math.comb(N - 1, r - 1)
                    d_ber = hook_dim(bar_eta_r)
                    d_be1 = hook_dim(bar_eta_1)
                    for zeta in sup_partitions(eta):
                        bar_zeta = (N - 1 - k,) + zeta
                        bar_zeta_1 = (N - 2 - k,) + zeta
                        P_bz = alg.central_idempotent(all_c, bar_zeta)
                        P_bz1 = alg.central_idempotent(c_2N, bar_zeta_1)
                        b_row = b_col = None
                        for ri in range(len(zeta)):
                            ev = eta[ri] if ri < len(eta) else 0
                            if zeta[ri] > ev:
                                b_row = ri + 2
                                b_col = zeta[ri]
                                break
                        d1 = (N - k - 2) - (b_col - b_row)
                        alpha_sq = Fraction((r - 1) * (r - 1), d1 * d1)
                        beta_sq = Fraction(r - 1, 1) - Fraction((r - 1) * (r - 2), d1) - alpha_sq
                        d_bz1 = hook_dim(bar_zeta_1)
                        c1 = card_Rp * alpha_sq * Fraction(d_ber, d_be1)
                        c2 = card_Rp * beta_sq * Fraction(d_ber, d_bz1)
                        pred_schur = alg.add(pred_schur, alg.scale(alg.mult(P_bz, P_be1), c1))
                        pred_schur = alg.add(pred_schur, alg.scale(alg.mult(P_bz, P_bz1), c2))
                    assert alg.eq(Rp_sum, pred_schur), f"Schur average failed at N={N}, r={r}, eta={eta}"
                    schur_checks += 1

                # Lemma 3 & Prop 2: Exact overlaps & E^* E = sin^2 * (Pi_1 + Pi_2)
                if k >= 1 and r < N:
                    c_1r1 = tuple(range(1, r)) + tuple(range(r + 1, N))
                    c_only = tuple(range(0, r)) + tuple(range(r + 1, N))
                    for theta in sub_partitions(eta):
                        if N - r - k < (theta[0] if theta else 0):
                            continue
                        b_row = b_col = None
                        for ri in range(len(eta)):
                            tv = theta[ri] if ri < len(theta) else 0
                            if eta[ri] > tv:
                                b_row = ri + 2
                                b_col = eta[ri]
                                break
                        ct_b = b_col - b_row

                        bar_th_r1 = (N - r - k,) + theta
                        bar_th_1r1 = (N - 1 - k,) + theta
                        bar_th_only = (N - k,) + theta
                        bar_eta_1r1 = (N - 2 - k,) + eta
                        bar_eta_only = (N - 1 - k,) + eta

                        P_th_r1 = alg.central_idempotent(c_r1N, bar_th_r1)
                        P_th_1r1 = alg.central_idempotent(c_1r1, bar_th_1r1)
                        P_th_only = alg.central_idempotent(c_only, bar_th_only)

                        # Eq. (7): Delta_{r+1}^Y annihilation
                        assert alg.eq(alg.delta(r, alg.mult(P_th_r1, P_th_1r1)), alg.zero())
                        assert alg.eq(alg.delta(r, alg.mult(P_th_r1, P_th_only)), alg.zero())

                        # M_A overlap & E_A^* E_A
                        W1_A = alg.mult(P_th_r1, P_comb)
                        Pi1_A = alg.mult(alg.mult(P_th_r1, P_th_1r1), P_be1)
                        ov_A = fdiv(alg.trace_prod(W1_A, Pi1_A), alg.trace(W1_A))
                        d_A = (N - k - 2) - ct_b
                        sin2_A = Fraction(r - 1, d_A * (d_A - r + 2))
                        assert ov_A == Fraction(1, 1) - sin2_A

                        if N - 2 - k >= eta[0]:
                            P_be_1r1 = alg.central_idempotent(c_1r1, bar_eta_1r1)
                            Pi2_A = alg.mult(alg.mult(alg.mult(P_th_r1, Pi_id_2r), P_be_1r1), P_be1)
                            E_A = alg.sub(W1_A, Pi1_A)
                            assert alg.eq(alg.mult(alg.adj(E_A), E_A), alg.scale(alg.add(Pi1_A, Pi2_A), sin2_A))

                        # M_B overlap & E_B^* E_B
                        W1_B = alg.mult(P_th_r1, P_top)
                        Pi1_B = alg.mult(alg.mult(P_th_r1, P_th_only), P_be)
                        ov_B = fdiv(alg.trace_prod(W1_B, Pi1_B), alg.trace(W1_B))
                        D_B = (N - k - 1) - ct_b
                        sin2_B = Fraction(r, D_B * (D_B - r + 1))
                        assert ov_B == Fraction(1, 1) - sin2_B

                        if N - 1 - k >= eta[0]:
                            P_be_only = alg.central_idempotent(c_only, bar_eta_only)
                            Pi2_B = alg.mult(alg.mult(alg.mult(P_th_r1, Pi_id_r), P_be_only), P_be)
                            E_B = alg.sub(W1_B, Pi1_B)
                            assert alg.eq(alg.mult(alg.adj(E_B), E_B), alg.scale(alg.add(Pi1_B, Pi2_B), sin2_B))

                        overlap_checks += 1

        # Pairwise orthogonality of all B'_eta
        for i in range(len(B_primes)):
            for j in range(i + 1, len(B_primes)):
                assert alg.eq(alg.mult(alg.adj(B_primes[i]), B_primes[j]), alg.zero())

    print(f"  PASS: {len(cases)} (N,r) pairs, {block_checks} eta-blocks, {schur_checks} exact Schur averages, "
          f"{overlap_checks} exact Lemma 3 overlap + E^*E identities verified identically.")
    return algebras


# =============================================================================
# SUITE 2: Exact Literal String-Indexed Adversary Matrix Gamma_hat
# =============================================================================

def verify_literal_case(alg, r, K, cert_gram_bound):
    N = alg.N
    D0 = alg.perms
    idx0 = alg.idx
    n0 = alg.M

    D1 = []
    for S in itertools.combinations(range(N), r):
        rest = [i for i in range(N) if i not in S]
        for vals in itertools.permutations(range(N), N - r + 1):
            x = [0] * N
            for i in S:
                x[i] = vals[0]
            for pos, v in zip(rest, vals[1:]):
                x[pos] = v
            D1.append(tuple(x))
    n1 = len(D1)
    assert n1 == math.comb(N, r) * math.factorial(N) // math.factorial(r - 1)
    assert len(set(D1)) == n1

    all_c = tuple(range(N))
    c_2N = tuple(range(1, N))
    c_rN = tuple(range(r, N))
    Pi_id_r = alg.central_idempotent(tuple(range(r)), (r,))
    M_hat = alg.zero()
    for k in range(K):
        ck = K - k
        for eta in partitions_of(k):
            P_be = alg.central_idempotent(all_c, (N - k,) + eta)
            P_be1 = alg.central_idempotent(c_2N, (N - 1 - k,) + eta)
            P_ber = alg.central_idempotent(c_rN, (N - r - k,) + eta)
            M_eta = alg.sub(
                alg.scale(alg.mult(alg.mult(P_ber, P_be1), Pi_id_r), r),
                alg.scale(alg.mult(P_be, P_ber), r - 1),
            )
            M_hat = alg.add(M_hat, alg.scale(M_eta, ck))

    # Convert M_hat to exact integer matrix M_int over common denominator D_m = M_hat[1]
    va_m, D_m = M_hat
    M_int = [[0] * n0 for _ in range(n0)]
    inv_t = alg.inv
    mul_t = alg.mul
    for p_idx, c in enumerate(va_m):
        if c == 0:
            continue
        pinv = inv_t[p_idx]
        for col in range(n0):
            M_int[mul_t[col][pinv]][col] += c

    # Verify algebra delta matches literal matrix entrywise product on Y
    D0_M_mat = alg.to_matrix(alg.delta(0, M_hat))
    for a in range(n0):
        for b in range(n0):
            expected = Fraction(M_int[a][b], D_m) if D0[a][0] != D0[b][0] else Fraction(0, 1)
            assert D0_M_mat[a][b] == expected

    # Build literal exact-integer scaled matrix Gamma_int = D_m * Gamma_hat
    # (so Gamma_hat = Gamma_int / D_m, with Gamma_int[x, z] = fact_r1 * M_int[y', z'])
    fact_r1 = math.factorial(r - 1)
    Gamma_int = [[0] * n0 for _ in range(n1)]
    row_has_0 = [False] * n1

    for row_idx, x in enumerate(D1):
        counts = {}
        for i, val in enumerate(x):
            counts.setdefault(val, []).append(i)
        S = [pos for pos in counts.values() if len(pos) == r][0]
        rest = [i for i in range(N) if i not in S]
        missing = [v for v in range(N) if v not in counts]
        row_has_0[row_idx] = (0 in S)
        pi = tuple(S + rest)
        p_idx = idx0[pi]
        y = [0] * N
        y[S[0]] = x[S[0]]
        for a in range(1, r):
            y[S[a]] = missing[a - 1]
        for i in rest:
            y[i] = x[i]
        yp_idx = mul_t[idx0[tuple(y)]][p_idx]
        row_M = M_int[yp_idx]
        row_G = Gamma_int[row_idx]
        for col_idx in range(n0):
            row_G[col_idx] = row_M[mul_t[col_idx][p_idx]] * fact_r1

        # Verify fiber independence on first 6 rows
        if row_idx < 6 and r >= 3:
            y2 = list(y)
            y2[S[1]], y2[S[2]] = y2[S[2]], y2[S[1]]
            yp2_idx = mul_t[idx0[tuple(y2)]][p_idx]
            row_M2 = M_int[yp2_idx]
            for col_idx in range(n0):
                assert row_G[col_idx] == row_M2[mul_t[col_idx][p_idx]] * fact_r1

    # Check exact ||Gamma_hat |u>||^2 == (r-1)! C(N,r) K^2
    sum_rs_sq = 0
    for row_idx in range(n1):
        rs = sum(Gamma_int[row_idx])
        sum_rs_sq += rs * rs
    scale_sq = fact_r1 * math.comb(N, r)
    assert Fraction(sum_rs_sq, n0 * D_m * D_m) == Fraction(scale_sq * K * K, 1)

    # Exact integer Gram matrices G_i_int = (D_m)^2 * (Delta_i o Gamma_hat)^T (Delta_i o Gamma_hat)
    def gram_delta_int(coord):
        G = [[0] * n0 for _ in range(n0)]
        d0_col = [D0[c][coord] for c in range(n0)]
        for row_idx in range(n1):
            xv = D1[row_idx][coord]
            row = Gamma_int[row_idx]
            active = [(c, row[c]) for c in range(n0) if d0_col[c] != xv and row[c] != 0]
            la = len(active)
            for idx_a in range(la):
                ca, va = active[idx_a]
                G_ca = G[ca]
                G_ca[ca] += va * va
                for idx_b in range(idx_a + 1, la):
                    cb, vb = active[idx_b]
                    prod = va * vb
                    G_ca[cb] += prod
                    G[cb][ca] += prod
        return G

    G0_int = gram_delta_int(0)
    for i in range(1, N):
        Gi_int = gram_delta_int(i)
        sigma = list(range(N))
        sigma[0], sigma[i] = sigma[i], sigma[0]
        s_idx = idx0[tuple(sigma)]
        perm_idx = [mul_t[c][s_idx] for c in range(n0)]
        for a in range(n0):
            pa = perm_idx[a]
            row_i = Gi_int[a]
            row_0 = G0_int[pa]
            for b in range(n0):
                assert row_i[b] == row_0[perm_idx[b]]

    # Verify exact isometry identities for Gamma'_hat and Gamma''_hat
    G0p_int = [[0] * n0 for _ in range(n0)]
    G0pp_int = [[0] * n0 for _ in range(n0)]
    d0_col0 = [D0[c][0] for c in range(n0)]
    for row_idx in range(n1):
        xv = D1[row_idx][0]
        row = Gamma_int[row_idx]
        target = G0p_int if row_has_0[row_idx] else G0pp_int
        active = [(c, row[c]) for c in range(n0) if d0_col0[c] != xv and row[c] != 0]
        la = len(active)
        for idx_a in range(la):
            ca, va = active[idx_a]
            t_ca = target[ca]
            t_ca[ca] += va * va
            for idx_b in range(idx_a + 1, la):
                cb, vb = active[idx_b]
                prod = va * vb
                t_ca[cb] += prod
                target[cb][ca] += prod

    Dm_sq = D_m * D_m
    D0_M = alg.delta(0, M_hat)
    D0_M_sq = alg.mult(alg.adj(D0_M), D0_M)
    Rp_sum = alg.zero()
    for comb in itertools.combinations(range(1, N), r - 1):
        rest = [t for t in range(1, N) if t not in comb]
        pi = (0,) + comb + tuple(rest)
        Rp_sum = alg.add(Rp_sum, alg.conj(pi, D0_M_sq))
    Rp_mat = alg.to_matrix(alg.scale(Rp_sum, fact_r1))
    for a in range(n0):
        for b in range(n0):
            assert Fraction(G0p_int[a][b], Dm_sq) == Rp_mat[a][b]

    if r < N:
        Dr_M = alg.delta(r, M_hat)
        Dr_M_sq = alg.mult(alg.adj(Dr_M), Dr_M)
        Rpp_sum = alg.zero()
        avail = [t for t in range(N) if t != r]
        for comb in itertools.combinations(avail, r):
            rest = [t for t in avail if t not in comb]
            pi = comb + (r,) + tuple(rest)
            Rpp_sum = alg.add(Rpp_sum, alg.conj(pi, Dr_M_sq))
        tau0 = list(range(N))
        tau0[0], tau0[r] = tau0[r], tau0[0]
        Rpp_mat = alg.to_matrix(alg.conj(tuple(tau0), alg.scale(Rpp_sum, fact_r1)))
        for a in range(n0):
            for b in range(n0):
                assert Fraction(G0pp_int[a][b], Dm_sq) == Rpp_mat[a][b]

    # Exact spectral certification of G0 via orthogonal idempotents Pi^lam_{mu_1}:
    # Since G0 commutes with S_{[2,N]} x S_Sigma and Y is multiplicity-free,
    # G0 == sum_{lam |- N} sum_{mu < lam} e_{lam, mu} Pi^lam_{mu_1} EXACTLY!
    rebuilt = [[Fraction(0, 1)] * n0 for _ in range(n0)]
    sum_idems = [[Fraction(0, 1)] * n0 for _ in range(n0)]
    exact_eigs = []
    for lam in partitions_of(N):
        P_lam = alg.central_idempotent(all_c, lam)
        for mu in sub_partitions(lam):
            P_mu1 = alg.central_idempotent(c_2N, mu)
            P_lm = alg.mult(P_lam, P_mu1)
            # Verify P_lm is a non-zero symmetric idempotent
            assert alg.eq(alg.mult(P_lm, P_lm), P_lm) and alg.eq(alg.adj(P_lm), P_lm)
            P_mat = alg.to_matrix(P_lm)
            # Extract exact eigenvalue e = Tr(G0 * P_mat) / Tr(P_mat)
            tr_P = alg.trace(P_lm)
            assert tr_P > 0
            tr_GP = Fraction(0, 1)
            for a in range(n0):
                row_g = G0_int[a]
                row_p = P_mat[a]
                for b in range(n0):
                    if row_g[b] != 0 and row_p[b] != 0:
                        tr_GP += row_p[b] * row_g[b]
            e_lm = fdiv(tr_GP, tr_P * Dm_sq)
            exact_eigs.append(e_lm)
            for a in range(n0):
                row_r = rebuilt[a]
                row_s = sum_idems[a]
                row_p = P_mat[a]
                for b in range(n0):
                    pab = row_p[b]
                    if pab != 0:
                        row_s[b] += pab
                        row_r[b] += e_lm * pab
    # Verify sum_idems == I and rebuilt == G0_int / Dm_sq entry-for-entry!
    for a in range(n0):
        for b in range(n0):
            assert sum_idems[a][b] == (Fraction(1, 1) if a == b else Fraction(0, 1))
            assert rebuilt[a][b] == Fraction(G0_int[a][b], Dm_sq)
    max_eig_sq = fdiv(max(exact_eigs), scale_sq)
    assert max_eig_sq < cert_gram_bound
    adv_sq_exact = fdiv(Fraction(K * K, 1), max_eig_sq)

    # Also cross-check via exact fraction-free Bareiss Sylvester criterion on N <= 4
    if N <= 4:
        c_num = cert_gram_bound.numerator
        c_den = cert_gram_bound.denominator
        diag_add = c_num * scale_sq * Dm_sq
        A_cert = [[(diag_add if a == b else 0) - c_den * G0_int[a][b] for b in range(n0)] for a in range(n0)]
        prev_pivot = 1
        for k in range(n0):
            piv = A_cert[k][k]
            assert piv > 0
            row_k = A_cert[k]
            for i in range(k + 1, n0):
                row_i = A_cert[i]
                aik = row_i[k]
                for j in range(k + 1, n0):
                    num = piv * row_i[j] - aik * row_k[j]
                    assert num % prev_pivot == 0
                    row_i[j] = num // prev_pivot
            prev_pivot = piv

    print(f"  PASS (N={N}, r={r}, K={K}): |D0|={n0}, |D1|={n1}, ||Gamma|u>||^2={K*K}, "
          f"all {N} coord Grams congruent, Gamma'/Gamma'' isometries exact, "
          f"exact ||Delta_1 o Gamma||^2 = {max_eig_sq} (< {cert_gram_bound}), exact Adv^pm(Gamma)^2 >= {adv_sq_exact}.")


def run_suite_2(algebras):
    print("\n=== SUITE 2: Exact Literal String-Indexed Adversary Matrix Verification ===")
    verify_literal_case(algebras[4], r=3, K=1, cert_gram_bound=Fraction(1, 2))
    verify_literal_case(algebras[5], r=3, K=2, cert_gram_bound=Fraction(5, 4))


# =============================================================================
# SUITE 3: Exact Lemma 2, Lemma 3 Telescoping, AM-GM, & Theorem 1 Constants
# =============================================================================

def run_suite_3():
    print("\n=== SUITE 3: Exact Lemma 2, Lemma 3 Telescoping, & Non-Asymptotic Constants ===")

    l2_p1 = 0
    for n in [20, 40, 100]:
        for m in range(1, 9):
            for zeta in partitions_of(m):
                d_full = hook_dim((n - m,) + zeta)
                d_sub = hook_dim((n - 1 - m,) + zeta)
                lhs = Fraction(d_full - d_sub, d_full)
                rhs = Fraction(2 * m, n)
                assert 0 < lhs < rhs
                l2_p1 += 1

    l2_p2 = 0
    for N in [30, 60]:
        for r in [2, 3, 4, 5]:
            for m in range(1, 7):
                if N - r - 2 * m < 0:
                    continue
                for zeta in partitions_of(m):
                    d_bz1 = hook_dim((N - 1 - m,) + zeta)
                    sum_eta = sum(hook_dim((N - r - (m - 1),) + eta) for eta in sub_partitions(zeta))
                    assert Fraction(sum_eta, d_bz1) <= Fraction(2 * m, N - r + 1)
                    l2_p2 += 1

    l3_checks = 0
    for ell in range(1, 26):
        for d in range(ell + 1, 101):
            prod = Fraction(1, 1)
            for m in range(ell):
                prod *= Fraction((d - m) * (d - m) - 1, (d - m) * (d - m))
            expected = Fraction(1, 1) - Fraction(ell, d * (d - ell + 1))
            assert prod == expected
            l3_checks += 1

    for K in range(1, 121):
        rhs = 4 * (K + 1) * (K + 1) * (K + 1)
        for k in range(K):
            assert 27 * (K - k) * (K - k) * (k + 1) <= rhs

    for num in range(1, 11):
        for den in range(num + 1, 15):
            s = Fraction(num, den)
            c_sq = s * (Fraction(1, 1) - s)
            assert s * s + c_sq == s

    const_checks = 0
    for r in [2, 3, 4, 5, 10, 20, 50, 100]:
        N0 = max(216, ceil_8_r_32(r))
        for N in [N0, N0 + 1, 2 * N0, 10 * N0, 100 * N0]:
            K = floor_cbrt_sq(N)
            assert K >= 36
            assert Fraction((K + 1) ** 3, N * N) <= Fraction(37 ** 3, 36 ** 3)
            assert (4 * r) ** 3 <= N * N
            assert 24 * r <= N
            assert 8 * (N - 2 * K - r) >= 5 * N
            assert 2 * (N - 2 * K - r) > N
            assert 2 * (N - 2 * K + 1) > N
            assert 2 * (N - 2 * K - r + 4) > N
            assert Fraction(4 * r * (r - 1) * (r - 1) * K * K, N * N * N) < Fraction(r * r, 1)
            assert Fraction(8 * r * (r - 1) * ((K + 1) ** 3), 27 * N * (N - r + 1)) < Fraction(r * r, 1)
            assert Fraction(4 * r * K * K, N * N) <= Fraction(1, 1)
            assert 4 * r * r + 16 * r * r < 25 * r * r
            const_checks += 1

    print(f"  PASS: {l2_p1} Lemma 2.1 checks, {l2_p2} Lemma 2.2 checks, "
          f"{l3_checks} Lemma 3 telescoping checks, {const_checks} Theorem 1 constant regimes verified.")


if __name__ == "__main__":
    algs = run_suite_1()
    run_suite_2(algs)
    run_suite_3()
    print("\nALL 3 EXACT RATIONAL VERIFICATION SUITES PASSED: PASS")
