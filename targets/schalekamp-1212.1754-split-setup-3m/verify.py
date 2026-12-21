"""Exact zero-float verification of P3 | s, split | sum C_j in P (O(n^4) algorithm over L0).

Verifies PROOF.md for arXiv:1212.1754v1 / J. Scheduling 18(2):119-129 (2015),
doi:10.1007/s10951-014-0370-4, using pure exact fractions.Fraction arithmetic
(zero floats, zero '/', '//', or '**' operators, stdlib only).
"""

from fractions import Fraction
import random

HALF = Fraction(1, 2)
THIRD = Fraction(1, 3)
QUARTER = Fraction(1, 4)
SIXTH = Fraction(1, 6)
EIGHTH = Fraction(1, 8)
THREE_FOURTHS = Fraction(3, 4)
FIVE_EIGHTHS = Fraction(5, 8)
FIVE_FOURTHS = Fraction(5, 4)
THREE_HALVES = Fraction(3, 2)
TWO_THIRDS = Fraction(2, 3)
ZERO = Fraction(0)
ONE = Fraction(1)
TWO = Fraction(2)


def sort3(a, b, c):
    if a > b:
        a, b = b, a
    if b > c:
        b, c = c, b
    if a > b:
        a, b = b, a
    return a, b, c


def step_greedy(t0, t1, t2, pj, k, s):
    """Apply one strictly feasible greedy balanced step on sorted (t0, t1, t2).
    Returns (C, nt0, nt1, nt2) or None if infeasible.
    """
    if k == 1:
        c = t0 + pj + s
        nt0, nt1, nt2 = sort3(c, t1, t2)
        return c, nt0, nt1, nt2
    if k == 2:
        if pj <= t1 - t0:
            return None
        c = HALF * (t0 + t1 + pj) + s
        nt0, nt1, nt2 = sort3(c, c, t2)
        return c, nt0, nt1, nt2
    if k == 3:
        if pj <= TWO * t2 - t0 - t1:
            return None
        c = THIRD * (t0 + t1 + t2 + pj) + s
        return c, c, c, c
    raise ValueError("k must be in {1, 2, 3}")


def build_and_verify_physical_schedule(p_sorted, s, ks):
    """Build explicit machine subsets M_j and part durations x_{i,j} > 0
    for greedy part-count sequence ks, verify every physical constraint,
    and return exact total completion time.
    """
    n = len(p_sorted)
    assert len(ks) == n
    loads = [ZERO, ZERO, ZERO]
    total_c = ZERO
    for j in range(n):
        pj = p_sorted[j]
        k = ks[j]
        order = sorted([0, 1, 2], key=lambda i: (loads[i], i))
        mj = order[:k]
        if k == 1:
            c = loads[mj[0]] + pj + s
        elif k == 2:
            c = HALF * (loads[mj[0]] + loads[mj[1]] + pj) + s
        else:
            c = THIRD * (loads[0] + loads[1] + loads[2] + pj) + s
        # Verify strict feasibility: x_{i,j} > 0 and sum x_{i,j} == pj
        x_sum = ZERO
        for i in mj:
            xij = c - loads[i] - s
            assert xij > ZERO, f"Non-positive part x_{i},{j}={xij}"
            x_sum += xij
            loads[i] = loads[i] + xij + s
            assert loads[i] == c
        assert x_sum == pj
        total_c += c
    return total_c


def solve_L0_O_n4(p_in, s_in):
    """Exact O(n^4) algorithm from Theorem 2 over L0 = 1^a (21)^b (221)^c 2^d 3^e."""
    p = sorted(Fraction(x) for x in p_in)
    s = Fraction(s_in)
    n = len(p)
    if n == 0:
        return ZERO, (0, 0, 0, 0, 0), []
    if s == ZERO:
        ks = [3] * n
        val = build_and_verify_physical_schedule(p, s, ks)
        return val, (0, 0, 0, 0, n), ks

    # Precompute weighted suffix sums P_suf[r] = sum_{h=r}^{n-1} (n - h) * p[h]
    p_suf = [ZERO] * (n + 1)
    for r in range(n - 1, -1, -1):
        p_suf[r] = p_suf[r + 1] + (n - r) * p[r]

    best_val = None
    best_tuple = None

    ta0, ta1, ta2, sa = ZERO, ZERO, ZERO, ZERO
    for a in range(n + 1):
        tb0, tb1, tb2, sb = ta0, ta1, ta2, sa
        b = 0
        while a + 2 * b <= n:
            tc0, tc1, tc2, sc = tb0, tb1, tb2, sb
            c = 0
            while a + 2 * b + 3 * c <= n:
                td0, td1, td2, sd = tc0, tc1, tc2, sc
                rem_start = a + 2 * b + 3 * c
                for d in range(n - rem_start + 1):
                    r = rem_start + d
                    e = n - r
                    if e == 0:
                        cand = sd
                        if best_val is None or cand < best_val:
                            best_val = cand
                            best_tuple = (a, b, c, d, 0)
                    else:
                        if p[r] > TWO * td2 - td0 - td1:
                            tail = (
                                THIRD * e * (td0 + td1 + td2)
                                + THIRD * p_suf[r]
                                + HALF * (e * (e + 1)) * s
                            )
                            cand = sd + tail
                            if best_val is None or cand < best_val:
                                best_val = cand
                                best_tuple = (a, b, c, d, e)
                    if r < n:
                        nxt = step_greedy(td0, td1, td2, p[r], 2, s)
                        if nxt is None:
                            break
                        cj, td0, td1, td2 = nxt
                        sd += cj
                # Advance one '221' block
                idx = a + 2 * b + 3 * c
                if idx + 3 > n:
                    break
                nxt1 = step_greedy(tc0, tc1, tc2, p[idx], 2, s)
                if nxt1 is None:
                    break
                c1, tc0, tc1, tc2 = nxt1
                nxt2 = step_greedy(tc0, tc1, tc2, p[idx + 1], 2, s)
                if nxt2 is None:
                    break
                c2, tc0, tc1, tc2 = nxt2
                c3, tc0, tc1, tc2 = step_greedy(tc0, tc1, tc2, p[idx + 2], 1, s)
                sc += c1 + c2 + c3
                c += 1
            # Advance one '21' block
            idx = a + 2 * b
            if idx + 2 > n:
                break
            nxt1 = step_greedy(tb0, tb1, tb2, p[idx], 2, s)
            if nxt1 is None:
                break
            c1, tb0, tb1, tb2 = nxt1
            c2, tb0, tb1, tb2 = step_greedy(tb0, tb1, tb2, p[idx + 1], 1, s)
            sb += c1 + c2
            b += 1
        # Advance one '1' job
        if a < n:
            c1, ta0, ta1, ta2 = step_greedy(ta0, ta1, ta2, p[a], 1, s)
            sa += c1

    a, b, c, d, e = best_tuple
    ks = [1] * a + [2, 1] * b + [2, 2, 1] * c + [2] * d + [3] * e
    chk = build_and_verify_physical_schedule(p, s, ks)
    assert chk == best_val
    return best_val, best_tuple, ks


SUBSETS = [(0,), (1,), (2,), (0, 1), (0, 2), (1, 2), (0, 1, 2)]
SUBSETS_12 = [(0,), (1,), (2,), (0, 1), (0, 2), (1, 2)]


def solve_all_7_subsets_exact(p_in, s_in, t_init=(ZERO, ZERO, ZERO), allow3=True, lam=ZERO, relaxed=False):
    """Exhaustive exact solver over ALL 7 (or 6) nonempty machine subsets per job."""
    p = sorted(Fraction(x) for x in p_in)
    s = Fraction(s_in)
    n = len(p)
    subs = SUBSETS if allow3 else SUBSETS_12
    best = None

    def dfs(j, t0, t1, t2, cost):
        nonlocal best
        if best is not None and cost >= best and not relaxed:
            return
        if j == n:
            if best is None or cost < best:
                best = cost
            return
        pj = p[j]
        ts = (t0, t1, t2)
        # Symmetry break on identical loads when relaxed=False? No, keep 100% unconstrained!
        for mj in subs:
            k = len(mj)
            sm = ZERO
            mx = ts[mj[0]]
            for i in mj:
                ti = ts[i]
                sm += ti
                if ti > mx:
                    mx = ti
            if not relaxed and sm + pj <= k * mx:
                continue
            if k == 1:
                c = sm + pj + s
            elif k == 2:
                c = HALF * (sm + pj) + s
            else:
                c = THIRD * (sm + pj) + s
            nt = [t0, t1, t2]
            for i in mj:
                nt[i] = c
            dfs(j + 1, nt[0], nt[1], nt[2], cost + c + lam * k * s)

    dfs(0, Fraction(t_init[0]), Fraction(t_init[1]), Fraction(t_init[2]), ZERO)
    return best


def solve_greedy_all_exact(p_in, s_in):
    """Exhaustive exact solver over ALL greedy {1,2,3}^n schedules (with tail pruning)."""
    p = sorted(Fraction(x) for x in p_in)
    s = Fraction(s_in)
    n = len(p)
    best = None

    def dfs(j, t0, t1, t2, cost):
        nonlocal best
        if best is not None and cost >= best:
            return
        if j == n:
            if best is None or cost < best:
                best = cost
            return
        pj = p[j]
        for k in (1, 2, 3):
            nxt = step_greedy(t0, t1, t2, pj, k, s)
            if nxt is not None:
                c, nt0, nt1, nt2 = nxt
                dfs(j + 1, nt0, nt1, nt2, cost + c)

    dfs(0, ZERO, ZERO, ZERO, ZERO)
    return best


def suite_1_primary_benchmarks():
    print("=== Suite 1: Primary-Source Benchmarks (arXiv:1212.1754v1) ===")
    # 1. Section 1 example (L83-113): p=(1,2,3,5,11,12), s=1 -> OPT = 40
    p1 = [1, 2, 3, 5, 11, 12]
    v_l0, tup, ks = solve_L0_O_n4(p1, 1)
    v_all7 = solve_all_7_subsets_exact(p1, 1)
    assert v_l0 == Fraction(40) and v_all7 == Fraction(40), (v_l0, v_all7)
    print(f"  Sec.1 p={p1}, s=1: OPT={v_l0} (all-7-subsets={v_all7}), ks={ks}, tuple={tup}")

    # 2. Section 3 example 1 (L257, L300-302): p=(3,10,10,10,10,50*5), s=7/10
    p2 = [3, 10, 10, 10, 10, 50, 50, 50, 50, 50]
    s2 = Fraction(7, 10)
    v2_l0, tup2, ks2 = solve_L0_O_n4(p2, s2)
    v2_gr = solve_greedy_all_exact(p2, s2)
    assert v2_l0 == v2_gr
    ks2_a = [1, 2, 1, 2, 2, 3, 3, 3, 3, 3]
    ks2_b = [1, 2, 2, 1, 2, 3, 3, 3, 3, 3]
    assert ks2 in (ks2_a, ks2_b)
    assert build_and_verify_physical_schedule([Fraction(x) for x in p2], s2, ks2_a) == v2_l0
    assert build_and_verify_physical_schedule([Fraction(x) for x in p2], s2, ks2_b) == v2_l0
    print(f"  Sec.3 ex1 (n=10, s=7/10): OPT={v2_l0} (greedy-all={v2_gr}), ks={ks2} (ties 121223^5 & 122123^5)")

    # 3. Section 3 example 2 (L304): p=(3,10,10,10,10,50*4), s=7/10
    p3 = [3, 10, 10, 10, 10, 50, 50, 50, 50]
    v3_l0, tup3, ks3 = solve_L0_O_n4(p3, s2)
    v3_gr = solve_greedy_all_exact(p3, s2)
    assert v3_l0 == v3_gr
    assert ks3 == [1, 2, 2, 2, 3, 3, 3, 3, 3]
    print(f"  Sec.3 ex2 (n=9,  s=7/10): OPT={v3_l0} (greedy-all={v3_gr}), ks={ks3}")
    print("  Suite 1 PASS")


def suite_2_all_7_subsets():
    print("=== Suite 2: Exhaustive All-7-Subsets Brute Force (n=0..6) ===")
    # Edge cases: n=0,1,2,3, s=0, ties, huge/tiny s, geometric, DOUBLE-TEST, Cantor subwindow
    edge_cases = [
        ([], 1),
        ([5], 0),
        ([5], 1),
        ([5], 100),
        ([1, 1], 1),
        ([1, 10], 1),
        ([1, 1, 1], 0),
        ([1, 1, 1], 1),
        ([1, 1, 1], Fraction(1, 10)),
        ([1, 1, 1], 10),
        ([10, 10, 10, 10], 1),
        ([1, 2, 4, 8], 1),
        ([1, 2, 4, 8, 16], Fraction(1, 2)),
        ([1, Fraction(3, 2), 2, 4, 4], 1),
        ([9, 10, 403, 404, 404], 608),
        ([10, 10, 10, 10, 10], Fraction(1, 2)),
        ([10, 10, 10, 10, 10, 10], Fraction(1, 3)),
        ([1, 1, 100, 100, 100, 100], 5),
        ([5, 5, 5, 50, 50, 50], Fraction(7, 10)),
    ]
    checked = 0
    for p, s in edge_cases:
        v_l0, _, _ = solve_L0_O_n4(p, s)
        v_all = solve_all_7_subsets_exact(p, s) if s > 0 else v_l0
        if s == 0:
            # Verify exact theoretical lower bound (1/3) sum (n-j) p_j
            ps = sorted(Fraction(x) for x in p)
            lb = THIRD * sum((len(ps) - j) * ps[j] for j in range(len(ps)))
            assert v_l0 == lb
        else:
            assert v_l0 == v_all, f"Mismatch on p={p}, s={s}: {v_l0} vs {v_all}"
        checked += 1

    # Random exact rational instances for n=4 (60) and n=5 (40)
    rng = random.Random(20261221)
    for n, count in ((4, 60), (5, 40)):
        for idx in range(count):
            mode = idx % 4
            if mode == 0:
                p = sorted(Fraction(rng.randint(1, 80), rng.randint(1, 5)) for _ in range(n))
                s = Fraction(rng.randint(1, 60), rng.randint(1, 5))
            elif mode == 1:
                p = [Fraction(20)] * n
                s = Fraction(rng.randint(1, 40), rng.randint(1, 10))
            elif mode == 2:
                k = rng.randint(1, n - 1)
                v1 = Fraction(rng.randint(1, 15))
                v2 = v1 * rng.randint(2, 12)
                p = [v1] * k + [v2] * (n - k)
                s = Fraction(rng.randint(1, 30), rng.randint(1, 5))
            else:
                p = [Fraction(1)]
                for _ in range(n - 1):
                    p.append(p[-1] * Fraction(rng.randint(10, 30), 10))
                s = Fraction(rng.randint(1, 50), 10)
            v_l0, _, _ = solve_L0_O_n4(p, s)
            v_all = solve_all_7_subsets_exact(p, s)
            assert v_l0 == v_all, f"ALL7 mismatch n={n} p={p} s={s}: {v_l0} vs {v_all}"
            checked += 1

    print(f"  Verified {checked} instances against exhaustive all-7-subsets brute force: 0 mismatches.")
    print("  Suite 2 PASS")


def suite_3_greedy_exhaustive():
    print("=== Suite 3: Exact Greedy Exhaustive Brute Force (n=7..11) ===")
    rng = random.Random(314159)
    checked = 0
    # Include Cantor K=1 (n=7) and DOUBLE-TEST (n=8) and phase-transition regimes!
    special = [
        ([9, 10, 403, 404, 404, 608, 608], 6080),
        ([9, 10, 403, 404, 404, 608, 608], 10),
        ([1, Fraction(3, 2), 2, 4, 4, Fraction(15, 2), 8, 16], 1),
        ([1, Fraction(3, 2), 2, 4, 4, Fraction(15, 2), 8, 16], 100),
        ([10, 10, 10, 10, 10, 10, 10, 10, 10, 10], Fraction(1, 2)),
        ([3, 10, 10, 10, 10, 10, 10, 50, 50, 50, 50], Fraction(7, 10)),
        ([10, 10, 10, 10, 10, 10, 100, 100, 100, 100, 100], 1),
    ]
    for p, s in special:
        v_l0, _, _ = solve_L0_O_n4(p, s)
        v_gr = solve_greedy_all_exact(p, s)
        assert v_l0 == v_gr, f"Special mismatch p={p} s={s}: {v_l0} vs {v_gr}"
        checked += 1

    for n, count in ((7, 30), (8, 25), (9, 15), (10, 10)):
        for idx in range(count):
            kind = idx % 5
            if kind == 0:
                p = sorted(Fraction(rng.randint(1, 100)) for _ in range(n))
                s = Fraction(rng.randint(1, 50), 2)
            elif kind == 1:
                p = sorted(Fraction(100 + rng.randint(0, 25)) for _ in range(n))
                s = Fraction(rng.randint(1, 20), 4)
            elif kind == 2:
                k = rng.randint(2, n - 2)
                p = [Fraction(10)] * k + [Fraction(10 * rng.randint(2, 10))] * (n - k)
                s = Fraction(rng.randint(1, 15), 5)
            elif kind == 3:
                k1 = rng.randint(1, n - 3)
                k2 = rng.randint(k1 + 1, n - 1)
                p = [Fraction(5)] * k1 + [Fraction(20)] * (k2 - k1) + [Fraction(100)] * (n - k2)
                s = Fraction(rng.randint(1, 15), 5)
            else:
                p = [Fraction(1)]
                for _ in range(n - 1):
                    p.append(p[-1] * Fraction(rng.randint(10, 22), 10))
                s = Fraction(rng.randint(1, 30), 5)
            v_l0, _, _ = solve_L0_O_n4(p, s)
            v_gr = solve_greedy_all_exact(p, s)
            assert v_l0 == v_gr, f"Greedy mismatch n={n} p={p} s={s}: {v_l0} vs {v_gr}"
            checked += 1

    print(f"  Verified {checked} instances (n=7..11) against exact greedy exhaustive search: 0 mismatches.")
    print("  Suite 3 PASS")


def vadd(a, b):
    return tuple(x + y for x, y in zip(a, b))


def vsub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def vscale(a, c):
    return tuple(x * c for x in a)


def suite_4_symbolic_identities():
    print("=== Suite 4: Exact Symbolic Linear-Functional Proof Identities ===")

    # --- A. Lemma 4 (Subcase 2c): 2112 vs A=1112 and B=1212 ---
    # Variables: (t0, t1, t2, p0, p1, p2, p3, s)
    e = [tuple(ONE if j == i else ZERO for j in range(8)) for i in range(8)]
    t0, t1, t2, p0, p1, p2, p3, s = e

    c0 = vadd(vscale(vadd(vadd(t0, t1), p0), HALF), s)
    c1 = vadd(vadd(t2, p1), s)
    c2 = vadd(vadd(c0, p2), s)
    c3 = vadd(vscale(vadd(vadd(c0, c1), p3), HALF), s)
    s_bad = vadd(vadd(c0, c1), vadd(c2, c3))
    t_bad = (c2, c3, c3)

    # A = 1112: (0), (1), (2), (0,1)
    ca0 = vadd(vadd(t0, p0), s)
    ca1 = vadd(vadd(t1, p1), s)
    ca2 = vadd(vadd(t2, p2), s)
    ca3 = vadd(vscale(vadd(vadd(ca0, ca1), p3), HALF), s)
    s_a = vadd(vadd(ca0, ca1), vadd(ca2, ca3))
    t_a = (ca2, ca3, ca3)

    # B = 1212: (0), (1,2), (1), (0,2)
    cb0 = vadd(vadd(t0, p0), s)
    cb1 = vadd(vscale(vadd(vadd(t1, t2), p1), HALF), s)
    cb2 = vadd(vadd(cb1, p2), s)
    cb3 = vadd(vscale(vadd(vadd(cb0, cb1), p3), HALF), s)
    s_b = vadd(vadd(cb0, cb1), vadd(cb2, cb3))
    t_b = (cb2, cb3, cb3)

    delta_a = vscale(vsub(c0, t2), HALF)
    delta_b = vscale(vadd(vsub(t2, t0), vsub(p1, p0)), QUARTER)

    assert vsub(s_a, s_bad) == vsub(delta_a, vscale(s, THREE_HALVES))
    assert vsub(t_a[0], t_bad[0]) == vscale(delta_a, -TWO)
    assert vsub(t_a[1], t_bad[1]) == vsub(delta_a, vscale(s, HALF))
    assert vsub(t_a[2], t_bad[2]) == vsub(delta_a, vscale(s, HALF))

    assert vsub(s_b, s_bad) == vscale(delta_b, -ONE)
    assert vsub(t_b[0], t_bad[0]) == vscale(delta_b, TWO)
    assert vsub(t_b[1], t_bad[1]) == vscale(delta_b, -ONE)
    assert vsub(t_b[2], t_bad[2]) == vscale(delta_b, -ONE)
    print("  Lemma 4 (2112 vs 1112 + 1212) exact symbolic identities: OK")

    # --- B. Lemma 2 (Subcases A2 & B3): exact convex-combination identities ---
    # Vars: (t0, t1, t2, p1, p2, s)
    f = [tuple(ONE if j == i else ZERO for j in range(6)) for i in range(6)]
    u0, u1, u2, q1, q2, sv = f

    # Subcase A2 (M1={0,2}, M2={1}):
    x1 = vadd(vscale(vadd(vadd(u0, u2), q1), HALF), sv)
    x2 = vadd(vadd(u1, q2), sv)
    sx0 = vadd(x1, x2)
    # A1: ({0,1}, {2})
    a1_1 = vadd(vscale(vadd(vadd(u0, u1), q1), HALF), sv)
    a1_2 = vadd(vadd(u2, q2), sv)
    dlt = vsub(u2, u1)
    assert vsub(vadd(a1_1, a1_2), sx0) == vscale(dlt, HALF)
    assert vsub(a1_1, x1) == vscale(dlt, -HALF)
    assert vsub(a1_2, x2) == dlt
    # A2: ({0}, {1,2})
    a2_1 = vadd(vadd(u0, q1), sv)
    a2_2 = vadd(vscale(vadd(vadd(u1, u2), q2), HALF), sv)
    gam = vscale(vadd(vsub(u1, u0), vsub(q2, q1)), HALF)
    assert vsub(vadd(a2_1, a2_2), sx0) == vscale(gam, -ONE)
    assert vsub(a2_2, x1) == gam
    assert vsub(a2_1, x2) == vscale(gam, -TWO)

    # Subcase A2 (M1={1,2}, M2={0}):
    y1 = vadd(vscale(vadd(vadd(u1, u2), q1), HALF), sv)
    y2 = vadd(vadd(u0, q2), sv)
    sy0 = vadd(y1, y2)
    dlt2 = vsub(u2, u0)
    gam2 = vscale(vsub(q2, q1), HALF)
    assert vsub(vadd(a1_1, a1_2), sy0) == vscale(dlt2, HALF)
    assert vsub(a1_1, y1) == vscale(dlt2, -HALF)
    assert vsub(a1_2, y2) == dlt2
    assert vsub(vadd(a2_1, a2_2), sy0) == vscale(gam2, -ONE)
    assert vsub(a2_2, y1) == gam2
    assert vsub(a2_1, y2) == vscale(gam2, -TWO)

    # Subcase B3 (M1={b}, M2={0,c}): use b=u2, c=u1, 0=u0
    z1 = vadd(vadd(u2, q1), sv)
    z2 = vadd(vscale(vadd(vadd(u0, u1), q2), HALF), sv)
    sz0 = vadd(z1, z2)
    b3_1 = vadd(vadd(u0, q1), sv)
    b3_2 = vadd(vscale(vadd(vadd(u2, u1), q2), HALF), sv)
    b3_3 = vadd(vscale(vadd(vadd(u0, u1), q1), HALF), sv)
    b3_4 = vadd(vadd(u2, q2), sv)
    dp = vsub(q2, q1)
    assert vsub(vadd(b3_1, b3_2), sz0) == vscale(dlt2, -HALF)
    assert vsub(b3_2, z2) == vscale(dlt2, HALF)
    assert vsub(b3_1, z1) == vscale(dlt2, -ONE)
    assert vsub(vadd(b3_3, b3_4), sz0) == vscale(dp, HALF)
    assert vsub(b3_3, z2) == vscale(dp, -HALF)
    assert vsub(b3_4, z1) == dp
    print("  Lemma 2 (Subcases A2 & B3) exact symbolic identities: OK")

    # --- C. Lemma 3 boundary identities ---
    # 122 vs 333 on (P,P,P) from (0,0,0), and 1112 vs 3333 on (8s,8s,8s,8s)
    p_eq = [Fraction(6), Fraction(6), Fraction(6)]
    assert build_and_verify_physical_schedule(p_eq, ONE, [1, 2, 2]) == Fraction(19)
    assert build_and_verify_physical_schedule(p_eq, ONE, [3, 3, 3]) == Fraction(18)
    p_8s = [Fraction(8), Fraction(8), Fraction(8), Fraction(8)]
    assert build_and_verify_physical_schedule(p_8s, ONE, [1, 1, 1, 2]) == Fraction(41)
    assert build_and_verify_physical_schedule(p_8s, ONE, [3, 3, 3, 3]) == Fraction(110, 3)
    print("  Lemma 3 boundary checks (122 vs 333, 1112 vs 3333): OK")

    # --- D. Lemmas 6 & 7: ALL 12 exact rational Farkas certificates ---
    # Vars: (D, p0, d1, d2, d3, s)
    g = [tuple(ONE if j == i else ZERO for j in range(6)) for i in range(6)]
    D, q0, d1, d2, d3, sv = g
    q1 = vadd(q0, d1)
    q2 = vadd(q1, d2)
    q3 = vadd(q2, d3)

    # Type H (0, D, D): p0 - D >= 0, p0/2 + s - D >= 0
    h_p0_D = vsub(q0, D)
    h_half_s_D = vsub(vadd(vscale(q0, HALF), sv), D)
    c0b = vadd(vscale(vadd(D, q0), HALF), sv)
    c1b = vadd(vadd(D, q1), sv)
    c2b = vadd(vadd(c0b, vscale(q2, HALF)), sv)
    sb_h = vadd(vadd(c0b, c1b), c2b)
    c0a = vadd(q0, sv)
    c1a = vadd(vadd(D, vscale(q1, HALF)), sv)
    delta_h = vsub(c1a, c0a)
    c2a0 = vadd(vadd(c1a, vscale(q2, HALF)), sv)
    c2a1 = vadd(vscale(vadd(vadd(c0a, c1a), q2), HALF), sv)
    sa0_h = vadd(vadd(c0a, c1a), c2a0)
    sa1_h = vadd(vadd(c0a, c1a), c2a1)

    # Step ordering & feasibility identities (Type H)
    assert vsub(c1b, c0b) == vadd(vscale(vadd(D, q0), HALF), d1)
    assert vsub(c2a0, c0a) == vadd(vadd(D, d1), vadd(vscale(d2, HALF), sv))
    assert vsub(q2, delta_h) == vadd(vadd(vscale(q0, HALF), vscale(d1, HALF)), vadd(d2, h_p0_D))
    assert vsub(c2a1, c1a) == vadd(
        vadd(vscale(q0, HALF), vscale(d1, QUARTER)),
        vadd(vscale(d2, HALF), vadd(vscale(sv, HALF), vscale(h_half_s_D, HALF))),
    )
    assert vsub(sb_h, sa0_h) == (ZERO,) * 6
    assert vsub(sb_h, sa1_h) == vscale(delta_h, HALF)
    assert vsub(c2a0, c2a1) == vscale(delta_h, HALF)

    # (Sb - Sa) - (a0 - b0) in all 4 branches (Type H)
    assert vsub(c2b, c0a) == vadd(vscale(vadd(D, vadd(d1, d2)), HALF), sv)
    assert vsub(c1b, c0a) == vadd(D, d1)
    assert vsub(vscale(delta_h, HALF), vsub(c1a, c2b)) == vadd(
        vadd(vscale(q0, QUARTER), vscale(d1, QUARTER)), vadd(vscale(d2, HALF), sv)
    )
    assert vsub(vscale(delta_h, HALF), vsub(c1a, c1b)) == vadd(
        vscale(D, HALF), vadd(vscale(q0, QUARTER), vscale(d1, THREE_FOURTHS))
    )
    # (Sb - Sa) - (b2 - a2) in both bad branches (Type H)
    assert vsub(c2a0, c1b) == vadd(vscale(d2, HALF), sv)
    assert vsub(c2a0, c2b) == vscale(vadd(D, d1), HALF)

    # Lemma 7 C3 > max(other 2) identities (Type H)
    c3b_h0 = vadd(vadd(c2b, q3), sv)
    c3b_h1 = vadd(vadd(c1b, q3), sv)
    c3a_h0 = vadd(vadd(c0a, q3), sv)
    c3a_h1 = vadd(vadd(c1a, q3), sv)
    assert vsub(c3b_h0, c1b) == vadd(
        vadd(vscale(q0, THREE_FOURTHS), vscale(d1, HALF)),
        vadd(vscale(d2, THREE_HALVES), vadd(d3, vadd(vscale(sv, THREE_HALVES), vscale(h_half_s_D, HALF)))),
    )
    assert vsub(c3b_h1, c2b) == vadd(vadd(vscale(D, HALF), q0), vadd(vscale(d1, THREE_HALVES), vadd(vscale(d2, HALF), d3)))
    assert vsub(c3a_h0, c2a0) == vadd(vscale(d2, HALF), vadd(d3, h_p0_D))
    assert vsub(c3a_h1, c2a1) == vadd(
        vadd(vscale(q0, HALF), vscale(d1, HALF)), vadd(vscale(d2, HALF), vadd(d3, vscale(delta_h, HALF)))
    )

    # Type L (0, 0, D): p0/2 - D >= 0
    l_half_D = vsub(vscale(q0, HALF), D)
    c0b_l = vadd(vscale(q0, HALF), sv)
    c1b_l = vadd(vadd(D, q1), sv)
    c2b_l = vadd(vadd(c0b_l, vscale(q2, HALF)), sv)
    sb_l = vadd(vadd(c0b_l, c1b_l), c2b_l)
    c0a_l = vadd(q0, sv)
    c1a_l = vadd(vscale(vadd(D, q1), HALF), sv)
    delta_l = vsub(c1a_l, c0a_l)
    c2a0_l = vadd(vadd(c1a_l, vscale(q2, HALF)), sv)
    c2a1_l = vadd(vscale(vadd(vadd(c0a_l, c1a_l), q2), HALF), sv)
    sa0_l = vadd(vadd(c0a_l, c1a_l), c2a0_l)
    sa1_l = vadd(vadd(c0a_l, c1a_l), c2a1_l)

    assert vsub(c0b_l, D) == vadd(sv, l_half_D)
    assert vsub(c1b_l, c0b_l) == vadd(D, vadd(vscale(q0, HALF), d1))
    assert vsub(c2a0_l, c0a_l) == vadd(vadd(vscale(D, HALF), d1), vadd(vscale(d2, HALF), sv))
    assert vsub(q2, delta_l) == vadd(
        vadd(vscale(q0, FIVE_FOURTHS), vscale(d1, HALF)), vadd(d2, vscale(l_half_D, HALF))
    )
    assert vsub(c2a1_l, c1a_l) == vadd(
        vadd(vscale(q0, FIVE_EIGHTHS), vscale(d1, QUARTER)),
        vadd(vscale(d2, HALF), vadd(sv, vscale(l_half_D, QUARTER))),
    )
    assert vsub(sb_l, sa0_l) == (ZERO,) * 6
    assert vsub(sb_l, sa1_l) == vscale(delta_l, HALF)

    # (Sb - Sa) - (a0 - b0) in all 4 branches (Type L)
    assert vsub(c2b_l, c0a_l) == vadd(vscale(vadd(d1, d2), HALF), sv)
    assert vsub(c1b_l, c0a_l) == vadd(D, d1)
    assert vsub(vscale(delta_l, HALF), vsub(c1a_l, c2b_l)) == vadd(
        vadd(vscale(q0, EIGHTH), vscale(d1, QUARTER)),
        vadd(vscale(d2, HALF), vadd(sv, vscale(l_half_D, QUARTER))),
    )
    assert vsub(vscale(delta_l, HALF), vsub(c1a_l, c1b_l)) == vadd(
        vscale(D, THREE_FOURTHS), vadd(vscale(q0, QUARTER), vscale(d1, THREE_FOURTHS))
    )

    # Lemma 7 C3 > max(other 2) identities (Type L)
    c3b_l0 = vadd(vadd(c2b_l, q3), sv)
    c3b_l1 = vadd(vadd(c1b_l, q3), sv)
    c3a_l0 = vadd(vadd(c0a_l, q3), sv)
    c3a_l1 = vadd(vadd(c1a_l, q3), sv)
    assert vsub(c3b_l0, c1b_l) == vadd(
        vadd(vscale(q0, HALF), vscale(d1, HALF)),
        vadd(vscale(d2, THREE_HALVES), vadd(d3, vadd(vscale(sv, TWO), l_half_D))),
    )
    assert vsub(c3b_l1, c2b_l) == vadd(vadd(D, q0), vadd(vscale(d1, THREE_HALVES), vadd(vscale(d2, HALF), d3)))
    assert vsub(c3a_l0, c2a0_l) == vadd(
        vadd(vscale(q0, THREE_FOURTHS), vscale(d2, HALF)), vadd(d3, vscale(l_half_D, HALF))
    )
    assert vsub(c3a_l1, c2a1_l) == vadd(
        vadd(vscale(D, QUARTER), vscale(q0, QUARTER)),
        vadd(vscale(d1, THREE_FOURTHS), vadd(vscale(d2, HALF), d3)),
    )
    print("  Lemmas 6 & 7 (all 12 Type H / Type L exact Farkas identities): OK")
    print("  Suite 4 PASS")


def suite_5_relaxation_concavity_and_disparity():
    print("=== Suite 5: Theorem 1 (Relaxation/Concavity) & Lemma 5 (Unit Disparity) ===")
    rng = random.Random(55555)
    # 1. Exact relaxation F* == F_tilde and concavity/Schur-concavity (n=4, all-7-subsets)
    for tr in range(25):
        p = sorted(Fraction(rng.randint(1, 40)) for _ in range(4))
        s = Fraction(rng.randint(1, 30), 2)
        allow3 = (tr % 2 == 0)
        lam = ZERO if allow3 else Fraction(rng.randint(0, 15))
        a = (ZERO, Fraction(rng.randint(0, 20)), Fraction(rng.randint(20, 40)))
        b = (Fraction(rng.randint(0, 10)), Fraction(rng.randint(10, 30)), Fraction(rng.randint(30, 50)))
        mid = tuple(HALF * (a[i] + b[i]) for i in range(3))
        fa = solve_all_7_subsets_exact(p, s, a, allow3=allow3, lam=lam, relaxed=False)
        fa_rel = solve_all_7_subsets_exact(p, s, a, allow3=allow3, lam=lam, relaxed=True)
        assert fa == fa_rel, f"Relaxation mismatch: {fa} vs {fa_rel}"
        fb = solve_all_7_subsets_exact(p, s, b, allow3=allow3, lam=lam, relaxed=False)
        fm = solve_all_7_subsets_exact(p, s, mid, allow3=allow3, lam=lam, relaxed=False)
        assert fm >= HALF * (fa + fb), f"Concavity fail: {fm} < {(fa+fb)*HALF}"
        # Explicit Schur-concavity / weak sub-majorization check: a_s majorizes b_maj, weakly sub-majorizes b_weak
        a_s = sort3(a[0], a[1], a[2])
        transfer = QUARTER * (a_s[2] - a_s[0])
        b_maj = sort3(a_s[0] + transfer, a_s[1], a_s[2] - transfer)
        b_weak = (b_maj[0], b_maj[1], b_maj[2] + Fraction(rng.randint(1, 7)))
        fb_maj = solve_all_7_subsets_exact(p, s, b_maj, allow3=allow3, lam=lam, relaxed=False)
        fb_weak = solve_all_7_subsets_exact(p, s, b_weak, allow3=allow3, lam=lam, relaxed=False)
        assert fa <= fb_maj <= fb_weak, f"Schur-concavity fail: {fa}, {fb_maj}, {fb_weak}"

    # 2. Lemma 5 unit-disparity bound W2 <= W1 <= W0 <= W2 + 1 on exact Fraction instances
    def check_disparity(p, s, lam, t_init):
        n = len(p)
        best_cost = None
        best_opt_W = []

        def dfs(j, t0, t1, t2, w0, w1, w2, cost, sum_w, seen2, prev1):
            nonlocal best_cost, best_opt_W
            if j == n:
                if best_cost is None or cost < best_cost:
                    best_cost = cost
                    best_opt_W = [sum_w]
                elif cost == best_cost:
                    best_opt_W.append(sum_w)
                return
            ts = (t0, t1, t2)
            ws = (w0, w1, w2)
            # Consider all greedy tie-break orderings
            ord_idx = sorted([0, 1, 2], key=lambda i: ts[i])
            pj = p[j]
            # k=1 on any min-load machine
            min_val = ts[ord_idx[0]]
            for a_i in ord_idx:
                if ts[a_i] > min_val:
                    break
                if seen2 and prev1:
                    continue
                nc = ts[a_i] + pj + s
                nw = ws[a_i]
                nsum = vadd(sum_w, nw)
                nt = [t0, t1, t2]
                nt[a_i] = nc
                dfs(j + 1, nt[0], nt[1], nt[2], w0, w1, w2, cost + nc + lam * s, nsum, seen2, True)
            # k=2 on any greedy pair of 2 least-loaded machines
            for i1 in range(3):
                for i2 in range(i1 + 1, 3):
                    other = 3 - i1 - i2
                    if max(ts[i1], ts[i2]) > ts[other]:
                        continue
                    if pj <= abs(ts[i1] - ts[i2]):
                        continue
                    nc = HALF * (ts[i1] + ts[i2] + pj) + s
                    nw = vscale(vadd(ws[i1], ws[i2]), HALF)
                    nsum = vadd(sum_w, nw)
                    nt = [t0, t1, t2]
                    nt[i1] = nc
                    nt[i2] = nc
                    nws = [w0, w1, w2]
                    nws[i1] = nw
                    nws[i2] = nw
                    dfs(j + 1, nt[0], nt[1], nt[2], nws[0], nws[1], nws[2], cost + nc + TWO * lam * s, nsum, True, False)

        e0 = (ONE, ZERO, ZERO)
        e1 = (ZERO, ONE, ZERO)
        e2 = (ZERO, ZERO, ONE)
        dfs(0, t_init[0], t_init[1], t_init[2], e0, e1, e2, ZERO, (ZERO, ZERO, ZERO), False, False)
        # Check that AT LEAST ONE optimal greedy no-211 schedule has W2 <= W1 <= W0 <= W2 + 1
        found = False
        for w in best_opt_W:
            if w[2] <= w[1] <= w[0] <= w[2] + ONE:
                found = True
                break
        assert found, f"Disparity bound failed on p={p}, s={s}, lam={lam}, t={t_init}: {best_opt_W}"

    for tr in range(40):
        p = sorted(Fraction(rng.randint(1, 50)) for _ in range(5))
        s = Fraction(rng.randint(1, 40), 2)
        lam = Fraction(rng.randint(0, 20))
        t0 = ZERO if tr % 3 == 0 else Fraction(rng.randint(1, 25), 2)
        gap = Fraction(rng.randint(0, int((p[0] + s).numerator)), (p[0] + s).denominator)
        if gap > p[0] + s:
            gap = p[0] + s
        if tr % 4 == 0:
            t1, t2 = t0, t0
        elif tr % 2 == 0:
            t1, t2 = t0 + HALF * gap, t0 + gap
        else:
            t1, t2 = t0, t0 + gap
        check_disparity(p, s, lam, (t0, t1, t2))
    # Explicit tie-edge tests: t=(0, 0, 11) and equal-load non-zero t=(5, 5, 5)
    check_disparity([Fraction(10), Fraction(10)], ONE, ZERO, (ZERO, ZERO, Fraction(11)))
    check_disparity([Fraction(3), Fraction(5), Fraction(5), Fraction(9)], Fraction(3, 2), Fraction(2), (Fraction(5), Fraction(5), Fraction(5)))
    print("  Verified 25 exact relaxation/concavity/Schur-concavity + 42 exact unit-disparity instances: 0 failures.")
    print("  Suite 5 PASS")


def main():
    suite_1_primary_benchmarks()
    suite_2_all_7_subsets()
    suite_3_greedy_exhaustive()
    suite_4_symbolic_identities()
    suite_5_relaxation_concavity_and_disparity()
    print("\nALL SUITES PASS")


if __name__ == "__main__":
    main()
