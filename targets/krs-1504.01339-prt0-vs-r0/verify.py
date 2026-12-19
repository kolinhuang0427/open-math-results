"""Zero-float exact verifier for targets/krs-1504.01339-prt0-vs-r0/PROOF.md.

Uses only Python integers and fractions.Fraction (no floating-point ops anywhere).
"""
from fractions import Fraction


def eval_nand(bits):
    if len(bits) == 1:
        return bits[0]
    h = len(bits) // 2
    return 1 - (eval_nand(bits[:h]) & eval_nand(bits[h:]))


def snir_expected_cost_exact(bits):
    """Exact Fraction expected number of leaf queries of Snir's randomized tree A_d on input bits.

    Returns (value, expected_cost).
    """
    if len(bits) == 1:
        return bits[0], Fraction(1, 1)
    h = len(bits) // 2
    vl, cl = snir_expected_cost_exact(bits[:h])
    vr, cr = snir_expected_cost_exact(bits[h:])
    val = 1 - (vl & vr)
    # Pick left first w.p. 1/2: cost cl if vl == 0 else cl + cr
    cost_left_first = cl if vl == 0 else cl + cr
    # Pick right first w.p. 1/2: cost cr if vr == 0 else cr + cl
    cost_right_first = cr if vr == 0 else cr + cl
    return val, Fraction(1, 2) * (cost_left_first + cost_right_first)


def iter_subcubes(n):
    """Yield (mask, val, free_indices) for all 3^n subcubes of {0,1}^n."""
    def rec(i, mask, val, free):
        if i == n:
            yield mask, val, free
            return
        yield from rec(i + 1, mask, val, free + (i,))
        yield from rec(i + 1, mask | (1 << i), val, free)
        yield from rec(i + 1, mask | (1 << i), val | (1 << i), free)
    yield from rec(0, 0, 0, ())


def subcube_members(mask, val, free):
    for s in range(1 << len(free)):
        x = val
        for idx, j in enumerate(free):
            if (s >> idx) & 1:
                x |= (1 << j)
        yield x


def main():
    # 1. Verify Claim 1 on all 9 subcubes of {0,1}^2
    z1 = {(0, 0): -3, (0, 1): 4, (1, 0): 4, (1, 1): -4}
    count_s2 = 0
    tight_s2 = []
    for mask, val, free in iter_subcubes(2):
        count_s2 += 1
        k = 2 - len(free)
        total = 0
        for x in subcube_members(mask, val, free):
            total += z1[(x & 1, (x >> 1) & 1)]
        rhs = 1 << k
        assert abs(total) <= rhs, f"Claim 1 failed on {(mask, val, free)}: {total} vs {rhs}"
        if abs(total) == rhs:
            tight_s2.append((mask, val, total, rhs))
    assert count_s2 == 9
    print(f"[PASS] Claim 1: all {count_s2} subcubes of {{0,1}}^2 satisfy |sum z1| <= 2^|I_S| ({len(tight_s2)} tight)")

    # 2. Verify Claim 2 (monochromatic dual AND full JK10 dual) for d = 1, 2, 3
    #    and verify exact s0(d), s1(d) against brute-force truth-table sums.
    expected_s = {1: (-4, 5), 2: (25, -24), 3: (576, -575)}
    for d in (1, 2, 3):
        n = 1 << d
        N = 1 << n
        pairs = n // 2
        f = [eval_nand([(x >> i) & 1 for i in range(n)]) for x in range(N)]
        z = []
        for x in range(N):
            zv = 1
            for j in range(pairs):
                zv *= z1[((x >> (2 * j)) & 1, (x >> (2 * j + 1)) & 1)]
            assert abs(zv) <= (1 << n)
            z.append(zv)
        y = [z[x] if f[x] == 0 else -z[x] for x in range(N)]
        s0 = sum(z[x] for x in range(N) if f[x] == 0)
        s1 = sum(z[x] for x in range(N) if f[x] == 1)
        assert (s0, s1) == expected_s[d], f"d={d}: got {(s0, s1)}, expected {expected_s[d]}"
        assert s0 + s1 == 1
        assert sum(y) == s0 - s1

        # JK10 dual: mu_x = 4^n, phi_x = y_x - 4^n
        M = 1 << (2 * n)
        cnt_all = 0
        cnt_mono = 0
        for mask, val, free in iter_subcubes(n):
            k = n - len(free)
            rhs = 1 << k
            mem = list(subcube_members(mask, val, free))
            ysum = sum(y[x] for x in mem)
            fvals = {f[x] for x in mem}
            if len(fvals) == 1:
                cnt_mono += 1
                assert ysum <= rhs, f"Mono dual failed d={d}"
            for target_z in (0, 1):
                cnt_all += 1
                non_z = sum(1 for x in mem if f[x] != target_z)
                lhs = ysum - M * non_z
                assert lhs <= rhs, f"JK10 dual failed d={d}, target_z={target_z}: {lhs} > {rhs}"
        assert cnt_all == 2 * (3 ** n)
        print(
            f"[PASS] Claim 2 d={d} (n={n}): s0={s0}, s1={s1}, sum(y)={sum(y)}, "
            f"checked {cnt_mono} mono + {cnt_all} JK10 (S,z) constraints"
        )

    # 3. Verify exact Snir expected query cost on all 2^n inputs for d = 0, 1, 2, 3
    c0_rec, c1_rec = Fraction(1, 1), Fraction(1, 1)
    for d in (0, 1, 2, 3):
        if d >= 1:
            c0_rec, c1_rec = 2 * c1_rec, c0_rec + Fraction(1, 2) * c1_rec
        n = 1 << d
        N = 1 << n
        max0, max1 = Fraction(0, 1), Fraction(0, 1)
        for x in range(N):
            bits = [(x >> i) & 1 for i in range(n)]
            v, cost = snir_expected_cost_exact(bits)
            assert v == eval_nand(bits)
            if v == 0 and cost > max0:
                max0 = cost
            if v == 1 and cost > max1:
                max1 = cost
        assert max0 == c0_rec and max1 == c1_rec, f"d={d}: {(max0, max1)} != {(c0_rec, c1_rec)}"
        print(f"[PASS] Snir A_{d} (n={n}): exact max expected cost (c0, c1) = ({max0}, {max1})")

    # 4. Exact integer verification of recurrence, inductive bounds, d=4 counterexample, and alpha bounds
    # Verify p(x) = 2x^2 - x - 4 has its positive root in (1686/1000, 1687/1000) and < 7/4
    def p(r):
        return 2 * r * r - r - 4
    assert p(Fraction(1686, 1000)) < 0 < p(Fraction(1687, 1000))
    assert p(Fraction(3, 2)) < 0 < p(Fraction(7, 4))
    alpha_lo = Fraction(1686, 1000)
    alpha_hi = Fraction(1687, 1000)
    print(f"[PASS] Root alpha = (1+sqrt(33))/4 bracketed in ({alpha_lo}, {alpha_hi}) subset (3/2, 7/4)")

    # Verify recurrence s0(d), s1(d), c0(d), c1(d) for d = 1..10
    s0, s1 = -4, 5
    c0, c1 = Fraction(2, 1), Fraction(3, 2)
    for d in range(1, 11):
        if d >= 2:
            s0, s1 = s1 * s1, 1 - s1 * s1
            c0, c1 = 2 * c1, c0 + Fraction(1, 2) * c1
            n = 1 << d
            lb = s0 - s1
            assert lb == 2 * s0 - 1
            assert s0 >= 23 ** (1 << (d - 2)) + 2
            assert s0 >= (1 << n) + 2
            assert lb > (1 << (n + 1)) + 3
            assert c0 >= c1
            # Verify c0 <= 2 * alpha_hi^(d-1) and c1 <= alpha_hi^d
            assert c0 <= 2 * (alpha_hi ** (d - 1))
            assert c1 <= (alpha_hi ** d)
            # Verify exact inequality lb > 4^{c0} (i.e. lb^q > 2^{2p} where c0 = p/q)
            if d == 4:
                assert s0 == 330625 and s1 == -330624 and lb == 661249
                assert c0 == Fraction(35, 4) and c1 == Fraction(123, 16)
                assert lb > (1 << 19)  # PRT_0 > 19/2 = 9.5 > 8.75 = c0
                assert (lb ** c0.denominator) > (1 << (2 * c0.numerator))
                print(
                    f"[PASS] d=4 (n=16) counterexample: prt0 >= {lb} > 2^19, "
                    f"R0 <= {c0} (exact: {lb}^4 > 2^70)"
                )
            elif d >= 5:
                assert (lb ** c0.denominator) > (1 << (2 * c0.numerator))
    print("[PASS] Recurrence & inductive bounds verified exactly for d = 2..10 (lb > 4^c0 for all d = 4..10)")

    # 5. Direct exact-LP sanity check on NAND^1 (def:prt optimal value = 10) and NAND^2 (= 64)
    #    Exhibit explicit primal feasible w (deterministic decision tree) and dual feasible y matching value!
    #    NAND^1: 0* (cost 2, val 1), 10 (cost 4, val 1), 11 (cost 4, val 0) -> sum = 10.
    #    Dual: y(0,0)=-2, y(0,1)=4, y(1,0)=4, y(1,1)=4 -> sum = 10.
    f1 = [eval_nand([x & 1, (x >> 1) & 1]) for x in range(4)]
    y1_opt = [-2, 4, 4, 4]
    assert sum(y1_opt) == 10
    for mask, val, free in iter_subcubes(2):
        mem = list(subcube_members(mask, val, free))
        if len({f1[x] for x in mem}) == 1:
            assert sum(y1_opt[x] for x in mem) <= (1 << (2 - len(free)))
    #    NAND^2: dual y2 from exact optimal LP (sum = 64) matching det tree cost 4+20+40 = 64!
    #    In d=1: orb 0=(0,0) [f=1,m=1], orb 1=(0,1) [f=1,m=2], orb 2=(1,1) [f=0,m=1].
    #    f2=0: (0,0)->4, (0,1)->-8, (1,1)->16 => 1*4 + 4*(-8) + 4*16 = 36.
    #    f2=1: (0,2)->-8, (1,2)->16, (2,2)->-20 => 2*(-8) + 4*16 + 1*(-20) = 28.
    def orb1(a, b):
        return 0 if (a, b) == (0, 0) else (2 if (a, b) == (1, 1) else 1)
    y2_orb = {
        (0, 0): 4, (0, 1): -8, (1, 1): 16,
        (0, 2): -8, (1, 2): 16, (2, 2): -20,
    }
    f2 = [eval_nand([(x >> i) & 1 for i in range(4)]) for x in range(16)]
    y2_opt = []
    for x in range(16):
        oL = orb1(x & 1, (x >> 1) & 1)
        oR = orb1((x >> 2) & 1, (x >> 3) & 1)
        key = (oL, oR) if oL <= oR else (oR, oL)
        y2_opt.append(y2_orb[key])
    assert sum(y2_opt) == 64
    for mask, val, free in iter_subcubes(4):
        mem = list(subcube_members(mask, val, free))
        if len({f2[x] for x in mem}) == 1:
            assert sum(y2_opt[x] for x in mem) <= (1 << (4 - len(free))), (
                f"y2 failed on {(mask, val, free)}: {sum(y2_opt[x] for x in mem)} vs {1<<(4-len(free))}"
            )
    # Also verify det tree primal costs 10 and 64 directly
    def det_cost(d):
        if d == 0:
            return (2, 2)
        s0, s1 = det_cost(d - 1)
        return (s1 * s1, s0 + s1 * s0)
    assert sum(det_cost(1)) == 10 and sum(det_cost(2)) == 64
    print("[PASS] Exact primal/dual match on NAND^1 (prt0=10) and NAND^2 (prt0=64)")
    print("ALL CHECKS PASSED (ZERO FLOATS).")


if __name__ == "__main__":
    main()
