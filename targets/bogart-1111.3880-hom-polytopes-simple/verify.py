#!/usr/bin/env python3
"""Exact stdlib verification for the refutation of Bogart-Contois-Gubeladze Conjecture 6.4 (arXiv:1111.3880v3)."""

import ast
import os
from fractions import Fraction


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            raise AssertionError("Forbidden floating/complex constant: %r" % (node.value,))
        if isinstance(node, (ast.Div, ast.Pow)):
            raise AssertionError("Forbidden operator: %s" % type(node).__name__)
        if isinstance(node, ast.Name) and node.id in ("float", "complex", "pow"):
            raise AssertionError("Forbidden builtin name: %s" % node.id)
        if isinstance(node, ast.Attribute) and node.attr in ("float", "complex", "pow"):
            raise AssertionError("Forbidden attribute: %s" % node.attr)
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in ("ast", "os", "fractions"):
                    raise AssertionError("Forbidden import: %s" % alias.name)
        if isinstance(node, ast.ImportFrom):
            if node.module not in ("fractions",):
                raise AssertionError("Forbidden import from: %s" % node.module)


F0 = Fraction(0)
F1 = Fraction(1)


def dot(u, v):
    total = F0
    for a, b in zip(u, v):
        total += a * b
    return total


def sub(u, v):
    return [a - b for a, b in zip(u, v)]


def frac_inv(num, den):
    return Fraction(num, den)


def frac_div(a, b):
    assert b != F0
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def mat_rank_and_solve(rows, rhs=None):
    """Exact Gaussian elimination over Q using Fraction without '/' operator."""
    m = len(rows)
    n = len(rows[0])
    aug = [list(r) + ([rhs[i]] if rhs is not None else []) for i, r in enumerate(rows)]
    rk = 0
    piv_cols = []
    for col in range(n):
        piv = None
        for r in range(rk, m):
            if aug[r][col] != F0:
                piv = r
                break
        if piv is None:
            continue
        aug[rk], aug[piv] = aug[piv], aug[rk]
        pv = aug[rk][col]
        for c in range(col, n + (1 if rhs is not None else 0)):
            aug[rk][c] = frac_div(aug[rk][c], pv)
        for r in range(m):
            if r != rk and aug[r][col] != F0:
                fac = aug[r][col]
                for c in range(col, n + (1 if rhs is not None else 0)):
                    aug[r][c] -= fac * aug[rk][c]
        piv_cols.append(col)
        rk += 1
    if rhs is None:
        return rk
    for r in range(rk, m):
        if aug[r][n] != F0:
            return rk, None
    assert rk == n, "Expected unique solution"
    sol = [aug[r][n] for r in range(n)]
    return rk, sol


def build_instance(d, e, m, n):
    assert 2 <= d < e
    assert m >= d + 2
    assert n >= e + 1
    r_extra = m - d - 2
    s_extra = n - e - 1

    # Source points p_1..p_m in R^d
    pts = []
    pts.append([F0] * d)  # p_1 = 0
    for k in range(1, d):  # p_2..p_d = e_1..e_{d-1}
        v = [F0] * d
        v[k - 1] = F1
        pts.append(v)
    p_d1 = [F0] * d  # p_{d+1} = (e_{d-1} + e_d)/2
    p_d1[d - 2] = Fraction(1, 2)
    p_d1[d - 1] = Fraction(1, 2)
    pts.append(p_d1)
    p_d2 = [F0] * d  # p_{d+2}
    for k in range(d - 2):
        p_d2[k] = Fraction(1, 4 * d)
    p_d2[d - 1] = Fraction(1, 2)
    pts.append(p_d2)
    if r_extra >= 1:
        eps = Fraction(1, 64 * d * r_extra * r_extra)
        c1 = Fraction(1, 8) if d == 2 else Fraction(1, 16 * d)
        for j in range(1, r_extra + 1):
            v = [F0] * d
            v[0] = c1 + eps * j
            for k in range(1, d - 2):
                v[k] = Fraction(1, 16 * d)
            if d >= 3:
                v[d - 2] = Fraction(1, 8)
            v[d - 1] = Fraction(3, 4) - frac_div(eps * j * j, Fraction(16 * r_extra))
            pts.append(v)
    assert len(pts) == m

    # Verify containment in Delta^d (and strict interiority for p_{d+3}..p_m)
    for i, p in enumerate(pts):
        for coord in p:
            assert coord >= F0
            if i >= d + 2:
                assert coord > F0
        s_p = sum(p, F0)
        assert s_p <= F1
        if i >= d + 2:
            assert s_p < F1

    # Verify full dimension: p_2-p_1 .. p_{d+1}-p_1 have rank d
    diff_rows = [sub(pts[i], pts[0]) for i in range(1, d + 1)]
    assert mat_rank_and_solve(diff_rows) == d

    # Verify strict convex position via explicit functionals L_i
    funcs = []
    funcs.append([Fraction(-1)] * d)  # L_1
    for k in range(d - 1):  # L_2..L_d
        L = [F0] * d
        L[k] = F1
        funcs.append(L)
    L_d1 = [F0] * d  # L_{d+1}
    L_d1[d - 2] = F1
    L_d1[d - 1] = Fraction(9, 8)
    funcs.append(L_d1)
    L_d2 = [F0] * d  # L_{d+2}
    L_d2[d - 2] = Fraction(-1)
    L_d2[d - 1] = Fraction(1, 4)
    funcs.append(L_d2)
    for j in range(1, r_extra + 1):  # L_{d+2+j}
        L = [F0] * d
        L[d - 1] = F1
        L[0] = Fraction(j, 8 * r_extra)
        funcs.append(L)
    assert len(funcs) == m
    for i, L in enumerate(funcs):
        val_i = dot(L, pts[i])
        for k, pk in enumerate(pts):
            if k != i:
                assert dot(L, pk) < val_i, (d, e, m, n, i, k, dot(L, pk), val_i)

    # Target unshifted halfspaces l_j(y) <= b_j
    cs = []
    bs = []
    for j in range(e - d):  # F_1..F_{e-d}: -y_{d+j} <= 0
        c = [F0] * e
        c[d + j] = Fraction(-1)
        cs.append(c)
        bs.append(F0)
    for k in range(d):  # F_{e-d+1}..F_e: -y_k <= 0
        c = [F0] * e
        c[k] = Fraction(-1)
        cs.append(c)
        bs.append(F0)
    cs.append([F1] * e)  # F_{e+1}: sum y_l <= 1
    bs.append(F1)
    if s_extra >= 1:
        alpha = Fraction(1, 16 * s_extra * s_extra)
        for t in range(1, s_extra + 1):
            c = [F0] * e
            c[e - 1] = F1
            c[0] = alpha * 2 * t
            c[1] = -alpha
            cs.append(c)
            bs.append(Fraction(3, 4) + alpha * alpha * t * t)
    assert len(cs) == n

    # Strict interior point y_0 = (1/(4e), ..., 1/(4e))
    y0 = [Fraction(1, 4 * e)] * e
    A_rows = []
    for c, b in zip(cs, bs):
        slack = b - dot(c, y0)
        assert slack > F0
        A_rows.append([frac_div(coord, slack) for coord in c])

    # Irredundancy witnesses q_j in unshifted coords
    qs = []
    for j in range(e):
        if j == e - d - 1:  # facet y_e = 0
            q = [Fraction(1, 2 * e)] * e
            q[e - 1] = F0
        else:
            k = (d + j) if j < e - d else (j - (e - d))
            q = [Fraction(1, 4 * e)] * e
            q[k] = F0
            q[e - 1] = Fraction(1, 4)
        qs.append(q)
    q_sum = [Fraction(3, 4 * (e - 1))] * e
    q_sum[e - 1] = Fraction(1, 4)
    qs.append(q_sum)
    if s_extra >= 1:
        alpha = Fraction(1, 16 * s_extra * s_extra)
        for t in range(1, s_extra + 1):
            q = [Fraction(1, 16 * e)] * e
            q[0] = alpha * t
            q[1] = alpha * t * t
            q[e - 1] = Fraction(3, 4)
            qs.append(q)
    assert len(qs) == n
    for j, q in enumerate(qs):
        q_sh = sub(q, y0)
        for jp, arow in enumerate(A_rows):
            val = dot(arow, q_sh)
            if jp == j:
                assert val == F1, (d, e, m, n, j, jp, val)
            else:
                assert val < F1, (d, e, m, n, j, jp, val)

    # Base map f_0(x) = (x, 0) - y0
    f0_pts = [sub(p + [F0] * (e - d), y0) for p in pts]

    # Index sets T = T1 U T2 and T_extra (0-indexed: i in 0..m-1, j in 0..n-1)
    T1 = [(i, j) for i in range(d + 1) for j in range(e - d)]
    T2 = []
    for l in range(d):  # i = 0 (p_1)
        T2.append((0, e - d + l))
    for k in range(d - 1):  # i = k+1 (p_2..p_d)
        for l in range(d):
            if l != k:
                T2.append((k + 1, e - d + l))
        T2.append((k + 1, e))
    for l in range(d - 2):  # i = d (p_{d+1})
        T2.append((d, e - d + l))
    T2.append((d, e))
    T2.append((d + 1, e - 2))  # i = d+1 (p_{d+2}), facet l = d-2 (0-indexed)
    T = T1 + T2
    T_set = set(T)
    assert len(T1) == (e - d) * (d + 1)
    assert len(T2) == d * (d + 1)
    assert len(T_set) == e * (d + 1)
    T_extra = [(i, j) for i in range(d + 1, m) for j in range(e - d)]
    T_extra_set = set(T_extra)
    assert len(T_extra_set) == (e - d) * (m - d - 1)
    assert T_set.isdisjoint(T_extra_set)

    # Check tight / strict pattern of f_0
    tight_found = set()
    for i in range(m):
        for j in range(n):
            val = dot(A_rows[j], f0_pts[i])
            assert val <= F1, (d, e, m, n, i, j, val)
            if val == F1:
                tight_found.add((i, j))
    assert tight_found == (T_set | T_extra_set), (d, e, m, n, tight_found ^ (T_set | T_extra_set))

    # Check Jacobian J(M0, M'0) has full rank e*(d+1)
    J_rows = []
    for i, j in T:
        p_hom = pts[i] + [F1]
        row = []
        for coord_a in A_rows[j]:
            for coord_p in p_hom:
                row.append(coord_a * coord_p)
        J_rows.append(row)
    rkJ, sol = mat_rank_and_solve(J_rows, [F1] * len(T))
    assert rkJ == e * (d + 1)
    # Check unique solution matches f_0
    for row_idx in range(e):
        for col_idx in range(d):
            expected = F1 if row_idx == col_idx else F0
            assert sol[row_idx * (d + 1) + col_idx] == expected
        assert sol[row_idx * (d + 1) + d] == -y0[row_idx]
    return len(tight_found)


def check_perturbed_minimal_case():
    """Explicit generic (non-axis-aligned, simplicial P, simple Q) witness in Omega_{2,3,4,4}."""
    d, e, m, n = 2, 3, 4, 4
    # Generic convex quad P (no parallel edges, no 3 collinear)
    pts = [
        [Fraction(1, 31), Fraction(1, 29)],
        [Fraction(101, 100), Fraction(1, 37)],
        [Fraction(51, 100), Fraction(53, 100)],
        [Fraction(1, 41), Fraction(49, 100)],
    ]
    # Verify strict convexity of quad (CCW cross products) and non-parallel opposite edges
    for i in range(4):
        p0, p1, p2 = pts[i], pts[(i + 1) % 4], pts[(i + 2) % 4]
        u = sub(p1, p0)
        v = sub(p2, p1)
        assert u[0] * v[1] - u[1] * v[0] > F0
    # Verify no two opposite edges are parallel
    for i in (0, 1):
        u = sub(pts[(i + 1) % 4], pts[i])
        v = sub(pts[(i + 3) % 4], pts[(i + 2) % 4])
        assert u[0] * v[1] - u[1] * v[0] != F0

    # Generic perturbed tetrahedron Q (origin strictly in interior)
    y0 = [Fraction(1, 12), Fraction(1, 12), Fraction(1, 12)]
    cs = [
        [Fraction(1, 53), Fraction(1, 47), Fraction(-1)],        # F1: near z >= 0
        [Fraction(-1), Fraction(1, 61), Fraction(1, 59)],        # F2: near x >= 0
        [Fraction(1, 67), Fraction(-1), Fraction(1, 71)],        # F3: near y >= 0
        [Fraction(1), Fraction(1), Fraction(1)],                 # F4: x + y + z <= 1
    ]
    bs = [F0, F0, F0, F1]
    A_rows = []
    for c, b in zip(cs, bs):
        slack = b - dot(c, y0)
        assert slack > F0
        A_rows.append([frac_div(coord, slack) for coord in c])
    # Verify all 4 facets of Q are irredundant (any 3x3 submatrix nonsingular and 4th vertex strictly satisfies)
    for drop in range(4):
        sub_rows = [A_rows[j] for j in range(4) if j != drop]
        rk, v = mat_rank_and_solve(sub_rows, [F1, F1, F1])
        assert rk == 3
        assert dot(A_rows[drop], v) < F1

    # Solve exact T (9 equations) for (d,e,m,n)=(2,3,4,4)
    T = [
        (0, 0), (1, 0), (2, 0),
        (0, 1), (0, 2),
        (1, 2), (1, 3),
        (2, 3),
        (3, 1),
    ]
    J_rows = []
    for i, j in T:
        p_hom = pts[i] + [F1]
        J_rows.append([ca * cp for ca in A_rows[j] for cp in p_hom])
    rkJ, sol = mat_rank_and_solve(J_rows, [F1] * 9)
    assert rkJ == 9

    # Extract linear part A (3x2) and verify full rank 2
    A_lin = [
        [sol[0], sol[1]],
        [sol[3], sol[4]],
        [sol[6], sol[7]],
    ]
    # Top 2x2 minor nonzero => rank 2
    det2 = A_lin[0][0] * A_lin[1][1] - A_lin[0][1] * A_lin[1][0]
    assert det2 != F0

    # Evaluate f(p_i) and check all 16 facet inequalities: exactly 10 tight, 6 strict!
    tight = []
    for i in range(4):
        p_hom = pts[i] + [F1]
        fp = [dot(sol[3 * r : 3 * r + 3], p_hom) for r in range(3)]
        for j in range(4):
            val = dot(A_rows[j], fp)
            assert val <= F1, (i, j, val)
            if val == F1:
                tight.append((i, j))
    assert len(tight) == 10, tight
    assert tight == sorted(T + [(3, 0)]), tight


def main():
    ast_self_audit(os.path.abspath(__file__))
    count = 0
    for d in range(2, 6):
        for e in range(d + 1, 7):
            for m in range(d + 2, d + 6):
                for n in range(e + 1, e + 5):
                    ntight = build_instance(d, e, m, n)
                    expected = e * (d + 1) + (e - d) * (m - d - 1)
                    assert ntight == expected
                    assert ntight >= e * (d + 1) + 1
                    count += 1
    check_perturbed_minimal_case()
    print(f"PASS: AST self-audit clean; verified {count} base instances (2<=d<e<=6, d+2<=m<=d+5, e+1<=n<=e+4) and perturbed generic (2,3,4,4) witness (10/16 tight > dim 9, rank 2).")


if __name__ == "__main__":
    main()
