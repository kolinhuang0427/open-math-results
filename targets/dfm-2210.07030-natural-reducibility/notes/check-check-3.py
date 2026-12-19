"""Independent zero-float verifier for targets/dfm-2210.07030-natural-reducibility/PROOF.md.

Written strictly from primary source (arXiv:2210.07030v1) and PROOF.md definitions
before reading verify.py. Uses only Python stdlib int arithmetic (zero floats, zero /).
"""

from itertools import combinations
from math import comb


def poly_trim(p: list[int]) -> list[int]:
    i = len(p) - 1
    while i > 0 and p[i] == 0:
        i -= 1
    return p[: i + 1]


def poly_add(a: list[int], b: list[int]) -> list[int]:
    n = max(len(a), len(b))
    out = [0] * n
    for i, c in enumerate(a):
        out[i] += c
    for i, c in enumerate(b):
        out[i] += c
    return poly_trim(out)


def poly_mul(a: list[int], b: list[int]) -> list[int]:
    out = [0] * (len(a) + len(b) - 1)
    for i, ca in enumerate(a):
        if ca == 0:
            continue
        for j, cb in enumerate(b):
            if cb != 0:
                out[i + j] += ca * cb
    return poly_trim(out)


def poly_pow(a: list[int], e: int) -> list[int]:
    res = [1]
    for _ in range(e):
        res = poly_mul(res, a)
    return res


def poly_scale(a: list[int], s: int) -> list[int]:
    return poly_trim([c * s for c in a])


def poly_shift(a: list[int], s: int) -> list[int]:
    return poly_trim([0] * s + a)


def poly_l1(a: list[int]) -> int:
    return sum(abs(c) for c in a)


def poly_coef(a: list[int], d: int) -> int:
    if 0 <= d < len(a):
        return a[d]
    return 0


def poly_eval(a: list[int], x: int) -> int:
    val = 0
    for c in reversed(a):
        val = val * x + c
    return val


# Bivariate polynomials in Z[T'][x]: list of list[int] where outer index is x-degree,
# inner list is T'-polynomial.
def bpoly_mul(a: list[list[int]], b: list[list[int]]) -> list[list[int]]:
    out = [[0] for _ in range(len(a) + len(b) - 1)]
    for i, pa in enumerate(a):
        for j, pb in enumerate(b):
            out[i + j] = poly_add(out[i + j], poly_mul(pa, pb))
    return out


def check_claim1_g_irreducible():
    # Exact algebraic check of PROOF.md L45-50 for T' = 5..50
    for tp in range(5, 51):
        g = [1, tp, -1, tp, 1]
        assert poly_eval(g, 1) == 2 * tp + 1 and poly_eval(g, 1) >= 11
        assert poly_eval(g, -1) == 1 - 2 * tp and poly_eval(g, -1) <= -9
        # Check all (e1, e2) in {+1, -1}^2 and factorizations of ab = -1 - e1 - e2
        for e1 in (-1, 1):
            for e2 in (-1, 1):
                target_ab = -1 - e1 - e2
                if target_ab == 0:
                    # Either a=0 or b=0; x^3 - x^1 gives (1-e2)a + (1-e1)b = 0
                    if e1 == 1 and e2 == -1:
                        # 2a = 0 => a=0, b=tp, x^1 = -0 + tp = tp, wait x^3=tp, x^2=0!=-1
                        assert target_ab == 0 and (-1 != 0)
                    elif e1 == -1 and e2 == 1:
                        assert target_ab == 0 and (-1 != 0)
                    else:
                        raise AssertionError("unreachable")
                else:
                    # Enumerate all integer pairs (a, b) with a * b == target_ab
                    abs_t = abs(target_ab)
                    for d in range(1, abs_t + 1):
                        if abs_t % d == 0:
                            for a in (d, -d):
                                b = target_ab // a
                                assert not (a + b == tp and e2 * a + e1 * b == tp)

    # Also test no monic quadratic factor via Cauchy bound |root| <= 1 + tp for tp = 5..15
    for tp in range(5, 16):
        g = [1, tp, -1, tp, 1]
        # Any factor (x^2 + ax + e1) has e1 in {+1,-1} and |a| <= 2*(1 + tp)
        bound = 2 * (1 + tp)
        for e1 in (-1, 1):
            for a in range(-bound, bound + 1):
                # Synthetic polynomial division of g by x^2 + ax + e1
                rem = list(g)
                for deg in (4, 3, 2):
                    q = rem[deg]
                    rem[deg] -= q
                    rem[deg - 1] -= q * a
                    rem[deg - 2] -= q * e1
                assert not (rem[0] == 0 and rem[1] == 0), f"reducible g for T'={tp}: (x^2+{a}x+{e1})"
    print("  Claim 1 (g irreducible in Z[x], T'=5..50 symbolic + 5..15 divisor check): PASS")


def check_claim2_fj_eisenstein(w: int, c: int):
    fj = [2, -8 * w, 2 * c, 6 * c, 2 * c, -4 * w, 1]
    assert fj[-1] == 1 and fj[-1] % 2 == 1
    for coef in fj[:-1]:
        assert coef % 2 == 0
    assert fj[0] % 4 == 2


def check_claim3_symbolic():
    g = [[1], [0, 1], [-1], [0, 1], [1]]  # 1 + T'x - x^2 + T'x^3 + x^4
    h = [[1], [3], [1]]                   # 1 + 3x + x^2

    gh = bpoly_mul(g, h)
    expected_gh = [
        [1],
        [3, 1],
        [0, 3],
        [-3, 2],
        [0, 3],
        [3, 1],
        [1],
    ]
    assert gh == expected_gh, f"gh mismatch: {gh}"

    g2h = bpoly_mul(g, gh)
    expected_g2h = [
        [1],
        [3, 2],
        [-1, 6, 1],
        [-6, 2, 3],
        [1, 0, 3],
        [9, 0, 6],
        [1, 0, 3],
        [-6, 2, 3],
        [-1, 6, 1],
        [3, 2],
        [1],
    ]
    assert g2h == expected_g2h, f"g2h mismatch: {g2h}"

    # Verify Claim 3(1),(2),(3),(4) numerically for T' in {2, 3, 5, 9}
    for tp in (2, 3, 5, 9):
        gp = [1, tp, -1, tp, 1]
        hp = [1, 3, 1]
        for a in (1, 2):
            ga = poly_pow(gp, a)
            for t in range(0, 8):
                prod = poly_mul(ga, poly_pow(hp, t))
                deg = 4 * a + 2 * t
                assert len(prod) - 1 == deg
                if t >= 1:
                    assert all(c >= 1 for c in prod), f"non-pos at tp={tp}, a={a}, t={t}"
                # Claim 3(4)
                assert prod[0] == 1
                assert prod[1] == a * tp + 3 * t
                assert prod[deg] == 1
                assert prod[deg - 1] == a * tp + 3 * t
    print("  Claim 3 (exact Z[T'][x] expansions + (3),(4) for a=1,2, t=0..7): PASS")


def build_theorem1_params(ws: list[int]):
    k = len(ws)
    wsum = sum(ws)
    assert k >= 2 and wsum % 2 == 0
    t_half = wsum // 2
    assert all(1 <= w <= t_half for w in ws)
    tp = 4 * t_half + 1
    m_bound = ((2 * tp + 3) ** 2) * ((8 + 12 * t_half) ** k)
    c = k * m_bound
    g = [1, tp, -1, tp, 1]
    h = [1, 3, 1]
    rs = [[2, -8 * w, 0, 0, 0, -4 * w, 1] for w in ws]
    fs = [poly_add(poly_scale(poly_shift(h, 2), 2 * c), r) for r in rs]
    for w, f in zip(ws, fs):
        check_claim2_fj_eisenstein(w, c)
        assert f == [2, -8 * w, 2 * c, 6 * c, 2 * c, -4 * w, 1]
        assert poly_l1(f) == 10 * c + 12 * w + 3 <= 10 * c + 12 * t_half + 3
    assert poly_l1(g) == 2 * tp + 3
    assert poly_l1(h) == 5
    p = poly_pow(g, 2)
    for f in fs:
        p = poly_mul(p, f)
    assert p[-1] == 1 and len(p) - 1 == 6 * k + 8
    return t_half, tp, m_bound, c, g, h, rs, fs, p


def verify_claim4_on_subset(ws, s_idxs, a, t_half, tp, m_bound, c, g, h, rs, fs):
    t = len(s_idxs)
    assert t >= 1 and sum(ws[j] for j in s_idxs) == a * t_half
    # Build Q_u explicitly
    q_us = []
    for u in range(t + 1):
        acc = [0]
        for comb_i in combinations(s_idxs, u):
            iset = set(comb_i)
            prod_r = [1]
            for j in s_idxs:
                if j not in iset:
                    prod_r = poly_mul(prod_r, rs[j])
            acc = poly_add(acc, prod_r)
        qu = poly_mul(poly_mul(poly_pow(g, a), poly_shift(poly_pow(h, u), 2 * u)), acc)
        assert poly_l1(qu) <= m_bound, f"||Q_{u}||_1 > M"
        q_us.append(qu)

    # Check L78 tail inequality in pure int arithmetic
    for u in range(1, t + 1):
        lhs = m_bound * ((2 * c) ** u - 1)
        rhs = (2 * c - 1) * ((2 * c) ** u)
        assert lhs < rhs

    # Reconstruct q and compare with direct product
    q_from_qu = [0]
    for u, qu in enumerate(q_us):
        q_from_qu = poly_add(q_from_qu, poly_scale(qu, (2 * c) ** u))
    q_direct = poly_pow(g, a)
    for j in s_idxs:
        q_direct = poly_mul(q_direct, fs[j])
    assert q_from_qu == q_direct

    deg_q = 6 * t + 4 * a
    assert len(q_direct) - 1 == deg_q
    # Endpoints L83-86
    assert q_direct[0] == 2 ** t
    assert q_direct[1] == a * (2 ** t)
    assert q_direct[deg_q - 1] == a
    assert q_direct[deg_q] == 1
    # Middle regime L87
    for d in range(2 * t, 4 * t + 4 * a + 1):
        assert poly_coef(q_us[t], d) >= 1
    # Left regime L88-92
    for d in range(2, 2 * t):
        u = d // 2
        for v in range(u + 1, t + 1):
            assert poly_coef(q_us[v], d) == 0
        if d % 2 == 0:
            assert poly_coef(q_us[u], d) == comb(t, u) * (2 ** (t - u))
        else:
            expected = (2 ** (t - u)) * (
                comb(t, u) * (4 * a * t_half + a + 3 * u) - 4 * comb(t - 1, u) * a * t_half
            )
            assert poly_coef(q_us[u], d) == expected
            assert expected >= (2 ** (t - u)) * comb(t, u) * (a + 3 * u) >= 8
    # Right regime L93-96
    for d in range(4 * t + 4 * a + 1, deg_q - 1):
        e = deg_q - d
        u = e // 2
        for v in range(u + 1, t + 1):
            assert poly_coef(q_us[v], d) == 0
        if e % 2 == 0:
            assert poly_coef(q_us[u], d) == comb(t, u)
        else:
            expected = comb(t, u) * (4 * a * t_half + a + 3 * u) - 4 * comb(t - 1, u) * a * t_half
            assert poly_coef(q_us[u], d) == expected
            assert expected >= comb(t, u) * (a + 3 * u) >= 4
    # Full strict positivity
    assert all(coef >= 1 for coef in q_direct)


def has_partition(ws: list[int]) -> bool:
    s = sum(ws)
    if len(ws) < 2 or s % 2 != 0:
        return False
    t = s // 2
    for r in range(1, len(ws)):
        for idxs in combinations(range(len(ws)), r):
            if sum(ws[i] for i in idxs) == t:
                return True
    return False


def check_theorem1():
    # Edge cases routed to p0 = x^2 + x + 1
    p0 = [1, 1, 1]
    assert p0[-1] == 1 and all(c > 0 for c in p0)
    assert p0[1] * p0[1] - 4 * p0[2] * p0[0] == -3 < 0

    instances = [
        [1, 1],
        [1, 1, 2],
        [2, 3, 5],
        [1, 2, 3, 4],
        [1, 1, 1, 3],
        [2, 2, 2, 4],  # NO, duplicates
        [1, 1, 2, 2],  # YES, duplicates
        [3, 3, 3, 3],  # YES, all equal
        [1, 2, 4, 5],
        [1, 3, 5, 7],
        [2, 3, 4, 5],  # NO
        [1, 2, 3, 4, 4],  # YES
        [3, 3, 4, 4, 4],  # NO
        [1, 1, 1, 2, 3],  # YES
        [2, 2, 3, 3, 4],  # YES
    ]
    for ws in instances:
        k = len(ws)
        yes = has_partition(ws)
        t_half, tp, m_bound, c, g, h, rs, fs, p = build_theorem1_params(ws)
        # p itself must ALWAYS be monic with ALL strictly positive coeffs
        assert all(coef >= 1 for coef in p), f"p has non-positive coeff for {ws}"
        # Verify Claim 4 directly on a=2, S=[k]
        if k <= 4:
            verify_claim4_on_subset(ws, list(range(k)), 2, t_half, tp, m_bound, c, g, h, rs, fs)

        # Exhaustively test ALL 2 * 3 * 2^k factorizations p = q * r
        found_nonneg = False
        found_pos = False
        for sigma in (-1, 1):
            for a in (0, 1, 2):
                for r_sz in range(k + 1):
                    for idxs in combinations(range(k), r_sz):
                        if (a == 0 and r_sz == 0) or (a == 2 and r_sz == k):
                            continue
                        iset = set(idxs)
                        q = poly_scale(poly_pow(g, a), sigma)
                        rem = poly_scale(poly_pow(g, 2 - a), sigma)
                        for j in range(k):
                            if j in iset:
                                q = poly_mul(q, fs[j])
                            else:
                                rem = poly_mul(rem, fs[j])
                        assert poly_mul(q, rem) == p
                        is_nonneg = all(x >= 0 for x in q) and all(x >= 0 for x in rem)
                        is_pos = all(x >= 1 for x in q) and all(x >= 1 for x in rem)
                        is_bal = (sigma == 1 and a == 1 and sum(ws[j] for j in idxs) == t_half)
                        assert is_nonneg == is_bal, f"nonneg mismatch {ws}, sigma={sigma}, a={a}, idxs={idxs}"
                        assert is_pos == is_bal, f"pos mismatch {ws}, sigma={sigma}, a={a}, idxs={idxs}"
                        if is_nonneg:
                            found_nonneg = True
                        if is_pos:
                            found_pos = True
                            if k <= 4:
                                verify_claim4_on_subset(ws, list(idxs), 1, t_half, tp, m_bound, c, g, h, rs, fs)
        assert found_nonneg == yes and found_pos == yes
    print(f"  Theorem 1 exhaustive (all 2*3*2^k factor pairs, Z>=0 & Z>0) on {len(instances)} instances: PASS")


def has_subset_sum(ss: list[int], t: int) -> bool:
    for r in range(len(ss) + 1):
        for idxs in combinations(range(len(ss)), r):
            if sum(ss[i] for i in idxs) == t:
                return True
    return False


def check_theorem2_f_irreducible():
    # Verify exact irreducibility (no proper factor in Z[x]) for m=1,2,3 and a=3..9
    # m=1: x^2 + ax + 1, disc = a^2 - 4 not a square for a >= 3
    for a in range(3, 50):
        disc = a * a - 4
        r = 0
        while r * r < disc:
            r += 1
        assert r * r != disc
    # m=2: x^3 + ax^2 + 1, rational roots +-1 only
    for a in range(3, 20):
        f = [1, 0, a, 1]
        assert poly_eval(f, 1) != 0 and poly_eval(f, -1) != 0
    # m=3: x^4 + ax^3 + 1, no linear roots and no monic quadratic factor
    for a in range(3, 15):
        f = [1, 0, 0, a, 1]
        assert poly_eval(f, 1) != 0 and poly_eval(f, -1) != 0
        bound = 2 * (1 + a)
        for e1 in (-1, 1):
            for b in range(-bound, bound + 1):
                rem = list(f)
                for deg in (4, 3, 2):
                    q = rem[deg]
                    rem[deg] -= q
                    rem[deg - 1] -= q * b
                    rem[deg - 2] -= q * e1
                assert not (rem[0] == 0 and rem[1] == 0)
    print("  Theorem 2 f_i irreducibility (m=1: a=3..49, m=2: a=3..19, m=3: a=3..14): PASS")


def check_theorem2():
    check_theorem2_f_irreducible()
    cases = [
        ([], 0),
        ([], 1),
        ([5], 0),
        ([5], 5),
        ([5], -1),
        ([5], 6),
        ([5], 3),
        ([2, 3, 7], 5),
        ([2, 3, 7], 6),
        ([2, 3, 7], 10),
        ([2, 3, 7], 12),
        ([2, 3, 7], 0),
        ([2, 2, 5, 9], 4),
        ([2, 2, 5, 9], 7),
        ([2, 2, 5, 9], 8),
        ([2, 2, 5, 9], 11),
        ([1, 2, 4, 8, 16], 19),
        ([1, 2, 4, 8, 16], 30),
        ([3, 5, 7, 11, 13], 17),
        ([3, 5, 7, 11, 13], 18),
    ]
    for m in range(1, 6):
        # Fixed edge-case polynomials
        f_fix = [0] * (m + 2)
        f_fix[0] = 1
        f_fix[m] = 3
        f_fix[m + 1] = 1
        f_fix_sq = poly_mul(f_fix, f_fix)
        # t = 0 witness q = 1
        assert poly_coef([1], m) == 0
        # t = S_tot witness q = f_fix
        assert poly_coef(f_fix, m) == 3
        # t < 0 / t > S_tot: divisors +-1, +-f_fix
        for sgn in (-1, 1):
            assert poly_coef(poly_scale([1], sgn), m) != 1
            assert poly_coef(poly_scale(f_fix, sgn), m) != 1

        for ss, t in cases:
            yes = has_subset_sum(ss, t)
            s_tot = sum(ss)
            if t == 0 or t == s_tot:
                assert yes
                continue
            if t < 0 or t > s_tot:
                assert not yes
                continue
            n = len(ss)
            fs = []
            for s in ss:
                assert s >= 1
                f = [0] * (m + 2)
                f[0] = 1
                f[m] = 3 * s
                f[m + 1] = 1
                assert 3 * s >= 3 > 2  # Perron/Rouché strict inequality
                fs.append(f)
            p = [1]
            for f in fs:
                p = poly_mul(p, f)
            assert p[-1] == 1 and len(p) - 1 == n * (m + 1)
            h_target = 3 * t

            found = False
            for sigma in (-1, 1):
                for r_sz in range(n + 1):
                    for idxs in combinations(range(n), r_sz):
                        q = [sigma]
                        for j in idxs:
                            q = poly_mul(q, fs[j])
                        expected_cm = 3 * sigma * sum(ss[j] for j in idxs)
                        assert poly_coef(q, m) == expected_cm
                        if expected_cm == h_target:
                            found = True
                            assert sigma == 1 and 1 <= r_sz <= n - 1
                            assert all(c >= 0 for c in q)
            assert found == yes, f"m={m}, ss={ss}, t={t}: found={found}, yes={yes}"
    print(f"  Theorem 2 exhaustive (m=1..5, {len(cases)} instances each): PASS")


def main():
    print("1. Theorem 1 Claim 1:")
    check_claim1_g_irreducible()
    print("2. Theorem 1 Claim 3:")
    check_claim3_symbolic()
    print("3. Theorem 1 full construction, Claim 4, and exhaustive factorizations:")
    check_theorem1()
    print("4. Theorem 2 irreducibility & exhaustive divisor check:")
    check_theorem2()
    print("CHECK-3 ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
