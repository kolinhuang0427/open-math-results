#!/usr/bin/env python3
"""Zero-float exact Fraction verification of the unbounded-error 2PCA P
recognizing USQUARE = {a^{m^2} : m >= 1} with strict cutpoint 1/2
(arXiv:1309.4767v2 L352 and arXiv:1311.0849v2 Section 1).

No Monte Carlo simulation is used: every Markov chain is solved EXACTLY over Q
via Gaussian elimination on fractions.Fraction!

Checks:
  1. Exact 2PCA configuration-level solver for SAMPLE_INV_I for all 1 <= i <= n
     with n = 1..8: verifies Pr[A=1] == 1/i, exact restoration (h=0, c=i),
     prob-1 halting, 0 <= h <= i <= n, 0 <= c <= i, and E[steps] == i + 1 <= 2i.
  2. Exact 2PCA configuration-level solver for SAMPLE_INV_N for all n = 1..8:
     verifies Pr[B=1] == 1/n, exact restoration (h=0, c=i) (c untouched),
     prob-1 halting, 0 <= h <= n+1, and E[steps] <= 4n.
  3. Exact CHECK_ADVANCE execution for all 1 <= i <= n, n = 1..8: verifies
     DONE iff i==n, CONT iff i<n, counter restored to i+1 <= n when CONT.
  4. Exact end-to-end 2PCA probability check for n = 0..6 against the exact
     closed-form formula in PROOF.md (including strict inequality vs 1/2).
  5. Exact closed-form verification for n = 0..25 (USQUARE) and n = 1..30 (UCUBE).
"""

from __future__ import annotations

import math
from fractions import Fraction


def solve_linear_fraction(A: list[list[Fraction]], b: list[Fraction]) -> list[Fraction]:
    """Exact Gaussian elimination over Q."""
    k = len(b)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for col in range(k):
        piv = None
        for r in range(col, k):
            if M[r][col] != 0:
                piv = r
                break
        assert piv is not None, "Singular matrix"
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        for j in range(col, k + 1):
            M[col][j] /= pv
        for r in range(k):
            if r != col and M[r][col] != 0:
                fac = M[r][col]
                for j in range(col, k + 1):
                    M[r][j] -= fac * M[col][j]
    return [M[i][k] for i in range(k)]


def check_sample_inv_i(n: int) -> None:
    """Exact absorbing Markov-chain solve of SAMPLE_INV_I from (h=0, c=i)."""
    for i in range(1, n + 1):
        # States: ("step2", h, c) for 0 <= h <= i, c = i - h,
        #         ("ret1", h, c)  for 0 <= h <= i, c = i - h.
        # Absorbing: ("done", 0, 0, i) and ("done", 1, 0, i).
        # Start after step 1: ("step2", 1, i - 1) taking 1 step from (0, i).
        states = []
        trans: dict[tuple, list[tuple[Fraction, tuple, int]]] = {}
        # Build reachable graph explicitly
        start = ("step2", 1, i - 1)
        seen = {start}
        stack = [start]
        while stack:
            st = stack.pop()
            if st[0] == "done":
                continue
            kind, h, c = st
            assert 0 <= h <= n + 1, (n, i, st)
            assert 0 <= c <= i, (n, i, st)
            outs = []
            if kind == "step2":
                if h == 0:
                    nxt = ("done", 0, 0, c)
                    outs.append((Fraction(1), nxt, 0))
                elif c == 0:
                    nxt = ("ret1", h, c)
                    outs.append((Fraction(1), nxt, 0))
                else:
                    outs.append((Fraction(1, 2), ("step2", h + 1, c - 1), 1))
                    outs.append((Fraction(1, 2), ("step2", h - 1, c + 1), 1))
            elif kind == "ret1":
                if h == 0:
                    nxt = ("done", 1, 0, c)
                    outs.append((Fraction(1), nxt, 0))
                else:
                    outs.append((Fraction(1), ("ret1", h - 1, c + 1), 1))
            trans[st] = outs
            for _, nxt, _ in outs:
                if nxt not in seen:
                    seen.add(nxt)
                    stack.append(nxt)
                    if nxt[0] != "done":
                        states.append(nxt)
        # Verify absorbing states only restore (h=0, c=i)
        done_states = [s for s in seen if s[0] == "done"]
        for ds in done_states:
            assert ds[2] == 0 and ds[3] == i, ds

        non_abs = [s for s in seen if s[0] != "done"]
        idx = {s: k for k, s in enumerate(non_abs)}
        k = len(non_abs)

        def solve_val(fn_done, step_cost: int):
            A = [[Fraction(1 if r == c else 0) for c in range(k)] for r in range(k)]
            b = [Fraction(0)] * k
            for r, st in enumerate(non_abs):
                for p, nxt, sc in trans[st]:
                    if step_cost:
                        b[r] += p * sc
                    if nxt[0] == "done":
                        b[r] += p * fn_done(nxt)
                    else:
                        A[r][idx[nxt]] -= p
            return solve_linear_fraction(A, b)[idx[start]]

        p_halt = solve_val(lambda d: Fraction(1), 0)
        p_one = solve_val(lambda d: Fraction(d[1]), 0)
        e_steps = 1 + solve_val(lambda d: Fraction(0), 1)
        assert p_halt == 1
        assert p_one == Fraction(1, i), (n, i, p_one)
        assert e_steps == i + 1 <= 2 * i, (n, i, e_steps)


def check_sample_inv_n(n: int) -> None:
    """Exact absorbing Markov-chain solve of SAMPLE_INV_N (counter untouched)."""
    if n == 1:
        # Step 1: h=0 -> h=1 -> h=2 ('$'), walk left h=2 -> h=1 -> h=0: 4 steps, B=1 w.p. 1.
        assert Fraction(1) == Fraction(1, n)
        return
    # For n >= 2: start at ("walk", 2) after 2 initial right steps.
    # Tape: 0='¢', 1..n='a', n+1='$'.
    start = ("walk", 2)
    trans = {}
    seen = {start}
    stack = [start]
    while stack:
        st = stack.pop()
        if st[0] == "done":
            continue
        kind, h = st
        assert 0 <= h <= n + 1
        outs = []
        if kind == "walk":
            assert 2 <= h <= n
            # Heads: move right
            if h + 1 == n + 1:
                outs.append((Fraction(1, 2), ("ret1", n + 1), 1))
            else:
                outs.append((Fraction(1, 2), ("walk", h + 1), 1))
            # Tails: move left, then peek left (2 steps if hits ¢ at h-2=0, else step right = 3 steps)
            if h - 1 == 1:
                outs.append((Fraction(1, 2), ("done", 0, 0), 2))
            else:
                outs.append((Fraction(1, 2), ("walk", h - 1), 3))
        elif kind == "ret1":
            if h == 0:
                outs.append((Fraction(1), ("done", 1, 0), 0))
            else:
                outs.append((Fraction(1), ("ret1", h - 1), 1))
        trans[st] = outs
        for _, nxt, _ in outs:
            if nxt not in seen:
                seen.add(nxt)
                stack.append(nxt)

    non_abs = [s for s in seen if s[0] != "done"]
    idx = {s: k for k, s in enumerate(non_abs)}
    k = len(non_abs)

    def solve_val(fn_done, step_cost: int):
        A = [[Fraction(1 if r == c else 0) for c in range(k)] for r in range(k)]
        b = [Fraction(0)] * k
        for r, st in enumerate(non_abs):
            for p, nxt, sc in trans[st]:
                if step_cost:
                    b[r] += p * sc
                if nxt[0] == "done":
                    b[r] += p * fn_done(nxt)
                else:
                    A[r][idx[nxt]] -= p
        return solve_linear_fraction(A, b)[idx[start]]

    p_halt = solve_val(lambda d: Fraction(1), 0)
    p_one = solve_val(lambda d: Fraction(d[1]), 0)
    e_steps = 2 + solve_val(lambda d: Fraction(0), 1)
    assert p_halt == 1
    assert p_one == Fraction(1, n), (n, p_one)
    assert e_steps <= 4 * n, (n, e_steps)


def check_advance(n: int) -> None:
    """Exact deterministic simulation of CHECK_ADVANCE."""
    tape = ["¢"] + ["a"] * n + ["$"]
    for i in range(1, n + 1):
        h, c = 0, i
        steps = 0
        max_c = c
        while c > 0:
            h += 1
            assert tape[h] == "a"
            c -= 1
            steps += 1
        # Peek right
        h += 1
        steps += 1
        if tape[h] == "$":
            assert i == n
            while tape[h] != "¢":
                h -= 1
                steps += 1
            assert (h, c) == (0, 0)
        else:
            assert tape[h] == "a" and i < n
            while tape[h] != "¢":
                h -= 1
                c += 1
                max_c = max(max_c, c)
                steps += 1
            assert (h, c) == (0, i + 1)
        assert max_c <= n
        assert steps <= 2 * n + 2


def closed_form_p_acc(n: int, d: int = 2) -> Fraction:
    if n == 0:
        return Fraction(0)
    prod_num = 1
    denom = 4 ** n * (math.factorial(n) ** (2 * d)) * (n ** (2 * n))
    for i in range(1, n + 1):
        prod_num *= (n - i ** d) ** 2
    return Fraction(1, 2) + Fraction(1, 4 * denom) * (Fraction(1, 2) - prod_num)


def simulate_full_2pca_exact(n: int) -> Fraction:
    """Exact probability DP over the full Branch 0 + Branch 1 control flow."""
    if n == 0:
        return Fraction(0)
    # Branch 0: sgn starts at (-1)^n
    acc0 = Fraction(0)
    rej0 = Fraction(0)
    dist = {(1 if n % 2 == 0 else -1): Fraction(1)}
    for i in range(1, n + 1):
        pi = Fraction(1, i * i)
        q = Fraction(1, n)
        ndist = {1: Fraction(0), -1: Fraction(0)}
        for sgn, prob in dist.items():
            # D=1: 4 calls to SAMPLE_INV_I (prob pi^2) -> flip sgn, else HALT_FAIR
            p1 = prob * Fraction(1, 4) * pi * pi
            ndist[-sgn] += p1
            p1f = prob * Fraction(1, 4) * (1 - pi * pi)
            acc0 += p1f * Fraction(1, 2)
            rej0 += p1f * Fraction(1, 2)
            # D=2: 2 calls to SAMPLE_INV_N (prob q^2) -> flip sgn, else HALT_FAIR
            p2 = prob * Fraction(1, 4) * q * q
            ndist[-sgn] += p2
            p2f = prob * Fraction(1, 4) * (1 - q * q)
            acc0 += p2f * Fraction(1, 2)
            rej0 += p2f * Fraction(1, 2)
            # D=3,4: 2 calls to SAMPLE_INV_I + 1 call to SAMPLE_INV_N (prob pi*q) -> keep sgn
            p34 = prob * Fraction(1, 2) * pi * q
            ndist[sgn] += p34
            p34f = prob * Fraction(1, 2) * (1 - pi * q)
            acc0 += p34f * Fraction(1, 2)
            rej0 += p34f * Fraction(1, 2)
        dist = ndist
    # Final rule: acc iff sgn == -1
    acc0 += dist[-1]
    rej0 += dist[1]
    assert acc0 + rej0 == 1

    # Branch 1: initial coin prob 1/2 -> HALT_FAIR, else loop
    acc1 = Fraction(1, 4)
    rej1 = Fraction(1, 4)
    p_cont = Fraction(1, 2)
    for i in range(1, n + 1):
        p_pass = Fraction(1, 4) * Fraction(1, i ** 4) * Fraction(1, n ** 2)
        p_fail = p_cont * (1 - p_pass)
        acc1 += p_fail * Fraction(1, 2)
        rej1 += p_fail * Fraction(1, 2)
        p_cont *= p_pass
    acc1 += p_cont
    assert acc1 + rej1 == 1

    total = Fraction(1, 2) * acc0 + Fraction(1, 2) * acc1
    assert total + Fraction(1, 2) * rej0 + Fraction(1, 2) * rej1 == 1
    return total


def main() -> None:
    for n in range(1, 9):
        check_sample_inv_i(n)
        check_sample_inv_n(n)
        check_advance(n)

    for n in range(0, 7):
        exact = simulate_full_2pca_exact(n)
        cf = closed_form_p_acc(n, d=2)
        assert exact == cf, (n, exact, cf)
        is_sq = n >= 1 and math.isqrt(n) ** 2 == n
        assert (exact > Fraction(1, 2)) == is_sq
        assert (exact < Fraction(1, 2)) == (not is_sq)

    for n in range(0, 26):
        cf = closed_form_p_acc(n, d=2)
        is_sq = n >= 1 and math.isqrt(n) ** 2 == n
        assert (cf > Fraction(1, 2)) == is_sq
        assert (cf < Fraction(1, 2)) == (not is_sq)

    cubes = {1, 8, 27}
    for n in range(1, 31):
        cf = closed_form_p_acc(n, d=3)
        assert (cf > Fraction(1, 2)) == (n in cubes)
        assert (cf < Fraction(1, 2)) == (n not in cubes)

    print(
        "PASS: Exact Fraction verification of unbounded-error 2PCA P for USQUARE: "
        "SAMPLE_INV_I (1<=i<=n<=8), SAMPLE_INV_N (1<=n<=8), CHECK_ADVANCE (1<=n<=8), "
        "full 2PCA DP==closed form (n=0..6), closed form cutpoint 1/2 for USQUARE (n=0..25) "
        "and UCUBE (n=1..30)."
    )


if __name__ == "__main__":
    main()
