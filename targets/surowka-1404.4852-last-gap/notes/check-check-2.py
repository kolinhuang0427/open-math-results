"""Independent blind zero-float exact verifier for targets/surowka-1404.4852-last-gap/.

Written BLIND to the finder's verify.py, strictly from primary source (arXiv:1404.4852v2
SuRe2014rev.tex) and PROOF.md. Uses only pure integer / fractions.Fraction arithmetic.
Zero floats anywhere.
"""

from fractions import Fraction
import itertools
import math
import random
import re
import sys

failures = []


def check(cond, msg):
    if not cond:
        failures.append(msg)
        print(f"FAIL: {msg}")


# ---------------------------------------------------------------------------
# Basic exact number theory & formula implementation
# ---------------------------------------------------------------------------

def factorize(m):
    res = []
    d = 2
    x = m
    while d * d <= x:
        if x % d == 0:
            q = 0
            while x % d == 0:
                x //= d
                q += 1
            res.append((d, q))
        d += 1 if d == 2 else 2
    if x > 1:
        res.append((x, 1))
    return res


def s_p(k, p):
    tot = 0
    while k > 0:
        tot += k % p
        k //= p
    return tot


def v_p_fact(k, p):
    # Legendre's formula
    return (k - s_p(k, p)) // (p - 1)


def v_p_int(x, p):
    assert x != 0
    x = abs(x)
    e = 0
    while x % p == 0:
        x //= p
        e += 1
    return e


def alpha_p(p, M, D):
    assert M >= 1 and 0 <= D <= M * (p - 1)
    if D == M * (p - 1):
        return 1
    s = D // (p - 1)
    r = D % (p - 1)
    assert 0 <= s <= M - 1 and 0 <= r <= p - 2
    return (p - r) * (p ** (M - s - 1))


def D_star_exact(p, q, n, d):
    """Exact max of sum s_p(k_i) over k_i >= 0, sum k_i <= d, sum v_p(k_i!) <= q - 1."""
    cap = min(d, p ** q - 1)
    best = [0, None]

    def dfs(i, rem_d, rem_v, cur_s, cur_k):
        if i == n:
            if cur_s > best[0]:
                best[0] = cur_s
                best[1] = tuple(cur_k)
            return
        # Upper bound pruning: each remaining coordinate adds at most (p-1)*q
        if cur_s + (n - i) * q * (p - 1) <= best[0]:
            return
        hi = min(rem_d, cap)
        # Iterate descending for faster pruning
        for ki in range(hi, -1, -1):
            vi = v_p_fact(ki, p)
            if vi <= rem_v:
                cur_k.append(ki)
                dfs(i + 1, rem_d - ki, rem_v - vi, cur_s + s_p(ki, p), cur_k)
                cur_k.pop()

    # Wait: use exact DP over (rem_d, rem_v) for speed on larger (n, d, q)!
    # dp[(d_used, v_used)] = max sum s_p
    dp = {(0, 0): 0}
    parent_choice = []
    # Precompute feasible single-coordinate (k, s_p(k), v_p(k!))
    opts = []
    for k in range(cap + 1):
        vk = v_p_fact(k, p)
        if vk <= q - 1:
            opts.append((k, s_p(k, p), vk))
    for _ in range(n):
        ndp = {}
        back = {}
        for (du, vu), sc in dp.items():
            for k, sk, vk in opts:
                if du + k <= d and vu + vk <= q - 1:
                    key = (du + k, vu + vk)
                    val = sc + sk
                    if key not in ndp or val > ndp[key]:
                        ndp[key] = val
                        back[key] = (k, (du, vu))
        dp = ndp
        parent_choice.append(back)
    best_key = max(dp, key=lambda kk: dp[kk])
    best_val = dp[best_key]
    # Reconstruct one optimal tuple
    ks = []
    cur = best_key
    for back in reversed(parent_choice):
        k, prev = back[cur]
        ks.append(k)
        cur = prev
    ks.reverse()
    return best_val, tuple(ks)


def G_prime_power(p, q, n, d):
    Ds, _ = D_star_exact(p, q, n, d)
    check(1 <= Ds <= n * q * (p - 1), f"D* out of range at {(p, q, n, d)}: {Ds}")
    return alpha_p(p, n * q, Ds)


def G_formula(m, n, d):
    mn = m ** n
    facs = factorize(m)
    best = None
    for p, q in facs:
        g_pq = G_prime_power(p, q, n, d)
        frac = Fraction(g_pq, p ** (q * n))
        if best is None or frac < best:
            best = frac
    ans = mn * best
    assert ans.denominator == 1
    return ans.numerator


def G_deg2_corollary(m, n):
    mn = m ** n
    facs = factorize(m)
    best = None
    for p, q in facs:
        if p == 2:
            gamma = Fraction(1, 2) if n == 1 else Fraction(1, 4)
        else:
            gamma = Fraction(p - 2, p)
        if best is None or gamma < best:
            best = gamma
    ans = mn * best
    assert ans.denominator == 1
    return ans.numerator


# ---------------------------------------------------------------------------
# 1. Lemma 1: Exhaustive Alon-Furedi & induction inequality check
# ---------------------------------------------------------------------------
print("[1] Checking Lemma 1 (monotonicity, induction step, exhaustive F_2^4 / F_3^2 / F_5^1)...")

for p in [2, 3, 5, 7, 11]:
    for M in range(1, 9):
        vals = [alpha_p(p, M, D) for D in range(M * (p - 1) + 1)]
        for D in range(len(vals) - 1):
            check(vals[D] >= vals[D + 1], f"alpha_p not non-increasing at p={p},M={M},D={D}")
        if M >= 2:
            for D in range(M * (p - 1) + 1):
                for t in range(min(p, D + 1)):
                    Dt = min(D - t, (M - 1) * (p - 1))
                    check((p - t) * alpha_p(p, M - 1, Dt) >= alpha_p(p, M, D),
                          f"Induction step failed at p={p},M={M},D={D},t={t}")

# Exhaustive check of ALL nonzero reduced polynomials over F_p^M
def test_af_exhaustive(p, M):
    exps = list(itertools.product(range(p), repeat=M))
    pts = list(itertools.product(range(p), repeat=M))
    n_mon = len(exps)
    # Precompute monomial value bitmasks? Use integer bitmasks of length p^M!
    # Wait: p^M <= 16 here, fits in a Python int!
    mon_eval = []
    for e in exps:
        vec = []
        for x in pts:
            v = 1
            for xi, ei in zip(x, e):
                if ei:
                    v = (v * pow(xi, ei, p)) % p
            vec.append(v)
        mon_eval.append((sum(e), vec))
    total_pts = len(pts)
    checked = 0
    for coeffs in itertools.product(range(p), repeat=n_mon):
        if not any(coeffs):
            continue
        deg = max(d for c, (d, _) in zip(coeffs, mon_eval) if c != 0)
        nz = 0
        for pi_idx in range(total_pts):
            val = 0
            for c, (_, vec) in zip(coeffs, mon_eval):
                if c:
                    val += c * vec[pi_idx]
            if val % p != 0:
                nz += 1
        check(nz >= alpha_p(p, M, deg), f"AF failed at p={p},M={M},deg={deg},nz={nz}")
        checked += 1
    return checked

c2 = test_af_exhaustive(2, 4)
c3 = test_af_exhaustive(3, 2)
c5 = test_af_exhaustive(5, 1)
print(f"    Exhaustive AF passed: F_2^4 ({c2}), F_3^2 ({c3}), F_5^1 ({c5}) nonzero polynomials.")


# ---------------------------------------------------------------------------
# 2. Lemma 2: Falling-binomial basis properties
# ---------------------------------------------------------------------------
print("[2] Checking Lemma 2 (falling-binomial basis, divisibility, forward differences)...")

def binom_int(n, k):
    if k < 0 or k > n:
        return 0
    res = 1
    for i in range(1, k + 1):
        res = res * (n - k + i) // i
    return res

def fact(k):
    res = 1
    for i in range(2, k + 1):
        res *= i
    return res

rng = random.Random(14044852)
for trial in range(100):
    n = rng.randint(1, 3)
    d = rng.randint(1, 4 if n <= 2 else 3)
    exps = [e for e in itertools.product(range(d + 1), repeat=n) if sum(e) <= d]
    coeffs = {e: rng.randint(-10, 10) for e in exps}
    # Force divisibility by M_div sometimes
    M_div = rng.choice([1, 2, 3, 4, 5, 6, 8, 9])
    # Compute polynomial value on Z^n
    def P_eval(x):
        tot = 0
        for e, c in coeffs.items():
            if c == 0:
                continue
            term = c
            for xi, ei in zip(x, e):
                term *= xi ** ei
            tot += term
        return tot
    # Compute b_k via forward differences
    b = {}
    for k in exps:
        bk = 0
        for j in itertools.product(*(range(ki + 1) for ki in k)):
            sign = -1 if (sum(k) - sum(j)) % 2 == 1 else 1
            mult = sign
            for ki, ji in zip(k, j):
                mult *= binom_int(ki, ji)
            bk += mult * P_eval(j)
        b[k] = bk
        # Check Lemma 2(1): prod k_i! divides b_k
        pf = 1
        for ki in k:
            pf *= fact(ki)
        check(bk % pf == 0, f"Lemma 2(1) failed at k={k}, bk={bk}, pf={pf}")
    # Check reconstruction at random integer points
    for _ in range(5):
        x = tuple(rng.randint(-5, 10) for _ in range(n))
        lhs = P_eval(x)
        rhs = Fraction(0)
        for k, bk in b.items():
            term = Fraction(bk)
            for xi, ki in zip(x, k):
                num = 1
                for t in range(ki):
                    num *= (xi - t)
                term *= Fraction(num, fact(ki))
            rhs += term
        check(rhs == lhs, f"Lemma 2 reconstruction mismatch at x={x}")
    # Check Lemma 2(2): construct a polynomial divisible by M_div everywhere on Z^n
    # e.g., multiply a falling-binomial term or use M_div * P
    def P_div_eval(x):
        return M_div * P_eval(x)
    # Better: also test non-trivially divisible polynomials like x(x-1) (div by 2) or x(x-1)(x-2) (div by 6)
    for k in exps:
        bk2 = 0
        for j in itertools.product(*(range(ki + 1) for ki in k)):
            sign = -1 if (sum(k) - sum(j)) % 2 == 1 else 1
            mult = sign
            for ki, ji in zip(k, j):
                mult *= binom_int(ki, ji)
            bk2 += mult * P_div_eval(j)
        check(bk2 % M_div == 0, f"Lemma 2(2) failed at k={k}")
# Non-trivial test: P(x) = x(x-1)...(x-r+1) divisible by r! everywhere
for r in range(2, 7):
    for k in range(r + 1):
        bk = sum(((-1) ** (k - j)) * binom_int(k, j) * math.prod(j - t for t in range(r)) for j in range(k + 1))
        check(bk % fact(r) == 0, f"Non-trivial Lemma 2(2) failed at r={r}, k={k}")


# ---------------------------------------------------------------------------
# 3. Lemma 3: Digit-packing exchange exhaustive check
# ---------------------------------------------------------------------------
print("[3] Checking Lemma 3 (digit-packing exchange)...")

def pack_digits(p, q, n, D):
    s = n * q if D == n * q * (p - 1) else D // (p - 1)
    r = 0 if D == n * q * (p - 1) else D % (p - 1)
    # Build k* placing digits greedily at lowest levels t = 0, 1, ...
    digits = [[0] * q for _ in range(n)]
    rem_s = s
    rem_r = r
    for t in range(q):
        for i in range(n):
            if rem_s > 0:
                digits[i][t] = p - 1
                rem_s -= 1
            elif rem_r > 0:
                digits[i][t] = rem_r
                rem_r = 0
    assert rem_s == 0 and rem_r == 0
    ks = tuple(sum(digits[i][t] * (p ** t) for t in range(q)) for i in range(n))
    return ks, s, r

for p, q, n in [(2, 1, 1), (2, 2, 1), (2, 3, 1), (2, 2, 2), (2, 3, 2),
                (3, 1, 1), (3, 2, 1), (3, 1, 2), (3, 2, 2),
                (5, 1, 1), (5, 1, 2), (5, 2, 1)]:
    for k in itertools.product(range(p ** q), repeat=n):
        D = sum(s_p(ki, p) for ki in k)
        ks, s, r = pack_digits(p, q, n, D)
        check(sum(s_p(ki, p) for ki in ks) == D, f"L3(1) fail {(p,q,n,k)}")
        check(sum(ks) <= sum(k), f"L3(3a) fail {(p,q,n,k)}")
        check(sum(v_p_fact(ki, p) for ki in ks) <= sum(v_p_fact(ki, p) for ki in k), f"L3(3b) fail {(p,q,n,k)}")


# ---------------------------------------------------------------------------
# 4. Brute-force exact G(m, n, d) vs Theorem formula
# ---------------------------------------------------------------------------
print("[4] Checking exact brute-force G(m, n, d) vs Theorem formula...")

def brute_force_G_and_S(m, n, d):
    exps = [e for e in itertools.product(range(d + 1), repeat=n) if sum(e) <= d]
    pts = list(itertools.product(range(m), repeat=n))
    mn = len(pts)
    # Precompute monomial evaluations mod m
    mon_vals = []
    for e in exps:
        vec = []
        for x in pts:
            v = 1
            for xi, ei in zip(x, e):
                if ei:
                    v = (v * pow(xi, ei, m)) % m
            vec.append(v)
        mon_vals.append(vec)
    # Iterate over all polynomials (mod m)
    # Fix optimization: for constant term c0, just shift! Wait: faster & exact:
    # Iterate over non-constant coeffs, accumulate val[idx], then count histogram of residues mod m!
    # The number of roots of (c0 + f(x) == 0 mod m) is count of residue (-c0 mod m)!!
    # THAT gives an m-times exact speedup with ZERO loss of exactness!!
    nonconst_idx = [i for i, e in enumerate(exps) if sum(e) > 0]
    nc_vecs = [mon_vals[i] for i in nonconst_idx]
    nc_cnt = len(nc_vecs)
    zeros_set = set()
    max_lt = -1
    for coeffs in itertools.product(range(m), repeat=nc_cnt):
        hist = [0] * m
        for pi_idx in range(mn):
            val = 0
            for c, vec in zip(coeffs, nc_vecs):
                if c:
                    val += c * vec[pi_idx]
            hist[val % m] += 1
        for cnt in hist:
            zeros_set.add(cnt)
            if cnt < mn and cnt > max_lt:
                max_lt = cnt
    return mn - max_lt, zeros_set

# Test suite (all super fast thanks to histogram shift trick!)
bf_cases = [
    # n=1
    *[(m, 1, 1) for m in range(2, 16)],
    *[(m, 1, 2) for m in range(2, 18)],
    *[(m, 1, 3) for m in range(2, 18)],
    *[(m, 1, 4) for m in [2, 3, 4, 5, 6, 7, 8, 9, 10, 12]],
    *[(m, 1, 5) for m in [2, 3, 4, 5, 6, 8]],
    # n=2
    (2, 2, 1), (2, 2, 2), (2, 2, 3), (2, 2, 4),
    (3, 2, 1), (3, 2, 2), (3, 2, 3),
    (4, 2, 1), (4, 2, 2), (4, 2, 3),
    (5, 2, 1), (5, 2, 2),
    (6, 2, 1), (6, 2, 2),
    (7, 2, 1),
    (8, 2, 1), (9, 2, 1), (10, 2, 1), (12, 2, 1),
    # n=3
    (2, 3, 1), (2, 3, 2), (3, 3, 1), (4, 3, 1), (5, 3, 1),
]
S_cache = {}
for (m, n, d) in bf_cases:
    # Skip if m^(C(n+d,d)-1) is too large (> 200,000)
    num_nc = binom_int(n + d, d) - 1
    if m ** num_nc > 200000:
        continue
    g_bf, s_bf = brute_force_G_and_S(m, n, d)
    S_cache[(m, n, d)] = s_bf
    g_th = G_formula(m, n, d)
    check(g_bf == g_th, f"Brute force G({m},{n},{d}): bf={g_bf} != th={g_th}")
print(f"    Brute-force verified {len(S_cache)} (m,n,d) triples exactly!")

# Check explicit witness P* for prime powers (including high d, high q, p=2,3,5,7,11)
def verify_witness_pq(p, q, n, d):
    Ds, k_opt = D_star_exact(p, q, n, d)
    ks, s, r = pack_digits(p, q, n, Ds)
    check(sum(ks) <= sum(k_opt) <= d, f"Witness degree fail {(p,q,n,d)}")
    v0 = sum(v_p_fact(ki, p) for ki in ks)
    check(v0 <= q - 1, f"Witness v0 fail {(p,q,n,d)}")
    pq = p ** q
    mult = p ** (q - 1 - v0)
    nz_expected = alpha_p(p, n * q, Ds)
    if pq ** n <= 20000:
        nz = 0
        for x in itertools.product(range(pq), repeat=n):
            val = mult
            for xi, ki in zip(x, ks):
                for j in range(ki):
                    val = (val * (xi - j)) % pq
            if val % pq != 0:
                nz += 1
        check(nz == nz_expected, f"Witness P* non-root count fail {(p,q,n,d)}: {nz} != {nz_expected}")
    # Also verify exact count via digit characterization directly!
    nz_digits = 1
    for ki in ks:
        tmp = ki
        for _ in range(q):
            nz_digits *= (p - (tmp % p))
            tmp //= p
    check(nz_digits == nz_expected, f"Digit count fail {(p,q,n,d)}")

wit_cnt = 0
for p, q in [(2, 1), (2, 2), (2, 3), (2, 4), (3, 1), (3, 2), (3, 3), (5, 1), (5, 2), (7, 1), (7, 2), (11, 1)]:
    for n in [1, 2, 3, 4]:
        for d in [1, 2, 3, 4, 5, 7, 10, 20]:
            verify_witness_pq(p, q, n, d)
            wit_cnt += 1
print(f"    Verified {wit_cnt} explicit P* prime-power witnesses!")


# ---------------------------------------------------------------------------
# 5. Degree-2 Corollary, primary-source tables, and Remark 2
# ---------------------------------------------------------------------------
print("[5] Checking Degree-2 Corollary, SuRe2014rev.tex tables, and Remark 2...")

for m in range(2, 121):
    for n in range(1, 7):
        check(G_formula(m, n, 2) == G_deg2_corollary(m, n), f"Deg-2 corollary mismatch at m={m}, n={n}")

# Verify Remark 1: P(x) = 5x(x-1) mod 15
nonroots_15 = [x for x in range(15) if (5 * x * (x - 1)) % 15 != 0]
check(nonroots_15 == [2, 5, 8, 11, 14], f"Remark 1 non-roots mismatch: {nonroots_15}")

# Parse tab:d2 back gap and tab:d3 back gap directly from SuRe2014rev.tex!
import os as _os
_tex_path = "tools/.arxiv_cache/eprint/1404.4852/SuRe2014rev.tex"
if _os.path.exists(_tex_path):
    tex = open(_tex_path).read().splitlines()

    def parse_table_val(tok):
        tok = tok.strip().replace(r"\cdot", "*").replace("^", "**")
        if not tok:
            return None
        # pure integer expression using * and **
        assert re.fullmatch(r"[0-9* ]+", tok), f"Unexpected token: {tok!r}"
        return eval(tok, {"__builtins__": {}}, {})

    def check_tex_table(start_line, end_line, d):
        checked = 0
        mismatches = []
        for ln in range(start_line - 1, end_line):
            line = tex[ln].split("%")[0].strip()
            if not line or "&" not in line:
                continue
            if line.endswith(r"\\"):
                line = line[:-2]
            parts = [p.strip() for p in line.split("&")]
            if not parts[0].isdigit():
                continue
            r = int(parts[0])
            for n, tok in enumerate(parts[1:], start=1):
                val = parse_table_val(tok)
                if val is None:
                    continue
                th = G_formula(r, n, d)
                checked += 1
                if val != th:
                    mismatches.append((r, n, val, th))
        return checked, mismatches

    c_d2, mm_d2 = check_tex_table(1315, 1330, 2)
    c_d3, mm_d3 = check_tex_table(1373, 1388, 3)
    print(f"    Table tab:d2 back gap: {c_d2} entries checked, mismatches = {mm_d2}")
    print(f"    Table tab:d3 back gap: {c_d3} entries checked, mismatches = {mm_d3}")
    check(mm_d2 == [(15, 1, 1, 5)], f"Unexpected d2 table mismatches: {mm_d2}")
    check(mm_d3 == [], f"Unexpected d3 table mismatches: {mm_d3}")
else:
    print("    [SKIP] local tools/.arxiv_cache not present; skipping SuRe2014rev.tex table grep")

# Verify Remark 2: S(2,2,2), S(3,2,2), S(5,2,2), S(6,2,2), S(10,2,2)
S2 = S_cache[(2, 2, 2)]
S3 = S_cache[(3, 2, 2)]
S5 = S_cache[(5, 2, 2)]
S6 = {a * b for a in S2 for b in S3}
S10 = {a * b for a in S2 for b in S5}
check(S2 == {0, 1, 2, 3, 4}, f"S(2,2,2) mismatch: {sorted(S2)}")
check(S3 == {0, 1, 2, 3, 4, 5, 6, 9}, f"S(3,2,2) mismatch: {sorted(S3)}")
check(S5 == {0, 1, 4, 5, 6, 9, 10, 25}, f"S(5,2,2) mismatch: {sorted(S5)}")
check(len(S6) == 18 and len(S10) == 24, f"|S6|={len(S6)}, |S10|={len(S10)}")
check(S6 == S_cache[(6, 2, 2)], "CRT S(6,2,2) mismatch with brute force!")
print(f"    Remark 2 verified: |S(2)|={len(S2)}, |S(3)|={len(S3)}, |S(5)|={len(S5)}, |S(6)|={len(S6)}, |S(10)|={len(S10)}")

print()
if failures:
    print(f"OVERALL: FAIL ({len(failures)} failures)")
    sys.exit(1)
else:
    print("OVERALL: PASS (0 failures, 100% pure exact arithmetic, zero floats)")
