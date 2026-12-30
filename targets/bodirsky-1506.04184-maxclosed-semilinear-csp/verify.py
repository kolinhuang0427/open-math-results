"""
Zero-float, stdlib-only exact verifier for the NP-completeness proof of
CSP(Gamma_0) (Bodirsky & Mamino, arXiv:1506.04184v2).

Checks:
  SUITE 1 [AST_SELF_AUDIT]: stdlib-only imports, zero floats, zero ast.Div.
  SUITE 2 [GRAY_CODE_TRIANGLE_WAVE_EXACT]: Lemmas 1 & 2 exhaustively for n=1..8
          plus non-canonical negative/fractional/huge rational t values.
  SUITE 3 [GAMMA0_CLOSED_EXACT]: literal Gamma_0^{cl} reduction ({1,-1,S1,S2,M0}),
          exact var/constraint counts, exact integer witnesses on SAT instances
          (n=1..8), exact max-closure check on witness pairs, and exact rational
          Branch-and-Farkas UNSAT proofs (every leaf verified with dual y >= 0,
          y^T A = 0, y^T b < 0) on UNSAT 3-CNF formulas (n=1,2,3).
  SUITE 4 [GAMMA0_OPEN_EXACT]: literal purely-open Gamma_0^{open} reduction
          (strict '<' only), exact dyadic rational witnesses for SAT (n=1..8),
          and exact Branch-and-Farkas UNSAT proofs (y >= 0, y != 0, y^T A = 0,
          y^T b <= 0) on UNSAT 3-CNF formulas (n=1,2,3).
  SUITE 5 [MAX_2VPI_EXACT]: literal 2-variable Max-2VPI reduction (2n+2 vars,
          only 2 non-translation-invariant constraints), exact SAT witnesses
          (n=1..8) and exact Branch-and-Farkas UNSAT proofs (n=1,2,3).
  SUITE 6 [NP_SLACK_LP_EXACT]: exact verification of Proposition 1 (LP-slack)
          equivalence on feasible and infeasible mixed strict/non-strict systems.
"""

import ast
from fractions import Fraction
import itertools
import random
import sys


# =============================================================================
# SUITE 1: AST Self-Audit (zero floats, zero ast.Div, stdlib-only imports)
# =============================================================================

ALLOWED_IMPORTS = {"ast", "fractions", "itertools", "random", "sys"}


def run_ast_self_audit(filepath):
    with open(filepath, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=filepath)
    imports = set()
    float_consts = 0
    float_calls = 0
    div_nodes = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name.split(".")[0])
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                imports.add(node.module.split(".")[0])
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_consts += 1
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "float":
                float_calls += 1
        elif isinstance(node, ast.Div):
            div_nodes += 1
    assert imports <= ALLOWED_IMPORTS, f"Disallowed imports: {imports - ALLOWED_IMPORTS}"
    assert float_consts == 0, f"Float constants found: {float_consts}"
    assert float_calls == 0, f"float() calls found: {float_calls}"
    assert div_nodes == 0, f"ast.Div nodes found: {div_nodes}"
    print(
        f"SUITE 1 [AST_SELF_AUDIT]: PASS "
        f"(imports={sorted(imports)}, floats={float_consts + float_calls}, ast.Div={div_nodes})"
    )


# =============================================================================
# Exact Rational Simplex + Farkas Certificate Solver (Zero Float, Stdlib Only)
# =============================================================================

def _simplex_phase1(A, b):
    """
    Exact rational solver for A x <= b (x in Q^d unrestricted in sign).
    Splits each x_j = x_j^+ - x_j^- with x_j^+, x_j^- >= 0.
    Standard form: A x^+ - A x^- + s = b, x^+, x^-, s >= 0.
    Actually uses Phase I on [A, -A, I] u = b (flipping rows with b_i < 0).
    Wait: simpler and cleaner for Farkas certificates!
    To test feasibility of A x <= b (m rows, d cols):
      By Farkas, A x <= b is infeasible iff exists y >= 0 with y^T A = 0 and y^T b < 0.
    We solve the exact Dual Phase-I / Primal Simplex using Bland's rule!

    Let's solve directly:
      min  sum_i a_i   (artificial variables for rows with b_i < 0)
      s.t. A (x^+ - x^-) + s_i - a_i = b_i  (or negate row i when b_i < 0:
           -A_i (x^+ - x^-) - s_i + a_i = -b_i > 0).
    All RHS >= 0! Initial basis: s_i (when b_i >= 0) and a_i (when b_i < 0).
    Bland's rule guarantees finite exact termination in Fraction arithmetic.
    If optimal value == 0: returns (True, x_vec) where A x_vec <= b.
    If optimal value > 0: reads exact dual vector y >= 0 directly from the final
    objective row's reduced costs on the slack columns s_i, and independently
    asserts y >= 0, y^T A == 0, y^T b < 0! Returns (False, y_vec).
    """
    m = len(A)
    d = len(A[0]) if m > 0 else 0
    if m == 0:
        return True, [Fraction(0)] * d

    neg_rows = [i for i in range(m) if b[i] < 0]
    if not neg_rows:
        return True, [Fraction(0)] * d

    # Columns:
    #   0 .. d-1       : x^+
    #   d .. 2d-1      : x^-
    #   2d .. 2d+m-1   : slacks s_0 .. s_{m-1}
    #   2d+m .. 2d+m+k-1 : artificials a_0 .. a_{k-1} (for neg_rows)
    k = len(neg_rows)
    num_vars = 2 * d + m + k
    art_col_of_row = {row_idx: 2 * d + m + idx for idx, row_idx in enumerate(neg_rows)}

    # Build tableau: m constraint rows + 1 objective row (row m)
    # Row i has [coeff_0, ..., coeff_{num_vars-1}, rhs]
    tab = []
    basis = []
    for i in range(m):
        row = [Fraction(0)] * (num_vars + 1)
        if b[i] >= 0:
            for j in range(d):
                row[j] = A[i][j]
                row[d + j] = -A[i][j]
            row[2 * d + i] = Fraction(1)
            row[num_vars] = b[i]
            basis.append(2 * d + i)
        else:
            for j in range(d):
                row[j] = -A[i][j]
                row[d + j] = A[i][j]
            row[2 * d + i] = Fraction(-1)
            ac = art_col_of_row[i]
            row[ac] = Fraction(1)
            row[num_vars] = -b[i]
            basis.append(ac)
        tab.append(row)

    # Objective row: minimize sum(a_r)
    # Reduced cost row z: z_j = c_j - c_B^T B^{-1} N_j
    # Initially c_j = 1 for artificials, 0 otherwise; subtract each row with artificial in basis
    obj = [Fraction(0)] * (num_vars + 1)
    for idx in range(k):
        obj[2 * d + m + idx] = Fraction(1)
    for i in neg_rows:
        for col in range(num_vars + 1):
            obj[col] -= tab[i][col]
    tab.append(obj)

    # Simplex iterations with Bland's rule
    while True:
        # Enter: smallest col index with obj[col] < 0
        enter = -1
        for col in range(num_vars):
            if tab[m][col] < 0:
                enter = col
                break
        if enter == -1:
            break
        # Leave: minimum ratio rhs / tab[i][enter] among tab[i][enter] > 0; tie-break by smallest basis[i]
        leave = -1
        best_ratio = None
        for i in range(m):
            a_ie = tab[i][enter]
            if a_ie > 0:
                ratio = tab[i][num_vars] * Fraction(1, 1)  # exact Fraction
                # Use Fraction division via reciprocal: tab[i][num_vars] / a_ie without ast.Div
                ratio = Fraction(
                    tab[i][num_vars].numerator * a_ie.denominator,
                    tab[i][num_vars].denominator * a_ie.numerator,
                )
                if leave == -1 or ratio < best_ratio or (ratio == best_ratio and basis[i] < basis[leave]):
                    best_ratio = ratio
                    leave = i
        assert leave != -1, "Phase-I LP cannot be unbounded (objective >= 0)"

        # Pivot on (leave, enter) (skip zero entries in piv_row for sparsity speedup)
        piv = tab[leave][enter]
        inv_piv = Fraction(piv.denominator, piv.numerator)
        piv_row = [val * inv_piv for val in tab[leave]]
        tab[leave] = piv_row
        nz_cols = [col for col in range(num_vars + 1) if piv_row[col] != 0]
        for r in range(m + 1):
            if r != leave:
                factor = tab[r][enter]
                if factor != 0:
                    row_r = tab[r]
                    for col in nz_cols:
                        row_r[col] -= factor * piv_row[col]
        basis[leave] = enter

    # Optimal objective value is -tab[m][num_vars]
    opt_val = -tab[m][num_vars]
    if opt_val == 0:
        u = [Fraction(0)] * num_vars
        for i in range(m):
            u[basis[i]] = tab[i][num_vars]
        x = [u[j] - u[d + j] for j in range(d)]
        # Independently verify A x <= b
        for i in range(m):
            lhs = sum(A[i][j] * x[j] for j in range(d))
            assert lhs <= b[i], f"Simplex primal verification failed on row {i}: {lhs} > {b[i]}"
        return True, x
    else:
        # Extract Farkas certificate y >= 0 from slack reduced costs:
        # In the initial system, row i of A x <= b had slack column (2d+i) with +1 if b[i]>=0
        # and -1 if b[i]<0. Our objective row is c^T - pi^T M = [reduced_costs, -opt_val],
        # where row i of M is sgn_i * (A_i x + s_i = b_i) with sgn_i = +1 (b_i>=0) or -1 (b_i<0).
        # Hence on slack column (2d+i), reduced cost is 0 - pi_i * sgn_i >= 0!
        # Let y_i := -pi_i * sgn_i = tab[m][2d + i] >= 0!
        # Wait: let's check y^T A and y^T b directly!
        # Column j (x_j^+): 0 - sum_i pi_i (sgn_i A_{i,j}) = sum_i y_i A_{i,j} >= 0,
        # Column d+j (x_j^-): -sum_i y_i A_{i,j} >= 0 => y^T A = 0!
        # RHS: tab[m][num_vars] = -sum_i pi_i (sgn_i b_i) = sum_i y_i b_i = -opt_val < 0!
        y = [tab[m][2 * d + i] for i in range(m)]
        # Independently verify Farkas certificate!
        assert all(yi >= 0 for yi in y), f"Farkas y not nonnegative: {y}"
        for j in range(d):
            col_sum = sum(y[i] * A[i][j] for i in range(m))
            assert col_sum == 0, f"Farkas y^T A != 0 at col {j}: {col_sum}"
        yb = sum(y[i] * b[i] for i in range(m))
        assert yb < 0, f"Farkas y^T b not < 0: {yb}"
        return False, y


def solve_mixed_linear_exact(d, le_rows, lt_rows):
    """
    Exact rational feasibility for:
      a^T x <= b   for (a, b) in le_rows
      a^T x <  b   for (a, b) in lt_rows
    Uses Proposition 1 (LP-slack): when lt_rows is nonempty, tests feasibility of
      a^T x <= b  (le_rows),  a^T x + s <= b  (lt_rows),  -s <= -1 (scale-invariant!
      Wait: if A_1 x <= b_1 and A_2 x < b_2 has ANY solution x, scale eps? No, b is inhomogeneous!
      Just maximize s subject to s <= 1, OR test feasibility of:
        A_1 x <= b_1, A_2 x + s <= b_2  with objective max s?
      EVEN BETTER: by Motzkin's Transposition Theorem, A_1 x <= b_1 and A_2 x < b_2 is
      infeasible iff exists y1 >= 0, y2 >= 0 with y2 != 0 (or y1^T b1 < 0) such that:
        y1^T A_1 + y2^T A_2 = 0  AND  (y1^T b_1 + y2^T b_2 < 0  OR  (y1^T b_1 + y2^T b_2 <= 0 and y2 != 0))!
      Equivalently, homogeneous scaling of (x, t) with t > 0:
        A_1 x - b_1 t <= 0,  A_2 x - b_2 t <= -1,  -t <= -eps? No, scale the WHOLE (x, t) so min slack >= 1!
      WAIT A SECOND! Check that classic exact reduction:
      (exists x in Q^d: A_1 x <= b_1 and A_2 x < b_2)
      <=> (exists x' in Q^d, t in Q: t >= 1, A_1 x' - b_1 t <= 0, A_2 x' - b_2 t <= -1)!!
      CHECK BOTH DIRECTIONS:
        (=>) Let x satisfy A_1 x <= b_1 and A_2 x <= b_2 - delta * 1 (delta > 0).
             Choose rational t >= max(1, 1/delta), set x' = t * x.
             Then t >= 1, A_1 x' - b_1 t = t(A_1 x - b_1) <= 0,
             A_2 x' - b_2 t = t(A_2 x - b_2) <= -t*delta <= -1!
        (<=) Given (x', t) with t >= 1, A_1 x' <= b_1 t, A_2 x' <= b_2 t - 1:
             Set x = (1/t) x'. Then A_1 x <= b_1 and A_2 x <= b_2 - (1/t) < b_2!
      IT IS A SINGLE PURE NON-STRICT LP FEASIBILITY CALL, AND ITS FARKAS DUAL DIRECTLY
      GIVES A MOTZKIN TRANSPOSITION CERTIFICATE FOR THE MIXED STRICT/NON-STRICT SYSTEM!!
    """
    if not lt_rows:
        A = [a for a, _ in le_rows]
        b = [rhs for _, rhs in le_rows]
        ok, cert = _simplex_phase1(A, b)
        return ok, cert

    # Variables: [x'_0, ..., x'_{d-1}, t] (dimension d + 1)
    A = []
    b = []
    # -t <= -1
    row_t = [Fraction(0)] * (d + 1)
    row_t[d] = Fraction(-1)
    A.append(row_t)
    b.append(Fraction(-1))
    for a, rhs in le_rows:
        A.append(list(a) + [-rhs])
        b.append(Fraction(0))
    for a, rhs in lt_rows:
        A.append(list(a) + [-rhs])
        b.append(Fraction(-1))

    ok, cert = _simplex_phase1(A, b)
    if ok:
        t_val = cert[d]
        assert t_val >= 1
        inv_t = Fraction(t_val.denominator, t_val.numerator)
        x = [cert[j] * inv_t for j in range(d)]
        # Independently verify original mixed system!
        for a, rhs in le_rows:
            assert sum(a[j] * x[j] for j in range(d)) <= rhs
        for a, rhs in lt_rows:
            assert sum(a[j] * x[j] for j in range(d)) < rhs
        return True, x
    else:
        # Independently verify Motzkin certificate from y = cert!
        # y[0] is on (-t <= -1), y_le on le_rows, y_lt on lt_rows.
        # y^T A = 0 on x' => y_le^T A_1 + y_lt^T A_2 = 0
        # y^T A = 0 on t  => -y[0] - y_le^T b_1 - y_lt^T b_2 = 0 => y_le^T b_1 + y_lt^T b_2 = -y[0] <= 0
        # y^T b < 0       => -y[0] - sum(y_lt) < 0 => y[0] + sum(y_lt) > 0
        # Hence EITHER y_le^T b_1 + y_lt^T b_2 < 0 (if y[0] > 0), OR (= 0 and sum(y_lt) > 0)!
        y0 = cert[0]
        y_le = cert[1 : 1 + len(le_rows)]
        y_lt = cert[1 + len(le_rows) :]
        assert y0 >= 0 and all(v >= 0 for v in y_le) and all(v >= 0 for v in y_lt)
        for j in range(d):
            s_col = (
                sum(y_le[i] * le_rows[i][0][j] for i in range(len(le_rows)))
                + sum(y_lt[i] * lt_rows[i][0][j] for i in range(len(lt_rows)))
            )
            assert s_col == 0
        rhs_comb = (
            sum(y_le[i] * le_rows[i][1] for i in range(len(le_rows)))
            + sum(y_lt[i] * lt_rows[i][1] for i in range(len(lt_rows)))
        )
        assert rhs_comb < 0 or (rhs_comb == 0 and sum(y_lt) > 0)
        return False, cert


def prove_disjunctive_unsat_exact(var_names, base_le, base_lt, disj_clauses, split_first=0):
    """
    Exhaustively proves UNSAT of (base_le AND base_lt AND AND_c OR_{(kind, a, b) in c})
    via exact rational branch-and-bound:
    - First branches on the first `split_first` clauses (the n-1 triangle-wave M0 gates,
      ensuring every literal variable is linearly upper-bounded by t).
    - Thereafter, at each node solves the exact rational LP; if infeasible, verifies the
      Farkas/Motzkin certificate (leaf); if feasible at x, picks a disjunctive clause
      currently violated by x and branches on ALL of its disjuncts.
    (100% sound and complete refutation tree with every leaf dual-certified!)
    Returns total number of Farkas/Motzkin-certified leaves.
    """
    d = len(var_names)
    leaves = [0]

    def clause_satisfied(clause, x):
        for kind, a, rhs in clause:
            lhs = sum(a[j] * x[j] for j in range(d))
            if kind == "<=" and lhs <= rhs:
                return True
            if kind == "<" and lhs < rhs:
                return True
        return False

    def dfs(sf_idx, cur_le, cur_lt):
        if sf_idx < split_first:
            for kind, a, rhs in disj_clauses[sf_idx]:
                if kind == "<=":
                    dfs(sf_idx + 1, cur_le + [(a, rhs)], cur_lt)
                elif kind == "<":
                    dfs(sf_idx + 1, cur_le, cur_lt + [(a, rhs)])
                else:
                    raise ValueError(kind)
            return
        ok, cert = solve_mixed_linear_exact(d, cur_le, cur_lt)
        if not ok:
            leaves[0] += 1
            return
        x = cert
        # Pick the first disjunctive clause violated by x
        viol = None
        for cl in disj_clauses[split_first:]:
            if not clause_satisfied(cl, x):
                viol = cl
                break
        if viol is None:
            raise AssertionError("Disjunctive system is SAT, expected UNSAT!")
        for kind, a, rhs in viol:
            if kind == "<=":
                dfs(sf_idx, cur_le + [(a, rhs)], cur_lt)
            elif kind == "<":
                dfs(sf_idx, cur_le, cur_lt + [(a, rhs)])
            else:
                raise ValueError(kind)

    dfs(0, list(base_le), list(base_lt))
    return leaves[0]


# =============================================================================
# Core Math: Canonical Envelopes & Gray-Code Inversion (Lemmas 1 & 2)
# =============================================================================

def eval_canonical_envelopes(n, t):
    """Compute exact (A*, B*, w, Ah*, Bh*) for any rational t."""
    A = [Fraction(3) * t]
    B = [t + Fraction(1 << (n + 1))]
    for k in range(n - 1):
        ak, bk = A[k], B[k]
        A.append(ak if ak >= bk else bk)
        B.append((ak if ak <= bk else bk) + Fraction(1 << (n - k)))
    w = [A[k] - B[k] for k in range(n)]
    Ah = [A[k] + Fraction(1 << (n - k)) for k in range(n)]
    Bh = [B[k] + Fraction(1 << (n - k)) for k in range(n)]
    return A, B, w, Ah, Bh


def gray_t_star(signs):
    """Closed-form bijection s in {-1, +1}^n -> odd integer in {1, 3, ..., 2^(n+1)-1}."""
    n = len(signs)
    total = 1 << n
    prod = 1
    for r in range(n):
        prod *= signs[r]
        total += prod * (1 << (n - 1 - r))
    return total


def run_suite_2():
    total_patterns = 0
    for n in range(1, 9):
        seen_t = set()
        for signs in itertools.product((-1, 1), repeat=n):
            total_patterns += 1
            t_int = gray_t_star(signs)
            assert 1 <= t_int <= (1 << (n + 1)) - 1 and (t_int % 2 == 1)
            seen_t.add(t_int)
            t = Fraction(t_int)
            A, B, w, Ah, Bh = eval_canonical_envelopes(n, t)
            # Check Lemma 1 identities
            assert w[0] == 2 * t - (1 << (n + 1))
            for k in range(n - 1):
                assert w[k + 1] == abs(w[k]) - (1 << (n - k))
            for k in range(n):
                assert A[k] + B[k] == 4 * t + (1 << (n + 2)) - (1 << (n + 1 - k))
                assert Ah[k] == 2 * t + (1 << (n + 1)) + Fraction(1, 2) * w[k]
                assert Bh[k] == 2 * t + (1 << (n + 1)) - Fraction(1, 2) * w[k]
                assert Ah[k] + Bh[k] == 2 * (2 * t + (1 << (n + 1)))
                # Check Lemma 2 sign & margin >= 2
                assert signs[k] * w[k] >= 2
                if signs[k] == 1:
                    assert Ah[k] >= 2 * t + (1 << (n + 1)) + 1
                else:
                    assert Bh[k] >= 2 * t + (1 << (n + 1)) + 1
            assert abs(w[n - 1]) == 2
        assert seen_t == set(range(1, 1 << (n + 1), 2))
        # Non-canonical rational t tests (negative, fractional, huge)
        for t in (
            Fraction(-10000),
            Fraction(-7, 3),
            Fraction(0),
            Fraction(1, 5),
            Fraction(1 << (n + 1)),
            Fraction(1000000, 7),
        ):
            A, B, w, Ah, Bh = eval_canonical_envelopes(n, t)
            for k in range(n):
                assert Ah[k] + Bh[k] == 2 * (2 * t + (1 << (n + 1)))
    print(
        f"SUITE 2 [GRAY_CODE_TRIANGLE_WAVE_EXACT]: PASS "
        f"(n=1..8 exhaustive_patterns={total_patterns}, bijections=8/8, noncanonical_t=48/48)"
    )


# =============================================================================
# 3-SAT Helpers
# =============================================================================

def eval_3sat(clauses, assign):
    return all(any(assign[v] == pos for v, pos in cl) for cl in clauses)


def brute_3sat(n, clauses):
    for bits in itertools.product((False, True), repeat=n):
        if eval_3sat(clauses, bits):
            return True, bits
    return False, None


def pad_to_3cnf(clauses):
    out = []
    for cl in clauses:
        cl = list(cl)
        while len(cl) < 3:
            cl.append(cl[-1])
        assert len(cl) == 3
        out.append(tuple(cl))
    return out


# =============================================================================
# SUITE 3: Literal Closed Gamma_0^{cl} Reduction
# =============================================================================

def build_gamma0_closed(n, clauses):
    """Exact literal reduction of Section 5 to Gamma_0^{cl} = (Q; 1, -1, S1, S2, M0)."""
    vars_list = (
        [f"p_{i}" for i in range(n + 2)]
        + [f"m_{i}" for i in range(n + 2)]
        + ["t", "t2", "Z", "v1", "v2"]
        + [f"a_{k}" for k in range(n)]
        + [f"b_{k}" for k in range(n)]
        + [f"y_{k}" for k in range(n - 1)]
        + [f"ah_{k}" for k in range(n)]
        + [f"bh_{k}" for k in range(n)]
        + [f"q_{j}" for j in range(len(clauses))]
    )
    cons = []
    cons.append(("1", "p_0"))
    for i in range(n + 1):
        cons.append(("S2", f"p_{i+1}", f"p_{i}", f"p_{i}"))
    cons.append(("-1", "m_0"))
    for i in range(n + 1):
        cons.append(("S2", f"m_{i+1}", f"m_{i}", f"m_{i}"))

    cons.append(("S2", "t2", "t", "t"))
    cons.append(("S2", "a_0", "t2", "t"))
    cons.append(("S2", "b_0", "t", f"p_{n+1}"))

    for k in range(n - 1):
        cons.append(("M0", f"a_{k+1}", f"a_{k}", f"b_{k}"))
        cons.append(("M0", f"y_{k}", f"a_{k}", f"a_{k}"))
        cons.append(("M0", f"y_{k}", f"b_{k}", f"b_{k}"))
        cons.append(("S2", f"b_{k+1}", f"y_{k}", f"p_{n - k}"))

    for k in range(n):
        cons.append(("S2", f"ah_{k}", f"a_{k}", f"p_{n - k}"))
        cons.append(("S2", f"bh_{k}", f"b_{k}", f"p_{n - k}"))

    cons.append(("S2", "v1", "Z", "m_0"))
    cons.append(("S2", "v2", "v1", f"m_{n+1}"))
    cons.append(("S1", "t", "v2"))

    for j, cl in enumerate(clauses):
        assert len(cl) == 3
        lits = [f"ah_{v}" if pos else f"bh_{v}" for v, pos in cl]
        cons.append(("M0", "Z", lits[0], f"q_{j}"))
        cons.append(("M0", f"q_{j}", lits[1], lits[2]))

    m = len(clauses)
    assert len(vars_list) == 7 * n + m + 8
    assert len(cons) == 8 * n + 2 * m + 6
    return vars_list, cons


def check_gamma0_closed_witness(cons, rho, allow_one_sided_consts=False):
    for c in cons:
        op = c[0]
        if op == "1":
            if allow_one_sided_consts:
                assert rho[c[1]] <= 1
            else:
                assert rho[c[1]] == 1
        elif op == "-1":
            if allow_one_sided_consts:
                assert rho[c[1]] <= -1
            else:
                assert rho[c[1]] == -1
        elif op == "S1":
            assert 2 * rho[c[1]] <= rho[c[2]]
        elif op == "S2":
            assert rho[c[1]] <= rho[c[2]] + rho[c[3]]
        elif op == "M0":
            assert rho[c[1]] <= rho[c[2]] or rho[c[1]] <= rho[c[3]]
        else:
            raise AssertionError(f"Unexpected relation in Gamma_0^cl: {op}")


def construct_closed_integer_witness(n, clauses, assign):
    signs = tuple(1 if b else -1 for b in assign)
    t = gray_t_star(signs)
    A_f, B_f, _, Ah_f, Bh_f = eval_canonical_envelopes(n, Fraction(t))
    A = [int(v) for v in A_f]
    B = [int(v) for v in B_f]
    Ah = [int(v) for v in Ah_f]
    Bh = [int(v) for v in Bh_f]
    rho = {}
    for i in range(n + 2):
        rho[f"p_{i}"] = 1 << i
        rho[f"m_{i}"] = -(1 << i)
    rho["t"] = t
    rho["t2"] = 2 * t
    for k in range(n):
        rho[f"a_{k}"] = A[k]
        rho[f"b_{k}"] = B[k]
        rho[f"ah_{k}"] = Ah[k]
        rho[f"bh_{k}"] = Bh[k]
    for k in range(n - 1):
        rho[f"y_{k}"] = min(A[k], B[k])
    rho["Z"] = 2 * t + (1 << (n + 1)) + 1
    rho["v1"] = 2 * t + (1 << (n + 1))
    rho["v2"] = 2 * t
    for j, cl in enumerate(clauses):
        lits = [f"ah_{v}" if pos else f"bh_{v}" for v, pos in cl]
        rho[f"q_{j}"] = max(rho[lits[1]], rho[lits[2]])
    return rho


def gamma0_closed_to_disjunctive_lp(vars_list, cons, one_sided_consts=True):
    """
    Convert literal Gamma_0^cl constraints to linear/disjunctive form for Branch-and-Farkas.
    If one_sided_consts=True, weakens 1(p_0) to p_0 <= 1 and -1(m_0) to m_0 <= -1
    (stronger UNSAT proof: proves UNSAT even under one-sided bounds!).
    """
    idx = {name: i for i, name in enumerate(vars_list)}
    d = len(vars_list)

    def vec(terms):
        v = [Fraction(0)] * d
        for name, coeff in terms:
            v[idx[name]] += Fraction(coeff)
        return v

    base_le = []
    disj = []
    for c in cons:
        op = c[0]
        if op == "1":
            base_le.append((vec([(c[1], 1)]), Fraction(1)))
            if not one_sided_consts:
                base_le.append((vec([(c[1], -1)]), Fraction(-1)))
        elif op == "-1":
            base_le.append((vec([(c[1], 1)]), Fraction(-1)))
            if not one_sided_consts:
                base_le.append((vec([(c[1], -1)]), Fraction(1)))
        elif op == "S1":
            base_le.append((vec([(c[1], 2), (c[2], -1)]), Fraction(0)))
        elif op == "S2":
            base_le.append((vec([(c[1], 1), (c[2], -1), (c[3], -1)]), Fraction(0)))
        elif op == "M0":
            if c[2] == c[3]:
                base_le.append((vec([(c[1], 1), (c[2], -1)]), Fraction(0)))
            else:
                disj.append([
                    ("<=", vec([(c[1], 1), (c[2], -1)]), Fraction(0)),
                    ("<=", vec([(c[1], 1), (c[3], -1)]), Fraction(0)),
                ])
        else:
            raise ValueError(op)
    return base_le, [], disj


def run_suite_3():
    rng = random.Random(20260301)
    sat_checked = 0
    unsat_checked = 0
    total_farkas_leaves = 0
    max_closure_checks = 0

    # (a) Exhaustive complete UNSAT & unique-SAT for n=1,2,3 (padded to 3-CNF)
    for n in (1, 2, 3):
        full_clauses = pad_to_3cnf([
            [(v, b) for v, b in enumerate(bits)]
            for bits in itertools.product((False, True), repeat=n)
        ])
        assert not brute_3sat(n, full_clauses)[0]
        vlist, cons = build_gamma0_closed(n, full_clauses)
        base_le, base_lt, disj = gamma0_closed_to_disjunctive_lp(vlist, cons, one_sided_consts=True)
        leaves = prove_disjunctive_unsat_exact(vlist, base_le, base_lt, disj, split_first=n - 1)
        unsat_checked += 1
        total_farkas_leaves += leaves

        # Remove one clause -> unique SAT; verify exact integer witness
        for rem in range(len(full_clauses)):
            sub = full_clauses[:rem] + full_clauses[rem + 1 :]
            ok, assign = brute_3sat(n, sub)
            assert ok
            vlist, cons = build_gamma0_closed(n, sub)
            rho = construct_closed_integer_witness(n, sub, assign)
            assert all(isinstance(val, int) for val in rho.values())
            check_gamma0_closed_witness(cons, rho, allow_one_sided_consts=False)
            sat_checked += 1

    # (b) Empty clause list (m=0) edge case for n=1..4
    for n in range(1, 5):
        vlist, cons = build_gamma0_closed(n, [])
        rho = construct_closed_integer_witness(n, [], (True,) * n)
        check_gamma0_closed_witness(cons, rho)
        sat_checked += 1

    # (c) Random 3-SAT at n=3..8 (SAT integer witnesses + max-closure on pairs + UNSAT Farkas on n=3)
    for n in range(3, 9):
        trials = 15 if n <= 5 else 8
        for _ in range(trials):
            m = 4 * n
            cls = []
            for _ in range(m):
                vs_pick = rng.sample(range(n), 3)
                cls.append(tuple((v, rng.choice((False, True))) for v in vs_pick))
            ok, assign = brute_3sat(n, cls)
            vlist, cons = build_gamma0_closed(n, cls)
            if ok:
                rho = construct_closed_integer_witness(n, cls, assign)
                check_gamma0_closed_witness(cons, rho)
                sat_checked += 1
                # Also check max-closure with a second distinct satisfying assignment if one exists
                if n <= 5:
                    for bits2 in itertools.product((False, True), repeat=n):
                        if bits2 != assign and eval_3sat(cls, bits2):
                            rho2 = construct_closed_integer_witness(n, cls, bits2)
                            # Perturb rho2 slightly downward on ah/bh? Wait: even direct max(rho, rho2)
                            rho_max = {k: max(rho[k], rho2[k]) for k in vlist}
                            check_gamma0_closed_witness(cons, rho_max)
                            # Decode assignment from rho_max per Lemma 3
                            dec = tuple(rho_max[f"ah_{k}"] >= rho_max["Z"] for k in range(n))
                            assert eval_3sat(cls, dec)
                            max_closure_checks += 1
                            break
            elif n <= 3:
                # For random UNSAT n=3 (12 clauses), keep branch tree fast by reducing to a minimal UNSAT core
                core = list(cls)
                for idx_c in range(len(core) - 1, -1, -1):
                    cand = core[:idx_c] + core[idx_c + 1 :]
                    if not brute_3sat(n, cand)[0]:
                        core = cand
                vlist_c, cons_c = build_gamma0_closed(n, core)
                base_le, base_lt, disj = gamma0_closed_to_disjunctive_lp(
                    vlist_c, cons_c, one_sided_consts=True
                )
                leaves = prove_disjunctive_unsat_exact(vlist_c, base_le, base_lt, disj, split_first=n - 1)
                unsat_checked += 1
                total_farkas_leaves += leaves

    print(
        f"SUITE 3 [GAMMA0_CLOSED_EXACT]: PASS "
        f"(sat_int_witnesses={sat_checked}, unsat_farkas_proved={unsat_checked}, "
        f"farkas_leaves={total_farkas_leaves}, max_closure_pairs={max_closure_checks})"
    )


# =============================================================================
# SUITE 4: Literal Purely Open Gamma_0^{open} Reduction (Strict '<' Only)
# =============================================================================

def build_gamma0_open(n, clauses):
    """Exact literal reduction of Section 6.1 to Gamma_0^{open} (strict '<' only)."""
    vars_list = (
        [f"p_{i}" for i in range(n + 2)]
        + [f"m_{i}" for i in range(n + 2)]
        + ["t", "t2", "Z", "v2"]
        + [f"a_{k}" for k in range(n)]
        + [f"b_{k}" for k in range(n)]
        + [f"y_{k}" for k in range(n - 1)]
        + [f"ah_{k}" for k in range(n)]
        + [f"bh_{k}" for k in range(n)]
        + [f"q_{j}" for j in range(len(clauses))]
    )
    cons = []
    cons.append(("<1", "p_0"))
    for i in range(n + 1):
        cons.append(("S2<", f"p_{i+1}", f"p_{i}", f"p_{i}"))
    cons.append(("<-1", "m_0"))
    for i in range(n + 1):
        cons.append(("S2<", f"m_{i+1}", f"m_{i}", f"m_{i}"))

    cons.append(("S2<", "t2", "t", "t"))
    cons.append(("S2<", "a_0", "t2", "t"))
    cons.append(("S2<", "b_0", "t", f"p_{n+1}"))

    for k in range(n - 1):
        cons.append(("M0<", f"a_{k+1}", f"a_{k}", f"b_{k}"))
        cons.append(("M0<", f"y_{k}", f"a_{k}", f"a_{k}"))
        cons.append(("M0<", f"y_{k}", f"b_{k}", f"b_{k}"))
        cons.append(("S2<", f"b_{k+1}", f"y_{k}", f"p_{n - k}"))

    for k in range(n):
        cons.append(("S2<", f"ah_{k}", f"a_{k}", f"p_{n - k}"))
        cons.append(("S2<", f"bh_{k}", f"b_{k}", f"p_{n - k}"))

    cons.append(("S2<", "v2", "Z", f"m_{n+1}"))
    cons.append(("S1<", "t", "v2"))

    for j, cl in enumerate(clauses):
        assert len(cl) == 3
        lits = [f"ah_{v}" if pos else f"bh_{v}" for v, pos in cl]
        cons.append(("M0<", "Z", lits[0], f"q_{j}"))
        cons.append(("M0<", f"q_{j}", lits[1], lits[2]))

    m = len(clauses)
    assert len(vars_list) == 7 * n + m + 7
    assert len(cons) == 8 * n + 2 * m + 5
    return vars_list, cons


def construct_open_rational_witness(n, clauses, assign):
    """Exact explicit dyadic rational witness from Section 6.1."""
    signs = tuple(1 if b else -1 for b in assign)
    t = Fraction(gray_t_star(signs))
    A, B, _, Ah, Bh = eval_canonical_envelopes(n, t)
    delta = Fraction(1, 1 << (2 * n + 6))
    eta = Fraction(1, 1 << (n + 4))
    assert eta == (1 << (n + 2)) * delta

    rho = {}
    for i in range(n + 2):
        rho[f"p_{i}"] = Fraction(1 << i) - Fraction((1 << (i + 1)) - 1) * delta
        rho[f"m_{i}"] = Fraction(-(1 << i)) - Fraction((1 << (i + 1)) - 1) * delta
    rho["t"] = t
    rho["t2"] = 2 * t - delta
    for k in range(n):
        dk = (3 * k + 1) * eta
        rho[f"a_{k}"] = A[k] - dk
        rho[f"b_{k}"] = B[k] - dk
        rho[f"ah_{k}"] = Ah[k] - (dk + 2 * eta)
        rho[f"bh_{k}"] = Bh[k] - (dk + 2 * eta)
    for k in range(n - 1):
        dk = (3 * k + 1) * eta
        mn = A[k] if A[k] <= B[k] else B[k]
        rho[f"y_{k}"] = mn - (dk + eta)
    rho["Z"] = 2 * t + Fraction(1 << (n + 1)) + Fraction(1, 2)
    rho["v2"] = 2 * t + Fraction(1, 4)
    for j, cl in enumerate(clauses):
        lits = [f"ah_{v}" if pos else f"bh_{v}" for v, pos in cl]
        mx = rho[lits[1]] if rho[lits[1]] >= rho[lits[2]] else rho[lits[2]]
        rho[f"q_{j}"] = mx - Fraction(1, 8)
    return rho


def check_gamma0_open_witness(cons, rho):
    for c in cons:
        op = c[0]
        if op == "<1":
            assert rho[c[1]] < 1
        elif op == "<-1":
            assert rho[c[1]] < -1
        elif op == "S1<":
            assert 2 * rho[c[1]] < rho[c[2]]
        elif op == "S2<":
            assert rho[c[1]] < rho[c[2]] + rho[c[3]]
        elif op == "M0<":
            assert rho[c[1]] < rho[c[2]] or rho[c[1]] < rho[c[3]]
        else:
            raise AssertionError(f"Unexpected relation in Gamma_0^open: {op}")


def gamma0_open_to_disjunctive_lp(vars_list, cons):
    idx = {name: i for i, name in enumerate(vars_list)}
    d = len(vars_list)

    def vec(terms):
        v = [Fraction(0)] * d
        for name, coeff in terms:
            v[idx[name]] += Fraction(coeff)
        return v

    base_lt = []
    disj = []
    for c in cons:
        op = c[0]
        if op == "<1":
            base_lt.append((vec([(c[1], 1)]), Fraction(1)))
        elif op == "<-1":
            base_lt.append((vec([(c[1], 1)]), Fraction(-1)))
        elif op == "S1<":
            base_lt.append((vec([(c[1], 2), (c[2], -1)]), Fraction(0)))
        elif op == "S2<":
            base_lt.append((vec([(c[1], 1), (c[2], -1), (c[3], -1)]), Fraction(0)))
        elif op == "M0<":
            if c[2] == c[3]:
                base_lt.append((vec([(c[1], 1), (c[2], -1)]), Fraction(0)))
            else:
                disj.append([
                    ("<", vec([(c[1], 1), (c[2], -1)]), Fraction(0)),
                    ("<", vec([(c[1], 1), (c[3], -1)]), Fraction(0)),
                ])
        else:
            raise ValueError(op)
    return [], base_lt, disj


def run_suite_4():
    sat_checked = 0
    unsat_checked = 0
    total_motzkin_leaves = 0

    for n in (1, 2, 3):
        full_clauses = pad_to_3cnf([
            [(v, b) for v, b in enumerate(bits)]
            for bits in itertools.product((False, True), repeat=n)
        ])
        vlist, cons = build_gamma0_open(n, full_clauses)
        base_le, base_lt, disj = gamma0_open_to_disjunctive_lp(vlist, cons)
        leaves = prove_disjunctive_unsat_exact(vlist, base_le, base_lt, disj, split_first=n - 1)
        unsat_checked += 1
        total_motzkin_leaves += leaves

        for rem in range(len(full_clauses)):
            sub = full_clauses[:rem] + full_clauses[rem + 1 :]
            ok, assign = brute_3sat(n, sub)
            assert ok
            vlist, cons = build_gamma0_open(n, sub)
            rho = construct_open_rational_witness(n, sub, assign)
            check_gamma0_open_witness(cons, rho)
            sat_checked += 1

    # Also test SAT strict witnesses up to n=8
    rng = random.Random(20260302)
    for n in range(4, 9):
        for _ in range(5):
            # Planted satisfying assignment
            assign = tuple(rng.choice((False, True)) for _ in range(n))
            cls = []
            for _ in range(3 * n):
                vs_pick = rng.sample(range(n), 3)
                lits = [(v, rng.choice((False, True))) for v in vs_pick]
                if not any(assign[v] == pos for v, pos in lits):
                    lits[0] = (lits[0][0], assign[lits[0][0]])
                cls.append(tuple(lits))
            vlist, cons = build_gamma0_open(n, cls)
            rho = construct_open_rational_witness(n, cls, assign)
            check_gamma0_open_witness(cons, rho)
            sat_checked += 1

    print(
        f"SUITE 4 [GAMMA0_OPEN_EXACT]: PASS "
        f"(sat_strict_witnesses={sat_checked}, unsat_motzkin_proved={unsat_checked}, "
        f"motzkin_leaves={total_motzkin_leaves})"
    )


# =============================================================================
# SUITE 5: Literal Max-2VPI Reduction (2n + 2 Variables, Only 2 Non-Unit Slopes)
# =============================================================================

def build_max2vpi(n, clauses):
    """
    Each constraint is (lhs_var, list of (gamma, rhs_var, const)) representing:
      lhs_var <= max_{(gamma, rhs_var, const)} (gamma * rhs_var + const).
    """
    vars_list = ["t", "Z"] + [f"a_{k}" for k in range(n)] + [f"b_{k}" for k in range(n)]
    cons = []
    # Two non-translation-invariant 2VPI constraints:
    cons.append(("a_0", [(Fraction(3), "t", Fraction(0))]))
    cons.append(("t", [(Fraction(1, 2), "Z", Fraction(-(1 << n)) - Fraction(1, 2))]))
    # Pure max-atoms / difference constraints (all gamma == 1):
    cons.append(("b_0", [(Fraction(1), "t", Fraction(1 << (n + 1)))]))
    for k in range(n - 1):
        cons.append((f"a_{k+1}", [(Fraction(1), f"a_{k}", Fraction(0)), (Fraction(1), f"b_{k}", Fraction(0))]))
        cons.append((f"b_{k+1}", [(Fraction(1), f"a_{k}", Fraction(1 << (n - k)))]))
        cons.append((f"b_{k+1}", [(Fraction(1), f"b_{k}", Fraction(1 << (n - k)))]))
    for cl in clauses:
        brs = []
        for v, pos in cl:
            rvar = f"a_{v}" if pos else f"b_{v}"
            brs.append((Fraction(1), rvar, Fraction(1 << (n - v))))
        cons.append(("Z", brs))

    # Audit structural properties: 2n+2 vars, <=2 vars per atomic ineq, exactly 2 non-unit slopes!
    assert len(vars_list) == 2 * n + 2
    assert len(cons) == 3 * n + len(clauses)
    non_unit = sum(1 for _, brs in cons for gamma, _, _ in brs if gamma != 1)
    assert non_unit == 2
    return vars_list, cons


def run_suite_5():
    sat_checked = 0
    unsat_checked = 0
    total_leaves = 0

    for n in (1, 2, 3):
        full_clauses = pad_to_3cnf([
            [(v, b) for v, b in enumerate(bits)]
            for bits in itertools.product((False, True), repeat=n)
        ])
        vlist, cons = build_max2vpi(n, full_clauses)
        idx = {name: i for i, name in enumerate(vlist)}
        d = len(vlist)
        base_le = []
        disj = []
        for lhs, brs in cons:
            opts = []
            for gamma, rhs_var, cval in brs:
                row = [Fraction(0)] * d
                row[idx[lhs]] += Fraction(1)
                row[idx[rhs_var]] -= gamma
                opts.append(("<=", row, cval))
            if len(opts) == 1:
                base_le.append((opts[0][1], opts[0][2]))
            else:
                disj.append(opts)
        leaves = prove_disjunctive_unsat_exact(vlist, base_le, [], disj, split_first=n - 1)
        unsat_checked += 1
        total_leaves += leaves

        for rem in range(len(full_clauses)):
            sub = full_clauses[:rem] + full_clauses[rem + 1 :]
            ok, assign = brute_3sat(n, sub)
            assert ok
            vlist, cons = build_max2vpi(n, sub)
            signs = tuple(1 if b else -1 for b in assign)
            t = Fraction(gray_t_star(signs))
            A, B, _, _, _ = eval_canonical_envelopes(n, t)
            rho = {"t": t, "Z": 2 * t + Fraction(1 << (n + 1)) + Fraction(1)}
            for k in range(n):
                rho[f"a_{k}"] = A[k]
                rho[f"b_{k}"] = B[k]
            for lhs, brs in cons:
                assert any(rho[lhs] <= gamma * rho[rvar] + cval for gamma, rvar, cval in brs)
            sat_checked += 1

    # Also test planted SAT up to n=8
    rng = random.Random(20260303)
    for n in range(4, 9):
        assign = tuple(rng.choice((False, True)) for _ in range(n))
        cls = []
        for _ in range(3 * n):
            vs_pick = rng.sample(range(n), 3)
            lits = [(v, rng.choice((False, True))) for v in vs_pick]
            if not any(assign[v] == pos for v, pos in lits):
                lits[0] = (lits[0][0], assign[lits[0][0]])
            cls.append(tuple(lits))
        vlist, cons = build_max2vpi(n, cls)
        signs = tuple(1 if b else -1 for b in assign)
        t = Fraction(gray_t_star(signs))
        A, B, _, _, _ = eval_canonical_envelopes(n, t)
        rho = {"t": t, "Z": 2 * t + Fraction(1 << (n + 1)) + Fraction(1)}
        for k in range(n):
            rho[f"a_{k}"] = A[k]
            rho[f"b_{k}"] = B[k]
        for lhs, brs in cons:
            assert any(rho[lhs] <= gamma * rho[rvar] + cval for gamma, rvar, cval in brs)
        sat_checked += 1

    print(
        f"SUITE 5 [MAX_2VPI_EXACT]: PASS "
        f"(sat_witnesses={sat_checked}, unsat_farkas_proved={unsat_checked}, "
        f"farkas_leaves={total_leaves}, non_unit_slopes=2)"
    )


# =============================================================================
# SUITE 6: Proposition 1 (Mixed Strict/Non-Strict Slack LP Equivalence)
# =============================================================================

def run_suite_6():
    # Case 1: Feasible mixed system (x <= 1, y <= 1, x + y > 1) -> SAT
    ok1, x1 = solve_mixed_linear_exact(
        2,
        [([Fraction(1), Fraction(0)], Fraction(1)), ([Fraction(0), Fraction(1)], Fraction(1))],
        [([Fraction(-1), Fraction(-1)], Fraction(-1))],
    )
    assert ok1 and x1[0] <= 1 and x1[1] <= 1 and x1[0] + x1[1] > 1

    # Case 2: Boundary infeasible (x <= 1, y <= 1, x + y > 2) -> UNSAT (Motzkin cert!)
    ok2, _ = solve_mixed_linear_exact(
        2,
        [([Fraction(1), Fraction(0)], Fraction(1)), ([Fraction(0), Fraction(1)], Fraction(1))],
        [([Fraction(-1), Fraction(-1)], Fraction(-2))],
    )
    assert not ok2

    # Case 3: Purely strict feasible cycle with positive slack (x < y + 1, y < x + 1) -> SAT
    ok3, x3 = solve_mixed_linear_exact(
        2,
        [],
        [
            ([Fraction(1), Fraction(-1)], Fraction(1)),
            ([Fraction(-1), Fraction(1)], Fraction(1)),
        ],
    )
    assert ok3 and x3[0] < x3[1] + 1 and x3[1] < x3[0] + 1

    # Case 4: Purely strict infeasible zero-sum cycle (x < y, y < x) -> UNSAT
    ok4, _ = solve_mixed_linear_exact(
        2,
        [],
        [
            ([Fraction(1), Fraction(-1)], Fraction(0)),
            ([Fraction(-1), Fraction(1)], Fraction(0)),
        ],
    )
    assert not ok4

    print("SUITE 6 [NP_SLACK_LP_EXACT]: PASS (mixed_cases=4/4, motzkin_unsat=2/2)")


if __name__ == "__main__":
    run_ast_self_audit(__file__)
    run_suite_2()
    run_suite_3()
    run_suite_4()
    run_suite_5()
    run_suite_6()
    print("ALL VERIFICATION SUITES PASSED")
