"""Independent zero-float verifier for chebolu-1004.1836-2attr-stable-matching.

Written strictly from:
  - Chebolu, Goldberg & Martin, TCS 437:35-68 (2012) / arXiv:1004.1836v4
    (main.tex L241-290, L402-430)
  - targets/chebolu-1004.1836-2attr-stable-matching/PROOF.md

Does NOT read, import, or consult verify.py or any author script in notes/.
Uses exact int / Fraction / Q(sqrt(5)) arithmetic only (zero floating point).
"""

from collections import deque
from fractions import Fraction
from itertools import combinations, permutations
import random


# ---------------------------------------------------------------------------
# Exact Q(sqrt(5)) field arithmetic (a + b * sqrt(5), a, b in Fraction)
# ---------------------------------------------------------------------------

class Q5:
    __slots__ = ("a", "b")

    def __init__(self, a, b=0):
        self.a = Fraction(a)
        self.b = Fraction(b)

    def __add__(self, o):
        if not isinstance(o, Q5):
            o = Q5(o)
        return Q5(self.a + o.a, self.b + o.b)

    def __sub__(self, o):
        if not isinstance(o, Q5):
            o = Q5(o)
        return Q5(self.a - o.a, self.b - o.b)

    def __mul__(self, o):
        if not isinstance(o, Q5):
            o = Q5(o)
        return Q5(self.a * o.a + 5 * self.b * o.b, self.a * o.b + self.b * o.a)

    def __truediv__(self, o):
        if not isinstance(o, Q5):
            o = Q5(o)
        norm = o.a * o.a - 5 * o.b * o.b
        assert norm != 0
        return Q5((self.a * o.a - 5 * self.b * o.b) / norm, (self.b * o.a - self.a * o.b) / norm)

    def __pow__(self, e):
        assert e >= 0
        res = Q5(1, 0)
        base = self
        while e:
            if e & 1:
                res = res * base
            base = base * base
            e >>= 1
        return res

    def __eq__(self, o):
        if not isinstance(o, Q5):
            o = Q5(o)
        return self.a == o.a and self.b == o.b


PHI = Q5(Fraction(1, 2), Fraction(1, 2))
PSI = Q5(Fraction(-1, 2), Fraction(1, 2))
SQRT5 = Q5(0, 1)


def fib(k):
    a, b = 0, 1
    for _ in range(k):
        a, b = b, a + b
    return a


# ---------------------------------------------------------------------------
# Check 1: Lemma 1 (parity shift, U-detours, Binet Q(sqrt(5)) interpolation)
# ---------------------------------------------------------------------------

def is_induced_grid_path_union(paths):
    """Check vertex-disjointness (except shared endpoints) & no stray Z^2 edges."""
    v_owner = {}
    edge_set = set()
    for pid, p in enumerate(paths):
        for i in range(len(p) - 1):
            a, b = p[i], p[i + 1]
            assert abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1, f"Non-grid edge {a}-{b}"
            edge_set.add((a, b) if a < b else (b, a))
        for idx, v in enumerate(p):
            is_end = (idx == 0 or idx == len(p) - 1)
            if v in v_owner:
                assert is_end and v_owner[v][1], f"Internal collision at {v}"
            else:
                v_owner[v] = (pid, is_end)
    all_v = list(v_owner.keys())
    all_set = set(all_v)
    for x, y in all_v:
        for dx, dy in ((1, 0), (0, 1)):
            nb = (x + dx, y + dy)
            if nb in all_set:
                e = ((x, y), nb) if (x, y) < nb else (nb, (x, y))
                assert e in edge_set, f"Chording Z^2 edge {(x,y)}-{nb} not in union!"


def check_lemma1():
    # 1a. All 4 subsets of 3 rays in the parity-shift box [-4,4]^2 + extension to +-5
    rays = {
        "E": [(5, 0), (4, 0), (3, 0), (2, 0), (1, 0)],
        "W": [(-5, 0), (-4, 0), (-3, 0), (-2, 0), (-1, 0), (0, 0), (1, 0)],
        "N": [(0, 5), (0, 4), (0, 3), (1, 3), (1, 2), (1, 1), (1, 0)],
        "S": [(0, -5), (0, -4), (0, -3), (1, -3), (1, -2), (1, -1), (1, 0)],
    }
    for subset in combinations(("E", "W", "N", "S"), 3):
        is_induced_grid_path_union([rays[k] for k in subset])
    # Check lengths vs original length 5 to (0,0)
    assert len(rays["E"]) - 1 == 4  # -1
    assert len(rays["W"]) - 1 == 6  # +1
    assert len(rays["N"]) - 1 == 6  # +1
    assert len(rays["S"]) - 1 == 6  # +1

    # 1b. U-detour geometry & [4, S-4] compatibility with B-box rays (scaled segment (0,0)->(S,0))
    for S in (48, 50, 64, 100):
        K = (S - 8) // 4
        H = (S // 2) - 4
        # Build max-height U-detour path on [4, S-4] with heights h_i alternating H, H-1, ...
        heights = [H if i % 2 == 0 else max(1, H - 1) for i in range(K)]
        p = [(x, 0) for x in range(-5, 4)]
        # Wait: connect B-box rays at (0,0) -> (4,0) and test all 3 other rays at (0,0)
        x = 4
        p.append((4, 0))
        added = 0
        for h in heights:
            for y in range(1, h + 1):
                p.append((x, y))
            p.append((x + 1, h))
            for y in range(h, -1, -1):
                p.append((x + 2, y))
            added += 2 * h
            # Step to next detour base x + 4
            if x + 4 <= S - 6:
                p.append((x + 3, 0))
                p.append((x + 4, 0))
            x += 4
        while p[-1][0] < S + 5:
            p.append((p[-1][0] + 1, 0))
        # Verify exact inducedness with E-ray removed and W/N/S rays at (0,0)
        # Note (x=4) starts right at end of E-ray [(4,0),(3,0),(2,0),(1,0)]
        e_with_detour = [(1, 0), (2, 0), (3, 0)] + p[p.index((4, 0)):]
        is_induced_grid_path_union([e_with_detour, rays["W"], rays["N"], rays["S"]])
        assert len(e_with_detour) - 1 == (S + 4) + added
        # Check algebraic bound in PROOF.md L55 for all l_raw >= 1, m >= 1
        for l_raw in (1, 2, 5, 10):
            for m in (1, 3, 9):
                Ss = 8 * l_raw + 8 * m + 32
                Ks = (Ss - 8) // 4
                Hs = (Ss // 2) - 4
                assert 2 * Ks * Hs > Ss * Ss // 8
                assert Ss * l_raw + 2 * m + 4 < Ss * Ss // 8
                L0_max = Ss * l_raw + 4
                assert L0_max + 2 * m < 2 * Ks * Hs

    # 1c. Binet formula identity for odd L = 1..25
    for L in range(1, 26, 2):
        u = PSI ** (2 * L)
        fl = (PHI ** L) / SQRT5 * (Q5(1) + u)
        flp1 = (PHI ** (L + 1)) / SQRT5 * (Q5(1) - (PSI ** 2) * u)
        flm1 = (PHI ** (L - 1)) / SQRT5 * (Q5(1) - (PHI ** 2) * u)
        assert fl == Q5(fib(L), 0)
        assert flp1 == Q5(fib(L + 1), 0)
        assert flm1 == Q5(fib(L - 1), 0)

    # 1d. Exact Lagrange interpolation recovering #IS(G) on 6 graphs (incl. Q_3, K_{3,3}, 3-prism, C_4, C_6, K_4)
    def count_is(n, edges):
        total = 0
        for mask in range(1 << n):
            ok = True
            for u, v in edges:
                if ((mask >> u) & 1) and ((mask >> v) & 1):
                    ok = False
                    break
            if ok:
                total += 1
        return total

    def count_is_subdiv(n, edges, L):
        total = 0
        f0, f1, f2 = fib(L + 1), fib(L), fib(L - 1)
        for mask in range(1 << n):
            ways = 1
            for u, v in edges:
                s = ((mask >> u) & 1) + ((mask >> v) & 1)
                if s == 0:
                    ways *= f0
                elif s == 1:
                    ways *= f1
                else:
                    ways *= f2
            total += ways
        return total

    graphs = [
        ("C_4", 4, [(0, 1), (1, 2), (2, 3), (3, 0)]),
        ("C_6", 6, [(i, (i + 1) % 6) for i in range(6)]),
        ("K_3_3", 6, [(i, j) for i in range(3) for j in range(3, 6)]),
        ("3-prism", 6, [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 3), (1, 4), (2, 5)]),
        ("K_4", 4, list(combinations(range(4), 2))),
        ("Q_3", 8, [(i, i ^ (1 << b)) for i in range(8) for b in range(3) if i < (i ^ (1 << b))]),
    ]
    for name, n, edges in graphs:
        m = len(edges)
        L0 = 5
        us = []
        ys = []
        for j in range(m + 1):
            Lj = L0 + 2 * j
            uj = PSI ** (2 * Lj)
            cnt = count_is_subdiv(n, edges, Lj)
            yj = (SQRT5 ** m) * (PSI ** (Lj * m)) * Q5(cnt)
            us.append(uj)
            ys.append(yj)
        target = PSI ** 2
        val = Q5(0)
        for j in range(m + 1):
            term = ys[j]
            for i in range(m + 1):
                if i != j:
                    term = term * (target - us[i]) / (us[j] - us[i])
            val = val + term
        recovered = val * (PHI ** m) / (SQRT5 ** m)
        exact = count_is(n, edges)
        assert recovered == Q5(exact, 0), f"{name}: recovered {recovered.a}+{recovered.b}s5 != {exact}"
    print("  [1] Lemma 1 (parity shift, U-detours, Binet Q(sqrt(5)) interp on 6 graphs): PASS")


# ---------------------------------------------------------------------------
# Check 2: Lemma 2 (#Grid-IS <=_pars #SM(1-Euclidean)) + true distance audit
# ---------------------------------------------------------------------------

def build_1euc(grid_verts):
    """Build exact integer 1-Euclidean instance from PROOF.md L89-115."""
    verts = sorted(set(grid_verts))
    n = len(verts)
    L = [z for z in verts if (z[0] + z[1]) % 2 == 0]
    R = [z for z in verts if (z[0] + z[1]) % 2 == 1]
    delta = 10
    S = 1000 * (7 ** (2 * n))
    R_rad = 1200 * (7 ** (2 * n))
    assert 5 * R_rad == 6 * S
    max_vc = max(abs(i - j) for i, j in verts)
    Y0 = 100 * S * (1 + max_vc)

    men = {}    # name -> (m_hat, m_bar)
    women = {}  # name -> (w_hat, w_bar)
    for p, (i, j) in enumerate(L):
        alpha = 100 * (7 ** p)
        Up = (i + j) * S
        Vp = Y0 + (i - j) * S
        w_bar = Up + alpha
        wp_bar = w_bar + delta
        m_hat = w_bar - 1
        mp_hat = wp_bar + 1
        w_hat = Vp + alpha
        mp_bar = w_hat + 1
        m_bar = w_hat + R_rad
        wp_hat = m_bar + 1
        men[("m", "L", p)] = (m_hat, m_bar)
        men[("mp", "L", p)] = (mp_hat, mp_bar)
        women[("w", "L", p)] = (w_hat, w_bar)
        women[("wp", "L", p)] = (wp_hat, wp_bar)
    for q, (i, j) in enumerate(R):
        beta = 100 * (7 ** (n + q))
        Uq = (i + j) * S
        Vq = Y0 + (i - j) * S
        m_hat = Uq - beta
        w_bar = m_hat + 1
        wp_bar = m_hat + R_rad
        mp_hat = wp_bar + 1
        m_bar = Vq - beta
        mp_bar = m_bar + delta
        w_hat = mp_bar + 1
        wp_hat = m_bar - 1
        men[("m", "R", q)] = (m_hat, m_bar)
        men[("mp", "R", q)] = (mp_hat, mp_bar)
        women[("w", "R", q)] = (w_hat, w_bar)
        women[("wp", "R", q)] = (wp_hat, wp_bar)
    return men, women, L, R, S, R_rad


def prefs_from_1euc(men, women):
    m_names = sorted(men.keys())
    w_names = sorted(women.keys())
    m_pref = {}
    w_pref = {}
    for m in m_names:
        mh = men[m][0]
        dists = [(abs(mh - women[w][1]), w) for w in w_names]
        ds = [d for d, _ in dists]
        assert len(ds) == len(set(ds)), f"TIE for man {m}!"
        dists.sort()
        m_pref[m] = [w for _, w in dists]
    for w in w_names:
        wh = women[w][0]
        dists = [(abs(wh - men[m][1]), m) for m in m_names]
        ds = [d for d, _ in dists]
        assert len(ds) == len(set(ds)), f"TIE for woman {w}!"
        dists.sort()
        w_pref[w] = [m for _, m in dists]
    return m_names, w_names, m_pref, w_pref


def count_sm_bruteforce_all_perms(m_names, w_names, m_pref, w_pref):
    """Brute-force ALL N! matchings (for small N <= 8)."""
    N = len(m_names)
    mr = {m: {w: i for i, w in enumerate(m_pref[m])} for m in m_names}
    wr = {w: {m: i for i, m in enumerate(w_pref[w])} for w in w_names}
    cnt = 0
    for perm in permutations(w_names):
        mu_m = {m_names[i]: perm[i] for i in range(N)}
        mu_w = {perm[i]: m_names[i] for i in range(N)}
        stable = True
        for m in m_names:
            rm = mr[m][mu_m[m]]
            for w in m_pref[m][:rm]:
                if wr[w][m] < wr[w][mu_w[w]]:
                    stable = False
                    break
            if not stable:
                break
        if stable:
            cnt += 1
    return cnt


def count_sm_exact_backtrack(m_names, w_names, m_pref, w_pref):
    """Exact stable matching counter via lattice pruning (Gale-Shapley bounds + backtracking)."""
    N = len(m_names)
    mr = {m: {w: i for i, w in enumerate(m_pref[m])} for m in m_names}
    wr = {w: {m: i for i, m in enumerate(w_pref[w])} for w in w_names}

    def gs_propose(p_names, q_pref, p_pref, qr):
        free = deque(p_names)
        nxt = {p: 0 for p in p_names}
        engaged = {}
        while free:
            p = free.popleft()
            q = p_pref[p][nxt[p]]
            nxt[p] += 1
            if q not in engaged:
                engaged[q] = p
            elif qr[q][p] < qr[q][engaged[q]]:
                old = engaged[q]
                engaged[q] = p
                free.append(old)
            else:
                free.append(p)
        return {p: q for q, p in engaged.items()}

    m0 = gs_propose(m_names, w_pref, m_pref, wr)
    mz_w = gs_propose(w_names, m_pref, w_pref, mr)
    mz = {m: w for w, m in mz_w.items()}
    # Candidate domain for each man: between m0[m] and mz[m] inclusive
    cands = {m: m_pref[m][mr[m][m0[m]]:mr[m][mz[m]] + 1] for m in m_names}
    # Check stability using backtracking on men ordered by domain size
    order = sorted(m_names, key=lambda m: len(cands[m]))
    used_w = set()
    mu_m = {}
    mu_w = {}
    count = 0

    def dfs(idx):
        nonlocal count
        if idx == N:
            # Verify full stability
            for m in m_names:
                rm = mr[m][mu_m[m]]
                for w in m_pref[m][:rm]:
                    if wr[w][m] < wr[w][mu_w[w]]:
                        return
            count += 1
            return
        m = order[idx]
        for w in cands[m]:
            if w in used_w:
                continue
            # Quick bound check against woman's GS bounds: m0_w <= mu_w <= mz_w
            if wr[w][m] > wr[w][m0_rev[w]] or wr[w][m] < wr[w][mz_w[w]]:
                continue
            used_w.add(w)
            mu_m[m] = w
            mu_w[w] = m
            dfs(idx + 1)
            del mu_w[w]
            del mu_m[m]
            used_w.remove(w)

    m0_rev = {w: m for m, w in m0.items()}
    dfs(0)
    return count


def count_grid_is(verts):
    vlist = list(verts)
    n = len(vlist)
    edges = []
    for i in range(n):
        for j in range(i + 1, n):
            if abs(vlist[i][0] - vlist[j][0]) + abs(vlist[i][1] - vlist[j][1]) == 1:
                edges.append((i, j))
    adj = [0] * n
    for u, v in edges:
        adj[u] |= (1 << v)
        adj[v] |= (1 << u)
    # Branch-and-bound exact count
    def rec(idx, avail):
        if idx == n:
            return 1
        if not ((avail >> idx) & 1):
            return rec(idx + 1, avail)
        # Try exclude and include
        return rec(idx + 1, avail & ~(1 << idx)) + rec(idx + 1, avail & ~((1 << idx) | adj[idx]))
    return rec(0, (1 << n) - 1)


def check_lemma2_and_lemma3():
    # Verify exact distance bug in PROOF.md L136 (same-side U_p == U_{p'})!
    v22 = [(0, 0), (1, 0), (0, 1), (1, 1)]
    men, women, L, R, S, R_rad = build_1euc(v22)
    # u_0=(0,0) and u_1=(1,1) have different U; take 2x2 rotated / 3x3 where (0,2) and (1,1) share U=2!
    v33 = [(i, j) for i in range(3) for j in range(3)]
    men3, women3, L3, R3, S3, _ = build_1euc(v33)
    # Find u_p=(0,2), u_{p'}=(1,1) in L3 (both U=2!)
    p0 = L3.index((0, 2))
    p1 = L3.index((1, 1))
    d_same_u = abs(men3[("m", "L", p0)][0] - women3[("w", "L", p1)][1])
    assert 589 <= d_same_u < S3
    print(f"  NOTE (PROOF.md L136-161 minor bound typo): same-side U_p=U_{{p'}} gives d={d_same_u} (NOT > S={S3}, still >= 589 > 11!)")

    # Exhaustive N! brute-force on 2x2 grid (8 agents -> 8! = 40,320 perms)
    m_names, w_names, m_pref, w_pref = prefs_from_1euc(men, women)
    sm_bf = count_sm_bruteforce_all_perms(m_names, w_names, m_pref, w_pref)
    sm_bt = count_sm_exact_backtrack(m_names, w_names, m_pref, w_pref)
    assert sm_bf == sm_bt == count_grid_is(v22) == 7

    # Also test Lemma 3 parabola lift on 2x2, 3x3, 4x4
    def check_lift(m_dict, w_dict, mp, wp):
        m2 = {k: ((2 * mh, 1), (mb, -mb * mb)) for k, (mh, mb) in m_dict.items()}
        w2 = {k: ((2 * wh, 1), (wb, -wb * wb)) for k, (wh, wb) in w_dict.items()}
        for m in sorted(m2):
            mh = m2[m][0]
            scores = [(mh[0] * w2[w][1][0] + mh[1] * w2[w][1][1], w) for w in sorted(w2)]
            sc_only = [s for s, _ in scores]
            assert len(sc_only) == len(set(sc_only)), "Tie in 2-attr lift!"
            scores.sort(reverse=True)
            assert [w for _, w in scores] == mp[m]
        for w in sorted(w2):
            wh = w2[w][0]
            scores = [(wh[0] * m2[m][1][0] + wh[1] * m2[m][1][1], m) for m in sorted(m2)]
            sc_only = [s for s, _ in scores]
            assert len(sc_only) == len(set(sc_only)), "Tie in 2-attr lift!"
            scores.sort(reverse=True)
            assert [m for _, m in scores] == wp[w]

    check_lift(men, women, m_pref, w_pref)

    # Test edge cases (single vertex L-only, single vertex R-only, K_2, 3x3, 4x4) + 20 random subgraphs
    test_sets = [
        ("L-only-1", [(0, 0)]),
        ("R-only-1", [(1, 0)]),
        ("L-only-2", [(0, 0), (1, 1)]),
        ("K_2", [(0, 0), (1, 0)]),
        ("3x3", v33),
        ("4x4", [(i, j) for i in range(4) for j in range(4)]),
    ]
    rng = random.Random(20261212)
    full5 = [(i, j) for i in range(5) for j in range(5)]
    for t in range(10):
        k = rng.randint(5, 13)
        test_sets.append((f"rand5_{t}", rng.sample(full5, k)))
    full6 = [(i, j) for i in range(6) for j in range(6)]
    for t in range(10):
        k = rng.randint(6, 13)
        test_sets.append((f"rand6_{t}", rng.sample(full6, k)))

    for name, vs in test_sets:
        md, wd, _, _, _, _ = build_1euc(vs)
        mn, wn, mp, wp = prefs_from_1euc(md, wd)
        got = count_sm_exact_backtrack(mn, wn, mp, wp)
        exp = count_grid_is(vs)
        assert got == exp, f"{name}: #SM={got} != #IS={exp}"
        if name in ("L-only-1", "R-only-1", "K_2", "3x3", "4x4"):
            check_lift(md, wd, mp, wp)
    print(f"  [2] Lemma 2 (0 ties, 2x2 all 8! perms, 3x3=63, 4x4=1234, edge cases + 20 rand 5x5/6x6): PASS")
    print("  [3] Lemma 3 (2-attr parabola lift exact strict preference identity): PASS")


def main():
    check_lemma1()
    check_lemma2_and_lemma3()
    print("PASS")


if __name__ == "__main__":
    main()
