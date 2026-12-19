#!/usr/bin/env python3
"""Zero-float exact verification of PROOF.md for targets/chebolu-1004.1836-2attr-stable-matching:
- Check 1 (Lemma 1): Exact Binet Q(sqrt(5)) interpolation + parity-shift & U-detour inducedness in Z^2.
- Check 2 (Lemma 2): Tie-free exact-integer 1-Euclidean reduction: ZERO ties, #SM == #IS(H) identically
  on 2x2, 3x3, 4x4 grids + 15 random induced subgraphs of 5x5 / 6x6 grids.
- Check 3 (Lemma 3): Exact preference-list preservation under 2-attribute parabola lift.
"""
from fractions import Fraction
import random


# ---------------- Check 1: Q(sqrt(5)) Binet interpolation + grid geometry ----------------
def q5_add(x, y): return (x[0] + y[0], x[1] + y[1])
def q5_sub(x, y): return (x[0] - y[0], x[1] - y[1])
def q5_mul(x, y): return (x[0] * y[0] + 5 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])
def q5_inv(x):
    d = x[0] * x[0] - 5 * x[1] * x[1]
    assert d != 0
    return (x[0] / d, -x[1] / d)
def q5_div(x, y): return q5_mul(x, q5_inv(y))
def q5_pow(x, e):
    res = (Fraction(1), Fraction(0))
    base = x
    while e > 0:
        if e & 1:
            res = q5_mul(res, base)
        base = q5_mul(base, base)
        e >>= 1
    return res

PHI = (Fraction(1, 2), Fraction(1, 2))
PSI = (Fraction(-1, 2), Fraction(1, 2))
SQ5 = (Fraction(0), Fraction(1))

def fib(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

def count_is_subdiv(n, edges, L):
    f1, f0, fm1 = fib(L + 1), fib(L), fib(L - 1)
    tot = 0
    for mask in range(1 << n):
        prod = 1
        for u, v in edges:
            bu, bv = (mask >> u) & 1, (mask >> v) & 1
            if bu == 0 and bv == 0:
                prod *= f1
            elif bu == 1 and bv == 1:
                prod *= fm1
            else:
                prod *= f0
        tot += prod
    return tot

def check_lemma1():
    assert q5_mul(PHI, PSI) == (Fraction(1), Fraction(0))
    # Verify exact path-of-length-L transfer counts by brute force for L = 1..6
    for L in range(1, 7):
        counts = {(0, 0): 0, (0, 1): 0, (1, 0): 0, (1, 1): 0}
        for mask in range(1 << (L + 1)):
            ok = True
            for i in range(L):
                if ((mask >> i) & 1) and ((mask >> (i + 1)) & 1):
                    ok = False
                    break
            if ok:
                counts[(mask & 1, (mask >> L) & 1)] += 1
        assert counts == {(0, 0): fib(L + 1), (0, 1): fib(L), (1, 0): fib(L), (1, 1): fib(L - 1)}

    # Verify Binet interpolation on 5 graphs
    cases = [
        ("C4", 4, [(0, 1), (1, 2), (2, 3), (3, 0)], 7),
        ("C6", 6, [(i, (i + 1) % 6) for i in range(6)], 9),
        ("K3,3", 6, [(i, j) for i in range(3) for j in range(3, 6)], 11),
        ("3-prism", 6, [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 3), (1, 4), (2, 5)], 13),
        ("K4", 4, [(i, j) for i in range(4) for j in range(i + 1, 4)], 15),
    ]
    for name, n, edges, L0 in cases:
        m = len(edges)
        us, ys = [], []
        for j in range(m + 1):
            L = L0 + 2 * j
            u_j = q5_pow(PSI, 2 * L)
            Z_j = count_is_subdiv(n, edges, L)
            scale = q5_mul(q5_pow(SQ5, m), q5_pow(PSI, L * m))
            us.append(u_j)
            ys.append(q5_mul(scale, (Fraction(Z_j), Fraction(0))))
        u_t = q5_pow(PSI, 2)
        Q_t = (Fraction(0), Fraction(0))
        for j in range(m + 1):
            num = (Fraction(1), Fraction(0))
            den = (Fraction(1), Fraction(0))
            for i in range(m + 1):
                if i == j:
                    continue
                num = q5_mul(num, q5_sub(u_t, us[i]))
                den = q5_mul(den, q5_sub(us[j], us[i]))
            Q_t = q5_add(Q_t, q5_mul(ys[j], q5_div(num, den)))
        ans = q5_mul(Q_t, q5_div(q5_pow(PHI, m), q5_pow(SQ5, m)))
        assert ans[1] == 0 and ans[0].denominator == 1
        assert int(ans[0]) == count_is_subdiv(n, edges, 1), name

    # Verify parity-shift rerouting (all 4 subsets of 3 rays) is strictly induced in Z^2!
    rays = {
        "E": [(4, 0), (3, 0), (2, 0), (1, 0)],
        "W": [(-4, 0), (-3, 0), (-2, 0), (-1, 0), (0, 0), (1, 0)],
        "N": [(0, 4), (0, 3), (1, 3), (1, 2), (1, 1), (1, 0)],
        "S": [(0, -4), (0, -3), (1, -3), (1, -2), (1, -1), (1, 0)],
    }
    for skip in ["E", "W", "N", "S"]:
        used = [k for k in rays if k != skip]
        pts = set()
        allowed_edges = set()
        for k in used:
            path = rays[k]
            for i in range(len(path)):
                pts.add(path[i])
                if i + 1 < len(path):
                    assert abs(path[i][0] - path[i + 1][0]) + abs(path[i][1] - path[i + 1][1]) == 1
                    allowed_edges.add(frozenset([path[i], path[i + 1]]))
        for p in pts:
            for q in pts:
                if abs(p[0] - q[0]) + abs(p[1] - q[1]) == 1:
                    assert frozenset([p, q]) in allowed_edges, (skip, p, q)

    # Verify U-detour padding stays strictly induced for K=3 detours of heights (5, 5, 2)
    # Base segment: (0, 0) to (18, 0) with detour slots at x = 2, 6, 10
    heights = [5, 5, 2]
    path = [(0, 0), (1, 0)]
    for s_idx, h in enumerate(heights):
        x0 = 2 + 4 * s_idx
        if h == 0:
            path.extend([(x0, 0), (x0 + 1, 0), (x0 + 2, 0), (x0 + 3, 0)])
        else:
            path.append((x0, 0))
            for y in range(1, h + 1):
                path.append((x0, y))
            path.append((x0 + 1, h))
            for y in range(h, -1, -1):
                path.append((x0 + 2, y))
            path.append((x0 + 3, 0))
    path.extend([(14, 0), (15, 0), (16, 0)])
    assert len(path) - 1 == 16 + 2 * sum(heights)
    assert len(set(path)) == len(path)
    ae = {frozenset([path[i], path[i + 1]]) for i in range(len(path) - 1)}
    for p in path:
        for q in path:
            if abs(p[0] - q[0]) + abs(p[1] - q[1]) == 1:
                assert frozenset([p, q]) in ae
    # Check bound 2*K*H > L0 + 2m for small (l_max, m) >= (1, 1)
    for lmax in [1, 2, 5, 20]:
        for m in [1, 3, 10, 30]:
            S = 8 * lmax + 8 * m + 32
            K = (S - 8) // 4
            H = S // 2 - 4
            assert 2 * K * H > S * lmax + 4 + 2 * m
    print("CHECK 1 PASS: Exact Binet Q(sqrt(5)) interpolation (5 graphs), parity-shift (4/4), and U-detour padding verified.")


# ---------------- Check 2 & 3: 1-Euclidean exact bijection + 2-attribute lift ----------------
def build_1euc_grid(verts):
    n = len(verts)
    L = [z for z in verts if (z[0] + z[1]) % 2 == 0]
    R = [z for z in verts if (z[0] + z[1]) % 2 == 1]
    assert len(L) + len(R) == n
    S = 1000 * (7 ** (2 * n))
    R_rad = (6 * S) // 5
    assert 6 * S % 5 == 0
    delta = 10
    max_v = max(abs(z[0] - z[1]) for z in verts) if verts else 0
    Y0 = 100 * S * (1 + max_v)

    men, women = [], []
    pm, am, pw, aw = {}, {}, {}, {}
    for p, (i, j) in enumerate(L):
        Up = (i + j) * S
        Vp = Y0 + (i - j) * S
        ap = 100 * (7 ** p)
        m1, m2 = f"mL{p}", f"mL'{p}"
        w1, w2 = f"wL{p}", f"wL'{p}"
        men.extend([m1, m2])
        women.extend([w1, w2])
        aw[w1] = Up + ap
        aw[w2] = aw[w1] + delta
        pm[m1] = aw[w1] - 1
        pm[m2] = aw[w2] + 1
        pw[w1] = Vp + ap
        am[m2] = pw[w1] + 1
        am[m1] = pw[w1] + R_rad
        pw[w2] = am[m1] + 1

    for q, (i, j) in enumerate(R):
        Uq = (i + j) * S
        Vq = Y0 + (i - j) * S
        bq = 100 * (7 ** (n + q))
        m1, m2 = f"mR{q}", f"mR'{q}"
        w1, w2 = f"wR{q}", f"wR'{q}"
        men.extend([m1, m2])
        women.extend([w1, w2])
        pm[m1] = Uq - bq
        aw[w1] = pm[m1] + 1
        aw[w2] = pm[m1] + R_rad
        pm[m2] = aw[w2] + 1
        am[m1] = Vq - bq
        am[m2] = am[m1] + delta
        pw[w1] = am[m2] + 1
        pw[w2] = am[m1] - 1

    # Strict tie-freeness check!
    for m in men:
        ds = [abs(pm[m] - aw[w]) for w in women]
        assert len(ds) == len(set(ds)), f"Tie for man {m}"
    for w in women:
        ds = [abs(pw[w] - am[m]) for m in men]
        assert len(ds) == len(set(ds)), f"Tie for woman {w}"
    return men, women, pm, am, pw, aw


def count_all_sm_from_prefs(men, women, mp, wp):
    mr = {m: {w: r for r, w in enumerate(mp[m])} for m in men}
    wr = {w: {m: r for r, m in enumerate(wp[w])} for w in women}
    free = list(men)
    nxt = {m: 0 for m in men}
    wc = {}
    while free:
        m = free.pop()
        w = mp[m][nxt[m]]
        nxt[m] += 1
        if w not in wc:
            wc[w] = m
        elif wr[w][m] < wr[w][wc[w]]:
            free.append(wc[w])
            wc[w] = m
        else:
            free.append(m)
    m0 = tuple(sorted((m, next(w for w, mm in wc.items() if mm == m)) for m in men))
    seen = {m0}
    stk = [m0]
    while stk:
        mu = dict(stk.pop())
        wc = {w: m for m, w in mu.items()}
        nxm = {}
        for m in men:
            for r in range(mr[m][mu[m]] + 1, len(women)):
                w = mp[m][r]
                if wr[w][m] < wr[w][wc[w]]:
                    nxm[m] = wc[w]
                    break
        vis = {}
        for st in nxm:
            if st in vis:
                continue
            path = []
            cur = st
            while cur in nxm and cur not in vis:
                vis[cur] = st
                path.append(cur)
                cur = nxm[cur]
            if cur in path:
                cyc = path[path.index(cur):]
                mu2 = dict(mu)
                for i in range(len(cyc)):
                    mu2[cyc[i]] = mu[cyc[(i + 1) % len(cyc)]]
                mt = tuple(sorted(mu2.items()))
                if mt not in seen:
                    seen.add(mt)
                    stk.append(mt)
    return len(seen)


def count_is_grid(verts):
    L = [z for z in verts if (z[0] + z[1]) % 2 == 0]
    R = [z for z in verts if (z[0] + z[1]) % 2 == 1]
    adj = [0] * len(L)
    for p, u in enumerate(L):
        for q, v in enumerate(R):
            if abs(u[0] - v[0]) + abs(u[1] - v[1]) == 1:
                adj[p] |= (1 << q)
    cnt = 0
    for sl in range(1 << len(L)):
        forb = 0
        for p in range(len(L)):
            if (sl >> p) & 1:
                forb |= adj[p]
        cnt += (1 << (len(R) - forb.bit_count()))
    return cnt


def check_lemma2_and_lemma3():
    grids = [
        ("2x2", [(i, j) for i in range(2) for j in range(2)]),
        ("3x3", [(i, j) for i in range(3) for j in range(3)]),
        ("4x4", [(i, j) for i in range(4) for j in range(4)]),
    ]
    for name, verts in grids:
        men, women, pm, am, pw, aw = build_1euc_grid(verts)
        mp1 = {m: sorted(women, key=lambda w: abs(pm[m] - aw[w])) for m in men}
        wp1 = {w: sorted(men, key=lambda m: abs(pw[w] - am[m])) for w in women}
        sm = count_all_sm_from_prefs(men, women, mp1, wp1)
        is_cnt = count_is_grid(verts)
        assert sm == is_cnt, (name, sm, is_cnt)
        # Check Lemma 3: exact 2-attribute parabola lift preserves ALL preference lists identically!
        mp2 = {m: sorted(women, key=lambda w: -(2 * pm[m] * aw[w] - aw[w] * aw[w])) for m in men}
        wp2 = {w: sorted(men, key=lambda m: -(2 * pw[w] * am[m] - am[m] * am[m])) for w in women}
        assert mp1 == mp2 and wp1 == wp2
        print(f"CHECK 2/3 PASS: grid {name} ({len(men):2d}m,{len(women):2d}w): tie-free #SM(1-Euc) = #SM(2-attr) = #IS = {sm}")

    rng = random.Random(20261212)
    for t in range(15):
        g = 5 if t < 10 else 6
        all_v = [(i, j) for i in range(g) for j in range(g)]
        k = rng.randint(5, 14)
        verts = rng.sample(all_v, k)
        men, women, pm, am, pw, aw = build_1euc_grid(verts)
        mp1 = {m: sorted(women, key=lambda w: abs(pm[m] - aw[w])) for m in men}
        wp1 = {w: sorted(men, key=lambda m: abs(pw[w] - am[m])) for w in women}
        sm = count_all_sm_from_prefs(men, women, mp1, wp1)
        is_cnt = count_is_grid(verts)
        assert sm == is_cnt, (t, verts, sm, is_cnt)
    print("CHECK 2 PASS: 15/15 random induced subgraphs of 5x5 and 6x6 grids match tie-free #SM == #IS identically.")


if __name__ == "__main__":
    check_lemma1()
    check_lemma2_and_lemma3()
    print("ALL CHECKS PASSED (ZERO FLOATS).")
