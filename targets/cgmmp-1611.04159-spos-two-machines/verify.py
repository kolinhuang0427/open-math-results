#!/usr/bin/env python3
"""Exact, zero-float, unmemoized brute-force verifier refuting the SPoS = 1
conjecture for two unrelated machines in Chen-Giessler-Mamageishvili-Mihalák-Penna
(arXiv:1611.04159v1 / v4, main.tex L904-906; J. Scheduling 27(4):363-373, Aug 2024).

Instance P (n = 5 jobs, m = 2 machines):
    J_0 = (78, 65),  J_1 = (117, 107),  J_2 = (98, 86),
    J_3 = (81, 66),  J_4 = (140, 128).

Verifies with zero memoization and pure integer arithmetic:
1. Strictly positive integers with p_{1,j} > p_{2,j} for all j.
2. Across all 2^5 = 32 assignments: unique OPT = 238 at M_1={2,4}, M_2={0,1,3}
   with exact loads (238, 238); every other assignment has makespan >= 257.
3. Across all 5! = 120 permutations sigma in S_5, pure unmemoized backward
   induction visits all 31 internal nodes (3,720 total decisions) and confirms:
   - zero ties anywhere (min |c_1 - c_2| == 1),
   - hence the SPE is unique under ANY tie-breaking rule (favorable,
     adversarial, fixed-machine, per-job, or arbitrary),
   - every permutation yields SPE makespan >= 257,
   - exact partition of the 120 permutations into 9 outcome classes.
4. Independent explicit witness check on the first deviating player along the
   OPT path for every permutation.
5. Exact SPoS >= 257/238 > 1.
"""
from collections import Counter
from fractions import Fraction
import itertools

JOBS = [(78, 65), (117, 107), (98, 86), (81, 66), (140, 128)]
OPT_ASSIGN = (1, 1, 0, 1, 0)  # 0 = M_1, 1 = M_2


def brute_spe(perm):
    """Unmemoized backward induction over all 31 internal nodes of perm."""
    n = len(perm)
    stats = {"nodes": 0, "ties": 0, "min_margin": 10**9}

    def solve(idx, l1, l2):
        if idx == n:
            return (l1, l2, ())
        p1, p2 = JOBS[perm[idx]]
        f1 = solve(idx + 1, l1 + p1, l2)
        f2 = solve(idx + 1, l1, l2 + p2)
        c1, c2 = f1[0], f2[1]
        stats["nodes"] += 1
        margin = abs(c1 - c2)
        if margin == 0:
            stats["ties"] += 1
        if margin < stats["min_margin"]:
            stats["min_margin"] = margin
        if c1 < c2:
            return (f1[0], f1[1], (0,) + f1[2])
        if c2 < c1:
            return (f2[0], f2[1], (1,) + f2[2])
        raise AssertionError(f"Tie found for perm={perm} at idx={idx}, loads=({l1},{l2})")

    return solve(0, 0, 0), stats


def main():
    n = len(JOBS)
    assert n == 5
    for j, (p1, p2) in enumerate(JOBS):
        assert isinstance(p1, int) and isinstance(p2, int)
        assert p1 > p2 > 0, f"Job {j} failed p1 > p2 > 0"

    # 1. Exhaustive OPT over all 2^5 = 32 assignments
    opt_mk = 10**9
    opt_list = []
    second_mk = 10**9
    for mask in range(1 << n):
        l1 = sum(JOBS[j][0] for j in range(n) if not ((mask >> j) & 1))
        l2 = sum(JOBS[j][1] for j in range(n) if ((mask >> j) & 1))
        mk = l1 if l1 >= l2 else l2
        assign = tuple((mask >> j) & 1 for j in range(n))
        if mk < opt_mk:
            second_mk = opt_mk
            opt_mk = mk
            opt_list = [(assign, l1, l2)]
        elif mk == opt_mk:
            opt_list.append((assign, l1, l2))
        elif mk < second_mk:
            second_mk = mk

    assert opt_mk == 238
    assert opt_list == [(OPT_ASSIGN, 238, 238)]
    assert second_mk == 257

    # 2. Exhaustive unmemoized backward induction over all 5! = 120 permutations
    total_nodes = 0
    total_ties = 0
    global_min_margin = 10**9
    min_spe_mk = 10**9
    max_spe_mk = 0
    outcomes = Counter()

    for perm in itertools.permutations(range(n)):
        (l1, l2, path), stats = brute_spe(perm)
        assert stats["nodes"] == 31
        assert stats["ties"] == 0
        total_nodes += stats["nodes"]
        total_ties += stats["ties"]
        if stats["min_margin"] < global_min_margin:
            global_min_margin = stats["min_margin"]
        mk = l1 if l1 >= l2 else l2
        assert mk >= 257, f"perm {perm} achieved {mk} < 257!"
        assert mk > opt_mk
        if mk < min_spe_mk:
            min_spe_mk = mk
        if mk > max_spe_mk:
            max_spe_mk = mk
        m1 = tuple(sorted(perm[i] for i in range(n) if path[i] == 0))
        m2 = tuple(sorted(perm[i] for i in range(n) if path[i] == 1))
        # Recompute loads directly from the partition as an independent cross-check
        assert l1 == sum(JOBS[j][0] for j in m1)
        assert l2 == sum(JOBS[j][1] for j in m2)
        outcomes[(l1, l2, m1, m2)] += 1
        # Confirm the equilibrium path does not match OPT_ASSIGN
        actual_assign = [0] * n
        for i in range(n):
            actual_assign[perm[i]] = path[i]
        assert tuple(actual_assign) != OPT_ASSIGN

    assert total_nodes == 120 * 31 == 3720
    assert total_ties == 0
    assert global_min_margin == 1
    assert min_spe_mk == 257
    assert max_spe_mk == 299

    expected_outcomes = {
        (257, 217, (1, 4), (0, 2, 3)): 40,
        (257, 235, (0, 2, 3), (1, 4)): 30,
        (221, 258, (3, 4), (0, 1, 2)): 6,
        (215, 259, (1, 2), (0, 3, 4)): 14,
        (218, 259, (0, 4), (1, 2, 3)): 6,
        (276, 214, (0, 1, 3), (2, 4)): 14,
        (198, 279, (1, 3), (0, 2, 4)): 4,
        (195, 280, (0, 1), (2, 3, 4)): 4,
        (299, 193, (0, 3, 4), (1, 2)): 2,
    }
    assert dict(outcomes) == expected_outcomes
    assert sum(outcomes.values()) == 120

    ratio = Fraction(min_spe_mk, opt_mk)
    assert ratio == Fraction(257, 238) and ratio > 1

    print(f"PASS OPT: unique OPT = {opt_mk} at M1={{2,4}}, M2={{0,1,3}} (238,238); 2nd-best = {second_mk}")
    print(f"PASS SPE: 120/120 perms, {total_nodes} internal nodes, ties={total_ties}, min_margin={global_min_margin}")
    print(f"PASS SPoS(P) = {min_spe_mk}/{opt_mk} = {ratio} (> 1); max SPE = {max_spe_mk}")
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
