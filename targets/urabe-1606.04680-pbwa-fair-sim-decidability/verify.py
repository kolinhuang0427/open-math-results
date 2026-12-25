"""Exact zero-float, division-free verifier for PBWA fair simulation decidability.

All rational numbers are represented as reduced integer pairs (num, den) with
den > 0 and gcd(|num|, den) == 1. Zero floats and zero `/` operators are used.
"""

import math


# ---------- Exact rational arithmetic (no floats, no `/`) ----------

ZERO = (0, 1)
ONE = (1, 1)


def q(num, den=1):
    if den == 0:
        raise ZeroDivisionError("rational denominator 0")
    if num == 0:
        return ZERO
    if den < 0:
        num = -num
        den = -den
    g = math.gcd(abs(num), den)
    return (num // g, den // g)


def q_add(a, b):
    return q(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def q_sub(a, b):
    return q(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def q_mul(a, b):
    if a[0] == 0 or b[0] == 0:
        return ZERO
    g1 = math.gcd(abs(a[0]), b[1])
    g2 = math.gcd(abs(b[0]), a[1])
    return ((a[0] // g1) * (b[0] // g2), (a[1] // g2) * (b[1] // g1))


def q_div(a, b):
    if b[0] == 0:
        raise ZeroDivisionError("divide by zero rational")
    if b[0] < 0:
        return q_mul(a, (-b[1], -b[0]))
    return q_mul(a, (b[1], b[0]))


def q_neg(a):
    return (-a[0], a[1])


def q_cmp(a, b):
    lhs = a[0] * b[1]
    rhs = b[0] * a[1]
    if lhs < rhs:
        return -1
    if lhs > rhs:
        return 1
    return 0


def q_le(a, b):
    return q_cmp(a, b) <= 0


def q_lt(a, b):
    return q_cmp(a, b) < 0


def q_gt(a, b):
    return q_cmp(a, b) > 0


def q_ge(a, b):
    return q_cmp(a, b) >= 0


def q_pow(a, k):
    res = ONE
    for _ in range(k):
        res = q_mul(res, a)
    return res


def q_min(vals):
    best = vals[0]
    for v in vals[1:]:
        if q_lt(v, best):
            best = v
    return best


def q_sum(vals):
    acc = ZERO
    for v in vals:
        acc = q_add(acc, v)
    return acc


def mat_mul(A, B):
    m = len(A)
    k = len(B)
    n = len(B[0]) if k > 0 else 0
    if m == 0 or n == 0:
        return [[ZERO for _ in range(n)] for _ in range(m)]
    out = []
    for i in range(m):
        row = []
        for j in range(n):
            acc = ZERO
            for r in range(k):
                if A[i][r][0] != 0 and B[r][j][0] != 0:
                    acc = q_add(acc, q_mul(A[i][r], B[r][j]))
            row.append(acc)
        out.append(row)
    return out


def mat_add(A, B):
    return [[q_add(A[i][j], B[i][j]) for j in range(len(A[0]))] for i in range(len(A))]


def mat_scale(s, A):
    return [[q_mul(s, A[i][j]) for j in range(len(A[0]))] for i in range(len(A))]


def mat_le(A, B):
    for i in range(len(A)):
        for j in range(len(A[i])):
            if not q_le(A[i][j], B[i][j]):
                return False
    return True


def mat_eq(A, B):
    return mat_le(A, B) and mat_le(B, A)


def mat_zero(m, n):
    return [[ZERO for _ in range(n)] for _ in range(m)]


# ---------- Exact rational two-phase simplex (maximize c^T x, A x <= b, eqs, x >= 0) ----------

def _pivot(tab, basis, row, col):
    m = len(tab) - 1
    n = len(tab[0]) - 1
    piv = tab[row][col]
    inv = q_div(ONE, piv)
    tab[row] = [q_mul(v, inv) for v in tab[row]]
    for i in range(m + 1):
        if i == row:
            continue
        factor = tab[i][col]
        if factor[0] == 0:
            continue
        tab[i] = [q_sub(tab[i][j], q_mul(factor, tab[row][j])) for j in range(n + 1)]
    basis[row] = col


def _simplex_run(tab, basis, max_dantzig=200):
    m = len(tab) - 1
    n = len(tab[0]) - 1
    pivots = 0
    while True:
        # Choose entering column with tab[m][j] < 0 (we minimize -c^T x, i.e., obj row has -c)
        enter = -1
        if pivots < max_dantzig:
            best = ZERO
            for j in range(n):
                if q_lt(tab[m][j], best):
                    best = tab[m][j]
                    enter = j
        else:
            for j in range(n):
                if q_lt(tab[m][j], ZERO):
                    enter = j
                    break
        if enter == -1:
            return "optimal"
        # Ratio test (Bland tie-break by smallest basis[i])
        leave = -1
        best_ratio = None
        for i in range(m):
            aij = tab[i][enter]
            if q_gt(aij, ZERO):
                ratio = q_div(tab[i][n], aij)
                if leave == -1:
                    leave = i
                    best_ratio = ratio
                else:
                    cmp_r = q_cmp(ratio, best_ratio)
                    if cmp_r < 0 or (cmp_r == 0 and basis[i] < basis[leave]):
                        leave = i
                        best_ratio = ratio
        if leave == -1:
            return "unbounded"
        _pivot(tab, basis, leave, enter)
        pivots += 1
        if pivots > 50000:
            raise RuntimeError("simplex pivot limit exceeded")


def solve_lp_max(n_vars, le_rows, eq_rows, obj):
    """Maximize obj^T x subject to x >= 0, a^T x <= b (le_rows), a^T x == b (eq_rows).

    Returns (status, opt_val, x) where status in {'optimal', 'infeasible', 'unbounded'}.
    """
    # Normalize RHS >= 0 by flipping rows with b < 0
    std_eq = []
    n_slack = 0
    slack_specs = []
    for row, rhs in le_rows:
        if q_ge(rhs, ZERO):
            std_eq.append((list(row), rhs, ("slack", n_slack)))
            slack_specs.append(ONE)
            n_slack += 1
        else:
            std_eq.append(([q_neg(v) for v in row], q_neg(rhs), ("surplus", n_slack)))
            slack_specs.append(q_neg(ONE))
            n_slack += 1
    for row, rhs in eq_rows:
        if q_ge(rhs, ZERO):
            std_eq.append((list(row), rhs, None))
        else:
            std_eq.append(([q_neg(v) for v in row], q_neg(rhs), None))

    # Identify rows needing artificial variables
    art_rows = []
    for idx, (_, rhs, spec) in enumerate(std_eq):
        if spec is not None and spec[0] == "slack":
            continue
        art_rows.append(idx)

    m = len(std_eq)
    n_art = len(art_rows)
    n_tot = n_vars + n_slack + n_art
    art_map = {r_idx: n_vars + n_slack + k for k, r_idx in enumerate(art_rows)}

    # Build Phase I tableau
    tab = [[ZERO for _ in range(n_tot + 1)] for _ in range(m + 1)]
    basis = [-1] * m
    for i, (row, rhs, spec) in enumerate(std_eq):
        for j in range(n_vars):
            tab[i][j] = row[j]
        if spec is not None:
            scol = n_vars + spec[1]
            tab[i][scol] = slack_specs[spec[1]]
        tab[i][n_tot] = rhs
        if i in art_map:
            acol = art_map[i]
            tab[i][acol] = ONE
            basis[i] = acol
        else:
            basis[i] = n_vars + spec[1]

    if n_art > 0:
        # Phase I: minimize sum(artificials) => obj row has -(-1) = +1 on artificials, then eliminate basis
        for i in art_rows:
            acol = art_map[i]
            tab[m][acol] = ONE
        for i in art_rows:
            tab[m] = [q_sub(tab[m][j], tab[i][j]) for j in range(n_tot + 1)]
        st = _simplex_run(tab, basis)
        if st != "optimal" or q_lt(tab[m][n_tot], ZERO):
            # Note: since we minimize sum(a_i) and tab[m][n_tot] stores -sum(a_i) at optimality:
            # verify directly: initially tab[m][n_tot] = -sum(b_i) <= 0; as a_i -> 0, tab[m][n_tot] -> 0.
            return ("infeasible", None, None)
        # Pivot out any artificials still in basis (at value 0)
        for i in range(m):
            if basis[i] >= n_vars + n_slack:
                piv_col = -1
                for j in range(n_vars + n_slack):
                    if tab[i][j][0] != 0:
                        piv_col = j
                        break
                if piv_col != -1:
                    _pivot(tab, basis, i, piv_col)
        # Drop redundant rows with artificial still in basis (must have RHS == 0 and all non-art entries 0)
        keep = [i for i in range(m) if basis[i] < n_vars + n_slack]
        new_n = n_vars + n_slack
        new_tab = []
        new_basis = []
        for i in keep:
            new_tab.append(tab[i][:new_n] + [tab[i][n_tot]])
            new_basis.append(basis[i])
        new_tab.append([ZERO for _ in range(new_n + 1)])
        tab = new_tab
        basis = new_basis
        m = len(keep)
    else:
        new_n = n_vars + n_slack

    # Phase II: maximize obj^T x => put -obj in objective row, then eliminate basic variables
    for j in range(n_vars):
        tab[m][j] = q_neg(obj[j])
    for i in range(m):
        bcol = basis[i]
        coeff = tab[m][bcol]
        if coeff[0] != 0:
            tab[m] = [q_sub(tab[m][j], q_mul(coeff, tab[i][j])) for j in range(new_n + 1)]

    st = _simplex_run(tab, basis)
    if st != "optimal":
        return (st, None, None)

    x = [ZERO] * n_vars
    for i in range(m):
        if basis[i] < n_vars:
            x[basis[i]] = tab[i][new_n]
    opt = q_sum([q_mul(obj[j], x[j]) for j in range(n_vars)])
    return ("optimal", opt, x)


# ---------- PBWA representation and helpers ----------

class PBWA:
    def __init__(self, n_states, acc_set, alphabet, trans, init):
        """trans[a] is n_states x n_states matrix of rationals; init is length n_states."""
        self.n = n_states
        self.acc = set(acc_set)
        self.non_acc = [i for i in range(n_states) if i not in self.acc]
        self.acc_list = [i for i in range(n_states) if i in self.acc]
        self.alphabet = list(alphabet)
        self.trans = trans
        self.init = list(init)
        # Validate substochasticity
        assert q_le(q_sum(self.init), ONE), "init not substochastic"
        for i in range(self.n):
            total = q_sum([self.trans[a][i][j] for a in self.alphabet for j in range(self.n)])
            assert q_le(total, ONE), f"trans row {i} not substochastic"
            for a in self.alphabet:
                for j in range(self.n):
                    assert q_ge(self.trans[a][i][j], ZERO)


def compute_R(X, Y, A, Z, a):
    """Z is |Y1| x |X| indexed by (yi in 0..|Y1|-1, xi in 0..|X|-1) where X order is X1 + X2."""
    X_ord = X.non_acc + X.acc_list
    Y1, Y2 = Y.non_acc, Y.acc_list
    M = Y.trans[a]
    out = []
    for yi, y in enumerate(Y1):
        row = []
        for xi, x in enumerate(X_ord):
            acc = ZERO
            for yi2, y2 in enumerate(Y1):
                acc = q_add(acc, q_mul(M[y][y2], Z[yi2][xi]))
            for y2 in Y2:
                acc = q_add(acc, q_mul(M[y][y2], A[y2][x]))
            row.append(acc)
        out.append(row)
    return out


def verify_def412_prefix(X, Y, A, seq, exact_limit_check=False):
    """Verify (1), (2), monotonicity, Z <= A1, (3b), (3c), (3d) on finite prefix seq."""
    X1, X2 = X.non_acc, X.acc_list
    Y1, Y2 = Y.non_acc, Y.acc_list
    X_ord = X1 + X2
    n1 = len(X1)
    # (1) substochastic
    for y in range(Y.n):
        assert q_le(q_sum(A[y]), ONE), f"row {y} sum > 1"
        for x in range(X.n):
            assert q_ge(A[y][x], ZERO) and q_le(A[y][x], ONE)
    # (2) forward simulation
    init_rhs = [q_sum([q_mul(Y.init[y], A[y][x]) for y in range(Y.n)]) for x in range(X.n)]
    for x in range(X.n):
        assert q_le(X.init[x], init_rhs[x]), f"init fail at {x}"
    for a in X.alphabet:
        lhs = mat_mul(A, X.trans[a])
        rhs = mat_mul(Y.trans[a], A)
        assert mat_le(lhs, rhs), f"forward sim fail at {a}"
    A1 = [[A[y][x] for x in X_ord] for y in Y1]
    if not Y1 or not X_ord:
        return
    # (3c)
    for yi in range(len(Y1)):
        for j in range(len(X2)):
            assert seq[0][yi][n1 + j] == ZERO, "Z^(0)_12 != 0"
    for d, Z in enumerate(seq):
        assert mat_le(Z, A1), f"seq[{d}] > A1"
        if d > 0:
            assert mat_le(seq[d - 1], Z), f"seq not mono at {d}"
        # (3b)
        for a in X.alphabet:
            R = compute_R(X, Y, A, Z, a)
            for yi in range(len(Y1)):
                for xj, x_dst in enumerate(X_ord):
                    lhs = ZERO
                    for i, x_src in enumerate(X1):
                        lhs = q_add(lhs, q_mul(Z[yi][i], X.trans[a][x_src][x_dst]))
                    assert q_le(lhs, R[yi][xj]), f"(3b) fail at d={d}, a={a}, ({yi},{xj})"
        # (3d)
        if d > 0:
            for a in X.alphabet:
                R_prev = compute_R(X, Y, A, seq[d - 1], a)
                for yi in range(len(Y1)):
                    for xj, x_dst in enumerate(X_ord):
                        lhs = ZERO
                        for j, x_src in enumerate(X2):
                            lhs = q_add(lhs, q_mul(Z[yi][n1 + j], X.trans[a][x_src][x_dst]))
                        assert q_le(lhs, R_prev[yi][xj]), f"(3d) fail at d={d}, a={a}, ({yi},{xj})"
    if exact_limit_check:
        assert mat_eq(seq[-1], A1)


def verify_S1_to_S5(X, Y, A, Z_seq):
    X1, X2 = X.non_acc, X.acc_list
    Y1 = Y.non_acc
    X_ord = X1 + X2
    K_prime = len(Y1) * len(X_ord) + 1
    assert len(Z_seq) == K_prime + 1
    verify_def412_prefix(X, Y, A, Z_seq)
    A1 = [[A[y][x] for x in X_ord] for y in Y1]
    ZK = Z_seq[K_prime]
    for yi in range(len(Y1)):
        for xi in range(len(X_ord)):
            if q_gt(A1[yi][xi], ZERO):
                assert q_gt(ZK[yi][xi], ZERO), f"(S5) fail at ({yi},{xi})"
            else:
                assert ZK[yi][xi] == ZERO


def build_damped_and_tail(X, Y, A, Z_seq, m_max=20):
    """Construct exact rational A^(0..K'+m_max) from Proof of (<=) and verify every step."""
    X_ord = X.non_acc + X.acc_list
    Y1 = Y.non_acc
    K_prime = len(Y1) * len(X_ord) + 1
    A1 = [[A[y][x] for x in X_ord] for y in Y1]
    # Z_*^(d) = (1/8) * sum_{j=0}^d 2^{-j} Z^(j)
    Z_star = []
    eighth = q(1, 8)
    half = q(1, 2)
    for d in range(K_prime + 1):
        acc = mat_zero(len(Y1), len(X_ord))
        w = eighth
        for j in range(d + 1):
            acc = mat_add(acc, mat_scale(w, Z_seq[j]))
            w = q_mul(w, half)
        Z_star.append(acc)
    # Compute lambda
    ratios = [ONE]
    for yi in range(len(Y1)):
        for xi in range(len(X_ord)):
            if q_gt(A1[yi][xi], ZERO):
                ratios.append(q_div(Z_seq[K_prime][yi][xi], A1[yi][xi]))
    lam = q_mul(q_mul(eighth, q_pow(half, K_prime)), q_min(ratios))
    assert q_gt(lam, ZERO) and q_le(lam, eighth)
    # Verify Z_*^(K') >= lam * A1
    assert mat_le(mat_scale(lam, A1), Z_star[K_prime])
    # Build full prefix
    seq = list(Z_star)
    one_minus_half_lam = q_sub(ONE, q_mul(half, lam))
    pow_term = ONE
    for m in range(1, m_max + 1):
        pow_term = q_mul(pow_term, one_minus_half_lam)
        s_m = q_sub(ONE, pow_term)
        Bm = mat_add(mat_scale(pow_term, Z_star[K_prime]), mat_scale(s_m, A1))
        seq.append(Bm)
    verify_def412_prefix(X, Y, A, seq)
    return seq, lam


# ---------- Greatest-support pruning decision procedure (Corollary 1) ----------

def _build_polytope_constraints(X, Y, S_set, fixed_A=None):
    """Variables: A[y][x] for y in Y, x in X; Z[d][yi][xi] for d in 0..K', yi in Y1, xi in X1+X2."""
    X1, X2 = X.non_acc, X.acc_list
    Y1, Y2 = Y.non_acc, Y.acc_list
    X_ord = X1 + X2
    nX = X.n
    nY = Y.n
    nY1 = len(Y1)
    n1 = len(X1)
    n2 = len(X2)
    K_prime = nY1 * nX + 1
    n_A = nY * nX
    n_Z_block = nY1 * nX
    n_vars = n_A + (K_prime + 1) * n_Z_block

    def iA(y, x):
        return y * nX + x

    def iZ(d, yi, xi):
        return n_A + d * n_Z_block + yi * nX + xi

    def zrow():
        return [ZERO] * n_vars

    le_rows = []
    eq_rows = []

    if fixed_A is not None:
        for y in range(nY):
            for x in range(nX):
                r = zrow()
                r[iA(y, x)] = ONE
                eq_rows.append((r, fixed_A[y][x]))

    # Variable upper bounds <= 1 (A[y][x] <= 1 covered by row sum <= 1)
    for y in range(nY):
        r = zrow()
        for x in range(nX):
            r[iA(y, x)] = ONE
        le_rows.append((r, ONE))

    # Forward sim: iota_X <= iota_Y * A  =>  -sum_y iota_Y[y] A[y][x] <= -iota_X[x]
    for x in range(nX):
        r = zrow()
        for y in range(nY):
            r[iA(y, x)] = q_neg(Y.init[y])
        le_rows.append((r, q_neg(X.init[x])))

    # A * M_X(a) - M_Y(a) * A <= 0
    for a in X.alphabet:
        MX = X.trans[a]
        MY = Y.trans[a]
        for y in range(nY):
            for x_dst in range(nX):
                r = zrow()
                for k in range(nX):
                    r[iA(y, k)] = q_add(r[iA(y, k)], MX[k][x_dst])
                for y2 in range(nY):
                    r[iA(y2, x_dst)] = q_sub(r[iA(y2, x_dst)], MY[y][y2])
                le_rows.append((r, ZERO))

    # Zero constraints outside S_set on A_1
    for yi, y in enumerate(Y1):
        for xi, x in enumerate(X_ord):
            if (yi, xi) not in S_set:
                r = zrow()
                r[iA(y, x)] = ONE
                eq_rows.append((r, ZERO))

    # (S1) Z^(0) <= ... <= Z^(K') <= A_1
    for yi, y in enumerate(Y1):
        for xi, x in enumerate(X_ord):
            for d in range(K_prime):
                r = zrow()
                r[iZ(d, yi, xi)] = ONE
                r[iZ(d + 1, yi, xi)] = q_neg(ONE)
                le_rows.append((r, ZERO))
            r = zrow()
            r[iZ(K_prime, yi, xi)] = ONE
            r[iA(y, x)] = q_neg(ONE)
            le_rows.append((r, ZERO))

    # (S2) Z^(0)_12 == 0
    for yi in range(nY1):
        for j in range(n2):
            r = zrow()
            r[iZ(0, yi, n1 + j)] = ONE
            eq_rows.append((r, ZERO))

    # (S3) Z^(d)_11 M_{X,1}(a) - R_A(Z^(d), a) <= 0
    for d in range(K_prime + 1):
        for a in X.alphabet:
            MX = X.trans[a]
            MY = Y.trans[a]
            for yi, y in enumerate(Y1):
                for xj, x_dst in enumerate(X_ord):
                    r = zrow()
                    for i, x_src in enumerate(X1):
                        r[iZ(d, yi, i)] = q_add(r[iZ(d, yi, i)], MX[x_src][x_dst])
                    for yi2, y2 in enumerate(Y1):
                        r[iZ(d, yi2, xj)] = q_sub(r[iZ(d, yi2, xj)], MY[y][y2])
                    for y2 in Y2:
                        r[iA(y2, x_dst)] = q_sub(r[iA(y2, x_dst)], MY[y][y2])
                    le_rows.append((r, ZERO))

    # (S4) Z^(d+1)_12 M_{X,2}(a) - R_A(Z^(d), a) <= 0
    for d in range(K_prime):
        for a in X.alphabet:
            MX = X.trans[a]
            MY = Y.trans[a]
            for yi, y in enumerate(Y1):
                for xj, x_dst in enumerate(X_ord):
                    r = zrow()
                    for j, x_src in enumerate(X2):
                        r[iZ(d + 1, yi, n1 + j)] = q_add(r[iZ(d + 1, yi, n1 + j)], MX[x_src][x_dst])
                    for yi2, y2 in enumerate(Y1):
                        r[iZ(d, yi2, xj)] = q_sub(r[iZ(d, yi2, xj)], MY[y][y2])
                    for y2 in Y2:
                        r[iA(y2, x_dst)] = q_sub(r[iA(y2, x_dst)], MY[y][y2])
                    le_rows.append((r, ZERO))

    return n_vars, le_rows, eq_rows, iA, iZ, K_prime


def _unpack_sol(X, Y, sol, iA, iZ, K_prime):
    nY1 = len(Y.non_acc)
    nX = X.n
    A = [[sol[iA(y, x)] for x in range(nX)] for y in range(Y.n)]
    Z_seq = [
        [[sol[iZ(d, yi, xi)] for xi in range(nX)] for yi in range(nY1)]
        for d in range(K_prime + 1)
    ]
    return A, Z_seq


def decide_fair_simulation(X, Y, fixed_A=None):
    """Exact polynomial-time decision procedure (Corollary 1).

    Returns (exists_bool, A_or_None, Z_seq_or_None, rounds_list).
    """
    S = {(yi, xi) for yi in range(len(Y.non_acc)) for xi in range(X.n)}
    rounds = []
    while True:
        n_vars, le_rows, eq_rows, iA, iZ, K_prime = _build_polytope_constraints(
            X, Y, S, fixed_A=fixed_A
        )
        if not S:
            obj = [ZERO] * n_vars
            st, _, sol = solve_lp_max(n_vars, le_rows, eq_rows, obj)
            rounds.append(set(S))
            if st == "optimal":
                A, Z_seq = _unpack_sol(X, Y, sol, iA, iZ, K_prime)
                return True, A, Z_seq, rounds
            return False, None, None, rounds

        S_next = set()
        witnesses = []
        for e in sorted(S):
            yi, xi = e
            obj = [ZERO] * n_vars
            obj[iZ(K_prime, yi, xi)] = ONE
            st, opt, sol = solve_lp_max(n_vars, le_rows, eq_rows, obj)
            if st != "optimal":
                rounds.append(set(S))
                return False, None, None, rounds
            if q_gt(opt, ZERO):
                S_next.add(e)
                witnesses.append(sol)
        rounds.append(set(S))
        if S_next == S:
            w = q(1, len(witnesses))
            avg = [ZERO] * n_vars
            for sol in witnesses:
                for j in range(n_vars):
                    avg[j] = q_add(avg[j], q_mul(w, sol[j]))
            A, Z_seq = _unpack_sol(X, Y, avg, iA, iZ, K_prime)
            return True, A, Z_seq, rounds
        S = S_next


# ---------- Verification Suite ----------

def test_example_4_14():
    # Urabe & Hasuo Example 4.14: X1={0}, X2={1}, Y1={0}, Y2={1}, A = [[1/2,1/2],[1/2,1/2]]
    h = q(1, 2)
    X = PBWA(2, {1}, ["a"], {"a": [[ZERO, ONE], [ONE, ZERO]]}, [h, h])
    Y = PBWA(2, {1}, ["a"], {"a": [[h, h], [ZERO, ONE]]}, [ONE, ZERO])
    A_paper = [[h, h], [h, h]]
    # Verify paper's sequence A^(i)_11 = A^(i)_12 = 1/2 - 2^{-(i+1)} for i=0..15
    paper_seq = []
    for i in range(16):
        v = q_sub(h, q_pow(h, i + 1))
        paper_seq.append([[v, v]])
    verify_def412_prefix(X, Y, A_paper, paper_seq)
    # Verify our decision procedure on fixed A_paper AND existential A
    ok, A, Z_seq, rounds = decide_fair_simulation(X, Y, fixed_A=A_paper)
    assert ok and len(rounds) == 1
    verify_S1_to_S5(X, Y, A, Z_seq)
    seq, lam = build_damped_and_tail(X, Y, A, Z_seq, m_max=20)
    assert q_gt(seq[-1][0][1], seq[len(Z_seq) - 1][0][1])
    ok2, A2, Z2, _ = decide_fair_simulation(X, Y)
    assert ok2
    verify_S1_to_S5(X, Y, A2, Z2)
    print(f"PASS example_4_14 (lam={lam[0]}/{lam[1]}, tail_12={seq[-1][0][1][0]}/{seq[-1][0][1][1]})")


def test_forward_not_fair():
    # L(X)={a^w}(1), L(Y)={a^w}(0): forward sim A=(1) exists, fair sim must return False
    X = PBWA(1, {0}, ["a"], {"a": [[ONE]]}, [ONE])
    Y = PBWA(1, set(), ["a"], {"a": [[ONE]]}, [ONE])
    # Confirm A=(1) is a forward simulation
    assert mat_le(mat_mul([[ONE]], X.trans["a"]), mat_mul(Y.trans["a"], [[ONE]]))
    ok, _, _, rounds = decide_fair_simulation(X, Y)
    assert not ok and len(rounds) == 2 and len(rounds[0]) == 1 and len(rounds[1]) == 0
    print("PASS forward_not_fair")


def test_multistep_seeding():
    # X1=empty, X2={0}, Y1={0,1}, Y2={2}; y0 reaches y2 only via y1 (needs step 2!)
    h = q(1, 2)
    X = PBWA(1, {0}, ["a"], {"a": [[ONE]]}, [ONE])
    Y = PBWA(3, {2}, ["a"], {"a": [[h, h, ZERO], [ZERO, h, h], [ZERO, ZERO, ONE]]}, [ONE, ZERO, ZERO])
    ok, A, Z_seq, rounds = decide_fair_simulation(X, Y)
    assert ok
    verify_S1_to_S5(X, Y, A, Z_seq)
    # Confirm (y0, x0) cannot be positive at step 1
    assert Z_seq[1][0][0] == ZERO
    assert q_gt(Z_seq[2][0][0], ZERO)
    seq, lam = build_damped_and_tail(X, Y, A, Z_seq, m_max=20)
    print(f"PASS multistep_seeding (rounds={len(rounds)}, Z1={[r[0] for r in Z_seq[1]]}, Z2={[r[0] for r in Z_seq[2]]})")


def test_coupled_x1_x2():
    # X1={0}, X2={1}, Y1={0}, Y2={1}, transitions coupling X1->X2 and Y1->Y2
    h = q(1, 2)
    X = PBWA(2, {1}, ["a"], {"a": [[h, h], [ZERO, ONE]]}, [ONE, ZERO])
    Y = PBWA(2, {1}, ["a"], {"a": [[h, h], [ZERO, ONE]]}, [ONE, ZERO])
    ok, A, Z_seq, _ = decide_fair_simulation(X, Y)
    assert ok
    verify_S1_to_S5(X, Y, A, Z_seq)
    build_damped_and_tail(X, Y, A, Z_seq, m_max=15)
    # Also test exact A = identity
    I2 = [[ONE, ZERO], [ZERO, ONE]]
    ok_id, A_id, Z_id, _ = decide_fair_simulation(X, Y, fixed_A=I2)
    assert ok_id
    verify_S1_to_S5(X, Y, A_id, Z_id)
    build_damped_and_tail(X, Y, A_id, Z_id, m_max=15)
    print("PASS coupled_x1_x2")


def test_partial_pruning():
    # X1=empty, X2={0,1}, Y1={0}, Y2={1}; x0 goes to x0 with y0->y1 (good), x1 self-loops with letter b where y0->y0 (bad)
    h = q(1, 2)
    MX_a = [[ONE, ZERO], [ZERO, ZERO]]
    MX_b = [[ZERO, ZERO], [ZERO, ONE]]
    MY_a = [[h, h], [ZERO, ONE]]
    MY_b = [[ONE, ZERO], [ZERO, ONE]]
    # Put x0 as accepting, x1 as accepting; Y2 has y1 with b-loop=1, so C(b) at (y0, x1) = 0?
    # Wait: if y1 has A[y1][x1] > 0, then MY_a[y0][y1]=1/2 feeds (y0,x1) via a, NOT via b!
    # To block (y0, x1) on b: make y0 only go to y0 on b, and give y0->y1 = 0 on b and A[y1][x1]=0? No, Y2 can map to x1.
    # Make X2={0,1}, Y1={0}, Y2=empty? No, then x0 fails too.
    # Make X1=empty, X2={0,1}, Y1={0,1}, Y2={2}, where y0->y2 (a,1), y1->y1 (b,1), y2->y2 (a,1):
    # (y0, x0) seeded on a via y2; (y1, x1) blocked on b because MY_b[y1]=[0,1,0] (no y2)!
    MX_a = [[ONE, ZERO], [ZERO, ZERO]]
    MX_b = [[ZERO, ZERO], [ZERO, ONE]]
    MY_a = [[ZERO, ZERO, ONE], [ZERO, ZERO, ZERO], [ZERO, ZERO, ONE]]
    MY_b = [[ZERO, ZERO, ZERO], [ZERO, ONE, ZERO], [ZERO, ZERO, ZERO]]
    # For (y0, x0): init_X = [1, 0], init_Y = [1, 0, 0] -> YES; for init_X = [0, 1], init_Y = [0, 1, 0] -> NO!
    X_yes = PBWA(2, {0, 1}, ["a", "b"], {"a": MX_a, "b": MX_b}, [ONE, ZERO])
    X_no = PBWA(2, {0, 1}, ["a", "b"], {"a": MX_a, "b": MX_b}, [ZERO, ONE])
    Y_yes = PBWA(3, {2}, ["a", "b"], {"a": MY_a, "b": MY_b}, [ONE, ZERO, ZERO])
    Y_no = PBWA(3, {2}, ["a", "b"], {"a": MY_a, "b": MY_b}, [ZERO, ONE, ZERO])
    ok_y, A_y, Z_y, r_y = decide_fair_simulation(X_yes, Y_yes)
    assert ok_y and A_y[1][1] == ZERO and q_gt(A_y[0][0], ZERO)
    assert len(r_y) == 2 and (1, 1) in r_y[0] and (1, 1) not in r_y[1]
    verify_S1_to_S5(X_yes, Y_yes, A_y, Z_y)
    build_damped_and_tail(X_yes, Y_yes, A_y, Z_y, m_max=10)
    ok_n, _, _, r_n = decide_fair_simulation(X_no, Y_no)
    assert not ok_n and len(r_n) == 2
    print(f"PASS partial_pruning (|r_y[0]|={len(r_y[0])}, |r_y[1]|={len(r_y[1])})")


def test_non_lattice_S3():
    # Show feasible set of V in (S3) is NOT closed under entrywise max!
    # X1={0,1,2}, X2=empty, Y1={0}, Y2={1}, m00=0, m10=1/2, m20=1/2, MY=[[1/2,1/2],[0,1]].
    # A=[[1/3,1/3,1/3],[1/3,1/3,1/3]] satisfies (1)-(2); C=[1/6,0,0].
    # Col 0 of (S3): (1/2) v1 + (1/2) v2 <= (1/2) v0 + 1/6.
    # V1=[0,1/3,0]: 1/6 <= 1/6 (OK). V2=[0,0,1/3]: 1/6 <= 1/6 (OK).
    # max(V1,V2)=[0,1/3,1/3]: 1/3 > 1/6 (FAIL!).
    h = q(1, 2)
    t = q(1, 3)
    X = PBWA(3, set(), ["a"], {"a": [
        [ZERO, ZERO, ZERO],
        [h, ZERO, ZERO],
        [h, ZERO, ZERO],
    ]}, [t, t, t])
    Y = PBWA(2, {1}, ["a"], {"a": [[h, h], [ZERO, ONE]]}, [ONE, ZERO])
    A = [[t, t, t], [t, t, t]]
    V1 = [[ZERO, t, ZERO]]
    V2 = [[ZERO, ZERO, t]]
    Vmax = [[ZERO, t, t]]
    verify_def412_prefix(X, Y, A, [V1])
    verify_def412_prefix(X, Y, A, [V2])
    failed = False
    try:
        verify_def412_prefix(X, Y, A, [Vmax])
    except AssertionError:
        failed = True
    assert failed, "max(V1, V2) should violate (3b)"
    print("PASS non_lattice_S3")


def test_strict_W11_lift():
    # Direct algebraic check of Step 3 lift when W11 < A11 strictly on a valid matrix A!
    # X1={0}, X2={1}, Y1={0}, Y2={1}, M_X(a)=[[1,0],[0,1]], M_Y(a)=[[1/2,1/2],[0,1]]
    # A = [[1, 1], [1, 1]] -> W11 = [[0]] satisfies (3b), (3d) with A12 = [[1]] (since C(a) = [1/2, 1/2])!
    h = q(1, 2)
    X = PBWA(2, {1}, ["a"], {"a": [[ONE, ZERO], [ZERO, ONE]]}, [h, h])
    Y = PBWA(2, {1}, ["a"], {"a": [[h, h], [ZERO, ONE]]}, [ONE, ZERO])
    A = [[h, h], [h, h]]
    # Simulate a support-compacted sequence Y^(0..K) for W1 = [[0, 1/2]] (so W11 = 0 < 1/2 = A11)
    Y0 = [[ZERO, ZERO]]
    Y1 = [[ZERO, q(1, 4)]]
    Y2 = [[ZERO, q(1, 4)]]
    # Damping with K=2
    Z_star = [
        mat_scale(q(1, 8), Y0),
        mat_add(mat_scale(q(1, 8), Y0), mat_scale(q(1, 16), Y1)),
        mat_add(mat_scale(q(1, 8), Y0), mat_add(mat_scale(q(1, 16), Y1), mat_scale(q(1, 32), Y2))),
    ]
    lam = q_mul(q(1, 8), q_mul(q(1, 4), h))  # 1/64
    assert mat_le(mat_scale(lam, [[ZERO, h]]), Z_star[2])
    Z_lifted = [mat_scale(h, Z_star[d]) for d in range(3)]
    Z_lifted.append([[q_add(q_mul(h, Z_star[2][0][0]), q_mul(q_mul(h, lam), A[0][0])), Z_star[2][0][1]]])
    verify_S1_to_S5(X, Y, A, Z_lifted)
    seq, lam2 = build_damped_and_tail(X, Y, A, Z_lifted, m_max=10)
    assert q_gt(seq[-1][0][0], ZERO) and q_gt(seq[-1][0][1], ZERO)
    print(f"PASS strict_W11_lift (Z3={Z_lifted[3]}, lam2={lam2[0]}/{lam2[1]})")


def test_alpha_zero_and_two_letter():
    # alpha = 0 (A_12 = 0, A_11 > 0)
    X1 = PBWA(2, {1}, ["a"], {"a": [[ONE, ZERO], [ZERO, ONE]]}, [ONE, ZERO])
    Y1 = PBWA(2, {1}, ["a"], {"a": [[ONE, ZERO], [ZERO, ONE]]}, [ONE, ZERO])
    ok1, A1, Z1, _ = decide_fair_simulation(X1, Y1)
    assert ok1
    verify_S1_to_S5(X1, Y1, A1, Z1)
    build_damped_and_tail(X1, Y1, A1, Z1, m_max=5)
    # 2-letter YES where letter b is needed to seed (y0, x0) and letter a swaps x0 <-> x1
    h = q(1, 2)
    qtr = q(1, 4)
    X2 = PBWA(2, {0, 1}, ["a", "b"], {
        "a": [[ZERO, h], [h, ZERO]],
        "b": [[h, ZERO], [ZERO, ZERO]],
    }, [h, h])
    Y2 = PBWA(2, {1}, ["a", "b"], {
        "a": [[qtr, qtr], [ZERO, h]],
        "b": [[qtr, qtr], [ZERO, h]],
    }, [ONE, ZERO])
    ok2, A2, Z2, _ = decide_fair_simulation(X2, Y2)
    assert ok2
    verify_S1_to_S5(X2, Y2, A2, Z2)
    build_damped_and_tail(X2, Y2, A2, Z2, m_max=15)
    # 2-letter NO: change b on Y2 so y0->y0 with 1/2 (no y1), blocking x0 seeding on b!
    Y2_no = PBWA(2, {1}, ["a", "b"], {
        "a": [[qtr, qtr], [ZERO, h]],
        "b": [[h, ZERO], [ZERO, ZERO]],
    }, [ONE, ZERO])
    ok3, _, _, _ = decide_fair_simulation(X2, Y2_no)
    assert not ok3
    # Edge case Y1 = empty (all Y accepting)
    X_e = PBWA(2, {0, 1}, ["a"], {"a": [[h, h], [h, h]]}, [h, h])
    Y_e = PBWA(1, {0}, ["a"], {"a": [[ONE]]}, [ONE])
    ok4, A4, Z4, _ = decide_fair_simulation(X_e, Y_e)
    assert ok4
    verify_S1_to_S5(X_e, Y_e, A4, Z4)
    print("PASS alpha_zero_and_two_letter")


if __name__ == "__main__":
    test_example_4_14()
    test_forward_not_fair()
    test_multistep_seeding()
    test_coupled_x1_x2()
    test_partial_pruning()
    test_non_lattice_S3()
    test_strict_W11_lift()
    test_alpha_zero_and_two_letter()
    print("ALL_CHECKS_PASSED")
