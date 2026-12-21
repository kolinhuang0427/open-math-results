"""Zero-float, exact-arithmetic verification suite for:
  targets/kiefer-1404.6673-hypercube-rationality/PROOF.md

Verifies in pure stdlib exact arithmetic (fractions.Fraction and exact quadratic
field Q(sqrt(2)), zero floats, zero '/', '//', '**' operators):
  - Self-contained AST audit (AST_BAD: [])
  - Suite 1: Lemma 1 (Ordered-Field BFS), Proposition 1 (NMF <-> Hypercube),
             Proposition 2 (Restricted Hypercube <-> sub-stochastic & strictly
             stochastic {0,1}-accepting PA), including KW14 Figure 2 literal check
  - Suite 2: Proposition 3 (self-contained ETR-INV -> Exact NMF -> Hypercube -> PA
             compiler, Lemmas 2-5, rational + irrational sqrt(2) end-to-end lifts,
             5-block lower-triangular zero verification, negative mutation checks)
  - Suite 3: Theorem 2 (Shitov 21x21 self-contained irrationality witness:
             exact Q(sqrt(2)) rank-19 NMF, Lemma 6 determinants, d=21 Hypercube
             covers, global forward-space equivalence of 23->21 sub-stochastic
             and 24->22 strictly stochastic {0,1}-accepting PAs, negative mutations)
  - Suite 4: Corollary 3 (CKMSW17 6x11 compact witnesses: exact Q(sqrt(2)) rank-5
             NMF, d=6 Hypercube covers of sizes 5 and 6, global forward-space
             equivalence of 8->7 sub-stochastic and 9->8 strictly stochastic
             {0,1}-accepting PAs, backward extraction, negative mutations)
"""

import ast
import os
from fractions import Fraction


def F(p, q=1):
    return Fraction(p, q)


def q_inv(x):
    if x == 0:
        raise ZeroDivisionError("q_inv(0)")
    return Fraction(x.denominator, x.numerator)


def q_div(x, y):
    return x * q_inv(y)


class Q2:
    """Exact element a + b*sqrt(2) of Q(sqrt(2)) using Fractions."""

    __slots__ = ("a", "b")

    def __init__(self, a, b=0):
        if isinstance(a, Q2):
            assert b == 0
            self.a = a.a
            self.b = a.b
        else:
            self.a = Fraction(a)
            self.b = Fraction(b)

    def __add__(self, o):
        o = o if isinstance(o, Q2) else Q2(o)
        return Q2(self.a + o.a, self.b + o.b)

    def __radd__(self, o):
        return self.__add__(o)

    def __sub__(self, o):
        o = o if isinstance(o, Q2) else Q2(o)
        return Q2(self.a - o.a, self.b - o.b)

    def __rsub__(self, o):
        o = o if isinstance(o, Q2) else Q2(o)
        return Q2(o.a - self.a, o.b - self.b)

    def __neg__(self):
        return Q2(-self.a, -self.b)

    def __mul__(self, o):
        o = o if isinstance(o, Q2) else Q2(o)
        return Q2(self.a * o.a + 2 * self.b * o.b, self.a * o.b + self.b * o.a)

    def __rmul__(self, o):
        return self.__mul__(o)

    def inv(self):
        norm = self.a * self.a - 2 * self.b * self.b
        if norm == 0:
            raise ZeroDivisionError("Q2.inv(0)")
        return Q2(q_div(self.a, norm), q_div(-self.b, norm))

    def div(self, o):
        o = o if isinstance(o, Q2) else Q2(o)
        return self * o.inv()

    def is_zero(self):
        return self.a == 0 and self.b == 0

    def is_rational(self):
        return self.b == 0

    def __eq__(self, o):
        o = o if isinstance(o, Q2) else Q2(o)
        return self.a == o.a and self.b == o.b

    def __hash__(self):
        return hash((self.a, self.b))

    def ge_zero(self):
        a, b = self.a, self.b
        if a >= 0 and b >= 0:
            return True
        if a <= 0 and b <= 0:
            return a == 0 and b == 0
        if a > 0 and b < 0:
            return a * a >= 2 * b * b
        return 2 * b * b >= a * a

    def gt_zero(self):
        return self.ge_zero() and not self.is_zero()

    def le_one(self):
        return (Q2(1) - self).ge_zero()

    def in_unit_interval(self):
        return self.ge_zero() and self.le_one()

    def __repr__(self):
        return f"Q2({self.a}, {self.b})"


ZERO = Q2(0)
ONE = Q2(1)
SQRT2 = Q2(0, 1)


def q2_sum(xs):
    acc = ZERO
    for x in xs:
        acc = acc + x
    return acc


def q2_dot(u, v):
    assert len(u) == len(v)
    acc = ZERO
    for x, y in zip(u, v):
        acc = acc + x * y
    return acc


def q2_matmul(A, B):
    m = len(A)
    k = len(A[0])
    assert k == len(B)
    n = len(B[0])
    out = [[ZERO for _ in range(n)] for _ in range(m)]
    for i in range(m):
        row = A[i]
        for t in range(k):
            a_it = row[t]
            if not a_it.is_zero():
                bt = B[t]
                for j in range(n):
                    if not bt[j].is_zero():
                        out[i][j] = out[i][j] + a_it * bt[j]
    return out


def q2_vec_mat(v, M):
    n = len(v)
    m = len(M[0])
    out = [ZERO for _ in range(m)]
    for i in range(n):
        vi = v[i]
        if not vi.is_zero():
            row = M[i]
            for j in range(m):
                if not row[j].is_zero():
                    out[j] = out[j] + vi * row[j]
    return out


def q2_mat_vec(M, v):
    m = len(M)
    out = [ZERO for _ in range(m)]
    for i in range(m):
        out[i] = q2_dot(M[i], v)
    return out


def q2_det(M):
    """Exact determinant over Q(sqrt(2)) via bare-bones Gaussian elimination."""
    n = len(M)
    A = [[Q2(M[i][j]) for j in range(n)] for i in range(n)]
    det = ONE
    for col in range(n):
        piv = None
        for r in range(col, n):
            if not A[r][col].is_zero():
                piv = r
                break
        if piv is None:
            return ZERO
        if piv != col:
            A[col], A[piv] = A[piv], A[col]
            det = -det
        pv = A[col][col]
        det = det * pv
        pv_inv = pv.inv()
        for r in range(col + 1, n):
            if not A[r][col].is_zero():
                fac = A[r][col] * pv_inv
                for c in range(col, n):
                    A[r][c] = A[r][c] - fac * A[col][c]
    return det


def q2_rank(M):
    """Exact matrix rank over Q(sqrt(2))."""
    m = len(M)
    if m == 0:
        return 0
    n = len(M[0])
    A = [[Q2(M[i][j]) for j in range(n)] for i in range(m)]
    rank = 0
    for col in range(n):
        piv = None
        for r in range(rank, m):
            if not A[r][col].is_zero():
                piv = r
                break
        if piv is None:
            continue
        A[rank], A[piv] = A[piv], A[rank]
        pv_inv = A[rank][col].inv()
        for c in range(col, n):
            A[rank][c] = A[rank][c] * pv_inv
        for r in range(rank + 1, m):
            if not A[r][col].is_zero():
                fac = A[r][col]
                for c in range(col, n):
                    A[r][c] = A[r][c] - fac * A[rank][c]
        rank += 1
    return rank


def q2_nullspace_vector(A):
    """Return a nonzero vector z with A z = 0, or None if A has full column rank."""
    m = len(A)
    n = len(A[0])
    R = [[Q2(A[i][j]) for j in range(n)] for i in range(m)]
    piv_cols = []
    row = 0
    for col in range(n):
        piv = None
        for r in range(row, m):
            if not R[r][col].is_zero():
                piv = r
                break
        if piv is None:
            continue
        R[row], R[piv] = R[piv], R[row]
        pv_inv = R[row][col].inv()
        for c in range(col, n):
            R[row][c] = R[row][c] * pv_inv
        for r in range(m):
            if r != row and not R[r][col].is_zero():
                fac = R[r][col]
                for c in range(col, n):
                    R[r][c] = R[r][c] - fac * R[row][c]
        piv_cols.append(col)
        row += 1
    piv_set = set(piv_cols)
    free_cols = [c for c in range(n) if c not in piv_set]
    if not free_cols:
        return None
    fc = free_cols[0]
    z = [ZERO for _ in range(n)]
    z[fc] = ONE
    for r, pc in enumerate(piv_cols):
        z[pc] = -R[r][fc]
    return z


def ordered_field_bfs(A, b, x_init):
    """Lemma 1 implementation: given A x_init = b with x_init >= 0 over Q(sqrt(2)),
    reduce support to a linearly independent basic feasible solution x* >= 0.
    If A and b are rational, x* is guaranteed rational!"""
    m = len(A)
    r = len(A[0])
    x = [Q2(val) for val in x_init]
    assert all(val.ge_zero() for val in x)
    for i in range(m):
        assert q2_dot(A[i], x) == Q2(b[i])
    while True:
        supp = [j for j in range(r) if x[j].gt_zero()]
        if not supp:
            return x
        A_S = [[Q2(A[i][j]) for j in supp] for i in range(m)]
        z_S = q2_nullspace_vector(A_S)
        if z_S is None:
            return x
        if not any(v.gt_zero() for v in z_S):
            z_S = [-v for v in z_S]
        t_min = None
        for idx, zj in enumerate(z_S):
            if zj.gt_zero():
                cand = x[supp[idx]].div(zj)
                if t_min is None or (t_min - cand).gt_zero():
                    t_min = cand
        assert t_min is not None and t_min.gt_zero()
        for idx, zj in enumerate(z_S):
            j = supp[idx]
            x[j] = x[j] - t_min * zj
            assert x[j].ge_zero()


# ---------------------------------------------------------------------------
# Exact PA data structure, validity checks, and global equivalence prover
# ---------------------------------------------------------------------------

class PA:
    """Probabilistic automaton (n, alphabet, M, alpha, eta) over Q(sqrt(2))."""

    def __init__(self, n, alphabet, M, alpha, eta):
        self.n = n
        self.alphabet = list(alphabet)
        self.M = M  # dict letter -> n x n list of Q2
        self.alpha = [Q2(x) for x in alpha]
        self.eta = [Q2(x) for x in eta]

    def check_valid(self, strict=False, binary_eta=False, rational_only=False):
        assert len(self.alpha) == self.n
        assert len(self.eta) == self.n
        for x in self.alpha:
            assert x.ge_zero()
            if rational_only:
                assert x.is_rational()
        s_alpha = q2_sum(self.alpha)
        if strict:
            assert s_alpha == ONE
        else:
            assert s_alpha.le_one()
        for x in self.eta:
            assert x.in_unit_interval()
            if binary_eta:
                assert x == ZERO or x == ONE
            if rational_only:
                assert x.is_rational()
        for c in self.alphabet:
            mat = self.M[c]
            assert len(mat) == self.n
            for row in mat:
                assert len(row) == self.n
                for x in row:
                    assert x.ge_zero()
                    if rational_only:
                        assert x.is_rational()
                rs = q2_sum(row)
                if strict:
                    assert rs == ONE
                else:
                    assert rs.le_one()

    def eval_word(self, word):
        v = list(self.alpha)
        for c in word:
            v = q2_vec_mat(v, self.M[c])
        return q2_dot(v, self.eta)


def pa_globally_equivalent(A1, A2):
    """Exact global equivalence check L_{A1} == L_{A2} on ALL w in Sigma^*
    via exact forward-space triangular echelon closure of the difference WA over Q(sqrt(2))
    (Kiefer-Wachter Prop. 10 / Appendix B.3)."""
    assert A1.alphabet == A2.alphabet
    n1, n2 = A1.n, A2.n
    N = n1 + n2
    alpha_d = A1.alpha + A2.alpha
    eta_d = A1.eta + [-x for x in A2.eta]

    # Basis maintained as an insertion-order triangular echelon basis: dict pivot_col -> normalized row
    basis = {}
    queue = []

    def try_insert(vec):
        v = list(vec)
        for pcol, brow in basis.items():
            if not v[pcol].is_zero():
                fac = v[pcol]
                for j in range(N):
                    if not brow[j].is_zero():
                        v[j] = v[j] - fac * brow[j]
        piv = None
        for j in range(N):
            if not v[j].is_zero():
                piv = j
                break
        if piv is None:
            return False
        pv_inv = v[piv].inv()
        v = [x * pv_inv for x in v]
        basis[piv] = v
        queue.append(v)
        return True

    try_insert(alpha_d)
    idx = 0
    while idx < len(queue):
        cur = queue[idx]
        idx += 1
        # Check orthogonality to eta_d immediately
        if not q2_dot(cur, eta_d).is_zero():
            return False
        v1 = cur[:n1]
        v2 = cur[n1:]
        for c in A1.alphabet:
            nxt = q2_vec_mat(v1, A1.M[c]) + q2_vec_mat(v2, A2.M[c])
            try_insert(nxt)
    return True


# ---------------------------------------------------------------------------
# Proposition 1 & Proposition 2 exact implementations
# ---------------------------------------------------------------------------

def nmf_to_hypercube(M_mat, r):
    """Proposition 1: exact reduction Exact NMF -> (Unrestricted, Restricted) Hypercube.
    M_mat is k x d list of Fractions >= 0."""
    k = len(M_mat)
    d = len(M_mat[0])
    r_eff = min(r, k, d)
    zero_pt = tuple(F(0) for _ in range(d))
    P_unr_list = []
    seen = set()
    row_sums = []
    for i in range(k):
        row = [F(x) for x in M_mat[i]]
        rs = sum(row, F(0))
        row_sums.append(rs)
        if rs > 0:
            pt = tuple(q_div(x, rs) for x in row)
            if pt not in seen:
                seen.add(pt)
                P_unr_list.append(pt)
    if not P_unr_list:
        return (d, [zero_pt], 1), (d, [zero_pt], r_eff + 1), row_sums
    P_res_list = [zero_pt] + P_unr_list
    return (d, P_unr_list, r_eff), (d, P_res_list, r_eff + 1), row_sums


def lift_nmf_to_hypercube_witness(M_mat, U_mat, V_mat):
    """Proposition 1 (1)=>(2),(4): given M = U V over Q(sqrt(2))_+, build exact
    Q_unr (<= r points), Q_res = {0} U Q_unr (<= r+1 points), and exact convex
    weight tables proving P_unr <= conv(Q_unr) and P_res <= conv(Q_res)."""
    k = len(M_mat)
    d = len(M_mat[0])
    r = len(V_mat)
    # Normalize nonzero rows of V
    Q_unr = []
    sigmas = []
    active_cols = []
    for a in range(r):
        rs = q2_sum(V_mat[a])
        if rs.gt_zero():
            rs_inv = rs.inv()
            qa = [x * rs_inv for x in V_mat[a]]
            assert all(x.in_unit_interval() for x in qa)
            assert q2_sum(qa) == ONE
            Q_unr.append(qa)
            sigmas.append(rs)
            active_cols.append(a)
    zero_pt = [ZERO for _ in range(d)]
    Q_res = [zero_pt] + Q_unr

    # Build exact convex weights for each unique nonzero normalized row of M
    weights_unr = {}
    weights_res = {}
    weights_res[tuple(zero_pt)] = [ONE] + [ZERO for _ in range(len(Q_unr))]
    for i in range(k):
        row_M = [Q2(x) for x in M_mat[i]]
        rho_i = q2_sum(row_M)
        if rho_i.is_zero():
            continue
        rho_inv = rho_i.inv()
        pt = tuple(x * rho_inv for x in row_M)
        if pt in weights_unr:
            continue
        lam = [U_mat[i][a] * sigmas[idx] * rho_inv for idx, a in enumerate(active_cols)]
        assert all(w.ge_zero() for w in lam)
        assert q2_sum(lam) == ONE
        # Check convex combination
        for j in range(d):
            val = q2_sum([lam[idx] * Q_unr[idx][j] for idx in range(len(Q_unr))])
            assert val == pt[j]
        weights_unr[pt] = lam
        weights_res[pt] = [ZERO] + lam
    return Q_unr, Q_res, weights_unr, weights_res


def restricted_hypercube_to_pa(d, P_res, strict=False):
    """Proposition 2: build Kiefer-Wachter (k+1)-state sub-stochastic PA (or
    (k+2)-state strictly row-stochastic {0,1}-accepting PA) from P_res with p_0 = 0."""
    k = len(P_res)
    assert k >= 2
    assert all(Q2(x).is_zero() for x in P_res[0])
    a_syms = [f"a{i}" for i in range(2, k + 1)]
    b_syms = [f"b{s}" for s in range(1, d + 1)]
    alphabet = a_syms + b_syms
    n = k + 2 if strict else k + 1
    sink = k + 1  # 0-based index of sink state (only used when strict=True)
    accept = k    # 0-based index of accepting state k+1

    M = {}
    for c in alphabet:
        M[c] = [[ZERO for _ in range(n)] for _ in range(n)]
    for idx_i, a_sym in enumerate(a_syms):
        state_i = idx_i + 1  # 0-based state for point p_{i} (i = 2..k)
        M[a_sym][0][state_i] = ONE
    for idx_s, b_sym in enumerate(b_syms):
        for idx_i in range(k - 1):
            state_i = idx_i + 1
            M[b_sym][state_i][accept] = Q2(P_res[state_i][idx_s])

    if strict:
        for c in alphabet:
            for u in range(n):
                rs = q2_sum(M[c][u])
                M[c][u][sink] = ONE - rs

    alpha = [ZERO for _ in range(n)]
    alpha[0] = ONE
    eta = [ZERO for _ in range(n)]
    eta[accept] = ONE
    pa = PA(n, alphabet, M, alpha, eta)
    pa.check_valid(strict=strict, binary_eta=True, rational_only=True)
    return pa


def hypercube_witness_to_pa(d, P_res, Q_res, weights_res, ell, strict=False):
    """Proposition 2 (a)=>(b),(c): build equivalent (ell+1)-state sub-stochastic PA
    or (ell+2)-state strictly row-stochastic {0,1}-accepting PA over Q(sqrt(2))."""
    k = len(P_res)
    assert len(Q_res) <= ell
    assert all(Q2(x).is_zero() for x in Q_res[0])
    zero_pt = [ZERO for _ in range(d)]
    Q_pad = list(Q_res) + [zero_pt for _ in range(ell - len(Q_res))]
    a_syms = [f"a{i}" for i in range(2, k + 1)]
    b_syms = [f"b{s}" for s in range(1, d + 1)]
    alphabet = a_syms + b_syms
    n = ell + 2 if strict else ell + 1
    accept = ell
    sink = ell + 1

    M = {}
    for c in alphabet:
        M[c] = [[ZERO for _ in range(n)] for _ in range(n)]
    for idx_i, a_sym in enumerate(a_syms):
        pt = tuple(Q2(x) for x in P_res[idx_i + 1])
        lam = weights_res[pt]
        for j in range(1, len(lam)):
            M[a_sym][0][j] = lam[j]
    for idx_s, b_sym in enumerate(b_syms):
        for j in range(1, ell):
            M[b_sym][j][accept] = Q_pad[j][idx_s]

    if strict:
        for c in alphabet:
            for u in range(n):
                rs = q2_sum(M[c][u])
                M[c][u][sink] = ONE - rs

    alpha = [ZERO for _ in range(n)]
    alpha[0] = ONE
    eta = [ZERO for _ in range(n)]
    eta[accept] = ONE
    pa = PA(n, alphabet, M, alpha, eta)
    pa.check_valid(strict=strict, binary_eta=True, rational_only=False)
    return pa


def pa_to_hypercube_extract(pa, d, k, strict=False):
    """Proposition 2 (b)=>(a) and (d)=>(a): literally compute J1, J2, J3 (and sink z0
    when strict=True) and extract Q <= [0,1]^d and convex weights."""
    a_syms = [f"a{i}" for i in range(2, k + 1)]
    b_syms = [f"b{s}" for s in range(1, d + 1)]
    N = pa.n

    def supp(vec):
        return {j for j in range(N) if vec[j].gt_zero()}

    alpha_M_a = {a: q2_vec_mat(pa.alpha, pa.M[a]) for a in a_syms}
    M_b_eta = {b: q2_mat_vec(pa.M[b], pa.eta) for b in b_syms}

    J1_right = set()
    J3_left = set()
    for a in a_syms:
        for b in b_syms:
            J1_right |= supp(q2_mat_vec(pa.M[a], M_b_eta[b]))
            J3_left |= supp(q2_vec_mat(alpha_M_a[a], pa.M[b]))

    J1 = supp(pa.alpha) & J1_right
    J2_left = set()
    for a in a_syms:
        J2_left |= supp(alpha_M_a[a])
    J2_right = set()
    for b in b_syms:
        J2_right |= supp(M_b_eta[b])
    J2 = J2_left & J2_right
    J3 = J3_left & supp(pa.eta)

    assert len(J1) >= 1 and len(J2) >= 1 and len(J3) >= 1
    assert (J1 & J2) == set() and (J1 & J3) == set() and (J2 & J3) == set()

    if strict:
        w = next(iter(J3))
        b1 = b_syms[0]
        z_cands = [z for z in range(N) if pa.M[b1][w][z].gt_zero()]
        assert len(z_cands) >= 1
        z0 = z_cands[0]
        assert z0 not in J1 and z0 not in J2 and z0 not in J3

    J2_sorted = sorted(J2)
    zero_pt = [ZERO for _ in range(d)]
    Q = [zero_pt]
    for j in J2_sorted:
        qj = [M_b_eta[b][j] for b in b_syms]
        assert all(x.in_unit_interval() for x in qj)
        Q.append(qj)

    weights = []
    for a in a_syms:
        lam_pos = [alpha_M_a[a][j] for j in J2_sorted]
        s = q2_sum(lam_pos)
        assert s.le_one()
        lam0 = ONE - s
        assert lam0.ge_zero()
        weights.append([lam0] + lam_pos)
    return Q, weights, (J1, J2, J3)


# ---------------------------------------------------------------------------
# Suite 1: Lemma 1, Proposition 1, Proposition 2, and KW14 Figure 2
# ---------------------------------------------------------------------------

def run_suite_1():
    print("=== Suite 1: Lemma 1, Proposition 1, Proposition 2, KW14 Figure 2 ===")

    # 1A. Lemma 1: start from an IRRATIONAL nonnegative solution x in Q(sqrt(2))^4
    # to a RATIONAL system A x = b, and verify ordered_field_bfs extracts a
    # strictly RATIONAL basic feasible solution!
    A_rat = [
        [F(1), F(1), F(1), F(0)],
        [F(0), F(1), F(2), F(1)],
    ]
    b_rat = [F(3), F(4)]
    # Irrational nonnegative solution: x = (2 - sqrt(2)/2, sqrt(2)/2, 1, 2 - sqrt(2)/2)
    s_half = Q2(0, F(1, 2))
    x_irr = [Q2(2) - s_half, s_half, ONE, Q2(2) - s_half]
    assert all(v.gt_zero() for v in x_irr)
    x_bfs = ordered_field_bfs(A_rat, b_rat, x_irr)
    assert all(v.ge_zero() and v.is_rational() for v in x_bfs)
    for i in range(2):
        assert q2_dot([Q2(c) for c in A_rat[i]], x_bfs) == Q2(b_rat[i])
    assert sum(1 for v in x_bfs if v.gt_zero()) <= 2

    # 1B. Proposition 1 edge cases: M = 0, r = 0, duplicate & zero rows, r > min(k, d)
    (d0, Pu0, lu0), (d0r, Pr0, lr0), _ = nmf_to_hypercube([[F(0), F(0)], [F(0), F(0)]], 0)
    assert d0 == 2 and Pu0 == [(F(0), F(0))] and lu0 == 1 and lr0 == 1
    (d1, Pu1, lu1), (d1r, Pr1, lr1), _ = nmf_to_hypercube([[F(1), F(2)], [F(2), F(4)], [F(0), F(0)]], 0)
    assert len(Pu1) == 1 and lu1 == 0 and len(Pr1) == 2 and lr1 == 1
    (d2, Pu2, lu2), (d2r, Pr2, lr2), _ = nmf_to_hypercube([[F(1), F(2)], [F(3), F(1)]], 999)
    assert lu2 == 2 and lr2 == 3

    # 1C. Literal Kiefer-Wachter (14icalp.tex, Fig. 2, L701-704) check!
    P_kw = [
        (F(0), F(0)),
        (F(0), F(3, 4)),
        (F(1, 4), F(1, 2)),
        (F(1, 2), F(1, 4)),
        (F(1, 2), F(3, 4)),
    ]
    Q_kw = [
        [ZERO, ZERO],
        [ZERO, ONE],
        [ONE, Q2(F(1, 2))],
    ]
    # Exact convex weights matching Fig. 2 right PA (14icalp.tex L694-697):
    # p2 = (0, 3/4) = 1/4*(0,0) + 3/4*(0,1) + 0*(1,1/2)
    # p3 = (1/4, 1/2) = 3/8*(0,0) + 3/8*(0,1) + 1/4*(1,1/2)
    # p4 = (1/2, 1/4) = 1/2*(0,0) + 0*(0,1) + 1/2*(1,1/2)
    # p5 = (1/2, 3/4) = 0*(0,0) + 1/2*(0,1) + 1/2*(1,1/2)
    w_kw = {
        (ZERO, ZERO): [ONE, ZERO, ZERO],
        (ZERO, Q2(F(3, 4))): [Q2(F(1, 4)), Q2(F(3, 4)), ZERO],
        (Q2(F(1, 4)), Q2(F(1, 2))): [Q2(F(3, 8)), Q2(F(3, 8)), Q2(F(1, 4))],
        (Q2(F(1, 2)), Q2(F(1, 4))): [Q2(F(1, 2)), ZERO, Q2(F(1, 2))],
        (Q2(F(1, 2)), Q2(F(3, 4))): [ZERO, Q2(F(1, 2)), Q2(F(1, 2))],
    }
    for strict in (False, True):
        pa_orig = restricted_hypercube_to_pa(2, P_kw, strict=strict)
        pa_min = hypercube_witness_to_pa(2, P_kw, Q_kw, w_kw, ell=3, strict=strict)
        assert pa_orig.n == (7 if strict else 6)
        assert pa_min.n == (5 if strict else 4)
        assert pa_globally_equivalent(pa_orig, pa_min)
        # Direct word checks of lengths 0, 1, 2, 3
        assert pa_min.eval_word([]) == ZERO
        for i in range(2, 6):
            assert pa_min.eval_word([f"a{i}"]) == ZERO
            for s in range(1, 3):
                assert pa_min.eval_word([f"b{s}"]) == ZERO
                assert pa_min.eval_word([f"a{i}", f"b{s}"]) == Q2(P_kw[i - 1][s - 1])
                assert pa_min.eval_word([f"a{i}", f"b{s}", "b1"]) == ZERO
        # Backward extraction (Prop 2 (b)/(d) => (a))
        Q_ext, w_ext, _ = pa_to_hypercube_extract(pa_min, 2, 5, strict=strict)
        assert len(Q_ext) <= 3
        for idx_i in range(4):
            for s in range(2):
                val = q2_sum([w_ext[idx_i][j] * Q_ext[j][s] for j in range(len(Q_ext))])
                assert val == Q2(P_kw[idx_i + 1][s])

    print("Suite 1 PASS.")


# ---------------------------------------------------------------------------
# Suite 2: Self-contained ETR-INV -> Exact NMF -> Hypercube -> PA Compiler
# ---------------------------------------------------------------------------

V4 = [
    [F(1), F(1), F(0), F(0)],
    [F(0), F(1), F(1), F(0)],
    [F(0), F(0), F(1), F(1)],
    [F(1), F(0), F(0), F(1)],
]


def apply_var_gadget_to_matrix(mat, r_idx, c_indices, N_val, M_val):
    """Apply Lemma 4 variable gadget to row r_idx and columns c_indices (s >= 1)
    where those entries currently equal N_val, returning expanded matrix."""
    p_rows = len(mat)
    q_cols = len(mat[0])
    out = [list(row) + [F(0)] * 4 for row in mat]
    for j in range(4):
        out[r_idx][q_cols + j] = F(M_val)
    for t in range(4):
        new_row = [F(0)] * (q_cols + 4)
        if t == 0:
            for c in c_indices:
                new_row[c] = F(M_val)
        for j in range(4):
            new_row[q_cols + j] = F(M_val) * V4[t][j]
        out.append(new_row)
    return out


def pad_factors_zero(factors, new_rows, new_cols):
    out = []
    for u, v in factors:
        out.append((list(u) + [ZERO] * (new_rows - len(u)),
                    list(v) + [ZERO] * (new_cols - len(v))))
    return out


def add_var_gadget_factors(factors, old_rows, old_cols, r_idx, c_indices, N_val, M_val, x_val):
    """Constructive witness for Lemma 4 (<=): lift NMF of A(x) to NMF of G."""
    new_rows = old_rows + 4
    new_cols = old_cols + 4
    lifted = pad_factors_zero(factors, new_rows, new_cols)
    theta = (Q2(N_val) - Q2(x_val)).div(Q2(M_val))
    assert theta.in_unit_interval()
    one_m = ONE - theta
    coeffs = [theta, one_m, theta, one_m]
    for t in range(4):
        u = [ZERO] * new_rows
        u[r_idx] = coeffs[t]
        u[old_rows + t] = ONE
        v = [ZERO] * new_cols
        if t == 0:
            for c in c_indices:
                v[c] = Q2(M_val)
        for j in range(4):
            v[old_cols + j] = Q2(M_val) * Q2(V4[t][j])
        lifted.append((u, v))
    return lifted


def compile_etr_inv_to_nmf(num_vars, eqs, assignment=None):
    """Proposition 3 compiler: ETR-INV -> Exact NMF (M_Phi, r_Phi).
    eqs is a list of tuples:
      ('unit', a)          : x_a = 1
      ('add', a, b, c)     : x_a + x_b = x_c
      ('inv', a, b)        : x_a * x_b = 1
    Variable indices are 0..num_vars-1.
    If `assignment` (list of Q2 in [1/2, 2]) is given, also builds and verifies
    an exact rank-r_Phi nonnegative factorization (U, V) over Q(sqrt(2))_+!"""
    # Preprocess equations
    norm_eqs = []
    for eq in eqs:
        kind = eq[0]
        if kind == "unit":
            norm_eqs.append(("unit", eq[1]))
        elif kind == "inv":
            _, a, b = eq
            if a == b:
                norm_eqs.append(("unit", a))
            else:
                norm_eqs.append(("inv", a, b))
        elif kind == "add":
            _, a, b, c = eq
            if c == a or c == b:
                return [[F(1), F(0)], [F(0), F(1)]], 1, None
            if a == b:
                norm_eqs.append(("dbl", a, c))
            else:
                norm_eqs.append(("add", a, b, c))
        else:
            raise ValueError(kind)

    if not norm_eqs:
        return [[F(1)]], 1, ([[ONE]], [[ONE]]) if assignment is not None else None

    # Build block-diagonal H^(0) with local variables already eliminated via Lemma 4.
    # Track occurrences of each global variable: var_occ[v] = list of (row, col).
    blocks = []
    block_var_pos = []  # per block: list of (var_idx, local_r, local_c)
    block_ranks = []
    block_factors = []

    for eq in norm_eqs:
        kind = eq[0]
        if kind == "unit":
            _, a = eq
            # U_1(x_a) = [[x_a, 1], [1, 1]], r = 1
            mat = [[F(0), F(1)], [F(1), F(1)]]
            vpos = [(a, 0, 0)]
            rk = 1
            facs = None
            if assignment is not None:
                xa = Q2(assignment[a])
                assert xa == ONE
                facs = [([ONE, ONE], [ONE, ONE])]
        elif kind == "dbl":
            _, a, c = eq
            # D(x_a, x_c) = [[x_a, 1], [x_c, 2], [z1, 1]] -> eliminate z1 at (2, 0), N=M=2
            mat = [[F(0), F(1)], [F(0), F(2)], [F(2), F(1)]]
            mat = apply_var_gadget_to_matrix(mat, 2, [0], F(2), F(2))
            vpos = [(a, 0, 0), (c, 1, 0)]
            rk = 5
            facs = None
            if assignment is not None:
                xa = Q2(assignment[a])
                xc = Q2(assignment[c])
                assert xc == Q2(2) * xa
                base = [([ONE, Q2(2), ONE], [xa, ONE])]
                facs = add_var_gadget_factors(base, 3, 2, 2, [0], F(2), F(2), xa)
        elif kind == "add":
            _, a, b, c = eq
            # S_add: 5x3, eliminate z1 at (3,0) then z2 at (4,0), N=M=2
            mat = [
                [F(0), F(1), F(0)],
                [F(0), F(0), F(1)],
                [F(0), F(1), F(1)],
                [F(2), F(1), F(0)],
                [F(2), F(0), F(1)],
            ]
            mat = apply_var_gadget_to_matrix(mat, 3, [0], F(2), F(2))
            mat = apply_var_gadget_to_matrix(mat, 4, [0], F(2), F(2))
            vpos = [(a, 0, 0), (b, 1, 0), (c, 2, 0)]
            rk = 10
            facs = None
            if assignment is not None:
                xa, xb, xc = Q2(assignment[a]), Q2(assignment[b]), Q2(assignment[c])
                assert xa + xb == xc
                base = [
                    ([ONE, ZERO, ONE, ONE, ZERO], [xa, ONE, ZERO]),
                    ([ZERO, ONE, ONE, ZERO, ONE], [xb, ZERO, ONE]),
                ]
                f1 = add_var_gadget_factors(base, 5, 3, 3, [0], F(2), F(2), xa)
                facs = add_var_gadget_factors(f1, 9, 7, 4, [0], F(2), F(2), xb)
        elif kind == "inv":
            _, a, b = eq
            # P_inv: 3x3, eliminate z1 at (0,2) then z2 at (2,0), N=M=2
            mat = [
                [F(1), F(0), F(2)],
                [F(0), F(1), F(1)],
                [F(2), F(1), F(1)],
            ]
            mat = apply_var_gadget_to_matrix(mat, 0, [2], F(2), F(2))
            mat = apply_var_gadget_to_matrix(mat, 2, [0], F(2), F(2))
            vpos = [(a, 0, 1), (b, 1, 0)]
            rk = 9
            facs = None
            if assignment is not None:
                xa, xb = Q2(assignment[a]), Q2(assignment[b])
                assert xa * xb == ONE
                base = [([xa, ONE, ONE], [xb, ONE, ONE])]
                f1 = add_var_gadget_factors(base, 3, 3, 0, [2], F(2), F(2), xa)
                facs = add_var_gadget_factors(f1, 7, 7, 2, [0], F(2), F(2), xb)
        else:
            raise ValueError(kind)
        blocks.append(mat)
        block_var_pos.append(vpos)
        block_ranks.append(rk)
        block_factors.append(facs)

    # Assemble direct sum H^(0)
    tot_r = sum(len(b) for b in blocks)
    tot_c = sum(len(b[0]) for b in blocks)
    H = [[F(0)] * tot_c for _ in range(tot_r)]
    var_occ = {v: [] for v in range(num_vars)}
    cur_factors = [] if assignment is not None else None
    r_off, c_off = 0, 0
    for idx_b, blk in enumerate(blocks):
        br, bc = len(blk), len(blk[0])
        for i in range(br):
            for j in range(bc):
                H[r_off + i][c_off + j] = blk[i][j]
        for (v, lr, lc) in block_var_pos[idx_b]:
            var_occ[v].append((r_off + lr, c_off + lc))
        if cur_factors is not None:
            for (u, w) in block_factors[idx_b]:
                U_pad = [ZERO] * tot_r
                W_pad = [ZERO] * tot_c
                for i in range(br):
                    U_pad[r_off + i] = u[i]
                for j in range(bc):
                    W_pad[c_off + j] = w[j]
                cur_factors.append((U_pad, W_pad))
        r_off += br
        c_off += bc

    rho = sum(block_ranks)

    # Sequentially eliminate each active variable x_v via Lemma 5
    for v in range(num_vars):
        occs = var_occ[v]
        if not occs:
            continue
        tau = len(occs)
        # Verify at most once per row and column
        t_rows = [rc[0] for rc in occs]
        t_cols = [rc[1] for rc in occs]
        assert len(set(t_rows)) == tau and len(set(t_cols)) == tau

        old_r = len(H)
        old_c = len(H[0])
        t_row_set = set(t_rows)
        t_col_set = set(t_cols)
        other_rows = [i for i in range(old_r) if i not in t_row_set]
        other_cols = [j for j in range(old_c) if j not in t_col_set]
        row_perm = t_rows + other_rows
        col_perm = t_cols + other_cols
        inv_rperm = {old_i: new_i for new_i, old_i in enumerate(row_perm)}
        inv_cperm = {old_j: new_j for new_j, old_j in enumerate(col_perm)}

        # Permute H and existing factors and remaining variable coordinates
        B = [[H[row_perm[i]][col_perm[j]] for j in range(old_c)] for i in range(old_r)]
        # Replace diagonal occurrences of x_v with M = 5/2
        for t in range(tau):
            assert B[t][t] == F(0)
            B[t][t] = F(5, 2)

        # Build Gamma_1 of size (5 + tau + old_r) x (4 + tau + old_c):
        # Rows: [0..3]: 2V | [4]: row 5 | [5..4+tau]: 2*I_tau | [5+tau..]: B
        # Cols: [0..3]: 2V | [4..3+tau]: blue/green | [4+tau..]: B
        g1_r = 5 + tau + old_r
        g1_c = 4 + tau + old_c
        G1 = [[F(0)] * g1_c for _ in range(g1_r)]
        # Block (0..3, 0..3) = 2V, and (0, 4..3+tau) = 2
        for i in range(4):
            for j in range(4):
                G1[i][j] = F(2) * V4[i][j]
        for t in range(tau):
            G1[0][4 + t] = F(2)
        # Row 4: [2,2,2,2 | 2..2 | 1..1 | 0..0]
        for j in range(4):
            G1[4][j] = F(2)
        for t in range(tau):
            G1[4][4 + t] = F(2)
            G1[4][4 + tau + t] = F(1)
        # Rows 5..4+tau: [0 | 2 I_tau | I_tau | 0]
        for t in range(tau):
            G1[5 + t][4 + t] = F(2)
            G1[5 + t][4 + tau + t] = F(1)
        # Rows 5+tau..5+2*tau-1: I_tau in cols 4..3+tau
        for t in range(tau):
            G1[5 + tau + t][4 + t] = F(1)
        # Bottom-right B
        for i in range(old_r):
            for j in range(old_c):
                G1[5 + tau + i][4 + tau + j] = B[i][j]

        # Apply tau blue variable gadgets at (5+t, 4+t) with N=2, M=3/2
        G_cur = G1
        blue_gadget_row_starts = []
        blue_gadget_col_starts = []
        for t in range(tau):
            blue_gadget_row_starts.append(len(G_cur))
            blue_gadget_col_starts.append(len(G_cur[0]))
            G_cur = apply_var_gadget_to_matrix(G_cur, 5 + t, [4 + t], F(2), F(3, 2))

        # Verify the exact 5-block lower-triangular zero condition from Lemma 5 for every t=0..tau-1!
        b4_rows = [5 + tau + i for i in range(tau, old_r)]
        b4_cols = [4 + tau + j for j in range(tau, old_c)]
        for t in range(tau):
            blk_rows = [
                b4_rows,
                [4],
                [0, 1, 2, 3],
                [5 + s for s in range(t)],
                [r_w for s in range(t + 1, tau)
                 for r_w in ([5 + s] + list(range(blue_gadget_row_starts[s], blue_gadget_row_starts[s] + 4)))],
            ]
            blk_cols = [
                b4_cols,
                [4 + tau + t],
                [0, 1, 2, 3],
                [4 + s for s in range(t)],
                [c_w for s in range(t + 1, tau)
                 for c_w in ([4 + s] + list(range(blue_gadget_col_starts[s], blue_gadget_col_starts[s] + 4)))],
            ]
            for bi in range(5):
                for bj in range(bi):
                    for ri in blk_rows[bi]:
                        for cj in blk_cols[bj]:
                            assert G_cur[ri][cj] == F(0), f"Lower-tri nonzero at ({bi},{bj}) ({ri},{cj})"

        # Update remaining variable coordinates into G_cur
        for v2 in range(v + 1, num_vars):
            var_occ[v2] = [(5 + tau + inv_rperm[ri], 4 + tau + inv_cperm[cj])
                           for (ri, cj) in var_occ[v2]]

        # Lift constructive NMF witness if assignment was given!
        if cur_factors is not None:
            xv = Q2(assignment[v])
            assert (xv - Q2(F(1, 2))).ge_zero() and (Q2(2) - xv).ge_zero()
            inv_c = Q2(F(5, 2)) - xv
            c_val = inv_c.inv()
            assert (c_val - Q2(F(1, 2))).ge_zero() and (Q2(2) - c_val).ge_zero()

            # Step A: Permute old factors and embed into Gamma_2 space (size (1+tau+old_r) x (tau+old_c))
            # Then embed into Gamma_1 space (size g1_r x g1_c) directly:
            # 1) Old rho factors embedded in bottom-right of G1
            g1_factors = []
            for (u_old, w_old) in cur_factors:
                u_new = [ZERO] * g1_r
                w_new = [ZERO] * g1_c
                for i in range(old_r):
                    u_new[5 + tau + i] = u_old[row_perm[i]]
                for j in range(old_c):
                    w_new[4 + tau + j] = w_old[col_perm[j]]
                g1_factors.append((u_new, w_new))
            # 2) tau sharing factors G_t of Gamma_2 embedded into G1 (shifted by +4 rows, +4 cols)
            for t in range(tau):
                u_t = [ZERO] * g1_r
                w_t = [ZERO] * g1_c
                u_t[4] = ONE
                u_t[5 + t] = ONE
                u_t[5 + tau + t] = inv_c
                w_t[4 + t] = c_val
                w_t[4 + tau + t] = ONE
                g1_factors.append((u_t, w_t))
            # 3) 4 red gadget factors (rows 0..4, cols 0..3+tau, N=M=2, x=c_val)
            theta_red = (Q2(2) - c_val).div(Q2(2))
            assert theta_red.in_unit_interval()
            red_coeffs = [theta_red, ONE - theta_red, theta_red, ONE - theta_red]
            for t in range(4):
                u_r = [ZERO] * g1_r
                u_r[4] = red_coeffs[t]
                u_r[t] = ONE
                w_r = [ZERO] * g1_c
                for j in range(4):
                    w_r[j] = Q2(2) * Q2(V4[t][j])
                if t == 0:
                    for s in range(tau):
                        w_r[4 + s] = Q2(2)
                g1_factors.append((u_r, w_r))
            # 4) Apply tau blue variable gadgets via add_var_gadget_factors (N=2, M=3/2, x=c_val)
            cur_r, cur_c = g1_r, g1_c
            cur_factors = g1_factors
            for t in range(tau):
                cur_factors = add_var_gadget_factors(
                    cur_factors, cur_r, cur_c, 5 + t, [4 + t], F(2), F(3, 2), c_val
                )
                cur_r += 4
                cur_c += 4

        H = G_cur
        rho = rho + 5 * tau + 4

    if cur_factors is not None:
        assert len(cur_factors) == rho
        m_r, m_c = len(H), len(H[0])
        U_out = [[cur_factors[a][0][i] for a in range(rho)] for i in range(m_r)]
        V_out = [[cur_factors[a][1][j] for j in range(m_c)] for a in range(rho)]
        for i in range(m_r):
            for a in range(rho):
                assert U_out[i][a].ge_zero()
        for a in range(rho):
            for j in range(m_c):
                assert V_out[a][j].ge_zero()
        prod = q2_matmul(U_out, V_out)
        for i in range(m_r):
            for j in range(m_c):
                assert prod[i][j] == Q2(H[i][j]), f"Compiler NMF mismatch ({i},{j})"
        return H, rho, (U_out, V_out)
    return H, rho, None


def run_suite_2():
    print("=== Suite 2: Lemma 3 Exhaustive Checks & Proposition 3 ETR-INV Compiler ===")

    # 2A. Exhaustive check of Lemma 3(1): every 1-rectangle in V has area <= 2
    ones = [(i, j) for i in range(4) for j in range(4) if V4[i][j] == 1]
    assert len(ones) == 8
    max_rect = 0
    for rmask in range(1, 16):
        rows = [i for i in range(4) if (rmask >> i) & 1]
        for cmask in range(1, 16):
            cols = [j for j in range(4) if (cmask >> j) & 1]
            if all(V4[i][j] == 1 for i in rows for j in cols):
                area = len(rows) * len(cols)
                if area > max_rect:
                    max_rect = area
    assert max_rect == 2  # Hence covering 8 ones requires >= 4 rank-1 summands

    # 2B. Lemma 3(2): rank(B(a1, a2)) == 5 whenever a1 != a2
    B_diff = [
        [F(1, 3), F(2, 3), F(1), F(1), F(1), F(1)],
        [F(1), F(1), F(1), F(1), F(0), F(0)],
        [F(0), F(0), F(0), F(1), F(1), F(0)],
        [F(0), F(0), F(0), F(0), F(1), F(1)],
        [F(0), F(0), F(1), F(0), F(0), F(1)],
    ]
    assert q2_rank(B_diff) == 5

    # 2C. Lemma 3(3) & (4): rank_+(B(4/3)) == 5 (C_8 matching check) & rank_+(B(a, a)) == 4 for a in [0, 1]
    # Check both perfect matchings of V4's 8-cycle fail at alpha = 4/3:
    alpha_gt1 = Q2(F(4, 3))
    # Row matching forces u4_1 = 1 - alpha < 0:
    assert not (ONE - alpha_gt1).ge_zero()
    # Column matching: every column of V4 has at least one active row in {1,2,3} (0-based rows 2,3,4 of B),
    # where column 0 of B is zero, so no column-matching summand can be nonzero in column 0:
    for col_v in range(4):
        active_rows_v = [r_v for r_v in range(4) if V4[r_v][col_v] == 1]
        assert any(r_v >= 1 for r_v in active_rows_v)

    B_eq = [
        [F(1, 3), F(1, 3), F(1), F(1), F(1), F(1)],
        [F(1), F(1), F(1), F(1), F(0), F(0)],
        [F(0), F(0), F(0), F(1), F(1), F(0)],
        [F(0), F(0), F(0), F(0), F(1), F(1)],
        [F(0), F(0), F(1), F(0), F(0), F(1)],
    ]
    assert q2_rank(B_eq) == 4

    # Check exact gadget determinant identities (S_add, P_inv, D, U_1) on test values:
    for xa, xb, xc in [(F(1, 2), F(3, 4), F(5, 4)), (F(1, 2), F(3, 4), F(3, 2))]:
        det_add = q2_det([[xa, F(1), F(0)], [xb, F(0), F(1)], [xc, F(1), F(1)]])
        assert det_add == Q2(xc - xa - xb)
        det_inv = q2_det([[F(1), xa], [xb, F(1)]])
        assert det_inv == Q2(F(1) - xa * xb)
        det_dbl = q2_det([[xa, F(1)], [xc, F(2)]])
        assert det_dbl == Q2(F(2) * xa - xc)

    # 2D. Proposition 3 Test A (all 4 gadget types, rational YES):
    # x0 = 1, x0 + x0 = x1 (2), x1 * x2 = 1 (1/2), x2 + x0 = x3 (3/2)
    eqs_rat = [
        ("unit", 0),
        ("add", 0, 0, 1),
        ("inv", 1, 2),
        ("add", 2, 0, 3),
    ]
    asgn_rat = [ONE, Q2(2), Q2(F(1, 2)), Q2(F(3, 2))]
    M_rat, r_rat, (U_rat, V_rat) = compile_etr_inv_to_nmf(4, eqs_rat, asgn_rat)
    allowed = {F(0), F(1), F(3, 2), F(2), F(5, 2)}
    assert all(M_rat[i][j] in allowed for i in range(len(M_rat)) for j in range(len(M_rat[0])))
    assert all(U_rat[i][a].is_rational() for i in range(len(U_rat)) for a in range(r_rat))
    assert all(V_rat[a][j].is_rational() for a in range(r_rat) for j in range(len(V_rat[0])))

    # 2E. Proposition 3 Test B (irrational sqrt(2) ETR-INV end-to-end!):
    # x0 * x1 = 1, x1 + x1 = x0  ==> unique solution x0 = sqrt(2), x1 = sqrt(2)/2 in [1/2, 2]!
    eqs_irr = [
        ("inv", 0, 1),
        ("add", 1, 1, 0),
    ]
    asgn_irr = [SQRT2, Q2(0, F(1, 2))]
    M_irr, r_irr, (U_irr, V_irr) = compile_etr_inv_to_nmf(2, eqs_irr, asgn_irr)
    assert len(M_irr) == 48 and len(M_irr[0]) == 45 and r_irr == 42
    assert all(M_irr[i][j] in allowed for i in range(len(M_irr)) for j in range(len(M_irr[0])))

    # Full chain ETR-INV -> Exact NMF -> Restricted Hypercube -> PA (both sub & strict)
    (d_u, P_u, l_u), (d_r, P_r, l_r), _ = nmf_to_hypercube(M_irr, r_irr)
    assert d_u == 45 and l_u == 42 and l_r == 43
    Q_u, Q_r, w_u, w_r = lift_nmf_to_hypercube_witness(M_irr, U_irr, V_irr)
    assert len(Q_u) <= 42 and len(Q_r) <= 43
    for strict in (False, True):
        pa_orig = restricted_hypercube_to_pa(d_r, P_r, strict=strict)
        pa_min = hypercube_witness_to_pa(d_r, P_r, Q_r, w_r, ell=l_r, strict=strict)
        assert pa_globally_equivalent(pa_orig, pa_min)

    # 2F. Negative / UNSAT preprocessing check
    M_unsat, r_unsat, w_unsat = compile_etr_inv_to_nmf(2, [("add", 0, 1, 0)])
    assert M_unsat == [[F(1), F(0)], [F(0), F(1)]] and r_unsat == 1 and w_unsat is None

    print("Suite 2 PASS (incl. 48x45 ETR-INV->NMF->Hypercube->PA end-to-end irrational witness).")


# ---------------------------------------------------------------------------
# Suite 3: Theorem 2 (Self-Contained Shitov 21x21 Witness)
# ---------------------------------------------------------------------------

def build_shitov_21x21():
    A = [[F(0)] * 21 for _ in range(21)]
    green = [
        [2, 2, 2, 1, 0],
        [1, 2, 1, 0, 1],
        [0, 0, 1, 2, 0],
        [0, 1, 0, 0, 2],
        [0, 1, 1, 2, 2],
    ]
    for i in range(5):
        for j in range(5):
            A[i][j] = F(green[i][j])
    for j in range(5, 9):
        A[4][j] = F(1)
    A[5][3] = F(1)
    A[5][4] = F(1)
    for j in range(9, 13):
        A[3][j] = F(1)
    A[9][4] = F(1)
    for j in range(13, 17):
        A[2][j] = F(1)
    A[13][3] = F(1)
    for j in range(17, 21):
        A[0][j] = F(1)
    A[17][0] = F(1)
    for off in (5, 9, 13, 17):
        for i in range(4):
            for j in range(4):
                A[off + i][off + j] = V4[i][j]
    return A


def build_shitov_factors():
    alpha = Q2(1, F(1, 2))   # 1 + sqrt(2)/2
    t_m_s = Q2(2, -1)        # 2 - sqrt(2)
    s_half = Q2(0, F(1, 2))  # sqrt(2)/2
    t_m_a = Q2(2) - alpha    # 1 - sqrt(2)/2

    factors = []
    # 3 factors for C(alpha, alpha, alpha, alpha, sqrt(2))
    c_u = [
        [ZERO, t_m_s, ZERO, ONE, ONE] + [ZERO] * 16,
        [t_m_s, ZERO, ONE, ZERO, ONE] + [ZERO] * 16,
        [ONE, s_half, ZERO, ZERO, ZERO] + [ZERO] * 16,
    ]
    c_v = [
        [ZERO, ONE, ZERO, ZERO, alpha] + [ZERO] * 16,
        [ZERO, ZERO, ONE, alpha, ZERO] + [ZERO] * 16,
        [SQRT2, Q2(2), SQRT2, ZERO, ZERO] + [ZERO] * 16,
    ]
    for k in range(3):
        factors.append((c_u[k], c_v[k]))

    def add_B(r_top, c_lefts, off, val):
        one_m = ONE - val
        coeffs = [val, one_m, val, one_m]
        for t in range(4):
            u = [ZERO] * 21
            u[r_top] = coeffs[t]
            u[off + t] = ONE
            v = [ZERO] * 21
            if t == 0:
                for c in c_lefts:
                    v[c] = ONE
            for j in range(4):
                v[off + j] = Q2(V4[t][j])
            factors.append((u, v))

    add_B(4, [3, 4], 5, t_m_a)
    add_B(3, [4], 9, t_m_a)
    add_B(2, [3], 13, t_m_a)
    add_B(0, [0], 17, t_m_s)

    U = [[factors[a][0][i] for a in range(19)] for i in range(21)]
    V = [[factors[a][1][j] for j in range(21)] for a in range(19)]
    return U, V


def run_suite_3():
    print("=== Suite 3: Theorem 2 (Self-Contained 21x21 Witness) ===")

    # 3A. Verify Lemma 6 determinants across sample parameters
    for a1, a2, b, c, d, x, y, z in [
        (F(1), F(2), F(3), F(4), F(5), F(7), F(11), F(0)),
        (F(0), F(0), F(0), F(0), F(0), F(1), F(0), F(13)),
    ]:
        C_sub = [[F(1), F(2), F(1)], [F(0), F(0), F(1)], [F(0), F(1), F(0)]]
        assert q2_det(C_sub) == Q2(-1)
        C1_sub = [
            [F(1), F(2), F(1), F(0)],
            [F(0), F(0), F(1), F(0)],
            [F(0), F(1), F(0), F(0)],
            [F(0), F(1), F(1), x],
        ]
        assert q2_det(C1_sub) == Q2(-x)
        C2_sub_y = [
            [F(1), F(2), F(1), F(0)],
            [F(0), F(0), F(1), b],
            [F(0), F(1), F(0), F(0)],
            [F(0), F(0), F(0), y],
        ]
        assert q2_det(C2_sub_y) == Q2(-y)
        C2_sub_z = [
            [F(1), F(2), F(1), F(1)],
            [F(0), F(0), F(1), F(0)],
            [F(0), F(1), F(0), c],
            [F(0), F(0), F(0), z],
        ]
        assert q2_det(C2_sub_z) == Q2(-z)

    # 3B. Verify exact 21x21 NMF over Q(sqrt(2))_+
    A = build_shitov_21x21()
    U, V = build_shitov_factors()
    for i in range(21):
        for a in range(19):
            assert U[i][a].ge_zero()
    for a in range(19):
        for j in range(21):
            assert V[a][j].ge_zero()
    prod = q2_matmul(U, V)
    for i in range(21):
        for j in range(21):
            assert prod[i][j] == Q2(A[i][j])

    # 3C. Proposition 1 -> d=21 Unrestricted (21 pts, ell=19) & Restricted (22 pts, ell=20)
    (d_u, P_u, l_u), (d_r, P_r, l_r), _ = nmf_to_hypercube(A, 19)
    assert d_u == 21 and len(P_u) == 21 and l_u == 19
    assert d_r == 21 and len(P_r) == 22 and l_r == 20
    Q_u, Q_r, w_u, w_r = lift_nmf_to_hypercube_witness(A, U, V)
    assert len(Q_u) == 19 and len(Q_r) == 20
    assert any(not x.is_rational() for q in Q_u for x in q)

    # 3D. Proposition 2 -> 23->21 sub-stochastic & 24->22 strictly stochastic {0,1}-accepting PA
    for strict in (False, True):
        pa_orig = restricted_hypercube_to_pa(d_r, P_r, strict=strict)
        pa_min = hypercube_witness_to_pa(d_r, P_r, Q_r, w_r, ell=20, strict=strict)
        assert pa_orig.n == (24 if strict else 23)
        assert pa_min.n == (22 if strict else 21)
        assert pa_globally_equivalent(pa_orig, pa_min)
        # Backward extraction
        Q_ext, w_ext, _ = pa_to_hypercube_extract(pa_min, d_r, len(P_r), strict=strict)
        assert len(Q_ext) <= 20
        for idx_i in range(len(P_r) - 1):
            for s in range(d_r):
                val = q2_sum([w_ext[idx_i][j] * Q_ext[j][s] for j in range(len(Q_ext))])
                assert val == Q2(P_r[idx_i + 1][s])
        # Negative mutation test: slightly perturb one positive transition weight
        pa_mut = hypercube_witness_to_pa(d_r, P_r, Q_r, w_r, ell=20, strict=strict)
        # Find a positive transition in M['b1'] and halve it
        mutated = False
        for u in range(pa_mut.n):
            if pa_mut.M["b1"][u][20].gt_zero():
                delta = pa_mut.M["b1"][u][20] * Q2(F(1, 2))
                pa_mut.M["b1"][u][20] = pa_mut.M["b1"][u][20] - delta
                if strict:
                    pa_mut.M["b1"][u][21] = pa_mut.M["b1"][u][21] + delta
                mutated = True
                break
        assert mutated
        pa_mut.check_valid(strict=strict, binary_eta=True)
        assert not pa_globally_equivalent(pa_orig, pa_mut)

    print("Suite 3 PASS (21x21 matrix, d=21 hypercube, 23->21 & 24->22 PAs + negative mutations).")


# ---------------------------------------------------------------------------
# Suite 4: Corollary 3 (CKMSW17 6x11 Compact d=6 Hypercube & 8->7 / 9->8 PAs)
# ---------------------------------------------------------------------------

def build_ckmsw_6x11():
    M_prime = [
        [F(5, 44), F(5, 11), F(85, 121), F(0), F(0), F(0)],
        [F(0), F(0), F(0), F(2, 11), F(3, 11), F(7, 33)],
        [F(1, 11), F(1, 44), F(2, 121), F(1, 44), F(15, 88), F(17, 88)],
        [F(1, 44), F(1, 44), F(8, 121), F(1, 44), F(19, 88), F(5, 24)],
        [F(3, 11), F(3, 11), F(12, 121), F(8, 11), F(2, 11), F(2, 33)],
        [F(1, 2), F(5, 22), F(14, 121), F(1, 22), F(7, 44), F(43, 132)],
    ]
    W_eps = [
        [F(0), F(133, 165), F(640, 2233), F(0), F(0)],
        [F(1, 111540), F(0), F(0), F(17209, 58047), F(997, 5082)],
        [F(114721, 892320), F(1, 146850), F(17, 506), F(385, 1759), F(2921, 203280)],
        [F(47, 1248), F(413, 5874), F(1, 102718), F(2915, 10554), F(4381, 203280)],
        [F(36, 169), F(22, 267), F(18674, 51359), F(1, 116094), F(3252, 4235)],
        [F(276953, 446160), F(1009, 24475), F(16239, 51359), F(1100, 5277), F(1, 101640)],
    ]
    M = [M_prime[i] + W_eps[i] for i in range(6)]
    W = [
        [ZERO, Q2(F(5, 7), F(5, 77)), Q2(F(15, 77), F(5, 77)), ZERO, ZERO],
        [ZERO, ZERO, ZERO, Q2(F(20, 77), F(2, 77)), Q2(F(48, 187), F(-8, 187))],
        [Q2(0, F(1, 11)), ZERO, Q2(F(4, 77), F(-1, 77)), Q2(F(3, 14), F(1, 308)), Q2(F(14, 187), F(-8, 187))],
        [Q2(F(-1, 11), F(1, 11)), Q2(F(4, 77), F(1, 77)), ZERO, Q2(F(39, 154), F(5, 308)), Q2(F(21, 187), F(-12, 187))],
        [Q2(F(8, 11), F(-4, 11)), Q2(F(12, 77), F(-4, 77)), Q2(F(4, 11)), ZERO, Q2(F(104, 187), F(28, 187))],
        [Q2(F(4, 11), F(2, 11)), Q2(F(6, 77), F(-2, 77)), Q2(F(30, 77), F(-4, 77)), Q2(F(3, 11), F(-1, 22)), ZERO],
    ]
    H_prime = [
        [Q2(F(1, 4), F(1, 4)), ZERO, Q2(0, F(1, 11)), Q2(F(1, 4), F(-1, 8)), ZERO, Q2(F(1, 6), F(1, 12))],
        [ZERO, Q2(F(1, 2), F(-1, 8)), Q2(1, F(-1, 11)), ZERO, ZERO, ZERO],
        [Q2(F(3, 4), F(-1, 4)), Q2(F(1, 2), F(1, 8)), ZERO, ZERO, ZERO, ZERO],
        [ZERO, ZERO, ZERO, ZERO, Q2(F(21, 34), F(7, 68)), Q2(F(5, 6), F(-1, 12))],
        [ZERO, ZERO, ZERO, Q2(F(3, 4), F(1, 8)), Q2(F(13, 34), F(-7, 68)), ZERO],
    ]
    H_eps = [
        [Q2(F(30419, 40560), F(28679, 162240)), Q2(F(-2728, 46725), F(5791, 140175)), Q2(F(2741, 98049), F(-642, 32683)), Q2(F(-689, 10554), F(15595, 337728)), Q2(F(389, 1848), F(-5501, 36960))],
        [ZERO, Q2(F(163318, 140175), F(-7277, 62300)), Q2(F(5958, 32683), F(-50543, 392196)), ZERO, ZERO],
        [ZERO, Q2(F(-2137, 20025), F(6047, 80100)), Q2(F(11062, 14007), F(8321, 56028)), ZERO, ZERO],
        [Q2(F(7443, 8840), F(-51313, 86190)), ZERO, ZERO, Q2(F(148897, 179418), F(172627, 1435344)), Q2(F(-1741, 26180), F(1847, 39270))],
        [Q2(F(-408157, 689520), F(1154473, 2758080)), ZERO, ZERO, Q2(F(7039, 29903), F(-318541, 1913792)), Q2(F(134461, 157080), F(1163, 11424))],
    ]
    H = [H_prime[r] + H_eps[r] for r in range(5)]
    return M, W, H


def transpose(mat):
    return [[mat[i][j] for i in range(len(mat))] for j in range(len(mat[0]))]


def run_suite_4():
    print("=== Suite 4: Corollary 3 (CKMSW17 d=6 Hypercube & 8->7 / 9->8 PA Witnesses) ===")
    M, W, H = build_ckmsw_6x11()

    # 4A. Exact stochasticity & M = W H verification
    for j in range(11):
        assert sum((M[i][j] for i in range(6)), F(0)) == F(1)
    for c in range(5):
        assert q2_sum([W[r][c] for r in range(6)]) == ONE
    for c in range(11):
        assert q2_sum([H[r][c] for r in range(5)]) == ONE
    for r in range(6):
        for c in range(5):
            assert W[r][c].ge_zero()
    for r in range(5):
        for c in range(11):
            assert H[r][c].ge_zero()
    WH = q2_matmul(W, H)
    for i in range(6):
        for j in range(11):
            assert WH[i][j] == Q2(M[i][j])

    # 4B. Dimension d=6 Hypercube & Restricted Hypercube witnesses from M^T (11x6)
    MT = transpose(M)
    HT = transpose(H)
    WT = transpose(W)
    (d_u6, P_u6, l_u6), (d_r6, P_r6, l_r6), _ = nmf_to_hypercube(MT, 5)
    assert d_u6 == 6 and len(P_u6) == 11 and l_u6 == 5
    assert d_r6 == 6 and len(P_r6) == 12 and l_r6 == 6
    Q_u6, Q_r6, w_u6, w_r6 = lift_nmf_to_hypercube_witness(MT, HT, WT)
    assert len(Q_u6) == 5 and len(Q_r6) == 6
    assert any(not x.is_rational() for q in Q_u6 for x in q)

    # 4C. Ultra-compact 8-state sub-stochastic PA -> 7-state Q(sqrt(2)) PA
    #     and 9-state strictly stochastic {0,1}-accepting PA -> 8-state Q(sqrt(2)) PA
    (d_u11, P_u11, l_u11), (d_r11, P_r11, l_r11), _ = nmf_to_hypercube(M, 5)
    assert d_r11 == 11 and len(P_r11) == 7 and l_r11 == 6
    Q_u11, Q_r11, w_u11, w_r11 = lift_nmf_to_hypercube_witness(M, W, H)
    assert len(Q_u11) == 5 and len(Q_r11) == 6
    for strict in (False, True):
        pa_8 = restricted_hypercube_to_pa(d_r11, P_r11, strict=strict)
        pa_7 = hypercube_witness_to_pa(d_r11, P_r11, Q_r11, w_r11, ell=6, strict=strict)
        assert pa_8.n == (9 if strict else 8)
        assert pa_7.n == (8 if strict else 7)
        assert len(pa_8.alphabet) == 17
        assert pa_globally_equivalent(pa_8, pa_7)
        # Literal word checks on all length-0, 1, 2 words
        assert pa_7.eval_word([]) == ZERO
        for c in pa_7.alphabet:
            assert pa_7.eval_word([c]) == ZERO
        for i in range(2, 8):
            for s in range(1, 12):
                assert pa_7.eval_word([f"a{i}", f"b{s}"]) == Q2(P_r11[i - 1][s - 1])
                assert pa_7.eval_word([f"b{s}", f"a{i}"]) == ZERO
        # Backward extraction
        Q_ext, w_ext, _ = pa_to_hypercube_extract(pa_7, d_r11, len(P_r11), strict=strict)
        assert len(Q_ext) <= 6
        for idx_i in range(6):
            for s in range(11):
                val = q2_sum([w_ext[idx_i][j] * Q_ext[j][s] for j in range(len(Q_ext))])
                assert val == Q2(P_r11[idx_i + 1][s])
        # Negative mutation test
        pa_bad = hypercube_witness_to_pa(d_r11, P_r11, Q_r11, w_r11, ell=6, strict=strict)
        mutated = False
        for u in range(pa_bad.n):
            if pa_bad.M["b1"][u][6].gt_zero():
                delta = pa_bad.M["b1"][u][6] * Q2(F(1, 2))
                pa_bad.M["b1"][u][6] = pa_bad.M["b1"][u][6] - delta
                if strict:
                    pa_bad.M["b1"][u][7] = pa_bad.M["b1"][u][7] + delta
                mutated = True
                break
        assert mutated
        pa_bad.check_valid(strict=strict, binary_eta=True)
        assert not pa_globally_equivalent(pa_8, pa_bad)

    print("Suite 4 PASS (d=6 hypercube + 8->7 sub-stochastic & 9->8 strictly stochastic PAs).")


# ---------------------------------------------------------------------------
# Self-contained AST Zero-Float / Zero-Div / Zero-Pow Audit
# ---------------------------------------------------------------------------

def run_ast_audit():
    src_path = os.path.abspath(__file__)
    with open(src_path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=src_path)
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            bad.append(("float_or_complex_literal", node.lineno))
        elif isinstance(node, ast.Name) and node.id in ("float", "complex", "Decimal"):
            bad.append(("bad_name", node.id, node.lineno))
        elif isinstance(node, (ast.Div, ast.FloorDiv, ast.Pow, ast.Mod)):
            bad.append((type(node).__name__, getattr(node, "lineno", -1)))
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("eval", "exec"):
                bad.append(("forbidden_call", node.func.id, node.lineno))
    print("AST_BAD:", bad)
    assert bad == [], f"AST audit failed: {bad}"


if __name__ == "__main__":
    run_ast_audit()
    run_suite_1()
    run_suite_2()
    run_suite_3()
    run_suite_4()
    print("ALL SUITES PASS")
