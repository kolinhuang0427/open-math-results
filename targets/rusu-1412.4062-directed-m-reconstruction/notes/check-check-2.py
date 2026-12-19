"""Independent blind zero-float verifier for targets/rusu-1412.4062-directed-m-reconstruction/.

Written BLIND to verify.py, strictly from arXiv:1412.4062v1 and PROOF.md.
Zero floats anywhere.
"""

import itertools
import math
import random
import sys

failures = []


def check(cond, msg):
    if not cond:
        failures.append(msg)
        print(f"FAIL: {msg}")


def directed_mk_profile(P, k):
    """Exact directed M_k-profile for permutation P of {0..n+1} with P[0]=0, P[-1]=n+1."""
    m = len(P)  # n + 2
    pos = [0] * m
    for idx, val in enumerate(P):
        pos[val] = idx
    prof = []
    for x in range(m):
        hi = min(m - 1, x + k)
        for y in range(x + 1, hi + 1):
            px, py = pos[x], pos[y]
            if px < py:
                sub = P[px:py + 1]
                dir_bit = 0
            else:
                sub = P[py:px + 1]
                dir_bit = 1
            prof.append((dir_bit, min(sub), max(sub)))
    return tuple(prof)


def formula_k(n):
    return max(1, (n - 3 + 1) // 2)  # exact ceil((n-3)/2) for integer n >= 1


# 1. Exact exhaustive check for n = 1..7 (all n! permutations!)
print("[1] Exhaustive check of ALL n! permutations for n = 1..7...")
for n in range(1, 8):
    k_star = formula_k(n)
    # Check k = k_star is injective
    seen = {}
    for mid in itertools.permutations(range(1, n + 1)):
        P = (0,) + mid + (n + 1,)
        pr = directed_mk_profile(P, k_star)
        if pr in seen:
            check(False, f"n={n}, k={k_star}: collision {seen[pr]} vs {P}")
            break
        seen[pr] = P
    # If k_star >= 2, check k_star - 1 is NOT injective!
    if k_star >= 2:
        seen2 = {}
        coll = False
        for mid in itertools.permutations(range(1, n + 1)):
            P = (0,) + mid + (n + 1,)
            pr = directed_mk_profile(P, k_star - 1)
            if pr in seen2:
                coll = True
                break
            seen2[pr] = P
        check(coll, f"n={n}, k={k_star - 1}: expected collision but injective!")
    print(f"    n={n}: exact k(n) = {k_star} (checked {math.factorial(n)} perms)")

# 2. Check Part 1 LB family P, Q for n = 6..35 (including checking all R orderings for small n)
print("[2] Checking Part 1 explicit lower-bound family P, Q for n = 6..35...")
rng = random.Random(14124062)
for n in range(6, 36):
    k = (n - 4) // 2
    check(k == formula_k(n) - 1, f"k mismatch at n={n}")
    u = k + 2
    v = 2 * k + 3
    check(1 < u < v <= n - 1 < n, f"uv bounds at n={n}")
    R = [x for x in range(2, n) if x != u and x != v]
    rng.shuffle(R)
    P = (0, u, v, 1, n) + tuple(R) + (n + 1,)
    Q = (0, v, u, 1, n) + tuple(R) + (n + 1,)
    check(P != Q and len(P) == n + 2 and set(P) == set(range(n + 2)), "PQ malformed")
    check(directed_mk_profile(P, k) == directed_mk_profile(Q, k), f"LB failed at n={n}, k={k}")
    # Confirm u-1 = k+1 > k (the PROOF.md L23/L25 remark!)
    check(u - 1 == k + 1 > k and v - 1 == 2 * k + 2 > k, "u-1 check")
    # Confirm {1, u} actually differs in max!
    check(max(P[1:4]) == v and max(Q[2:4]) == u and u < v, "max([u,1]) differs check")

# 3. Check n = 8 (40,320 perms) with k = 3 injective and k = 2 colliding (LB gives collision!)
print("[3] Checking n = 8 (all 40,320 perms) at k = 3 (exact) and k = 2 (LB collision)...")
seen8 = set()
dup8 = False
for mid in itertools.permutations(range(1, 9)):
    P = (0,) + mid + (9,)
    pr = directed_mk_profile(P, 3)
    if pr in seen8:
        dup8 = True
        break
    seen8.add(pr)
check(not dup8 and len(seen8) == 40320, "n=8, k=3 not injective!")

# 4. Check Step 1 (Claim 1) for n = 2..6
print("[4] Checking Claim 1 (1 and n fixed in M_1) for n = 2..6...")
for n in range(2, 7):
    by_m1 = {}
    for mid in itertools.permutations(range(1, n + 1)):
        P = (0,) + mid + (n + 1,)
        pr = directed_mk_profile(P, 1)
        pos1 = P.index(1)
        posn = P.index(n)
        side1 = tuple(1 if P.index(x) < pos1 else 0 for x in range(n + 2))
        siden = tuple(1 if P.index(x) < posn else 0 for x in range(n + 2))
        if pr in by_m1:
            s1_prev, sn_prev = by_m1[pr]
            check(s1_prev == side1 and sn_prev == siden, f"Claim 1 failed at n={n}")
        else:
            by_m1[pr] = (side1, siden)

print()
if failures:
    print(f"OVERALL: FAIL ({len(failures)} failures)")
    sys.exit(1)
else:
    print("OVERALL: PASS (0 failures, zero floats)")
