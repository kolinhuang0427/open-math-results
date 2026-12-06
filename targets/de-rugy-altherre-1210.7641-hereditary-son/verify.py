#!/usr/bin/env python3
"""Exact zero-float, zero-truediv verifier for de-rugy-altherre-1210.7641-hereditary-son.

Verifies all structural lemmas, symbolic polynomial identities, exact finite-field
and rational matrix ranks, Fourier discrepancy identities, Vandermonde extractions,
and explicit non-asymptotic threshold inequalities supporting Theorems 1-4 in PROOF.md:

  Check 0: Strict AST self-audit (zero float/complex literals, zero ast.Div `/`,
           zero float/complex builtins).
  Check 1: Universal Pure-Son Duality (Lemma 1) on f_h = z_1 P_n + z_2 h and
           g_h = f_h + e_n - d(f_h) over Z (exhaustive over all 64 h for n=2,
           and structured + deterministic pseudorandom h for n=3).
  Check 2: Exact Matrix-Rank Core (Lemmas 2 & 3), Exact Fourier Identity
           (Lemma 4) over F_2 and Z[zeta_3], Elementary Prime-Product Bound
           (Lemma 5), and non-asymptotic threshold inequalities of Theorems 1 & 2.
  Check 3: Theorem 4(a) (Explicit sparse VAC_0 homogeneous pure family f_n with
           VNP-complete son down(f_n)) and Lemma 6: exact symbolic verification
           of f_n, down(f_n), complement H_n, VNP Boolean-witness identity,
           Vandermonde Clique_{n,k} extraction, GF(K_n, clique), and exact
           p-projections HC_m <=_p Clique_{(m-1)^2+2, m+1} and Per_m <=_p Clique_{m^2+1, m+1}.
  Check 4: Theorem 3 (Explicit pure VNP family g_n with down(g_n) in VBP subset VP
           and VNP-complete g_n): exact symbolic verification for n=2, 3 of
           f_n^(3), VNP witness formula for d(f_n^(3)), purity and {0,1}-ness of g_n,
           down(g_n) = f_n^(3) + sum_{j<=D} e_j, and recovery of down(f_n^(4a)).
  Check 5: Theorem 4(b) (Kirchhoff Spanning-Tree polynomial T_n in VBP vs Forest
           polynomial down(T_n)): exact symbolic Matrix-Tree Theorem (n=2,3,4),
           exact down(T_n) = Forest_n (n=2,3,4), and exact apex-at-(-1) Vandermonde
           extraction HC_n^X(down(T_{2n+1})(sigma(X))) = (-1)^n Per_n(X) (n=1,2,3).
"""

from __future__ import annotations

import ast
from fractions import Fraction
from itertools import combinations, permutations
from pathlib import Path


# ---------------------------------------------------------------------------
# Check 0: Strict AST self-audit (zero floats, zero ast.Div `/`)
# ---------------------------------------------------------------------------

def check_0_ast_audit() -> None:
    src_path = Path(__file__).resolve()
    tree = ast.parse(src_path.read_text(encoding="utf-8"), filename=str(src_path))
    for node in ast.walk(tree):
        if isinstance(node, (ast.BinOp, ast.AugAssign)) and isinstance(node.op, ast.Div):
            raise AssertionError(f"Forbidden ast.Div (/) at line {node.lineno}")
        if isinstance(node, ast.Div):
            raise AssertionError("Forbidden ast.Div (/)")
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError(
                f"Forbidden float/complex literal {node.value!r} at line {node.lineno}"
            )
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in {"float", "complex"}:
                raise AssertionError(
                    f"Forbidden call to {node.func.id}() at line {node.lineno}"
                )
    print("CHECK_0_AST_ZERO_FLOAT_AND_TRUEDIV_OK")


# ---------------------------------------------------------------------------
# Exact sparse multilinear polynomial utilities over Z / Fraction
# Monomials are represented as Python int bitmasks (bit i <=> variable i).
# ---------------------------------------------------------------------------

Poly = dict[int, int]
FracPoly = dict[int, Fraction]


def poly_clean(p: Poly) -> Poly:
    return {m: c for m, c in p.items() if c != 0}


def poly_add(a: Poly, b: Poly) -> Poly:
    out = dict(a)
    for m, c in b.items():
        nc = out.get(m, 0) + c
        if nc == 0:
            out.pop(m, None)
        else:
            out[m] = nc
    return out


def poly_sub(a: Poly, b: Poly) -> Poly:
    out = dict(a)
    for m, c in b.items():
        nc = out.get(m, 0) - c
        if nc == 0:
            out.pop(m, None)
        else:
            out[m] = nc
    return out


def poly_mul_disjoint(a: Poly, b: Poly) -> Poly:
    """Multiply two polynomials on disjoint variable supports."""
    out: Poly = {}
    for m1, c1 in a.items():
        for m2, c2 in b.items():
            assert (m1 & m2) == 0, "Expected disjoint supports"
            m = m1 | m2
            out[m] = out.get(m, 0) + c1 * c2
    return poly_clean(out)


def poly_hadamard(a: Poly, b: Poly) -> Poly:
    out: Poly = {}
    for m, c in a.items():
        if m in b:
            prod = c * b[m]
            if prod != 0:
                out[m] = prod
    return out


def is_zero_one(p: Poly) -> bool:
    return all(c == 1 for c in p.values())


def is_pure(p: Poly) -> bool:
    """Check that supports of monomials of p form an antichain (exact BFS closure)."""
    assert is_zero_one(p)
    strict_down: set[int] = set()
    queue: list[int] = []
    for m in p.keys():
        bits = m
        while bits:
            lsb = bits & -bits
            sub = m ^ lsb
            if sub not in strict_down:
                strict_down.add(sub)
                queue.append(sub)
            bits ^= lsb
    while queue:
        cur = queue.pop()
        bits = cur
        while bits:
            lsb = bits & -bits
            sub = cur ^ lsb
            if sub not in strict_down:
                strict_down.add(sub)
                queue.append(sub)
            bits ^= lsb
    return all(m not in strict_down for m in p.keys())


def hereditary_son(p: Poly) -> Poly:
    """Compute down(p) for a {0,1}-multilinear polynomial p."""
    assert is_zero_one(p)
    seen: set[int] = set()
    for m in p.keys():
        sub = m
        while True:
            seen.add(sub)
            if sub == 0:
                break
            sub = (sub - 1) & m
    return {m: 1 for m in seen}


def shadow_deg_minus_1(p: Poly, deg: int) -> Poly:
    """Compute partial(p) = HC_{deg-1}(down(p)) for a homogeneous degree-deg {0,1} poly."""
    assert is_zero_one(p)
    out: Poly = {}
    for m in p.keys():
        assert m.bit_count() == deg
        bits = m
        while bits:
            lsb = bits & -bits
            out[m ^ lsb] = 1
            bits ^= lsb
    return out


def elem_sym(var_indices: list[int], k: int) -> Poly:
    out: Poly = {}
    for comb in combinations(var_indices, k):
        mask = 0
        for idx in comb:
            mask |= 1 << idx
        out[mask] = 1
    return out


def poly_restrict_zero(p: Poly, zero_mask: int) -> Poly:
    """Set variables in zero_mask to 0."""
    return {m: c for m, c in p.items() if (m & zero_mask) == 0}


def poly_restrict_one(p: Poly, one_mask: int) -> Poly:
    """Set variables in one_mask to 1."""
    out: Poly = {}
    for m, c in p.items():
        nm = m & ~one_mask
        out[nm] = out.get(nm, 0) + c
    return poly_clean(out)


def poly_eval_mod(p: Poly, vals: list[int], mod: int) -> int:
    total = 0
    for m, c in p.items():
        term = c % mod
        bits = m
        while bits and term != 0:
            lsb = bits & -bits
            idx = lsb.bit_length() - 1
            term = (term * vals[idx]) % mod
            bits ^= lsb
        total = (total + term) % mod
    return total


def poly_eval_frac(p: Poly, vals: list[Fraction]) -> Fraction:
    total = Fraction(0)
    for m, c in p.items():
        term = Fraction(c)
        bits = m
        while bits and term != 0:
            lsb = bits & -bits
            idx = lsb.bit_length() - 1
            term *= vals[idx]
            bits ^= lsb
        total += term
    return total


def vandermonde_extract_row(nodes: list[Fraction], target_deg: int) -> list[Fraction]:
    """Return weights beta_0, ..., beta_d in Q such that sum_t beta_t * nodes[t]^j = delta_{j, target_deg}."""
    d_plus_1 = len(nodes)
    assert 0 <= target_deg < d_plus_1
    # Solve V^T * beta = e_{target_deg}, where V^T[j][t] = nodes[t]^j.
    mat: list[list[Fraction]] = []
    for j in range(d_plus_1):
        row = [nodes[t] ** j for t in range(d_plus_1)]
        row.append(Fraction(1 if j == target_deg else 0))
        mat.append(row)
    # Exact Gaussian elimination over Q (Fraction, using multiplication by reciprocal, zero `/`).
    for col in range(d_plus_1):
        pivot = None
        for r in range(col, d_plus_1):
            if mat[r][col] != 0:
                pivot = r
                break
        assert pivot is not None, "Singular Vandermonde matrix"
        mat[col], mat[pivot] = mat[pivot], mat[col]
        pv = mat[col][col]
        inv_pv = Fraction(pv.denominator, pv.numerator)
        mat[col] = [x * inv_pv for x in mat[col]]
        for r in range(d_plus_1):
            if r != col and mat[r][col] != 0:
                factor = mat[r][col]
                mat[r] = [mat[r][c] - factor * mat[col][c] for c in range(d_plus_1 + 1)]
    beta = [mat[t][d_plus_1] for t in range(d_plus_1)]
    # Self-verify Vandermonde identity
    for j in range(d_plus_1):
        s = sum((beta[t] * (nodes[t] ** j) for t in range(d_plus_1)), Fraction(0))
        assert s == Fraction(1 if j == target_deg else 0)
    return beta


# ---------------------------------------------------------------------------
# Exact Matrix Rank over F_p and Q
# ---------------------------------------------------------------------------

def rank_mod_p(rows: list[list[int]], p: int) -> int:
    if not rows:
        return 0
    mat = [[x % p for x in row] for row in rows]
    nrows = len(mat)
    ncols = len(mat[0])
    r = 0
    for c in range(ncols):
        pivot = None
        for i in range(r, nrows):
            if mat[i][c] != 0:
                pivot = i
                break
        if pivot is None:
            continue
        mat[r], mat[pivot] = mat[pivot], mat[r]
        inv = pow(mat[r][c], p - 2, p)
        mat[r] = [(x * inv) % p for x in mat[r]]
        for i in range(r + 1, nrows):
            f = mat[i][c]
            if f != 0:
                mat[i] = [(mat[i][j] - f * mat[r][j]) % p for j in range(ncols)]
        r += 1
        if r == nrows:
            break
    return r


def rank_frac(rows: list[list[Fraction]]) -> int:
    if not rows:
        return 0
    mat = [list(row) for row in rows]
    nrows = len(mat)
    ncols = len(mat[0])
    r = 0
    for c in range(ncols):
        pivot = None
        for i in range(r, nrows):
            if mat[i][c] != 0:
                pivot = i
                break
        if pivot is None:
            continue
        mat[r], mat[pivot] = mat[pivot], mat[r]
        pv = mat[r][c]
        inv = Fraction(pv.denominator, pv.numerator)
        mat[r] = [x * inv for x in mat[r]]
        for i in range(r + 1, nrows):
            f = mat[i][c]
            if f != 0:
                mat[i] = [mat[i][j] - f * mat[r][j] for j in range(ncols)]
        r += 1
        if r == nrows:
            break
    return r


# ---------------------------------------------------------------------------
# Check 1: Universal Pure-Son Duality (Lemma 1 in PROOF.md)
# ---------------------------------------------------------------------------

def build_pair_product(n: int) -> Poly:
    """P_n(x_0..x_{n-1}, y_0..y_{n-1}) = prod_{i=0}^{n-1} (x_i + y_i)."""
    p: Poly = {0: 1}
    for i in range(n):
        xi = 1 << i
        yi = 1 << (n + i)
        p = poly_mul_disjoint(p, {xi: 1, yi: 1})
    return p


def check_1_universal_duality() -> None:
    # n = 2: exhaustive over ALL 2^6 = 64 homogeneous degree-2 multilinear {0,1} h
    n = 2
    P2 = build_pair_product(n)
    all_vars = list(range(2 * n + 2))
    z1_bit = 1 << (2 * n)
    z2_bit = 1 << (2 * n + 1)
    z_mask = z1_bit | z2_bit
    mons_n = [sum(1 << i for i in comb) for comb in combinations(range(2 * n), n)]
    assert len(mons_n) == 6
    e_le_n: Poly = {}
    for j in range(n + 1):
        e_le_n = poly_add(e_le_n, elem_sym(all_vars, j))
    e_n_all = elem_sym(all_vars, n)
    e_n_xy = elem_sym(list(range(2 * n)), n)

    for bits in range(1 << len(mons_n)):
        h = {mons_n[i]: 1 for i in range(len(mons_n)) if (bits >> i) & 1}
        f_h = poly_add(poly_mul_disjoint({z1_bit: 1}, P2), poly_mul_disjoint({z2_bit: 1}, h))
        assert is_zero_one(f_h) and is_pure(f_h)
        df_h = shadow_deg_minus_1(f_h, n + 1)
        g_h = poly_add(f_h, poly_sub(e_n_all, df_h))
        assert is_zero_one(g_h), f"g_h not {{0,1}} for bits={bits}"
        assert is_pure(g_h), f"g_h not pure for bits={bits}"
        son_g = hereditary_son(g_h)
        expected_son_g = poly_add(f_h, e_le_n)
        assert son_g == expected_son_g, f"down(g_h) mismatch for bits={bits}"
        # Check exact identities at z1 = z2 = 0
        df_0 = poly_restrict_zero(df_h, z_mask)
        had = poly_hadamard(P2, h)
        assert df_0 == poly_sub(poly_add(P2, h), had)
        g_0 = poly_restrict_zero(g_h, z_mask)
        assert g_0 == poly_add(poly_sub(poly_sub(e_n_xy, P2), h), had)

    # n = 3: test 12 diverse h (empty, full, P_3, complement of P_3, and 8 pseudorandom)
    n = 3
    P3 = build_pair_product(n)
    all_vars3 = list(range(2 * n + 2))
    z1_bit3 = 1 << (2 * n)
    z2_bit3 = 1 << (2 * n + 1)
    z_mask3 = z1_bit3 | z2_bit3
    mons3 = [sum(1 << i for i in comb) for comb in combinations(range(2 * n), n)]
    assert len(mons3) == 20
    e_le_3: Poly = {}
    for j in range(n + 1):
        e_le_3 = poly_add(e_le_3, elem_sym(all_vars3, j))
    e_3_all = elem_sym(all_vars3, n)
    e_3_xy = elem_sym(list(range(2 * n)), n)

    test_masks = [
        0,
        (1 << 20) - 1,
        sum(1 << idx for idx, m in enumerate(mons3) if m in P3),
        sum(1 << idx for idx, m in enumerate(mons3) if m not in P3),
    ]
    state = 0x1234567
    for _ in range(8):
        state = (1103515245 * state + 12345) & 0x7FFFFFFF
        test_masks.append(state & ((1 << 20) - 1))

    for bits in test_masks:
        h = {mons3[i]: 1 for i in range(20) if (bits >> i) & 1}
        f_h = poly_add(poly_mul_disjoint({z1_bit3: 1}, P3), poly_mul_disjoint({z2_bit3: 1}, h))
        assert is_zero_one(f_h) and is_pure(f_h)
        df_h = shadow_deg_minus_1(f_h, n + 1)
        g_h = poly_add(f_h, poly_sub(e_3_all, df_h))
        assert is_zero_one(g_h) and is_pure(g_h)
        assert hereditary_son(g_h) == poly_add(f_h, e_le_3)
        df_0 = poly_restrict_zero(df_h, z_mask3)
        had = poly_hadamard(P3, h)
        assert df_0 == poly_sub(poly_add(P3, h), had)
        assert poly_restrict_zero(g_h, z_mask3) == poly_add(poly_sub(poly_sub(e_3_xy, P3), h), had)

    print("CHECK_1_UNIVERSAL_DUALITY_OK (n=2 exhaustive 64/64, n=3 12/12)")


# ---------------------------------------------------------------------------
# Check 2: Matrix-Rank Core (Lemmas 2 & 3), Exact Fourier Identity (Lemma 4),
#          and Non-Asymptotic Thresholds (Theorems 1 & 2)
# ---------------------------------------------------------------------------

def build_R_matrix(n: int, m: int, b: int) -> list[list[int]]:
    """Build 2^n x 2^n matrix M(R_b) with rows I subset [n], cols J subset [n]."""
    dim = 1 << n
    mat = [[0] * dim for _ in range(dim)]
    prefix_I = 0
    for i in range(m):
        if (b >> i) & 1:
            prefix_I |= 1 << i
    low_mask = (1 << m) - 1
    full_mask = (1 << n) - 1
    for a in range(1 << (n - m)):
        I = prefix_I | (a << m)
        J = full_mask ^ I
        assert (I & low_mask) == prefix_I
        mat[I][J] = 1
    return mat


def build_E_matrix(n: int, alpha: list[int], beta: list[int]) -> list[list[int]]:
    """Build 2^n x 2^n matrix M(E_{alpha, beta}) over Z."""
    dim = 1 << n
    mat = [[0] * dim for _ in range(dim)]
    for I in range(dim):
        di = I.bit_count()
        prod_a = 1
        for i in range(n):
            if (I >> i) & 1:
                prod_a *= alpha[i]
        for J in range(dim):
            if di + J.bit_count() == n:
                prod_b = 1
                for j in range(n):
                    if (J >> j) & 1:
                        prod_b *= beta[j]
                mat[I][J] = prod_a * prod_b
    return mat


def check_2_rank_fourier_and_thresholds() -> None:
    # 2a. Lemma 2 (Rank of sum_b v_b M(R_b) >= 2^{n-m}) over F_2, F_3, F_5, Q
    for n, m in [(2, 1), (3, 1), (3, 2), (4, 1), (4, 2)]:
        r = 1 << m
        Rmats = [build_R_matrix(n, m, b) for b in range(r)]
        dim = 1 << n
        # Exhaustive over nonzero v in F_2^r
        for vbits in range(1, 1 << r):
            comb = [[0] * dim for _ in range(dim)]
            for b in range(r):
                if (vbits >> b) & 1:
                    for i in range(dim):
                        for j in range(dim):
                            comb[i][j] += Rmats[b][i][j]
            rk2 = rank_mod_p(comb, 2)
            assert rk2 >= (1 << (n - m)), f"Rank fail F_2 at n={n}, m={m}"
            # Verify weight-1 vectors hit exact 2^{n-m}
            if vbits.bit_count() == 1:
                assert rk2 == (1 << (n - m))
        # Exhaustive over nonzero v in F_3^r when r <= 4
        if r <= 4:
            for code in range(1, 3 ** r):
                tmp = code
                v = []
                for _ in range(r):
                    v.append(tmp % 3)
                    tmp //= 3
                comb = [[0] * dim for _ in range(dim)]
                for b in range(r):
                    if v[b]:
                        for i in range(dim):
                            for j in range(dim):
                                comb[i][j] += v[b] * Rmats[b][i][j]
                assert rank_mod_p(comb, 3) >= (1 << (n - m))
                assert rank_mod_p(comb, 5) >= (1 << (n - m))
                if n <= 3:
                    comb_q = [[Fraction(x) for x in row] for row in comb]
                    assert rank_frac(comb_q) >= (1 << (n - m))

    # 2b. Lemma 3 (Rank of M(E_w) <= n + 1) over F_2, F_3, F_5, Q + exact factorization check
    for n in [2, 3, 4]:
        dim = 1 << n
        test_vecs = [
            ([1] * n, [1] * n),
            ([i + 1 for i in range(n)], [2 * i + 3 for i in range(n)]),
            ([i + 2 for i in range(n)], [-(i + 1) for i in range(n)]),
            ([1 if i % 2 == 0 else 0 for i in range(n)], [1 if i % 2 == 1 else 2 for i in range(n)]),
        ]
        for alpha, beta in test_vecs:
            Em = build_E_matrix(n, alpha, beta)
            # Verify exact rank-1 sum decomposition E_w = sum_{d=0}^n u_d * v_{n-d}^T
            recon = [[0] * dim for _ in range(dim)]
            for d in range(n + 1):
                u_d = [0] * dim
                v_d = [0] * dim
                for mask in range(dim):
                    if mask.bit_count() == d:
                        pa = 1
                        for i in range(n):
                            if (mask >> i) & 1:
                                pa *= alpha[i]
                        u_d[mask] = pa
                    if mask.bit_count() == n - d:
                        pb = 1
                        for j in range(n):
                            if (mask >> j) & 1:
                                pb *= beta[j]
                        v_d[mask] = pb
                for i in range(dim):
                    if u_d[i]:
                        for j in range(dim):
                            if v_d[j]:
                                recon[i][j] += u_d[i] * v_d[j]
            assert recon == Em, f"Factorization mismatch at n={n}"
            for p in (2, 3, 5):
                assert rank_mod_p(Em, p) <= n + 1
            if n <= 3:
                assert rank_frac([[Fraction(x) for x in row] for row in Em]) <= n + 1

    # 2c. Exact Lemma 4 verification over F_2 AND F_3 (exact Z[zeta_3], zero floats):
    #     At n=2, p=2, m=0 (p=(1,1,1,1), rank 4 vs 1 query rank <= 3), check exact 50/50 split
    #     for all 16 query points w in F_2^4 across all 64 binary polynomials h in {0,1}^6.
    n = 2
    P2 = build_pair_product(n)
    mons2 = [sum(1 << i for i in comb) for comb in combinations(range(4), 2)]
    all_h2 = [
        {mons2[i]: 1 for i in range(6) if (bits >> i) & 1}
        for bits in range(64)
    ]
    for wbits in range(16):
        w = [(wbits >> i) & 1 for i in range(4)]
        for tau in (0, 1):
            bucket = [h for h in all_h2 if poly_eval_mod(h, w, 2) == tau]
            if not bucket:
                continue
            ones_had = sum(
                1 for h in bucket
                if poly_eval_mod(poly_hadamard(P2, h), [1, 1, 1, 1], 2) == 1
            )
            assert 2 * ones_had == len(bucket), (
                f"Expected exact 50/50 split for (P_2 o h)(1) at w={w}, tau={tau}: {ones_had}/{len(bucket)}"
            )
            ones_gamma = sum(
                1 for h in bucket
                if (
                    poly_eval_mod(poly_hadamard(P2, h), [1, 1, 1, 1], 2)
                    - poly_eval_mod(h, [1, 1, 1, 1], 2)
                ) % 2 == 1
            )
            assert 2 * ones_gamma == len(bucket), (
                f"Expected exact 50/50 split for Gamma_0(h) at w={w}, tau={tau}: {ones_gamma}/{len(bucket)}"
            )

    #     At n=2, p=3, exact Z[zeta_3] verification of the Fourier formula for
    #     Pr[h(w) = tau and Gamma_0(h) = y] where Gamma_0(h) = (P_2 o h)(1) - h(1) mod 3,
    #     and exact check |E[chi_3(L_{u,v}(h))]|^2 = 4^{-nnz(a)} <= 4^{-rank(M(a))}.
    zeta3 = ((1, 0), (0, 1), (-1, -1))  # 1, zeta_3, zeta_3^2 in Z[zeta_3]

    def z3_add(x: tuple[int, int], y: tuple[int, int]) -> tuple[int, int]:
        return (x[0] + y[0], x[1] + y[1])

    def z3_mul(x: tuple[int, int], y: tuple[int, int]) -> tuple[int, int]:
        return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0] - x[1] * y[1])

    def z3_norm2(x: tuple[int, int]) -> int:
        return x[0] * x[0] - x[0] * x[1] + x[1] * x[1]

    p_vec = [1, 1, 1, 1]
    for w in ([1, 2, 1, 2], [2, 1, 0, 2], [1, 1, 2, 2]):
        # Precompute linear functional coefficients a_w (for h(w)) and a_g (for Gamma_0(h))
        a_w = [poly_eval_mod({mons2[i]: 1}, w, 3) for i in range(6)]
        a_g = [((1 if mons2[i] in P2 else 0) - 1) % 3 for i in range(6)]
        # Verify exact Fourier identity for all (tau, y) in F_3^2
        for tau in range(3):
            for y_val in range(3):
                emp_cnt = sum(
                    1
                    for h in all_h2
                    if poly_eval_mod(h, w, 3) == tau
                    and (
                        poly_eval_mod(poly_hadamard(P2, h), p_vec, 3)
                        - poly_eval_mod(h, p_vec, 3)
                    ) % 3 == y_val
                )
                # 9 * 64 * Pr = sum_{u,v in F_3} chi_3(-u*tau - v*y) * prod_{i=0}^5 (1 + chi_3(a_i))
                fourier_num = (0, 0)
                for u in range(3):
                    for v in range(3):
                        phase = zeta3[(-u * tau - v * y_val) % 3]
                        a_uv = [(u * a_w[i] + v * a_g[i]) % 3 for i in range(6)]
                        prod_z = (1, 0)
                        for ai in a_uv:
                            prod_z = z3_mul(prod_z, z3_add((1, 0), zeta3[ai]))
                        # Check exact product norm: |prod (1 + chi_3(a_i))|^2 == 4^{6 - nnz} * 1^{nnz} = 4^{6 - nnz}
                        # so |E[chi_3(a . h)]|^2 = |prod / 2^6|^2 = 4^{-nnz(a_uv)}!
                        nnz = sum(1 for ai in a_uv if ai != 0)
                        assert z3_norm2(prod_z) == (1 << (2 * (6 - nnz)))
                        # Build 4x4 matrix M(a_uv) over F_3 and verify nnz >= rank_F3(M(a_uv))
                        mat_a = [[0] * 4 for _ in range(4)]
                        for idx, mon in enumerate(mons2):
                            I = mon & 3
                            J = (mon >> 2) & 3
                            mat_a[I][J] = a_uv[idx]
                        assert nnz >= rank_mod_p(mat_a, 3)
                        fourier_num = z3_add(fourier_num, z3_mul(phase, prod_z))
                assert fourier_num == (9 * emp_cnt, 0), (
                    f"Exact Z[zeta_3] Fourier mismatch at w={w}, tau={tau}, y={y_val}"
                )

    # 2d. Exact integer verification of the elementary prime-product bound (Lemma 5 in PROOF.md):
    #     For all m >= 500, prod_{p <= 2m} p > 2^m (using 2^m > (2m + 1) * (2m)^{ceil(sqrt(2m))}).
    for m_val in (500, 501, 1000, 10000):
        # Exact integer ceil(sqrt(2 * m_val))
        lo, hi = 1, 2 * m_val
        while lo < hi:
            mid = (lo + hi) // 2
            if mid * mid >= 2 * m_val:
                hi = mid
            else:
                lo = mid + 1
        sq = lo
        assert (1 << m_val) > (2 * m_val + 1) * ((2 * m_val) ** sq), (
            f"Prime-product inequality failed at m={m_val}"
        )

    # 2e. Exact integer verification of concrete non-asymptotic thresholds for Theorems 1 & 2!
    #     Theorem 1: s = 2^(n//6), r = 2^(n//4) for q in {2, 3, 4, 5, 7, 8, 9} and all n in 164..200.
    for (q, p, e) in [
        (2, 2, 1),
        (3, 3, 1),
        (4, 2, 2),
        (5, 5, 1),
        (7, 7, 1),
        (8, 2, 3),
        (9, 3, 2),
    ]:
        assert p ** e == q
        for n0 in range(164, 201):
            s = 1 << (n0 // 6)
            r = 1 << (n0 // 4)
            ell = n0.bit_length()  # 2^ell >= n0 + 1
            assert (1 << ell) >= n0 + 1
            E = e * ell
            K = r * (n0 + 1) * s
            R_star = (1 << (n0 - (n0 // 4))) - (K * E + r) * (n0 + 1)
            assert R_star > 0
            log2_p_ceil = (p - 1).bit_length() if p > 1 else 1
            assert (1 << log2_p_ceil) >= p
            # Inequality (I): Q^K * 2^{-2 R_* / p^2} <= p^{-r}
            assert 2 * R_star >= (p * p) * (K * E + r) * log2_p_ceil, (
                f"Ineq (I) failed for q={q}, n={n0}"
            )
            # Inequality (II): union bound over all circuits of size <= s for both directions < 1
            base = 2 * n0 + 2 + q + s
            log2_base_ceil = (base - 1).bit_length()
            assert (1 << log2_base_ceil) >= base
            log2_lhs_ub = 3 + s * (1 + (2 * n0 + 2) * log2_base_ceil)
            assert log2_lhs_ub < r, f"Ineq (II) failed for q={q}, n={n0}: {log2_lhs_ub} >= {r}"

    #     Theorem 2: bounded-bit Q, all primes p <= 2^(n//5), s = B = 2^(n//12), r = 2^(n//6), n in 325..360.
    for n2_0 in range(325, 361):
        s2 = 1 << (n2_0 // 12)
        B2 = 1 << (n2_0 // 12)
        r2 = 1 << (n2_0 // 6)
        p_max = 1 << (n2_0 // 5)
        ell2 = n2_0.bit_length()
        assert (1 << ell2) >= n2_0 + 1
        # Prime existence bound: 2 * (2n+2) * s * B + 1000 <= p_max
        assert 2 * (2 * n2_0 + 2) * s2 * B2 + 1000 <= p_max
        K2 = r2 * (n2_0 + 1) * s2
        R2 = (1 << (n2_0 - (n2_0 // 6))) - (K2 * ell2 + r2) * (n2_0 + 1)
        assert R2 > 0
        log2_pmax = n2_0 // 5
        assert 2 * R2 >= (p_max * p_max) * (K2 * ell2 + r2) * log2_pmax
        base2 = 2 * n2_0 + 2 + p_max + s2
        log2_base2_ceil = (base2 - 1).bit_length()
        log2_lhs2_ub = log2_pmax + 3 + s2 * (1 + (2 * n2_0 + 2) * log2_base2_ceil)
        assert log2_lhs2_ub < r2

    print("CHECK_2_RANK_FOURIER_AND_THRESHOLDS_OK")


# ---------------------------------------------------------------------------
# Check 3: Theorem 4(a) (Sparse VAC_0 f_n -> VNP-complete down(f_n))
#          and Exact p-Projections HC_m <=_p Clique and Per_m <=_p Clique
# ---------------------------------------------------------------------------

def build_thm4a_f(n: int) -> tuple[Poly, list[tuple[int, int]]]:
    """Variables: x_0..x_{n-1} at bits 0..n-1; y_e at bits n..n+C(n,2)-1."""
    edges = list(combinations(range(n), 2))
    m_edges = len(edges)
    all_x = (1 << n) - 1
    all_y = ((1 << m_edges) - 1) << n
    f: Poly = {}
    for e_idx, (u, v) in enumerate(edges):
        x_mask = all_x ^ (1 << u) ^ (1 << v)
        y_mask = all_y ^ (1 << (n + e_idx))
        f[x_mask | y_mask] = 1
    return f, edges


def check_3_thm4a_and_clique_projections() -> None:
    for n in (2, 3, 4):
        f_n, edges = build_thm4a_f(n)
        m_edges = len(edges)
        assert len(f_n) == m_edges
        assert is_zero_one(f_n) and is_pure(f_n)
        expected_deg = m_edges + n - 3
        for mon in f_n.keys():
            assert mon.bit_count() == expected_deg
        son_f = hereditary_son(f_n)

        # Full product prod(1 + x_i) * prod(1 + y_e)
        total_vars = n + m_edges
        full_prod = {mask: 1 for mask in range(1 << total_vars)}
        H_n = poly_sub(full_prod, son_f)

        # Verify EXACT identity H_n = sum_{S subset [n]} prod_{i not in S} x_i * prod_{e subset S} y_e * prod_{e not subset S}(1 + y_e)
        rhs: Poly = {}
        for s_mask in range(1 << n):
            term: Poly = {((1 << n) - 1) ^ s_mask: 1}
            for e_idx, (u, v) in enumerate(edges):
                ybit = 1 << (n + e_idx)
                if ((s_mask >> u) & 1) and ((s_mask >> v) & 1):
                    term = poly_mul_disjoint(term, {ybit: 1})
                else:
                    term = poly_mul_disjoint(term, {0: 1, ybit: 1})
            rhs = poly_add(rhs, term)
        assert H_n == rhs, f"Thm 4(a) H_n identity failed at n={n}"

        # Verify EXACT VNP Boolean witness formula matches H_n on concrete rational evaluations
        # (and symbolically: witness sum over alpha in {0,1}^n equals rhs above by definition!)
        vals = [Fraction(i + 2, 1) for i in range(total_vars)]
        lhs_val = poly_eval_frac(H_n, vals)
        wit_val = Fraction(0)
        for alpha_mask in range(1 << n):
            alpha = [(alpha_mask >> i) & 1 for i in range(n)]
            prod_x = Fraction(1)
            for i in range(n):
                prod_x *= Fraction(alpha[i]) + Fraction(1 - alpha[i]) * vals[i]
            prod_y = Fraction(1)
            for e_idx, (u, v) in enumerate(edges):
                prod_y *= vals[n + e_idx] + Fraction(1 - alpha[u] * alpha[v])
            wit_val += prod_x * prod_y
        assert lhs_val == wit_val, f"VNP witness mismatch at n={n}"

        # Verify EXACT double Vandermonde extraction of Clique_{n, k}(y)
        # First substitute x_0 = ... = x_{n-1} = t and extract degree (n-k) in t,
        # then scale y_e -> u * y_e and extract degree C(k,2) in u.
        y_vals = [Fraction(2 * idx + 3, 1) for idx in range(m_edges)]
        t_nodes = [Fraction(j, 1) for j in range(n + 1)]
        u_nodes = [Fraction(j, 1) for j in range(m_edges + 1)]

        gf_clique_sum = Fraction(1)
        for k in range(n + 1):
            beta_t = vandermonde_extract_row(t_nodes, n - k)
            k_edges = (k * (k - 1)) // 2
            beta_u = vandermonde_extract_row(u_nodes, k_edges)
            extracted = Fraction(0)
            for ti, tv in enumerate(t_nodes):
                for ui, uv in enumerate(u_nodes):
                    pt = [tv] * n + [uv * yv for yv in y_vals]
                    extracted += beta_t[ti] * beta_u[ui] * poly_eval_frac(H_n, pt)
            # Direct evaluation of Clique_{n, k}(y_vals)
            direct_clique_k = Fraction(0)
            for comb in combinations(range(n), k):
                cset = set(comb)
                term_val = Fraction(1)
                for e_idx, (u, v) in enumerate(edges):
                    if u in cset and v in cset:
                        term_val *= y_vals[e_idx]
                direct_clique_k += term_val
            assert extracted == direct_clique_k, (
                f"Vandermonde Clique extraction failed at n={n}, k={k}: {extracted} != {direct_clique_k}"
            )
            if k >= 2:
                gf_clique_sum += extracted

        # Verify 1 + sum_{k=2}^n Clique_{n, k}(y) == GF(K_n, clique)(y)
        direct_gf = Fraction(1)  # empty edge set E' = empty
        for k in range(2, n + 1):
            for comb in combinations(range(n), k):
                cset = set(comb)
                term_val = Fraction(1)
                for e_idx, (u, v) in enumerate(edges):
                    if u in cset and v in cset:
                        term_val *= y_vals[e_idx]
                direct_gf += term_val
        assert gf_clique_sum == direct_gf

    # Verify exact p-projection HC_m(X) = Clique_{(m-1)^2 + 2, m+1}(y(X)) for m = 2, 3, 4
    # (Symbolically as polynomials in the m^2 variables X_{i,j}!)
    for m in (2, 3, 4):
        # Vertices: 0 = v_start, 1 = v_end, and 2 + (t-1)*(m-1) + (v-1) for t in 1..m-1, v in 1..m-1
        # (using 0-indexed graph vertices 0..m-1 with start/end at vertex 0, remaining 1..m-1)
        N = (m - 1) * (m - 1) + 2
        v_start = 0
        v_end = 1

        def vid(t: int, v: int) -> int:
            # t in 1..m-1, v in 1..m-1
            return 2 + (t - 1) * (m - 1) + (v - 1)

        # Edge label: None => 0, -1 => constant 1, >= 0 => variable index u*m + w for X_{u,w}
        adj: dict[tuple[int, int], int | None] = {}

        def set_edge(a: int, b: int, lbl: int | None) -> None:
            if a > b:
                a, b = b, a
            adj[(a, b)] = lbl

        set_edge(v_start, v_end, -1)
        for t in range(1, m):
            for v in range(1, m):
                u_id = vid(t, v)
                set_edge(v_start, u_id, (0 * m + v) if t == 1 else -1)
                set_edge(u_id, v_end, (v * m + 0) if t == m - 1 else -1)
        for t1 in range(1, m):
            for v1 in range(1, m):
                for t2 in range(t1, m):
                    for v2 in range(1, m):
                        id1, id2 = vid(t1, v1), vid(t2, v2)
                        if id1 >= id2:
                            continue
                        if t1 == t2 or v1 == v2:
                            set_edge(id1, id2, None)
                        elif t2 == t1 + 1:
                            set_edge(id1, id2, v1 * m + v2)
                        else:
                            set_edge(id1, id2, -1)

        # Sum over ALL (m + 1)-cliques in K_N
        clique_poly: Poly = {}
        for comb in combinations(range(N), m + 1):
            mon = 0
            zero = False
            for a, b in combinations(comb, 2):
                lbl = adj[(a, b)]
                if lbl is None:
                    zero = True
                    break
                if lbl >= 0:
                    assert ((mon >> lbl) & 1) == 0, "Non-multilinear collision in HC projection"
                    mon |= 1 << lbl
            if not zero:
                clique_poly[mon] = clique_poly.get(mon, 0) + 1

        # Direct HC_m(X) = sum over all permutations of 1..m-1 of cycle 0 -> v_1 -> ... -> v_{m-1} -> 0
        hc_poly: Poly = {}
        for perm in permutations(range(1, m)):
            mon = 1 << (0 * m + perm[0])
            for idx in range(len(perm) - 1):
                mon |= 1 << (perm[idx] * m + perm[idx + 1])
            mon |= 1 << (perm[-1] * m + 0)
            hc_poly[mon] = hc_poly.get(mon, 0) + 1

        assert clique_poly == hc_poly, f"HC_{m} p-projection mismatch"

    # Also verify exact p-projection Per_m(X) = Clique_{m^2 + 1, m + 1}(y(X)) for m = 2, 3
    for m in (2, 3):
        N = m * m + 1
        v0 = 0
        adj_p: dict[tuple[int, int], int | None] = {}
        for i in range(m):
            for j in range(m):
                uid = 1 + i * m + j
                adj_p[(v0, uid)] = i * m + j
        for i1 in range(m):
            for j1 in range(m):
                id1 = 1 + i1 * m + j1
                for i2 in range(m):
                    for j2 in range(m):
                        id2 = 1 + i2 * m + j2
                        if id1 >= id2:
                            continue
                        adj_p[(id1, id2)] = None if (i1 == i2 or j1 == j2) else -1
        clique_per: Poly = {}
        for comb in combinations(range(N), m + 1):
            mon = 0
            zero = False
            for a, b in combinations(comb, 2):
                lbl = adj_p[(a, b)]
                if lbl is None:
                    zero = True
                    break
                if lbl >= 0:
                    mon |= 1 << lbl
            if not zero:
                clique_per[mon] = clique_per.get(mon, 0) + 1
        direct_per: Poly = {}
        for perm in permutations(range(m)):
            mon = 0
            for i in range(m):
                mon |= 1 << (i * m + perm[i])
            direct_per[mon] = 1
        assert clique_per == direct_per, f"Per_{m} p-projection mismatch"

    print("CHECK_3_THM4A_AND_CLIQUE_PROJECTIONS_OK (n=2..4; HC_2..HC_4; Per_2..Per_3)")


# ---------------------------------------------------------------------------
# Check 4: Theorem 3 (Explicit Pure VNP Family g_n with down(g_n) in VBP)
# ---------------------------------------------------------------------------

def check_4_thm3_explicit_pure_family() -> None:
    for n in (2, 3):
        edges = list(combinations(range(n), 2))
        m_edges = len(edges)
        D = n + m_edges
        # Variable layout:
        # x_0..x_{n-1}:       0 .. n-1
        # xbar_0..xbar_{n-1}: n .. 2n-1
        # y_0..y_{m-1}:       2n .. 2n+m-1
        # ybar_0..ybar_{m-1}: 2n+m .. 2n+2m-1
        # z_0..z_{m-1}:       2n+2m .. 2n+3m-1
        M = 2 * n + 3 * m_edges

        def xbit(i: int) -> int:
            return 1 << i

        def xbar(i: int) -> int:
            return 1 << (n + i)

        def ybit(e_idx: int) -> int:
            return 1 << (2 * n + e_idx)

        def ybar(e_idx: int) -> int:
            return 1 << (2 * n + m_edges + e_idx)

        def zbit(e_idx: int) -> int:
            return 1 << (2 * n + 2 * m_edges + e_idx)

        # Build P_e and f_n^(3) = sum_e z_e P_e
        f3: Poly = {}
        P_factors: list[list[Poly]] = []
        for e_idx, (u, v) in enumerate(edges):
            factors: list[Poly] = []
            for w in range(n):
                if w == u or w == v:
                    factors.append({xbar(w): 1})
                else:
                    factors.append({xbit(w): 1, xbar(w): 1})
            for ep in range(m_edges):
                if ep == e_idx:
                    factors.append({ybar(ep): 1})
                else:
                    factors.append({ybit(ep): 1, ybar(ep): 1})
            assert len(factors) == D
            P_factors.append(factors)
            Pe: Poly = {0: 1}
            for fac in factors:
                Pe = poly_mul_disjoint(Pe, fac)
            f3 = poly_add(f3, poly_mul_disjoint({zbit(e_idx): 1}, Pe))

        assert is_zero_one(f3) and is_pure(f3)
        for mon in f3.keys():
            assert mon.bit_count() == D + 1

        # Compute partial(f3) directly
        df3 = shadow_deg_minus_1(f3, D + 1)

        # Verify explicit VNP decomposition partial(f3) = case1 + case2
        # Case 1 (z-free): sum over alpha in {0,1}^n, beta in {0,1}^{m_edges}
        case1: Poly = {}
        for ab_mask in range(1 << D):
            alpha = [(ab_mask >> i) & 1 for i in range(n)]
            beta = [(ab_mask >> (n + ep)) & 1 for ep in range(m_edges)]
            # Phi_case1(alpha, beta) = 1 - prod_{e=(u,v)} (1 - (1-a_u)(1-a_v)(1-b_e))
            prod_neg = 1
            for e_idx, (u, v) in enumerate(edges):
                prod_neg *= 1 - (1 - alpha[u]) * (1 - alpha[v]) * (1 - beta[e_idx])
            phi = 1 - prod_neg
            assert phi in (0, 1)
            if phi == 1:
                mon = 0
                for w in range(n):
                    mon |= xbit(w) if alpha[w] else xbar(w)
                for ep in range(m_edges):
                    mon |= ybit(ep) if beta[ep] else ybar(ep)
                case1[mon] = case1.get(mon, 0) + 1

        # Case 2 (contains some z_e): sum_e z_e * sum_{a=0}^{D-1} prod_{b != a} L_{e,b}
        case2: Poly = {}
        for e_idx in range(m_edges):
            factors = P_factors[e_idx]
            dPe: Poly = {}
            for omit in range(D):
                prod_other: Poly = {0: 1}
                for b_idx, fac in enumerate(factors):
                    if b_idx != omit:
                        prod_other = poly_mul_disjoint(prod_other, fac)
                dPe = poly_add(dPe, prod_other)
            case2 = poly_add(case2, poly_mul_disjoint({zbit(e_idx): 1}, dPe))

        assert df3 == poly_add(case1, case2), f"VNP decomposition of partial(f3) failed at n={n}"

        # Build g_n = f3 + e_D - partial(f3)
        all_vars = list(range(M))
        e_D_all = elem_sym(all_vars, D)
        g_n = poly_add(f3, poly_sub(e_D_all, df3))
        assert is_zero_one(g_n), f"g_{n} not {{0,1}}"
        assert is_pure(g_n), f"g_{n} not pure"

        # Verify down(g_n) == f3 + sum_{j=0}^D e_j
        e_le_D: Poly = {}
        for j in range(D + 1):
            e_le_D = poly_add(e_le_D, elem_sym(all_vars, j))
        son_g = hereditary_son(g_n)
        assert son_g == poly_add(f3, e_le_D), f"down(g_{n}) identity failed"

        # Verify exact recovery of down(f_n^(4a)) from g_n via z=0, subtract from e_D, set xbar=ybar=1
        z_mask = sum(zbit(ep) for ep in range(m_edges))
        g_z0 = poly_restrict_zero(g_n, z_mask)
        xy_vars = list(range(2 * n + 2 * m_edges))
        e_D_xy = elem_sym(xy_vars, D)
        recovered_case1 = poly_sub(e_D_xy, g_z0)
        assert recovered_case1 == case1

        bar_mask = sum(xbar(w) for w in range(n)) + sum(ybar(ep) for ep in range(m_edges))
        recovered_xy = poly_restrict_one(recovered_case1, bar_mask)

        # Remap bits of recovered_xy (x at 0..n-1, y at 2n..2n+m-1) to Thm 4a layout (x at 0..n-1, y at n..n+m-1)
        remapped: Poly = {}
        for mon, c in recovered_xy.items():
            x_part = mon & ((1 << n) - 1)
            y_part = (mon >> (2 * n)) & ((1 << m_edges) - 1)
            assert (mon >> (2 * n + m_edges)) == 0
            remapped[x_part | (y_part << n)] = c

        f4a, _ = build_thm4a_f(n)
        son_f4a = hereditary_son(f4a)
        assert remapped == son_f4a, f"Recovery of down(f_n^(4a)) from g_{n} failed"

    print("CHECK_4_THM3_EXPLICIT_PURE_FAMILY_OK (n=2, 3)")


# ---------------------------------------------------------------------------
# Check 5: Theorem 4(b) (Kirchhoff Spanning Trees T_n vs Forests down(T_n))
# ---------------------------------------------------------------------------

def is_acyclic(n_verts: int, edge_subset: list[tuple[int, int]]) -> bool:
    parent = list(range(n_verts))

    def find(a: int) -> int:
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    for u, v in edge_subset:
        ru, rv = find(u), find(v)
        if ru == rv:
            return False
        parent[ru] = rv
    return True


def det_frac(mat: list[list[Fraction]]) -> Fraction:
    """Exact determinant over Q using Gaussian elimination (zero `/`)."""
    n = len(mat)
    if n == 0:
        return Fraction(1)
    a = [list(row) for row in mat]
    sign = 1
    det = Fraction(1)
    for col in range(n):
        pivot = None
        for r in range(col, n):
            if a[r][col] != 0:
                pivot = r
                break
        if pivot is None:
            return Fraction(0)
        if pivot != col:
            a[col], a[pivot] = a[pivot], a[col]
            sign = -sign
        pv = a[col][col]
        det *= pv
        inv_pv = Fraction(pv.denominator, pv.numerator)
        for r in range(col + 1, n):
            if a[r][col] != 0:
                factor = a[r][col] * inv_pv
                for c in range(col, n):
                    a[r][c] -= factor * a[col][c]
    return det * sign


def det_symbolic_laplacian(n: int, edges: list[tuple[int, int]]) -> Poly:
    """Compute det(L^(n)(x)) symbolically in Z[x_e] for small n (n <= 4)."""
    # Build (n-1)x(n-1) matrix of linear polynomials
    edge_idx = {e: idx for idx, e in enumerate(edges)}
    m = n - 1
    L: list[list[Poly]] = [[{} for _ in range(m)] for _ in range(m)]
    for i in range(m):
        diag: Poly = {}
        for j in range(n):
            if j == i:
                continue
            e = (i, j) if i < j else (j, i)
            bit = 1 << edge_idx[e]
            diag[bit] = 1
            if j < m:
                L[i][j] = {bit: -1}
        L[i][i] = diag

    # General polynomial using sorted tuple of variable indices (handles x_e^2 intermediate cancellations)
    GPoly = dict[tuple[int, ...], int]

    def g_add(a: GPoly, b: GPoly, sign: int = 1) -> GPoly:
        out = dict(a)
        for k, v in b.items():
            nv = out.get(k, 0) + sign * v
            if nv == 0:
                out.pop(k, None)
            else:
                out[k] = nv
        return out

    def g_mul(a: GPoly, b: GPoly) -> GPoly:
        out: GPoly = {}
        for k1, v1 in a.items():
            for k2, v2 in b.items():
                k = tuple(sorted(k1 + k2))
                out[k] = out.get(k, 0) + v1 * v2
        return {k: v for k, v in out.items() if v != 0}

    def to_gpoly(p: Poly) -> GPoly:
        out: GPoly = {}
        for mask, c in p.items():
            idx = mask.bit_length() - 1
            assert mask == (1 << idx)
            out[(idx,)] = c
        return out

    GL = [[to_gpoly(L[i][j]) for j in range(m)] for i in range(m)]
    res: GPoly = {}
    for perm in permutations(range(m)):
        # Parity of perm
        inv_cnt = 0
        for i in range(m):
            for j in range(i + 1, m):
                if perm[i] > perm[j]:
                    inv_cnt += 1
        sgn = 1 if inv_cnt % 2 == 0 else -1
        prod: GPoly = {(): 1}
        for i in range(m):
            prod = g_mul(prod, GL[i][perm[i]])
        res = g_add(res, prod, sgn)

    # Convert back to multilinear bitmask Poly (assert every surviving term is multilinear!)
    out_poly: Poly = {}
    for k, v in res.items():
        assert len(set(k)) == len(k), f"Non-multilinear term survived in Kirchhoff det: {k}"
        mask = 0
        for idx in k:
            mask |= 1 << idx
        out_poly[mask] = v
    return out_poly


def check_5_kirchhoff_trees_vs_forests() -> None:
    # 5a. Symbolic Matrix-Tree Theorem det(L^(n)) == T_n AND down(T_n) == Forest_n for n = 2, 3, 4
    for n in (2, 3, 4):
        edges = list(combinations(range(n), 2))
        m_edges = len(edges)
        trees: Poly = {}
        forests: Poly = {}
        for mask in range(1 << m_edges):
            sub = [edges[i] for i in range(m_edges) if (mask >> i) & 1]
            if is_acyclic(n, sub):
                forests[mask] = 1
                if len(sub) == n - 1:
                    trees[mask] = 1
        assert len(trees) == n ** (n - 2), f"Cayley formula mismatch at n={n}"
        assert is_zero_one(trees) and is_pure(trees)
        assert hereditary_son(trees) == forests, f"down(T_{n}) != Forest_{n}"
        kirch = det_symbolic_laplacian(n, edges)
        assert kirch == trees, f"Kirchhoff det != T_{n}"

    # Also numerical Matrix-Tree check at n = 5 (125 spanning trees!)
    n = 5
    edges5 = list(combinations(range(n), 2))
    x_vals = [Fraction(2 * i + 3, 1) for i in range(len(edges5))]
    direct_T5 = Fraction(0)
    for comb in combinations(range(len(edges5)), n - 1):
        sub = [edges5[i] for i in comb]
        if is_acyclic(n, sub):
            prod = Fraction(1)
            for i in comb:
                prod *= x_vals[i]
            direct_T5 += prod
    edge_idx5 = {e: idx for idx, e in enumerate(edges5)}
    L5 = [[Fraction(0)] * (n - 1) for _ in range(n - 1)]
    for i in range(n - 1):
        for j in range(n):
            if i == j:
                continue
            e = (i, j) if i < j else (j, i)
            w = x_vals[edge_idx5[e]]
            L5[i][i] += w
            if j < n - 1:
                L5[i][j] = -w
    assert det_frac(L5) == direct_T5, "Kirchhoff numeric check failed at n=5"

    # 5b. Exact symbolic & Vandermonde check of apex-at-(-1) reduction:
    #     HC_n^X(down(T_{2n+1})(sigma(X))) = (-1)^n Per_n(X) for n = 1, 2, 3!
    for n in (1, 2, 3):
        # Vertices of K_{2n+1}: L = 0..n-1, R = n..2n-1, apex a = 2n.
        # Nonzero edges under sigma(X):
        #   K_{n,n} edges (i, n+j) weighted by X_{i,j} (bit i*n + j)
        #   apex edges (2n, v) for v in 0..2n-1 weighted by -1.
        knn_edges = [(i, n + j) for i in range(n) for j in range(n)]
        m_knn = len(knn_edges)  # n^2
        # Compute Q_n(X) = down(T_{2n+1})(sigma(X)) directly by enumerating ALL forests
        # of the subgraph (K_{n,n} + apex a)!
        # Note: for n=3, K_{3,3} has 9 edges (512 subsets) and apex has 6 edges (64 subsets),
        # so 512 * 64 = 32,768 total subsets -- we compute BOTH by direct brute-force over
        # all 2^(n^2 + 2n) subsets of (K_{n,n} + apex) AND by the component formula!
        apex_edges = [(2 * n, v) for v in range(2 * n)]
        Q_brute: Poly = {}
        Q_comp: Poly = {}
        for f0_mask in range(1 << m_knn):
            f0 = [knn_edges[idx] for idx in range(m_knn) if (f0_mask >> idx) & 1]
            if not is_acyclic(2 * n, f0):
                continue
            # Connected component sizes of ([2n], f0)
            adj_f0: list[list[int]] = [[] for _ in range(2 * n)]
            for u, v in f0:
                adj_f0[u].append(v)
                adj_f0[v].append(u)
            vis = [False] * (2 * n)
            comp_prod = 1
            for v in range(2 * n):
                if not vis[v]:
                    stack = [v]
                    vis[v] = True
                    sz = 0
                    while stack:
                        cur = stack.pop()
                        sz += 1
                        for nb in adj_f0[cur]:
                            if not vis[nb]:
                                vis[nb] = True
                                stack.append(nb)
                    comp_prod *= (1 - sz)
            if comp_prod != 0:
                Q_comp[f0_mask] = Q_comp.get(f0_mask, 0) + comp_prod

            # Brute-force over all 2^(2n) subsets of apex edges
            brute_coeff = 0
            for s_mask in range(1 << (2 * n)):
                sub_apex = [apex_edges[v] for v in range(2 * n) if (s_mask >> v) & 1]
                if is_acyclic(2 * n + 1, f0 + sub_apex):
                    brute_coeff += -1 if (s_mask.bit_count() % 2 == 1) else 1
            if brute_coeff != 0:
                Q_brute[f0_mask] = Q_brute.get(f0_mask, 0) + brute_coeff

        assert Q_brute == Q_comp, f"Apex component formula mismatch at n={n}"

        # Verify symbolic degree-n homogeneous component equals (-1)^n Per_n(X)
        hc_n_sym = {mon: c for mon, c in Q_brute.items() if mon.bit_count() == n}
        expected_per: Poly = {}
        sgn_n = -1 if (n % 2 == 1) else 1
        for perm in permutations(range(n)):
            mon = 0
            for i in range(n):
                mon |= 1 << (i * n + perm[i])
            expected_per[mon] = sgn_n
        assert hc_n_sym == expected_per, f"Symbolic HC_n(Q_{n}) != (-1)^n Per_{n}"

        # Also verify exact Vandermonde interpolation with 2n distinct scalars 0..2n-1!
        # (Since degree of Q_n in X is <= 2n - 1, 2n distinct nodes suffice.)
        max_deg = max((mon.bit_count() for mon in Q_brute.keys()), default=0)
        assert max_deg <= 2 * n - 1
        nodes = [Fraction(t, 1) for t in range(2 * n)]
        beta = vandermonde_extract_row(nodes, n)
        x_pt = [Fraction(3 * idx + 5, 1) for idx in range(m_knn)]
        interp_val = Fraction(0)
        for t, tv in enumerate(nodes):
            scaled = [tv * xv for xv in x_pt]
            interp_val += beta[t] * poly_eval_frac(Q_brute, scaled)
        direct_per_val = poly_eval_frac(expected_per, x_pt)
        assert interp_val == direct_per_val, f"Vandermonde Per_{n} mismatch"

    print("CHECK_5_KIRCHHOFF_TREES_VS_FORESTS_OK (n=2..5 Kirchhoff; n=1..3 exact apex Per reduction)")


def main() -> None:
    check_0_ast_audit()
    check_1_universal_duality()
    check_2_rank_fourier_and_thresholds()
    check_3_thm4a_and_clique_projections()
    check_4_thm3_explicit_pure_family()
    check_5_kirchhoff_trees_vs_forests()
    print("PASS")


if __name__ == "__main__":
    main()
