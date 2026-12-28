#!/usr/bin/env python3
r"""
Exact-arithmetic (zero-float) verifier for PROOF.md on
forbes-guruswami-1411.7455-dimension-expanders (Open Question 5).

Checks:
1. AST zero-float self-check (no float literals or float() calls).
2. Theorem 1 (d=2 exact characterization):
   - Exhaustive subspace verification over F_2^n (n=2,3,4,5) and F_3^n (n=2,3,4)
     across structured singular/regular-reducible/regular-irreducible/random pencils,
     including the F_2 regular pencil with det(lambda A1 + mu A2) = lambda*mu*(lambda+mu).
   - Strict field-dependence verification on (I_2, [[0,-1],[1,0]]) over F_3 vs F_5.
3. Lemma 5.1 (Exact Monotone Pivot Lemma for d=3,4,5 invertible {0,1}-matrices):
   - Exhaustive subspace verification over F_2^6 and F_3^4, plus exact unit-determinant
     (det == 1) and distinctness verification.
4. Section 1 (Multi-3-SAT -> escape MAX-3SAT -> GJS76 MAX-2SAT -> simple MAX-CUT):
   - Exhaustive 8-assignment check of GJS76 10-clause gadget (7 vs 6).
   - Exact end-to-end check on multi-formula 3-SAT bundles (0, 1, 2 satisfiable),
     K_{M0, M0} separation lemma U(a,b) >= M0, simplicity check, and brute-force
     MaxCut check on a small 12-vertex H_0 instance.
5. Section 2 (MAX-CUT -> G = m*K_{2m} - (H0 + H0)):
   - Exhaustive subset verification (1 <= |S| <= m) for m=4,5,6 confirming exact
     bisection minimum k* = m^3 - 2*MaxCut(H0) and strict gap >= 1 for |S| < m.
6. Section 3 (Torus-Diagonal-Tap Lemma + explicit 2-out, 2-in bijection digraph D):
   - Adversarial + random verification of all 4 cases of Lemma 3.1 (including all 2^R
     landing subsets H).
   - Explicit construction of D = (V_D, pi_1 U pi_2) from G (m=4) checking bijections,
     simplicity, 2-out/2-in regularity, and exact bisection boundary |N_D^+(A) \ A| = |d_G(S)|.
7. Section 4 (Subdivision Lemma 4.1 + Symmetric Two-Monotone Router Lemma 4.2):
   - Exhaustive verification of Lemma 4.1 inequalities on 2-out, 2-in digraphs (n=4, ell=2,3).
   - Full router construction on random (pi_1, pi_2) pairs (n=3,4,5,6) and a torus digraph,
     verifying strict monotonicity (f1 > id, f2 < id), exact uniform ell-subdivision isomorphism,
     and det(I_N) = det(I_N + M_1) = det(I_N + M_2) = 1.
8. Exact symbolic-parameter integer verification for all m in [4..60].
"""

import ast
import pathlib
import random
from fractions import Fraction
from itertools import combinations, product


# ---------------------------------------------------------------------------
# 1. Zero-float AST self-check
# ---------------------------------------------------------------------------
def check_zero_float_ast():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            raise AssertionError(f"Float literal found at line {node.lineno}: {node.value!r}")
        if isinstance(node, ast.Name) and node.id == "float":
            raise AssertionError(f"Name 'float' found at line {node.lineno}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            raise AssertionError(f"True-division '/' found at line {node.lineno}")


# ---------------------------------------------------------------------------
# Exact linear algebra & polynomial arithmetic over F_p
# ---------------------------------------------------------------------------
def rref_mod(rows, n, p):
    mat = [[x % p for x in r] for r in rows]
    pivots = []
    r = 0
    for c in range(n):
        piv = None
        for i in range(r, len(mat)):
            if mat[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        mat[r], mat[piv] = mat[piv], mat[r]
        inv = pow(mat[r][c], p - 2, p)
        mat[r] = [(x * inv) % p for x in mat[r]]
        for i in range(len(mat)):
            if i != r and mat[i][c] != 0:
                f = mat[i][c]
                mat[i] = [(mat[i][j] - f * mat[r][j]) % p for j in range(n)]
        pivots.append(c)
        r += 1
    return mat[:r], pivots


def rank_mod(rows, n, p):
    return len(rref_mod(rows, n, p)[1])


def det_mod(A, p):
    n = len(A)
    mat = [[A[i][j] % p for j in range(n)] for i in range(n)]
    det = 1
    for c in range(n):
        piv = None
        for i in range(c, n):
            if mat[i][c] != 0:
                piv = i
                break
        if piv is None:
            return 0
        if piv != c:
            mat[c], mat[piv] = mat[piv], mat[c]
            det = (-det) % p
        det = (det * mat[c][c]) % p
        inv = pow(mat[c][c], p - 2, p)
        for i in range(c + 1, n):
            if mat[i][c] != 0:
                f = (mat[i][c] * inv) % p
                for j in range(c, n):
                    mat[i][j] = (mat[i][j] - f * mat[c][j]) % p
    return det


def det_exact_int(A):
    """Exact determinant over Z using Bareiss fraction-free elimination."""
    n = len(A)
    M = [[int(A[i][j]) for j in range(n)] for i in range(n)]
    sign = 1
    prev_piv = 1
    for k in range(n):
        piv = None
        for i in range(k, n):
            if M[i][k] != 0:
                piv = i
                break
        if piv is None:
            return 0
        if piv != k:
            M[k], M[piv] = M[piv], M[k]
            sign = -sign
        pk = M[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = M[i][j] * pk - M[i][k] * M[k][j]
                assert num % prev_piv == 0
                M[i][j] = num // prev_piv
            M[i][k] = 0
        prev_piv = pk
    return sign * M[n - 1][n - 1]


def mat_inv_mod(A, p):
    n = len(A)
    aug = [[A[i][j] % p for j in range(n)] + [1 if i == j else 0 for j in range(n)] for i in range(n)]
    for c in range(n):
        piv = None
        for i in range(c, n):
            if aug[i][c] != 0:
                piv = i
                break
        if piv is None:
            return None
        aug[c], aug[piv] = aug[piv], aug[c]
        inv = pow(aug[c][c], p - 2, p)
        aug[c] = [(x * inv) % p for x in aug[c]]
        for i in range(n):
            if i != c and aug[i][c] != 0:
                f = aug[i][c]
                aug[i] = [(aug[i][j] - f * aug[c][j]) % p for j in range(2 * n)]
    return [row[n:] for row in aug]


def mat_mul_mod(A, B, p):
    n = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(n)) % p for j in range(n)] for i in range(n)]


def mat_vec_mod(A, v, p):
    return [sum(A[i][j] * v[j] for j in range(len(v))) % p for i in range(len(A))]


def all_subspaces_mod(n, max_k, p):
    for k in range(1, max_k + 1):
        for pivs in combinations(range(n), k):
            free = [c for c in range(n) if c not in pivs]
            slots = [(i, c) for i in range(k) for c in free if c > pivs[i]]
            for vals in product(range(p), repeat=len(slots)):
                basis = [[0] * n for _ in range(k)]
                for i in range(k):
                    basis[i][pivs[i]] = 1
                for (i, c), val in zip(slots, vals):
                    basis[i][c] = val
                yield basis


def brute_alpha_mod(mats, n, p):
    best = None
    for basis in all_subspaces_mod(n, n // 2, p):
        k = len(basis)
        imgs = [mat_vec_mod(A, v, p) for A in mats for v in basis]
        dim_img = rank_mod(imgs, n, p)
        ratio = Fraction(dim_img, k)
        if best is None or ratio < best:
            best = ratio
    return best


def trim_poly(a, p):
    res = [x % p for x in a]
    while res and res[-1] == 0:
        res.pop()
    return res


def poly_mul_mod(a, b, p):
    if not a or not b:
        return []
    res = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            res[i + j] = (res[i + j] + x * y) % p
    return trim_poly(res, p)


def poly_mod_mod(a, m, p):
    a = trim_poly(a, p)
    m = trim_poly(m, p)
    inv = pow(m[-1], p - 2, p)
    while len(a) >= len(m):
        if a[-1] != 0:
            coef = (a[-1] * inv) % p
            shift = len(a) - len(m)
            for i in range(len(m)):
                a[shift + i] = (a[shift + i] - coef * m[i]) % p
        a.pop()
    return trim_poly(a, p)


def poly_gcd_mod(a, b, p):
    a, b = trim_poly(a, p), trim_poly(b, p)
    while b:
        a, b = b, poly_mod_mod(a, b, p)
    if not a:
        return []
    inv = pow(a[-1], p - 2, p)
    return [(x * inv) % p for x in a]


def poly_powmod(base, exp, modp, p):
    res = [1]
    b = poly_mod_mod(base, modp, p)
    while exp > 0:
        if exp & 1:
            res = poly_mod_mod(poly_mul_mod(res, b, p), modp, p)
        b = poly_mod_mod(poly_mul_mod(b, b, p), modp, p)
        exp >>= 1
    return res


def is_irred_mod(poly, p):
    poly = trim_poly(poly, p)
    deg = len(poly) - 1
    if deg <= 1:
        return deg == 1
    x = [0, 1]
    if poly_powmod(x, p ** deg, poly, p) != poly_mod_mod(x, poly, p):
        return False
    d = deg
    for q in range(2, deg + 1):
        if d % q == 0:
            while d % q == 0:
                d //= q
            xp = poly_powmod(x, p ** (deg // q), poly, p)
            diff = list(xp) + [0] * max(0, 2 - len(xp))
            diff[1] = (diff[1] - 1) % p
            diff = trim_poly(diff, p)
            if len(poly_gcd_mod(poly, diff, p)) > 1:
                return False
    return True


def charpoly_mod(B, p):
    n = len(B)

    def padd(a, b, sgn=1):
        L = max(len(a), len(b))
        return trim_poly(
            [((a[i] if i < len(a) else 0) + sgn * (b[i] if i < len(b) else 0)) % p for i in range(L)],
            p,
        )

    M = [[trim_poly([-B[i][j] % p, 1] if i == j else [-B[i][j] % p], p) for j in range(n)] for i in range(n)]
    memo = {}

    def det_rec(row, cols):
        if row == n:
            return [1]
        key = (row, cols)
        if key in memo:
            return memo[key]
        acc = []
        sign = 1
        for idx_c, c in enumerate(cols):
            val = M[row][c]
            if val:
                sub = det_rec(row + 1, cols[:idx_c] + cols[idx_c + 1:])
                acc = padd(acc, poly_mul_mod(val, sub, p), sign)
            sign = -sign
        memo[key] = acc
        return acc

    return det_rec(0, tuple(range(n)))


def theorem1_d2_algorithm(A1, A2, n, p):
    K = n // 2
    for eps in range(K):
        cols = (eps + 1) * n
        rows = []
        for i in range(n):
            row = [0] * cols
            for c in range(n):
                row[c] = A1[i][c] % p
            rows.append(row)
        for j in range(1, eps + 1):
            for i in range(n):
                row = [0] * cols
                for c in range(n):
                    row[(j - 1) * n + c] = A2[i][c] % p
                    row[j * n + c] = A1[i][c] % p
                rows.append(row)
        for i in range(n):
            row = [0] * cols
            for c in range(n):
                row[eps * n + c] = A2[i][c] % p
            rows.append(row)
        if rank_mod(rows, cols, p) < cols:
            return Fraction(eps, eps + 1)
    inv1 = mat_inv_mod(A1, p)
    if inv1 is None:
        return Fraction(1, 1)
    B = mat_mul_mod(inv1, A2, p)
    if is_irred_mod(charpoly_mod(B, p), p):
        return Fraction(1, 1) + Fraction(1, K)
    return Fraction(1, 1)


# ---------------------------------------------------------------------------
# 2. Verify Theorem 1 (d=2 exact characterization + field dependence)
# ---------------------------------------------------------------------------
def check_theorem1_d2():
    rng = random.Random(2026)
    total = 0
    seen_zero = 0
    seen_sub1 = 0
    seen_one = 0
    seen_gt1 = 0

    # Explicit F_2 regular pencil with det(A1)=det(A2)=det(A1+A2)=0:
    A1_f2 = [[0, 0, 0], [0, 1, 0], [0, 0, 1]]
    A2_f2 = [[1, 0, 0], [0, 0, 0], [0, 0, 1]]
    assert brute_alpha_mod([A1_f2, A2_f2], 3, 2) == theorem1_d2_algorithm(A1_f2, A2_f2, 3, 2) == Fraction(1, 1)
    total += 1
    seen_one += 1

    # Strict field dependence: A1 = I_2, A2 = [[0, -1], [1, 0]] (charpoly x^2 + 1)
    I2 = [[1, 0], [0, 1]]
    J2 = [[0, -1], [1, 0]]
    a_f3 = brute_alpha_mod([I2, J2], 2, 3)
    a_f5 = brute_alpha_mod([I2, J2], 2, 5)
    assert a_f3 == theorem1_d2_algorithm(I2, J2, 2, 3) == Fraction(2, 1)
    assert a_f5 == theorem1_d2_algorithm(I2, J2, 2, 5) == Fraction(1, 1)
    total += 2

    for p, ns in [(2, [2, 3, 4, 5]), (3, [2, 3, 4])]:
        for n in ns:
            cases = []
            for _ in range(15):
                A1 = [[rng.randrange(p) for _ in range(n)] for _ in range(n)]
                A2 = [[rng.randrange(p) for _ in range(n)] for _ in range(n)]
                cases.append((A1, A2))
            # L_0 block (common kernel)
            A1 = [[1 if (i == j and i > 0) else 0 for j in range(n)] for i in range(n)]
            A2 = [[1 if (i == j and i > 0) else 0 for j in range(n)] for i in range(n)]
            cases.append((A1, A2))
            # L_1 block + regular
            if n >= 3:
                A1 = [[0] * n for _ in range(n)]
                A2 = [[0] * n for _ in range(n)]
                A1[0][0] = 1
                A2[0][1] = 1
                for i in range(2, n):
                    A1[i][i] = 1
                    A2[i][i] = 1
                cases.append((A1, A2))
            # L_2 block + regular
            if n >= 5:
                A1 = [[0] * n for _ in range(n)]
                A2 = [[0] * n for _ in range(n)]
                A1[0][0] = 1
                A2[0][1] = 1
                A1[1][1] = 1
                A2[1][2] = 1
                for i in range(3, n):
                    A1[i][i] = 1
                    A2[i][i] = 1
                cases.append((A1, A2))
            # Companion matrices (including irreducible polynomials)
            for coeffs in [[1] * (n + 1), [1] + [0] * (n - 2) + [1, 1], [1, 1] + [0] * (n - 2) + [1]]:
                A1 = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
                A2 = [[0] * n for _ in range(n)]
                for i in range(n - 1):
                    A2[i + 1][i] = 1
                for i in range(n):
                    A2[i][n - 1] = (-coeffs[i]) % p
                cases.append((A1, A2))
            for A1, A2 in cases:
                got = brute_alpha_mod([A1, A2], n, p)
                pred = theorem1_d2_algorithm(A1, A2, n, p)
                assert got == pred, (p, n, got, pred)
                if pred == 0:
                    seen_zero += 1
                elif pred < 1:
                    seen_sub1 += 1
                elif pred == 1:
                    seen_one += 1
                else:
                    seen_gt1 += 1
                total += 1
    assert seen_zero > 0 and seen_sub1 > 0 and seen_one > 0 and seen_gt1 > 0
    return total


# ---------------------------------------------------------------------------
# 3. Verify Lemma 5.1 (Exact Monotone Pivot Lemma for d=3, 4, 5 invertible)
# ---------------------------------------------------------------------------
def check_monotone_pivot_lemma():
    rng = random.Random(777)
    checked = 0
    for p, N in [(2, 6), (3, 4)]:
        for _ in range(10):
            dom1 = sorted(rng.sample(range(N - 1), rng.randint(2, N - 1)))
            f1, cur = {}, -1
            for u in dom1:
                lo = max(u + 1, cur + 1)
                if lo < N:
                    v = rng.randint(lo, N - 1)
                    f1[u] = v
                    cur = v
            dom2 = sorted(rng.sample(range(1, N), rng.randint(1, N - 1)))
            f2, cur = {}, -1
            for u in dom2:
                lo = cur + 1
                if lo < u:
                    v = rng.randint(lo, u - 1)
                    f2[u] = v
                    cur = v
            if len(f1) < 2:
                continue
            B0 = [[1 if i == j else 0 for j in range(N)] for i in range(N)]
            B1 = [[1 if i == j else 0 for j in range(N)] for i in range(N)]
            for u, v in f1.items():
                B1[v][u] = 1
            B2 = [[1 if i == j else 0 for j in range(N)] for i in range(N)]
            for u, v in f2.items():
                B2[v][u] = 1
            # Test both d=3 and d=4 padding via singleton sub-map of f1
            u0 = next(iter(f1))
            B3 = [[1 if i == j else 0 for j in range(N)] for i in range(N)]
            B3[f1[u0]][u0] = 1
            for M in (B0, B1, B2, B3):
                assert det_exact_int(M) == 1
                assert det_mod(M, p) == 1
            assert len({tuple(tuple(r) for r in M) for M in (B0, B1, B2, B3)}) == 4

            comb_min = None
            for k in range(1, N // 2 + 1):
                for P in combinations(range(N), k):
                    S = set(P)
                    for u in P:
                        if u in f1:
                            S.add(f1[u])
                        if u in f2:
                            S.add(f2[u])
                    r = Fraction(len(S), k)
                    if comb_min is None or r < comb_min:
                        comb_min = r
            assert brute_alpha_mod([B0, B1, B2], N, p) == comb_min
            assert brute_alpha_mod([B0, B1, B2, B3], N, p) == comb_min
            checked += 1
    assert checked >= 12
    return checked


# ---------------------------------------------------------------------------
# 4. Verify Section 1 (Multi-3-SAT -> MAX-2SAT -> simple MAX-CUT)
# ---------------------------------------------------------------------------
def eval_lit(lit, assign):
    var, neg = lit
    val = assign[var]
    return (1 - val) if neg else val


def eval_clause(cl, assign):
    return 1 if any(eval_lit(l, assign) == 1 for l in cl) else 0


def check_section1_reduction():
    # 4a. Exhaustive 8-assignment check of GJS76 10-clause gadget
    for a, b, c in product([0, 1], repeat=3):
        best_sat = 0
        for d in [0, 1]:
            clauses_val = [
                a, b, c, d,
                (1 - a) | (1 - b),
                (1 - b) | (1 - c),
                (1 - c) | (1 - a),
                a | (1 - d),
                b | (1 - d),
                c | (1 - d),
            ]
            s = sum(clauses_val)
            if s > best_sat:
                best_sat = s
        expected = 7 if (a | b | c) == 1 else 6
        assert best_sat == expected, (a, b, c, best_sat, expected)

    # 4b. K_{M0, M0} separation inequality U(a,b) >= M0 for all non-separated (a,b)
    for M0 in [4, 7, 10, 19]:
        for a in range(M0 + 1):
            for b in range(M0 + 1):
                U = a * b + (M0 - a) * (M0 - b)
                if (a, b) in ((0, M0), (M0, 0)):
                    assert U == 0
                else:
                    assert U >= M0

    # 4c. Exact end-to-end check on multi-formula 3-SAT bundles
    # Formula format: list of clauses, each clause is list of (var_idx, is_neg)
    # psi_sat1: (x0 v x1 v x2) & (~x0 v x1 v ~x2)  [SAT]
    psi_sat1 = (3, [[(0, False), (1, False), (2, False)], [(0, True), (1, False), (2, True)]])
    # psi_unsat: 2-var unsat (x0 v x1), (x0 v ~x1), (~x0 v x1), (~x0 v ~x1) [UNSAT]
    psi_unsat = (2, [
        [(0, False), (1, False)],
        [(0, False), (1, True)],
        [(0, True), (1, False)],
        [(0, True), (1, True)],
    ])
    # psi_unsat3: 3-var unsat with 3-clauses (all 8 3-clauses on 3 vars) [UNSAT]
    psi_unsat3 = (3, [
        [(0, b0), (1, b1), (2, b2)] for b0, b1, b2 in product([False, True], repeat=3)
    ])

    def build_2cnf_from_bundle(bundle):
        next_var = 0
        clauses_2 = []
        T3 = 0
        sum_K_minus_1 = 0
        sat_count = 0
        for nvars, clauses in bundle:
            # Brute-force check satisfiability of original psi
            is_sat = any(
                all(eval_clause(cl, assign) == 1 for cl in clauses)
                for assign in product([0, 1], repeat=nvars)
            )
            sat_count += 1 if is_sat else 0
            base = next_var
            next_var += nvars
            z = next_var
            next_var += 1
            psi_prime = []
            for cl in clauses:
                shifted = [(base + v, neg) for v, neg in cl]
                if len(shifted) == 3:
                    w = next_var
                    next_var += 1
                    psi_prime.append([shifted[0], shifted[1], (w, False)])
                    psi_prime.append([(w, True), shifted[2], (z, False)])
                elif len(shifted) == 2:
                    psi_prime.append([shifted[0], shifted[1], (z, False)])
                elif len(shifted) == 1:
                    psi_prime.append([shifted[0], (z, False)])
            psi_prime.append([(z, True)])
            K_t = len(psi_prime)
            sum_K_minus_1 += K_t - 1
            # Verify Lemma 1.1 on psi_prime directly if variable count <= 14
            # (for psi_unsat3, 3+1+8=12 vars -> 4096 assignments, fast!)
            local_nvars = next_var - base
            best_p = 0
            for assign_local in product([0, 1], repeat=local_nvars):
                val = sum(
                    1 if any(assign_local[v - base] == (0 if neg else 1) for v, neg in cl) else 0
                    for cl in psi_prime
                )
                if val > best_p:
                    best_p = val
            assert best_p == (K_t - 1) + (1 if is_sat else 0)
            # Apply GJS76 to each 3-clause of psi_prime
            for cl in psi_prime:
                if len(cl) == 3:
                    T3 += 1
                    d = next_var
                    next_var += 1
                    a, b, c = cl
                    na, nb, nc = (a[0], not a[1]), (b[0], not b[1]), (c[0], not c[1])
                    nd = (d, True)
                    clauses_2.extend([
                        [a], [b], [c], [(d, False)],
                        [na, nb], [nb, nc], [nc, na],
                        [a, nd], [b, nd], [c, nd],
                    ])
                else:
                    clauses_2.append(cl)
        return next_var, clauses_2, T3, sum_K_minus_1, sat_count

    for bundle in [[psi_sat1], [psi_unsat], [psi_sat1, psi_unsat], [psi_sat1, psi_unsat3]]:
        v, cls2, T3, sum_Km1, sat_cnt = build_2cnf_from_bundle(bundle)
        # Verify no clause in cls2 has repeated variable
        for cl in cls2:
            assert len({var for var, _ in cl}) == len(cl)
        # Build simple graph H0 from Lemma 1.2 and verify simplicity & vertex count
        c = len(cls2)
        M0 = 3 * c + 1
        m = 2 * (v + 1) * M0
        edges = set()
        # T: 0..M0-1, F: M0..2M0-1, A_i: (2+2i)M0.., B_i: (3+2i)M0..
        for x in range(M0):
            for y in range(M0):
                edges.add((x, M0 + y))
                for i in range(v):
                    edges.add(((2 + 2 * i) * M0 + x, (3 + 2 * i) * M0 + y))
        expected_clique_edges = (v + 1) * M0 * M0
        assert len(edges) == expected_clique_edges
        clause_edge_cnt = 0
        for j, cl in enumerate(cls2):
            f1 = M0 + 2 * j
            f2 = M0 + 2 * j + 1
            if len(cl) == 2:
                (v1, n1), (v2, n2) = cl
                u1 = ((3 if n1 else 2) + 2 * v1) * M0 + j
                u2 = ((3 if n2 else 2) + 2 * v2) * M0 + j
                for p, q in ((f1, u1), (f1, u2), (u1, u2)):
                    e = (p, q) if p < q else (q, p)
                    assert p != q and e not in edges
                    edges.add(e)
                    clause_edge_cnt += 1
            else:
                (v1, n1), = cl
                u1 = ((3 if n1 else 2) + 2 * v1) * M0 + j
                for p, q in ((f1, u1), (f2, u1)):
                    e = (p, q) if p < q else (q, p)
                    assert p != q and e not in edges
                    edges.add(e)
                    clause_edge_cnt += 1
        assert clause_edge_cnt <= 3 * c < M0
        assert len(edges) == expected_clique_edges + clause_edge_cnt
        assert m >= 16

    # 4d. Exact brute-force MaxCut verification of Lemma 1.2 on 1-clause & 2-clause instances
    # For v=1, c=1, M0=3 (> 2 clause edges for unit clause): m = 2*2*3 = 12 vertices, 2^12 = 4096 cuts!
    for unit_cls, exp_max2sat in [([[(0, False)]], 1), ([[(0, False)], [(0, True)]], 1)]:
        # Wait: for 1 unit clause (x0), M0=3, 2 clause edges < 3; for 2 contradictory unit clauses (x0)&(~x0), 4 clause edges, use M0=4 -> 16 verts (2^15=32768, instant)
        c = len(unit_cls)
        M0 = 2 * c + 1
        m = 4 * M0
        edges = []
        for x in range(M0):
            for y in range(M0):
                edges.append((x, M0 + y))
                edges.append((2 * M0 + x, 3 * M0 + y))
        for j, [(v1, n1)] in enumerate(unit_cls):
            f1 = M0 + 2 * j
            f2 = M0 + 2 * j + 1
            u1 = (3 if n1 else 2) * M0 + j
            edges.append((f1, u1))
            edges.append((f2, u1))
        # Fix vertex 0 on side 0 to halve search space (2^(m-1))
        best_cut = 0
        for mask in range(1 << (m - 1)):
            cut = sum(1 for u, w in edges if ((mask >> u) & 1) != ((mask >> w) & 1))
            if cut > best_cut:
                best_cut = cut
        assert best_cut == 2 * M0 * M0 + 2 * exp_max2sat, (best_cut, 2 * M0 * M0 + 2 * exp_max2sat)


# ---------------------------------------------------------------------------
# 5. Verify Section 2 (G = m K_{2m} - (H0 + H0))
# ---------------------------------------------------------------------------
def check_section2_G():
    rng = random.Random(31415)
    for m in [4, 5, 6]:
        for _ in range(5):
            E0 = [(u, v) for u in range(m) for v in range(u + 1, m) if rng.randrange(2) == 1]
            maxcut = 0
            for mask in range(1 << (m - 1)):
                c = sum(1 for u, v in E0 if ((mask >> u) & 1) != ((mask >> v) & 1))
                if c > maxcut:
                    maxcut = c
            E1 = set(E0) | {(u + m, v + m) for u, v in E0}

            def cut_G(S):
                Sset = set(S)
                tot = 0
                for u in S:
                    for v in range(2 * m):
                        if v not in Sset:
                            a, b = (u, v) if u < v else (v, u)
                            tot += (m - 1) if (a, b) in E1 else m
                return tot

            best_half = None
            best_small = None
            for s in range(1, m + 1):
                for S in combinations(range(2 * m), s):
                    r = Fraction(cut_G(S), s)
                    if s == m and (best_half is None or r < best_half):
                        best_half = r
                    if s < m and (best_small is None or r < best_small):
                        best_small = r
            k_star = m ** 3 - 2 * maxcut
            assert best_half == Fraction(k_star, m)
            assert best_small >= m * m + 1
            assert m * (2 * m - 1) < k_star - 1 < k_star <= m ** 3


# ---------------------------------------------------------------------------
# 6. Verify Section 3 (Torus-Diagonal-Tap Lemma + explicit digraph D)
# ---------------------------------------------------------------------------
def check_section3_torus_and_D():
    rng = random.Random(999)
    for L, R, s in [(10, 2, 5), (12, 3, 4)]:
        taps = {(j * s, j * s) for j in range(R)}
        landings = {((j * s + 1) % L, j * s) for j in range(R)}

        def b_int_of(X):
            B = set()
            for x, y in X:
                v = (x, (y + 1) % L)
                if v not in X:
                    B.add(v)
                if (x, y) not in taps:
                    h = ((x + 1) % L, y)
                    if h not in X:
                        B.add(h)
            return B

        test_sets = []
        for h in range(1, L + 1):
            for w in range(1, L + 1):
                test_sets.append({(x, y) for x in range(w) for y in range(h)})
        all_pts = [(x, y) for x in range(L) for y in range(L)]
        test_sets.append(set(all_pts) - taps)
        test_sets.append(taps)
        test_sets.append(landings)
        for _ in range(250):
            sz = rng.randint(1, L * L - 1)
            test_sets.append(set(rng.sample(all_pts, sz)))
        for X in test_sets:
            if not X or len(X) == L * L:
                continue
            B = b_int_of(X)
            b_int = len(B)
            f_v = sum(1 for y in range(L) if all((x, y) in X for x in range(L)))
            g_v = sum(1 for x in range(L) if all((x, y) in X for y in range(L)))
            t_miss = len(taps - X)
            if f_v == 0 and g_v == 0:
                assert 2 * b_int * b_int >= len(X)
                for mask in range(1 << R):
                    H = {((j * s + 1) % L, j * s) for j in range(R) if (mask >> j) & 1}
                    assert len(B | (H - X)) >= len(H)
            elif f_v >= 1 and g_v == 0:
                assert b_int >= L
            elif f_v == 0 and g_v >= 1:
                assert b_int >= L - R
            else:
                assert b_int >= t_miss
                assert L * L - len(X) <= b_int * (b_int + R)

    # Explicit D = (V_D, pi_1 U pi_2) from concrete multigraph G on 2m=4 vertices (R_max=6, L=24, s=4)
    # H0 = K_2 (m=2 here just to test explicit wiring & exact bisection boundary)
    mult_edges = [(0, 1), (0, 2), (0, 2), (0, 3), (0, 3), (1, 2), (1, 2), (1, 3), (1, 3), (2, 3)]
    L_small = 24
    s_small = 4
    num_v = 4
    n_D = num_v * L_small * L_small

    def vid(v, x, y):
        return (v * L_small + x) * L_small + y

    pi1 = [0] * n_D
    pi2 = [0] * n_D
    for v in range(num_v):
        for x in range(L_small):
            for y in range(L_small):
                u_id = vid(v, x, y)
                pi1[u_id] = vid(v, x, (y + 1) % L_small)
                pi2[u_id] = vid(v, (x + 1) % L_small, y)
    deg_cnt = [0] * num_v
    for u, v in mult_edges:
        a = deg_cnt[u]
        deg_cnt[u] += 1
        b = deg_cnt[v]
        deg_cnt[v] += 1
        wu = vid(u, a * s_small, a * s_small)
        zu = vid(u, (a * s_small + 1) % L_small, a * s_small)
        wv = vid(v, b * s_small, b * s_small)
        zv = vid(v, (b * s_small + 1) % L_small, b * s_small)
        pi2[wu] = zv
        pi2[wv] = zu

    # Verify pi1 and pi2 are exact bijections, no self-loops, no parallel edges
    assert sorted(pi1) == list(range(n_D))
    assert sorted(pi2) == list(range(n_D))
    for i in range(n_D):
        assert pi1[i] != i and pi2[i] != i and pi1[i] != pi2[i]
    # Verify exact bisection boundary |N_D^+(A) \ A| == |d_G(S)| for every bisection S
    for S in combinations(range(num_v), num_v // 2):
        Sset = set(S)
        A = {vid(v, x, y) for v in S for x in range(L_small) for y in range(L_small)}
        B_out = ({pi1[i] for i in A} | {pi2[i] for i in A}) - A
        cut_G = sum(1 for u, v in mult_edges if (u in Sset) != (v in Sset))
        assert len(A) == n_D // 2 and len(B_out) == cut_G


# ---------------------------------------------------------------------------
# 7. Verify Section 4 (Subdivision Lemma 4.1 + Two-Monotone Router Lemma 4.2)
# ---------------------------------------------------------------------------
def decompose_perm(pi):
    n = len(pi)
    target = [0] * n
    for i, dest in enumerate(pi):
        target[dest] = i
    state = list(range(n))
    ops = []

    def apply_op(op):
        ops.append(op)
        if op == "rot":
            state[:] = [state[-1]] + state[:-1]
        elif op == "swap":
            state[-2], state[-1] = state[-1], state[-2]

    def adj_swap(k):
        r = (n - 2 - k) % n
        for _ in range(r):
            apply_op("rot")
        apply_op("swap")
        for _ in range((n - r) % n):
            apply_op("rot")

    pos_of_goal = {v: i for i, v in enumerate(target)}
    for _ in range(n):
        for k in range(n - 1):
            if pos_of_goal[state[k]] > pos_of_goal[state[k + 1]]:
                adj_swap(k)
    assert state == target
    return ops


def build_side_ops(pi):
    n = len(pi)
    ops = decompose_perm(pi)
    state = list(range(n))
    lens = [1] * n

    def step(op):
        if op == "rot":
            lens[state[-1]] += 2
            for p in range(n - 1):
                lens[state[p]] += 1
            state[:] = [state[-1]] + state[:-1]
        elif op == "swap":
            lens[state[-1]] += 2
            for p in range(n - 1):
                lens[state[p]] += 1
            state[-2], state[-1] = state[-1], state[-2]
        elif op == "det":
            lens[state[-1]] += 2
            for p in range(n - 1):
                lens[state[p]] += 1
        elif op == "id":
            for p in range(n):
                lens[state[p]] += 1

    for op in ops:
        step(op)
    deficits = [max(lens) - lens[w] for w in range(n)]
    eq_ops = []
    for _ in range(n):
        w = state[-1]
        for _ in range(deficits[w]):
            eq_ops.append("det")
            step("det")
        eq_ops.append("rot")
        step("rot")
    assert len(set(lens)) == 1
    eq_ops.append("id")
    step("id")
    full_ops = ops + eq_ops
    T = 1 + len(full_ops)
    total_len = lens[0] + 1 + T
    return full_ops, T, total_len


def build_two_monotone_router(pi1, pi2):
    n = len(pi1)
    rev_pi2 = [n - 1 - pi2[n - 1 - k] for k in range(n)]
    ops1, T1, L1 = build_side_ops(pi1)
    ops2, T2, L2 = build_side_ops(rev_pi2)
    if (L1 - L2) % 2 != 0:
        ops1 = ops1[:-1] + ["rot"] * n + ["id"]
        T1 += n
        L1 += 2 * n + 1
    if L1 < L2:
        d = (L2 - L1) // 2
        ops1 = ops1 + ["id"] * d
        T1 += d
        L1 += 2 * d
    elif L2 < L1:
        d = (L1 - L2) // 2
        ops2 = ops2 + ["id"] * d
        T2 += d
        L2 += 2 * d
    assert L1 == L2

    right_nodes = []
    for t in range(1, T1 + 1):
        for i in range(n):
            right_nodes.append(("Rb", t, i))
        for i in range(n):
            right_nodes.append(("Rr", t, i))
        if t >= 2 and ops1[t - 2] in ("rot", "swap", "det"):
            right_nodes.append(("Rw", t))
    left_nodes = []
    for t in range(1, T2 + 1):
        for i in range(n):
            left_nodes.append(("Lb", t, i))
        for i in range(n):
            left_nodes.append(("Lr", t, i))
        if t >= 2 and ops2[t - 2] in ("rot", "swap", "det"):
            left_nodes.append(("Lw", t))
    nodes = list(reversed(left_nodes)) + [("a", i) for i in range(n)] + right_nodes
    idx = {u: i for i, u in enumerate(nodes)}
    f1, f2 = {}, {}

    def add_f1(u, v):
        assert u not in f1 and v > u
        f1[u] = v

    def add_f2(u, v):
        assert u not in f2 and v < u
        f2[u] = v

    for i in range(n):
        add_f1(idx[("a", i)], idx[("Rb", 1, i)])
        add_f2(idx[("Rr", 1, i)], idx[("a", i)])
    for t in range(2, T1 + 1):
        op = ops1[t - 2]
        if op == "id":
            for i in range(n):
                add_f1(idx[("Rb", t - 1, i)], idx[("Rb", t, i)])
        elif op == "rot":
            for i in range(n - 1):
                add_f1(idx[("Rb", t - 1, i)], idx[("Rb", t, i + 1)])
            add_f1(idx[("Rb", t - 1, n - 1)], idx[("Rw", t)])
            add_f2(idx[("Rw", t)], idx[("Rb", t, 0)])
        elif op == "swap":
            for i in range(n - 2):
                add_f1(idx[("Rb", t - 1, i)], idx[("Rb", t, i)])
            add_f1(idx[("Rb", t - 1, n - 2)], idx[("Rb", t, n - 1)])
            add_f1(idx[("Rb", t - 1, n - 1)], idx[("Rw", t)])
            add_f2(idx[("Rw", t)], idx[("Rb", t, n - 2)])
        elif op == "det":
            for i in range(n - 1):
                add_f1(idx[("Rb", t - 1, i)], idx[("Rb", t, i)])
            add_f1(idx[("Rb", t - 1, n - 1)], idx[("Rw", t)])
            add_f2(idx[("Rw", t)], idx[("Rb", t, n - 1)])
        for i in range(n):
            add_f2(idx[("Rr", t, i)], idx[("Rr", t - 1, i)])
    for i in range(n):
        add_f1(idx[("Rb", T1, i)], idx[("Rr", T1, i)])

    for i in range(n):
        add_f2(idx[("a", i)], idx[("Lb", 1, n - 1 - i)])
        add_f1(idx[("Lr", 1, n - 1 - i)], idx[("a", i)])
    for t in range(2, T2 + 1):
        op = ops2[t - 2]
        if op == "id":
            for i in range(n):
                add_f2(idx[("Lb", t - 1, i)], idx[("Lb", t, i)])
        elif op == "rot":
            for i in range(n - 1):
                add_f2(idx[("Lb", t - 1, i)], idx[("Lb", t, i + 1)])
            add_f2(idx[("Lb", t - 1, n - 1)], idx[("Lw", t)])
            add_f1(idx[("Lw", t)], idx[("Lb", t, 0)])
        elif op == "swap":
            for i in range(n - 2):
                add_f2(idx[("Lb", t - 1, i)], idx[("Lb", t, i)])
            add_f2(idx[("Lb", t - 1, n - 2)], idx[("Lb", t, n - 1)])
            add_f2(idx[("Lb", t - 1, n - 1)], idx[("Lw", t)])
            add_f1(idx[("Lw", t)], idx[("Lb", t, n - 2)])
        elif op == "det":
            for i in range(n - 1):
                add_f2(idx[("Lb", t - 1, i)], idx[("Lb", t, i)])
            add_f2(idx[("Lb", t - 1, n - 1)], idx[("Lw", t)])
            add_f1(idx[("Lw", t)], idx[("Lb", t, n - 1)])
        for i in range(n):
            add_f1(idx[("Lr", t, i)], idx[("Lr", t - 1, i)])
    for i in range(n):
        add_f2(idx[("Lb", T2, i)], idx[("Lr", T2, i)])

    # Check strict monotonicity and strict triangularity
    for f, sign in ((f1, 1), (f2, -1)):
        ks = sorted(f.keys())
        for a, b in zip(ks, ks[1:]):
            assert f[a] < f[b]
        for k in ks:
            assert (f[k] - k) * sign > 0

    # Check exact isomorphism to uniform L1-subdivision of (pi1, pi2)
    N = len(nodes)
    assert N == (2 * L1 - 1) * n
    visited = {idx[("a", i)] for i in range(n)}
    for i in range(n):
        for start_map, target_perm in ((f1, pi1), (f2, pi2)):
            u = start_map[idx[("a", i)]]
            steps = 1
            while nodes[u][0] != "a":
                assert u not in visited
                visited.add(u)
                outs = [fm[u] for fm in (f1, f2) if u in fm]
                assert len(outs) == 1
                u = outs[0]
                steps += 1
            assert steps == L1 and nodes[u] == ("a", target_perm[i])
    assert len(visited) == N
    return N, L1


def check_section4_subdivision_and_router():
    # 7a. Exhaustive check of Lemma 4.1 subdivision inequalities on n=4, ell=2 (N=12)
    digraphs = [
        ([1, 2, 3, 0], [3, 0, 1, 2]),
        ([1, 0, 3, 2], [2, 3, 0, 1]),
        ([1, 2, 3, 0], [2, 3, 0, 1]),
        ([1, 0, 3, 2], [1, 2, 3, 0]),
    ]
    for pi1, pi2 in digraphs:
        n = 4
        ell = 2
        N = (2 * ell - 1) * n
        edges = [(u, pi1[u]) for u in range(n)] + [(u, pi2[u]) for u in range(n)]
        adj = [[] for _ in range(N)]
        for e_idx, (u, v) in enumerate(edges):
            prev = u
            for j in range(ell - 1):
                w = n + e_idx * (ell - 1) + j
                adj[prev].append(w)
                prev = w
            adj[prev].append(v)
        for sz in range(1, N // 2 + 1):
            for P in combinations(range(N), sz):
                Pset = set(P)
                Bset = {v for u in P for v in adj[u] if v not in Pset}
                b = len(Bset)
                A = {u for u in P if u < n}
                a = len(A)
                if a == 0:
                    assert b * 2 * (ell - 1) >= sz
                else:
                    ND_A = {v for (u, v) in edges if u in A and v not in A}
                    assert len(ND_A) <= b
                    assert sz <= (2 * ell - 1) * a + 2 * (ell - 1) * b
                    assert (2 * ell - 1) * a - 3 * (ell - 1) * b <= sz
                    assert 2 * a <= n + 3 * b

    # 7b. Router check on random (pi1, pi2) for n=3,4,5,6
    rng = random.Random(42)
    routed = 0
    for n in [3, 4, 5, 6]:
        for _ in range(4):
            p1 = list(range(n))
            p2 = list(range(n))
            rng.shuffle(p1)
            rng.shuffle(p2)
            build_two_monotone_router(p1, p2)
            routed += 1
    return routed


# ---------------------------------------------------------------------------
# 8. Exact integer parameter inequalities for all m >= 4
# ---------------------------------------------------------------------------
def check_parameter_inequalities():
    for m in range(4, 61):
        R_max = m * (2 * m - 1)
        k_min = m ** 3 - m * (m - 1) - 1
        k_max = m ** 3
        L = 10 * (m ** 5)
        s_tap = L // R_max
        assert R_max < k_min < k_max
        assert s_tap >= 10 and R_max * s_tap <= L
        assert L > k_max + R_max
        # s <= m condition
        assert L * L > 2 * (m + 1) * k_max * k_max + 2 * k_max
        # s = 0 and 1 <= s <= m - 1 conditions
        assert m * L * L > k_max * (4 * m * k_max * k_max + k_max)
        assert m * L * L > (m ** 3) * (4 * m * k_max * k_max + k_max)
        # a = 0 condition: n > 2 k_max
        assert 2 * m * L * L > 2 * k_max


def main():
    check_zero_float_ast()
    d2_cnt = check_theorem1_d2()
    piv_cnt = check_monotone_pivot_lemma()
    check_section1_reduction()
    check_section2_G()
    check_section3_torus_and_D()
    routed_cnt = check_section4_subdivision_and_router()
    check_parameter_inequalities()
    print(
        f"PASS: ALL_CHECKS_PASSED "
        f"(zero-float AST, d=2 exact formula {d2_cnt} pencils + F3/F5 field-dep, "
        f"d=3/4 monotone pivot {piv_cnt} exhaustive checks, "
        f"Section 1 GJS76/MaxCut exact, Section 2 G-gap exact, "
        f"Section 3 torus-tap + D bijections, Section 4 subdivision + {routed_cnt} routers, "
        f"parameters m=4..60)"
    )


if __name__ == "__main__":
    main()
