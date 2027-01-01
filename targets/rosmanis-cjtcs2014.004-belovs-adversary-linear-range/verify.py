"""Standalone verification script for the disproof of Omega(n^{2/3}) for Belovs's
arXiv:1204.5074v1 element-distinctness adversary matrix (Schedule B and all
alpha >= 0 supported on {0, ..., floor((n-1)/2)}) at alphabet size |Sigma| = n.

Run: PYTHONHASHSEED=1 .venv/bin/python -u scratch/probe_rosmanis/verify.py
Exit 0 printing ALL_CHECKS_PASSED.
"""

import itertools
import math
import signal
from fractions import Fraction

import numpy as np

signal.alarm(28)


def build_h(m):
    """Exact integers h_m(k, d) = g(k, m - d, m) for 0 <= d <= m, 0 <= k <= m - d."""
    g = {}
    for l in range(m + 1):
        g[(0, l)] = 1
        if l >= 1:
            g[(1, l)] = m - l
    for k in range(2, m + 1):
        for l in range(k, m + 1):
            g[(k, l)] = (
                (m - l + k - 1) * g[(k - 1, l - 1)]
                + (k - 1) * (l - k + 1) * g[(k - 2, l - 1)]
            )
    return {(k, m - l): v for (k, l), v in g.items()}


def partitions(n, mx=None):
    if mx is None:
        mx = n
    if n == 0:
        yield ()
        return
    for f in range(min(n, mx), 0, -1):
        for rest in partitions(n - f, f):
            yield (f,) + rest


def dim_part(lam):
    lam = tuple(x for x in lam if x > 0)
    n = sum(lam)
    if n == 0:
        return 1
    conj = [sum(1 for row in lam if row > c) for c in range(lam[0])]
    prod = 1
    for i, row in enumerate(lam):
        for j in range(row):
            prod *= (row - j) + (conj[j] - i) - 1
    return math.factorial(n) // prod


def syt(shape):
    """Standard Young tableaux of shape as tuples of (row, col) for entries 0..n-1."""
    n = sum(shape)
    rows = [0] * len(shape)
    out = []
    cur = []

    def rec():
        if len(cur) == n:
            out.append(tuple(cur))
            return
        for r in range(len(shape)):
            if rows[r] < shape[r] and (r == 0 or rows[r] < rows[r - 1]):
                cur.append((r, rows[r]))
                rows[r] += 1
                rec()
                rows[r] -= 1
                cur.pop()

    rec()
    return out


def shape_of(coords):
    cnt = {}
    for r, _ in coords:
        cnt[r] = cnt.get(r, 0) + 1
    return tuple(cnt[r] for r in range(len(cnt)))


def horiz_strip_subshapes(mu, t):
    L = len(mu)
    res = []

    def rec(i, rem, cur):
        if i == L:
            if rem == 0:
                c = list(cur)
                while c and c[-1] == 0:
                    c.pop()
                res.append(tuple(c))
            return
        lo = mu[i + 1] if i + 1 < L else 0
        hi = min(mu[i], rem)
        min_rest = sum(mu[j + 1] for j in range(i + 1, L - 1))
        max_rest = sum(mu[j] for j in range(i + 1, L))
        for val in range(max(lo, rem - max_rest), min(hi, rem - min_rest) + 1):
            cur.append(val)
            rec(i + 1, rem - val, cur)
            cur.pop()

    rec(0, t, [])
    return res


def w_row(mu, tau, i_rho):
    blocks = {}
    for a in range(len(mu)):
        ta = tau[a] if a < len(tau) else 0
        if mu[a] > ta:
            blocks[a] = (ta - a, mu[a] - 1 - a, mu[a] - ta)
    if i_rho not in blocks:
        return Fraction(0)
    _, ra, sa = blocks[i_rho]
    tot = sum(s for _, _, s in blocks.values())
    val = Fraction(sa, tot)
    for b, (lb, rb, _) in blocks.items():
        if b != i_rho:
            val *= Fraction(ra - lb + 1, ra - rb)
    return val


def Ek_frac(s, t, k, q):
    meq = sum(1 for a, b in zip(s, t) if a == b)
    rl = len(s)
    num = 0
    for a in range(min(k, meq) + 1):
        if k - a <= rl - meq:
            num += math.comb(meq, a) * math.comb(rl - meq, k - a) * ((q - 1) ** a) * ((-1) ** (k - a))
    return Fraction(num, q ** rl)


def young_gens(mu):
    m = sum(mu)
    tabs = syt(mu)
    d = len(tabs)
    idx = {t: i for i, t in enumerate(tabs)}
    gens = []
    for k in range(m - 1):
        mat = np.zeros((d, d))
        for i, t in enumerate(tabs):
            r1, c1 = t[k]
            r2, c2 = t[k + 1]
            ct = (c2 - r2) - (c1 - r1)
            inv = 1.0 / ct
            mat[i, i] = inv
            if abs(ct) > 1:
                nt = list(t)
                nt[k], nt[k + 1] = nt[k + 1], nt[k]
                mat[idx[tuple(nt)], i] = math.sqrt(1.0 - inv * inv)
        gens.append(mat)
    return tabs, gens


# ---------------------------------------------------------------------------
# Check 1: Literal full Gamma and Delta_1 o Gamma at n = 4, 5 (float SVD/eig)
# ---------------------------------------------------------------------------
for n in (4, 5):
    r = n - 2
    h = build_h(n)
    perms = list(itertools.permutations(range(n), n))
    N = len(perms)
    pairs = list(itertools.combinations(range(n), 2))
    schedB = [max(0.0, n ** (-1.0 / 3.0) - k / n) for k in range(r + 1)]
    sched_full = [min(n ** (-1.0 / 3.0), (k + 1) ** (-0.5)) for k in range(r + 1)]
    cases = [("SchedB", schedB), ("SchedFull", sched_full)] + [
        (f"e_{k}", [1.0 if i == k else 0.0 for i in range(r + 1)]) for k in range(r + 1)
    ]
    for name, alpha in cases:
        G = np.zeros((len(pairs) * N, N))
        D1G = np.zeros((len(pairs) * N, N))
        for pi, (a, b) in enumerate(pairs):
            rest = [i for i in range(n) if i != a and i != b]
            for i, u in enumerate(perms):
                xa = u[a]
                x0 = u[a] if (a == 0 or b == 0) else u[0]
                for j, y in enumerate(perms):
                    meq = sum(1 for t in rest if u[t] == y[t])
                    val = sum(alpha[k] * float(Ek_frac((0,) * meq + (0,) * (r - meq), (0,) * meq + (1,) * (r - meq), k, n)) for k in range(r + 1))
                    inab = 1 if (xa == y[a] or xa == y[b]) else 0
                    gv = (inab - 1.0 / n) * val / math.sqrt(n)
                    G[pi * N + i, j] = gv
                    if x0 != y[0]:
                        D1G[pi * N + i, j] = gv
        sG = math.sqrt(max(0.0, float(np.linalg.eigvalsh(G.T @ G)[-1])))
        sD1 = math.sqrt(max(0.0, float(np.linalg.eigvalsh(D1G.T @ D1G)[-1])))
        v1 = np.ones(N) / math.sqrt(N)
        d1_on_1 = float(np.linalg.norm(D1G @ v1))
        m0 = sum(alpha[k] * math.comb(r, k) * math.factorial(n - k) * h[(k, 0)] / (n ** r) for k in range(r + 1))
        c1 = sum(alpha[k] * math.comb(r, k) * math.factorial(n - 1 - k) * h[(k, 1)] / (n ** r) for k in range(r + 1))
        c1_in = sum(
            alpha[k] * (
                math.comb(r - 1, k) * math.factorial(n - 1 - k) * h[(k, 1)]
                + ((n - 1) * math.comb(r - 1, k - 1) * math.factorial(n - k) * h[(k - 1, 1)] if k >= 1 else 0)
            ) / (n ** r)
            for k in range(r + 1)
        )
        c2_mix = sum(
            alpha[k] * (
                math.comb(r - 1, k) * math.factorial(n - 2 - k) * h[(k, 2)]
                + ((n - 1) * math.comb(r - 1, k - 1) * math.factorial(n - 1 - k) * h[(k - 1, 2)] if k >= 1 else 0)
            ) / (n ** r)
            for k in range(r + 1)
        )
        beta = math.sqrt((n - 1) / 2.0) * (2.0 * c1 - m0 / n)
        d1p = ((1.0 + 1.0 / n) * c1 - m0 / n) / math.sqrt(n)
        d1pp = (2.0 * (c1 - c2_mix) - (m0 - c1_in) / n) / math.sqrt(n)
        d1_pred = math.sqrt((n - 1) * d1p * d1p + math.comb(n - 1, 2) * d1pp * d1pp)
        assert abs(float(np.linalg.norm(G @ v1)) - abs(beta)) < 1e-10
        assert abs(d1_on_1 - d1_pred) < 1e-10
        assert sD1 + 1e-10 >= math.sqrt(math.comb(n - 1, 2)) * abs(d1pp)
        if name == "SchedB":
            assert abs(sG - beta) < 1e-10
            print(f"literal_n{n}_SchedB=PASS G={sG:.5f} beta={beta:.5f} D1G={sD1:.5f} D1G_on_1={d1_on_1:.5f} ratio={sG/sD1:.5f}")
        elif name == "e_0":
            assert abs(sG - beta) < 1e-10
print("check1_literal_n4_n5=PASS")

# ---------------------------------------------------------------------------
# Check 2: Lemma 1 exact alternating g-sum, EGF, fixed-d recurrence, R formula (exact int/Fraction)
# ---------------------------------------------------------------------------
for m in range(3, 15):
    h = build_h(m)
    for d in range(m + 1):
        for k in range(m - d + 1):
            lhs = sum(((-1) ** (k - u)) * math.comb(k, u) * (m ** u) * math.factorial(m - d - u) for u in range(k + 1))
            assert lhs == math.factorial(m - d - k) * h[(k, d)]
            if k >= 1 and d >= 1:
                assert h[(k, d)] - h[(k, d - 1)] == k * h[(k - 1, d)]
            if k >= 2:
                assert h[(k, d)] == (2 * k - 2 + d) * h[(k - 1, d)] + (k - 1) * (m - d - k + 2) * h[(k - 2, d)]
            if k >= 1 and d <= m - 1 and h[(k, d)] != 0:
                R1 = Fraction(m * k * h[(k - 1, d + 1)], (m - d) * h[(k, d)])
                R2 = Fraction(k, m - d) * (1 + Fraction((m - d - k + 1) * h[(k - 1, d)], h[(k, d)]))
                assert R1 == R2
print("check2_lemma1_exact=PASS m=3..14")

# ---------------------------------------------------------------------------
# Check 3: Lemma 2 exact skew-strip weight formula w_row (m = 4..7, 412/412)
# ---------------------------------------------------------------------------
tot_w = 0
for m in (4, 5, 6, 7):
    r = m - 1
    for mu in partitions(m):
        tabs, gens = young_gens(mu)
        d = len(tabs)
        by_rho = {}
        for i, tb in enumerate(tabs):
            by_rho.setdefault(shape_of(tb[:r]), []).append(i)
        for t in range(r + 1):
            by_pref = {}
            for i, tb in enumerate(tabs):
                by_pref.setdefault(tb[:t], []).append(i)
            diag_P = np.zeros(d)
            for pidxs in by_pref.values():
                cols = [c for _, c in tabs[pidxs[0]][t:]]
                if len(cols) != len(set(cols)):
                    continue
                if t <= m - 2:
                    if len(pidxs) == 1:
                        v = np.array([1.0])
                    else:
                        L = sum(np.eye(len(pidxs)) - gens[s][np.ix_(pidxs, pidxs)] for s in range(t, m - 1))
                        _, vecs = np.linalg.eigh(L)
                        v = vecs[:, 0]
                    diag_P[pidxs] = v * v
                else:
                    diag_P[pidxs] = 1.0
            taus_mu = horiz_strip_subshapes(mu, t)
            for rho, idxs in by_rho.items():
                i_rho = next(ii for ii in range(len(mu)) if mu[ii] != (rho[ii] if ii < len(rho) else 0))
                tr_obs = float(np.sum(diag_P[idxs]))
                tr_pred = sum(dim_part(tau) * w_row(mu, tau, i_rho) for tau in taus_mu)
                assert abs(tr_obs - float(tr_pred)) < 1e-8
                tot_w += 1
assert tot_w == 412
print(f"check3_lemma2_w_row=PASS checked={tot_w}/412 m=4..7")

# ---------------------------------------------------------------------------
# Check 4: Lemma 3 exact Pieri + constant-in-t identity (212/212, m=4..10) & alpha_{a,sigma} (70/70, m=5..7)
# ---------------------------------------------------------------------------
tot_c = 0
for m in range(4, 11):
    for mu in partitions(m):
        b = m - mu[0]
        if b == 0:
            continue
        bar = mu[1:]
        db = dim_part(bar)
        mu2 = mu[1]
        for t in range(b, min(m - mu2, m - 1) + 1):
            st = sum(dim_part(tau) for tau in horiz_strip_subshapes(mu, t))
            assert st == math.comb(t, b) * db
        for a in range(1, len(mu)):
            if a + 1 < len(mu) and mu[a] == mu[a + 1]:
                continue
            const = (m - b) * db * w_row(mu, bar, a)
            for t in range(b, m - b + 1):
                st = sum(dim_part(tau) * w_row(mu, tau, a) for tau in horiz_strip_subshapes(mu, t))
                assert (m - t) * st == math.comb(t, b) * const
                tot_c += 1
assert tot_c == 212
tot_a = 0
for m in (5, 6, 7):
    for mu in partitions(m):
        if m - mu[0] == 0:
            continue
        tabs, gens = young_gens(mu)
        s_last = gens[m - 2]
        by_rs = {}
        for i, t in enumerate(tabs):
            by_rs.setdefault((shape_of(t[: m - 1]), shape_of(t[: m - 2])), []).append(i)
        for (rho, sig), idxs in by_rs.items():
            a = next(ii for ii in range(len(mu)) if mu[ii] != (rho[ii] if ii < len(rho) else 0))
            if a == 0:
                continue
            dd = next(ii for ii in range(len(rho)) if rho[ii] != (sig[ii] if ii < len(sig) else 0))
            ca = mu[a] - 1 - a
            cd = rho[dd] - 1 - dd
            alpha_pred = 1.0 if dd == a else 1.0 / (ca - cd)
            sub = s_last[np.ix_(idxs, idxs)]
            assert np.max(np.abs(sub - alpha_pred * np.eye(len(idxs)))) < 1e-10
            tot_a += 1
assert tot_a == 70
print(f"check4_lemma3_const_t=PASS eq={tot_c}/212 alpha_sigma={tot_a}/70")

# ---------------------------------------------------------------------------
# Check 5: Lemma 4 exact rational contraction R(m, k, d) <= 7/8 (k>=2), <= 12/11 (k=1), h ratio <= 2 (m=12..200)
# ---------------------------------------------------------------------------
for m in range(12, 201):
    kmax = m // 2
    dmax = m // 2
    lmin = m - dmax - 1
    g = {}
    for l in range(lmin, m + 1):
        g[(0, l)] = 1
        if l >= 1:
            g[(1, l)] = m - l
    for k in range(2, kmax + 1):
        for l in range(max(k, lmin), m + 1):
            if (k - 1, l - 1) in g and (k - 2, l - 1) in g:
                g[(k, l)] = (m - l + k - 1) * g[(k - 1, l - 1)] + (k - 1) * (l - k + 1) * g[(k - 2, l - 1)]
    for d in range(dmax):
        for k in range(1, kmax - d + 1):
            if k == 1 and d == 0:
                continue
            num = m * k * g[(k - 1, m - d - 1)]
            den = (m - d) * g[(k, m - d)]
            if k >= 2:
                assert 8 * num <= 7 * den
            else:
                assert 11 * num <= 12 * den
            if k >= 3:
                # psi_d(k) <= 7/8 exact int cross-multiplication
                assert 8 * k * (m - d - k + 1 + 2 * k - 2 + d) <= 7 * (m - d) * (2 * k - 2 + d)
    for b in range(1, kmax + 1):
        for k in range(kmax - b + 1):
            assert g[(k, m - b - 1)] <= 2 * g[(k, m - b)]
print("check5_lemma4_contraction_exact=PASS m=12..200")

# ---------------------------------------------------------------------------
# Check 6: Lemma 5 rational constant 352947/45056, j=0,1 closure (m=5..60), and base cases m=4..11 (<= 8/3)
# ---------------------------------------------------------------------------
C_Q = Fraction(24, 11) * Fraction(7 ** 6, 8 ** 5)
assert C_Q == Fraction(352947, 45056) and C_Q < 8
for b in range(1, 200):
    assert Fraction(24, 11) * (b + 1) * (Fraction(7, 8) ** (b - 1)) <= C_Q
    assert Fraction(12, 11) * (2 * b + 1) * (Fraction(7, 8) ** (b - 1)) < C_Q
for m in range(5, 61):
    n = m + 1
    r = m - 1
    assert Fraction(n * m, r * r) <= Fraction(15, 8)
    for k in range(2, r + 1):
        assert Fraction(2 * m, n * r * (k - 1)) <= Fraction(1, 2)
max_base = Fraction(0)
for m in range(4, 12):
    h = build_h(m)
    mx = Fraction(0)
    for mu in partitions(m):
        b = m - mu[0]
        if b == 0:
            for j in range(2, m // 2 + 1):
                mx = max(mx, Fraction(1))
            continue
        bar = mu[1:]
        db = dim_part(bar)
        for a in range(len(mu)):
            if a + 1 < len(mu) and mu[a] == mu[a + 1]:
                continue
            rho = list(mu)
            rho[a] -= 1
            while rho and rho[-1] == 0:
                rho.pop()
            dr = dim_part(rho)
            wb = w_row(mu, bar, a)
            for j in range(max(2, b), m // 2 + 1):
                if a >= 1:
                    val = Fraction(
                        math.comb(j, b) * db * (m - b) * (m ** b) * math.factorial(m - j - 1) * h[(j - b, b + 1)],
                        dr * math.factorial(m - j) * h[(j, 0)],
                    ) * wb
                else:
                    t1 = Fraction(
                        math.comb(j, b) * db * (m ** b) * math.factorial(m - j) * h[(j - b, b)],
                        dr * math.factorial(m - j) * h[(j, 0)],
                    )
                    t2 = Fraction(
                        math.comb(j, b) * db * (m - b) * (m ** b) * math.factorial(m - j - 1) * h[(j - b, b + 1)],
                        dr * math.factorial(m - j) * h[(j, 0)],
                    ) * (1 - wb)
                    val = t1 - t2
                if val > mx:
                    mx = val
    assert mx <= Fraction(8, 3)
    max_base = max(max_base, mx)
print(f"check6_lemma5_constants_and_bases=PASS C_Q={C_Q} ({float(C_Q):.5f}) max_m4_11={max_base}")

# ---------------------------------------------------------------------------
# Check 7: Exact S_6 Fraction test-vector check + Lemma 6 exact Fraction bounds (n=12..60) + Schedule B support
# ---------------------------------------------------------------------------
n = 6
r = 4
h6 = build_h(n)
d0 = list(itertools.permutations(range(n)))
y0 = d0[0]
for k in range(r + 1):
    sm0 = sum(Ek_frac(u[2:], y0[2:], k, n) for u in d0)
    sc1 = sum(Ek_frac(u[2:], y0[2:], k, n) for u in d0 if u[0] == y0[0])
    sci = sum(Ek_frac(u[2:], y0[2:], k, n) for u in d0 if u[2] == y0[2])
    sc2m = sum(Ek_frac(u[2:], y0[2:], k, n) for u in d0 if u[2] == y0[2] and u[0] == y0[0])
    assert sm0 == Fraction(math.comb(r, k) * math.factorial(n - k) * h6[(k, 0)], n ** r)
    assert sc1 == Fraction(math.comb(r, k) * math.factorial(n - 1 - k) * h6[(k, 1)], n ** r)
    assert sci == Fraction(
        math.comb(r - 1, k) * math.factorial(n - 1 - k) * h6[(k, 1)]
        + ((n - 1) * math.comb(r - 1, k - 1) * math.factorial(n - k) * h6[(k - 1, 1)] if k >= 1 else 0),
        n ** r,
    )
    assert sc2m == Fraction(
        math.comb(r - 1, k) * math.factorial(n - 2 - k) * h6[(k, 2)]
        + ((n - 1) * math.comb(r - 1, k - 1) * math.factorial(n - 1 - k) * h6[(k - 1, 2)] if k >= 1 else 0),
        n ** r,
    )

min_12 = Fraction(10)
min_13_25 = Fraction(10)
for n in range(12, 61):
    r = n - 2
    h = build_h(n)
    for k in range((n - 1) // 2 + 1):
        m0_r = Fraction(n - k, n) * Fraction(h[(k, 0)], h[(k, 1)])
        c1i_r = Fraction(r - k, n * r) + (
            Fraction(k * (n - 1) * (n - k), n * r) * Fraction(h[(k - 1, 1)], h[(k, 1)]) if k >= 1 else Fraction(0)
        )
        c2m_r = Fraction(r - k, r * (n - 1 - k)) * Fraction(h[(k, 2)], h[(k, 1)]) + (
            Fraction(k * (n - 1), r) * Fraction(h[(k - 1, 2)], h[(k, 1)]) if k >= 1 else Fraction(0)
        )
        val = 2 * (1 - c2m_r) - (m0_r - c1i_r)
        if k == 0:
            assert val == 1 - Fraction(2, n - 1) + Fraction(1, n) and val >= Fraction(1, 2)
        elif k == 1:
            assert val == 1 + Fraction(1, n) - Fraction(6 * n - 16, (n - 2) ** 2) and val >= Fraction(1, 2)
        else:
            assert val >= 1 - Fraction(k, n) - Fraction(6, n - 2)
            if n >= 26:
                assert val >= Fraction(1, 4)
        if n == 12:
            min_12 = min(min_12, val)
        elif n <= 25:
            min_13_25 = min(min_13_25, val)

C_B = C_Q + Fraction(15, 8)
assert min_12 >= Fraction(137, 1000)
assert min_13_25 >= Fraction(213, 1000)
assert (3 * (Fraction(8, 3) + Fraction(15, 8)) / Fraction(137, 1000)) ** 2 * Fraction(12, 10) <= 109 ** 2
assert (3 * C_B / Fraction(213, 1000)) ** 2 * Fraction(13, 11) <= 149 ** 2
assert (3 * C_B / Fraction(1, 4)) ** 2 * Fraction(26, 24) <= 122 ** 2

for n in range(9, 501):
    k = 0
    while (k + 1) ** 3 <= n * n:
        k += 1
    assert k <= (n - 1) // 2

print(f"check7_S6_lemma6_bounds_exact=PASS min12={float(min_12):.5f} min13_25={float(min_13_25):.5f} schedB_n9_500=PASS")

# ---------------------------------------------------------------------------
# Check 8: Schedule B all-ones ratio (n=4..80) & Corollary 2 exact inequalities
# ---------------------------------------------------------------------------
mx_b = (0.0, 0)
val_80 = 0.0
for n in range(4, 81):
    r = n - 2
    h = build_h(n)
    alpha_B = [max(0.0, n ** (-1.0 / 3.0) - k / n) for k in range(r + 1)]
    m0 = [math.comb(r, k) * math.factorial(n - k) * h[(k, 0)] / (n ** r) for k in range(r + 1)]
    c1 = [math.comb(r, k) * math.factorial(n - 1 - k) * h[(k, 1)] / (n ** r) for k in range(r + 1)]
    c1i = [
        (math.comb(r - 1, k) * math.factorial(n - 1 - k) * h[(k, 1)]
         + ((n - 1) * math.comb(r - 1, k - 1) * math.factorial(n - k) * h[(k - 1, 1)] if k >= 1 else 0)) / (n ** r)
        for k in range(r + 1)
    ]
    c2m = [
        (math.comb(r - 1, k) * math.factorial(n - 2 - k) * h[(k, 2)]
         + ((n - 1) * math.comb(r - 1, k - 1) * math.factorial(n - 1 - k) * h[(k - 1, 2)] if k >= 1 else 0)) / (n ** r)
        for k in range(r + 1)
    ]
    M0 = sum(a * v for a, v in zip(alpha_B, m0))
    C1 = sum(a * v for a, v in zip(alpha_B, c1))
    C1i = sum(a * v for a, v in zip(alpha_B, c1i))
    C2m = sum(a * v for a, v in zip(alpha_B, c2m))
    beta = math.sqrt((n - 1) / 2.0) * (2.0 * C1 - M0 / n)
    d1p = ((1.0 + 1.0 / n) * C1 - M0 / n) / math.sqrt(n)
    d1pp = (2.0 * (C1 - C2m) - (M0 - C1i) / n) / math.sqrt(n)
    rat = beta / math.sqrt((n - 1) * d1p * d1p + math.comb(n - 1, 2) * d1pp * d1pp)
    if rat > mx_b[0]:
        mx_b = (rat, n)
    if n == 80:
        val_80 = rat
assert mx_b[1] == 7 and abs(mx_b[0] - 3.556757) < 1e-5 and abs(val_80 - 1.955366) < 1e-5

for m in range(4, 61):
    r = m - 1
    h = build_h(m)
    qs = [Fraction(math.comb(r, j) * math.factorial(m - j) * h[(j, 0)], m ** r) for j in range(r + 1)]
    assert sum(qs) == 1 and qs[1] == 0 and qs[0] <= Fraction(1, 2)
    for d in range(r - 1):
        assert qs[r - d] <= (d + 1) * (Fraction(3, 4) ** d) * qs[r]
    assert qs[r] >= Fraction(1, 32)
    # Also c_1(r) >= q_r at n = m + 1
    hn = build_h(m + 1)
    assert Fraction(hn[(r, 1)], (m + 1) ** r) >= qs[r]

for n in range(12, 61):
    r = n - 2
    h = build_h(n)
    for k in range(r + 1):
        m0_r = Fraction(n - k, n) * Fraction(h[(k, 0)], h[(k, 1)])
        assert Fraction(n + 1, n) - m0_r >= Fraction(k + 1, n)
        if k >= 2:
            c1i_r = Fraction(r - k, n * r) + Fraction(k * (n - 1) * (n - k), n * r) * Fraction(h[(k - 1, 1)], h[(k, 1)])
            c2m_r = Fraction(r - k, r * (n - 1 - k)) * Fraction(h[(k, 2)], h[(k, 1)]) + Fraction(k * (n - 1), r) * Fraction(h[(k - 1, 2)], h[(k, 1)])
            val = 2 * (1 - c2m_r) - (m0_r - c1i_r)
            assert val >= Fraction(r - k, r) - Fraction(6, r) >= Fraction(-6, r)
    if n >= 26:
        assert Fraction(32 * n, (n - 1) * (n - 2)) <= Fraction(9, 4)
        assert Fraction(48 * 48 * n, (n - 2) * (n - 2) * (n - 1)) <= Fraction(25, 4)
        assert 72 * C_B * C_B <= 83 * 83
        assert 96 * 96 * 2 <= 136 * 136
        m0_i = (n - 1) // 2
        assert 2 * (m0_i + 2) > n - 1
print(f"check8_schedB_allones_and_cor2=PASS max_n7={mx_b[0]:.5f} n80={val_80:.5f}")
print("ALL_CHECKS_PASSED")
