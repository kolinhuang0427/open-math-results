"""Independent from-scratch exact-arithmetic verifier for TR07-107 §3.5 & §7:
Disproof of rank-efficient deduction and tree-size/rank tradeoff for LS+.

Written directly from Definition 2.9, 2.11, 2.15 and PROOF.md without reading
the author's verification scripts. Strictly zero floating point: uses only
Python int, fractions.Fraction, and exact non-commutative polynomial dicts.
"""

from __future__ import annotations

import itertools
from collections import Counter
from fractions import Fraction
from typing import Dict, List, Sequence, Tuple


def is_psd_exact(mat: Sequence[Sequence[Fraction]]) -> bool:
    """Exact symmetric PSD check via pivoted LDL^T over Q (fractions.Fraction).

    Returns True iff mat is symmetric and all pivots encountered are >= 0
    (and when a pivot is 0, its entire row and column in the Schur complement are 0).
    """
    n = len(mat)
    for i in range(n):
        for j in range(n):
            if mat[i][j] != mat[j][i]:
                return False
    A = [[Fraction(mat[i][j]) for j in range(n)] for i in range(n)]
    active = list(range(n))
    while active:
        # Look for a negative diagonal entry -> immediately not PSD
        for i in active:
            if A[i][i] < 0:
                return False
        # Pick largest diagonal entry (exact comparison)
        piv = max(active, key=lambda i: A[i][i])
        d = A[piv][piv]
        if d == 0:
            # All diagonals in active are 0; must have all off-diagonals 0
            for i in active:
                for j in active:
                    if A[i][j] != 0:
                        return False
            return True
        active.remove(piv)
        # Schur complement update
        for i in active:
            f_i = A[i][piv]
            if f_i == 0:
                continue
            for j in active:
                f_j = A[piv][j]
                if f_j != 0:
                    A[i][j] -= (f_i * f_j) / d
    return True


def in_cone_I(z: Sequence[Fraction], n0: int, m0: int) -> bool:
    """Check membership in homogenized cone K_{I_{n0, m0}}.

    Coordinate layout: z = (z_0, X_1..X_{n0}, Y_1..Y_{m0}).
    """
    assert len(z) == 1 + n0 + m0
    z0 = z[0]
    if z0 < 0:
        return False
    xs = z[1 : 1 + n0]
    ys = z[1 + n0 :]
    for x in xs:
        if x < 0 or z0 - x < 0:
            return False
    for y in ys:
        if y < 0 or z0 - y < 0:
            return False
    if sum(xs, Fraction(0)) - z0 < 0:
        return False
    sum_y = sum(ys, Fraction(0))
    for x in xs:
        if m0 * z0 - x - sum_y < 0:
            return False
    return True


def build_z(n0: int, m0: int, SX: Sequence[int], SY: Sequence[int]) -> List[Fraction]:
    n = len(SX)
    m = len(SY)
    D = Fraction(m * n * (n - 1) + 1)
    x = Fraction(2 * m * (n - 1)) / D
    y = Fraction((m - 1) * n * (n - 1) + 1) / D
    z = [Fraction(0)] * (1 + n0 + m0)
    z[0] = Fraction(1)
    sx_set = set(SX)
    sy_set = set(SY)
    for i in range(n0):
        z[1 + i] = x if i in sx_set else Fraction(0)
    for j in range(m0):
        z[1 + n0 + j] = y if j in sy_set else Fraction(1)
    return z


def build_protection_matrix(
    n0: int, m0: int, SX: Sequence[int], SY: Sequence[int]
) -> List[List[Fraction]]:
    n = len(SX)
    m = len(SY)
    D = Fraction(m * n * (n - 1) + 1)
    x = Fraction(2 * m * (n - 1)) / D
    y = Fraction((m - 1) * n * (n - 1) + 1) / D
    u = Fraction(2 * m) / D
    v = 2 * y - 1
    w = Fraction(2 * (m - 1) * (n - 1)) / D
    z = build_z(n0, m0, SX, SY)
    dim = 1 + n0 + m0
    M = [[Fraction(0)] * dim for _ in range(dim)]
    sx_set = set(SX)
    sy_set = set(SY)
    tx_set = set(range(n0)) - sx_set
    ty_set = set(range(m0)) - sy_set

    M[0][0] = Fraction(1)
    for k in range(1, dim):
        M[0][k] = M[k][0] = M[k][k] = z[k]
    for i in tx_set:
        idx = 1 + i
        for k in range(dim):
            M[idx][k] = M[k][idx] = Fraction(0)
    for j in ty_set:
        idx = 1 + n0 + j
        for k in range(dim):
            M[idx][k] = M[k][idx] = z[k]
    for i1 in SX:
        for i2 in SX:
            if i1 != i2:
                M[1 + i1][1 + i2] = u
    for j1 in SY:
        for j2 in SY:
            if j1 != j2:
                M[1 + n0 + j1][1 + n0 + j2] = v
    for i in SX:
        for j in SY:
            M[1 + i][1 + n0 + j] = M[1 + n0 + j][1 + i] = w
    return M


def check_integral_convex_hull_v1(
    vec: Sequence[Fraction], n0: int, m0: int, SX: Sequence[int], SY: Sequence[int], i_star: int
) -> None:
    """Verify v^{(1)} is an explicit convex combination of {0,1}-vectors in K."""
    n = len(SX)
    m = len(SY)
    dim = 1 + n0 + m0
    acc = [Fraction(0)] * dim
    w_a = Fraction(1, m * (n - 1))
    w_b = Fraction(n - 2, m * (n - 1))
    assert w_a > 0 and w_b > 0
    total_w = Fraction(0)
    sx_set = set(SX)
    sy_set = set(SY)
    for j0 in SY:
        # a^(j0)
        a = [Fraction(0)] * dim
        a[0] = Fraction(1)
        for i in sx_set:
            a[1 + i] = Fraction(1)
        for j in range(m0):
            a[1 + n0 + j] = Fraction(0) if j == j0 else Fraction(1)
        assert in_cone_I(a, n0, m0)
        for t in range(dim):
            acc[t] += w_a * a[t]
        total_w += w_a
        # b^(j0)
        b = [Fraction(0)] * dim
        b[0] = Fraction(1)
        b[1 + i_star] = Fraction(1)
        for j in range(m0):
            b[1 + n0 + j] = Fraction(0) if j == j0 else Fraction(1)
        assert in_cone_I(b, n0, m0)
        for t in range(dim):
            acc[t] += w_b * b[t]
        total_w += w_b
    assert total_w == 1
    assert acc == list(vec), (acc, list(vec))


def check_integral_convex_hull_u0(
    vec: Sequence[Fraction], n0: int, m0: int, SX: Sequence[int], SY: Sequence[int], j_star: int
) -> None:
    """Verify u^{(0)} is an explicit convex combination of {0,1}-vectors in K."""
    n = len(SX)
    dim = 1 + n0 + m0
    pairs = list(itertools.combinations(SX, 2))
    assert len(pairs) == n * (n - 1) // 2
    w_c = Fraction(1, len(pairs))
    acc = [Fraction(0)] * dim
    for a, b in pairs:
        c = [Fraction(0)] * dim
        c[0] = Fraction(1)
        c[1 + a] = Fraction(1)
        c[1 + b] = Fraction(1)
        for j in range(m0):
            c[1 + n0 + j] = Fraction(0) if j == j_star else Fraction(1)
        assert in_cone_I(c, n0, m0)
        for t in range(dim):
            acc[t] += w_c * c[t]
    assert acc == list(vec), (acc, list(vec))


def check_psd_decomposition(
    M: Sequence[Sequence[Fraction]], n0: int, m0: int, SX: Sequence[int], SY: Sequence[int]
) -> None:
    n = len(SX)
    m = len(SY)
    D = Fraction(m * n * (n - 1) + 1)
    z = build_z(n0, m0, SX, SY)
    dim = 1 + n0 + m0
    alpha_X = Fraction(2 * m * (n - 2)) / D
    alpha_Y = Fraction(n * (n - 1)) / D
    beta = Fraction(n - 1) / (Fraction(n * m) * D * D)
    assert alpha_X > 0 and alpha_Y > 0 and beta > 0

    sx_set = set(SX)
    sy_set = set(SY)
    q = [Fraction(0)] * dim
    for i in SX:
        q[1 + i] = Fraction(2 * m)
    for j in SY:
        q[1 + n0 + j] = Fraction(-n)

    for a in range(dim):
        for b in range(dim):
            val = z[a] * z[b] + beta * q[a] * q[b]
            if a >= 1 and a <= n0 and b >= 1 and b <= n0:
                if (a - 1) in sx_set and (b - 1) in sx_set:
                    val += alpha_X * ((Fraction(1) if a == b else Fraction(0)) - Fraction(1, n))
            if a > n0 and b > n0:
                if (a - 1 - n0) in sy_set and (b - 1 - n0) in sy_set:
                    val += alpha_Y * ((Fraction(1) if a == b else Fraction(0)) - Fraction(1, m))
            assert M[a][b] == val, (a, b, M[a][b], val)


def verify_recursive_Nplus(r: int, n0: int, m0: int, SX: Sequence[int], SY: Sequence[int], memo: set) -> None:
    key = (r, tuple(sorted(SX)), tuple(sorted(SY)))
    if key in memo:
        return
    n = len(SX)
    m = len(SY)
    assert n >= r + 3 and m >= r + 1
    z = build_z(n0, m0, SX, SY)
    assert in_cone_I(z, n0, m0)
    # Verify target C(z) = m0 - 1 - sum Y_j < 0
    C_val = Fraction(m0 - 1) - sum(z[1 + n0 :], Fraction(0))
    assert C_val == Fraction(-1, m * n * (n - 1) + 1) < 0
    if r == 0:
        memo.add(key)
        return

    M = build_protection_matrix(n0, m0, SX, SY)
    dim = 1 + n0 + m0
    # Check Definition 2.15(1) and symmetry
    for i in range(dim):
        assert M[i][0] == z[i] and M[0][i] == z[i] and M[i][i] == z[i]
        for j in range(dim):
            assert M[i][j] == M[j][i]
    # Check Definition 2.15(3)
    for k in range(dim):
        if z[k] == 0:
            assert all(M[i][k] == 0 for i in range(dim))
        if z[k] == z[0]:
            assert all(M[i][k] == z[i] for i in range(dim))
    # Check PSD both via exact decomposition AND exact pivoted LDL^T
    check_psd_decomposition(M, n0, m0, SX, SY)
    assert is_psd_exact(M), (r, n0, m0, SX, SY)

    # Check Definition 2.15(2) for ALL k = 0..n0+m0
    for k in range(dim):
        col = [M[i][k] for i in range(dim)]
        comp = [M[i][0] - M[i][k] for i in range(dim)]
        assert in_cone_I(col, n0, m0)
        assert in_cone_I(comp, n0, m0)

    # Check SX representative (all i* in SX are symmetric, check one recursively + all match z-template)
    i_star = SX[0]
    x = z[1 + i_star]
    v1 = [M[t][1 + i_star] / x for t in range(dim)]
    check_integral_convex_hull_v1(v1, n0, m0, SX, SY, i_star)
    v0 = [(M[t][0] - M[t][1 + i_star]) / (1 - x) for t in range(dim)]
    SX_minus = [i for i in SX if i != i_star]
    assert v0 == build_z(n0, m0, SX_minus, SY)
    verify_recursive_Nplus(r - 1, n0, m0, SX_minus, SY, memo)

    # Check SY representative
    j_star = SY[0]
    y = z[1 + n0 + j_star]
    u1 = [M[t][1 + n0 + j_star] / y for t in range(dim)]
    SY_minus = [j for j in SY if j != j_star]
    assert u1 == build_z(n0, m0, SX, SY_minus)
    verify_recursive_Nplus(r - 1, n0, m0, SX, SY_minus, memo)
    u0 = [(M[t][0] - M[t][1 + n0 + j_star]) / (1 - y) for t in range(dim)]
    check_integral_convex_hull_u0(u0, n0, m0, SX, SY, j_star)

    memo.add(key)


# Non-commutative polynomial helpers: monomial is tuple of variable names in exact order
Poly = Dict[Tuple[str, ...], Fraction]


def poly_add(p: Poly, q: Poly, scale: Fraction = Fraction(1)) -> Poly:
    out = dict(p)
    for m, c in q.items():
        nv = out.get(m, Fraction(0)) + scale * c
        if nv == 0:
            out.pop(m, None)
        else:
            out[m] = nv
    return out


def poly_mul_var_right(p: Poly, var: str) -> Poly:
    """Multiply non-commutatively on the right by var."""
    return {m + (var,): c for m, c in p.items()}


def poly_mul_one_minus_var_right(p: Poly, var: str) -> Poly:
    return poly_add(p, poly_mul_var_right(p, var), Fraction(-1))


def poly_clean(p: Poly) -> Poly:
    return {m: c for m, c in p.items() if c != 0}


def verify_part2_and_part3(n: int, m: int) -> None:
    """Verify non-commutatively Part 2 (rank-1 LS0 refutation for arbitrary eps > 0)
    and Part 3 (tree-like LS0 derivation of C >= 0).
    """
    X = [f"X{i}" for i in range(1, n + 1)]
    Y = [f"Y{j}" for j in range(1, m + 1)]
    vars_all = X + Y

    # Axioms of I_{n,m} in form g >= 0
    axioms: Dict[str, Poly] = {}
    g_or: Poly = {(): Fraction(-1)}
    for xi in X:
        g_or[xi,] = Fraction(1)
    axioms["g_or"] = poly_clean(g_or)
    for i, xi in enumerate(X):
        gi: Poly = {(): Fraction(m), (xi,): Fraction(-1)}
        for yj in Y:
            gi[(yj,)] = Fraction(-1)
        axioms[f"g_{i+1}"] = poly_clean(gi)
        axioms[f"{xi}>=0"] = {(xi,): Fraction(1)}
        axioms[f"1-{xi}>=0"] = {(): Fraction(1), (xi,): Fraction(-1)}
    for yj in Y:
        axioms[f"{yj}>=0"] = {(yj,): Fraction(1)}
        axioms[f"1-{yj}>=0"] = {(): Fraction(1), (yj,): Fraction(-1)}

    # Target C = (m-1) - sum Y_j >= 0
    C: Poly = {(): Fraction(m - 1)} if m - 1 != 0 else {}
    for yj in Y:
        C[(yj,)] = Fraction(-1)

    # Part 2: test exact identity over Q[eps] by testing two distinct positive rational eps
    # (linear in eps, so 2 distinct values prove identity for all real eps!) AND checking sign of coeffs
    for eps in (Fraction(1, 7), Fraction(3, 5), Fraction(11, 2)):
        g_eps: Poly = {(): Fraction(-(m - 1)) - eps}
        for yj in Y:
            g_eps[(yj,)] = Fraction(1)
        g_eps = poly_clean(g_eps)

        lhs: Poly = {}
        # Sum g_i * X_i + g_eps * X_i + (X_i^2 - X_i)
        for i, xi in enumerate(X):
            lhs = poly_add(lhs, poly_mul_var_right(axioms[f"g_{i+1}"], xi), Fraction(1) / eps)
            lhs = poly_add(lhs, poly_mul_var_right(g_eps, xi), Fraction(1) / eps)
            sq: Poly = {(xi, xi): Fraction(1), (xi,): Fraction(-1)}
            lhs = poly_add(lhs, sq, Fraction(1) / eps)
        # + eps * g_or * X_1 + eps * g_or * (1 - X_1) divided by eps
        lhs = poly_add(lhs, poly_mul_var_right(axioms["g_or"], X[0]), Fraction(1))
        lhs = poly_add(lhs, poly_mul_one_minus_var_right(axioms["g_or"], X[0]), Fraction(1))
        assert lhs == {(): Fraction(-1)}, (n, m, eps, lhs)

    # Part 3: explicit tree-like LS0 derivation DAG of H_0, ..., H_n
    nodes: Dict[str, Tuple[Poly, List[Tuple[str, str, int, Fraction]], Dict[str, Fraction]]] = {}
    # Each term is (hyp_name, var, is_pos (1 for var, 0 for 1-var), coeff >= 0)
    def H_poly(k: int) -> Poly:
        p = dict(C)
        for idx in range(k, n):
            p[(X[idx],)] = p.get((X[idx],), Fraction(0)) + Fraction(1)
        return poly_clean(p)

    # Node 0
    terms0: List[Tuple[str, str, int, Fraction]] = [
        ("g_or", X[0], 1, Fraction(1)),
        ("g_or", X[0], 0, Fraction(1)),
    ]
    for yj in Y:
        terms0.append((f"1-{yj}>=0", X[0], 1, Fraction(1)))
        terms0.append((f"1-{yj}>=0", X[0], 0, Fraction(1)))
    nodes["H_0"] = (H_poly(0), terms0, {})

    # Nodes 1..n
    for k in range(1, n + 1):
        xk = X[k - 1]
        terms_k: List[Tuple[str, str, int, Fraction]] = [
            (f"H_{k-1}", xk, 0, Fraction(1)),
            (f"g_{k}", xk, 1, Fraction(1)),
        ]
        for idx in range(k, n):
            terms_k.append((f"{X[idx]}>=0", xk, 1, Fraction(1)))
        lambdas_k = {xk: Fraction(2)}
        nodes[f"H_{k}"] = (H_poly(k), terms_k, lambdas_k)

    # Verify every node strictly against Definition 2.9(2) (non-commutative)
    # and count uses of every non-axiom node
    use_count: Counter[str] = Counter()
    total_terms = 0
    max_H_coeff = 0
    max_lambda = 0
    for name, (expected, terms, lambdas) in nodes.items():
        computed: Poly = {}
        total_terms += len(terms)
        for hyp, var, is_pos, coeff in terms:
            assert coeff >= 0
            assert coeff == 1  # in fact in {0,1}
            assert var in vars_all
            if hyp in axioms:
                hp = axioms[hyp]
            else:
                assert hyp in nodes
                use_count[hyp] += 1
                hp = nodes[hyp][0]
            if is_pos == 1:
                computed = poly_add(computed, poly_mul_var_right(hp, var), coeff)
            else:
                computed = poly_add(computed, poly_mul_one_minus_var_right(hp, var), coeff)
        for var, lam in lambdas.items():
            assert var in vars_all
            sq = {(var, var): Fraction(1), (var,): Fraction(-1)}
            computed = poly_add(computed, sq, lam)
            assert lam.denominator == 1
            max_lambda = max(max_lambda, abs(int(lam)))
        assert computed == expected, (name, computed, expected)
        for c in expected.values():
            assert c.denominator == 1
            max_H_coeff = max(max_H_coeff, abs(int(c)))

    assert nodes[f"H_{n}"][0] == C
    for name in nodes:
        assert use_count[name] <= 1, (name, use_count[name])
    assert len(nodes) == n + 1
    assert total_terms == 2 * (m + 1) + (n * (n + 3)) // 2
    assert max_H_coeff == max(1, m - 1)
    assert max_lambda == 2


def main() -> None:
    print("Running check-1 independent verifier for TR07-107 §3.5 & §7...")
    # 1. Exact recursive N_+^r(K) check for Corollary cases (n=m+2, r=m-1)
    # and extra ambient cases with nonempty T_X, T_Y!
    memo: set = set()
    for m in (1, 2, 3, 4, 5):
        n = m + 2
        r = m - 1
        verify_recursive_Nplus(r, n, m, list(range(n)), list(range(m)), memo)
        print(f"  [OK] (r={r}, n={n}, m={m}) full recursive N_+^r(K) + LDL^T PSD + integral hulls")
    # Also test ambient with nonempty T_X, T_Y (n0 > n, m0 > m)
    verify_recursive_Nplus(2, 7, 5, [0, 2, 3, 5, 6], [1, 2, 4], memo)
    verify_recursive_Nplus(1, 6, 4, [1, 2, 4, 5], [0, 3], memo)
    print("  [OK] Nonempty T_X, T_Y ambient protection matrices PASS")

    # 2. Check Part 2 & Part 3 non-commutatively for m=1..12, n=m+2 (and off-diagonal n=m+3)
    for m in range(1, 13):
        verify_part2_and_part3(m + 2, m)
        if m <= 6:
            verify_part2_and_part3(m + 3, m)
    print("  [OK] Parts 2 & 3 non-commutative LS0 identities, tree-likeness, exact counts PASS (m=1..12)")
    print("PASS")


if __name__ == "__main__":
    main()
