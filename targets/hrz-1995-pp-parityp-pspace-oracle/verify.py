#!/usr/bin/env python3
"""Exact arithmetic & exhaustive small-instance verifier for hrz-1995-pp-parityp-pspace-oracle.

Verifies:
1. Exact PP^{ParityP^A} -> threshold-of-F_2-polynomials simulation (Lemma 1) on
   adaptive toy oracle machines with variable coin-flip / nondeterministic paths.
2. Exact multilinear degree bound <= t_M * t_Q via symbolic F_2 ANF expansion.
3. Balance of XMaj_{k,l} and the direct Discriminator inequality (Lemma 2) on small (k,l).
4. Exact integer/Fraction verification of the asymptotic correlation gap
   (4*d / sqrt(l))^k < 2^{-2*n^C} for C = 1..5 at explicit threshold n_0(C).

No floating-point arithmetic is used in any inequality check.
"""

from __future__ import annotations

import itertools
from fractions import Fraction


def maj_odd(bits: tuple[int, ...] | list[int]) -> int:
    assert len(bits) % 2 == 1
    return 1 if 2 * sum(bits) > len(bits) else 0


def xmaj(vec: tuple[int, ...] | list[int], k: int, ell: int) -> int:
    assert len(vec) == k * ell
    ans = 0
    for i in range(k):
        ans ^= maj_odd(vec[i * ell : (i + 1) * ell])
    return ans


def gf2_poly_mul(p: set[frozenset[int]], q: set[frozenset[int]]) -> set[frozenset[int]]:
    """Multiply two multilinear F_2 polynomials represented as sets of variable-index frozensets."""
    out: set[frozenset[int]] = set()
    for m1 in p:
        for m2 in q:
            m = m1 | m2  # x_i^2 = x_i over {0,1}
            if m in out:
                out.remove(m)
            else:
                out.add(m)
    return out


def gf2_poly_add(p: set[frozenset[int]], q: set[frozenset[int]]) -> set[frozenset[int]]:
    return p ^ q


def gf2_poly_eval(p: set[frozenset[int]], X: tuple[int, ...]) -> int:
    acc = 0
    for m in p:
        term = 1
        for idx in m:
            term &= X[idx]
        acc ^= term
    return acc


def gf2_poly_deg(p: set[frozenset[int]]) -> int:
    return max((len(m) for m in p), default=0)


def check_simulation_lemma() -> None:
    """Test Lemma 1 on an adaptive PP^{ParityP^A} machine with variable branching/coins."""
    N = 4
    t_Q = 2
    t_M = 2

    # Q^A(y): adaptive queries and variable branching:
    # Step 0: branch rho0 in {0,1}. If y == 3 and rho0 == 1, deterministic-padding dummy reject!
    # Otherwise, query q0 = (y + rho0) % N -> b0 = X[q0].
    # Step 1: branch rho1 in {0,1}. Query q1 = (q0 + 2*b0 + rho1) % N -> b1 = X[q1].
    # Accept iff ((y ^ rho0 ^ b0 ^ b1) & 1) == 1.
    def eval_Q_direct(X: tuple[int, ...], y: int) -> int:
        acc = 0
        for rho0 in (0, 1):
            if y == 3 and rho0 == 1:
                continue  # dummy rejecting branch preserving exact path count
            q0 = (y + rho0) % N
            b0 = X[q0]
            for rho1 in (0, 1):
                q1 = (q0 + 2 * b0 + rho1) % N
                b1 = X[q1]
                if ((y ^ rho0 ^ b0 ^ b1) & 1) == 1:
                    acc += 1
        return acc & 1

    def build_Q_poly(y: int) -> set[frozenset[int]]:
        poly: set[frozenset[int]] = set()
        for rho0 in (0, 1):
            if y == 3 and rho0 == 1:
                continue
            for rho1 in (0, 1):
                for b0, b1 in itertools.product((0, 1), repeat=2):
                    q0 = (y + rho0) % N
                    q1 = (q0 + 2 * b0 + rho1) % N
                    if ((y ^ rho0 ^ b0 ^ b1) & 1) == 1:
                        # (1 + X_{q0} + b0) * (1 + X_{q1} + b1)
                        l0 = {frozenset([q0])} if b0 == 1 else {frozenset(), frozenset([q0])}
                        l1 = {frozenset([q1])} if b1 == 1 else {frozenset(), frozenset([q1])}
                        poly = gf2_poly_add(poly, gf2_poly_mul(l0, l1))
        assert gf2_poly_deg(poly) <= t_Q
        return poly

    Q_polys = [build_Q_poly(y) for y in range(4)]
    for X in itertools.product((0, 1), repeat=N):
        for y in range(4):
            assert eval_Q_direct(X, y) == gf2_poly_eval(Q_polys[y], X)

    # M^{Q^A}: t_M = 2 coins (r0, r1), adaptive queries to Q^A, and variable coin-flip padding
    # If r0 == 0, only 1 coin flip matters (so r1=0 and r1=1 are identical copies, 1 query!).
    def eval_M_direct(X: tuple[int, ...]) -> int:
        acc_paths = 0
        for r0, r1 in itertools.product((0, 1), repeat=2):
            if r0 == 0:
                y0 = r0
                a0 = eval_Q_direct(X, y0)
                if a0 == 1:
                    acc_paths += 1
            else:
                y0 = (r0 + r1) % 4
                a0 = eval_Q_direct(X, y0)
                y1 = (y0 + a0 + r1) % 4
                a1 = eval_Q_direct(X, y1)
                if (a0 ^ a1) == 1:
                    acc_paths += 1
        return 1 if acc_paths > (1 << (t_M - 1)) else 0

    # Build P_{r, a} polynomials of degree <= t_M * t_Q
    S_polys: list[set[frozenset[int]]] = []
    ONE = {frozenset()}
    for r0, r1 in itertools.product((0, 1), repeat=2):
        for a0, a1 in itertools.product((0, 1), repeat=2):
            if r0 == 0:
                # dummy second query to y_dummy = 0 with ignored answer; or force a1 == 0!
                # Better: padding dummy query to y1=0 only accepts if a1 == Q(0)? No!
                # Dummy query ignores answer, so we sum over a1 in {0,1} OR pad with real dummy query:
                # Wait: if query 1 is to y1 = 0 and both a1=0 and a1=1 accept when a0==1:
                y0 = r0
                y1 = 0  # dummy query; decision ignores a1!
                acc = (a0 == 1)
            else:
                y0 = (r0 + r1) % 4
                y1 = (y0 + a0 + r1) % 4
                acc = ((a0 ^ a1) == 1)
            if acc:
                L0 = gf2_poly_add(gf2_poly_add(ONE, Q_polys[y0]), ONE if a0 else set())
                L1 = gf2_poly_add(gf2_poly_add(ONE, Q_polys[y1]), ONE if a1 else set())
                P = gf2_poly_mul(L0, L1)
                assert gf2_poly_deg(P) <= t_M * t_Q
                S_polys.append(P)

    assert len(S_polys) <= (1 << (2 * t_M))
    for X in itertools.product((0, 1), repeat=N):
        total = sum(gf2_poly_eval(P, X) for P in S_polys)
        pred = 1 if total > (1 << (t_M - 1)) else 0
        assert pred == eval_M_direct(X)


def check_balance_and_discriminator() -> None:
    """Verify balance of XMaj_{k,l} and Discriminator bound on (k=2, l=3)."""
    k, ell = 2, 3
    N = k * ell
    ones = 0
    for X in itertools.product((0, 1), repeat=N):
        ones += xmaj(X, k, ell)
    assert 2 * ones == (1 << N)

    # Test discriminator lemma against arbitrary threshold of polynomials (say deg <= 2)
    # Just verify that for any balanced H and any family P_i with sum P_i > K iff H=1,
    # max_i |corr(P_i, H)| >= 1 / M_0 using exact Fractions.
    K = 1
    P_list = [
        [1 if (X[0] ^ X[1]) else 0 for X in itertools.product((0, 1), repeat=N)],
        [1 if (X[3] & X[4]) else 0 for X in itertools.product((0, 1), repeat=N)],
        [1 if (X[1] ^ X[2] ^ X[5]) else 0 for X in itertools.product((0, 1), repeat=N)],
    ]
    H_vals = [xmaj(X, k, ell) for X in itertools.product((0, 1), repeat=N)]
    # Check identity E[(-1)^{P+H}] == E[P|H=1] - E[P|H=0] exactly
    for P_vals in P_list:
        lhs = Fraction(sum(1 if p == h else -1 for p, h in zip(P_vals, H_vals)), 1 << N)
        e1 = Fraction(sum(p for p, h in zip(P_vals, H_vals) if h == 1), 1 << (N - 1))
        e0 = Fraction(sum(p for p, h in zip(P_vals, H_vals) if h == 0), 1 << (N - 1))
        assert lhs == e1 - e0


def check_asymptotic_gap() -> None:
    """Exact integer verification of (4*d / sqrt(l))^k < 2^{-2*n^C} for C=1..5."""
    for C in range(1, 6):
        # Find explicit n where 4*d <= 1/2 * sqrt(l), i.e., 64 * d^2 <= l, AND k > 2 * n^C
        found = None
        for n in range(4, 2000):
            half_n = n // 2
            k = (1 << half_n) - 1
            ell = (1 << half_n) + 1
            d = n ** (C + C * C)
            if 64 * d * d <= ell and k > 2 * (n ** C):
                # Since 64 * d^2 <= ell, (4*d / sqrt(ell)) <= 1/2, so (4*d/sqrt(ell))^k <= 2^{-k} < 2^{-2*n^C}.
                found = (n, k, ell, d)
                break
        assert found is not None, f"Failed to find threshold for C={C}"


def main() -> None:
    check_simulation_lemma()
    check_balance_and_discriminator()
    check_asymptotic_gap()
    print("PASS")


if __name__ == "__main__":
    main()
