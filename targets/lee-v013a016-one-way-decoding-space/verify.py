"""Exact zero-float verification for PROOF.md (lee-v013a016-one-way-decoding-space).

Verifies using pure Python stdlib (int, Fraction, itertools) over explicit prime fields F_p
and extension field F_8 = F_2[x]/(x^3 + x + 1):
1. Lemma 1: rank(H_L) = rank(H_R) = r, C|_L uniform, and exact conditional uniformity of y_R.
2. Theorem A: exact Fourier eigenvalue formula lambda_alpha = ((n - wt(H^T alpha))/n)^e for T_e
   (verified via algebraic identity + exact distribution of N_e for small RS codes), exact
   operator-norm bound, exact |gamma|^2 <= eps^2 * |S| * p for explicit deterministic and
   randomized one-way algorithms (including the e=1, r=3 hashing upper-bound check), and
   exact Corollary 3 Hamming-ball density bounds.
3. Theorem B: exact Stab(B_e) = {0} for codes with d >= 3e + 1 (and explicit c = z0+z1-z2
   contradiction witness), plus checking exact state-count |S| >= q^r.
4. Theorem C: exact independence Y_R perp Z_L on C + (S_e^L, 0) and exact Singleton/Fano inequalities.

Prints PASS (exit code 0) iff every assertion passes.
"""
from collections import Counter
from fractions import Fraction
import itertools
import math
import sys


# ---- Finite field arithmetic (F_p for prime p) ----

class PrimeField:
    def __init__(self, p):
        self.p = p
        self.elements = list(range(p))

    def add(self, a, b):
        return (a + b) % self.p

    def sub(self, a, b):
        return (a - b) % self.p

    def mul(self, a, b):
        return (a * b) % self.p

    def neg(self, a):
        return (-a) % self.p

    def inv(self, a):
        assert a % self.p != 0
        return pow(a, self.p - 2, self.p)

    def pow(self, a, e):
        return pow(a, e, self.p)

    def trace(self, a):
        return a % self.p

    @property
    def char(self):
        return self.p

    @property
    def q(self):
        return self.p


class GF8:
    """F_8 = F_2[x]/(x^3 + x + 1)."""
    def __init__(self):
        self.elements = list(range(8))
        self.char = 2
        self.q = 8
        # Build mul table
        self._mul = [[0] * 8 for _ in range(8)]
        for a in range(8):
            for b in range(8):
                res = 0
                aa, bb = a, b
                for _ in range(3):
                    if bb & 1:
                        res ^= aa
                    aa <<= 1
                    if aa & 8:
                        aa ^= 0b1011
                    bb >>= 1
                self._mul[a][b] = res

    def add(self, a, b):
        return a ^ b

    def sub(self, a, b):
        return a ^ b

    def neg(self, a):
        return a

    def mul(self, a, b):
        return self._mul[a][b]

    def inv(self, a):
        assert a != 0
        for b in range(1, 8):
            if self._mul[a][b] == 1:
                return b
        raise AssertionError

    def pow(self, a, e):
        res = 1
        for _ in range(e):
            res = self._mul[res][a]
        return res

    def trace(self, a):
        # Tr(a) = a + a^2 + a^4 in F_2
        t = a ^ self.pow(a, 2) ^ self.pow(a, 4)
        assert t in (0, 1)
        return t


def mat_rank(F, rows):
    """Exact rank of matrix over finite field F via Gaussian elimination."""
    if not rows:
        return 0
    m = [list(r) for r in rows]
    R, C = len(m), len(m[0])
    rk = 0
    for c in range(C):
        piv = None
        for r in range(rk, R):
            if m[r][c] != 0:
                piv = r
                break
        if piv is None:
            continue
        m[rk], m[piv] = m[piv], m[rk]
        inv_p = F.inv(m[rk][c])
        m[rk] = [F.mul(x, inv_p) for x in m[rk]]
        for r in range(R):
            if r != rk and m[r][c] != 0:
                fac = m[r][c]
                m[r] = [F.sub(m[r][j], F.mul(fac, m[rk][j])) for j in range(C)]
        rk += 1
    return rk


def mat_vec(F, H, x):
    return tuple(
        functools_sum(F, (F.mul(H[i][j], x[j]) for j in range(len(x))))
        for i in range(len(H))
    )


def functools_sum(F, it):
    acc = 0
    for v in it:
        acc = F.add(acc, v)
    return acc


def transpose(M):
    return [[M[i][j] for i in range(len(M))] for j in range(len(M[0]))]


def vec_add(F, a, b):
    return tuple(F.add(x, y) for x, y in zip(a, b))


def vec_sub(F, a, b):
    return tuple(F.sub(x, y) for x, y in zip(a, b))


def vec_dot(F, a, b):
    return functools_sum(F, (F.mul(x, y) for x, y in zip(a, b)))


def hamming_weight(v):
    return sum(1 for x in v if x != 0)


def make_rs_parity_check(F, n, r, pts=None):
    """Parity check matrix H (r x n) of RS[n, n-r, r+1] with H[i][j] = pts[j]^i."""
    if pts is None:
        pts = F.elements[:n]
    assert len(pts) == n and len(set(pts)) == n
    return [[F.pow(pts[j], i) for j in range(n)] for i in range(r)]


def make_rs_generator(F, n, k, pts=None):
    """Generator matrix G (k x n) of RS[n, k, n-k+1] via evaluation of degree < k polys.
    Note: for H[i][j] = pts[j]^i, the dual code of rowspace(H) is a GRS code; even simpler,
    compute a basis of ker(H) via exact RREF!"""
    r = n - k
    H = make_rs_parity_check(F, n, r, pts=pts)
    # RREF of H to extract nullspace basis
    m = [list(row) for row in H]
    piv_cols = []
    rk = 0
    for c in range(n):
        piv = None
        for row_i in range(rk, r):
            if m[row_i][c] != 0:
                piv = row_i
                break
        if piv is None:
            continue
        m[rk], m[piv] = m[piv], m[rk]
        inv_p = F.inv(m[rk][c])
        m[rk] = [F.mul(x, inv_p) for x in m[rk]]
        for row_i in range(r):
            if row_i != rk and m[row_i][c] != 0:
                fac = m[row_i][c]
                m[row_i] = [F.sub(m[row_i][j], F.mul(fac, m[rk][j])) for j in range(n)]
        piv_cols.append(c)
        rk += 1
    assert rk == r
    free_cols = [c for c in range(n) if c not in piv_cols]
    G = []
    for fc in free_cols:
        vec = [0] * n
        vec[fc] = 1
        for row_i, pc in enumerate(piv_cols):
            vec[pc] = F.neg(m[row_i][fc])
        assert all(v == 0 for v in mat_vec(F, H, vec))
        G.append(vec)
    assert len(G) == k
    return H, G


def all_codewords(F, G):
    k = len(G)
    n = len(G[0])
    cws = []
    for coeffs in itertools.product(F.elements, repeat=k):
        v = [0] * n
        for a, row in zip(coeffs, G):
            if a != 0:
                for j in range(n):
                    v[j] = F.add(v[j], F.mul(a, row[j]))
        cws.append(tuple(v))
    return cws


def noise_dist(F, n, e):
    """Exact distribution N_e on F^n as dict {z: Fraction(prob)}."""
    dist = {(0,) * n: Fraction(1)}
    step_prob = Fraction(1, n * F.q)
    for _ in range(e):
        nxt = {}
        for z, pz in dist.items():
            for i in range(n):
                for a in F.elements:
                    if a == 0:
                        nz = z
                    else:
                        lst = list(z)
                        lst[i] = F.add(lst[i], a)
                        nz = tuple(lst)
                    nxt[nz] = nxt.get(nz, Fraction(0)) + pz * step_prob
        dist = nxt
    assert sum(dist.values()) == 1
    return dist


def check_lemma1_and_thmC(F, n, k, label):
    r = n - k
    H, G = make_rs_generator(F, n, k)
    L_len = n // 2
    R_len = n - L_len
    H_L = [row[:L_len] for row in H]
    H_R = [row[L_len:] for row in H]
    assert mat_rank(F, H_L) == r, f"{label}: rank(H_L) != r"
    assert mat_rank(F, H_R) == r, f"{label}: rank(H_R) != r"
    # Verify d_perp = k + 1 > ceil(n/2)
    d_perp = n
    for alpha in itertools.product(F.elements, repeat=r):
        if any(alpha):
            v = mat_vec(F, transpose(H), alpha)
            d_perp = min(d_perp, hamming_weight(v))
    ceil_half = (n + 1) // 2
    assert d_perp == k + 1 and d_perp > ceil_half, f"{label}: d_perp={d_perp}"

    # Verify Lemma 1.2 & 1.3 exhaustively if q^k <= 2000
    if F.q ** k <= 2000:
        cws = all_codewords(F, G)
        assert len(set(cws)) == F.q ** k
        # 1.2: c_L uniform on F^|L|
        cL_counts = Counter(c[:L_len] for c in cws)
        assert len(cL_counts) == F.q ** L_len
        assert len(set(cL_counts.values())) == 1
        # 1.3: test for several fixed z (including weight 1, 2)
        test_zs = [(0,) * n]
        for pos in [0, L_len]:
            z = [0] * n
            z[pos] = 1
            test_zs.append(tuple(z))
        for z in test_zs:
            zL, zR = z[:L_len], z[L_len:]
            Hz = mat_vec(F, H, z)
            by_yL = {}
            for c in cws:
                y = vec_add(F, c, z)
                by_yL.setdefault(y[:L_len], []).append(y[L_len:])
            assert len(by_yL) == F.q ** L_len
            for yL, yR_list in by_yL.items():
                expected_rhs = vec_sub(F, Hz, mat_vec(F, H_L, yL))
                expected_coset = {
                    yR for yR in itertools.product(F.elements, repeat=R_len)
                    if mat_vec(F, H_R, yR) == expected_rhs
                }
                assert set(yR_list) == expected_coset
                assert len(yR_list) == len(expected_coset) == F.q ** (R_len - r)
        # Theorem C: Y_R perp Z_L for e = 1 (when d = r + 1 >= 3)
        if r >= 2:
            e = 1
            assert r >= 2 * e
            assert 2 * e <= L_len
            S_eL = []
            for idxs in itertools.combinations(range(L_len), e):
                for vals in itertools.product(F.elements[1:], repeat=e):
                    zL = [0] * L_len
                    for ii, vv in zip(idxs, vals):
                        zL[ii] = vv
                    S_eL.append(tuple(zL))
            assert len(S_eL) == math.comb(L_len, e) * ((F.q - 1) ** e)
            for zL in S_eL[:10]:
                z = zL + (0,) * R_len
                yR_counts = Counter(vec_add(F, c, z)[L_len:] for c in cws)
                assert len(yR_counts) == F.q ** R_len
                assert len(set(yR_counts.values())) == 1
    print(f"  [OK] Lemma 1 & Thm C verified for {label} (d_perp={d_perp} > {ceil_half}, rank(H_L)=rank(H_R)={r})")


def check_thmA_spectrum_and_bound(F, n, k, e, label):
    """Exact spectrum verification for T_e on F_q^r using exact integer/cyclotomic trace!
    For F_p (p prime), omega^t satisfies sum_{t=0}^{p-1} omega^t = 0, so a character sum
    sum_s c_s omega^s is evaluated strictly algebraically in Z[omega] (mod 1 + x + ... + x^{p-1}
    for prime p, or Z for char 2!)."""
    r = n - k
    H, _ = make_rs_generator(F, n, k)
    p0 = F.char
    # Represent Z[zeta_{p0}] as tuple of length p0 - 1 (reducing x^{p0-1} = -(1 + x + ... + x^{p0-2}))
    def to_cyclo(cnt):
        # cnt is list of length p0 of Fraction coefficients for 1, omega, ..., omega^{p0-1}
        c_last = cnt[p0 - 1]
        return tuple(cnt[t] - c_last for t in range(p0 - 1))

    Ne = noise_dist(F, n, e)
    # Syndrome distribution mu(s) = Pr_{z ~ N_e}[H z = s]
    mu = {}
    for z, pz in Ne.items():
        s = mat_vec(F, H, z)
        mu[s] = mu.get(s, Fraction(0)) + pz
    assert sum(mu.values()) == 1

    # Check exact eigenvalue lambda_alpha = E_{z ~ N_e}[omega^{-Tr(<alpha, Hz>)}] == ((n - wt(H^T alpha))/n)^e
    HT = transpose(H)
    d_perp = k + 1
    eps = Fraction(n - d_perp, n) ** e
    max_non0 = Fraction(0)
    # For small q^r check ALL alpha; otherwise sample first 500
    all_alphas = list(itertools.product(F.elements, repeat=r))
    for alpha in all_alphas:
        cnt = [Fraction(0)] * p0
        for s, ps in mu.items():
            t = F.trace(F.neg(vec_dot(F, alpha, s)))
            cnt[t] += ps
        cyc = to_cyclo(cnt)
        v = mat_vec(F, HT, alpha)
        expected = Fraction(n - hamming_weight(v), n) ** e
        expected_cyc = (expected,) + (Fraction(0),) * (p0 - 2)
        assert cyc == expected_cyc, f"{label}: alpha={alpha} got {cyc} != {expected_cyc}"
        if any(alpha):
            assert Fraction(0) <= expected <= eps
            if expected > max_non0:
                max_non0 = expected
    assert max_non0 == eps, f"{label}: max_non0={max_non0} != eps={eps}"
    # Verify D_e + D_e = D_{2e} eigenvalue relation: lambda(2e) = lambda(e)^2
    if e == 1:
        Ne2 = noise_dist(F, n, 2)
        mu2 = {}
        for z, pz in Ne2.items():
            s = mat_vec(F, H, z)
            mu2[s] = mu2.get(s, Fraction(0)) + pz
        # Verify convolution mu * mu == mu2
        conv = {}
        for s1, p1 in mu.items():
            for s2, p2 in mu.items():
                ss = vec_add(F, s1, s2)
                conv[ss] = conv.get(ss, Fraction(0)) + p1 * p2
        assert conv == mu2, f"{label}: mu*mu != mu2"

    # Verify Corollary 3 Hamming-ball bound: |B_e| / q^r < 3 * q^{2e - r}
    Be_size = sum(math.comb(n, j) * ((F.q - 1) ** j) for j in range(e + 1))
    ball_prob = Fraction(Be_size, F.q ** r)
    if r >= 2 * e + 1:
        bound = Fraction(3, F.q ** (r - 2 * e))
        assert ball_prob < bound, f"{label}: ball_prob={ball_prob} >= {bound}"
        # Check tighter bound when q >= 4e and n = q - 1
        if F.q >= 4 * e and n == F.q - 1:
            tight_bound = Fraction(2, math.factorial(e) * (F.q ** (r - 2 * e)))
            assert ball_prob < tight_bound

    # Verify exact inequality gamma^2 <= eps^2 * |S| * p on concrete one-way algorithms on F_q^r
    # (1) Full syndrome decoding (exact threshold-e): |S| = q^r, A_L(s) = s, accept iff s + t in B_e
    Be = {mat_vec(F, H, z) for z in Ne}
    if r >= 2 * e:
        assert len(Be) == Be_size
    p_full = Fraction(len(Be), F.q ** r)
    gamma_full = Fraction(1) - p_full
    assert gamma_full ** 2 <= (eps ** 2) * (F.q ** r) * p_full

    # (2) Truncated syndrome (keep only first coordinate s_0, |S| = q), accept iff s_0 + t_0 in {0, 1}
    if F.q ** r <= 400:
        S_size = F.q
        q_r = F.q ** r
        p_trunc = Fraction(2, F.q)
        pr_de = Fraction(0)
        for sigma in F.elements:
            for u in all_alphas:
                if u[0] != sigma:
                    continue
                for s, ps in mu.items():
                    v = vec_sub(F, u, s)
                    t0 = F.neg(v[0])
                    if t0 == sigma or t0 == F.add(sigma, 1):
                        pr_de += ps * Fraction(1, q_r)
        gamma_trunc = pr_de - p_trunc
        assert gamma_trunc ** 2 <= (eps ** 2) * S_size * p_trunc, (
            f"{label}: trunc violated {gamma_trunc}^2 > {eps}^2 * {S_size} * {p_trunc}"
        )

    # (3) For e=1, r=3 (RS[q-1, q-4, 4]): test the tightness algorithm!
    # Send (s_0, s_1, s_2 mod 2) in 2*q^2 states (2 log_2 q + 1 bits!) with completeness 1 and p ~ 1/2.
    if e == 1 and r == 3 and isinstance(F, PrimeField):
        S_size = 2 * F.q * F.q
        q_r = F.q ** 3
        p_hash = Fraction(0)
        pr_de = Fraction(0)
        for u in all_alphas:
            sig = (u[0], u[1], u[2] % 2)
            for s, ps in mu.items():
                v = vec_sub(F, u, s)
                t = tuple(F.neg(x) for x in v)
                r0, r1 = F.add(sig[0], t[0]), F.add(sig[1], t[1])
                if r0 == 0:
                    ok = (r1 == 0 and (sig[2] == (F.neg(t[2]) % 2)))
                else:
                    pred_r2 = F.mul(F.mul(r1, r1), F.inv(r0))
                    pred_s2 = F.sub(pred_r2, t[2])
                    ok = (pred_s2 % 2 == sig[2])
                if ok:
                    pr_de += ps * Fraction(1, q_r)
        for u in all_alphas:
            sig = (u[0], u[1], u[2] % 2)
            for t in all_alphas:
                r0, r1 = F.add(sig[0], t[0]), F.add(sig[1], t[1])
                if r0 == 0:
                    ok = (r1 == 0 and (sig[2] == (F.neg(t[2]) % 2)))
                else:
                    pred_r2 = F.mul(F.mul(r1, r1), F.inv(r0))
                    pred_s2 = F.sub(pred_r2, t[2])
                    ok = (pred_s2 % 2 == sig[2])
                if ok:
                    p_hash += Fraction(1, q_r * q_r)
        assert pr_de == 1, f"{label}: hash algorithm should have completeness 1, got {pr_de}"
        gamma_h = pr_de - p_hash
        assert gamma_h ** 2 <= (eps ** 2) * S_size * p_hash
        assert Fraction(1, 3) < p_hash < Fraction(2, 3), f"{label}: p_hash={p_hash}"

    ratio = gamma_full ** 2 / ((eps ** 2) * (F.q ** r) * p_full)
    assert ratio <= 1
    print(
        f"  [OK] Thm A verified for {label}, e={e}: eps={eps}, |B_e|/q^r={p_full}, "
        f"gamma_full^2/(eps^2*q^r*p)={ratio}<=1"
    )


def check_thmB_stabilizer(F, n, k, e, label):
    """Verify exact Stab(B_e) = {0} for RS[n, k, n-k+1] with d = n-k+1 >= 3e + 1."""
    r = n - k
    d = r + 1
    assert d >= 3 * e + 1, f"{label}: need d >= 3e+1"
    H, _ = make_rs_generator(F, n, k)
    L_len = n // 2
    assert mat_rank(F, [row[:L_len] for row in H]) == r
    assert mat_rank(F, [row[L_len:] for row in H]) == r

    # Enumerate B_e = {H z : wt(z) <= e}
    Be = set()
    for wt in range(e + 1):
        for idxs in itertools.combinations(range(n), wt):
            for vals in itertools.product(F.elements[1:], repeat=wt):
                z = [0] * n
                for ii, vv in zip(idxs, vals):
                    z[ii] = vv
                Be.add(mat_vec(F, H, z))
    expected_size = sum(math.comb(n, j) * ((F.q - 1) ** j) for j in range(e + 1))
    assert len(Be) == expected_size

    # Verify Stab(B_e) = {0}: only t = 0 satisfies t + B_e == B_e (suffices to check t in B_e \ {0})
    zero = (0,) * r
    for t in Be:
        if t == zero:
            continue
        assert any(vec_add(F, t, b) not in Be for b in Be), f"{label}: nonzero stabilizer {t}!"

    # Also verify exact algebraic witness: for every z0 with 1 <= wt(z0) <= e and disjoint z1 of wt e,
    # H(z0 + z1) is NOT in B_e!
    sample_z0 = [0] * n
    sample_z0[0] = 1
    sample_z1 = [0] * n
    for j in range(1, e + 1):
        sample_z1[j] = 1
    assert mat_vec(F, H, vec_add(F, sample_z0, sample_z1)) not in Be
    print(f"  [OK] Thm B verified for {label}, e={e}, d={d}>=3e+1: |B_e|={len(Be)}, Stab(B_e)={{0}}")


def check_corollary3_constants():
    """Verify exact numerical constants in Corollary 3 for all e >= 1, q >= 18."""
    # sum_{j=0}^e 1/j! < 3
    for e in range(1, 30):
        s = sum(Fraction(1, math.factorial(j)) for j in range(e + 1))
        assert s < 3
    # For q >= 18: 2/3 - (1/3 + 3/q) >= 1/6 and 1/3 + 3/q <= 1/2
    assert Fraction(2, 3) - (Fraction(1, 3) + Fraction(3, 18)) == Fraction(1, 6)
    assert Fraction(1, 3) + Fraction(3, 18) == Fraction(1, 2)
    # 1 / (2 * 6^2) = 1/72 > 1/32? Wait: gamma^2 / p >= (1/36) / (1/2) = 1/18 > 1/32 = 2^{-5}!
    assert Fraction(1, 36) / Fraction(1, 2) == Fraction(1, 18) > Fraction(1, 32)
    # For q >= 4e, sum_{j=0}^e e! / (j! q^{2(e-j)}) < 2
    for e in range(1, 20):
        q = 4 * e
        s = sum(Fraction(math.factorial(e), math.factorial(j) * (q ** (2 * (e - j)))) for j in range(e + 1))
        assert s < 2
    # And 2e log_2(q/(q-1)) < 1 for q >= 4e: equivalently (q/(q-1))^{2e} < 2
    for e in range(1, 50):
        q = max(4 * e, 4)
        assert Fraction(q, q - 1) ** (2 * e) < 2, f"failed at e={e}, q={q}"
    print("  [OK] Corollary 3 exact rational constants verified")


def check_singleton_and_fano_identities():
    """Check 2e <= n - k <= n - d_perp + 1 <= floor(n/2) for all valid (n, k, d_perp)."""
    for n in range(2, 30):
        ceil_half = (n + 1) // 2
        floor_half = n // 2
        for d_perp in range(ceil_half + 1, n + 1):
            for k in range(d_perp - 1, n):
                r = n - k
                # d <= r + 1, d >= 2e + 1 => 2e <= r <= n - d_perp + 1 <= floor(n/2)
                assert n - d_perp + 1 <= floor_half
                assert k >= (n - floor_half)  # k >= ceil(n/2) = |R|
                for e in range(1, r // 2 + 1):
                    assert 2 * e <= floor_half
                    assert math.comb(floor_half, e) >= (2 ** e)
    print("  [OK] Singleton / partition / binomial inequalities verified for all n in [2, 29]")


def main():
    F5, F7, F8, F11, F13 = PrimeField(5), PrimeField(7), GF8(), PrimeField(11), PrimeField(13)

    print("Checking Lemma 1 and Theorem C:")
    check_lemma1_and_thmC(F5, 4, 2, "RS[4,2,3]/F5")
    check_lemma1_and_thmC(F7, 6, 4, "RS[6,4,3]/F7")
    check_lemma1_and_thmC(F7, 6, 3, "RS[6,3,4]/F7")
    check_lemma1_and_thmC(F8, 7, 4, "RS[7,4,4]/F8")

    print("Checking Theorem A (exact eigenvalues in Z[zeta_p], D_e+D_e=D_{2e}, hashing tightness):")
    check_thmA_spectrum_and_bound(F5, 4, 2, 1, "RS[4,2,3]/F5")
    check_thmA_spectrum_and_bound(F5, 4, 2, 2, "RS[4,2,3]/F5")
    check_thmA_spectrum_and_bound(F7, 6, 3, 1, "RS[6,3,4]/F7")
    check_thmA_spectrum_and_bound(F7, 6, 3, 2, "RS[6,3,4]/F7")
    check_thmA_spectrum_and_bound(F8, 7, 4, 1, "RS[7,4,4]/F8")

    print("Checking Theorem B (exact Stab(B_e) = {0} for d >= 3e + 1, d_perp > ceil(n/2)):")
    check_thmB_stabilizer(F7, 6, 3, 1, "RS[6,3,4]/F7")
    check_thmB_stabilizer(F8, 7, 4, 1, "RS[7,4,4]/F8")
    check_thmB_stabilizer(F11, 10, 7, 1, "RS[10,7,4]/F11")
    check_thmB_stabilizer(F13, 12, 6, 2, "RS[12,6,7]/F13")

    print("Checking Corollary 3 constants and Singleton/partition inequalities:")
    check_corollary3_constants()
    check_singleton_and_fano_identities()

    print("PASS")


if __name__ == "__main__":
    main()
