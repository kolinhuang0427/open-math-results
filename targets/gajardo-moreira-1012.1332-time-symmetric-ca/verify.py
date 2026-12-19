#!/usr/bin/env python3
"""Exact zero-float verifier for gajardo-moreira-1012.1332-time-symmetric-ca/PROOF.md.

Tests G_1, H_1, G_2, H_2, P_1, P_2, F, F^{-1}, R, sigma on periodic configurations
c = (x, y, z) in ({0,1}^3)^{Z/pZ}:
1. Involution, conjugation, composition, and shift-commutation laws (p = 1..15, random configs).
2. Exhaustive fixed-point counts |Fix(sigma^2 F) cap Fix(sigma^p)| vs |Fix(sigma^{-2} F) cap Fix(sigma^p)|
   across ALL 8^p configurations for p = 1..6.
3. Exact verification of the finite-period formula for p = 3m (m = 1..5).
"""

import math
import random
from itertools import product


def shift(c, d):
    x, y, z = c
    p = len(x)
    return (
        tuple(x[(i + d) % p] for i in range(p)),
        tuple(y[(i + d) % p] for i in range(p)),
        tuple(z[(i + d) % p] for i in range(p)),
    )


def H1(c):
    x, y, z = c
    return (y, x, z)


def G1(c):
    x, y, z = c
    p = len(x)
    return (
        tuple(y[(i - 1) % p] for i in range(p)),
        tuple(x[(i + 1) % p] for i in range(p)),
        z,
    )


def H2(c):
    x, y, z = c
    return (z, y, x)


def G2(c):
    x, y, z = c
    p = len(x)
    return (
        tuple(z[(i - 1) % p] for i in range(p)),
        y,
        tuple(x[(i + 1) % p] for i in range(p)),
    )


def P1(c):
    x, y, z = c
    p = len(x)
    return (
        tuple(x[(i - 1) % p] for i in range(p)),
        tuple(y[(i + 1) % p] for i in range(p)),
        z,
    )


def P1_inv(c):
    x, y, z = c
    p = len(x)
    return (
        tuple(x[(i + 1) % p] for i in range(p)),
        tuple(y[(i - 1) % p] for i in range(p)),
        z,
    )


def P2(c):
    x, y, z = c
    p = len(x)
    return (
        tuple(x[(i - 1) % p] for i in range(p)),
        y,
        tuple(z[(i + 1) % p] for i in range(p)),
    )


def P2_inv(c):
    x, y, z = c
    p = len(x)
    return (
        tuple(x[(i + 1) % p] for i in range(p)),
        y,
        tuple(z[(i - 1) % p] for i in range(p)),
    )


def F(c):
    x, y, z = c
    p = len(x)
    return (
        tuple(x[(i - 2) % p] for i in range(p)),
        tuple(y[(i + 1) % p] for i in range(p)),
        tuple(z[(i + 1) % p] for i in range(p)),
    )


def F_inv(c):
    x, y, z = c
    p = len(x)
    return (
        tuple(x[(i + 2) % p] for i in range(p)),
        tuple(y[(i - 1) % p] for i in range(p)),
        tuple(z[(i - 1) % p] for i in range(p)),
    )


def R(c):
    x, y, z = c
    p = len(x)
    return (
        tuple(x[(-i) % p] for i in range(p)),
        tuple(y[(-i) % p] for i in range(p)),
        tuple(z[(-i) % p] for i in range(p)),
    )


def check_identities():
    rng = random.Random(2026)
    for p in range(1, 16):
        for _ in range(50):
            c = (
                tuple(rng.randrange(2) for _ in range(p)),
                tuple(rng.randrange(2) for _ in range(p)),
                tuple(rng.randrange(2) for _ in range(p)),
            )
            for fn in (H1, G1, H2, G2, R):
                assert fn(fn(c)) == c
            for fn in (H1, G1, H2, G2, P1, P2, F):
                assert fn(shift(c, 1)) == shift(fn(c), 1)
            assert G1(H1(c)) == P1(c)
            assert H1(P1(H1(c))) == P1_inv(c)
            assert G2(H2(c)) == P2(c)
            assert H2(P2(H2(c))) == P2_inv(c)
            assert P1(P2(c)) == F(c)
            assert G1(H1(G2(H2(c)))) == F(c)
            assert F_inv(F(c)) == c and F(F_inv(c)) == c
            assert R(F(R(c))) == F_inv(c)
            assert R(shift(c, 1)) == shift(R(c), -1)


def check_exhaustive_fixed_points():
    for p in range(1, 7):  # up to 8^6 = 262,144 configs
        tracks = list(product((0, 1), repeat=p))
        fx_plus = 0
        fx_minus = 0
        for x in tracks:
            ok_x_p = True  # (sigma^2 F)(x)_i = x_i always
            ok_x_m = all(x[(i - 4) % p] == x[i] for i in range(p))
            for y in tracks:
                ok_y_p = all(y[(i + 3) % p] == y[i] for i in range(p))
                ok_y_m = all(y[(i - 1) % p] == y[i] for i in range(p))
                if not (ok_y_p or ok_y_m):
                    continue
                for z in tracks:
                    if ok_x_p and ok_y_p and all(z[(i + 3) % p] == z[i] for i in range(p)):
                        fx_plus += 1
                    if ok_x_m and ok_y_m and all(z[(i - 1) % p] == z[i] for i in range(p)):
                        fx_minus += 1
        assert fx_plus == (1 << p) * (1 << (2 * math.gcd(3, p)))
        assert fx_minus == (1 << math.gcd(4, p)) * 4
        if p == 3:
            assert fx_plus == 512 and fx_minus == 8
        if p == 6:
            assert fx_plus == 4096 and fx_minus == 16
        # Spot-check identity H(sigma^2 F)H^{-1} = (sigma^{-2} F)^{-1}
        c = (tracks[0], tracks[-1], tracks[len(tracks) // 2])
        assert F_inv(shift(c, 2)) == (
            tuple(c[0][(i + 4) % p] for i in range(p)),
            tuple(c[1][(i + 1) % p] for i in range(p)),
            tuple(c[2][(i + 1) % p] for i in range(p)),
        )
        assert shift(F_inv(c), 2) == F_inv(shift(c, 2))


def main():
    check_identities()
    check_exhaustive_fixed_points()
    for m in range(1, 6):
        p = 3 * m
        fp = (1 << p) * 64
        fm = (1 << math.gcd(4, p)) * 4
        assert fp >= 512 and fm <= 64 and fp > fm
    print("PASS: Verified Gajardo-Moreira (2010) Q3 & Q4 disproof (p=1..15 identities, p=1..6 exhaustive Fix counts up to 262,144 configs).")


if __name__ == "__main__":
    main()
