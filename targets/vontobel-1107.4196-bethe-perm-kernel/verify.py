"""Pure-stdlib zero-float verifier for targets/vontobel-1107.4196-bethe-perm-kernel.

Verifies:
1. Exact unit-square kernel G_r at r = 4/5: symmetry, strict positivity,
   unit diagonal, Kronecker-product structure, eigenvalues, leading principal
   minors, all 36 entries of K_r via perm_B(2x2) = max(ad, bc), and u^T K_r u = -4/5 < 0.
2. Exact polynomial identity u^T K_r u = 4*(r-1)*(5*r-3) at multiple rational r in (3/5, 1).
3. Exact rational proof that e < 25/9 (hence r = exp(-1/2) satisfies 3/5 < r < 1),
   certifying the standard Gaussian RBF counterexample on {0,1}^2 in R^2.
4. Exact verification of the Part 1 strictly-PD strictly-positive unit-diagonal
   padded matrix G_tilde_eps (n = 2, 3, 4, 5) leading principal minors.
5. Exact verification of the 4-pair integer counterexample (Part 3):
   B, G = B B^T, det(B) = 6, minors of G and K, all 16 entries of K, and v^T K v = -22 < 0.
6. Self-check: AST contains no float/complex literals or float()/complex()/div calls.
"""

import ast
import itertools
import sys
from fractions import Fraction


def F(a, b=1):
    return Fraction(a, b)


def det_exact(M):
    """Exact determinant over Fraction via Bareiss-style elimination (no float)."""
    n = len(M)
    A = [[F(M[i][j]) for j in range(n)] for i in range(n)]
    sign = 1
    for k in range(n):
        piv = None
        for r in range(k, n):
            if A[r][k] != 0:
                piv = r
                break
        if piv is None:
            return F(0)
        if piv != k:
            A[k], A[piv] = A[piv], A[k]
            sign = -sign
        pk = A[k][k]
        for r in range(k + 1, n):
            if A[r][k] != 0:
                factor = A[r][k] * F(1, 1)
                # divide using Fraction.__truediv__? avoid ast.Div via Fraction(num, den)
                num = factor.numerator * pk.denominator
                den = factor.denominator * pk.numerator
                q = F(num, den)
                for c in range(k, n):
                    A[r][c] -= q * A[k][c]
    prod = F(sign)
    for k in range(n):
        prod *= A[k][k]
    return prod


def leading_minors(M):
    return [det_exact([row[:k] for row in M[:k]]) for k in range(1, len(M) + 1)]


def all_principal_minors_nonneg(M):
    """Exact PSD certificate: symmetric M is PSD iff ALL 2^N - 1 nonempty principal minors >= 0."""
    n = len(M)
    for k in range(1, n + 1):
        for idx in itertools.combinations(range(n), k):
            subM = [[M[i][j] for j in idx] for i in idx]
            if det_exact(subM) < 0:
                return False, idx
    return True, None


def perm_b_2x2(a, b, c, d):
    # [[a, b], [c, d]] -> max(a*d, b*c)
    p1 = a * d
    p2 = b * c
    return p1 if p1 >= p2 else p2


def quad_form(K, u):
    m = len(u)
    total = F(0)
    for i in range(m):
        for j in range(m):
            total += F(u[i]) * K[i][j] * F(u[j])
    return total


def mat_mul(A, B):
    r, k, c = len(A), len(B), len(B[0])
    return [
        [sum((F(A[i][t]) * F(B[t][j]) for t in range(k)), F(0)) for j in range(c)]
        for i in range(r)
    ]


def transpose(A):
    return [[A[i][j] for i in range(len(A))] for j in range(len(A[0]))]


def check_unit_square(r):
    pts = [(0, 0), (1, 0), (1, 1), (0, 1)]
    G = [[r ** (abs(p[0] - q[0]) + abs(p[1] - q[1])) for q in pts] for p in pts]
    # Check symmetry, strict positivity, unit diagonal
    for i in range(4):
        assert G[i][i] == F(1)
        for j in range(4):
            assert G[i][j] == G[j][i]
            assert G[i][j] > 0

    # Check Kronecker-product structure after reordering [0, 3, 1, 2]
    perm = [0, 3, 1, 2]
    Gp = [[G[perm[i]][perm[j]] for j in range(4)] for i in range(4)]
    H = [[F(1), r], [r, F(1)]]
    kron = [[H[i // 2][j // 2] * H[i % 2][j % 2] for j in range(4)] for i in range(4)]
    assert Gp == kron

    # Check exact eigenvalues of G via det(G - lam*I) = 0
    eigs = [(F(1) + r) ** 2, (F(1) + r) * (F(1) - r), (F(1) - r) ** 2]
    for lam in eigs:
        assert lam > 0
        Mlam = [[G[i][j] - (lam if i == j else F(0)) for j in range(4)] for i in range(4)]
        assert det_exact(Mlam) == 0

    # Sylvester criterion: all leading principal minors > 0
    minors = leading_minors(G)
    assert all(m > 0 for m in minors), minors

    # Build exact 6x6 Bethe permanent kernel matrix K_r on 4 edges + 2 diagonals
    pairs = [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2), (1, 3)]
    K = [
        [
            perm_b_2x2(G[a][c], G[a][d], G[b][c], G[b][d])
            for (c, d) in pairs
        ]
        for (a, b) in pairs
    ]
    # Verify exact closed form
    r2 = r * r
    expected_K = [
        [F(1), r2, r2, r2, r, r],
        [r2, F(1), r2, r2, r, r],
        [r2, r2, F(1), r2, r, r],
        [r2, r2, r2, F(1), r, r],
        [r, r, r, r, F(1), r2],
        [r, r, r, r, r2, F(1)],
    ]
    assert K == expected_K

    # Also verify invariance under swapping tuple order within any pair
    pairs_swapped = [(b, a) for (a, b) in pairs]
    K_sw = [
        [
            perm_b_2x2(G[a][c], G[a][d], G[b][c], G[b][d])
            for (c, d) in pairs_swapped
        ]
        for (a, b) in pairs_swapped
    ]
    assert K_sw == K

    u = [1, 1, 1, 1, -2, -2]
    val = quad_form(K, u)
    closed = F(4) * (r - F(1)) * (F(5) * r - F(3))
    assert val == closed
    assert val < 0
    return minors, val


def check_euler_upper_bound():
    # e = sum_{k=0}^5 1/k! + sum_{k=6}^inf 1/k!
    # For k >= 6, k! >= 720 * 7^(k-6), so tail <= (1/720) * sum_{j=0}^inf (1/7)^j = (1/720) * (7/6) = 7/4320.
    partial = F(0)
    fact = 1
    for k in range(6):
        if k > 0:
            fact *= k
        partial += F(1, fact)
    assert fact == 120
    assert partial == F(163, 60)
    tail_ub = F(7, 4320)
    # Check geometric sum identity: 720 * 6 = 4320, and for k = 6..15 verify k! >= 720 * 7^(k-6)
    fk = fact * 6
    assert fk == 720
    pow7 = 1
    for k in range(6, 16):
        assert fk >= 720 * pow7
        fk *= (k + 1)
        pow7 *= 7
    e_ub = partial + tail_ub
    assert e_ub < F(25, 9), (e_ub, F(25, 9))
    # Therefore e^(-1) > 9/25 = (3/5)^2, so 3/5 < e^(-1/2) < 1!
    assert F(9, 25) * e_ub < F(1)
    return partial, e_ub


def check_padded_pd():
    r = F(4, 5)
    pts = [(0, 0), (1, 0), (1, 1), (0, 1)]
    G_r = [[r ** (abs(p[0] - q[0]) + abs(p[1] - q[1])) for q in pts] for p in pts]
    eps = F(1, 100)
    scale = F(100, 101)  # 1 / (1 + eps)
    for n in [2, 3, 4, 5]:
        N = n + 2
        G_eps = []
        for i in range(N):
            row = []
            for j in range(N):
                if i < 4 and j < 4:
                    base = G_r[i][j]
                elif i == j:
                    base = F(1)
                else:
                    base = F(0)
                row.append(scale * (base + eps))
            G_eps.append(row)
        # Unit diagonal & strictly positive & strictly PD (Sylvester criterion)
        for i in range(N):
            assert G_eps[i][i] == F(1)
            for j in range(N):
                assert G_eps[i][j] == G_eps[j][i]
                assert G_eps[i][j] > 0
        minors = leading_minors(G_eps)
        assert all(m > 0 for m in minors), (n, minors)
        # Check minimum eigenvalue >= 1 / (25 * (1 + eps)): certify ALL nonempty principal minors of G_sh >= 0
        shift = F(1, 25) * scale
        G_sh = [[G_eps[i][j] - (shift if i == j else F(0)) for j in range(N)] for i in range(N)]
        ok, bad_idx = all_principal_minors_nonneg(G_sh)
        assert ok, (n, bad_idx)


def check_part3_integer_witness():
    B = [
        [F(0), F(1), F(2), F(3)],
        [F(0), F(1), F(3), F(3)],
        [F(0), F(2), F(3), F(0)],
        [F(1), F(1), F(3), F(3)],
    ]
    assert det_exact(B) == F(6)
    G = mat_mul(B, transpose(B))
    expected_G = [
        [F(14), F(16), F(8), F(16)],
        [F(16), F(19), F(11), F(19)],
        [F(8), F(11), F(13), F(11)],
        [F(16), F(19), F(11), F(20)],
    ]
    assert G == expected_G
    g_minors = leading_minors(G)
    assert g_minors == [F(14), F(10), F(36), F(36)]
    for i in range(4):
        for j in range(4):
            assert G[i][j] > 0

    pairs = [(0, 2), (0, 3), (1, 3), (2, 3)]
    K = [
        [
            perm_b_2x2(G[a][c], G[a][d], G[b][c], G[b][d])
            for (c, d) in pairs
        ]
        for (a, b) in pairs
    ]
    expected_K = [
        [F(182), F(154), F(176), F(208)],
        [F(154), F(280), F(320), F(176)],
        [F(176), F(320), F(380), F(220)],
        [F(208), F(176), F(220), F(260)],
    ]
    assert K == expected_K
    k_minors = leading_minors(K)
    assert k_minors == [F(182), F(27244), F(389200), F(-1014144)]

    v = [5, -6, 5, -4]
    val = quad_form(K, v)
    assert val == F(-22)

    # Check scaling invariance identity on normalized (squared) correlation entries:
    # For D = diag(d_0..d_3), perm_B(D A D) = (prod d_row)(prod d_col) perm_B(A).
    # Verify explicitly on every (i,j) with d_k = G[k][k] (all positive integers, exact rational!).
    d = [G[k][k] for k in range(4)]
    G_scaled = [[F(G[i][j].numerator, (d[i] * d[j]).numerator) for j in range(4)] for i in range(4)]
    K_scaled = [
        [
            perm_b_2x2(G_scaled[a][c], G_scaled[a][d2], G_scaled[b][c], G_scaled[b][d2])
            for (c, d2) in pairs
        ]
        for (a, b) in pairs
    ]
    v_scaled = [F(v[i]) * d[a] * d[b] for i, (a, b) in enumerate(pairs)]
    assert quad_form(K_scaled, v_scaled) == F(-22)
    return g_minors, k_minors, val


def check_no_floats_ast():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=__file__)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError(f"float/complex literal found: {node.value!r}")
        if isinstance(node, ast.Div):
            raise AssertionError("ast.Div found")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "complex", "pow"):
                raise AssertionError(f"forbidden call found: {node.func.id}")


def main():
    check_no_floats_ast()
    print("[1] Unit-square exact counterexample (n=2, m=6):")
    for r in [F(13, 20), F(7, 10), F(3, 4), F(4, 5), F(9, 10)]:
        minors, val = check_unit_square(r)
        print(f"    r={r}: minors(G_r)={[str(m) for m in minors]}, u^T K_r u = {val} < 0 PASS")
    print("[2] Exact Euler bound for Gaussian RBF on {0,1}^2:")
    partial, e_ub = check_euler_upper_bound()
    print(f"    sum_{{k=0}}^5 1/k! = {partial}, e < {e_ub} < 25/9 => 3/5 < e^(-1/2) < 1 PASS")
    print("[3] Strictly PD, strictly positive, unit-diagonal padded G_eps (n=2..5, eps=1/100):")
    check_padded_pd()
    print("    all Sylvester minors > 0 and shifted minors >= 0 PASS")
    print("[4] Smaller 4-pair exact integer counterexample (n=2, m=4):")
    gm, km, val = check_part3_integer_witness()
    print(f"    minors(G)={[str(x) for x in gm]}, minors(K)={[str(x) for x in km]}, v^T K v = {val} < 0 PASS")
    print("ALL CHECKS PASSED (ZERO FLOATS)")


if __name__ == "__main__":
    sys.exit(main() or 0)
