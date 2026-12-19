"""Independent zero-float verifier for targets/bdf-1409.7638-circuit-fb-vs-f/PROOF.md.

Written strictly from primary source (arXiv:1409.7638v2, CircuitDiameterHierarchy.tex) and
PROOF.md before reading verify.py. Uses only Python stdlib int/Fraction (zero floats, zero /).
"""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations
from math import gcd


def build_polytope():
    # 18 rows B_i x <= d_i matching PROOF.md L49-53
    rows = [
        (-1, 0, 0, 0, 0, 0),   # 0: -x1 <= 0
        (1, 0, 0, 0, 0, 0),    # 1: x1 <= 31
        (0, -1, 0, 0, 0, 0),   # 2: -x2 <= 0
        (0, 1, 0, 0, 0, 0),    # 3: x2 <= 30
        (0, 0, -1, 0, 0, 0),   # 4: -x3 <= 0
        (0, 0, 1, 0, 0, 0),    # 5: x3 <= 30
        (0, 0, 0, -1, 0, 0),   # 6: -x4 <= 0
        (0, 0, 0, 1, 0, 0),    # 7: x4 <= 30
        (0, 0, 0, 0, -1, 0),   # 8: -x5 <= 0
        (0, 0, 0, 0, 1, 0),    # 9: x5 <= 30
        (0, 0, 0, 0, 0, -1),   # 10: -x6 <= 0
        (0, 0, 0, 0, 0, 1),    # 11: x6 <= 30
        (1, 1, 0, 0, 0, 0),    # 12: x1+x2 <= 60
        (1, 0, 1, 0, 0, 0),    # 13: x1+x3 <= 60
        (1, 0, 0, 1, 0, 0),    # 14: x1+x4 <= 60
        (-1, 0, 0, 0, 1, 0),   # 15: -x1+x5 <= 10
        (-1, 0, 0, 0, 0, 1),   # 16: -x1+x6 <= 10
        (-2, -9, 0, 0, 5, 5),  # 17: -2x1-9x2+5x5+5x6 <= 0
    ]
    rhs = [0, 31, 0, 30, 0, 30, 0, 30, 0, 30, 0, 30, 60, 60, 60, 10, 10, 0]
    v1 = (0, 0, 0, 0, 0, 0)
    v2 = (20, 30, 30, 30, 30, 30)
    return rows, rhs, v1, v2


def dot_i(a, b) -> int:
    acc = 0
    for x, y in zip(a, b):
        acc += x * y
    return acc


def dot_f(a, b) -> Fraction:
    acc = Fraction(0)
    for x, y in zip(a, b):
        acc += x * y
    return acc


def prim_vec(vec):
    g = 0
    for x in vec:
        g = gcd(g, abs(x))
    if g == 0:
        return tuple(0 for _ in vec)
    return tuple(x // g for x in vec)


def frac_vec_to_prim_int(fvec):
    den_lcm = 1
    for f in fvec:
        d = f.denominator
        den_lcm = (den_lcm * d) // gcd(den_lcm, d)
    ivec = [f.numerator * (den_lcm // f.denominator) for f in fvec]
    return prim_vec(ivec)


def rref_frac(mat: list[list[Fraction]]):
    if not mat:
        return [], []
    m = len(mat)
    n = len(mat[0])
    a = [list(row) for row in mat]
    pivs = []
    r = 0
    for c in range(n):
        piv = None
        for i in range(r, m):
            if a[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        a[r], a[piv] = a[piv], a[r]
        pv = a[r][c]
        a[r] = [Fraction(x, pv) for x in a[r]]
        for i in range(m):
            if i != r and a[i][c] != 0:
                fac = a[i][c]
                a[i] = [a[i][j] - fac * a[r][j] for j in range(n)]
        pivs.append(c)
        r += 1
        if r == m:
            break
    return a, pivs


def nullspace_int_basis(rows_int, dim: int):
    fmat = [[Fraction(x) for x in r] for r in rows_int]
    a, pivs = rref_frac(fmat)
    pset = set(pivs)
    free_cols = [c for c in range(dim) if c not in pset]
    basis = []
    for fc in free_cols:
        fv = [Fraction(0)] * dim
        fv[fc] = Fraction(1)
        for ri, pc in enumerate(pivs):
            fv[pc] = -a[ri][fc]
        basis.append(frac_vec_to_prim_int(fv))
    return basis


def solve_linear_system_frac(cols_int, target_int):
    """Solve sum alpha_j cols_int[j] == target_int.
    Returns (status, p0, null_basis) where status in ('none', 'unique', 'affine').
    """
    m = len(target_int)
    k = len(cols_int)
    aug = [[Fraction(cols_int[j][i]) for j in range(k)] + [Fraction(target_int[i])] for i in range(m)]
    a, pivs = rref_frac(aug)
    if k in pivs:
        return "none", None, []
    pset = set(pivs)
    p0 = [Fraction(0)] * k
    for ri, pc in enumerate(pivs):
        p0[pc] = a[ri][k]
    free_cols = [c for c in range(k) if c not in pset]
    if not free_cols:
        return "unique", p0, []
    nb = []
    for fc in free_cols:
        u = [Fraction(0)] * k
        u[fc] = Fraction(1)
        for ri, pc in enumerate(pivs):
            u[pc] = -a[ri][fc]
        nb.append(u)
    return "affine", p0, nb


def det3(c0, c1, c2) -> int:
    return (
        c0[0] * (c1[1] * c2[2] - c1[2] * c2[1])
        - c1[0] * (c0[1] * c2[2] - c0[2] * c2[1])
        + c2[0] * (c0[1] * c1[2] - c0[2] * c1[1])
    )


def adj3_solve(c0, c1, c2, rhs):
    """Return (det, n0, n1, n2) with det * alpha_j == n_j."""
    d = det3(c0, c1, c2)
    n0 = det3(rhs, c1, c2)
    n1 = det3(c0, rhs, c2)
    n2 = det3(c0, c1, rhs)
    return d, n0, n1, n2


def check_prop1(rows, rhs, v1, v2):
    # Interior point
    x0 = (15, 20, 15, 15, 10, 10)
    assert all(dot_i(r, x0) < d for r, d in zip(rows, rhs))
    # 18 strict irredundancy witnesses from PROOF.md L67-84
    wits = [
        (-1, 20, 15, 15, 5, 5),
        (32, 10, 10, 10, 10, 10),
        (15, -1, 15, 15, 1, 1),
        (15, 31, 15, 15, 10, 10),
        (15, 20, -1, 15, 10, 10),
        (15, 20, 31, 15, 10, 10),
        (15, 20, 15, -1, 10, 10),
        (15, 20, 15, 31, 10, 10),
        (15, 20, 15, 15, -1, 10),
        (25, 29, 15, 15, 31, 10),
        (15, 20, 15, 15, 10, -1),
        (25, 29, 15, 15, 10, 31),
        (Fraction(61, 2), Fraction(119, 4), 15, 15, 10, 10),
        (Fraction(61, 2), 15, Fraction(119, 4), 15, 10, 10),
        (Fraction(61, 2), 15, 15, Fraction(119, 4), 10, 10),
        (5, 20, 15, 15, 16, 10),
        (5, 20, 15, 15, 10, 16),
        (15, 1, 15, 15, 10, 10),
    ]
    for i, w in enumerate(wits):
        fw = [Fraction(x) for x in w]
        for j, (r, d) in enumerate(zip(rows, rhs)):
            val = dot_f([Fraction(x) for x in r], fw)
            if j == i:
                assert val > d, f"witness {i} fails own facet"
            else:
                assert val < d, f"witness {i} fails facet {j}: {val} >= {d}"
    # Vertices v1, v2
    for v, expected_tight in (
        (v1, {0, 2, 4, 6, 8, 10, 17}),
        (v2, {3, 5, 7, 9, 11, 15, 16}),
    ):
        assert all(dot_i(r, v) <= d for r, d in zip(rows, rhs))
        tight = {i for i, (r, d) in enumerate(zip(rows, rhs)) if dot_i(r, v) == d}
        assert tight == expected_tight
        _, pivs = rref_frac([[Fraction(x) for x in rows[i]] for i in sorted(tight)])
        assert len(pivs) == 6
    print("  Prop 1 (interior, 18 strict irredundancy witnesses, vertices v1/v2): PASS")


def enumerate_all_circuits_raw(rows):
    # Extract distinct normal directions up to sign
    norm_set = set()
    for r in rows:
        p = prim_vec(r)
        # Canonicalize first nonzero positive
        for x in p:
            if x != 0:
                if x < 0:
                    p = tuple(-y for y in p)
                break
        norm_set.add(p)
    normals = sorted(norm_set)
    assert len(normals) == 12

    undir = set()
    for comb_n in combinations(normals, 5):
        nb = nullspace_int_basis(list(comb_n), 6)
        if len(nb) == 1:
            g = nb[0]
            for x in g:
                if x != 0:
                    if x < 0:
                        g = tuple(-y for y in g)
                    break
            undir.add(g)
    assert len(undir) == 88
    # Verify exact support minimality of B g directly against all 88
    supps = []
    for g in sorted(undir):
        sup = frozenset(i for i, r in enumerate(rows) if dot_i(r, g) != 0)
        supps.append((g, sup))
    for i, (gi, si) in enumerate(supps):
        for j, (gj, sj) in enumerate(supps):
            if i != j:
                assert not (sj < si), f"not support-minimal: {gj} < {gi}"
    directed = sorted(list(undir) + [tuple(-x for x in g) for g in undir])
    assert len(directed) == 176
    # Verify Proposition 2(2) monotonicity
    for g in directed:
        if g[0] > 0:
            assert g[4] <= g[0] and g[5] <= g[0] and g[0] + g[1] >= 0
        elif g[0] < 0:
            assert g[4] >= g[0] and g[5] >= g[0] and g[0] + g[1] <= 0
    return undir, directed


def check_prop2_and_prop3(rows, rhs, v1, v2, directed):
    dset = set(directed)
    dv = tuple(b - a for a, b in zip(v1, v2))
    assert dv == (20, 30, 30, 30, 30, 30)

    # Corollary 2.1: F1, F2
    f1 = [g for g in directed if all(dot_i(rows[r], g) <= 0 for r in (0, 2, 4, 6, 8, 10, 17))]
    f2 = [g for g in directed if all(dot_i(rows[r], g) >= 0 for r in (3, 5, 7, 9, 11, 15, 16))]
    assert len(f1) == 11 and len(f2) == 29

    # Prop 3(1): 4-step feasible non-repetitive backwards walk
    steps4 = [
        (30, (1, 0, 0, 0, 0, 0)),
        (30, (-1, 1, 1, 1, 0, 0)),
        (30, (1, 0, 0, 0, 1, 1)),
        (10, (-1, 0, 0, 0, 0, 0)),
    ]
    assert len({g for _, g in steps4}) == 4
    assert steps4[3][1] == tuple(-x for x in steps4[0][1])
    y = list(v1)
    for alpha, g in steps4:
        assert alpha > 0 and g in dset
        y = [y[i] + alpha * g[i] for i in range(6)]
        assert all(dot_i(r, y) <= d for r, d in zip(rows, rhs))
    assert tuple(y) == v2

    # Prop 3(2): 5-step feasible non-backwards non-repetitive walk
    steps5 = [
        (30, (0, 1, 0, 0, 0, 0)),
        (30, (1, 0, 0, 0, 1, 1)),
        (10, (-1, 0, 1, 1, 0, 0)),
        (20, (0, 0, 1, 0, 0, 0)),
        (20, (0, 0, 0, 1, 0, 0)),
    ]
    gs5 = [g for _, g in steps5]
    assert len(set(gs5)) == 5
    for g in gs5:
        assert tuple(-x for x in g) not in gs5
    y = list(v1)
    for alpha, g in steps5:
        assert alpha > 0 and g in dset
        y = [y[i] + alpha * g[i] for i in range(6)]
        assert all(dot_i(r, y) <= d for r, d in zip(rows, rhs))
    assert tuple(y) == v2

    # Prop 3(3): CD_fs = 6
    bdv = [dot_i(r, dv) for r in rows]
    assert all(x != 0 for x in bdv)
    sc = [g for g in directed if all(dot_i(r, g) * s >= 0 for r, s in zip(rows, bdv))]
    assert len(sc) == 6
    # Verify exact linear combination L189
    combo = [
        (Fraction(30), (0, 0, 0, 1, 0, 0)),
        (Fraction(30), (0, 0, 1, 0, 0, 0)),
        (Fraction(10, 9), (0, 1, 0, 0, 0, 0)),
        (Fraction(10, 9), (0, 5, 0, 0, 0, 9)),
        (Fraction(10, 9), (0, 5, 0, 0, 9, 0)),
        (Fraction(20, 9), (9, 8, 0, 0, 9, 9)),
    ]
    assert {g for _, g in combo} == set(sc)
    tot = [sum(a * g[i] for a, g in combo) for i in range(6)]
    assert tot == [Fraction(x) for x in dv]
    _, pivs_sc = rref_frac([[Fraction(g[i]) for g in sc] for i in range(6)])
    assert len(pivs_sc) == 6

    # Prop 3(4): CD = 3
    assert dv not in dset
    # Check no 2-step nonnegative combination equals dv
    for i in range(len(directed)):
        c0 = directed[i]
        for j in range(i + 1, len(directed)):
            c1 = directed[j]
            if c1 == tuple(-x for x in c0):
                continue
            st, p0, _ = solve_linear_system_frac([c0, c1], dv)
            if st != "none":
                assert st == "unique"
                assert not (p0[0] > 0 and p0[1] > 0), f"CD<=2 via {c0}, {c1}: {p0}"
    print("  Prop 2(2), Cor 2.1 (11,29), Prop 3 (CD=3, CD_f<=4, CD_fb<=5, CD_fs=6): PASS")
    return f1, f2, dv


def check_k123_and_k4_direct_6d(rows, rhs, v1, v2, directed, f1, f2, dv):
    # k = 1, 2 already ruled out by Prop 3(4)!
    # k = 3 (ALL triples in F1 x C^pm x F2, BOTH backwards and non-backwards!)
    k3_checked = 0
    k3_nonneg = 0
    for c0 in f1:
        for c2 in f2:
            if c0 == c2 or c2 == tuple(-x for x in c0):
                continue
            nb = nullspace_int_basis([c0, c2, dv], 6)
            for c1 in directed:
                if c1 == c0 or c1 == c2:
                    continue
                if any(dot_i(w, c1) != 0 for w in nb):
                    continue
                k3_checked += 1
                st, p0, _ = solve_linear_system_frac([c0, c1, c2], dv)
                if st == "none":
                    continue
                assert st == "unique", f"k=3 rank-def consistent: {c0},{c1},{c2}"
                if all(a >= 0 for a in p0):
                    k3_nonneg += 1
                    z1 = [Fraction(v1[t]) + p0[0] * c0[t] for t in range(6)]
                    z2 = [z1[t] + p0[1] * c1[t] for t in range(6)]
                    feas1 = all(dot_f([Fraction(x) for x in r], z1) <= d for r, d in zip(rows, rhs))
                    feas2 = all(dot_f([Fraction(x) for x in r], z2) <= d for r, d in zip(rows, rhs))
                    assert not (feas1 and feas2), f"FOUND FEASIBLE k=3: {c0},{c1},{c2}, {p0}"
    print(f"  Direct 6D k=3 (all F1 x C^pm x F2 incl. backwards): checked={k3_checked}, nonneg={k3_nonneg}, feasible=0 PASS")

    # k = 4 (ALL non-backwards 4-tuples in F1 x C^pm x C^pm x F2, direct 6D!)
    # Check both Case I (anti-parallel projections) and Case II (zero projections) with ZERO omissions.
    def is_opp(a, b) -> bool:
        return a[0] == -b[0] and a[1] == -b[1] and a[2] == -b[2] and a[3] == -b[3] and a[4] == -b[4] and a[5] == -b[5]

    case1_pairs = 0
    case1_nonneg = 0
    case2_pairs = 0
    case2_affine = 0

    for c0 in f1:
        for c3 in f2:
            if is_opp(c0, c3):
                continue
            # Basis of span(c0, c3, dv)^perp
            w_basis = nullspace_int_basis([c0, c3, dv], 6)
            rank_03d = 6 - len(w_basis)
            assert rank_03d in (2, 3)

            # Pick invertible minor of size 3 if rank_03d == 3
            minor_idx = None
            if rank_03d == 3:
                for idxs in combinations(range(6), 3):
                    sub0 = (c0[idxs[0]], c0[idxs[1]], c0[idxs[2]])
                    sub3 = (c3[idxs[0]], c3[idxs[1]], c3[idxs[2]])
                    subd = (dv[idxs[0]], dv[idxs[1]], dv[idxs[2]])
                    if det3(sub0, sub3, subd) != 0:
                        minor_idx = idxs
                        m_det = det3(sub0, sub3, subd)
                        break
                assert minor_idx is not None

            # Bucket directed circuits by primitive ray of pi_W(c)
            buckets = defaultdict(list)
            zero_bucket = []
            for c in directed:
                # Non-backwards against c0, c3; non-adjacent-equal c1 != c0, c2 != c3
                if is_opp(c, c0) or is_opp(c, c3):
                    continue
                proj = tuple(dot_i(w, c) for w in w_basis)
                if all(x == 0 for x in proj):
                    zero_bucket.append(c)
                else:
                    g_val = 0
                    for x in proj:
                        g_val = gcd(g_val, abs(x))
                    ray = tuple(x // g_val for x in proj)
                    buckets[ray].append((c, g_val))

            # Case I: anti-parallel rays
            visited_rays = set()
            for ray, list1 in buckets.items():
                neg_ray = tuple(-x for x in ray)
                if neg_ray not in buckets:
                    continue
                list2 = buckets[neg_ray]
                for c1, s1 in list1:
                    if c1 == c0:
                        continue
                    for c2, s2 in list2:
                        if c2 == c3 or c1 == c2 or is_opp(c1, c2):
                            continue
                        case1_pairs += 1
                        if rank_03d == 3:
                            # c12 = s2*c1 + s1*c2 = p*c0 + q*c3 + r*dv
                            c12 = (
                                s2 * c1[0] + s1 * c2[0],
                                s2 * c1[1] + s1 * c2[1],
                                s2 * c1[2] + s1 * c2[2],
                                s2 * c1[3] + s1 * c2[3],
                                s2 * c1[4] + s1 * c2[4],
                                s2 * c1[5] + s1 * c2[5],
                            )
                            i0, i1, i2 = minor_idx
                            d, np, nq, nr = adj3_solve(
                                (c0[i0], c0[i1], c0[i2]),
                                (c3[i0], c3[i1], c3[i2]),
                                (dv[i0], dv[i1], dv[i2]),
                                (c12[i0], c12[i1], c12[i2]),
                            )
                            assert d == m_det
                            if d < 0:
                                d, np, nq, nr = -d, -np, -nq, -nr
                            if nr <= 0 or np > 0 or nq > 0:
                                continue
                            # Verify all 6 coordinates match exact identity
                            ok6 = True
                            for k_coord in range(6):
                                if d * c12[k_coord] != np * c0[k_coord] + nq * c3[k_coord] + nr * dv[k_coord]:
                                    ok6 = False
                                    break
                            if not ok6:
                                continue
                            # Scaled by nr > 0: a0=-np, a1=s2*d, a2=s1*d, a3=-nq
                            a0, a1, a2, a3 = -np, s2 * d, s1 * d, -nq
                            case1_nonneg += 1
                            # Check intermediate points z1, z2, z3 (scaled by nr)
                            z1 = tuple(nr * v1[k_c] + a0 * c0[k_c] for k_c in range(6))
                            z2 = tuple(z1[k_c] + a1 * c1[k_c] for k_c in range(6))
                            z3 = tuple(z2[k_c] + a2 * c2[k_c] for k_c in range(6))
                            # Verify endpoint
                            for k_c in range(6):
                                assert z3[k_c] + a3 * c3[k_c] == nr * v2[k_c]
                            viol = False
                            for z in (z1, z2, z3):
                                for r, rhs_v in zip(rows, rhs):
                                    if dot_i(r, z) > nr * rhs_v:
                                        viol = True
                                        break
                                if viol:
                                    break
                            assert viol, f"FOUND FEASIBLE k=4 Case I: {c0},{c1},{c2},{c3}"
                        else:
                            # rank_03d == 2 (e.g. c0 == c3)
                            st, p0, nb = solve_linear_system_frac([c0, c1, c2, c3], dv)
                            assert st != "affine" or len(nb) == 1
                            if st == "unique" and all(a >= 0 for a in p0):
                                case1_nonneg += 1
                                z = [Fraction(x) for x in v1]
                                viol = False
                                for idx_s, (a, cv) in enumerate(((p0[0], c0), (p0[1], c1), (p0[2], c2))):
                                    z = [z[t] + a * cv[t] for t in range(6)]
                                    if any(dot_f([Fraction(x) for x in r], z) > d for r, d in zip(rows, rhs)):
                                        viol = True
                                        break
                                assert viol, f"FOUND FEASIBLE k=4 rank2 Case I: {c0},{c1},{c2},{c3}"
                            elif st == "affine":
                                case2_affine += 1
                                check_1d_fm_infeasible(rows, rhs, v1, (c0, c1, c2, c3), p0, nb[0])

            # Case II: zero projections
            for c1 in zero_bucket:
                if c1 == c0:
                    continue
                for c2 in zero_bucket:
                    if c2 == c3 or c1 == c2 or is_opp(c1, c2):
                        continue
                    case2_pairs += 1
                    st, p0, nb = solve_linear_system_frac([c0, c1, c2, c3], dv)
                    if st == "none":
                        continue
                    if st == "unique":
                        if all(a >= 0 for a in p0):
                            z = [Fraction(x) for x in v1]
                            viol = False
                            for a, cv in ((p0[0], c0), (p0[1], c1), (p0[2], c2)):
                                z = [z[t] + a * cv[t] for t in range(6)]
                                if any(dot_f([Fraction(x) for x in r], z) > d for r, d in zip(rows, rhs)):
                                    viol = True
                                    break
                            assert viol, f"FOUND FEASIBLE k=4 Case II unique: {c0},{c1},{c2},{c3}"
                    else:
                        assert len(nb) == 1, f"dim>=2 affine family: {c0},{c1},{c2},{c3}"
                        case2_affine += 1
                        check_1d_fm_infeasible(rows, rhs, v1, (c0, c1, c2, c3), p0, nb[0])

    print(
        f"  Direct 6D k=4 (non-backwards, zero projections assumed): "
        f"CaseI={case1_pairs} (nonneg={case1_nonneg}), CaseII={case2_pairs} (affine={case2_affine}), feasible=0 PASS"
    )


def check_1d_fm_infeasible(rows, rhs, v1, cs, p0, u):
    """Exact 1D Fourier-Motzkin elimination proving NO t gives alpha(t) >= 0 and feasible z1,z2,z3."""
    lo = None
    hi = None

    def add_ineq(coef: Fraction, bound: Fraction):
        nonlocal lo, hi
        # coef * t <= bound
        if coef == 0:
            if bound < 0:
                lo, hi = Fraction(1), Fraction(0)  # instant infeasible
            return
        if coef > 0:
            cand = Fraction(bound, coef)
            if hi is None or cand < hi:
                hi = cand
        else:
            cand = Fraction(bound, coef)
            if lo is None or cand > lo:
                lo = cand

    # alpha_j(t) = p0[j] + u[j]*t >= 0  <=>  -u[j]*t <= p0[j]
    for j in range(4):
        add_ineq(-u[j], p0[j])
    # B (v1 + sum_{j<=s} (p0[j] + u[j]*t) c_j) <= d
    for s in range(3):
        base_z = [Fraction(v1[k]) + sum(p0[j] * cs[j][k] for j in range(s + 1)) for k in range(6)]
        dir_z = [sum(u[j] * cs[j][k] for j in range(s + 1)) for k in range(6)]
        for r, d in zip(rows, rhs):
            rf = [Fraction(x) for x in r]
            add_ineq(dot_f(rf, dir_z), Fraction(d) - dot_f(rf, base_z))
    assert lo is not None and hi is not None and lo > hi, f"FEASIBLE 1D affine: {cs}, lo={lo}, hi={hi}"


def main():
    rows, rhs, v1, v2 = build_polytope()
    print("1. Proposition 1:")
    check_prop1(rows, rhs, v1, v2)
    print("2. Proposition 2 (raw 12-choose-5 circuit enumeration):")
    _, directed = enumerate_all_circuits_raw(rows)
    print(f"  exact 88 undirected / {len(directed)} directed circuits, support-minimal: PASS")
    print("3. Corollary 2.1 & Proposition 3:")
    f1, f2, dv = check_prop2_and_prop3(rows, rhs, v1, v2, directed)
    print("4. Proposition 4 (direct 6D exact rational elimination):")
    check_k123_and_k4_direct_6d(rows, rhs, v1, v2, directed, f1, f2, dv)
    print("CHECK-3 ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
