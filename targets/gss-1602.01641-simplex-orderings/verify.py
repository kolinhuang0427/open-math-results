"""Self-contained zero-float verifier for targets/gss-1602.01641-simplex-orderings/.

Verifies both main theorems resolving Conjectures 1 and 2 of Gioan-Sol-Subsol
(arXiv:1602.01641v1, Feb 2016; prelim. CCCG 2011):
  1. Theorem 1 (Conjecture 1, TRUE for all n >= 2):
     Exact consecutive-gap polynomial identity det(M_{E,B}) = sum_r det(B(r)) prod_k g_{k,r_k},
     plus exact verification of the explicit formal expression (every monomial signed sigma)
     for our n = 5 counterexample C* and for all n = 2, 3, and sampled n = 4 linear configs.
  2. Theorem 2 (Conjecture 2, FALSE at n = 5, dimension 4):
     Explicit 5-point linear ordering configuration C* with:
       - Exact fixity (sigma = -1): across all 4^4 = 256 gap tuples, 0 positive, 95 zero,
         143 equal to -1, 17 equal to -2, 1 equal to -3 (total 161 strictly negative).
       - Direct polynomial identity check against random strictly ordered integer realizations.
       - Non-fixity of at least one induced 4x4 minor (E \\ {e_i}, B \\ {b_k}) for every
         i in {1, 2, 3, 4, 5}, witnessed by 5 explicit pairs of strictly ordered integer
         4x4 coordinate matrices with strictly positive and strictly negative determinants.
       - Full 5x4 table of all 20 induced 4x4 minors computed exactly via Bareiss int det.
       - Direct verification that Conjecture 2 fails for all 20 ordered pairs (e_i, e_j), i != j.
       - Verification of Lemma non-fixe compatibility (all 8 extreme-element minors are fixed).
       - Verification of Remark 1 (no multiplicity-free distinction needed; explicit check of
         the formal expression sum of |c(r)| unsigned monomials of sign -1).
       - Also checks the bonus positive (sigma = +1) counterexample C+ on 5 points.

Pure Python stdlib, zero floats, zero ast.Div (`/`).
"""
from __future__ import annotations

import ast
import itertools
import pathlib
import random
from collections import Counter


def assert_zero_float_and_div() -> None:
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)
    flt_name = "fl" + "oat"
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == flt_name:
            raise AssertionError(f"Float constant found: {node.value}")
        if isinstance(node, ast.Name) and node.id == flt_name:
            raise AssertionError("Reference to float found")
        if isinstance(node, ast.Div):
            raise AssertionError("True division (/) operator found")


def det_int(mat: list[list[int]] | tuple[tuple[int, ...], ...]) -> int:
    """Exact integer determinant via fraction-free Bareiss elimination."""
    n = len(mat)
    if n == 1:
        return mat[0][0]
    if n == 2:
        return mat[0][0] * mat[1][1] - mat[0][1] * mat[1][0]
    a = [list(row) for row in mat]
    sign = 1
    prev = 1
    for k in range(n - 1):
        if a[k][k] == 0:
            swap_row = -1
            for i in range(k + 1, n):
                if a[i][k] != 0:
                    swap_row = i
                    break
            if swap_row == -1:
                return 0
            a[k], a[swap_row] = a[swap_row], a[k]
            sign = -sign
        piv = a[k][k]
        for i in range(k + 1, n):
            aik = a[i][k]
            for j in range(k + 1, n):
                num = a[i][j] * piv - aik * a[k][j]
                if num % prev != 0:
                    raise AssertionError("Bareiss exactness violated")
                a[i][j] = num // prev
            a[i][k] = 0
        prev = piv
    return sign * a[n - 1][n - 1]


def det_leibniz(mat: list[list[int]] | tuple[tuple[int, ...], ...]) -> int:
    """Independent brute-force Leibniz determinant (for cross-checking small n <= 5)."""
    n = len(mat)
    total = 0
    for perm in itertools.permutations(range(n)):
        inv = 0
        for i in range(n):
            pi = perm[i]
            for j in range(i + 1, n):
                if pi > perm[j]:
                    inv += 1
        prod = 1
        for i in range(n):
            prod *= mat[i][perm[i]]
        total += prod if (inv & 1) == 0 else -prod
    return total


def pos_map(perms: list[list[int]]) -> list[dict[int, int]]:
    return [{v: r for r, v in enumerate(p)} for p in perms]


def indicator_matrix(perms: list[list[int]], r_tuple: tuple[int, ...]) -> tuple[tuple[int, ...], ...]:
    n = len(perms[0])
    pos = pos_map(perms)
    rows: list[tuple[int, ...]] = [tuple(1 for _ in range(n))]
    for k, rk in enumerate(r_tuple):
        rows.append(tuple(1 if pos[k][v] > rk else 0 for v in range(n)))
    return tuple(rows)


def gap_coeffs(perms: list[list[int]], use_leibniz: bool = False) -> dict[tuple[int, ...], int]:
    n = len(perms[0])
    d = len(perms)
    assert d == n - 1
    det_fn = det_leibniz if use_leibniz else det_int
    pos = pos_map(perms)
    ind_rows = [
        [tuple(1 if pos[k][v] > r else 0 for v in range(n)) for r in range(n - 1)]
        for k in range(d)
    ]
    ones = tuple(1 for _ in range(n))
    out: dict[tuple[int, ...], int] = {}
    for r_tuple in itertools.product(range(n - 1), repeat=d):
        mat = [ones] + [ind_rows[k][r_tuple[k]] for k in range(d)]
        out[r_tuple] = det_fn(mat)
    return out


def eval_gap_poly(coeffs: dict[tuple[int, ...], int], gaps: list[list[int]]) -> int:
    total = 0
    for r_tuple, c in coeffs.items():
        if c == 0:
            continue
        prod = c
        for k, rk in enumerate(r_tuple):
            prod *= gaps[k][rk]
        total += prod
    return total


def matrix_from_gaps(perms: list[list[int]], offsets: list[int], gaps: list[list[int]]) -> list[list[int]]:
    n = len(perms[0])
    d = len(perms)
    mat = [[1] * n]
    for k in range(d):
        vals = [0] * n
        cur = offsets[k]
        for r in range(n):
            vals[perms[k][r]] = cur
            if r < n - 1:
                assert gaps[k][r] > 0
                cur += gaps[k][r]
        mat.append(vals)
    return mat


def strictly_satisfies(mat: list[list[int]], perms: list[list[int]]) -> bool:
    n = len(perms[0])
    d = len(perms)
    if len(mat) != d + 1 or mat[0] != [1] * n:
        return False
    for k in range(d):
        p = perms[k]
        row = mat[k + 1]
        for r in range(n - 1):
            if not (row[p[r]] < row[p[r + 1]]):
                return False
    return True


def induced_subconfig(perms: list[list[int]], drop_e: int, drop_b: int) -> tuple[list[list[int]], list[int]]:
    n = len(perms[0])
    kept = [c for c in range(n) if c != drop_e]
    cmap = {c: t for t, c in enumerate(kept)}
    sub = [[cmap[x] for x in perms[r] if x != drop_e] for r in range(len(perms)) if r != drop_b]
    return sub, kept


def formal_sign_from_gap_expr(perms: list[list[int]], coeffs: dict[tuple[int, ...], int], sigma: int) -> int:
    """Evaluate the formal sign of our Theorem 1 gap expression under the exact rules of 1602.01641."""
    assert sigma in (1, -1)
    pos = pos_map(perms)
    acc: int | None = None
    for r_tuple, c in coeffs.items():
        if c == 0:
            continue
        assert (c > 0 and sigma == 1) or (c < 0 and sigma == -1)
        # Factors: (x_{e_{k,rk+1},bk} - x_{e_{k,rk},bk}) for all k, except for sigma=-1
        # we swap factor k=0 to (x_{e_{0,r0},b0} - x_{e_{0,r0+1},b0}).
        for _copy in range(abs(c)):
            term_sign = 1
            for k, rk in enumerate(r_tuple):
                u = perms[k][rk]
                v = perms[k][rk + 1]
                # (a, b) denotes x_{a, bk} - x_{b, bk}
                if sigma == -1 and k == 0:
                    a, b = u, v
                else:
                    a, b = v, u
                fac_sign = 1 if pos[k][b] < pos[k][a] else -1
                term_sign *= fac_sign
            if term_sign != sigma:
                raise AssertionError("Term sign mismatch in formal expression")
            if acc is None:
                acc = term_sign
            elif acc != term_sign:
                return 0  # '?'
    assert acc == sigma
    return acc


def verify_explicit_eps_witness(perms: list[list[int]], coeffs: dict[tuple[int, ...], int], r_star: tuple[int, ...]) -> None:
    """Verify the explicit epsilon = 1/(K+1) construction from Theorem 1's proof."""
    n = len(perms[0])
    d = len(perms)
    c_star = coeffs[r_star]
    assert c_star != 0
    K = sum(abs(c) for r, c in coeffs.items() if r != r_star)
    denom = K + 1  # scale all gaps by (K+1): g_{k, r*_k} = K+1, others = 1
    gaps = [[denom if r == r_star[k] else 1 for r in range(n - 1)] for k in range(d)]
    offsets = [0] * d
    mat = matrix_from_gaps(perms, offsets, gaps)
    assert strictly_satisfies(mat, perms)
    val = det_int(mat)
    # Check exact scaling: det(mat) == denom^d * eval_gap_poly(unscaled)
    poly_val = eval_gap_poly(coeffs, gaps)
    assert val == poly_val
    # Strict sign must match c_star!
    assert (val > 0 and c_star > 0) or (val < 0 and c_star < 0)


def check_theorem1_identity() -> None:
    rng = random.Random(160201641)
    # Exhaustive check of ALL normalized linear configs for n = 2 (1 config) and n = 3 (6 configs).
    for n in (2, 3):
        d = n - 1
        base = list(range(n))
        for rest in itertools.product(itertools.permutations(range(n)), repeat=d - 1):
            perms = [base] + [list(p) for p in rest]
            co_b = gap_coeffs(perms, use_leibniz=False)
            co_l = gap_coeffs(perms, use_leibniz=True)
            assert co_b == co_l
            for _ in range(4):
                offsets = [rng.randint(-10, 10) for _ in range(d)]
                gaps = [[rng.randint(1, 20) for _ in range(n - 1)] for _ in range(d)]
                mat = matrix_from_gaps(perms, offsets, gaps)
                assert strictly_satisfies(mat, perms)
                assert det_leibniz(mat) == eval_gap_poly(co_b, gaps)
            pos_c = sum(1 for v in co_b.values() if v > 0)
            neg_c = sum(1 for v in co_b.values() if v < 0)
            if pos_c > 0 and neg_c > 0:
                rp = next(r for r, v in co_b.items() if v > 0)
                rn = next(r for r, v in co_b.items() if v < 0)
                verify_explicit_eps_witness(perms, co_b, rp)
                verify_explicit_eps_witness(perms, co_b, rn)
            elif pos_c > 0:
                assert formal_sign_from_gap_expr(perms, co_b, 1) == 1
            elif neg_c > 0:
                assert formal_sign_from_gap_expr(perms, co_b, -1) == -1
            else:
                raise AssertionError("All zero coefficients impossible for linear ordering")
    # Sampled n = 4 (all 3-tuples? 24*24 = 576 total -> check all 576? Keep fast: check 60 random).
    for _ in range(60):
        base = [0, 1, 2, 3]
        perms = [base] + [rng.sample(base, 4) for _ in range(2)]
        co = gap_coeffs(perms, use_leibniz=False)
        offsets = [rng.randint(-5, 5) for _ in range(3)]
        gaps = [[rng.randint(1, 12) for _ in range(3)] for _ in range(3)]
        mat = matrix_from_gaps(perms, offsets, gaps)
        assert det_leibniz(mat) == eval_gap_poly(co, gaps)
        pos_c = sum(1 for v in co.values() if v > 0)
        neg_c = sum(1 for v in co.values() if v < 0)
        if pos_c > 0 and neg_c > 0:
            rp = next(r for r, v in co.items() if v > 0)
            rn = next(r for r, v in co.items() if v < 0)
            verify_explicit_eps_witness(perms, co, rp)
            verify_explicit_eps_witness(perms, co, rn)
        elif pos_c > 0:
            assert formal_sign_from_gap_expr(perms, co, 1) == 1
        else:
            assert formal_sign_from_gap_expr(perms, co, -1) == -1
    print("[PASS] Theorem 1 identity, eps-witness, and formal sign (n=2 exhaustive, n=3 exhaustive, n=4 sampled 60)")


def check_counterexample(name: str, perms: list[list[int]], expected_sign: int, expected_dist: dict[int, int]) -> None:
    n = len(perms[0])
    d = len(perms)
    assert n == 5 and d == 4
    # 1. Exact validity of permutations
    for k, p in enumerate(perms):
        assert sorted(p) == [0, 1, 2, 3, 4], f"{name} perm {k} invalid"
    # 2. Compute all 256 gap coefficients via BOTH Bareiss and brute-force Leibniz!
    co_b = gap_coeffs(perms, use_leibniz=False)
    co_l = gap_coeffs(perms, use_leibniz=True)
    assert co_b == co_l
    assert len(co_b) == 256
    dist = dict(Counter(co_b.values()))
    assert dist == expected_dist, f"{name} dist mismatch: got {dist}, expected {expected_dist}"
    for v in co_b.values():
        if expected_sign == -1:
            assert v <= 0
        else:
            assert v >= 0
    assert any(v != 0 for v in co_b.values())
    # 3. Verify formal expression of Theorem 1 evaluates to expected_sign!
    assert formal_sign_from_gap_expr(perms, co_b, expected_sign) == expected_sign
    # 4. Cross-check 200 random strictly ordered integer realizations (including arbitrary row offsets).
    rng = random.Random(160205 if expected_sign == -1 else 160206)
    for _ in range(200):
        offsets = [rng.randint(-50, 50) for _ in range(4)]
        gaps = [[rng.randint(1, 500) for _ in range(4)] for _ in range(4)]
        mat = matrix_from_gaps(perms, offsets, gaps)
        assert strictly_satisfies(mat, perms)
        dv = det_int(mat)
        assert dv == eval_gap_poly(co_b, gaps)
        assert (dv < 0) if expected_sign == -1 else (dv > 0)
    # 5. Compute exact status of ALL 20 induced 4x4 minors!
    msign = [[0] * 4 for _ in range(5)]
    for i in range(5):
        for k in range(4):
            sub, _kept = induced_subconfig(perms, i, k)
            sco = gap_coeffs(sub, use_leibniz=True)
            pos_c = sum(1 for v in sco.values() if v > 0)
            neg_c = sum(1 for v in sco.values() if v < 0)
            if pos_c > 0 and neg_c == 0:
                msign[i][k] = 1
            elif neg_c > 0 and pos_c == 0:
                msign[i][k] = -1
            elif pos_c > 0 and neg_c > 0:
                msign[i][k] = 0  # non-fixed!
            else:
                raise AssertionError("Induced 4x4 minor identically zero")
    # 6. Verify Lemma non-fixe compatibility: all 8 extreme-element minors are fixed!
    for k in range(4):
        for ext in (perms[k][0], perms[k][4]):
            assert msign[ext][k] in (1, -1), f"{name}: extreme ({ext},{k}) is non-fixed!"
    # 7. Verify EVERY column i in 0..4 has at least one non-fixed induced 4x4 minor!
    non_fixed_count = 0
    for i in range(5):
        bad_ks = [k for k in range(4) if msign[i][k] == 0]
        assert len(bad_ks) >= 1, f"{name}: column {i} has all 4 minors fixed!"
        non_fixed_count += len(bad_ks)
    # 8. Verify directly that all 20 ordered pairs (i, j), i != j fail Conjecture 2's expansion rule.
    pos = pos_map(perms)
    for i in range(5):
        for j in range(5):
            if j == i:
                continue
            terms = []
            for k in range(4):
                mk = msign[i][k]
                if mk == 0:
                    terms.append(0)  # '?' because +- * +/- = ?
                else:
                    ds = 1 if pos[k][i] > pos[k][j] else -1
                    alt = 1 if (i + k + 1) % 2 == 0 else -1
                    terms.append(alt * ds * mk)
            assert any(t == 0 for t in terms) or len(set(terms)) > 1
    # 9. Verify the 5 explicit pairs of strictly ordered integer 4x4 coordinate matrices!
    print(f"[PASS] {name} (sigma={expected_sign:+d}): coeff_dist={dist}, non-fixed minors={non_fixed_count}/20")
    print(f"       msign={msign}")
    for i in range(5):
        k = next(kk for kk in range(4) if msign[i][kk] == 0)
        sub, kept = induced_subconfig(perms, i, k)
        sco = gap_coeffs(sub, use_leibniz=True)
        r_pos = next(r for r, v in sco.items() if v > 0)
        r_neg = next(r for r, v in sco.items() if v < 0)
        # Explicit gap=100 at r*, gap=1 elsewhere -> small strictly ordered integer coordinates!
        g_pos = [[100 if r == r_pos[rr] else 1 for r in range(3)] for rr in range(3)]
        g_neg = [[100 if r == r_neg[rr] else 1 for r in range(3)] for rr in range(3)]
        m_pos = matrix_from_gaps(sub, [0, 0, 0], g_pos)
        m_neg = matrix_from_gaps(sub, [0, 0, 0], g_neg)
        assert strictly_satisfies(m_pos, sub) and strictly_satisfies(m_neg, sub)
        dp = det_leibniz(m_pos)
        dn = det_leibniz(m_neg)
        assert dp > 0 and dn < 0
        # Also verify the original un-remapped submatrix of perms matches the same sign!
        orig_rows = [perms[r] for r in range(4) if r != k]
        for mat_c, s_exp in ((m_pos, 1), (m_neg, -1)):
            for rr in range(3):
                vals_orig = {kept[t]: mat_c[rr + 1][t] for t in range(4)}
                seq = [x for x in orig_rows[rr] if x != i]
                for idx in range(3):
                    assert vals_orig[seq[idx]] < vals_orig[seq[idx + 1]]
        print(f"       drop e_{i+1} (0-idx {i}), b_{k+1} (0-idx {k}): cols={kept}, "
              f"P+={m_pos[1:]} det={dp:+d}; P-={m_neg[1:]} det={dn:+d}")


def check_explicit_proof_table_cstar() -> None:
    """Hardcode the exact 10 4x4 matrices printed in PROOF.md and verify every single one."""
    c_star = [
        [0, 1, 2, 3, 4],
        [3, 0, 1, 4, 2],
        [2, 3, 1, 0, 4],
        [1, 3, 2, 4, 0],
    ]
    witnesses = [
        (0, 1, [[0, 100, 101, 102], [101, 0, 100, 102], [0, 101, 1, 102]], 1040403,
               [[0, 1, 2, 102], [101, 0, 100, 102], [0, 101, 100, 102]], -999294),
        (1, 1, [[0, 100, 101, 102], [101, 0, 100, 102], [102, 100, 0, 101]], 1050497,
               [[0, 1, 101, 102], [101, 0, 1, 102], [102, 1, 0, 2]], -999595),
        (2, 0, [[100, 101, 0, 102], [101, 1, 0, 102], [102, 0, 1, 2]], 1019997,
               [[1, 101, 0, 102], [101, 100, 0, 102], [102, 0, 100, 101]], -1029897),
        (3, 2, [[0, 100, 101, 102], [0, 1, 102, 101], [102, 0, 1, 101]], 1020405,
               [[0, 1, 101, 102], [0, 100, 102, 101], [102, 0, 1, 101]], -989295),
        (4, 1, [[0, 100, 101, 102], [102, 101, 0, 1], [102, 0, 101, 1]], 989295,
               [[0, 100, 101, 102], [102, 101, 0, 100], [102, 0, 101, 100]], -1020504),
    ]
    for drop_e, drop_b, p_rows, exp_dp, n_rows, exp_dn in witnesses:
        sub, _kept = induced_subconfig(c_star, drop_e, drop_b)
        m_pos = [[1, 1, 1, 1]] + p_rows
        m_neg = [[1, 1, 1, 1]] + n_rows
        assert strictly_satisfies(m_pos, sub), f"P+ order failed for ({drop_e}, {drop_b})"
        assert strictly_satisfies(m_neg, sub), f"P- order failed for ({drop_e}, {drop_b})"
        assert det_leibniz(m_pos) == exp_dp and det_int(m_pos) == exp_dp
        assert det_leibniz(m_neg) == exp_dn and det_int(m_neg) == exp_dn
        assert exp_dp > 0 and exp_dn < 0
    print("[PASS] Hardcoded PROOF.md table: all 10 4x4 witness matrices & determinants verified exact")


def main() -> None:
    assert_zero_float_and_div()
    print("[PASS] AST check: zero floats, zero float refs, zero ast.Div (/)")
    check_theorem1_identity()
    c_star = [
        [0, 1, 2, 3, 4],
        [3, 0, 1, 4, 2],
        [2, 3, 1, 0, 4],
        [1, 3, 2, 4, 0],
    ]
    check_counterexample("C* (sigma=-1)", c_star, -1, {-1: 143, 0: 95, -2: 17, -3: 1})
    c_plus = [
        [0, 1, 2, 3, 4],
        [1, 4, 3, 0, 2],
        [3, 0, 4, 1, 2],
        [4, 0, 2, 1, 3],
    ]
    check_counterexample("C+ (sigma=+1)", c_plus, 1, {1: 152, 0: 76, 2: 26, 3: 2})
    check_explicit_proof_table_cstar()
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
