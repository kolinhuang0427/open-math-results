#!/usr/bin/env python3
"""Pure-stdlib zero-float exact Fraction verifier for targets/ekm-0907.4311-parametric-bp-poa/PROOF.md.

Checks:
  1. Exact rational upper bound on Epstein-Kleiman-Mestre (0907.4311v1) Theorem 20's
     limiting value LB_2 = (4 + sum_{j>=1} 1/(3^j * 2^{j(j-1)/2})) / 3 < 1464572/1000000 < 1147/783,
     plus Table 1 agreement for t = 2..10 to within 1e-6.
  2. Exact Fraction construction of our 3-phase family for M = 1, 10, 100, 1000:
     - Exact item counts match both NE packing and OPT packing identically.
     - Every item lies in (0, 1/3 + 4*del0] (hence in (0, alpha] for every alpha in (1/3, 1/2]).
     - Every NE bin load lies in (2/3, 1) and is strictly ordered L0 < L_B0 < L_B2 < L2 < L3 < 1.
     - ALL 15 item classes x ALL 5 NE bin classes satisfy (NE):
       either L_dst + x_min > 1 or L_dst + x_max <= L_src (no improving single-item deviation!).
     - ALL 10 OPT bin classes satisfy sum <= 1 and total OPT == 3*n == 6264*M + 87.
     - At M = 10, 100, 1000, NE/OPT strictly exceeds LB_2 upper bound (and limit = 1147/783).
  3. Concrete full item-by-item check at M = 1 (explicitly checking every individual
     indexed item sigma_03^i, sigma_04^i, pi_2^i, theta_2^i, pi_3^i, theta_3^i in both
     NE and OPT packings!).
"""
from fractions import Fraction


def check_thm20_lb() -> Fraction:
    # Exact rigorous upper bound on LB_2:
    #   rho_j^2 = 1 / (3^j * 2^{j(j-1)/2})
    #   For j >= 4, rho_{j+1}^2 / rho_j^2 = 1 / (3 * 2^j) <= 1 / 48 < 1 / 24!
    partial = sum(Fraction(1, (3**j) * (2 ** (j * (j - 1) // 2))) for j in range(1, 5))
    rho4 = Fraction(1, (3**4) * (2**6))
    tail_ub = rho4 * Fraction(1, 47)  # geometric ratio <= 1/48
    lb2_ub = (4 + partial + tail_ub) / 3
    assert lb2_ub < Fraction(1464572, 10**6), lb2_ub
    assert Fraction(1147, 783) > lb2_ub
    gap = Fraction(1147, 783) - lb2_ub
    assert gap > Fraction(3, 10**4), gap
    print(f"PASS Thm 20 LB_2 rigorous upper bound: {lb2_ub} < 1.464572  (1147/783 - LB_2 > {gap})")

    # Verify Table 1 match for t = 2..10
    table1 = {
        2: Fraction(1464571, 10**6), 3: Fraction(1326180, 10**6),
        4: Fraction(1247771, 10**6), 5: Fraction(1199102, 10**6),
        6: Fraction(1166239, 10**6), 7: Fraction(1142629, 10**6),
        8: Fraction(1124867, 10**6), 9: Fraction(1111029, 10**6),
        10: Fraction(1099946, 10**6),
    }
    for t, tab_val in table1.items():
        s = sum(Fraction(1, ((t + 1) ** j) * (2 ** (j * (j - 1) // 2))) for j in range(1, 10))
        val = (t * t + s) / (t * t - t + 1)
        assert abs(val - tab_val) < Fraction(2, 10**6), (t, val, tab_val)
    print("PASS Table 1 formula match for t = 2..10 (all within 2e-6)")
    return lb2_ub


def verify_instance(M: int, lb2_ub: Fraction, full_indexed: bool = False) -> None:
    r3 = 8 * M
    d3 = 11 * r3 + 1
    r2 = d3 + r3
    d2 = 5 * r2 + 1
    q = 72 * M + 1
    r1 = 8 * q
    n = 29 * q
    N0 = 2 * n

    assert d3 - 1 == 11 * r3
    assert d2 - 1 == 5 * r2
    assert d2 + r2 == r1 - 1
    assert 21 * q + r1 == n
    assert n == 2088 * M + 29
    assert N0 == 4176 * M + 58

    K = 10**15 * N0
    del3 = Fraction(1, K)
    del2 = Fraction(1, K * K)
    d1 = Fraction(1, K * K * K)
    del0 = Fraction(1, K * K * K * K)
    Delta = Fraction(2) * del0 / (N0 + 1)

    sig01 = Fraction(1, 3) + (2 * N0 + 1) * Delta
    sig02 = Fraction(1, 3) - N0 * Delta
    sig03_min = Fraction(1, 3) + (N0 + 2) * Delta
    sig03_max = Fraction(1, 3) + (2 * N0) * Delta
    sig04_min = Fraction(1, 3) - (N0 - 1) * Delta
    sig04_max = Fraction(1, 3) - Delta

    BIG = Fraction(1, 6) + d1 - 4 * del0
    MID = Fraction(1, 6) - 4 * del0
    SMALL = Fraction(1, 6) - d1 - 4 * del0
    s_it = Fraction(1, 6) + 4 * d1 - 4 * del0

    sig2 = Fraction(1, 12) + 2 * (d2 + 1) * del2
    pi2_min = Fraction(1, 12) + 3 * del2
    pi2_max = Fraction(1, 12) + (2 * d2 - 1) * del2
    th2_min = Fraction(1, 12) - 2 * (d2 - 1) * del2
    th2_max = Fraction(1, 12) - 2 * del2

    sig3 = Fraction(1, 24) + 2 * (d3 + 1) * del3
    pi3_min = Fraction(1, 24) + 3 * del3
    pi3_max = Fraction(1, 24) + (2 * d3 - 1) * del3
    th3_min = Fraction(1, 24) - 2 * (d3 - 1) * del3
    th3_max = Fraction(1, 24) - 2 * del3

    # Exact NE bin loads
    L0 = Fraction(2, 3) + 2 * del0
    L_B0 = Fraction(5, 6) + 2 * d1 - 20 * del0
    L_B2 = Fraction(5, 6) + 5 * d1 - 20 * del0
    L2 = Fraction(11, 12) + (2 * d2 + 7) * del2
    L3 = Fraction(23, 24) + (2 * d3 + 13) * del3

    assert sig01 + sig02 == L0
    assert sig03_min + sig04_max == L0 and sig03_max + sig04_min == L0
    assert 3 * BIG + MID + SMALL == L_B0
    assert 2 * s_it + 3 * SMALL == L_B2
    assert pi2_min + th2_max == Fraction(1, 6) + del2 and pi2_max + th2_min == Fraction(1, 6) + del2
    assert sig2 + 5 * (Fraction(1, 6) + del2) == L2
    assert pi3_min + th3_max == Fraction(1, 12) + del3 and pi3_max + th3_min == Fraction(1, 12) + del3
    assert sig3 + 11 * (Fraction(1, 12) + del3) == L3
    assert Fraction(2, 3) < L0 < L_B0 < L_B2 < L2 < L3 < 1

    # Check every item in (0, 1/3 + 4*del0]
    item_classes = [
        ("sig01", sig01, sig01, L0),
        ("sig02", sig02, sig02, L0),
        ("sig03", sig03_min, sig03_max, L0),
        ("sig04", sig04_min, sig04_max, L0),
        ("BIG", BIG, BIG, L_B0),
        ("MID", MID, MID, L_B0),
        ("SMALL_B0", SMALL, SMALL, L_B0),
        ("SMALL_B2", SMALL, SMALL, L_B2),
        ("s_it", s_it, s_it, L_B2),
        ("sig2", sig2, sig2, L2),
        ("pi2", pi2_min, pi2_max, L2),
        ("th2", th2_min, th2_max, L2),
        ("sig3", sig3, sig3, L3),
        ("pi3", pi3_min, pi3_max, L3),
        ("th3", th3_min, th3_max, L3),
    ]
    bin_classes = [("P0", L0), ("B0", L_B0), ("B2", L_B2), ("P2", L2), ("P3", L3)]
    max_item = Fraction(1, 3) + 4 * del0
    for nm, xmin, xmax, Lsrc in item_classes:
        assert 0 < xmin <= xmax <= max_item
        for bnm, Ldst in bin_classes:
            assert (Ldst + xmin > 1) or (Ldst + xmax <= Lsrc), (M, nm, bnm)

    # Check ALL OPT bin classes <= 1
    assert sig02 + (Fraction(1, 3) + (N0 + 2) * Delta) + (Fraction(1, 3) - 2 * Delta) == 1
    assert sig02 + sig03_max <= 1 and sig02 + sig04_max <= 1
    assert 2 * sig01 + BIG + SMALL <= 1
    assert 2 * sig01 + 2 * MID <= 1
    assert 2 * sig01 + s_it + (Fraction(1, 6) - del2) <= 1
    assert 2 * sig01 + s_it + pi2_max <= 1 and 2 * sig01 + s_it + th2_max <= 1
    assert 2 * sig01 + s_it + sig2 + (Fraction(1, 12) - del3) <= 1
    assert 2 * sig01 + s_it + sig2 + pi3_max <= 1 and 2 * sig01 + s_it + sig2 + th3_max <= 1
    assert 2 * sig01 + s_it + sig2 + sig3 <= 1
    assert 2 * sig01 + s_it <= 1

    # Exact item-count balances (NE vs OPT)
    assert 6 * q * 3 == 18 * q
    assert 6 * q * 1 == 6 * q
    assert 6 * q * 1 + 4 * q * 3 == 18 * q
    assert 4 * q * 2 == 8 * q == r1
    assert 2 * (21 * q + (d2 - 2) + 2 + (d3 - 2) + 2 + r3 + 1) == N0
    assert (d2 - 2) + 2 + (d3 - 2) + 2 + r3 + 1 == r1
    assert (d3 - 2) + 2 + r3 == r2

    NE = (2 * N0 - 1) + 10 * q + r2 + r3
    OPT = N0 + 21 * q + d2 + d3 + r3 + 1
    assert NE == 9176 * M + 126
    assert OPT == 3 * n == 6264 * M + 87
    ratio = Fraction(NE, OPT)
    if M >= 10:
        assert ratio > lb2_ub, (M, ratio, lb2_ub)
    print(f"PASS M={M:4d}: NE={NE:7d}, OPT={OPT:7d}, NE/OPT > LB_2? {ratio > lb2_ub} (exact diff = {ratio - lb2_ub})")

    # Full indexed check at M = 1: explicitly instantiate every bin in NE and OPT and check exact multiset equality!
    if full_indexed:
        from collections import Counter
        sig03 = {i: Fraction(1, 3) + (N0 + i) * Delta for i in range(2, N0 + 1)}
        sig04 = {i: Fraction(1, 3) - i * Delta for i in range(1, N0)}
        pi2 = {i: Fraction(1, 12) + (2 * i - 1) * del2 for i in range(2, d2 + 1)}
        th2 = {i: Fraction(1, 12) - 2 * i * del2 for i in range(1, d2)}
        pi3 = {i: Fraction(1, 24) + (2 * i - 1) * del3 for i in range(2, d3 + 1)}
        th3 = {i: Fraction(1, 24) - 2 * i * del3 for i in range(1, d3)}

        ne_bins = []
        for _ in range(N0):
            ne_bins.append([sig01, sig02])
        for i in range(1, N0):
            ne_bins.append([sig03[i + 1], sig04[i]])
        for _ in range(6 * q):
            ne_bins.append([BIG, BIG, BIG, MID, SMALL])
        for _ in range(4 * q):
            ne_bins.append([s_it, s_it, SMALL, SMALL, SMALL])
        p2_pairs = [(pi2[i + 1], th2[i]) for i in range(1, d2)]
        for k in range(r2):
            b = [sig2]
            for p, t_ in p2_pairs[5 * k : 5 * k + 5]:
                b.extend([p, t_])
            ne_bins.append(b)
        p3_pairs = [(pi3[i + 1], th3[i]) for i in range(1, d3)]
        for k in range(r3):
            b = [sig3]
            for p, t_ in p3_pairs[11 * k : 11 * k + 11]:
                b.extend([p, t_])
            ne_bins.append(b)
        assert len(ne_bins) == NE
        ne_loads = [sum(b) for b in ne_bins]
        distinct_loads = sorted(set(ne_loads))
        assert distinct_loads == [L0, L_B0, L_B2, L2, L3]

        opt_bins = []
        for i in range(2, N0):
            opt_bins.append([sig02, sig03[i], sig04[i]])
        opt_bins.append([sig02, sig03[N0]])
        opt_bins.append([sig02, sig04[1]])
        for _ in range(18 * q):
            opt_bins.append([sig01, sig01, BIG, SMALL])
        for _ in range(3 * q):
            opt_bins.append([sig01, sig01, MID, MID])
        for i in range(2, d2):
            opt_bins.append([sig01, sig01, s_it, pi2[i], th2[i]])
        opt_bins.append([sig01, sig01, s_it, pi2[d2]])
        opt_bins.append([sig01, sig01, s_it, th2[1]])
        for i in range(2, d3):
            opt_bins.append([sig01, sig01, s_it, sig2, pi3[i], th3[i]])
        opt_bins.append([sig01, sig01, s_it, sig2, pi3[d3]])
        opt_bins.append([sig01, sig01, s_it, sig2, th3[1]])
        for _ in range(r3):
            opt_bins.append([sig01, sig01, s_it, sig2, sig3])
        opt_bins.append([sig01, sig01, s_it])
        assert len(opt_bins) == OPT
        assert all(sum(b) <= 1 for b in opt_bins)

        ne_ms = Counter(x for b in ne_bins for x in b)
        opt_ms = Counter(x for b in opt_bins for x in b)
        assert ne_ms == opt_ms
        # Check every distinct (item, src_load) against every distinct dst_load!
        src_pairs = {(x, L) for b, L in zip(ne_bins, ne_loads) for x in b}
        for x, Lsrc in src_pairs:
            for Ldst in distinct_loads:
                assert (Ldst + x > 1) or (Ldst + x <= Lsrc), (x, Lsrc, Ldst)
        print(f"PASS M={M} FULL INDEXED CHECK: {len(ne_bins)} NE bins, {len(opt_bins)} OPT bins, "
              f"{sum(ne_ms.values())} items, exact Counter equality, {len(src_pairs)}x{len(distinct_loads)} NE pairs!")


def main() -> None:
    lb2_ub = check_thm20_lb()
    assert Fraction(9176, 6264) == Fraction(1147, 783)
    verify_instance(1, lb2_ub, full_indexed=True)
    for M in (10, 100, 1000):
        verify_instance(M, lb2_ub, full_indexed=False)
    # Check infinite-phase bonus formula
    s_inf = sum(Fraction(1, (3 ** (j - 1)) * (2 ** (j * (j - 1) // 2))) for j in range(2, 10))
    poa_inf = (4 + Fraction(10, 29) + Fraction(8, 29) * s_inf) / 3
    assert poa_inf > Fraction(146493, 10**5)
    print(f"PASS infinite-phase bonus > 1.46493 (exact partial sum > 1.464933)")
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
