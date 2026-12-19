"""Strict zero-float exact verifier for targets/mcquillan-1301.2880-windable-matchings-circuit."""

from fractions import Fraction
from math import comb, factorial

K = 11
SUPP = {4, 6, 8}

# Exact witness b(s, r, p01, psame) for Even_{4,8} on {0,1}^11.
WITNESS = {
    (0, 8, 4, 0): Fraction(1, 24),
    (0, 10, 4, 1): Fraction(1, 360),
    (1, 6, 3, 0): Fraction(1, 6),
    (1, 8, 3, 1): Fraction(1, 60),
    (1, 10, 3, 2): Fraction(1, 630),
    (1, 10, 5, 0): Fraction(1, 2520),
    (2, 4, 2, 0): Fraction(1, 2),
    (2, 6, 2, 1): Fraction(1, 12),
    (2, 8, 2, 2): Fraction(1, 90),
    (2, 8, 4, 0): Fraction(1, 120),
    (3, 2, 1, 0): Fraction(1, 1),
    (3, 4, 1, 1): Fraction(1, 3),
    (3, 6, 1, 2): Fraction(1, 15),
    (3, 6, 3, 0): Fraction(1, 15),
    (3, 8, 3, 1): Fraction(1, 60),
    (4, 0, 0, 0): Fraction(1, 1),
    (4, 2, 0, 1): Fraction(1, 1),
    (4, 4, 0, 2): Fraction(1, 3),
    (4, 4, 2, 0): Fraction(1, 3),
    (4, 6, 2, 1): Fraction(1, 12),
    (5, 2, 1, 0): Fraction(1, 1),
    (5, 4, 1, 1): Fraction(1, 3),
    (5, 6, 3, 0): Fraction(1, 6),
    (6, 0, 0, 0): Fraction(1, 1),
    (6, 2, 0, 1): Fraction(1, 1),
    (6, 4, 2, 0): Fraction(1, 2),
    (7, 2, 1, 0): Fraction(1, 1),
    (8, 0, 0, 0): Fraction(1, 1),
}


def double_factorial_odd(r: int) -> int:
    assert r >= 0 and r % 2 == 0
    res = 1
    for t in range(1, r, 2):
        res *= t
    return res


def enum_pair_partitions(items):
    if not items:
        yield ()
        return
    first = items[0]
    for i in range(1, len(items)):
        pair = (first, items[i])
        rest = items[1:i] + items[i + 1 :]
        for sub in enum_pair_partitions(rest):
            yield (pair,) + sub


def count_parts_formula(d1: int, d0: int, p01: int, psame: int) -> int:
    r = d1 + d0
    if 2 * p01 + 2 * psame != r:
        return 0
    tot = 0
    for p11 in range(psame + 1):
        p00 = psame - p11
        if p01 + 2 * p11 != d1 or p01 + 2 * p00 != d0:
            continue
        r1 = d1 - p01
        r0 = d0 - p01
        if r1 < 0 or r0 < 0:
            continue
        c = comb(d1, p01) * comb(d0, p01) * factorial(p01)
        c *= comb(r1, 2 * p11) * double_factorial_odd(2 * p11)
        c *= comb(r0, 2 * p00) * double_factorial_odd(2 * p00)
        tot += c
    return tot


def profile(mask_d1: int, part):
    p01 = 0
    psame = 0
    for i, j in part:
        bi = (mask_d1 >> i) & 1
        bj = (mask_d1 >> j) & 1
        if bi != bj:
            p01 += 1
        else:
            psame += 1
    return p01, psame


def verify_witness_table() -> None:
    assert len(WITNESS) == 28
    # All weights strictly non-negative and satisfy 2*(p01+psame) == r, s+r <= K, all achievable weights in SUPP
    rows_seen = set()
    for (s, r, p01, psame), val in WITNESS.items():
        assert val > 0
        assert s >= 0 and r >= 0 and r % 2 == 0 and s + r <= K
        assert 2 * (p01 + psame) == r
        rows_seen.add((s, r))
        for a in range(psame + 1):
            wx = s + p01 + 2 * a
            wy = 2 * s + r - wx
            assert wx in SUPP and wy in SUPP, f"Bad achievable weight ({wx}, {wy}) at {(s, r, p01, psame)}"
    assert len(rows_seen) == 24

    # Check EW1 across ALL (s, r, d1) with s >= 0, r >= 0, s + r <= K, 0 <= d1 <= r
    checked_pairs = 0
    for s in range(K + 1):
        for r in range(K - s + 1):
            for d1 in range(r + 1):
                d0 = r - d1
                wx = s + d1
                wy = s + d0
                target = Fraction(1, 1) if (wx in SUPP and wy in SUPP) else Fraction(0, 1)
                if r % 2 == 1:
                    assert target == 0
                else:
                    acc = Fraction(0, 1)
                    for (ws, wr, p01, psame), val in WITNESS.items():
                        if ws == s and wr == r:
                            acc += count_parts_formula(d1, d0, p01, psame) * val
                    assert acc == target, f"EW1 fail at s={s}, r={r}, d1={d1}: got {acc}, want {target}"
                checked_pairs += 1
    print(f"Table EW1 check: {checked_pairs} (s,r,d1) triples PASS (24 rows, 28 entries).")


def verify_bruteforce_partitions() -> None:
    # Brute-force enumerate ALL pair partitions of [r] for every even r in {0, 2, 4, 6, 8, 10}
    parts_by_r = {}
    for r in range(0, K + 1, 2):
        ps = list(enum_pair_partitions(list(range(r))))
        assert len(ps) == double_factorial_odd(r)
        parts_by_r[r] = ps
    print(f"Enumerated pair partitions: { {r: len(ps) for r, ps in parts_by_r.items()} }")

    # Cross-check count_parts_formula against literal partition enumeration on canonical D1 = {0..d1-1}
    formula_checks = 0
    for r in range(0, K + 1, 2):
        for d1 in range(r + 1):
            d0 = r - d1
            mask_d1 = (1 << d1) - 1
            hist = {}
            for part in parts_by_r[r]:
                prof = profile(mask_d1, part)
                hist[prof] = hist.get(prof, 0) + 1
            for p01 in range(r // 2 + 1):
                psame = r // 2 - p01
                assert hist.get((p01, psame), 0) == count_parts_formula(d1, d0, p01, psame)
                formula_checks += 1
    print(f"Formula vs brute-force partition counts: {formula_checks} checks PASS.")

    # Verify EW1 and EW2 directly on canonical masks + all single-pair flips!
    ew1_bf = 0
    ew2_bf = 0
    for s in range(K + 1):
        for r in range(0, K - s + 1, 2):
            for d1 in range(r + 1):
                d0 = r - d1
                wx = s + d1
                wy = s + d0
                target = Fraction(1, 1) if (wx in SUPP and wy in SUPP) else Fraction(0, 1)
                mask_d1 = (1 << d1) - 1
                acc = Fraction(0, 1)
                for part in parts_by_r[r]:
                    p01, psame = profile(mask_d1, part)
                    val = WITNESS.get((s, r, p01, psame), Fraction(0, 1))
                    acc += val
                    # Check EW2: flipping every pair S in part leaves B identical
                    if val > 0:
                        for i, j in part:
                            flipped = mask_d1 ^ (1 << i) ^ (1 << j)
                            p01_f, psame_f = profile(flipped, part)
                            val_f = WITNESS.get((s, r, p01_f, psame_f), Fraction(0, 1))
                            assert val_f == val
                            # Also confirm flipped weights lie in SUPP
                            fd1 = flipped.bit_count()
                            assert (s + fd1) in SUPP and (s + r - fd1) in SUPP
                            ew2_bf += 1
                assert acc == target
                ew1_bf += 1
    print(f"Brute-force EW1 ({ew1_bf} canonical pairs) & EW2 ({ew2_bf} pair-flips) PASS.")


def verify_polynomial_and_root() -> None:
    c4, c6, c8 = comb(11, 4), comb(11, 6), comb(11, 8)
    assert (c4, c6, c8) == (330, 462, 165)
    assert c4 == 33 * 10 and c6 == 33 * 14 and c8 == 33 * 5

    # Exact Q(i) evaluation of 5*u^2 + 14*u + 10 at u = (-7 + i)/5
    ur, ui = Fraction(-7, 5), Fraction(1, 5)
    u2r = ur * ur - ui * ui
    u2i = 2 * ur * ui
    pr = 5 * u2r + 14 * ur + 10
    pi = 5 * u2i + 14 * ui
    assert pr == 0 and pi == 0

    # Exact algebraic check of z0 = a + i*b with a = sqrt((sqrt(2) - 7/5)/2), b = sqrt((sqrt(2) + 7/5)/2)
    # 1. Positivity of a^2 (i.e. sqrt(2) > 7/5 <=> 2 > 49/25)
    assert Fraction(2, 1) > Fraction(7, 5) * Fraction(7, 5)
    # 2. (a^2 - b^2) = -7/5 identically in Q(sqrt(2)) (coefficients of (1, sqrt(2)))
    a2 = (Fraction(-7, 10), Fraction(1, 2))
    b2 = (Fraction(7, 10), Fraction(1, 2))
    assert a2[0] - b2[0] == ur and a2[1] - b2[1] == 0
    # 3. (2ab)^2 = 4 * a^2 * b^2 = 1/25 identically in Q(sqrt(2))
    prod_r = a2[0] * b2[0] + 2 * a2[1] * b2[1]
    prod_s = a2[0] * b2[1] + a2[1] * b2[0]
    assert 4 * prod_r == ui * ui and 4 * prod_s == 0
    assert ui > 0  # so 2ab = +1/5 since a > 0, b > 0

    # 4. Exact check that P_F(z0) = 33 * z0^4 * (5*u0^2 + 14*u0 + 10) = 0 and P_F(1) = 957 > 0
    assert c4 + c6 + c8 == 957
    print("Exact Q(i) & Q(sqrt(2)) verification of P_F(z0) = 0 with Re(z0) > 0 PASS.")


def q_mul(x, y):
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def q_add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def q_inv(x):
    nrm = x[0] * x[0] + x[1] * x[1]
    assert nrm > 0
    return (
        Fraction(x[0].numerator * nrm.denominator, x[0].denominator * nrm.numerator),
        Fraction(-x[1].numerator * nrm.denominator, x[1].denominator * nrm.numerator),
    )


def verify_claims_1_and_2() -> None:
    # Sanity-check Claim 1 on a graph fragment with:
    # - 3 vertices: 0, 1, 2; fugacities (0, 2, 1)
    # - external edges: two on vertex 0, one on vertex 1, zero on vertex 2 (A = [0, 0, 1])
    # - internal edges: parallel (0,1) w=3 & w=5; (1,2) w=7; self-loop (2,2) w=11
    n = 3
    fugs = [Fraction(0, 1), Fraction(2, 1), Fraction(1, 1)]
    ext_owner = [0, 0, 1]
    int_edges = [(0, 1, Fraction(3, 1)), (0, 1, Fraction(5, 1)), (1, 2, Fraction(7, 1)), (2, 2, Fraction(11, 1))]
    # Direct definition of P_{[[G]]}(z) over all 2^|A| external configs and 2^|E| internal edge subsets
    poly_direct = {}
    for xmask in range(1 << len(ext_owner)):
        for emask in range(1 << len(int_edges)):
            deg = [0] * n
            wt = Fraction(1, 1)
            for ei, (u, v, w) in enumerate(int_edges):
                if (emask >> ei) & 1:
                    deg[u] += 1
                    deg[v] += 1
                    wt *= w
            for ai, u in enumerate(ext_owner):
                if (xmask >> ai) & 1:
                    deg[u] += 1
            if any(d >= 2 for d in deg):
                continue
            for v in range(n):
                if deg[v] == 0:
                    wt *= fugs[v]
            k = xmask.bit_count()
            poly_direct[k] = poly_direct.get(k, Fraction(0, 1)) + wt

    # Simple graph H: drop self-loop, merge parallel (0,1) -> 8, keep (1,2) -> 7
    a_cnt = [2, 1, 0]
    W = {(0, 1): Fraction(8, 1), (1, 2): Fraction(7, 1)}

    def M_H(vs, y):
        if not vs:
            return (Fraction(1, 1), Fraction(0, 1))
        v = vs[0]
        rest = vs[1:]
        tot = q_mul(y[v], M_H(rest, y))
        for idx, u in enumerate(rest):
            e = (v, u) if v < u else (u, v)
            if e in W:
                sub = M_H(rest[:idx] + rest[idx + 1 :], y)
                tot = q_add(tot, (W[e] * sub[0], W[e] * sub[1]))
        return tot

    # Evaluate both at z = 1/3 + 2i and z = 1 + i
    for z in [(Fraction(1, 3), Fraction(2, 1)), (Fraction(1, 1), Fraction(1, 1))]:
        lhs = (Fraction(0, 1), Fraction(0, 1))
        zp = (Fraction(1, 1), Fraction(0, 1))
        for deg_k in range(len(ext_owner) + 1):
            c = poly_direct.get(deg_k, Fraction(0, 1))
            lhs = q_add(lhs, (c * zp[0], c * zp[1]))
            zp = q_mul(zp, z)
        y = [(fugs[v] + a_cnt[v] * z[0], a_cnt[v] * z[1]) for v in range(n)]
        rhs = M_H([0, 1, 2], y)
        assert lhs == rhs, f"Claim 1 mismatch at z={z}: {lhs} vs {rhs}"

    # Verify Claim 2 ratio inequality on the 3-vertex path fragment at delta = 1/10, z = 1/10 + 5i
    delta = Fraction(1, 10)
    z = (Fraction(1, 10), Fraction(5, 1))
    y_d = [(fugs[v] + delta + a_cnt[v] * z[0], a_cnt[v] * z[1]) for v in range(n)]
    m_all = M_H([0, 1, 2], y_d)
    assert m_all != (Fraction(0, 1), Fraction(0, 1))
    for v in range(n):
        m_sub = M_H([u for u in range(n) if u != v], y_d)
        ratio = q_mul(m_all, q_inv(m_sub))
        assert ratio[0] >= y_d[v][0] > 0
    print("Claim 1 & Claim 2 exact Q(i) sanity checks PASS.")


def main() -> None:
    verify_witness_table()
    verify_bruteforce_partitions()
    verify_polynomial_and_root()
    verify_claims_1_and_2()
    print("ALL CHECKS PASSED (ZERO FLOATS).")


if __name__ == "__main__":
    main()
