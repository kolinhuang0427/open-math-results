#!/usr/bin/env python3
"""
Exact zero-float verification script for the refutation of the 1-point
vanishing-measure conjecture in Khot-Tulsiani-Worah (arXiv:1305.5500v2,
STOC 2014) and Potechin (arXiv:1807.04421v2, STOC 2019, Section 10, item 5),
together with exact 1-point vanishing witnesses on Austrin-Hastad
Example 8.7 and GLST+ (arXiv:1204.5662).

All arithmetic uses Python int and fractions.Fraction exclusively (zero floats).
Exits 0 and prints PASS iff every assertion succeeds.
"""

from collections import defaultdict
from fractions import Fraction
import itertools
import sys


# ---------------------------------------------------------------------------
# Exact KTW Primitives (Definitions 1.1, 1.2, def:cf, cvxptppred:dfn)
# ---------------------------------------------------------------------------

def fourier_spectrum_exact(eval_fn, k):
    """Return dict mapping sorted tuple S (subset of 1..k) to exact Fraction f_hat(S)."""
    denom = 1 << k
    acc = []
    for bits in itertools.product((-1, 1), repeat=k):
        val = eval_fn(bits)
        assert val in (0, 1), f"Predicate must be 0/1-valued, got {val}"
        if val == 1:
            acc.append(bits)
    spec = {}
    for r in range(k + 1):
        for S in itertools.combinations(range(1, k + 1), r):
            total = 0
            for x in acc:
                prod = 1
                for i in S:
                    prod *= x[i - 1]
                total += prod
            spec[S] = Fraction(total, denom)
    return acc, spec


def moment_matrix_from_dist(dist, k):
    """
    Given dist = list of (assignment_tuple_in_{-1,1}^k, exact_Fraction_prob),
    return exact (k+1)x(k+1) symmetric moment matrix zeta indexed 0..k
    as a tuple of tuples of Fractions (matching KTW Definition def:cf).
    """
    total_p = sum(p for _, p in dist)
    assert total_p == Fraction(1), f"Distribution weights sum to {total_p} != 1"
    for x, p in dist:
        assert p >= 0, f"Negative probability {p}"
        assert len(x) == k and all(v in (-1, 1) for v in x)

    mat = [[Fraction(0) for _ in range(k + 1)] for _ in range(k + 1)]
    for i in range(k + 1):
        mat[i][i] = Fraction(1)
    for i in range(1, k + 1):
        val = sum(p * x[i - 1] for x, p in dist)
        mat[0][i] = val
        mat[i][0] = val
    for i in range(1, k + 1):
        for j in range(i + 1, k + 1):
            val = sum(p * x[i - 1] * x[j - 1] for x, p in dist)
            mat[i][j] = val
            mat[j][i] = val
    return tuple(tuple(row) for row in mat)


def transform_submatrix(zeta, S, perm_S, b):
    """
    Compute exact (t+1)x(t+1) matrix zeta_{S, pi, b} where perm_S is the ordered
    tuple (pi(1), ..., pi(t)) of distinct elements of S, and b in {-1,1}^t.
    Matches KTW Def. cvxptppred:dfn: zeta_{S,pi,b} = zeta_{S,pi} o ((1,b)(1,b)^T).
    """
    t = len(perm_S)
    assert len(b) == t and tuple(sorted(perm_S)) == S
    rows = []
    # Row 0
    row0 = [Fraction(1)] + [b[u] * zeta[0][perm_S[u]] for u in range(t)]
    rows.append(tuple(row0))
    # Rows 1..t
    for u in range(t):
        r = [b[u] * zeta[perm_S[u]][0]]
        for v in range(t):
            if u == v:
                r.append(Fraction(1))
            else:
                r.append(b[u] * b[v] * zeta[perm_S[u]][perm_S[v]])
        rows.append(tuple(r))
    return tuple(rows)


def compute_lambda_t_exact(points, weights, k, spec, t):
    """
    Compute the exact signed discrete measure Lambda^{(t)} (KTW Def. 1.1, Eq. 1)
    for Lambda = sum_m weights[m] * delta_{points[m]} at level t in {1..k}.
    Returns dict mapping (t+1)x(t+1) matrix -> nonzero exact Fraction mass.
    """
    assert sum(weights) == Fraction(1)
    assert all(w >= 0 for w in weights)
    subsets = list(itertools.combinations(range(1, k + 1), t))
    num_S = len(subsets)
    fact_t = 1
    for m in range(2, t + 1):
        fact_t *= m
    num_b = 1 << t
    norm = Fraction(1, num_S * fact_t * num_b)

    atoms = defaultdict(Fraction)
    signs_list = list(itertools.product((-1, 1), repeat=t))
    for S in subsets:
        coeff = spec[S]
        if coeff == 0:
            continue
        for perm_S in itertools.permutations(S):
            for b in signs_list:
                b_prod = 1
                for bi in b:
                    b_prod *= bi
                signed_coeff = coeff * b_prod * norm
                for zeta, w in zip(points, weights):
                    if w == 0:
                        continue
                    M = transform_submatrix(zeta, S, perm_S, b)
                    atoms[M] += w * signed_coeff
    return {M: val for M, val in atoms.items() if val != 0}


def compute_lambda_S_partite_exact(points, weights, k, spec, S):
    """
    Compute the exact signed discrete measure Lambda^S (KTW Def. 1.2, Eq. 2)
    for partite characterization F_part on a specific nonempty subset S <= [k].
    """
    assert sum(weights) == Fraction(1)
    assert all(w >= 0 for w in weights)
    t = len(S)
    coeff = spec[S]
    if coeff == 0:
        return {}
    norm = Fraction(1, 1 << t)
    atoms = defaultdict(Fraction)
    for b in itertools.product((-1, 1), repeat=t):
        b_prod = 1
        for bi in b:
            b_prod *= bi
        signed_coeff = coeff * b_prod * norm
        for zeta, w in zip(points, weights):
            if w == 0:
                continue
            M = transform_submatrix(zeta, S, S, b)
            atoms[M] += w * signed_coeff
    return {M: val for M, val in atoms.items() if val != 0}


# ---------------------------------------------------------------------------
# Suite 1 & 2: Explicit 6-variable Counterexample f_6
# ---------------------------------------------------------------------------

def eval_f6(x):
    """
    f_6(x_1, x_2, x_3, y_1, y_2, z) on {-1, 1}^6:
      Class C_0: x_1 == x_2 == x_3                       (any y_1, y_2, z)
      Class C_1: x_1 == x_2 == -x_3 and y_1 == y_2 and z == 1
      Class C_2: x_1 == -x_2 == x_3 and y_1 == -y_2 and z == -1
    """
    x1, x2, x3, y1, y2, z = x
    if x1 == x2 == x3:
        return 1
    if x1 == x2 == -x3 and y1 * y2 == 1 and z == 1:
        return 1
    if x1 == -x2 == x3 and y1 * y2 == -1 and z == -1:
        return 1
    return 0


def verify_suite_f6():
    print("[Suite 1] Verifying f_6 truth table, hyperplane invariant, and Fourier spectrum...")
    acc, spec = fourier_spectrum_exact(eval_f6, 6)
    assert len(acc) == 24, f"Expected 24 satisfying assignments, got {len(acc)}"
    assert spec[()] == Fraction(3, 8)

    # Verify exact partition into C_0 (16), C_1 (4), C_2 (4) and hyperplane invariant
    c0, c1, c2 = [], [], []
    for x in acc:
        x1, x2, x3, y1, y2, z = x
        # Hyperplane invariant: x1*x2 + x1*x3 - x2*x3 == 1 on ALL x in f_6^{-1}(1)
        assert x1 * x2 + x1 * x3 - x2 * x3 == 1, f"Hyperplane violated at {x}"
        if x1 == x2 == x3:
            c0.append(x)
        elif x1 == x2 == -x3:
            c1.append(x)
        elif x1 == -x2 == x3:
            c2.append(x)
        else:
            raise AssertionError(f"Unexpected class at {x}")
    assert len(c0) == 16 and len(c1) == 4 and len(c2) == 4

    # Verify exact Fourier spectrum (10 nonzero coefficients)
    expected_nonzero = {
        (): Fraction(3, 8),
        (1, 2): Fraction(1, 4),
        (1, 3): Fraction(1, 4),
        (2, 3): Fraction(1, 8),
        (1, 2, 6): Fraction(1, 8),
        (1, 3, 6): Fraction(-1, 8),
        (4, 5, 6): Fraction(1, 8),
        (1, 2, 4, 5): Fraction(1, 8),
        (1, 3, 4, 5): Fraction(-1, 8),
        (2, 3, 4, 5, 6): Fraction(-1, 8),
    }
    actual_nonzero = {S: v for S, v in spec.items() if v != 0}
    assert actual_nonzero == expected_nonzero, (
        f"Fourier spectrum mismatch:\nactual={actual_nonzero}\nexpected={expected_nonzero}"
    )

    # Also verify exact closed-form polynomial formula equals eval_f6 on all 64 inputs
    for x in itertools.product((-1, 1), repeat=6):
        val = sum(
            coeff * (1 if not S else _prod(x[i - 1] for i in S))
            for S, coeff in expected_nonzero.items()
        )
        assert val == Fraction(eval_f6(x)), f"Polynomial mismatch at {x}: {val}"
    print("  OK: |f_6^{-1}(1)| = 24, rho = 3/8, hyperplane = +1 on all 24 pts, 10 exact Fourier coeffs.")

    print("[Suite 2] Verifying 2-point vanishing measure Lambda = (1/6)delta_{z1} + (5/6)delta_{z2} across ALL t=1..6...")
    # Construct nu_1 = Unif(C_0) and nu_2 = Unif(C_1 u C_2), both supported on f_6^{-1}(1)
    nu1 = [(x, Fraction(1, 16)) for x in c0]
    nu2 = [(x, Fraction(1, 8)) for x in (c1 + c2)]
    for x, _ in nu1 + nu2:
        assert eval_f6(x) == 1

    z1 = moment_matrix_from_dist(nu1, 6)
    z2 = moment_matrix_from_dist(nu2, 6)

    # Verify exact entries of z1 and z2
    for i in range(1, 7):
        assert z1[0][i] == 0 and z2[0][i] == 0
    for i in range(1, 7):
        for j in range(i + 1, 7):
            exp1 = Fraction(1) if (i, j) in ((1, 2), (1, 3), (2, 3)) else Fraction(0)
            exp2 = Fraction(-1) if (i, j) == (2, 3) else Fraction(0)
            assert z1[i][j] == exp1, f"z1[{i}][{j}] = {z1[i][j]} != {exp1}"
            assert z2[i][j] == exp2, f"z2[{i}][{j}] = {z2[i][j]} != {exp2}"
    assert z1 != z2

    # Exhaustive exact brute-force check of Lambda^{(t)} == 0 for ALL t = 1..6
    weights = [Fraction(1, 6), Fraction(5, 6)]
    for t in range(1, 7):
        nonzero_atoms = compute_lambda_t_exact([z1, z2], weights, 6, spec, t)
        assert len(nonzero_atoms) == 0, f"Lambda^({t}) did NOT vanish: {nonzero_atoms}"
        print(f"  t={t}: 0 nonzero atoms (exact vanishing verified)")

    # Confirm non-vanishing of individual points z1, z2, and their convex average (1/6)z1 + (5/6)z2
    z_avg = moment_matrix_from_dist(
        [(x, Fraction(1, 6) * p) for x, p in nu1] + [(x, Fraction(5, 6) * p) for x, p in nu2],
        6,
    )
    for label, pt in [("delta_{z1}", z1), ("delta_{z2}", z2), ("delta_{avg}", z_avg)]:
        rem2 = compute_lambda_t_exact([pt], [Fraction(1)], 6, spec, 2)
        assert len(rem2) > 0, f"{label} unexpectedly vanished at t=2!"
    print("  OK: delta_{z1}, delta_{z2}, and delta_{(1/6)z1+(5/6)z2} all fail at t=2.")

    # Verify combinatorial case analysis of the mod-2 no-1-point proof:
    # For eta = 2(delta_a - delta_{-a}) + 2(delta_b - delta_{-b}) + (delta_c - delta_{-c}) == 0,
    # check that over all sign/equality patterns of (|a|, |b|, |c|), every vanishing pattern
    # forces c == 0 and a + b == 0 (hence a + b - c == 0 != 1).
    print("[Suite 3] Exhaustively verifying mod-2 signed-measure sign/magnitude patterns...")
    # Represent magnitudes symbolically as indices in {0 (zero), 1 (r1>0), 2 (r2>0), 3 (r3>0)}
    # and signs in {-1, 0, +1} (with sign == 0 iff mag == 0).
    states = [(0, 0)] + [(m, s) for m in (1, 2, 3) for s in (-1, 1)]
    valid_patterns = 0
    for sa, sb, sc in itertools.product(states, repeat=3):
        # Evaluate eta({m}) for each positive magnitude symbol m in {1, 2, 3}
        vanishes = True
        for m in (1, 2, 3):
            mass_m = (
                2 * (sa[1] if sa[0] == m else 0)
                + 2 * (sb[1] if sb[0] == m else 0)
                + 1 * (sc[1] if sc[0] == m else 0)
            )
            if mass_m != 0:
                vanishes = False
                break
        if vanishes:
            valid_patterns += 1
            # Must force c == 0 and (a == b == 0 OR (|a| == |b| and sgn(a) == -sgn(b)))
            assert sc == (0, 0), f"Pattern {sa, sb, sc} vanished with c != 0!"
            assert sa[0] == sb[0] and sa[1] == -sb[1], (
                f"Pattern {sa, sb, sc} vanished without a + b == 0!"
            )
    assert valid_patterns == 7  # (0,0) + 3 positive magnitude labels x 2 opposite sign assignments
    print(f"  OK: All {valid_patterns} vanishing magnitude/sign patterns force c=0 and a+b=0 (contradicting a+b-c=1).")

    # Also check f_6 is NOT in F_part (Theorem/Proposition 3):
    # On S={1,2}, {1,3}, {2,3}, every zeta in C(f_6) satisfies mu_{12}+mu_{13}-mu_{23}=1,
    # so taking expectation over ANY probability measure Lambda on C(f_6) gives
    # E_Lambda[mu_{12}] + E_Lambda[mu_{13}] - E_Lambda[mu_{23}] = 1 != 0,
    # whereas Lambda^{S} == 0 for each S in {{1,2},{1,3},{2,3}} (each has f_hat(S) != 0)
    # forces E_Lambda[mu_S] = 0 for all three pairs!
    assert spec[(1, 2)] != 0 and spec[(1, 3)] != 0 and spec[(2, 3)] != 0
    # Verify our 2-point Lambda indeed fails Lambda^{{1,2}} == 0 in F_part:
    part_12 = compute_lambda_S_partite_exact([z1, z2], weights, 6, spec, (1, 2))
    assert len(part_12) > 0
    print("  OK: f_6 in F_sym \\ F_part verified.")


# ---------------------------------------------------------------------------
# Suite 4: Arity k >= 6 Padding Check (illustrating k = 7)
# ---------------------------------------------------------------------------

def eval_f7_padded(x):
    return eval_f6(x[:6])


def verify_suite_padding_k7():
    print("[Suite 4] Verifying padded k=7 predicate f_7(x, w) = f_6(x) has exact 2-point vanishing measure...")
    acc7, spec7 = fourier_spectrum_exact(eval_f7_padded, 7)
    assert len(acc7) == 48 and spec7[()] == Fraction(3, 8)
    # Confirm every nonzero Fourier coefficient is supported in {1..6} and identical to f_6
    _, spec6 = fourier_spectrum_exact(eval_f6, 6)
    for S, val in spec7.items():
        if 7 in S:
            assert val == 0, f"Unexpected nonzero coeff on {S}: {val}"
        else:
            assert val == spec6[S]
    # Construct lifted nu1_7, nu2_7 with uniform independent w in {-1,1}
    c0_7 = [x for x in acc7 if x[0] == x[1] == x[2]]
    c12_7 = [x for x in acc7 if x[0] != x[1] or x[1] != x[2]]
    assert len(c0_7) == 32 and len(c12_7) == 16
    z1_7 = moment_matrix_from_dist([(x, Fraction(1, 32)) for x in c0_7], 7)
    z2_7 = moment_matrix_from_dist([(x, Fraction(1, 16)) for x in c12_7], 7)
    for t in range(1, 8):
        rem = compute_lambda_t_exact([z1_7, z2_7], [Fraction(1, 6), Fraction(5, 6)], 7, spec7, t)
        assert len(rem) == 0, f"f_7 Lambda^({t}) failed: {rem}"
    print("  OK: Padded f_7 vanishes identically across all t=1..7 with 2-point measure.")


# ---------------------------------------------------------------------------
# Suite 5: Exact 1-Point Witnesses for Austrin-Hastad Example 8.7 and GLST+
# ---------------------------------------------------------------------------

def eval_ah_ex87(x):
    """
    Austrin-Hastad Example 8.7 (arXiv:1204.5662, journal3.tex L1526-1543):
    P(x) = 1/2 + x1/4 - x1*x4/4 - x1*x2*x3/4 - x1*x2*x3*x4/4.
    Equivalently: if x4 == +1 then (x1*x2*x3 == -1) else (x1 == +1).
    """
    x1, x2, x3, x4 = x
    val = Fraction(1, 2) + Fraction(x1, 4) - Fraction(x1 * x4, 4) - Fraction(x1 * x2 * x3, 4) - Fraction(x1 * x2 * x3 * x4, 4)
    assert val in (0, 1)
    return int(val)


def eval_glst_plus(x):
    """
    Austrin-Hastad GLST+ (arXiv:1204.5662, journal3.tex Example 8.4/8.6 L1437-1524):
    P(x1, x2, x3, x4) = GLST(x) or (x1 == x2 == x3 == x4 == +1),
    where GLST(x) = (x2 != x3) if x1 == -1 else (x2 != x4).
    """
    x1, x2, x3, x4 = x
    glst = (x2 != x3) if x1 == -1 else (x2 != x4)
    return 1 if (glst or x == (1, 1, 1, 1)) else 0


def verify_suite_ah_and_glst_plus():
    print("[Suite 5] Verifying exact 1-point vanishing witnesses on AH Example 8.7 and GLST+...")
    # --- Austrin-Hastad Example 8.7 ---
    acc_87, spec_87 = fourier_spectrum_exact(eval_ah_ex87, 4)
    assert len(acc_87) == 8
    exp_87 = {
        (): Fraction(1, 2),
        (1,): Fraction(1, 4),
        (1, 4): Fraction(-1, 4),
        (1, 2, 3): Fraction(-1, 4),
        (1, 2, 3, 4): Fraction(-1, 4),
    }
    assert {S: v for S, v in spec_87.items() if v != 0} == exp_87

    # Exact proof that 0 not in C(P_{8.7}): on all x in P_{8.7}^{-1}(1), x1 - x1*x4 - ...
    # Check directly: on all 8 accepting strings, x1 - x4 + x1*x4 == -1? Let's check exact linear separator!
    # Actually: if x4 = +1, x1*x2*x3 = -1; if x4 = -1, x1 = +1 => (1 - x4) * (1 - x1) == 0,
    # i.e. x1 + x4 - x1*x4 == +1 on ALL 8 accepting strings!
    for x in acc_87:
        x1, x2, x3, x4 = x
        assert x1 + x4 - x1 * x4 == 1, f"Separator failed for AH 8.7 at {x}"
    # Hence on any zeta in C(P_{8.7}), mu_1 + mu_4 - mu_{14} == 1 != 0, proving 0 not in C(P_{8.7})!

    # Austrin-Hastad's exact distribution: uniform on {x1*x2*x3 == -1, x4 == +1}
    supp_ah = [x for x in acc_87 if x[3] == 1 and x[0] * x[1] * x[2] == -1]
    assert len(supp_ah) == 4
    z_ah = moment_matrix_from_dist([(x, Fraction(1, 4)) for x in supp_ah], 4)
    assert z_ah[0][4] == Fraction(1)
    for i in (1, 2, 3):
        assert z_ah[0][i] == 0
    for i in range(1, 5):
        for j in range(i + 1, 5):
            assert z_ah[i][j] == 0

    # Verify delta_{z_ah} vanishes in BOTH F_sym (all t=1..4) AND F_part (all nonempty S)
    for t in range(1, 5):
        rem = compute_lambda_t_exact([z_ah], [Fraction(1)], 4, spec_87, t)
        assert len(rem) == 0, f"AH 8.7 F_sym failed at t={t}: {rem}"
    for r in range(1, 5):
        for S in itertools.combinations(range(1, 5), r):
            rem_p = compute_lambda_S_partite_exact([z_ah], [Fraction(1)], 4, spec_87, S)
            assert len(rem_p) == 0, f"AH 8.7 F_part failed at S={S}: {rem_p}"
    print("  OK: AH Example 8.7: 0 not in C(P) (via x1+x4-x1*x4=1), 1-point delta_{z_AH} vanishes in F_part and F_sym.")

    # --- Austrin-Hastad GLST+ ---
    acc_gp, spec_gp = fourier_spectrum_exact(eval_glst_plus, 4)
    assert len(acc_gp) == 9
    assert all(v != 0 for v in spec_gp.values()), "All 16 Fourier coeffs of GLST+ must be nonzero"
    assert spec_gp[(1, 4)] == Fraction(1, 16) and spec_gp[(3, 4)] == Fraction(1, 16)

    # Exact proof that 0 not in C(GLST+): check linear separator
    # Notice on all 8 assignments of GLST, x2*x3 + x2*x4 + x3*x4 == -1; on (1,1,1,1) it is +3.
    # Better: check -x1 - x2 - x3 - x4 + ... or exact separator:
    # Check: x1*x2 + x1*x3 + x1*x4? No: check 2*x2*x3 + 2*x2*x4 - x1 - x2 - x3 - x4?
    # Let's check exact inequality: on all 9 pts of GLST+, x2*x3 + x2*x4 <= 0 and equals 0 ONLY at (1,1,1,1) where x1=x2=x3=x4=1!
    # Wait: on GLST, x1=-1 => x2*x3 = -1 and x2*x4 in {-1,+1} => x2*x3 + x2*x4 <= 0;
    #                x1=+1 => x2*x4 = -1 and x2*x3 in {-1,+1} => x2*x3 + x2*x4 <= 0;
    # Wait: at (1,1,1,1), x2*x3 = +1, x2*x4 = +1 => x2*x3 + x2*x4 = +2!
    # Let's verify exact separator: 3*(x2*x3 + x2*x4 + x3*x4) - 2*(x1 + x2 + x3 + x4) <= -1?
    # Check: on (1,1,1,1): 3*3 - 2*4 = +1 (fails!). Try (x2*x3 + x2*x4 + x3*x4) - (x1 + x2 + x3 + x4):
    # On (1,1,1,1): 3 - 4 = -1!
    # On GLST: x2*x3 + x2*x4 + x3*x4 == -1 always; what is max of -(x1+x2+x3+x4)? At (-1,-1,1,-1) it is +2, giving -1+2=+1.
    # Let's check exact separator for 0 not in C(GLST+): x2*x3 + x2*x4 - x1*x2*x3? No, linear in first+second moments!
    # Check: on GLST+, for every x in GLST+^{-1}(1):
    #   x2*x3 + x2*x4 + x3*x4 = -1 on GLST, +3 on (1,1,1,1).
    #   Wait: on GLST, x1 = -1 => x2+x3 = 0; x1 = +1 => x2+x4 = 0!
    #   So on ALL 8 pts of GLST: (1-x1)(x2+x3) + (1+x1)(x2+x4) = 0,
    #   i.e. 2*x2 + x3 + x4 - x1*x3 + x1*x4 == 0 on ALL 8 pts of GLST!
    #   And on (1,1,1,1): 2 + 1 + 1 - 1 + 1 = +4!
    #   Now combine with x2*x3 + x2*x4 + x3*x4 (-1 on GLST, +3 on (1,1,1,1))!!
    #   Take S(x) := (x2*x3 + x2*x4 + x3*x4) - (2*x2 + x3 + x4 - x1*x3 + x1*x4):
    #     - On ALL 8 pts of GLST: (-1) - 0 = -1!!
    #     - On (1,1,1,1): (+3) - (+4) = -1!!
    #   OH! IT IS AN EXACT HYPERPLANE S(x) == -1 ON ALL 9 ACCEPTING ASSIGNMENTS OF GLST+!!
    for x in acc_gp:
        x1, x2, x3, x4 = x
        s_val = (x2 * x3 + x2 * x4 + x3 * x4) - (2 * x2 + x3 + x4 - x1 * x3 + x1 * x4)
        assert s_val == -1, f"GLST+ hyperplane failed at {x}: {s_val}"

    # Explicit 1-point witness distribution nu* on GLST+
    nu_gp = [
        ((-1, -1, 1, -1), Fraction(1, 4)),
        ((-1, 1, -1, -1), Fraction(1, 8)),
        ((-1, 1, -1, 1), Fraction(1, 8)),
        ((1, -1, -1, 1), Fraction(1, 4)),
        ((1, 1, 1, -1), Fraction(1, 8)),
        ((1, 1, 1, 1), Fraction(1, 8)),
    ]
    for x, _ in nu_gp:
        assert eval_glst_plus(x) == 1
    z_gp = moment_matrix_from_dist(nu_gp, 4)
    for i in range(1, 5):
        assert z_gp[0][i] == 0
    assert z_gp[1][2] == 0 and z_gp[1][3] == 0 and z_gp[1][4] == Fraction(1, 2)
    assert z_gp[2][3] == 0 and z_gp[2][4] == 0 and z_gp[3][4] == Fraction(-1, 2)

    for t in range(1, 5):
        rem = compute_lambda_t_exact([z_gp], [Fraction(1)], 4, spec_gp, t)
        assert len(rem) == 0, f"GLST+ 1-point witness failed at t={t}: {rem}"
    print("  OK: GLST+: 0 not in C(GLST+) (exact hyperplane = -1 on all 9 pts), 1-point delta_{z*} vanishes across t=1..4.")


def _prod(iterable):
    res = 1
    for v in iterable:
        res *= v
    return res


def main():
    verify_suite_f6()
    verify_suite_padding_k7()
    verify_suite_ah_and_glst_plus()
    print("PASS")


if __name__ == "__main__":
    main()
