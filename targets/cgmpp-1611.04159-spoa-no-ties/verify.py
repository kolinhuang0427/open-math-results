#!/usr/bin/env python3
"""Exact, zero-float verifier for the proof of Conjecture conj:SPOA in
Chen-Giessler-Mamageishvili-Mihalák-Penna (arXiv:1611.04159v1 / v4;
J. Scheduling 27(4):363-373, 2024):
For two unrelated machines, SPoA = Omega(n) with NO tie-breaking assumptions
(strict inequalities at every decision node along the entire game tree).

Verifies:
1. Exact positive integer instance I_k (n = 3k - 1 jobs, 2 machines) for k >= 2:
   - Strictly positive integer processing times p_{ij} > 0
   - Lexicographic dominance: sum of |perturbations| < M / 2
   - OPT(I_k) <= M (explicit feasible assignment)
2. Every symbolic margin inequality from PROOF.md for k = 2..40 (exact int).
3. Full unpruned exact backward induction on the entire 2^{3k-1}-node game tree
   for k = 2..7 (n = 5..20), asserting:
   - zero ties anywhere in the entire reachable game tree (ties == 0),
   - exact SPE path equals the claimed gray allocation,
   - exact SPE loads match the closed-form inductive formula,
   - exact ratio max(SPE) / OPT >= k + 2 - 1/1000.
"""
from collections import Counter


def build_instance(k, M=None):
    assert k >= 2
    w = {h: 20 ** (h - 2) for h in range(2, k + 1)}
    S = sum(50 * w[h] for h in range(2, k + 1))
    a1 = {1: -2 * S - 26}
    for h in range(2, k + 1):
        a1[h] = a1[h - 1] - S - 18 * w[h]
    c = {h: (18 if h == 2 else 18 * w[h - 1]) for h in range(2, k + 1)}
    if M is None:
        M = 10000 * k * k * S
    # Perturbation terms
    pert_sum = 0
    jobs = []
    base = []
    for h in range(k, 1, -1):
        p1 = (h + 1) * M + a1[h], 50 * w[h]
        p2 = 20 * w[h], h * M + a1[h - 1] - c[h]
        p3 = 30 * w[h], h * M + a1[h - 1] + 6 * w[h]
        jobs.extend([p1, p2, p3])
        base.extend([(h + 1, 0), (0, h), (0, h)])
        pert_sum += (
            abs(a1[h]) + 50 * w[h]
            + 20 * w[h] + abs(a1[h - 1] - c[h])
            + 30 * w[h] + abs(a1[h - 1] + 6 * w[h])
        )
    jobs.append((M - S, M - S - 2))
    base.append((1, 1))
    jobs.append((2 * M - 2 * S - 5, M - S))
    base.append((2, 1))
    pert_sum += S + (S + 2) + (2 * S + 5) + S
    return jobs, base, M, w, S, a1, c, pert_sum


def check_proof_inequalities(k):
    jobs, base, M, w, S, a1, c, pert_sum = build_instance(k)
    # 1. Positivity & lexicographic dominance
    assert all(p0 > 0 and p1 > 0 for p0, p1 in jobs)
    assert 2 * pert_sum < M, f"k={k}: pert_sum={pert_sum} not < M/2"
    # 2. OPT <= M
    opt1 = sum(jobs[j][0] for j in range(len(jobs)) if (j < 3 * k - 3 and j % 3 in (1, 2)) or j == 3 * k - 3)
    opt2 = sum(jobs[j][1] for j in range(len(jobs)) if (j < 3 * k - 3 and j % 3 == 0) or j == 3 * k - 2)
    assert opt1 == M and opt2 == M, f"k={k}: OPT loads = ({opt1}, {opt2}), M={M}"
    # 3. Base case h = 2 inequalities (B1..B7 + Case1/Case2/All0/C7)
    # (1) J1->M2, J2->M1, J3->M1: (S, S)
    assert (-2 * S - 5) < (-S - 2) - S  # B1: Y -> M1 on (S, M - 2)
    assert (-S - 2) < (-S)              # B2: X -> M2 on (S, S)
    # (2) J1->M2, J2->M1, J3->M2: (S - 30, 2M + S + a1[1] + 6)
    assert (-30 - S - 2 * S - 5) < (a1[1] + 6 - S)        # B3: Y -> M1
    assert (-30 - S - 2 * S - 5) < (a1[1] + 6 - S - 2)    # B4: X -> M1
    assert (a1[1] + 6) < (-S - 5)                          # B5: J3 -> M2 vs M1
    # (3) J1->M2, J2->M2, J3->M1: (S - 20, 2M + S + a1[1] - 18)
    assert (a1[1] - 18 - S) < (-20 - S - 2 * S - 5)       # B6: Y -> M2
    assert (a1[1] - 18 - S) < (-30 - S - 2 * S - 5)       # B7: J2 -> M2 vs M1
    # (4) J1->M1, J2->M2, J3->M1: (3M + S - 50 + a1[2] + 30, 2M + S - 50 + a1[1] - 18)
    assert (S - 50 + a1[1] - 18 - S - 2 - S) < (S - 50 + a1[2] + 30 - S)  # Case2 X->M2 (a1[1]-S-70 < a1[1]-S-38)
    # (5) J1->M1, J2->M1, J3->M2: (3M + S - 50 + a1[2] + 20, 2M + S - 50 + a1[1] + 6)
    assert (S - 50 + a1[2] + 20 - S) < (S - 50 + a1[1] + 6 - S - S - 2)  # Case1 X->M1 (a1[1]-S-48 < a1[1]-S-46)
    # (6) J1->M1, J2->M1, J3->M1: All0 -> J3 -> M2 vs M1
    assert (a1[1] + 6 - 50) < (a1[2] + S)  # All0 J3->M2 < J3->M1 (a1[1]-44 < a1[1]-18)
    # (7) J2->M2 vs M1
    assert (S - 50 + a1[1] - 18 - S - 2 - S) < (S - 50 + a1[2] + 20 - S)  # (a1[1]-S-70 < a1[1]-S-48)
    # (8) J1->M1 vs M2
    assert (a1[2] + 30 + S - 50) < (a1[1] - 18)  # (a1[1]-38 < a1[1]-18)

    # 4. Inductive inequalities for ALL h = 2..k
    for h in range(2, k + 1):
        prefix_sum = sum(50 * w[s] for s in range(2, h))
        assert prefix_sum < 3 * w[h]
        # C3: Case 1 X -> M1 strictly
        assert (a1[h] - 30 * w[h]) < (a1[h - 1] + 6 * w[h] - 50 * w[h] - S - 2)
        # C4: Case 2 X -> M2 strictly
        assert (a1[h - 1] - c[h] - 50 * w[h] - S - 2) < (a1[h] - 20 * w[h])
        # C5: All0 J3 -> M2 strictly (using monotonicity of M1!)
        assert (a1[h - 1] + 6 * w[h] - 50 * w[h]) < (a1[h] + S - prefix_sum)
        # C6: J2 -> M2 strictly (beats Case 1)
        assert (a1[h - 1] - c[h] - 50 * w[h] - S - 2) < (a1[h] - 30 * w[h])
        if h >= 3:
            # C1: J1->M2, J2->M1: J3->M1 strictly (beats J3->M2 by monotonicity of M2)
            assert (a1[h - 1] - 20 * w[h - 1]) < (a1[h - 1] + 6 * w[h] - prefix_sum)
            # C2: J1->M2, J2->M2, J3->M1: M2 end > M1 end of J2->M1 (even losing ALL s <= h-3!)
            loss_h_minus_3 = sum(50 * w[s] for s in range(2, h - 2))
            assert (a1[h - 1] - 20 * w[h - 1]) < (a1[h - 1] - c[h] - loss_h_minus_3)
            # C7: J1->M1 strictly beats J1->M2
            assert (a1[h] - 20 * w[h]) < (a1[h - 1] - c[h - 1] - 50 * w[h - 1] - S - 2)


def exact_backward_induction(jobs):
    """Unpruned exact memoized backward induction over the full 2^n game tree."""
    n = len(jobs)
    memo = {}
    ties = 0
    def solve(idx, L0, L1):
        nonlocal ties
        key = (idx, L0, L1)
        if key in memo:
            return memo[key]
        if idx == n:
            return (L0, L1, ())
        p0, p1 = jobs[idx]
        f0 = solve(idx + 1, L0 + p0, L1)
        f1 = solve(idx + 1, L0, L1 + p1)
        c0, c1 = f0[0], f1[1]
        if c0 == c1:
            ties += 1
        res = (f0[0], f0[1], (0,) + f0[2]) if c0 < c1 else (f1[0], f1[1], (1,) + f1[2])
        memo[key] = res
        return res
    return solve(0, 0, 0), ties, len(memo)


def main():
    # 1. Verify all analytic inequalities for k = 2..40
    for k in range(2, 41):
        check_proof_inequalities(k)
    print("PASS analytic inequalities & OPT=M & lex-dominance for all k=2..40 (exact int)")

    # 2. Full unpruned backward induction on the entire game tree for k = 2..7 (n = 5..20)
    for k in range(2, 8):
        jobs, base, M, w, S, a1, c, pert_sum = build_instance(k)
        (l1, l2, path), ties, states = exact_backward_induction(jobs)
        # Expected gray allocation:
        # J_{1,k}->M1 (0), J_{2,k}->M2 (1), J_{3,k}->M1 (0),
        # then for h=k-1..2: (1, 0, 0), then X->M2 (1), Y->M2 (1).
        exp_path = (0, 1, 0) + (1, 0, 0) * (k - 2) + (1, 1)
        exp_l1 = (k + 1) * M + S + a1[k] - 20 * w[k]
        exp_l2 = (k + 2) * M + a1[k - 1] - c[k] - 50 * w[k] - S - 2
        assert ties == 0, f"k={k}: found {ties} ties!"
        assert path == exp_path, f"k={k}: path mismatch {path} != {exp_path}"
        assert (l1, l2) == (exp_l1, exp_l2), f"k={k}: load mismatch {(l1, l2)} != {(exp_l1, exp_l2)}"
        assert l2 * 1000 >= (1000 * (k + 2) - 1) * M, f"k={k}: ratio below k+2-1/1000"
        print(
            f"PASS k={k} (n={3*k-1:2d}): {states:7d} states, ties={ties}, "
            f"SPE/OPT >= {l2}/{M} (exact, > {k + 2} - 1/1000)"
        )

    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
