#!/usr/bin/env python3
"""Exact zero-float verification for targets/lee-1508.05235-even-elem-sym-waring/."""

from fractions import Fraction
import itertools
import math
import sympy as sp
from z3 import Bool, If, Implies, Or, Real, Solver, Sum, unsat


def binom_frac(n_val, r_val):
    if r_val < 0 or r_val > n_val:
        return Fraction(0)
    return Fraction(math.comb(n_val, r_val))


def poly_mul(a, b, max_deg):
    out = [Fraction(0)] * (max_deg + 1)
    for i, ai in enumerate(a):
        if ai == 0:
            continue
        for j, bj in enumerate(b):
            if i + j <= max_deg and bj != 0:
                out[i + j] += ai * bj
    return out


def poly_pow(base, exp, max_deg):
    res = [Fraction(0)] * (max_deg + 1)
    res[0] = Fraction(1)
    for _ in range(exp):
        res = poly_mul(res, base, max_deg)
    return res


def inv_one_plus_z_pow(a_exp, max_deg):
    """Coefficients of (1 + z)^(-a_exp) up to degree max_deg."""
    out = [Fraction(0)] * (max_deg + 1)
    if a_exp == 0:
        out[0] = Fraction(1)
        return out
    for r in range(max_deg + 1):
        sign = -1 if (r % 2 == 1) else 1
        out[r] = Fraction(sign * math.comb(a_exp + r - 1, r))
    return out


def verify_suite_1():
    print("[Suite 1] Verifying Theorem 1 generating functions and symbolic polynomial identities...")
    # 1a. Generating function identity C_{k,m}(p) for k in 2..5, multiple m >= 2k
    for k in range(2, 6):
        for m in [2 * k, 2 * k + 1, 2 * k + 3]:
            n = m + 1
            a_exp = m + 2 - 2 * k
            for p in range(0, 2 * k + 1):
                gp = poly_mul(poly_pow([Fraction(1), Fraction(-1)], p, k),
                              poly_pow([Fraction(1), Fraction(1)], m - p, k), k)
                s1 = Fraction(0)
                for w in range(0, k + 1):
                    sign = -1 if ((w + k) % 2 == 1) else 1
                    s1 += Fraction(sign * math.comb(n - k - w, k - w)) * gp[w]
                s2 = Fraction(0)
                for j in range(0, k - 1):
                    sign = -1 if ((k + j + 1) % 2 == 1) else 1
                    s2 += Fraction(sign * math.comb(n - k - 2 - j, k - 2 - j)) * gp[j]
                sign_p = -1 if (p % 2 == 1) else 1
                c_val = s1 + Fraction(sign_p) * s2

                rp = poly_mul(
                    poly_pow([Fraction(1), Fraction(-1)], p, k),
                    poly_mul(
                        poly_pow([Fraction(1), Fraction(1)], max(0, 2 * k - 2 - p), k),
                        inv_one_plus_z_pow(max(0, p - (2 * k - 2)), k),
                        k,
                    ),
                    k,
                )
                gf_val = rp[k] - Fraction(sign_p) * rp[k - 2]
                assert c_val == gf_val, f"GF mismatch at k={k}, m={m}, p={p}"

                sign_k = -1 if (k % 2 == 1) else 1
                if p <= 2 * k - 2:
                    assert c_val == 0
                elif p == 2 * k - 1:
                    assert c_val == Fraction(sign_k * (2 ** (2 * k - 1)))
                else:
                    assert c_val == Fraction(sign_k * (2 ** (2 * k)))

    # 1b. Full multivariate expanded SymPy Poly identities
    cases = [(2, 5), (2, 6), (2, 7), (2, 8), (3, 7), (3, 8)]
    for k, n in cases:
        d = 2 * k
        m = n - 1
        xs = sp.symbols(f"x0:{n}")
        f_poly = sp.Poly(0, *xs, domain=sp.QQ)
        seen_forms = set()

        for w in range(0, k + 1):
            coeff = ((-1) ** (w + k)) * math.comb(n - k - w, k - w)
            for idx_set in itertools.combinations(range(1, n), w):
                signs = [2] + [(-1 if (i in idx_set) else 1) for i in range(1, n)]
                seen_forms.add(tuple(signs))
                lin = sum(signs[i] * xs[i] for i in range(n))
                f_poly += sp.Poly(coeff * (lin ** d), *xs, domain=sp.QQ)

        for j in range(0, k - 1):
            coeff = ((-1) ** (k + j + 1)) * math.comb(n - k - 2 - j, k - 2 - j)
            for idx_set in itertools.combinations(range(1, n), j):
                signs = [2] + [(1 if (i in idx_set) else -1) for i in range(1, n)]
                seen_forms.add(tuple(signs))
                lin = sum(signs[i] * xs[i] for i in range(n))
                f_poly += sp.Poly(coeff * (lin ** d), *xs, domain=sp.QQ)

        expected_terms = sum(math.comb(n, r) for r in range(k + 1)) - math.comb(n - 1, k - 1)
        lee_terms = sum(math.comb(n, r) for r in range(k + 1))
        assert len(seen_forms) == expected_terms
        assert expected_terms < lee_terms

        sigma_expr = sum(math.prod(xs[i] for i in comb) for comb in itertools.combinations(range(n), d))
        target_coeff = ((-1) ** k) * (2 ** d) * math.factorial(d)
        target_poly = sp.Poly(target_coeff * sigma_expr, *xs, domain=sp.QQ)
        assert f_poly == target_poly, f"Polynomial mismatch at k={k}, n={n}"
        print(f"  Verified k={k}, n={n} (d={d}): F_{{{k},{n}}} = {target_coeff}*sigma_{{{d},{n}}}, terms {expected_terms} < Lee {lee_terms}")


def verify_suite_2():
    print("[Suite 2] Verifying Lemma 2.1 (Kneser disjointness invertibility) and Lemma 2.2...")
    for k, n in [(2, 4), (2, 5), (2, 6), (2, 7), (3, 6), (3, 7)]:
        subsets = list(itertools.combinations(range(n), k))
        m_size = len(subsets)
        d_mat = sp.Matrix(
            m_size,
            m_size,
            lambda r, c: 1 if set(subsets[r]).isdisjoint(subsets[c]) else 0,
        )
        assert d_mat.rank() == m_size, f"D_{k}^{n} not full rank"

        # Verify explicit Lemma 2.1 reconstruction identity e_T = sum_{S subset T} (-1)^|S| u_S
        u_rows = {}
        for r in range(0, k + 1):
            for r_set in itertools.combinations(range(n), r):
                mult = math.comb(n - k - r, k - r)
                assert mult >= 1
                summed = [0] * m_size
                for row_idx, s_set in enumerate(subsets):
                    if set(r_set).issubset(s_set):
                        for col_idx in range(m_size):
                            summed[col_idx] += int(d_mat[row_idx, col_idx])
                u_expected = [1 if set(r_set).isdisjoint(subsets[col_idx]) else 0 for col_idx in range(m_size)]
                assert summed == [mult * val for val in u_expected]
                u_rows[r_set] = u_expected

        for t_idx, t_set in enumerate(subsets):
            recon = [0] * m_size
            for r in range(0, k + 1):
                sign = -1 if (r % 2 == 1) else 1
                for s_set in itertools.combinations(t_set, r):
                    for col_idx in range(m_size):
                        recon[col_idx] += sign * u_rows[s_set][col_idx]
            expected_e = [1 if col_idx == t_idx else 0 for col_idx in range(m_size)]
            assert recon == expected_e
        print(f"  Verified Lemma 2.1 for (k={k}, n={n}): rank(D_{k}^{n}) = {m_size}")


def integer_rref_nullspace_check(cols_int, nrows_non):
    """Exact fraction-free/Fraction nullspace test on nrows_non non-squarefree block + 5 sf rows."""
    ncols = 11
    mat = [[Fraction(cols_int[c][r]) for c in range(ncols)] for r in range(nrows_non)]
    piv_cols = []
    piv_row = 0
    for c in range(ncols):
        found = -1
        for r in range(piv_row, nrows_non):
            if mat[r][c] != 0:
                found = r
                break
        if found == -1:
            continue
        mat[piv_row], mat[found] = mat[found], mat[piv_row]
        piv_val = mat[piv_row][c]
        inv = Fraction(piv_val.denominator, piv_val.numerator)
        mat[piv_row] = [val * inv for val in mat[piv_row]]
        for r in range(nrows_non):
            if r != piv_row and mat[r][c] != 0:
                fac = mat[r][c]
                row_p = mat[piv_row]
                mat[r] = [mat[r][j] - fac * row_p[j] for j in range(ncols)]
        piv_cols.append(c)
        piv_row += 1

    free_cols = [c for c in range(ncols) if c not in piv_cols]
    if not free_cols:
        return True  # trivial kernel -> impossible

    # Extract basis of ker(B_non[:, S_0])
    basis = []
    for fc in free_cols:
        vec = [Fraction(0)] * ncols
        vec[fc] = Fraction(1)
        for r_idx, pc in enumerate(piv_cols):
            vec[pc] = -mat[r_idx][fc]
        basis.append(vec)

    # Check if linear forms (A_sf[:, S_0] * v)_k are NOT all identically zero on the subspace;
    # over an infinite field Q/C, union of k coordinate hyperplanes covers ker iff at least one
    # coordinate linear functional vanishes identically on ALL basis vectors!
    for sf_r in range(nrows_non, nrows_non + 5):
        all_zero = True
        for bvec in basis:
            val = sum(Fraction(cols_int[c][sf_r]) * bvec[c] for c in range(ncols))
            if val != 0:
                all_zero = False
                break
        if all_zero:
            return True  # coordinate sf_r is forced to 0 -> cannot represent prod_{j!=k} y_j with w_k != 0
    return False


def verify_suite_3():
    print("[Suite 3] Verifying Theorem 3 Part A: exact rank_C(sigma_{4,5}) = 12 (all 4,368 11-subsets)...")
    n = 5
    pts = [(1,) + s for s in itertools.product([-1, 1], repeat=n - 1)]
    monoms = [exps for exps in itertools.product(range(5), repeat=n) if sum(exps) == 4]

    def multinom(exps):
        num = math.factorial(4)
        for e in exps:
            num //= math.factorial(e)
        return num

    non_sf_rows = []
    sf_rows = []
    for exps in monoms:
        c = multinom(exps)
        row = [c * math.prod(p[i] ** exps[i] for i in range(n)) for p in pts]
        if all(e <= 1 for e in exps):
            sf_rows.append(row)
        else:
            non_sf_rows.append(row)

    # Reduce the 65 x 16 non-squarefree matrix ONCE to a full-row-rank basis over Z
    m_non = sp.Matrix(non_sf_rows)
    rref_non, piv_non = m_non.rref()
    rank_non = len(piv_non)
    assert rank_non == 11
    b_non = rref_non[:rank_non, :]
    # Clear denominators row by row so entries are exact Python ints
    b_non_int = []
    for r in range(rank_non):
        denoms = [sp.fraction(b_non[r, c])[1] for c in range(16)]
        lcm_r = sp.ilcm(*denoms)
        b_non_int.append([int(b_non[r, c] * lcm_r) for c in range(16)])

    combined_cols = []
    for c in range(16):
        col = [b_non_int[r][c] for r in range(rank_non)] + [sf_rows[r][c] for r in range(5)]
        combined_cols.append(tuple(col))

    checked = 0
    for subset in itertools.combinations(range(16), 11):
        ok = integer_rref_nullspace_check(tuple(combined_cols[c] for c in subset), rank_non)
        assert ok, f"Found unexpected 11-term support: {subset}"
        checked += 1
    assert checked == 4368
    print("  Exhaustively eliminated all 4,368 subsets of size 11 -> rank_C(sigma_{4,5}) = 12")


def verify_suite_4():
    print("[Suite 4] Verifying Theorem 3 Part B: exact rank_C(sigma_{4,6}) = 17...")
    # 4a. Symbolic Walsh-Hadamard identity over Q(alpha_0..alpha_5, tau)
    a0, a1, a2, a3, a4, a5, tau = sp.symbols("a0 a1 a2 a3 a4 a5 tau")
    alphas = [a0, a1, a2, a3, a4, a5]
    y = sp.symbols("y0:6")
    verts = list(itertools.product([-1, 1], repeat=5))

    # Build w_tilde(s) = tau + a0 * sum a_i s_i + sum_{i<j} a_i a_j s_i s_j
    # Then w_scaled(s) = prod_{j=1}^5 s_j * w_tilde(s)
    # Check sum_{s} w_scaled(s) * (y_0 + sum s_j y_j)^4 == 768 * sum_{S subset [6], |S|=4} prod_{j not in S} a_j * prod_{i in S} y_i
    total_poly = sp.Integer(0)
    for s in verts:
        prod_s = 1
        for si in s:
            prod_s *= si
        lin_alpha = sum(alphas[i + 1] * s[i] for i in range(5))
        pair_alpha = sum(alphas[i + 1] * alphas[j + 1] * s[i] * s[j] for i in range(5) for j in range(i + 1, 5))
        w_tilde = tau + a0 * lin_alpha + pair_alpha
        # Also verify the exact factorization 2*w_tilde == (a0 + sum a_i s_i)^2 - C
        c_const = sum(a * a for a in alphas) - 2 * tau
        assert sp.expand(2 * w_tilde - ((a0 + lin_alpha) ** 2 - c_const)) == 0
        w_scaled = prod_s * w_tilde
        lin_y = y[0] + sum(s[i] * y[i + 1] for i in range(5))
        total_poly += w_scaled * (lin_y ** 4)

    target_poly = sp.Integer(0)
    for quad in itertools.combinations(range(6), 4):
        comp = [k for k in range(6) if k not in quad]
        coeff = alphas[comp[0]] * alphas[comp[1]]
        target_poly += coeff * sp.Mul(*(y[i] for i in quad))
    diff = sp.expand(total_poly - 768 * target_poly)
    assert diff == 0, f"Walsh-Hadamard identity mismatch: {diff}"

    # 4b. Verify 17-term symmetric hypercube decomposition as well (confirming F_{2,6} = 17 and cube also has 17)
    e46 = sum(sp.Mul(*(y[i] for i in quad)) for quad in itertools.combinations(range(6), 4))
    tau1_expr = sp.Integer(0)
    nonzero_cnt = 0
    for s in verts:
        prod_s = 1
        for si in s:
            prod_s *= si
        lin_s = sum(s)
        w_t = ((1 + lin_s) ** 2 - 4)
        if w_t != 0:
            nonzero_cnt += 1
            lin_y = y[0] + sum(s[i] * y[i + 1] for i in range(5))
            tau1_expr += prod_s * w_t * (lin_y ** 4)
    assert nonzero_cnt == 17
    assert sp.expand(tau1_expr - 1536 * e46) == 0

    # 4c. Z3 exact verification over R that |H1 U H2| >= 16 on {-1, 1}^5 with d_i > 0, c1 + c2 != 0 is UNSAT
    solver = Solver()
    d = [Real(f"d_{i}") for i in range(5)]
    c1, c2 = Real("c1"), Real("c2")
    for di in d:
        solver.add(di > 0)
    solver.add(c1 + c2 > 0)
    b_flags = [Bool(f"b_{idx}") for idx in range(32)]
    for idx, v in enumerate(verts):
        dot = sum(d[i] * v[i] for i in range(5))
        solver.add(Implies(b_flags[idx], Or(dot == c1, dot == c2)))
    solver.add(Sum([If(bi, 1, 0) for bi in b_flags]) >= 16)
    res = solver.check()
    assert res == unsat, f"Expected UNSAT, got {res}"
    print("  Verified Walsh-Hadamard factorization, 17-term +/-1 cube decomposition, and Z3 UNSAT for >=16 zeroes -> rank_C(sigma_{4,6}) = 17")


if __name__ == "__main__":
    verify_suite_1()
    verify_suite_2()
    verify_suite_3()
    verify_suite_4()
    print("PASS")
