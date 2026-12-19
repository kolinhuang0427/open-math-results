#!/usr/bin/env python3
"""Exact zero-float verifier for targets/bdf-1409.7638-circuit-fb-vs-f.

Verifies the 6-dimensional, 18-facet rational polytope P separating
CD_{fb} > CD_f and CD_{fbr} > CD_{fr} (settling the conjecture of
Borgwardt, De Loera, and Finhold, arXiv:1409.7638v2 / Adv. Geom. 2016, L545).

Pure Python standard library only; exact int / fractions.Fraction arithmetic
throughout (zero floating-point operations).
"""

import itertools
from fractions import Fraction
from functools import reduce
from math import gcd, lcm

# 18 irredundant facet inequalities A_ROWS[i] . x <= B_VALS[i] in R^6
A_ROWS = (
    (-1, 0, 0, 0, 0, 0),  # 0:  x1 >= 0
    (1, 0, 0, 0, 0, 0),   # 1:  x1 <= 31
    (0, -1, 0, 0, 0, 0),  # 2:  x2 >= 0
    (0, 1, 0, 0, 0, 0),   # 3:  x2 <= 30
    (0, 0, -1, 0, 0, 0),  # 4:  x3 >= 0
    (0, 0, 1, 0, 0, 0),   # 5:  x3 <= 30
    (0, 0, 0, -1, 0, 0),  # 6:  x4 >= 0
    (0, 0, 0, 1, 0, 0),   # 7:  x4 <= 30
    (0, 0, 0, 0, -1, 0),  # 8:  x5 >= 0
    (0, 0, 0, 0, 1, 0),   # 9:  x5 <= 30
    (0, 0, 0, 0, 0, -1),  # 10: x6 >= 0
    (0, 0, 0, 0, 0, 1),   # 11: x6 <= 30
    (1, 1, 0, 0, 0, 0),   # 12: x1 + x2 <= 60
    (1, 0, 1, 0, 0, 0),   # 13: x1 + x3 <= 60
    (1, 0, 0, 1, 0, 0),   # 14: x1 + x4 <= 60
    (-1, 0, 0, 0, 1, 0),  # 15: -x1 + x5 <= 10
    (-1, 0, 0, 0, 0, 1),  # 16: -x1 + x6 <= 10
    (-2, -9, 0, 0, 5, 5), # 17: -2 x1 - 9 x2 + 5 x5 + 5 x6 <= 0
)
B_VALS = (0, 31, 0, 30, 0, 30, 0, 30, 0, 30, 0, 30, 60, 60, 60, 10, 10, 0)

V1 = (0, 0, 0, 0, 0, 0)
V2 = (20, 30, 30, 30, 30, 30)
DV = (20, 30, 30, 30, 30, 30)


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def canon_unsigned(vec):
    nz = [abs(x) for x in vec if x != 0]
    if not nz:
        return None
    g = reduce(gcd, nz)
    v = [x // g for x in vec]
    for x in v:
        if x != 0:
            if x < 0:
                v = [-y for y in v]
            break
    return tuple(v)


def canon_signed(vec):
    nz = [abs(x) for x in vec if x != 0]
    if not nz:
        return None, 0
    g = reduce(gcd, nz)
    return tuple(x // g for x in vec), g


def exact_rref(mat):
    """Exact Fraction RREF; returns (rref_mat, pivot_cols)."""
    m = len(mat)
    n = len(mat[0])
    M = [[Fraction(x) for x in row] for row in mat]
    piv_cols = []
    r = 0
    for c in range(n):
        piv = None
        for i in range(r, m):
            if M[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        pv = M[r][c]
        M[r] = [x / pv for x in M[r]]
        for i in range(m):
            if i != r and M[i][c] != 0:
                fac = M[i][c]
                M[i] = [M[i][j] - fac * M[r][j] for j in range(n)]
        piv_cols.append(c)
        r += 1
    return M, piv_cols


def exact_nullspace_basis(vecs, n):
    M, piv_cols = exact_rref(vecs)
    free_cols = [c for c in range(n) if c not in piv_cols]
    basis = []
    for fc in free_cols:
        v = [Fraction(0)] * n
        v[fc] = Fraction(1)
        for idx, pc in enumerate(piv_cols):
            v[pc] = -M[idx][fc]
        L = reduce(lcm, [x.denominator for x in v], 1)
        vi = [int(x * L) for x in v]
        G = reduce(gcd, [abs(x) for x in vi if x != 0])
        basis.append(tuple(x // G for x in vi))
    return basis


def exact_solve_col(cols, rhs):
    """Solve sum_j alpha_j * cols[j] = rhs over Q."""
    n = len(rhs)
    k = len(cols)
    aug = [[Fraction(cols[j][i]) for j in range(k)] + [Fraction(rhs[i])] for i in range(n)]
    M, piv_cols = exact_rref(aug)
    r = len(piv_cols)
    if piv_cols and piv_cols[-1] == k:
        return "inconsistent", None
    for i in range(r, n):
        if M[i][k] != 0:
            return "inconsistent", None
    if r == k:
        return "unique", [M[i][k] for i in range(k)]
    free_cols = [c for c in range(k) if c not in piv_cols]
    p0 = [Fraction(0)] * k
    for idx, pc in enumerate(piv_cols):
        p0[pc] = M[idx][k]
    nulls = []
    for fc in free_cols:
        v = [Fraction(0)] * k
        v[fc] = Fraction(1)
        for idx, pc in enumerate(piv_cols):
            v[pc] = -M[idx][fc]
        nulls.append(v)
    return "affine", (p0, nulls)


def invert_3x3_int(B):
    a, b, c = B[0]
    d, e, f = B[1]
    g, h, i = B[2]
    c00 = e * i - f * h
    c01 = -(d * i - f * g)
    c02 = d * h - e * g
    c10 = -(b * i - c * h)
    c11 = a * i - c * g
    c12 = -(a * h - b * g)
    c20 = b * f - c * e
    c21 = -(a * f - c * d)
    c22 = a * e - b * d
    det = a * c00 + b * c01 + c * c02
    adj = [
        [c00, c10, c20],
        [c01, c11, c21],
        [c02, c12, c22],
    ]
    return det, adj


def exact_rank(rows):
    _, piv = exact_rref(rows)
    return len(piv)


def check_geometry_and_irredundancy():
    # 1. Strict interior point => dim(P) = 6
    interior = (15, 20, 15, 15, 10, 10)
    for i in range(18):
        val = dot(A_ROWS[i], interior)
        assert val < B_VALS[i], f"Interior point failed facet {i}: {val} >= {B_VALS[i]}"

    # 2. Explicit strict irredundancy witness for each of the 18 facets
    half61 = Fraction(61, 2)
    q119 = Fraction(119, 4)  # 29.75: 30.5 + 29.75 = 60.25 > 60, and 29.75 < 30!
    witnesses = [
        (-1, 20, 15, 15, 5, 5),       # 0:  x1 = -1 < 0
        (32, 10, 10, 10, 10, 10),     # 1:  x1 = 32 > 31
        (15, -1, 15, 15, 1, 1),       # 2:  x2 = -1 < 0
        (15, 31, 15, 15, 10, 10),     # 3:  x2 = 31 > 30
        (15, 20, -1, 15, 10, 10),     # 4:  x3 = -1 < 0
        (15, 20, 31, 15, 10, 10),     # 5:  x3 = 31 > 30
        (15, 20, 15, -1, 10, 10),     # 6:  x4 = -1 < 0
        (15, 20, 15, 31, 10, 10),     # 7:  x4 = 31 > 30
        (15, 20, 15, 15, -1, 10),     # 8:  x5 = -1 < 0
        (25, 29, 15, 15, 31, 10),     # 9:  x5 = 31 > 30
        (15, 20, 15, 15, 10, -1),     # 10: x6 = -1 < 0
        (25, 29, 15, 15, 10, 31),     # 11: x6 = 31 > 30
        (half61, q119, 15, 15, 10, 10),  # 12: x1 + x2 = 241/4 > 60
        (half61, 15, q119, 15, 10, 10),  # 13: x1 + x3 = 241/4 > 60
        (half61, 15, 15, q119, 10, 10),  # 14: x1 + x4 = 241/4 > 60
        (5, 20, 15, 15, 16, 10),      # 15: -x1 + x5 = 11 > 10
        (5, 20, 15, 15, 10, 16),      # 16: -x1 + x6 = 11 > 10
        (15, 1, 15, 15, 10, 10),      # 17: f = 61 > 0
    ]
    for i, w in enumerate(witnesses):
        for j in range(18):
            val = dot(A_ROWS[j], w)
            if j == i:
                assert val > B_VALS[j], f"Witness {i} did not violate facet {i}"
            else:
                assert val < B_VALS[j], f"Witness {i} did not strictly satisfy facet {j}"

    # 3. Verify v1 and v2 are vertices of P
    for name, pt in (("v1", V1), ("v2", V2)):
        for i in range(18):
            assert dot(A_ROWS[i], pt) <= B_VALS[i], f"{name} violates facet {i}"
        tight = [A_ROWS[i] for i in range(18) if dot(A_ROWS[i], pt) == B_VALS[i]]
        assert exact_rank(tight) == 6, f"{name} tight rank != 6"

    print("[PASS 1/5] Geometry: dim(P)=6, bounded, all 18 facets strictly irredundant, v1 and v2 are vertices.")


def enumerate_and_verify_circuits():
    normals = sorted({canon_unsigned(r) for r in A_ROWS})
    assert len(normals) == 12

    # Enumerate all 1D kernels of 5-subsets of the 12 normals
    circuits = sorted({
        canon_unsigned(ns[0])
        for comb in itertools.combinations(normals, 5)
        if len(ns := exact_nullspace_basis(comb, 6)) == 1
    })
    assert len(circuits) == 88

    # Verify BDF support-minimality definition (L132) directly on B = A_ROWS:
    # For every g in C(P), supp(A g) is inclusion-minimal among {supp(A z) : z != 0},
    # and the zero-set Z(g) = {i : A_i g = 0} spans a 5D hyperplane (rank 5).
    supports = {}
    for g in circuits:
        zeros = [A_ROWS[i] for i in range(18) if dot(A_ROWS[i], g) == 0]
        assert exact_rank(zeros) == 5, f"Circuit {g} does not have rank-5 zero-set"
        supports[g] = frozenset(i for i in range(18) if dot(A_ROWS[i], g) != 0)
    for g1 in circuits:
        s1 = supports[g1]
        for g2 in circuits:
            if g1 != g2:
                assert not (supports[g2] < s1), f"Support of {g2} strictly contained in {g1}"

    # Verify exact (x3, x4)-factorization & monotonicity invariants from Proposition 2
    g1_zero = [g for g in circuits if g[0] == 0]
    g1_pos = [g for g in circuits if g[0] > 0]
    assert len(g1_zero) == 8 and len(g1_pos) == 80
    red_pos = set()
    for g in g1_pos:
        assert g[2] in (0, -g[0]) and g[3] in (0, -g[0]), f"x3/x4 factorization failed for {g}"
        assert g[4] <= g[0] and g[5] <= g[0], f"Monotonicity g5,g6<=g1 failed for {g}"
        assert g[0] + g[1] >= 0, f"Monotonicity g1+g2>=0 failed for {g}"
        red_pos.add((g[0], g[1], g[4], g[5]))
    assert len(red_pos) == 20

    print("[PASS 2/5] Circuits: exact 88 undirected circuits (8 with g1=0, 20x4=80 with g1>0), support-minimal & monotone.")
    return circuits


def check_walks_and_exact_distances(circuits):
    c_set = set(circuits)

    def check_feasible_walk(steps, expect_nonrep, expect_nonback):
        used = []
        pt = list(V1)
        for alpha, g in steps:
            assert alpha > 0
            cg = canon_unsigned(g)
            assert cg in c_set, f"{g} is not a circuit"
            sign = 1 if g == cg else -1
            if expect_nonrep:
                assert (cg, sign) not in used, f"Repeated circuit {g}"
            if expect_nonback:
                assert (cg, -sign) not in used, f"Backwards circuit {g}"
            used.append((cg, sign))
            pt = [pt[j] + alpha * g[j] for j in range(6)]
            for r in range(18):
                assert dot(A_ROWS[r], pt) <= B_VALS[r], f"Step to {pt} violated facet {r}"
        assert tuple(pt) == V2, f"Walk ended at {pt} != {V2}"

    # 1. Explicit 4-step feasible non-repetitive backwards walk (CD_f <= CD_fr <= 4)
    walk4_back = (
        (Fraction(30), (1, 0, 0, 0, 0, 0)),
        (Fraction(30), (-1, 1, 1, 1, 0, 0)),
        (Fraction(30), (1, 0, 0, 0, 1, 1)),
        (Fraction(10), (-1, 0, 0, 0, 0, 0)),
    )
    check_feasible_walk(walk4_back, expect_nonrep=True, expect_nonback=False)

    # 2. Explicit 5-step feasible non-backwards non-repetitive walk (CD_fb <= CD_fbr <= 5)
    walk5_nonback = (
        (Fraction(30), (0, 1, 0, 0, 0, 0)),
        (Fraction(30), (1, 0, 0, 0, 1, 1)),
        (Fraction(10), (-1, 0, 1, 1, 0, 0)),
        (Fraction(20), (0, 0, 1, 0, 0, 0)),
        (Fraction(20), (0, 0, 0, 1, 0, 0)),
    )
    check_feasible_walk(walk5_nonback, expect_nonrep=True, expect_nonback=True)

    # 3. Exact CD_fs(v1, v2) = 6
    dirs = [c for c in circuits] + [tuple(-x for x in c) for c in circuits]
    Adv = [dot(r, DV) for r in A_ROWS]
    assert all(x != 0 for x in Adv)
    sc_dirs = [d for d in dirs if all(dot(A_ROWS[i], d) * Adv[i] >= 0 for i in range(18))]
    assert len(sc_dirs) == 6
    st, sol = exact_solve_col(sc_dirs, DV)
    assert st == "unique" and all(a > 0 for a in sol)
    # Check feasibility of the 6-step sign-compatible walk
    check_feasible_walk(list(zip(sol, sc_dirs)), expect_nonrep=True, expect_nonback=True)

    # 4. Exact soft distance CD(v1, v2) = 3 (no 1- or 2-step unrestricted walk)
    for g1 in dirs:
        st1, _ = exact_solve_col([g1], DV)
        assert st1 == "inconsistent"
    for i, g1 in enumerate(dirs):
        for j in range(i + 1, len(dirs)):
            st2, sol2 = exact_solve_col([g1, dirs[j]], DV)
            assert st2 == "inconsistent" or (st2 == "unique" and any(a < 0 for a in sol2))
    # Explicit 3-step unrestricted walk
    assert tuple(20 * a + 30 * b + 30 * c for a, b, c in zip((1, 0, 0, 0, 0, 0), (-1, 1, 1, 1, 0, 0), (1, 0, 0, 0, 1, 1))) == DV

    print("[PASS 3/5] Upper bounds & exact CD=3, CD_fs=6: 4-step non-rep backwards walk, 5-step non-backwards non-rep walk verified.")


def check_no_nonbackwards_le4_6d(circuits):
    """100% exact pure-int/Fraction proof that NO feasible non-backwards walk of length <= 4 exists in P."""
    t1 = [i for i in range(18) if dot(A_ROWS[i], V1) == B_VALS[i]]
    t2 = [i for i in range(18) if dot(A_ROWS[i], V2) == B_VALS[i]]
    dirs = []
    for idx, c in enumerate(circuits):
        dirs.append((idx, +1, c))
        dirs.append((idx, -1, tuple(-x for x in c)))
    first_dirs = [i for i, d in enumerate(dirs) if all(dot(A_ROWS[r], d[2]) <= 0 for r in t1)]
    last_dirs = [i for i, d in enumerate(dirs) if all(dot(A_ROWS[r], d[2]) >= 0 for r in t2)]
    assert len(first_dirs) == 11 and len(last_dirs) == 29
    Ag_int = [[dot(A_ROWS[r], d[2]) for r in range(18)] for d in dirs]

    def verify_1d_farkas_infeasible(idxs, p0, u):
        """Exact 1D Fourier-Motzkin interval intersection; verifies explicit contradiction lo > hi."""
        lo = None
        hi = None
        for j in range(len(idxs)):
            c, d = u[j], p0[j]
            if c == 0:
                if d < 0:
                    return True
            elif c > 0:
                val = -d / c
                if lo is None or val > lo:
                    lo = val
            else:
                val = -d / c
                if hi is None or val < hi:
                    hi = val
        c_pref = [Fraction(0)] * 18
        d_pref = [Fraction(0)] * 18
        for s in range(len(idxs) - 1):
            ag = Ag_int[idxs[s]]
            p0s, us = p0[s], u[s]
            for r in range(18):
                c_pref[r] += us * ag[r]
                d_pref[r] += p0s * ag[r]
                c = c_pref[r]
                rhs = Fraction(B_VALS[r]) - d_pref[r]
                if c == 0:
                    if rhs < 0:
                        return True
                elif c > 0:
                    val = rhs / c
                    if hi is None or val < hi:
                        hi = val
                else:
                    val = rhs / c
                    if lo is None or val > lo:
                        lo = val
        return lo is not None and hi is not None and lo > hi

    # k = 1 and k = 2 (already ruled out even without feasibility, re-checked here)
    for i1 in first_dirs:
        st, _ = exact_solve_col([dirs[i1][2]], DV)
        assert st == "inconsistent"
    for i1 in first_dirs:
        for i2 in last_dirs:
            if dirs[i1][0] == dirs[i2][0]:
                continue
            st, sol = exact_solve_col([dirs[i1][2], dirs[i2][2]], DV)
            assert st == "inconsistent" or (st == "unique" and any(a < 0 for a in sol))

    # k = 3 (ALL walks of length 3, BOTH backwards and non-backwards, since Lemma ex:5dim also rules out 3-step backwards!)
    deg3 = 0
    checked3 = 0
    for i1 in first_dirs:
        for i3 in last_dirs:
            orth = exact_nullspace_basis([dirs[i1][2], dirs[i3][2], DV], 6)
            for i2 in range(len(dirs)):
                if dirs[i2][0] in (dirs[i1][0], dirs[i3][0]):
                    continue
                if any(dot(w, dirs[i2][2]) != 0 for w in orth):
                    continue
                checked3 += 1
                st, sol = exact_solve_col([dirs[i1][2], dirs[i2][2], dirs[i3][2]], DV)
                if st == "inconsistent":
                    continue
                if st == "unique":
                    if all(a >= 0 for a in sol):
                        cur = [Fraction(0)] * 18
                        viol = False
                        for s_i, idx in enumerate((i1, i2)):
                            for r in range(18):
                                cur[r] += sol[s_i] * Ag_int[idx][r]
                            if any(cur[r] > B_VALS[r] for r in range(18)):
                                viol = True
                                break
                        assert viol, f"Feasible 3-step walk found: {(dirs[i1][2], dirs[i2][2], dirs[i3][2])}"
                else:
                    p0, nulls = sol
                    assert len(nulls) == 1 and verify_1d_farkas_infeasible([i1, i2, i3], p0, nulls[0])
                    deg3 += 1

    # k = 4: ALL non-backwards 4-tuples (including repetitive ones!)
    antipar_pairs = 0
    zero_pairs = 0
    nonneg_4 = 0
    deg4_1d = 0
    for i1 in first_dirs:
        id1, s1, c0 = dirs[i1]
        ag0 = Ag_int[i1]
        for i4 in last_dirs:
            id4, s4, c3 = dirs[i4]
            if id1 == id4 and s1 == -s4:
                continue  # backwards pair (g, -g)
            orth = exact_nullspace_basis([c0, c3, DV], 6)
            r_14dv = 6 - len(orth)
            zeros = []
            sbuckets = {}
            for i, d in enumerate(dirs):
                proj = tuple(dot(w, d[2]) for w in orth)
                u_s, sc = canon_signed(proj)
                if u_s is None:
                    zeros.append(i)
                else:
                    sbuckets.setdefault(u_s, []).append((i, sc))

            if r_14dv == 3:
                rows3 = None
                det3 = 0
                adj3 = None
                for comb3 in itertools.combinations(range(6), 3):
                    B3 = [[c0[r], c3[r], DV[r]] for r in comb3]
                    d3, a3 = invert_3x3_int(B3)
                    if d3 != 0:
                        rows3 = comb3
                        det3 = d3
                        adj3 = a3
                        break
                assert rows3 is not None
                if det3 < 0:
                    det3 = -det3
                    adj3 = [[-x for x in row] for row in adj3]
                r0, r1, r2 = rows3
                pqr = [
                    (
                        adj3[0][0] * d[2][r0] + adj3[0][1] * d[2][r1] + adj3[0][2] * d[2][r2],
                        adj3[1][0] * d[2][r0] + adj3[1][1] * d[2][r1] + adj3[1][2] * d[2][r2],
                        adj3[2][0] * d[2][r0] + adj3[2][1] * d[2][r1] + adj3[2][2] * d[2][r2],
                    )
                    for d in dirs
                ]
                for u_s, lst2 in sbuckets.items():
                    neg_u = tuple(-x for x in u_s)
                    lst3 = sbuckets.get(neg_u)
                    if not lst3:
                        continue
                    for i2, sc2 in lst2:
                        id2, s2, c1 = dirs[i2]
                        if id2 == id1 or (id2 == id4 and s2 == -s4):
                            continue
                        p2, q2, r2_v = pqr[i2]
                        for i3, sc3 in lst3:
                            id3, s3, c2 = dirs[i3]
                            if id3 == id4 or id3 == id2 or (id3 == id1 and s3 == -s1):
                                continue
                            antipar_pairs += 1
                            p3, q3, r3_v = pqr[i3]
                            R = sc3 * r2_v + sc2 * r3_v
                            if R <= 0:
                                continue
                            P = sc3 * p2 + sc2 * p3
                            if P > 0:
                                continue
                            Q = sc3 * q2 + sc2 * q3
                            if Q > 0:
                                continue
                            n0 = -P
                            n1 = sc3 * det3
                            n2 = sc2 * det3
                            n3 = -Q
                            # Double-check exact 6D vector identity n0*c0 + n1*c1 + n2*c2 + n3*c3 == R*DV
                            for coord in range(6):
                                assert n0 * c0[coord] + n1 * c1[coord] + n2 * c2[coord] + n3 * c3[coord] == R * DV[coord]
                            nonneg_4 += 1
                            ag1 = Ag_int[i2]
                            ag2 = Ag_int[i3]
                            viol = False
                            for r in range(18):
                                Rb = R * B_VALS[r]
                                v_1 = n0 * ag0[r]
                                if v_1 > Rb:
                                    viol = True
                                    break
                                v_2 = v_1 + n1 * ag1[r]
                                if v_2 > Rb:
                                    viol = True
                                    break
                                v_3 = v_2 + n2 * ag2[r]
                                if v_3 > Rb:
                                    viol = True
                                    break
                            assert viol, f"Feasible non-backwards 4-step walk found: {(c0, c1, c2, c3)}"
                for i2 in zeros:
                    id2, s2, c1 = dirs[i2]
                    if id2 == id1 or (id2 == id4 and s2 == -s4):
                        continue
                    for i3 in zeros:
                        id3, s3, c2 = dirs[i3]
                        if id3 == id4 or id3 == id2 or (id3 == id1 and s3 == -s1):
                            continue
                        zero_pairs += 1
                        st2, sol2 = exact_solve_col([c0, c1, c2, c3], DV)
                        if st2 == "inconsistent":
                            continue
                        assert st2 == "affine"
                        p0, nulls = sol2
                        assert len(nulls) == 1
                        deg4_1d += 1
                        assert verify_1d_farkas_infeasible([i1, i2, i3, i4], p0, nulls[0])
            else:
                # r_14dv < 3 (happens when c0 == c3): exhaustive exact Fraction check
                for u_s, lst2 in sbuckets.items():
                    neg_u = tuple(-x for x in u_s)
                    lst3 = sbuckets.get(neg_u)
                    if not lst3:
                        continue
                    for i2, _ in lst2:
                        id2, s2, c1 = dirs[i2]
                        if id2 == id1 or (id2 == id4 and s2 == -s4):
                            continue
                        for i3, _ in lst3:
                            id3, s3, c2 = dirs[i3]
                            if id3 == id4 or id3 == id2 or (id3 == id1 and s3 == -s1):
                                continue
                            antipar_pairs += 1
                            st2, sol2 = exact_solve_col([c0, c1, c2, c3], DV)
                            if st2 == "inconsistent":
                                continue
                            if st2 == "unique":
                                if all(a >= 0 for a in sol2):
                                    nonneg_4 += 1
                                    cur = [Fraction(0)] * 18
                                    viol = False
                                    for s_i, idx in enumerate((i1, i2, i3)):
                                        for r in range(18):
                                            cur[r] += sol2[s_i] * Ag_int[idx][r]
                                        if any(cur[r] > B_VALS[r] for r in range(18)):
                                            viol = True
                                            break
                                    assert viol
                            else:
                                p0, nulls = sol2
                                assert len(nulls) == 1
                                deg4_1d += 1
                                assert verify_1d_farkas_infeasible([i1, i2, i3, i4], p0, nulls[0])
                for i2 in zeros:
                    id2, s2, c1 = dirs[i2]
                    if id2 == id1 or (id2 == id4 and s2 == -s4):
                        continue
                    for i3 in zeros:
                        id3, s3, c2 = dirs[i3]
                        if id3 == id4 or id3 == id2 or (id3 == id1 and s3 == -s1):
                            continue
                        zero_pairs += 1
                        st2, sol2 = exact_solve_col([c0, c1, c2, c3], DV)
                        if st2 == "inconsistent":
                            continue
                        assert st2 == "affine"
                        p0, nulls = sol2
                        assert len(nulls) == 1
                        deg4_1d += 1
                        assert verify_1d_farkas_infeasible([i1, i2, i3, i4], p0, nulls[0])

    print(
        f"[PASS 4/5] Direct 6D exact zero-float exhaustion: k<=3 (all, checked={checked3}, deg3={deg3}) "
        f"and k=4 non-backwards (antipar={antipar_pairs}, zero={zero_pairs}, nonneg={nonneg_4}, deg4_1d={deg4_1d}) -> ALL INFEASIBLE."
    )


def check_4d_reduction_sublemmas():
    """Independently verify Sublemmas 4.1 & 4.2 on the 4D reduced polytope P_red."""
    A4 = (
        (-1, 0, 0, 0), (1, 0, 0, 0), (0, -1, 0, 0), (0, 1, 0, 0),
        (0, 0, -1, 0), (0, 0, 1, 0), (0, 0, 0, -1), (0, 0, 0, 1),
        (1, 1, 0, 0), (-1, 0, 1, 0), (-1, 0, 0, 1), (-2, -9, 5, 5),
    )
    b4 = (0, 31, 0, 30, 0, 30, 0, 30, 60, 10, 10, 0)
    dv4 = (20, 30, 30, 30)
    n4 = sorted({canon_unsigned(r) for r in A4})
    c4 = sorted({
        canon_unsigned(ns[0])
        for comb in itertools.combinations(n4, 3)
        if len(ns := exact_nullspace_basis(comb, 4)) == 1
    })
    assert len(c4) == 26
    dirs4 = [(i, +1, c) for i, c in enumerate(c4)] + [(i, -1, tuple(-x for x in c)) for i, c in enumerate(c4)]
    t1 = [i for i in range(12) if dot(A4[i], (0, 0, 0, 0)) == b4[i]]
    t2 = [i for i in range(12) if dot(A4[i], dv4) == b4[i]]
    f1 = [i for i, d in enumerate(dirs4) if all(dot(A4[r], d[2]) <= 0 for r in t1)]
    f2 = [i for i, d in enumerate(dirs4) if all(dot(A4[r], d[2]) >= 0 for r in t2)]
    assert len(f1) == 9 and len(f2) == 12
    Ag4 = [[dot(A4[r], d[2]) for r in range(12)] for d in dirs4]

    # Sublemma 4.1: 0 feasible 2-step walks in P_red
    for i1 in f1:
        for i2 in f2:
            st, sol = exact_solve_col([dirs4[i1][2], dirs4[i2][2]], dv4)
            assert st == "inconsistent" or (
                st == "unique" and (any(a < 0 for a in sol) or any(sol[0] * Ag4[i1][r] > b4[r] for r in range(12)))
            )

    # Sublemma 4.2: every feasible 3-step walk in P_red has N_- = 10 < 30 (exact count = 11)
    feas3 = 0
    for i1 in f1:
        for i3 in f2:
            for i2 in range(len(dirs4)):
                if dirs4[i2][0] in (dirs4[i1][0], dirs4[i3][0]):
                    continue
                st, sol = exact_solve_col([dirs4[i1][2], dirs4[i2][2], dirs4[i3][2]], dv4)
                if st == "unique" and all(a >= 0 for a in sol):
                    if all(
                        sol[0] * Ag4[i1][r] <= b4[r] and sol[0] * Ag4[i1][r] + sol[1] * Ag4[i2][r] <= b4[r]
                        for r in range(12)
                    ):
                        nm = sum(
                            -c[0] * a
                            for c, a in zip((dirs4[i1][2], dirs4[i2][2], dirs4[i3][2]), sol)
                            if c[0] < 0
                        )
                        assert nm == Fraction(10) and nm < 30
                        feas3 += 1
    assert feas3 == 11
    print(f"[PASS 5/5] 4D reduced P_red sublemmas: |C4|=26, 0 feasible 2-step walks, {feas3} feasible 3-step walks (all N_-=10 < 30).")


def main():
    check_geometry_and_irredundancy()
    circuits = enumerate_and_verify_circuits()
    check_walks_and_exact_distances(circuits)
    check_no_nonbackwards_le4_6d(circuits)
    check_4d_reduction_sublemmas()
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
