#!/usr/bin/env python3
"""Deterministic, zero-float verifier for grandjean-icalp2018.128-subshift-inf-dirs.

Verifies Lemmas 1-4 and Proposition 5 of PROOF.md for the binary Z^d-subshift
X_d (d >= 3) built from u_n = (n, n^2, n^3), A_n = {(x, k*n^2, k*n^3)}, and
B_n = {(l*n, y, n + l*n^3)} (n >= 2). Uses integer arithmetic only (no float, no /).
"""

import ast
import math
import os
import sys


def u_vec(n: int) -> tuple[int, int, int]:
    return (n, n * n, n * n * n)


def in_A(n: int, p: tuple[int, int, int]) -> bool:
    _, y, z = p
    n2 = n * n
    return (y % n2 == 0) and (z == (y // n2) * n2 * n)


def in_B(n: int, p: tuple[int, int, int]) -> bool:
    x, _, z = p
    n3 = n * n * n
    return (x % n == 0) and (z == n + (x // n) * n3)


def x_n(n: int, p: tuple[int, int, int]) -> int:
    return 1 if (in_A(n, p) or in_B(n, p)) else 0


def check_no_floats_or_truediv() -> None:
    path = os.path.abspath(__file__)
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"float constant forbidden: {node.value}")
        if isinstance(node, ast.Div):
            raise AssertionError("true division '/' forbidden")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            raise AssertionError("float() call forbidden")


def check_lemma1_separation() -> int:
    pairs = 0
    for n in range(2, 13):
        n2 = n * n
        n3 = n2 * n
        for k in range(-5, 6):
            for l in range(-5, 6):
                zA = k * n3
                zB = n + l * n3
                gap = abs(zA - zB)
                assert gap >= n, (n, k, l, gap)
                assert gap == n * abs((k - l) * n2 - 1)
                # Explicit point disjointness check on intersections of projections.
                assert not (in_A(n, (l * n, k * n2, zA)) and in_B(n, (l * n, k * n2, zA)))
                if k != l:
                    assert abs(k * n3 - l * n3) >= n3 >= n
                pairs += 1
    return pairs


def check_lemma2_stabilizer_and_slopes() -> tuple[int, int]:
    # 1. Verify u_n periodicity and exact stabilizer on a probe set for n=2..8,
    #    plus exhaustive box check covering multiple periods for n=2, 3.
    stab_checks = 0
    for n in range(2, 9):
        u = u_vec(n)
        n2 = n * n
        n3 = n2 * n
        probes = []
        for t in range(-2, 3):
            for s in range(-2 * n, 2 * n + 1):
                probes.append((s, t * n2, t * n3))
                probes.append((t * n, s, n + t * n3))
                probes.append((s, t * n2 + 1, t * n3))
                probes.append((t * n + 1, s, n + t * n3))
        for m in (-2, -1, 0, 1, 2):
            mv = (m * u[0], m * u[1], m * u[2])
            for p in probes:
                assert x_n(n, p) == x_n(n, (p[0] + mv[0], p[1] + mv[1], p[2] + mv[2]))
                stab_checks += 1
        # Verify the proof's two killer witnesses: (1 - v1, v2, v3) and (v1, 1 - v2, n + v3).
        if n <= 4:
            bound1 = 2 * n
            bound2 = 2 * n2 if n == 2 else n2
            bound3 = 2 * n3 if n == 2 else n3
            found = []
            # Key witnesses only need x = 1 - v1, y = 1 - v2, and p in {(0,0,0), (0,0,n)}
            # plus full probe check on any candidate surviving those 2 witnesses.
            for v1 in range(-bound1, bound1 + 1):
                for v2 in range(-bound2, bound2 + 1):
                    for v3 in range(-bound3, bound3 + 1):
                        if x_n(n, (1, v2, v3)) != 1:
                            continue
                        if x_n(n, (v1, 1, n + v3)) != 1:
                            continue
                        if all(x_n(n, p) == x_n(n, (p[0] + v1, p[1] + v2, p[2] + v3)) for p in probes):
                            found.append((v1, v2, v3))
                            stab_checks += 1
            want = []
            for m in range(-3, 4):
                cand = (m * u[0], m * u[1], m * u[2])
                if abs(cand[0]) <= bound1 and abs(cand[1]) <= bound2 and abs(cand[2]) <= bound3:
                    want.append(cand)
            assert sorted(found) == sorted(want), (n, found, want)
            assert (u in found) and ((-u[0], -u[1], -u[2]) in found) and ((0, 0, 0) in found)
            # Specifically confirm n=2 catches m = -2, -1, 0, 1, 2 (multiple periods).
            if n == 2:
                assert len(found) == 5
        # Verify primitive direction gcd and exact non-coplanarity check.
        assert math.gcd(u[0], u[1], u[2]) == n
        assert (u[0] // n, u[1] // n, u[2] // n) == (1, n, n2)

    # 2. Slopes pairwise distinct and exact Vandermonde determinant for all triples 2 <= n1 < n2 < n3 <= 12.
    slopes = set()
    for n in range(2, 13):
        u = u_vec(n)
        g1 = math.gcd(u[0], u[1])
        g2 = math.gcd(u[0], u[2])
        s = ((u[0] // g1, u[1] // g1), (u[0] // g2, u[2] // g2))
        assert s == ((1, n), (1, n * n))
        assert s not in slopes
        slopes.add(s)
    triples = 0
    for n1 in range(2, 13):
        for n2 in range(n1 + 1, 13):
            for n3 in range(n2 + 1, 13):
                a, b, c = u_vec(n1), u_vec(n2), u_vec(n3)
                det = (
                    a[0] * (b[1] * c[2] - b[2] * c[1])
                    - a[1] * (b[0] * c[2] - b[2] * c[0])
                    + a[2] * (b[0] * c[1] - b[1] * c[0])
                )
                want = n1 * n2 * n3 * (n2 - n1) * (n3 - n1) * (n3 - n2)
                assert det == want and det != 0
                triples += 1
    return stab_checks, triples


def check_lemma3_balls_and_limits() -> int:
    # Verify every ball B_inf(p, R) with n > 2R intersects at most one line of C_n.
    balls_checked = 0
    for R in (1, 2, 3):
        for n in (2 * R + 1, 2 * R + 2):
            u = u_vec(n)
            # Sample around A_n line, B_n line, midpoint (0, 0, 2n), and near-misses.
            centers = [
                (0, 0, 0),
                (1, 0, 0),
                (0, R, 0),
                (0, 0, R),
                (0, 0, n),
                (R, 0, n),
                (0, 1, n),
                (0, 0, 2 * n),
                (u[0], u[1], u[2]),
                (0, 0, u[2] // 2),
            ]
            for c in centers:
                ones = []
                for dx in range(-R, R + 1):
                    for dy in range(-R, R + 1):
                        for dz in range(-R, R + 1):
                            q = (c[0] + dx, c[1] + dy, c[2] + dz)
                            if x_n(n, q) == 1:
                                ones.append(q)
                if len(ones) >= 2:
                    xs = {q[0] for q in ones}
                    ys = {q[1] for q in ones}
                    zs = {q[2] for q in ones}
                    assert len(zs) == 1 and ((len(ys) == 1) ^ (len(xs) == 1)), (R, n, c, ones)
                    if len(ys) == 1:
                        # Must be full e_1-line slice through ones[0].
                        q0 = ones[0]
                        assert len(ones) == 2 * R + 1
                        assert xs == set(range(c[0] - R, c[0] + R + 1))
                        assert ys == {q0[1]} and zs == {q0[2]}
                    else:
                        q0 = ones[0]
                        assert len(ones) == 2 * R + 1
                        assert ys == set(range(c[1] - R, c[1] + R + 1))
                        assert xs == {q0[0]} and zs == {q0[2]}
                balls_checked += 1

        # Explicit limit-point convergence checks on B_inf(0, R) for z0 = (1, -1, 2).
        z0 = (1, -1, 2)
        n_lim = 2 * R + 5
        for dx in range(-R, R + 1):
            for dy in range(-R, R + 1):
                for dz in range(-R, R + 1):
                    z = (dx, dy, dz)
                    # All-zero limit: shift by (0, 0, 2*n_lim)
                    assert x_n(n_lim, (z[0], z[1], z[2] + 2 * n_lim)) == 0
                    # Single e_1-line through z0: shift by -z0
                    want1 = 1 if (z[1] == z0[1] and z[2] == z0[2]) else 0
                    assert x_n(n_lim, (z[0] - z0[0], z[1] - z0[1], z[2] - z0[2])) == want1
                    # Single e_2-line through z0: shift by (0, 0, n_lim) - z0
                    want2 = 1 if (z[0] == z0[0] and z[2] == z0[2]) else 0
                    assert x_n(n_lim, (z[0] - z0[0], z[1] - z0[1], z[2] + n_lim - z0[2])) == want2
    return balls_checked


def check_lemma4_dim4() -> int:
    def x_n4(n: int, p: tuple[int, int, int, int]) -> int:
        return x_n(n, (p[0], p[1], p[2])) if p[3] == 0 else 0

    checks = 0
    for n in range(2, 6):
        u4 = (n, n * n, n * n * n, 0)
        probes = [(0, 0, 0, 0), (0, 0, n, 0), (1, 0, 0, 0), (0, 1, n, 0), (0, 0, 0, 1)]
        for p in probes:
            assert x_n4(n, p) == x_n4(n, (p[0] + u4[0], p[1] + u4[1], p[2] + u4[2], p[3] + u4[3]))
            checks += 1
        # Any nonzero fourth coordinate w != 0 fails at p = (0, 0, 0, 0).
        for w in (-2, -1, 1, 2):
            assert x_n4(n, (0, 0, 0, w)) == 0 != 1 == x_n4(n, (0, 0, 0, 0))
            checks += 1
    return checks


def check_prop5_decidability_and_complexity() -> int:
    # Verify finite-box reduction M1, M2 and upper bound <= 12 * (2R + 1)^9.
    tested = 0
    for R in range(1, 21):
        side = 2 * R + 1
        total_ub = 1 + 2 * side * side
        for n in range(2, 2 * R + 1):
            M1 = (R + 1) * n + R + 1
            M2 = (R + 1) * n * n + R + 1
            n3 = n * n * n
            assert M1 <= side * n
            assert M2 <= side * n * n
            assert 2 * M1 + 1 <= 3 * side * n
            assert 2 * M2 + 1 <= 3 * side * n * n
            total_ub += (2 * M1 + 1) * (2 * M2 + 1) * n3
            # Spot-check that shifts beyond (R+1)*n + R miss B_n and beyond (R+1)*n^2 + R miss A_n.
            if R <= 4 and n <= 4:
                for p3 in range(n3):
                    p1_far = M1
                    p2_far = M2
                    for dz in range(-R, R + 1):
                        for dx in range(-R, R + 1):
                            assert not in_B(n, (p1_far + dx, 0, p3 + dz))
                            assert not in_B(n, (-p1_far + dx, 0, p3 + dz))
                        for dy in range(-R, R + 1):
                            assert not in_A(n, (0, p2_far + dy, p3 + dz))
                            assert not in_A(n, (0, -p2_far + dy, p3 + dz))
                    tested += 1
        assert total_ub <= 12 * (side ** 9), (R, total_ub)
    return tested


def main() -> int:
    check_no_floats_or_truediv()
    sep = check_lemma1_separation()
    stab, triples = check_lemma2_stabilizer_and_slopes()
    balls = check_lemma3_balls_and_limits()
    dim4 = check_lemma4_dim4()
    box = check_prop5_decidability_and_complexity()
    print(
        f"ALL_CHECKS_PASSED (sep={sep}, stab={stab}, triples={triples}, "
        f"balls={balls}, dim4={dim4}, box={box})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
