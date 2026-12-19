"""Independent exact Fraction verifier for targets/yakaryilmaz-1309.4767-2pca-usquare.

Written from scratch directly from arXiv:1309.4767v2 and PROOF.md,
WITHOUT reading verify.py. Zero floating point (int / Fraction only).
"""

from fractions import Fraction
import math


def solve_linear_q(A, b):
    """Exact Gaussian elimination over Q solving A x = b."""
    n = len(A)
    M = [list(A[i]) + [b[i]] for i in range(n)]
    for c in range(n):
        piv = next(r for r in range(c, n) if M[r][c] != 0)
        M[c], M[piv] = M[piv], M[c]
        pv = M[c][c]
        for j in range(c, n + 1):
            M[c][j] /= pv
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c]
                for j in range(c, n + 1):
                    M[r][j] -= f * M[c][j]
    return [M[i][n] for i in range(n)]


def check_sample_inv_i(i):
    """Exact Markov system for SAMPLE_INV_I (invariant h + c = i, states h = 0..i)."""
    if i == 1:
        # (0,1)->(1,0) [1 step], c=0 so return left to (0,1) [1 step], A=1
        assert Fraction(1) == Fraction(1, i)
        assert Fraction(2) <= 2 * i
        return Fraction(1, 1), Fraction(2)
    # Interior states h = 1..i-1
    m = i - 1
    A_p = [[Fraction(0)] * m for _ in range(m)]
    b_p = [Fraction(0)] * m
    A_t = [[Fraction(0)] * m for _ in range(m)]
    b_t = [Fraction(0)] * m
    for idx in range(m):
        h = idx + 1
        A_p[idx][idx] = Fraction(1)
        A_t[idx][idx] = Fraction(1)
        b_t[idx] = Fraction(1)
        # Heads: h -> h + 1 (prob 1/2)
        if h + 1 == i:
            b_p[idx] += Fraction(1, 2)
        else:
            A_p[idx][idx + 1] -= Fraction(1, 2)
        # Tails: h -> h - 1 (prob 1/2)
        if h - 1 > 0:
            A_p[idx][idx - 1] -= Fraction(1, 2)
            A_t[idx][idx - 1] -= Fraction(1, 2)
        if h + 1 < i:
            A_t[idx][idx + 1] -= Fraction(1, 2)
    probs = solve_linear_q(A_p, b_p)
    times = solve_linear_q(A_t, b_t)
    p1 = probs[0]
    exp_steps = Fraction(1) + times[0] + p1 * i
    assert p1 == Fraction(1, i), (i, p1)
    assert exp_steps == i + 1 <= 2 * i, (i, exp_steps)
    return p1, exp_steps


def check_sample_inv_n(n):
    """Exact Markov system for SAMPLE_INV_N (states h = 2..n, step costs verbatim from PROOF.md L46-49)."""
    if n == 1:
        return Fraction(1), Fraction(4)
    m = n - 1
    A_p = [[Fraction(0)] * m for _ in range(m)]
    b_p = [Fraction(0)] * m
    A_t = [[Fraction(0)] * m for _ in range(m)]
    b_t = [Fraction(0)] * m
    for idx in range(m):
        h = idx + 2
        A_p[idx][idx] = Fraction(1)
        A_t[idx][idx] = Fraction(1)
        # Heads (1 step): h -> h+1; absorb at n+1 (return walk n+1 steps)
        if h + 1 == n + 1:
            b_p[idx] += Fraction(1, 2)
            b_t[idx] += Fraction(1, 2) * (1 + n + 1)
        else:
            A_p[idx][idx + 1] -= Fraction(1, 2)
            A_t[idx][idx + 1] -= Fraction(1, 2)
            b_t[idx] += Fraction(1, 2) * 1
        # Tails: h-1 then peek h-2 (2 steps if h==2 absorbing at 0; 3 steps restoring h-1 if h>=3)
        if h == 2:
            b_t[idx] += Fraction(1, 2) * 2
        else:
            A_p[idx][idx - 1] -= Fraction(1, 2)
            A_t[idx][idx - 1] -= Fraction(1, 2)
            b_t[idx] += Fraction(1, 2) * 3
    probs = solve_linear_q(A_p, b_p)
    times = solve_linear_q(A_t, b_t)
    p1 = probs[0]
    exp_steps = Fraction(2) + times[0]
    assert p1 == Fraction(1, n), (n, p1)
    assert exp_steps <= 4 * n, (n, exp_steps)
    return p1, exp_steps


def exact_accept_prob_dp(n):
    """Simulate full machine P's exact acceptance & rejection probabilities via DP (for n >= 0)."""
    if n == 0:
        return Fraction(0), Fraction(1)
    # Branch 0: start with sgn = (-1)^n
    sgn0 = 1 if n % 2 == 0 else -1
    dist = {sgn0: Fraction(1)}
    acc0 = rej0 = Fraction(0)
    for i in range(1, n + 1):
        pi, _ = check_sample_inv_i(i)
        pn, _ = check_sample_inv_n(n)
        nxt = {1: Fraction(0), -1: Fraction(0)}
        for s, pr in dist.items():
            # D=1 (1/4): flip iff A1..A4=1 (pi^4) else halt_fair
            p_d1 = pr * Fraction(1, 4) * (pi ** 4)
            nxt[-s] += p_d1
            hf1 = pr * Fraction(1, 4) - p_d1
            acc0 += hf1 / 2; rej0 += hf1 / 2
            # D=2 (1/4): flip iff B1B2=1 (pn^2) else halt_fair
            p_d2 = pr * Fraction(1, 4) * (pn ** 2)
            nxt[-s] += p_d2
            hf2 = pr * Fraction(1, 4) - p_d2
            acc0 += hf2 / 2; rej0 += hf2 / 2
            # D=3,4 (1/2): keep iff A1A2B1=1 (pi^2 * pn) else halt_fair
            p_d34 = pr * Fraction(1, 2) * (pi ** 2) * pn
            nxt[s] += p_d34
            hf34 = pr * Fraction(1, 2) - p_d34
            acc0 += hf34 / 2; rej0 += hf34 / 2
        dist = nxt
    acc0 += dist[-1]
    rej0 += dist[1]
    assert acc0 + rej0 == 1

    # Branch 1: initial coin heads (1/2)
    alive = Fraction(1, 2)
    acc1 = rej1 = Fraction(1, 4)
    for i in range(1, n + 1):
        pi, _ = check_sample_inv_i(i)
        pn, _ = check_sample_inv_n(n)
        cont = alive * Fraction(1, 4) * (pi ** 4) * (pn ** 2)
        hf = alive - cont
        acc1 += hf / 2; rej1 += hf / 2
        alive = cont
    acc1 += alive
    assert acc1 + rej1 == 1

    return (acc0 + acc1) / 2, (rej0 + rej1) / 2


def closed_form(n):
    if n == 0:
        return Fraction(0)
    prod = 1
    for i in range(1, n + 1):
        prod *= (n - i * i) ** 2
    denom = 4 * (4 ** n) * (math.factorial(n) ** 4) * (n ** (2 * n))
    return Fraction(1, 2) + Fraction(Fraction(1, 2) - prod, denom)


def main():
    for n in range(1, 9):
        check_sample_inv_n(n)
        for i in range(1, n + 1):
            check_sample_inv_i(i)
    print("Subroutines SAMPLE_INV_I & SAMPLE_INV_N exact Markov OK for 1 <= i <= n <= 8")

    for n in range(0, 9):
        p_acc, p_rej = exact_accept_prob_dp(n)
        assert p_acc + p_rej == 1
        cf = closed_form(n)
        assert p_acc == cf, (n, p_acc, cf)
        is_sq = n >= 1 and math.isqrt(n) ** 2 == n
        assert (p_acc > Fraction(1, 2)) == is_sq
        assert (p_acc < Fraction(1, 2)) == (not is_sq)
    print("Full 2PCA DP == closed form & exact halting prob 1 for n = 0..8 OK")

    for n in range(0, 26):
        cf = closed_form(n)
        is_sq = n >= 1 and math.isqrt(n) ** 2 == n
        assert (cf > Fraction(1, 2)) == is_sq
        assert (cf < Fraction(1, 2)) == (not is_sq)
    print("Closed-form USQUARE strict cutpoint 1/2 verified for n = 0..25 OK")
    print("PASS")


if __name__ == "__main__":
    main()
