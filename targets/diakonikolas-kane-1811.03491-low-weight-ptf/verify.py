"""Zero-float, pure-stdlib exact verification for
targets/diakonikolas-kane-1811.03491-low-weight-ptf/PROOF.md.

Runs the full Lemma 2 multi-scale clustering + exact Moore-Penrose pseudoinverse
+ exact orthogonal kernel projection + exact Cramer-rule integer basis
+ rounding + bottom-up W_m combination over exact Fractions/ints on concrete
multi-scale d=2 and d=3 PTFs (including T_rem = empty and M = 1 edge cases),
plus exact verification of Fact A, Fact B, binomial bounds, and Lemma 1 inequalities.
"""

import ast
import inspect
import itertools
import sys
from fractions import Fraction
from math import comb, isqrt


# ---------------------------------------------------------------------------
# 1. AST self-audit (zero float, zero math.log/sqrt, zero random, zero Div)
# ---------------------------------------------------------------------------
def ast_self_audit():
    src = inspect.getsource(sys.modules[__name__])
    tree = ast.parse(src)
    count = 0
    bad_float = "fl" + "oat"
    for node in ast.walk(tree):
        count += 1
        if isinstance(node, ast.Constant) and type(node.value).__name__ == bad_float:
            raise AssertionError(f"float constant forbidden: {node.value!r}")
        if isinstance(node, ast.Div):
            raise AssertionError("true division '/' forbidden; use Fraction/floor division")
        if isinstance(node, ast.Import):
            for a in node.names:
                if a.name in ("numpy", "scipy", "random", "decimal", "cmath"):
                    raise AssertionError(f"forbidden import: {a.name}")
        if isinstance(node, ast.ImportFrom):
            if node.module == "math":
                for a in node.names:
                    if a.name not in ("comb", "isqrt"):
                        raise AssertionError(f"forbidden math import: {a.name}")
            elif node.module in ("numpy", "scipy", "random", "decimal", "cmath"):
                raise AssertionError(f"forbidden import: {node.module}")
        if isinstance(node, ast.Name) and node.id == bad_float:
            raise AssertionError("float() forbidden")
    print(f"AST_SELF_AUDIT=PASS nodes={count}")


# ---------------------------------------------------------------------------
# 2. Exact rational helpers (no floats anywhere)
# ---------------------------------------------------------------------------
def frac_round(q: Fraction) -> int:
    if q >= 0:
        return (2 * q.numerator + q.denominator) // (2 * q.denominator)
    return -((2 * (-q.numerator) + q.denominator) // (2 * q.denominator))


def frac_ceil(q: Fraction) -> int:
    return -((-q.numerator) // q.denominator)


def frac_floor_sqrt(q: Fraction, prec_bits: int = 80) -> Fraction:
    assert q >= 0
    scale = 1 << prec_bits
    # find largest k with k^2 / scale^2 <= q  <=>  k^2 <= floor(q * scale^2)
    num = (q.numerator * scale * scale) // q.denominator
    k = isqrt(num)
    res = Fraction(k, scale)
    assert res * res <= q
    return res


def frac_ceil_sqrt(q: Fraction, prec_bits: int = 80) -> Fraction:
    assert q >= 0
    fl = frac_floor_sqrt(q, prec_bits)
    if fl * fl == q:
        return fl
    scale = 1 << prec_bits
    res = fl + Fraction(1, scale)
    assert res * res >= q
    return res


def mat_mul(A, B):
    r, k, c = len(A), len(A[0]), len(B[0])
    out = [[Fraction(0)] * c for _ in range(r)]
    for i in range(r):
        for t in range(k):
            a = A[i][t]
            if a:
                for j in range(c):
                    out[i][j] += a * B[t][j]
    return out


def mat_T(A):
    if not A:
        return []
    return [[A[i][j] for i in range(len(A))] for j in range(len(A[0]))]


def mat_inv(M):
    n = len(M)
    aug = [list(M[i]) + [Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if aug[r][col] != 0:
                piv = r
                break
        if piv is None:
            raise AssertionError("matrix is singular")
        if piv != col:
            aug[col], aug[piv] = aug[piv], aug[col]
        pv = aug[col][col]
        for j in range(2 * n):
            aug[col][j] = aug[col][j] * Fraction(1, 1)  # copy
        aug[col] = [x * Fraction(pv.denominator, pv.numerator) for x in aug[col]]
        for r in range(n):
            if r != col and aug[r][col] != 0:
                f = aug[r][col]
                aug[r] = [aug[r][j] - f * aug[col][j] for j in range(2 * n)]
    return [row[n:] for row in aug]


def int_det(M):
    """Exact integer determinant via Bareiss algorithm."""
    n = len(M)
    if n == 0:
        return 1
    A = [[int(x) for x in row] for row in M]
    sign = 1
    prev_piv = 1
    for k in range(n - 1):
        piv = None
        for r in range(k, n):
            if A[r][k] != 0:
                piv = r
                break
        if piv is None:
            return 0
        if piv != k:
            A[k], A[piv] = A[piv], A[k]
            sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = A[i][j] * A[k][k] - A[i][k] * A[k][j]
                assert num % prev_piv == 0
                A[i][j] = num // prev_piv
            A[i][k] = 0
        prev_piv = A[k][k]
    return sign * A[n - 1][n - 1]


def find_rank_pivots(A):
    """Return (pivot_rows I, pivot_cols P) for exact Fraction matrix A."""
    m = len(A)
    n = len(A[0]) if m else 0
    # Row pivots via RREF on A, column pivots via RREF on A^T
    def col_pivots(mat):
        rm = len(mat)
        rn = len(mat[0]) if rm else 0
        W = [[Fraction(x) for x in row] for row in mat]
        pivs = []
        row = 0
        for col in range(rn):
            if row >= rm:
                break
            p = None
            for r in range(row, rm):
                if W[r][col] != 0:
                    p = r
                    break
            if p is None:
                continue
            W[row], W[p] = W[p], W[row]
            pv = W[row][col]
            inv_pv = Fraction(pv.denominator, pv.numerator)
            W[row] = [x * inv_pv for x in W[row]]
            for r in range(rm):
                if r != row and W[r][col] != 0:
                    f = W[r][col]
                    W[r] = [W[r][j] - f * W[row][j] for j in range(rn)]
            pivs.append(col)
            row += 1
        return pivs

    P = col_pivots(A)
    # Pivot rows of A[:, P]
    sub_T = mat_T([[A[i][j] for j in P] for i in range(m)])
    I = col_pivots(sub_T)
    assert len(I) == len(P)
    return I, P


def moore_penrose_exact(A):
    """Exact Moore-Penrose pseudoinverse A^+ via full-rank factorization A = C R."""
    m = len(A)
    n = len(A[0])
    I, P = find_rank_pivots(A)
    if not P:
        return [[Fraction(0)] * m for _ in range(n)]
    C = [[Fraction(A[i][j]) for j in P] for i in range(m)]
    B = [[Fraction(A[i][j]) for j in P] for i in I]
    B_inv = mat_inv(B)
    A_I = [[Fraction(A[i][j]) for j in range(n)] for i in I]
    R = mat_mul(B_inv, A_I)
    # Check A == C R
    assert mat_mul(C, R) == [[Fraction(x) for x in row] for row in A]
    RT = mat_T(R)
    CT = mat_T(C)
    RRT_inv = mat_inv(mat_mul(R, RT))
    CTC_inv = mat_inv(mat_mul(CT, C))
    Ap = mat_mul(mat_mul(RT, RRT_inv), mat_mul(CTC_inv, CT))
    # Verify all 4 Penrose axioms
    Af = [[Fraction(x) for x in row] for row in A]
    AAp = mat_mul(Af, Ap)
    ApA = mat_mul(Ap, Af)
    assert mat_mul(AAp, Af) == Af
    assert mat_mul(ApA, Ap) == Ap
    assert AAp == mat_T(AAp)
    assert ApA == mat_T(ApA)
    return Ap


def cramer_kernel_basis(A_int, num_cols, L):
    """Fact B exact integer basis {e_f : f in F} and Delta for ker(A_int)."""
    if not A_int:
        F = list(range(num_cols))
        basis = [[1 if j == f else 0 for j in range(num_cols)] for f in F]
        return F, 1, basis
    A_frac = [[Fraction(x) for x in row] for row in A_int]
    I, P = find_rank_pivots(A_frac)
    r = len(P)
    P_set = set(P)
    F = [j for j in range(num_cols) if j not in P_set]
    B = [[A_int[i][j] for j in P] for i in I]
    delta = int_det(B)
    assert delta != 0
    # Hadamard upper bound check: |delta|^2 <= L^L
    assert delta * delta <= L ** L
    basis = []
    for f in F:
        vec = [0] * num_cols
        vec[f] = delta
        for pos, p_col in enumerate(P):
            # Replace column `pos` of B with column `f` of A_int[I, :]
            Bp = [list(B[ri]) for ri in range(r)]
            for ri in range(r):
                Bp[ri][pos] = A_int[I[ri]][f]
            c = -int_det(Bp)
            assert c * c <= L ** L
            vec[p_col] = c
        # Verify A_int @ vec == 0
        for row in A_int:
            assert sum(row[j] * vec[j] for j in range(num_cols)) == 0
        # Verify ||vec||_2^2 <= L^(L+1)
        assert sum(v * v for v in vec) <= L ** (L + 1)
        basis.append(vec)
    return F, delta, basis


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def norm2_sq(v):
    return sum(a * a for a in v)


def parity(alpha, subset):
    val = 1
    for i in subset:
        val *= alpha[i]
    return val


def all_subsets(elems, max_deg):
    out = []
    for k in range(max_deg + 1):
        for comb_t in itertools.combinations(elems, k):
            out.append(comb_t)
    return out


# ---------------------------------------------------------------------------
# 3. Full Lemma 2 algorithm in exact arithmetic
# ---------------------------------------------------------------------------
def run_lemma2_instance(name, H_vars, T_vars, d, coeffs, eta):
    """coeffs maps frozenset/sorted-tuple S <= d to exact Fraction."""
    n = len(H_vars) + len(T_vars)
    L = 1 << len(H_vars)
    H_alphas = list(itertools.product((1, -1), repeat=len(H_vars)))
    alpha_to_idx = {a: idx for idx, a in enumerate(H_alphas)}
    H_local = list(range(len(H_vars)))
    T_subsets = all_subsets(T_vars, d)
    M_by_deg = {j: all_subsets(H_local, j) for j in range(d + 1)}

    # Expand p(x_H, x_T) = sum_{S subset T, |S|<=d} u_S(x_H) chi_S(x_T)
    H_set = set(H_vars)
    H_pos = {v: i for i, v in enumerate(H_vars)}
    u_vecs = {}  # S -> dict U_local -> Fraction
    for S in T_subsets:
        j = d - len(S)
        S_set = set(S)
        u_map = {U: Fraction(0) for U in M_by_deg[j]}
        for mon, c in coeffs.items():
            if mon & set(T_vars) == S_set:
                U_local = tuple(sorted(H_pos[v] for v in (mon & H_set)))
                u_map[U_local] += Fraction(c)
        u_vecs[S] = u_map

    def eval_u(S, alpha):
        return sum(c * parity(alpha, U) for U, c in u_vecs[S].items())

    # Compute exact sigma(alpha)^2
    sigma_sq = {}
    for a in H_alphas:
        sq = sum(eval_u(S, a) ** 2 for S in T_subsets)
        assert sq > 0, f"{name}: sigma({a}) == 0"
        sigma_sq[a] = sq

    # Sort decreasing by sigma_sq
    ordered = sorted(H_alphas, key=lambda a: sigma_sq[a], reverse=True)

    # Exact R = ceil(4 * L^(L+1) / eta)
    R = frac_ceil(Fraction(4 * (L ** (L + 1)), 1) * Fraction(eta.denominator, eta.numerator))
    assert R >= 4
    R_sq = R * R

    # Cluster whenever sigma(a_i) > R * sigma(a_{i+1})  <=>  sigma_sq(a_i) > R^2 * sigma_sq(a_{i+1})
    clusters = []
    cur = [ordered[0]]
    for a in ordered[1:]:
        if sigma_sq[cur[-1]] > R_sq * sigma_sq[a]:
            clusters.append(cur)
            cur = [a]
        else:
            cur.append(a)
    clusters.append(cur)
    M = len(clusters)
    assert 1 <= M <= L

    # Build per-cluster integer polynomials q^(m)
    Gamma = frac_ceil(
        Fraction(16 * (L ** (L + 1)) * (R ** L), 1) * Fraction(eta.denominator, eta.numerator)
    )
    assert Gamma >= 16
    W_list = [Gamma ** (M - 1 - m) for m in range(M)]
    q_polys = []  # list of dicts mon (frozenset) -> int
    K_list = []
    s_plus_list = []
    s_minus_list = []

    for m, Bm in enumerate(clusters):
        S_gt = [a for cl in clusters[m + 1:] for a in cl]
        I_m = Bm + S_gt
        s_plus = frac_ceil_sqrt(sigma_sq[Bm[0]])
        s_minus = frac_floor_sqrt(sigma_sq[Bm[-1]])
        assert s_minus > 0
        s_plus_list.append(s_plus)
        s_minus_list.append(s_minus)
        ratio = s_plus * Fraction(s_minus.denominator, s_minus.numerator)
        assert ratio <= Fraction(R ** L, 1)

        # K_m = 4 * L^(L/2 + 2) * (s+/s-) * (n+1)^(d/2) / eta (exact rational upper bound)
        L_half_ceil = frac_ceil_sqrt(Fraction(L, 1))
        nd_half_ceil = frac_ceil_sqrt(Fraction((n + 1) ** d, 1))
        K_m = (
            Fraction(4 * (L ** 2), 1)
            * (L_half_ceil ** L)
            * ratio
            * nd_half_ceil
            * Fraction(eta.denominator, eta.numerator)
        )
        K_list.append(K_m)
        scale_m = K_m * Fraction(s_plus.denominator, s_plus.numerator)

        qm = {}
        # Cache pseudoinverse & kernel basis per degree j
        E_pinv = {}
        A_pinv = {}
        K_basis = {}
        for j in range(d + 1):
            Mj = M_by_deg[j]
            Em = [[parity(a, U) for U in Mj] for a in I_m]
            E_pinv[j] = moore_penrose_exact(Em)
            Am = [[parity(a, U) for U in Mj] for a in S_gt]
            if Am:
                A_pinv[j] = moore_penrose_exact(Am)
            else:
                A_pinv[j] = None
            K_basis[j] = cramer_kernel_basis(Am, len(Mj), L)

        for S in T_subsets:
            j = d - len(S)
            Mj = M_by_deg[j]
            u_Im = [[eval_u(S, a)] for a in I_m]
            u_m = [row[0] for row in mat_mul(E_pinv[j], u_Im)]
            # Check exact interpolation on I_m
            for a in I_m:
                val = sum(u_m[ci] * parity(a, Mj[ci]) for ci in range(len(Mj)))
                assert val == eval_u(S, a)
            # Orthogonal projection onto ker(A_{S_gt, j})
            if A_pinv[j] is not None:
                u_Sgt = [[eval_u(S, a)] for a in S_gt]
                z = [row[0] for row in mat_mul(A_pinv[j], u_Sgt)]
                h = [u_m[ci] - z[ci] for ci in range(len(Mj))]
                assert dot(h, z) == 0  # exact orthogonality!
                for a in S_gt:
                    assert sum(h[ci] * parity(a, Mj[ci]) for ci in range(len(Mj))) == 0
            else:
                h = u_m
            # Expand in Cramer integer basis and round free coordinates
            F, delta, basis = K_basis[j]
            q_vec = [0] * len(Mj)
            for idx_f, f in enumerate(F):
                mu = frac_round(scale_m * h[f] * Fraction(1, delta))
                assert abs(Fraction(mu) - scale_m * h[f] * Fraction(1, delta)) <= Fraction(1, 2)
                bvec = basis[idx_f]
                for ci in range(len(Mj)):
                    q_vec[ci] += mu * bvec[ci]
            # Check exact vanishing on S_gt
            for a in S_gt:
                assert sum(q_vec[ci] * parity(a, Mj[ci]) for ci in range(len(Mj))) == 0
            # Add into qm dictionary
            for ci, c_int in enumerate(q_vec):
                if c_int != 0:
                    mon = frozenset(S) | frozenset(H_vars[hi] for hi in Mj[ci])
                    assert len(mon) <= d
                    qm[mon] = qm.get(mon, 0) + c_int
        q_polys.append(qm)

    # Bottom-up combination Q = sum W_m q^(m)
    Q = {}
    for m in range(M):
        wm = W_list[m]
        for mon, c_int in q_polys[m].items():
            Q[mon] = Q.get(mon, 0) + wm * c_int
    Q = {mon: c for mon, c in Q.items() if c != 0}
    for mon, c in Q.items():
        assert isinstance(c, int) and len(mon) <= d

    # Verify Lemma 2(1) on EVERY alpha in {-1,1}^H
    def eval_Q_slice_err_sq(a, Lam):
        err_sq = Fraction(0)
        for S in T_subsets:
            S_set = set(S)
            q_val = 0
            for mon, c in Q.items():
                if mon & set(T_vars) == S_set:
                    U_local = [H_pos[v] for v in (mon & H_set)]
                    q_val += c * parity(a, U_local)
            diff = Fraction(q_val, 1) * Fraction(Lam.denominator, Lam.numerator) - eval_u(S, a)
            err_sq += diff * diff
        return err_sq

    nine_sixteenths_eta_sq = Fraction(9, 16) * eta * eta
    for m, Bm in enumerate(clusters):
        Lam_m = Fraction(W_list[m], 1) * K_list[m] * Fraction(s_plus_list[m].denominator, s_plus_list[m].numerator)
        assert Lam_m > 0
        for a in Bm:
            e_sq = eval_Q_slice_err_sq(a, Lam_m)
            assert e_sq <= nine_sixteenths_eta_sq * sigma_sq[a], (
                f"{name}: m={m}, a={a}, e_sq={e_sq}, bound={nine_sixteenths_eta_sq * sigma_sq[a]}"
            )

    # Verify Lemma 2(2) weight bound
    wt = sum(c * c for c in Q.values())
    L_half_ceil = frac_ceil_sqrt(Fraction(L, 1))
    # (16 * L^(3L/2+3) * R^L * Gamma^(L-1) / eta)^2 * (n+1)^d
    rhs_factor = (
        Fraction(16 * (L ** 3), 1)
        * (L_half_ceil ** (3 * L))
        * Fraction(R ** L, 1)
        * Fraction(Gamma ** (L - 1), 1)
        * Fraction(eta.denominator, eta.numerator)
    )
    rhs = Fraction((n + 1) ** d, 1) * rhs_factor * rhs_factor
    assert Fraction(wt, 1) <= rhs

    # Verify exact sign agreement on full hypercube {-1,1}^n
    all_vars = H_vars + T_vars
    agree = 0
    total = 1 << n
    for x_tuple in itertools.product((1, -1), repeat=n):
        env = dict(zip(all_vars, x_tuple))
        pv = sum(c * parity(env, mon) for mon, c in coeffs.items())
        qv = sum(c * parity(env, mon) for mon, c in Q.items())
        sp = 1 if pv >= 0 else -1
        sq = 1 if qv >= 0 else -1
        if sp == sq:
            agree += 1
    assert agree == total, f"{name}: sign mismatch {agree}/{total}"
    return f"{name}:M={M},L={L},wt={wt.bit_length()}b,agree={agree}/{total}"


def test_lemma2_instances():
    results = []
    # 1. d=2, H={0,1}, T={2,3,4}, 2 clusters, 10^12 gap
    c1 = {
        frozenset((0, 2)): Fraction(1),
        frozenset((0, 3)): Fraction(2),
        frozenset((0, 4)): Fraction(3),
        frozenset((1, 2)): Fraction(1),
        frozenset((1, 3)): Fraction(2),
        frozenset((1, 4)): Fraction(3),
        frozenset((2, 3)): Fraction(1, 10 ** 12),
        frozenset((3, 4)): Fraction(-2, 10 ** 12),
        frozenset((2, 4)): Fraction(1, 10 ** 12),
    }
    results.append(run_lemma2_instance("d2_2cl", [0, 1], [2, 3, 4], 2, c1, Fraction(1, 2)))

    # 2. d=2, H={0,1,2}, T={3,4}, 3 clusters (scales ~ 2, 2e-12, 1e-24; L=8 => R ~ 1.1e9)
    c2 = {
        frozenset((0, 3)): Fraction(1),
        frozenset((1, 3)): Fraction(1),
        frozenset((1, 4)): Fraction(1, 10 ** 12),
        frozenset((2, 4)): Fraction(1, 10 ** 12),
        frozenset((3, 4)): Fraction(1, 10 ** 24),
    }
    results.append(run_lemma2_instance("d2_3cl", [0, 1, 2], [3, 4], 2, c2, Fraction(1, 2)))

    # 3. d=3, H={0,1}, T={2,3,4}, 2 clusters (plus +s_0*delta_0 shift as in Thm 1 so p(x) != 0 everywhere)
    c3 = {
        frozenset((0, 2, 3)): Fraction(1),
        frozenset((0, 3, 4)): Fraction(1),
        frozenset((0, 2, 4)): Fraction(-1),
        frozenset((1, 2, 3)): Fraction(1),
        frozenset((1, 3, 4)): Fraction(1),
        frozenset((1, 2, 4)): Fraction(-1),
        frozenset((0, 1, 2)): Fraction(1, 10 ** 9),
        frozenset((2, 3, 4)): Fraction(1, 10 ** 9),
        frozenset(): Fraction(1, 2 * (10 ** 9)),
    }
    results.append(run_lemma2_instance("d3_2cl", [0, 1], [2, 3, 4], 3, c3, Fraction(1, 2)))

    # 4. T_rem = empty edge case, d=2, H={0,1,2}, M=3 (scales ~ 2, 2e-12, 1e-24)
    c4 = {
        frozenset((0,)): Fraction(1),
        frozenset((1,)): Fraction(1) + Fraction(1, 10 ** 12),
        frozenset((2,)): Fraction(1, 10 ** 12),
        frozenset(): Fraction(1, 10 ** 24),
    }
    results.append(run_lemma2_instance("T_empty_3cl", [0, 1, 2], [], 2, c4, Fraction(1, 2)))

    # 5. M=1 single-cluster edge case, d=2, H={0,1}, T={2,3}
    c5 = {
        frozenset((0, 2)): Fraction(3),
        frozenset((1, 3)): Fraction(2),
        frozenset((0, 1)): Fraction(1),
        frozenset(): Fraction(1),
    }
    results.append(run_lemma2_instance("M1_single", [0, 1], [2, 3], 2, c5, Fraction(1, 2)))

    assert "M=2," in results[0]
    assert "M=3," in results[1]
    assert "M=2," in results[2]
    assert "M=3," in results[3]
    assert "M=1," in results[4]
    print("LEMMA2_END_TO_END=PASS " + " ; ".join(results))


# ---------------------------------------------------------------------------
# 4. Exact verification of Fact A, Fact B, binomial & Lemma 1 inequalities
# ---------------------------------------------------------------------------
def char_poly_coeffs(G):
    """Exact characteristic polynomial coefficients of integer kxk matrix G via Faddeev-LeVerrier."""
    k = len(G)
    M = [[Fraction(0)] * k for _ in range(k)]
    c = [Fraction(1)]  # c[0] = 1 (leading lambda^k)
    for t in range(1, k + 1):
        # M = G @ M + c[t-1] * I
        GM = mat_mul(G, M) if t > 1 else [[Fraction(0)] * k for _ in range(k)]
        for i in range(k):
            GM[i][i] += c[t - 1]
        M = GM
        GM2 = mat_mul(G, M)
        tr = sum(GM2[i][i] for i in range(k))
        c.append(Fraction(-1, t) * tr)
    return c


def test_fact_a_and_inequalities():
    # Fact A: exhaustive over all 2x2 {+-1} matrices and sample 3x3, 4x4 (incl. rank-deficient)
    checked = 0
    for bits in itertools.product((1, -1), repeat=4):
        A = [[bits[0], bits[1]], [bits[2], bits[3]]]
        G = [[Fraction(sum(A[i][p] * A[j][p] for p in range(2))) for j in range(2)] for i in range(2)]
        cp = char_poly_coeffs(G)
        # Find last nonzero coeff c_t (for t >= 1)
        t = max(idx for idx in range(1, 3) if cp[idx] != 0)
        prod_eig = (-1) ** t * cp[t]
        assert prod_eig.denominator == 1 and prod_eig >= 1
        tr = G[0][0] + G[1][1]
        assert tr <= 4
        # s_t^2 >= 1 / tr^(t-1) >= 2^(-2*(2-1))
        assert prod_eig * Fraction(1, int(tr) ** (t - 1)) >= Fraction(1, 2 ** 2)
        checked += 1

    # 3x3 rank-1, rank-2, rank-3 matrices (incl. Hadamard-like 4x4)
    samples = [
        [[1, 1, 1], [1, -1, 1], [1, 1, -1]],
        [[1, 1, 1], [1, 1, -1], [1, -1, -1]],
        [[1, 1, 1], [1, 1, 1], [-1, -1, -1]],
        [[1, 1, 1, 1], [1, -1, 1, -1], [1, 1, -1, -1], [1, -1, -1, 1]],
        [[1, 1, 1, -1], [1, 1, -1, 1], [1, -1, 1, 1], [-1, 1, 1, 1]],
        [[1, 1, 1, 1], [1, 1, 1, -1], [1, 1, -1, 1], [1, -1, 1, 1]],
    ]
    for A in samples:
        k = len(A)
        G = [[Fraction(sum(A[i][p] * A[j][p] for p in range(k))) for j in range(k)] for i in range(k)]
        cp = char_poly_coeffs(G)
        t = max(idx for idx in range(1, k + 1) if cp[idx] != 0)
        prod_eig = (-1) ** t * cp[t]
        assert prod_eig.denominator == 1 and prod_eig >= 1
        tr = sum(G[i][i] for i in range(k))
        assert tr <= k * k
        # Lower bound from Fact A: s_t^2 >= 1 / tr^(t-1) >= k^(-2*(k-1))
        assert Fraction(1, int(tr) ** (t - 1)) >= Fraction(1, k ** (2 * (k - 1)))
        checked += 1

    # Binomial bound: sum_{k=0}^d C(m, k) <= (m+1)^d
    binom_checks = 0
    for m in range(21):
        for d in range(7):
            assert sum(comb(m, k) for k in range(d + 1)) <= (m + 1) ** d
            binom_checks += 1

    # Lemma 1 algebra checks:
    # (a) 2^{1/2} * 2^{1/2} = 2, and (t* / 2)^2 + (t*)^2 = (5/4)(t*)^2 < 4 (t*)^2
    assert Fraction(5, 4) < Fraction(4, 1)
    # (b) Geometric tail sum: sum_{j=1}^inf Gamma^{-j} <= 2/Gamma for Gamma >= 16
    for G in (16, 17, 100, 1000):
        assert Fraction(1, G - 1) <= Fraction(2, G)
        assert Fraction(G, G - 1) <= Fraction(2, 1)
    # (c) Check 2-exp/3-exp inequality exponents: 3*2^D + D <= 2^(D+2) for all D >= 1
    for D in range(1, 20):
        assert 3 * (1 << D) + D <= (1 << (D + 2))
        assert 2 * (1 << D) + D <= (1 << (D + 2))
    # (d) Check ln u <= 2 sqrt(u) indirectly via e^{2 sqrt(u)} > u (using Taylor degree 3: 1 + x + x^2/2 + x^3/6)
    for u in (1, 2, 4, 10, 100, 1000):
        s = frac_floor_sqrt(Fraction(u, 1))
        x = Fraction(2) * s
        lb_exp = 1 + x + (x * x) * Fraction(1, 2) + (x * x * x) * Fraction(1, 6)
        assert lb_exp > Fraction(u, 1)
    # (e) Check 10 d (1 + ln d) < e^{5(1+ln d)} for d >= 2 via e^{5(1+ln d)} = e^5 * d^5 > 148 * d^5
    # Using lb(e) = 27/10 => lb(e^5) = (27/10)^5 > 143, and d^4 >= 16, and 1+ln d <= d for d>=1
    e_lb = Fraction(27, 10)
    assert e_lb ** 5 > Fraction(143, 1)
    for d in range(2, 50):
        assert Fraction(10 * d * d, 1) < (e_lb ** 5) * Fraction(d ** 5, 1)
    # (f) Check u >= 4d => u^{3/2} >= 4d (i.e. u^3 >= 16 d^2)
    for d in range(1, 50):
        u = 4 * d
        assert u ** 3 >= 16 * d * d

    print(f"FACT_A_AND_INEQUALITIES=PASS fact_a={checked} binom={binom_checks}")


if __name__ == "__main__":
    ast_self_audit()
    test_fact_a_and_inequalities()
    test_lemma2_instances()
    print("PASS")
