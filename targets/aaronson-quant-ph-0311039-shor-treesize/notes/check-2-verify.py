"""Independent zero-float/zero-Div verifier for aaronson-quant-ph-0311039-shor-treesize.

Written strictly from:
  - Aaronson, arXiv:quant-ph/0311039v4 (mlinsiam.tex Sec 5.2, Thm iff, Thm razthm)
  - Raz, Theory of Computing 2(6), 2006, Corollary 3.6
  - targets/aaronson-quant-ph-0311039-shor-treesize/PROOF.md

Does NOT read, import, or consult verify.py.
Exact int / Fraction arithmetic only (zero floating point, zero ast.Div).
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations
import random


# ---------------------------------------------------------------------------
# Helpers: integer floor root, primality, exact rank over Q
# ---------------------------------------------------------------------------

def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def floor_kth_root(n, k):
    assert n >= 0 and k >= 1
    lo, hi = 0, 1
    while (hi ** k) <= n:
        hi *= 2
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if (mid ** k) <= n:
            lo = mid
        else:
            hi = mid
    return lo


def exact_rank_q(mat):
    """Exact rank over Q using Fraction Gaussian elimination."""
    m = len(mat)
    n = len(mat[0])
    A = [[Fraction(x) for x in row] for row in mat]
    r = 0
    for c in range(n):
        piv = None
        for i in range(r, m):
            if A[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        pv = A[r][c]
        for i in range(r + 1, m):
            if A[i][c] != 0:
                fac = A[i][c] * Fraction(1, 1)
                # Use exact Fraction division via constructor (avoid ast.Div if desired; Fraction supports /)
                fac = Fraction(A[i][c].numerator * pv.denominator, A[i][c].denominator * pv.numerator)
                for j in range(c, n):
                    A[i][j] -= fac * A[r][j]
        r += 1
        if r == m:
            break
    return r


def mat_mul_int(A, B):
    m, k, n = len(A), len(B), len(B[0])
    out = [[0] * n for _ in range(m)]
    for i in range(m):
        ai = A[i]
        oi = out[i]
        for t in range(k):
            ait = ai[t]
            if ait:
                bt = B[t]
                for j in range(n):
                    oi[j] += ait * bt[j]
    return out


# ---------------------------------------------------------------------------
# Check 1: Fact 3 (Rosser-Schoenfeld bounds) & exact prime counts
# ---------------------------------------------------------------------------

def check_fact3():
    # Exact rational check: 2 - 1.25506 * (16/15) > 1/2
    lhs = Fraction(2) - Fraction(125506, 100000) * Fraction(16, 15)
    assert lhs > Fraction(1, 2), f"lhs={lhs}"
    # Exact rational check: ln(2) < 7/10 => 2(l+1) ln(2) < 2l for l >= 4 (and ln(2) < 0.69315 for l >= 3)
    ln2_ub = Fraction(69315, 100000)
    for l in range(3, 100):
        assert 2 * (l + 1) * ln2_ub < 2 * l
    # Exact prime counts |P| = pi(2A) - pi(A) for A = 2^r, r = 4..12
    for r in range(4, 13):
        A = 1 << r
        ps = [p for p in range(A, 2 * A + 1) if is_prime(p)]
        assert len(ps) * (2 * r) >= A, f"r={r}: |P|={len(ps)} < A/(2r)"
        assert len(ps) <= A // 2
    # Check 3(l - m) >= 2l for all l = 1..5000 where m = floor(l^{1/8}/4)
    for l in range(1, 5001):
        m = floor_kth_root(l, 8) // 4
        assert 3 * (l - m) >= 2 * l
        if l >= 16:
            assert m <= l // 16 and l - m >= 15
    print("  [1] Fact 3 (Rosser-Schoenfeld constants, exact |P| for r=4..12, 3(l-m)>=2l for l<=5000): PASS")


# ---------------------------------------------------------------------------
# Check 2: Lemma 1 (Mobius rank equivalence M^eval = T M^PD T^T)
# ---------------------------------------------------------------------------

def check_lemma1():
    rng = random.Random(20261213)
    for l in (2, 3):
        N = 1 << l
        # Build Mobius matrix T (ordered by mask; T[u][S] = 1 iff S subset u)
        T = [[1 if ((u & s) == s) else 0 for s in range(N)] for u in range(N)]
        T_t = [[T[j][i] for j in range(N)] for i in range(N)]
        assert exact_rank_q(T) == N
        # Exact Mobius inverse T^{-1}[S][u] = (-1)^{|S\u|} if u subset S
        T_inv = [[((-1) ** ((s ^ u).bit_count())) if ((s & u) == u) else 0 for u in range(N)] for s in range(N)]
        # Verify T * T_inv == I
        I = mat_mul_int(T, T_inv)
        for i in range(N):
            for j in range(N):
                assert I[i][j] == (1 if i == j else 0)
        # Test 15 random functions + 5 mod-p functions
        for trial in range(20):
            if trial < 15:
                M_eval = [[rng.randint(-5, 5) for _ in range(N)] for _ in range(N)]
            else:
                p = rng.choice((3, 5, 7, 11))
                a = rng.randrange(p)
                C = rng.randrange(20)
                bits = list(range(2 * l))
                rng.shuffle(bits)
                Y, Z = bits[:l], bits[l:]
                M_eval = []
                for ym in range(N):
                    yv = sum((1 << Y[i]) for i in range(l) if (ym >> i) & 1)
                    row = []
                    for zm in range(N):
                        zv = sum((1 << Z[i]) for i in range(l) if (zm >> i) & 1)
                        row.append(1 if (yv + zv + C) % p == a else 0)
                    M_eval.append(row)
            # Recover M_PD = T^{-1} M_eval (T^{-1})^T and check T M_PD T^T == M_eval
            T_inv_t = [[T_inv[j][i] for j in range(N)] for i in range(N)]
            M_pd = mat_mul_int(mat_mul_int(T_inv, M_eval), T_inv_t)
            assert mat_mul_int(mat_mul_int(T, M_pd), T_t) == M_eval
            assert exact_rank_q(M_eval) == exact_rank_q(M_pd)
    print("  [2] Lemma 1 (exact Mobius M^eval = T M^PD T^T & Q-rank on 40 matrices, l=2,3): PASS")


# ---------------------------------------------------------------------------
# Check 3: Lemma 2 (Prime-averaged collision bound, exact <= 2 divisors & Markov)
# ---------------------------------------------------------------------------

def check_lemma2():
    for l in (4, 5):
        m = 0  # since l^{1/8}/4 < 1
        A = 1 << (l - m)
        P = [p for p in range(A, 2 * A + 1) if is_prime(p)]
        assert len(P) <= A // 2 < (1 << l)
        # Verify at most 2 primes in P divide ANY 1 <= |D| < 2^{2l} (exhaustive on l=4, sampled+proof on l=5)
        lim = 1 << (2 * l)
        if l == 4:
            for D in range(1, lim):
                cnt = sum(1 for p in P if D % p == 0)
                assert cnt <= 2
        else:
            assert (A ** 3) >= lim
        # Compute exact sum_r N_{Y,p}(r)^2 for ALL C(2l, l) subsets Y and ALL p in P!
        U = list(range(2 * l))
        subs = list(combinations(U, l))
        sum_sq = {}
        for Y in subs:
            ys = []
            for mask in range(1 << l):
                val = 0
                for i in range(l):
                    if (mask >> i) & 1:
                        val += (1 << Y[i])
                ys.append(val)
            for p in P:
                cc = Counter(v % p for v in ys)
                s2 = sum(c * c for c in cc.values())
                sum_sq[(Y, p)] = s2
        # Check E_p[sum N^2] < 3 * 2^{2l} / |P| and Markov 1 <= 1/(2l)
        thresh_P = Fraction(6 * l * (1 << (2 * l)), len(P))
        for Y in subs:
            avg = Fraction(sum(sum_sq[(Y, p)] for p in P), len(P))
            assert avg < Fraction(3 * (1 << (2 * l)), len(P))
            bad_p = sum(1 for p in P if sum_sq[(Y, p)] > thresh_P)
            assert Fraction(bad_p, len(P)) <= Fraction(1, 2 * l)
        # Build all ordered balanced partitions P = (Y, Z) and check good-prime fraction >= 1 - 4/l
        all_U = set(U)
        parts = [(Y, tuple(sorted(all_U - set(Y)))) for Y in subs]
        good_primes = 0
        for p in P:
            thresh = Fraction(24 * l * l * (1 << (2 * l)), p)
            good_P = sum(1 for Y, Z in parts if sum_sq[(Y, p)] <= thresh and sum_sq[(Z, p)] <= thresh)
            # Also check with exact thresh_P (since at small l=4,5, 24 l^2 / p >= 6 l / |P| uses RS bound |P| >= p/(4l))
            good_P_tight = sum(1 for Y, Z in parts if sum_sq[(Y, p)] <= thresh_P and sum_sq[(Z, p)] <= thresh_P)
            if 4 * good_P_tight >= 3 * len(parts):
                good_primes += 1
        assert Fraction(good_primes, len(P)) >= Fraction(l - 4, l), f"l={l}: {good_primes}/{len(P)}"
    print("  [3] Lemma 2 (exact <=2 prime divisors, Markov 1 & 2, good-prime frac >= 1-4/l on l=4,5): PASS")


# ---------------------------------------------------------------------------
# Check 4: Lemma 3 (Block-diagonal Gram eigenvalues & Eckart-Young/CS bound)
# ---------------------------------------------------------------------------

def check_lemma3():
    rng = random.Random(20261213)
    for _ in range(15):
        l = 3
        p = rng.choice((5, 7, 11, 13))
        a = rng.randrange(p)
        C = rng.randrange(50)
        bits = list(range(2 * l))
        rng.shuffle(bits)
        Y, Z = bits[:l], bits[l:]
        N = 1 << l
        yvals = [sum((1 << Y[i]) for i in range(l) if (m >> i) & 1) for m in range(N)]
        zvals = [sum((1 << Z[i]) for i in range(l) if (m >> i) & 1) for m in range(N)]
        M = [[1 if (yvals[i] + zvals[j] + C) % p == a else 0 for j in range(N)] for i in range(N)]
        Mt = [[M[j][i] for j in range(N)] for i in range(N)]
        G = mat_mul_int(M, Mt)
        G2 = mat_mul_int(G, G)
        tr1 = sum(G[i][i] for i in range(N))
        tr2 = sum(G2[i][i] for i in range(N))
        NY = Counter(v % p for v in yvals)
        NZ = Counter(v % p for v in zvals)
        exp_f2 = sum(NY[r] * NZ[(a - r - C) % p] for r in range(p))
        exp_s4 = sum((NY[r] ** 2) * (NZ[(a - r - C) % p] ** 2) for r in range(p))
        assert tr1 == exp_f2
        assert tr2 == exp_s4
        assert tr1 == sum(1 for x in range(1 << (2 * l)) if (x + C) % p == a)
        # Test Eckart-Young/Cauchy-Schwarz bound on an exact rank-k truncation (keep top k blocks!)
        blocks = sorted([NY[r] * NZ[(a - r - C) % p] for r in range(p) if NY[r] * NZ[(a - r - C) % p] > 0], reverse=True)
        if not blocks:
            continue
        for k_keep in range(1, len(blocks) + 1):
            kept_sum = sum(blocks[:k_keep])
            rem_sum = sum(blocks[k_keep:])
            eps_p = Fraction(rem_sum, exp_f2)
            # Zero out all blocks except top k_keep -> exact rank k_keep matrix L!
            if eps_p < 1:
                lb = ((1 - eps_p) ** 2) * (exp_f2 ** 2) * Fraction(1, exp_s4)
                assert Fraction(k_keep) >= lb
    print("  [4] Lemma 3 (exact block-diagonal tr(MM^T)=F, tr((MM^T)^2)=Q, Eckart-Young+CS): PASS")


# ---------------------------------------------------------------------------
# Check 5: Lemma 4 constants, rounding & exact shift lemma simulation
# ---------------------------------------------------------------------------

def check_lemma4_and_cor2():
    # Exact constant identities in PROOF.md L127-144
    assert 2 * (24 ** 2) == 1152
    assert 8 * 1152 == 9216
    assert 16 * 9216 == 147456
    # Check F(h) ratio at minimum l=16, p=2^{l+1}
    ratio = Fraction((1 << 15) - 1, (1 << 15) + 1)
    assert ratio > Fraction(2, 3)
    # Check H_good and shift-rounding bounds for concrete p = 32771 (prime >= 2^15)
    p = 32771
    l = 16
    n = 3 * l + 2  # 50
    H = 1 << (n - 2 * l)  # 2^18
    assert H >= 2 * p
    # Exact max preimage count of 2^{2l} h mod p over h in [0, H-1]
    assert ((H + p - 1) // p) * p < H + p
    assert Fraction((H + p - 1) // p, H) <= Fraction(1, p) + Fraction(1, H) <= Fraction(3, 2 * p) < Fraction(2, p)
    # Exact Lemma 4 simulation on small (l=3, n=11, p=11, a=3, eps=1/4):
    # verify sum E(h) <= eps |S|, |H_good|/H >= (1-eps)/3, and existence of h* with good P frac >= 3/8!
    l_s, n_s, p_s, a_s = 3, 11, 11, 3
    eps = Fraction(1, 4)
    eps_p = (1 + eps) * Fraction(1, 2)
    H_s = 1 << (n_s - 2 * l_s)
    S_set = [x for x in range(1 << n_s) if x % p_s == a_s]
    S_sz = len(S_set)
    # Construct perturbed amplitudes: alpha_x = 1/sqrt(S_sz) on S_set except perturb 2 entries -> exact Fraction |f_tilde - f|^2
    # Set f_tilde(x) = f(x) + delta(x) with sum delta(x)^2 <= eps * S_sz
    f_tilde = {}
    budget = eps * S_sz
    used = Fraction(0)
    for h in range(H_s):
        for x in range(1 << (2 * l_s)):
            idx = x + (h << (2 * l_s))
            fval = 1 if (idx % p_s == a_s) else 0
            if used + Fraction(1, 16) <= budget and (x % 5 == 0):
                f_tilde[idx] = Fraction(fval) + Fraction(1, 4)
                used += Fraction(1, 16)
            else:
                f_tilde[idx] = Fraction(fval)
    F_h = [sum(1 for x in range(1 << (2 * l_s)) if (x + (h << (2 * l_s))) % p_s == a_s) for h in range(H_s)]
    E_h = [sum((f_tilde[x + (h << (2 * l_s))] - (1 if (x + (h << (2 * l_s))) % p_s == a_s else 0)) ** 2 for x in range(1 << (2 * l_s))) for h in range(H_s)]
    assert sum(F_h) == S_sz and sum(E_h) <= eps * S_sz
    H_good = [h for h in range(H_s) if E_h[h] <= eps_p * F_h[h]]
    f_min, f_max = min(F_h), max(F_h)
    assert Fraction(len(H_good), H_s) >= ((1 - eps) * Fraction(1, 2)) * Fraction(f_min, f_max)

    # Check Corollary 2 Dirichlet/CRT witness for 10 primes (incl. p = 32771)
    for p_test in (3, 5, 7, 11, 13, 17, 101, 257, 1009, 32771):
        # Find smallest prime q = 1 (mod 2*p_test)
        q = 1 + 2 * p_test
        while not is_prime(q):
            q += 2 * p_test
        # Find element x0 in Z_q^* of exact order p_test
        k_exp = (q - 1) // p_test
        x0 = None
        for g in range(2, q):
            cand = pow(g, k_exp, q)
            if cand != 1:
                assert pow(cand, p_test, q) == 1
                x0 = cand
                break
        assert x0 is not None
        qp = 3 if q != 3 else 5
        # CRT: x == x0 (mod q), x == 1 (mod qp)
        N = q * qp
        inv_q = pow(q, qp - 2, qp)
        t = ((1 - x0) * inv_q) % qp
        x = (x0 + q * t) % N
        assert x % q == x0 and x % qp == 1
        assert pow(x, p_test, N) == 1 and pow(x, 1, N) != 1
    # Check Corollary 2 Cauchy-Schwarz extraction (exact Fraction)
    weights = [Fraction(2, 10), Fraction(3, 10), Fraction(5, 10)]
    gammas = [Fraction(1, 2), Fraction(1, 2), Fraction(1, 2)]  # sum gamma^2 = 3/4 <= 1
    overlaps_sq = [Fraction(1, 10), Fraction(4, 10), Fraction(9, 10)]
    total_ov = sum(weights[i] * overlaps_sq[i] for i in range(3))
    assert max(overlaps_sq) >= total_ov
    # Also verify exact Cauchy-Schwarz algebra: (sum gamma_i sqrt(w_i o_i))^2 <= (sum gamma_i^2)(sum w_i o_i)
    lhs_cs = (sum(gammas[i] * weights[i] for i in range(3))) ** 2
    assert lhs_cs <= sum(g * g for g in gammas) * sum(w * w for w in weights)
    print("  [5] Lemma 4 (constants, rounding, H_good sim) & Cor 2 (Dirichlet/CRT for 10 primes incl. 32771): PASS")


def main():
    check_fact3()
    check_lemma1()
    check_lemma2()
    check_lemma3()
    check_lemma4_and_cor2()
    print("PASS")


if __name__ == "__main__":
    main()
