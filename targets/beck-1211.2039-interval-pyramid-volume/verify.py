"""Exact pure-stdlib integer/Fraction verifier for Conjecture 17 of
Beck--De Silva--Dorfsman-Hopkins--Pruitt--Ruiz (arXiv:1211.2039v2 /
EJC 20(3), #P22, 2013): triangulation of P_n(I_{1,n-i}) into 2^i simplices
each of normalized volume n - (i+1), giving vol = 2^i * (n - (i+1)) for all
0 <= i <= n/2 with n - i - 1 >= 1 (and degenerate (n,i) = (2,1)).

Zero float, zero complex, zero ast.Div, zero ast.Pow, zero pow().
"""

import ast
import random
from fractions import Fraction


def exact_det_int(mat):
    """Exact determinant of an integer square matrix via Fraction-free Bareiss."""
    n = len(mat)
    if n == 0:
        return 1
    a = [row[:] for row in mat]
    sign = 1
    prev_pivot = 1
    for k in range(n - 1):
        if a[k][k] == 0:
            swap = -1
            for r in range(k + 1, n):
                if a[r][k] != 0:
                    swap = r
                    break
            if swap == -1:
                return 0
            a[k], a[swap] = a[swap], a[k]
            sign = -sign
        piv = a[k][k]
        for r in range(k + 1, n):
            for c in range(k + 1, n):
                num = a[r][c] * piv - a[r][k] * a[k][c]
                assert num % prev_pivot == 0
                a[r][c] = num // prev_pivot
            a[r][k] = 0
        prev_pivot = piv
    return sign * a[n - 1][n - 1]


def solve_linear_frac(mat, rhs):
    """Solve mat * x = rhs over Q (exact Fraction), asserting unique solution."""
    n = len(mat)
    aug = [[Fraction(v) for v in mat[r]] + [Fraction(rhs[r])] for r in range(n)]
    for col in range(n):
        piv = -1
        for r in range(col, n):
            if aug[r][col] != 0:
                piv = r
                break
        assert piv != -1, "Singular matrix in solve_linear_frac"
        if piv != col:
            aug[col], aug[piv] = aug[piv], aug[col]
        pv = aug[col][col]
        for c in range(col, n + 1):
            aug[col][c] = aug[col][c] * Fraction(pv.denominator, pv.numerator)
        for r in range(n):
            if r == col:
                continue
            fac = aug[r][col]
            if fac != 0:
                for c in range(col, n + 1):
                    aug[r][c] = aug[r][c] - fac * aug[col][c]
    return [aug[r][n] for r in range(n)]


def make_vertices(n, i):
    """Return e_1..e_n (indices 0..n-1) and a_0..a_i (indices n..n+i)."""
    verts = []
    for q in range(n):
        v = [0] * n
        v[q] = 1
        verts.append(v)
    length = n - i
    for r in range(i + 1):
        v = [0] * n
        for q in range(r, r + length):
            v[q] = 1
        verts.append(v)
    return verts


def simplex_indices(n, i, s_mask):
    """Return vertex indices of T_S for subset S encoded by bitmask s_mask on 0..i-1."""
    # e_1..e_{n-i}
    idx = list(range(n - i))
    # e_{k+n-i} for k not in S (1-based k = bit + 1)
    for bit in range(i):
        if not ((s_mask >> bit) & 1):
            idx.append(n - i + bit)
    # a_{k-1} for k in S (so r = bit), plus a_i (r = i)
    for bit in range(i):
        if (s_mask >> bit) & 1:
            idx.append(n + bit)
    idx.append(n + i)
    return idx


def canonical_weights(n, i, x):
    """Compute canonical weights (alpha, beta, gamma) and subset mask S(x)."""
    denom = n - i - 1
    mu = Fraction(sum(x) - 1, denom)
    z = [Fraction(0)] * (i + 2)
    for k in range(1, i + 1):
        cand = mu - x[k + n - i - 1]
        z[k] = z[k - 1] if z[k - 1] >= cand else cand
    z[i + 1] = mu
    gamma = [z[r + 1] - z[r] for r in range(i + 1)]
    alpha = [x[k - 1] - z[k] for k in range(1, i + 1)] + [
        x[j - 1] - mu for j in range(i + 1, n - i + 1)
    ]
    beta = [z[k] - (mu - x[k + n - i - 1]) for k in range(1, i + 1)]
    s_mask = 0
    for bit in range(i):
        if gamma[bit] > 0:
            s_mask |= 1 << bit
    return alpha, beta, gamma, s_mask


def test_determinants():
    """Verify |det(M_S)| == n - i - 1 for ALL 2^i simplices."""
    checked = 0
    for n in range(2, 11):
        for i in range(0, (n // 2) + 1):
            if n - i - 1 == 0:
                verts = make_vertices(n, i)
                # (n, i) = (2, 1): I_{1,1} = {e_1, e_2}, 2-dim vol = 0
                assert n == 2 and i == 1
                assert verts[0] == verts[2] and verts[1] == verts[3]
                continue
            verts = make_vertices(n, i)
            cnt = 1 << i
            for mask in range(cnt):
                idx = simplex_indices(n, i, mask)
                assert len(idx) == n + 1
                mat = [verts[v] + [1] for v in idx]
                d = abs(exact_det_int(mat))
                assert d == n - i - 1, (n, i, mask, d)
                checked += 1
    print(f"TEST_DETS: PASS ({checked} simplices across n=2..10, 0<=i<=n//2)")


def test_barycentric_and_intersections():
    """Verify canonical representation covers random points of P and B, matches
    exact linear-system barycentric coordinates inside each T_S, and agrees on
    common-face intersections T_S cap T_{S'}."""
    rng = random.Random(20261220)
    pts_checked = 0
    face_checked = 0
    for n in range(3, 9):
        for i in range(0, (n // 2) + 1):
            verts = make_vertices(n, i)
            m = len(verts)
            # 1. Random convex combinations of all vertices of P (and of base B)
            for trial in range(40):
                if trial < 25:
                    raw = [rng.randint(0, 7) for _ in range(m)]
                else:
                    # force alpha_j = 0 for i+1 <= j <= n-i (point in base B)
                    raw = [rng.randint(0, 7) for _ in range(m)]
                    for j in range(i, n - i):
                        raw[j] = 0
                if sum(raw) == 0:
                    raw[n] = 1
                tot = sum(raw)
                w = [Fraction(c, tot) for c in raw]
                x = [sum(w[v] * verts[v][q] for v in range(m)) for q in range(n)]
                alpha, beta, gamma, s_mask = canonical_weights(n, i, x)
                assert all(c >= 0 for c in alpha)
                assert all(c >= 0 for c in beta)
                assert all(c >= 0 for c in gamma)
                assert sum(alpha) + sum(beta) + sum(gamma) == 1
                # Complementarity
                for bit in range(i):
                    assert gamma[bit] == 0 or beta[bit] == 0
                # Base points keep alpha_j == 0 for i <= j < n-i
                if trial >= 25:
                    for j in range(i, n - i):
                        assert alpha[j] == 0
                # Reconstruct x from canonical weights
                recon = [Fraction(0)] * n
                for j in range(n - i):
                    recon[j] = recon[j] + alpha[j]
                for bit in range(i):
                    recon[n - i + bit] = recon[n - i + bit] + beta[bit]
                for r in range(i + 1):
                    for q in range(n):
                        if verts[n + r][q]:
                            recon[q] = recon[q] + gamma[r]
                assert recon == x
                # Check exact barycentric solve inside T_{s_mask}
                idx = simplex_indices(n, i, s_mask)
                mat = [[verts[v][q] for v in idx] for q in range(n)] + [[1] * (n + 1)]
                rhs = x + [Fraction(1)]
                sol = solve_linear_frac(mat, rhs)
                assert all(c >= 0 for c in sol)
                # Verify exact match between sol and (alpha, beta, gamma)
                full = [Fraction(0)] * m
                for pos, v in enumerate(idx):
                    full[v] = sol[pos]
                for j in range(n - i):
                    assert full[j] == alpha[j]
                for bit in range(i):
                    assert full[n - i + bit] == beta[bit]
                for r in range(i + 1):
                    assert full[n + r] == gamma[r]
                pts_checked += 1

            # 2. Common-face test on random points in conv(T_S cap T_{S'})
            if i >= 1:
                cnt = 1 << i
                for s1 in range(cnt):
                    t1 = set(simplex_indices(n, i, s1))
                    for s2 in range(s1 + 1, cnt):
                        t2 = set(simplex_indices(n, i, s2))
                        inter = sorted(t1 & t2)
                        raw = [rng.randint(1, 5) for _ in range(len(inter))]
                        tot = sum(raw)
                        w = [Fraction(c, tot) for c in raw]
                        x = [
                            sum(w[p] * verts[inter[p]][q] for p in range(len(inter)))
                            for q in range(n)
                        ]
                        idx1 = simplex_indices(n, i, s1)
                        idx2 = simplex_indices(n, i, s2)
                        mat1 = [[verts[v][q] for v in idx1] for q in range(n)] + [[1] * (n + 1)]
                        mat2 = [[verts[v][q] for v in idx2] for q in range(n)] + [[1] * (n + 1)]
                        sol1 = solve_linear_frac(mat1, x + [Fraction(1)])
                        sol2 = solve_linear_frac(mat2, x + [Fraction(1)])
                        f1 = {idx1[p]: sol1[p] for p in range(n + 1) if sol1[p] != 0}
                        f2 = {idx2[p]: sol2[p] for p in range(n + 1) if sol2[p] != 0}
                        assert f1 == f2
                        assert set(f1.keys()).issubset(t1 & t2)
                        face_checked += 1
    print(f"TEST_TRIANG: PASS ({pts_checked} points, {face_checked} pairwise common-face checks)")


def ast_audit(path):
    """Forbid float/complex literals, Div, Pow, and pow/float/complex calls."""
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            tn = type(node.value).__name__
            if tn in ("float", "complex"):
                bad.append((node.lineno, f"const:{tn}"))
        elif isinstance(node, (ast.Div, ast.Pow)):
            bad.append((node.lineno, type(node).__name__))
        elif isinstance(node, ast.Call):
            fn = node.func
            if isinstance(fn, ast.Name) and fn.id in ("pow", "float", "complex"):
                bad.append((node.lineno, f"call:{fn.id}"))
            elif isinstance(fn, ast.Attribute) and fn.attr in ("pow", "float", "complex"):
                bad.append((node.lineno, f"attr:{fn.attr}"))
    assert not bad, f"AST_AUDIT FAIL: {bad}"
    print("AST_AUDIT: PASS (0 float, 0 complex, 0 Div, 0 Pow, 0 pow/float/complex calls)")


if __name__ == "__main__":
    test_determinants()
    test_barycentric_and_intersections()
    ast_audit(__file__)
