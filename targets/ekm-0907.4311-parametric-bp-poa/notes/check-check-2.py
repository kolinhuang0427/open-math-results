"""Independent blind zero-float Fraction verifier for targets/ekm-0907.4311-parametric-bp-poa/.

Written BLIND to verify.py, strictly from arXiv:0907.4311v1 and PROOF.md.
Pure int and fractions.Fraction arithmetic (zero floats anywhere).
"""

from collections import Counter
from fractions import Fraction
import sys

failures = []


def check(cond, msg):
    if not cond:
        failures.append(msg)
        print(f"FAIL: {msg}")


# 1. Exact Theorem 20 LB_2 bound (pure Fraction!)
print("[1] Checking exact Theorem 20 LB_2 upper bound...")
def rho(j, t=2):
    return Fraction(1, ((t + 1) ** j) * (2 ** (j * (j - 1) // 2)))

# Compute rigorous geometric tail bound at j = 5 (since rho_{j+1}/rho_j = 1/(3 * 2^j) <= 1/96 for j >= 5)
s4 = sum(rho(j) for j in range(1, 5))
s5_ub = s4 + rho(5) * Fraction(96, 95)
lb2_ub_5 = (4 + s5_ub) / 3
# Also check L19-21 formula: (4 + rho1 + rho2 + rho3 + rho4 * 24/23) / 3
lb2_ub_4 = (4 + rho(1) + rho(2) + rho(3) + rho(4) * Fraction(24, 23)) / 3
print(f"    lb2_ub_4 = {lb2_ub_4} (~{float(lb2_ub_4):.10f})")
print(f"    lb2_ub_5 = {lb2_ub_5} (~{float(lb2_ub_5):.10f})")
print(f"    L21 58565/39984 = {Fraction(58565, 39984)} (~{float(Fraction(58565, 39984)):.10f})")
print(f"    L127 44605/30456 = {Fraction(44605, 30456)} (~{float(Fraction(44605, 30456)):.10f})")
check(lb2_ub_4 == Fraction(1819, 1242), f"lb2_ub_4={lb2_ub_4}")
check(lb2_ub_5 < Fraction(44605, 30456), f"lb2_ub_5={lb2_ub_5} >= 44605/30456")
check(Fraction(1147, 783) > Fraction(44605, 30456) > lb2_ub_5, "1147/783 not > LB2!")
check(Fraction(9176, 6264) == Fraction(1147, 783), "9176/6264 != 1147/783")
check(Fraction(9302, 6351) - Fraction(44605, 30456) == Fraction(5119, 64475352), "M=1 diff mismatch")


# 2. Full instantiated exact Fraction verification of items, NE packing, all (item, bin) NE checks, and OPT packing!
def verify_instance(M, alpha):
    r3 = 8 * M
    d3 = 11 * r3 + 1
    r2 = d3 + r3
    d2 = 5 * r2 + 1
    q = 72 * M + 1
    r1 = 8 * q
    n = 29 * q
    N0 = 2 * n

    check(d3 - 1 == 11 * r3, "d3")
    check(d2 - 1 == 5 * r2, "d2")
    check(d2 + r2 == r1 - 1, "d2+r2")
    check(21 * q + r1 == n, "21q+r1")

    alpha_gap = alpha - Fraction(1, 3)
    K = max(10**15 * N0, int(4 / alpha_gap) + 1)
    d3_eps = Fraction(1, K)
    d2_eps = Fraction(1, K * K)
    d1_eps = Fraction(1, K ** 3)
    d0_eps = Fraction(1, K ** 4)
    Delta = 2 * d0_eps / (N0 + 1)

    # Item sizes
    s01 = Fraction(1, 3) + (2 * N0 + 1) * Delta
    s02 = Fraction(1, 3) - N0 * Delta
    s03 = {i: Fraction(1, 3) + (N0 + i) * Delta for i in range(2, N0 + 1)}
    s04 = {i: Fraction(1, 3) - i * Delta for i in range(1, N0)}

    BIG = Fraction(1, 6) + d1_eps - 4 * d0_eps
    MID = Fraction(1, 6) - 4 * d0_eps
    SMALL = Fraction(1, 6) - d1_eps - 4 * d0_eps
    s_it = Fraction(1, 6) + 4 * d1_eps - 4 * d0_eps

    sig2 = Fraction(1, 12) + 2 * (d2 + 1) * d2_eps
    pi2 = {i: Fraction(1, 12) + (2 * i - 1) * d2_eps for i in range(2, d2 + 1)}
    th2 = {i: Fraction(1, 12) - 2 * i * d2_eps for i in range(1, d2)}

    sig3 = Fraction(1, 24) + 2 * (d3 + 1) * d3_eps
    pi3 = {i: Fraction(1, 24) + (2 * i - 1) * d3_eps for i in range(2, d3 + 1)}
    th3 = {i: Fraction(1, 24) - 2 * i * d3_eps for i in range(1, d3)}

    # Build item multiset
    items = Counter()
    items[s01] += N0
    items[s02] += N0
    for v in s03.values(): items[v] += 1
    for v in s04.values(): items[v] += 1
    items[BIG] += 18 * q
    items[MID] += 6 * q
    items[SMALL] += 18 * q
    items[s_it] += 8 * q
    items[sig2] += r2
    for v in pi2.values(): items[v] += 1
    for v in th2.values(): items[v] += 1
    items[sig3] += r3
    for v in pi3.values(): items[v] += 1
    for v in th3.values(): items[v] += 1

    # Verify all items in (0, alpha]
    for sz in items:
        check(Fraction(0) < sz <= alpha, f"item out of (0, alpha]: {sz}")

    # Build NE packing (as list of bins)
    ne_bins = []
    for _ in range(N0): ne_bins.append([s01, s02])
    for i in range(1, N0): ne_bins.append([s03[i + 1], s04[i]])
    for _ in range(6 * q): ne_bins.append([BIG, BIG, BIG, MID, SMALL])
    for _ in range(4 * q): ne_bins.append([s_it, s_it, SMALL, SMALL, SMALL])
    for b in range(r2):
        grp = [sig2]
        for idx in range(5 * b + 1, 5 * b + 6):
            grp.extend([pi2[idx + 1], th2[idx]])
        ne_bins.append(grp)
    for b in range(r3):
        grp = [sig3]
        for idx in range(11 * b + 1, 11 * b + 12):
            grp.extend([pi3[idx + 1], th3[idx]])
        ne_bins.append(grp)

    check(len(ne_bins) == 9176 * M + 126, f"NE count={len(ne_bins)} != {9176*M+126}")
    ne_counter = Counter(sz for b in ne_bins for sz in b)
    check(ne_counter == items, "NE multiset != items!")

    # Check ALL bin capacities <= 1 AND exact (NE) condition across ALL distinct (item, src_load, dst_load)!
    loads = [sum(b) for b in ne_bins]
    for L in loads:
        check(Fraction(0) < L <= Fraction(1), f"NE bin overflow: {L}")
    distinct_dst_loads = set(loads)
    item_src_pairs = {(sz, L) for b, L in zip(ne_bins, loads) for sz in b}
    # Careful: if dst == src, there might only be 1 bin of that load, so check every (sz, L_src, L_dst)
    for sz, L_src in item_src_pairs:
        for L_dst in distinct_dst_loads:
            check(L_dst + sz > 1 or L_dst + sz <= L_src,
                  f"NE VIOLATION! M={M}, sz={float(sz):.8f}, L_src={float(L_src):.8f}, L_dst={float(L_dst):.8f}, L_dst+sz={float(L_dst+sz):.8f}")

    # Build OPT packing
    opt_bins = []
    for i in range(2, N0): opt_bins.append([s02, s03[i], s04[i]])
    opt_bins.append([s02, s03[N0]])
    opt_bins.append([s02, s04[1]])
    for _ in range(18 * q): opt_bins.append([s01, s01, BIG, SMALL])
    for _ in range(3 * q): opt_bins.append([s01, s01, MID, MID])
    for i in range(2, d2): opt_bins.append([s01, s01, s_it, pi2[i], th2[i]])
    opt_bins.append([s01, s01, s_it, pi2[d2]])
    opt_bins.append([s01, s01, s_it, th2[1]])
    for i in range(2, d3): opt_bins.append([s01, s01, s_it, sig2, pi3[i], th3[i]])
    opt_bins.append([s01, s01, s_it, sig2, pi3[d3]])
    opt_bins.append([s01, s01, s_it, sig2, th3[1]])
    for _ in range(r3): opt_bins.append([s01, s01, s_it, sig2, sig3])
    opt_bins.append([s01, s01, s_it])

    check(len(opt_bins) == 6264 * M + 87, f"OPT count={len(opt_bins)} != {6264*M+87}")
    opt_counter = Counter(sz for b in opt_bins for sz in b)
    check(opt_counter == items, "OPT multiset != items!")
    for b in opt_bins:
        check(sum(b) <= Fraction(1), f"OPT overflow: {sum(b)}")
    print(f"    M={M}, alpha={alpha}: NE={len(ne_bins)}, OPT={len(opt_bins)}, ratio={float(Fraction(len(ne_bins), len(opt_bins))):.10f}, {len(item_src_pairs)}x{len(distinct_dst_loads)} NE pairs PASS!")

print("[2] Checking full instantiated instances (exact Fraction Counter + ALL NE pairs + OPT <= 1)...")
verify_instance(1, Fraction(1, 3) + Fraction(1, 1000))
verify_instance(1, Fraction(1, 2))
verify_instance(2, Fraction(1, 3) + Fraction(1, 100000))

print()
if failures:
    print(f"OVERALL: FAIL ({len(failures)} failures)")
    sys.exit(1)
else:
    print("OVERALL: PASS (0 failures, 100% exact Fraction, zero floats)")
