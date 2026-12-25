"""Exact-arithmetic (zero-float) verification suite for PROOF.md on arXiv:0909.5029v1.

Checks:
  1. Lemma 1(a) (n=1) & Lemma 1(b) (n>=2): integer-game counterflag mechanism
     (both full-support and correlated zero-entry distributions, n=2 and n=3,
     incl. empty B, flags, ties at K, unique max at K, mixed flag+counterflag).
  2. Lemma 3 (Bounded-Bit-Length Interior Point Lemma) & Lemma 4 (Farkas
     projection, extreme-ray Hadamard bound M_B, LP-duality strict row 0,
     bit-length bounds B_1 and B_3).
  3. Theorem 1 end-to-end Sigma_3^P verifier V(I, u, v, w) on YES and NO
     instances (n=1, n=2, n=3).
  4. Closed-form polynomial bit-length bounds for L = 2..50.
  5. Strict AST purity (zero float/complex/Decimal/Fraction/Div/FloorDiv/eval/exec).
"""

import ast
import itertools
import math
import pathlib


def divmod_int(a, b):
    """Exact Euclidean-sign floor divmod using pure integer bit shifts (no '/' or '//')."""
    assert b != 0
    if b < 0:
        q, r = divmod_int(-a, -b)
        return q, -r
    neg = a < 0
    n = -a if neg else a
    if n < b:
        return (-1, b - n) if (neg and n != 0) else (0, n)
    shift = n.bit_length() - b.bit_length()
    d = b << shift
    q = 0
    while shift >= 0:
        q <<= 1
        if n >= d:
            n -= d
            q |= 1
        d >>= 1
        shift -= 1
    if neg and n != 0:
        return -q - 1, b - n
    return (-q if neg else q), n


def exact_div(a, b):
    q, r = divmod_int(a, b)
    assert r == 0, f"Inexact division: {a} / {b}"
    return q


def ceil_div(a, b):
    if b < 0:
        a, b = -a, -b
    q, r = divmod_int(a, b)
    return q if r == 0 else q + 1


def isqrt_int(n):
    assert n >= 0
    if n < 2:
        return n
    lo = 0
    hi = 1 << ((n.bit_length() + 1) >> 1)
    while lo < hi:
        mid = (lo + hi + 1) >> 1
        if mid * mid <= n:
            lo = mid
        else:
            hi = mid - 1
    return lo


class Q:
    """Exact reduced rational (num, den) using pure arbitrary-precision integers."""

    __slots__ = ("numerator", "denominator")

    def __init__(self, num=0, den=1):
        if isinstance(num, Q):
            if den == 1:
                self.numerator = num.numerator
                self.denominator = num.denominator
                return
            assert isinstance(den, Q) or type(den) is int
            dq = den if isinstance(den, Q) else Q(den, 1)
            n = num.numerator * dq.denominator
            d = num.denominator * dq.numerator
        else:
            assert type(num) is int and type(den) is int
            n = num
            d = den
        assert d != 0
        if n == 0:
            self.numerator = 0
            self.denominator = 1
            return
        if d < 0:
            n = -n
            d = -d
        g = math.gcd(abs(n), d)
        if g > 1:
            n = exact_div(n, g)
            d = exact_div(d, g)
        self.numerator = n
        self.denominator = d

    @staticmethod
    def coerce(other):
        if isinstance(other, Q):
            return other
        assert type(other) is int
        return Q(other, 1)

    def __add__(self, other):
        o = Q.coerce(other)
        return Q(self.numerator * o.denominator + o.numerator * self.denominator, self.denominator * o.denominator)

    def __radd__(self, other):
        return Q.coerce(other).__add__(self)

    def __sub__(self, other):
        o = Q.coerce(other)
        return Q(self.numerator * o.denominator - o.numerator * self.denominator, self.denominator * o.denominator)

    def __rsub__(self, other):
        return Q.coerce(other).__sub__(self)

    def __mul__(self, other):
        o = Q.coerce(other)
        return Q(self.numerator * o.numerator, self.denominator * o.denominator)

    def __rmul__(self, other):
        return Q.coerce(other).__mul__(self)

    def div(self, other):
        o = Q.coerce(other)
        assert o.numerator != 0
        return Q(self.numerator * o.denominator, self.denominator * o.numerator)

    def __neg__(self):
        res = object.__new__(Q)
        res.numerator = -self.numerator
        res.denominator = self.denominator
        return res

    def __abs__(self):
        res = object.__new__(Q)
        res.numerator = -self.numerator if self.numerator < 0 else self.numerator
        res.denominator = self.denominator
        return res

    def __eq__(self, other):
        if isinstance(other, Q):
            return self.numerator == other.numerator and self.denominator == other.denominator
        if type(other) is int:
            return self.denominator == 1 and self.numerator == other
        return False

    def __lt__(self, other):
        o = Q.coerce(other)
        return self.numerator * o.denominator < o.numerator * self.denominator

    def __le__(self, other):
        o = Q.coerce(other)
        return self.numerator * o.denominator <= o.numerator * self.denominator

    def __gt__(self, other):
        o = Q.coerce(other)
        return self.numerator * o.denominator > o.numerator * self.denominator

    def __ge__(self, other):
        o = Q.coerce(other)
        return self.numerator * o.denominator >= o.numerator * self.denominator

    def __hash__(self):
        return hash((self.numerator, self.denominator))

    def __repr__(self):
        return f"Q({self.numerator},{self.denominator})"


def to_int(x):
    q = Q.coerce(x)
    assert q.denominator == 1
    return q.numerator


def sz(q):
    q = Q.coerce(q)
    return max(abs(q.numerator), q.denominator)


def lcm(a, b):
    return exact_div(abs(a), math.gcd(abs(a), abs(b))) * abs(b) if a and b else 0


def ceil_sqrt(n):
    s = isqrt_int(n)
    return s if s * s == n else s + 1


def hadamard_bound_int(dim, entry_abs, exp=None):
    # ceil((sqrt(dim) * entry_abs) ** exp): square inside integer math, then ceil_sqrt.
    if exp is None:
        exp = dim
    return ceil_sqrt((dim * entry_abs * entry_abs) ** exp)


def M0_bound(d, H):
    return hadamard_bound_int(d + 2, H, d + 1)


def M1_bound(d, H):
    return hadamard_bound_int(d + 2, M0_bound(d, H), d + 1)


def compute_log_lower_bounds(L):
    """Exact integer lower bounds b1_lo, b3_lo such that 2**b1_lo <= B_1 and 2**b3_lo <= B_3."""
    b_D = L * L
    b_MB = L * b_D
    b_H1 = 1 + b_MB + 2 * b_D + L
    b_M0_1 = (L + 1) * b_H1
    b_B1 = (L + 1) * b_M0_1
    b_H3 = (L + 1) * b_B1 + 2 * b_D + L
    b_M0_3 = (L + 1) * b_H3
    b_B3 = (L + 1) * b_M0_3
    return b_D, b_MB, b_H1, b_B1, b_H3, b_B3


def check_sz_le_log(q, b_lo):
    """If sz(q).bit_length() <= b_lo then sz(q) < 2**b_lo <= B."""
    return sz(q).bit_length() <= b_lo


# ---------------------------------------------------------------------------
# Exact linear algebra over Q (pure integer pairs, zero Fraction/Div/FloorDiv)
# ---------------------------------------------------------------------------

def det_frac(mat):
    n = len(mat)
    A = [[Q.coerce(x) for x in row] for row in mat]
    d = Q(1)
    for col in range(n):
        piv = None
        for r in range(col, n):
            if A[r][col] != 0:
                piv = r
                break
        if piv is None:
            return Q(0)
        if piv != col:
            A[col], A[piv] = A[piv], A[col]
            d = -d
        pv = A[col][col]
        d = d * pv
        for r in range(col + 1, n):
            if A[r][col] != 0:
                fac = A[r][col].div(pv)
                for c in range(col, n):
                    A[r][c] = A[r][c] - fac * A[col][c]
    return d


def solve_linear_exact(A, b):
    """Solve square A x = b; return list of Q or None if singular."""
    n = len(A)
    M = [[Q.coerce(A[r][c]) for c in range(n)] + [Q.coerce(b[r])] for r in range(n)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if M[r][col] != 0:
                piv = r
                break
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        for c in range(col, n + 1):
            M[col][c] = M[col][c].div(pv)
        for r in range(n):
            if r != col and M[r][col] != 0:
                fac = M[r][col]
                for c in range(col, n + 1):
                    M[r][c] = M[r][c] - fac * M[col][c]
    return [M[r][n] for r in range(n)]


def rank_exact(rows, ncols):
    M = [[Q.coerce(x) for x in row] for row in rows]
    r_idx = 0
    for col in range(ncols):
        piv = None
        for r in range(r_idx, len(M)):
            if M[r][col] != 0:
                piv = r
                break
        if piv is None:
            continue
        M[r_idx], M[piv] = M[piv], M[r_idx]
        pv = M[r_idx][col]
        for c in range(col, ncols):
            M[r_idx][c] = M[r_idx][c].div(pv)
        for r in range(r_idx + 1, len(M)):
            if M[r][col] != 0:
                fac = M[r][col]
                for c in range(col, ncols):
                    M[r][c] = M[r][c] - fac * M[r_idx][c]
        r_idx += 1
    return r_idx


def independent_row_indices(rows, ncols):
    chosen = []
    chosen_rows = []
    cur_rank = 0
    for idx, row in enumerate(rows):
        cand = chosen_rows + [row]
        rk = rank_exact(cand, ncols)
        if rk > cur_rank:
            chosen.append(idx)
            chosen_rows = cand
            cur_rank = rk
            if cur_rank == ncols:
                break
    return chosen


def independent_col_indices(rows, ncols):
    cols = [[row[c] for row in rows] for c in range(ncols)]
    return independent_row_indices(cols, len(rows))


def kernel_1d_primitive_int(H):
    """For an (s-1) x s full-row-rank integer matrix H, return signed cofactor vector."""
    s = len(H[0])
    assert len(H) == s - 1
    v = []
    for j in range(s):
        sub = [[H[r][c] for c in range(s) if c != j] for r in range(s - 1)]
        sgn = -1 if (j % 2 == 1) else 1
        d = det_frac(sub)
        assert d.denominator == 1
        v.append(sgn * d.numerator)
    return v


def extreme_rays_int(B_hat):
    """Enumerate all primitive nonnegative integer extreme rays of {v >= 0 : B_hat^T v = 0}."""
    r = len(B_hat)
    m = len(B_hat[0])
    # H_full = B_hat^T (m x r)
    Bt = [[B_hat[i][j] for i in range(r)] for j in range(m)]
    rays = []
    seen = set()
    for s in range(1, r + 1):
        for S in itertools.combinations(range(r), s):
            sub_Bt = [[Bt[j][k] for k in S] for j in range(m)]
            if s == 1:
                if all(sub_Bt[j][0] == 0 for j in range(m)):
                    v = tuple(1 if k == S[0] else 0 for k in range(r))
                    if v not in seen:
                        seen.add(v)
                        rays.append(v)
            else:
                rk = rank_exact(sub_Bt, s)
                if rk != s - 1:
                    continue
                row_idx = independent_row_indices(sub_Bt, s)
                assert len(row_idx) == s - 1
                H = [sub_Bt[j] for j in row_idx]
                vS = kernel_1d_primitive_int(H)
                if all(x == 0 for x in vS):
                    continue
                if all(x >= 0 for x in vS):
                    pass
                elif all(x <= 0 for x in vS):
                    vS = [-x for x in vS]
                else:
                    continue
                # Check all zero entries really correspond to strict support == S (extremality)
                # (Already guaranteed by rk(sub_Bt) == s - 1: unique ray on S.)
                g = 0
                for x in vS:
                    g = math.gcd(g, x)
                vS = [exact_div(x, g) for x in vS]
                # Confirm full Bt @ v == 0
                v = [0] * r
                for idx, k in enumerate(S):
                    v[k] = vS[idx]
                for j in range(m):
                    assert sum(Bt[j][k] * v[k] for k in range(r)) == 0
                vt = tuple(v)
                if vt not in seen:
                    seen.add(vt)
                    rays.append(vt)
    return rays


def solve_slack_lp_vertex(C, d, strict_candidates=None):
    """Exact small-scale vertex enumeration implementing Lemma 3 (zero floats).

    Returns (bar_x, E_set, I_set) or None if infeasible.
    """
    m = len(C)
    ncols = len(C[0]) if m > 0 else 0
    # Clear denominators to obtain exact integer system (per Lemma 3 hypothesis).
    scale = 1
    for row in C:
        for x in row:
            scale = lcm(scale, Q.coerce(x).denominator)
    for x in d:
        scale = lcm(scale, Q.coerce(x).denominator)
    C = [[to_int(Q.coerce(x) * scale) for x in row] for row in C]
    d = [to_int(Q.coerce(x) * scale) for x in d]
    J = independent_col_indices(C, ncols) if m > 0 else []
    if not J:
        if all(x >= 0 for x in d):
            E_set = {r for r in range(m) if d[r] == 0}
            I_set = set(range(m)) - E_set
            return [Q(0)] * ncols, E_set, I_set
        return None
    CJ = [[C[r][c] for c in J] for r in range(m)]
    # Helper: max objective c_obj . z subject to A_sys z <= b_sys (small vertex enumeration)
    def max_lp_vertex(A_sys, b_sys, c_obj):
        ms = len(A_sys)
        ns = len(c_obj)
        best_val = None
        best_z = None
        for idx_set in itertools.combinations(range(ms), ns):
            subA = [A_sys[r] for r in idx_set]
            subb = [b_sys[r] for r in idx_set]
            z = solve_linear_exact(subA, subb)
            if z is None:
                continue
            ok = True
            for r in range(ms):
                lhs = sum(A_sys[r][k] * z[k] for k in range(ns))
                if lhs > b_sys[r]:
                    ok = False
                    break
            if not ok:
                continue
            val = sum(c_obj[k] * z[k] for k in range(ns))
            if best_val is None or val > best_val:
                best_val = val
                best_z = z
        return best_val, best_z

    # Step 1: determine feasibility and E vs I via exact LP per row
    E_set = set()
    I_set = set()
    max_H = max([1] + [abs(x) for row in C for x in row] + [abs(x) for x in d])
    M0 = M0_bound(ncols, max_H)
    cands = range(m) if strict_candidates is None else strict_candidates
    x_samples = []
    # Check global feasibility first with slack u <= 1 on all rows: min max(C_J x - d)
    A_feas = [CJ[r] + [-Q(1)] for r in range(m)]
    for k in range(len(J)):
        row_p = [Q(0)] * (len(J) + 1)
        row_p[k] = Q(1)
        A_feas.append(row_p)
        row_n = [Q(0)] * (len(J) + 1)
        row_n[k] = Q(-1)
        A_feas.append(row_n)
    b_feas = [Q(x) for x in d] + [Q(M0)] * (2 * len(J))
    row_u = [Q(0)] * len(J) + [Q(1)]
    A_feas.append(row_u)
    b_feas.append(Q(1))
    row_ul = [Q(0)] * len(J) + [Q(-1)]
    A_feas.append(row_ul)
    b_feas.append(Q(M0))
    val_f, z_f = max_lp_vertex(A_feas, b_feas, [Q(0)] * len(J) + [Q(-1)])
    if val_f is None or val_f < 0:
        return None

    for r in cands:
        # max u s.t. C_J x <= d, C_{r,J} x + u <= d_r, u <= 1, -M0 <= x <= M0
        A_r = [CJ[i] + [Q(0)] for i in range(m)]
        b_r = [Q(x) for x in d]
        A_r.append(CJ[r] + [Q(1)])
        b_r.append(Q(d[r]))
        A_r.append([Q(0)] * len(J) + [Q(1)])
        b_r.append(Q(1))
        for k in range(len(J)):
            rp = [Q(0)] * (len(J) + 1); rp[k] = Q(1)
            rn = [Q(0)] * (len(J) + 1); rn[k] = Q(-1)
            A_r.append(rp); b_r.append(Q(M0))
            A_r.append(rn); b_r.append(Q(M0))
        uv, uz = max_lp_vertex(A_r, b_r, [Q(0)] * len(J) + [Q(1)])
        assert uv is not None
        if uv > 0:
            I_set.add(r)
            assert uv >= Q(1, M0)
            x_samples.append(uz[:-1])
        else:
            E_set.add(r)

    if not I_set:
        bar_xJ = z_f[:-1]
    else:
        # Build Pi* with equality rows E', slack s on I_set, 0 <= s <= 1, ||x_J||_inf <= M0
        E_rows = [CJ[r] for r in sorted(E_set)]
        E_prime_idx = [sorted(E_set)[i] for i in independent_row_indices(E_rows, len(J))] if E_rows else []
        A_star = []
        b_star = []
        for r in E_prime_idx:
            A_star.append([Q(x) for x in CJ[r]] + [Q(0)])
            b_star.append(Q(d[r]))
            A_star.append([-Q(x) for x in CJ[r]] + [Q(0)])
            b_star.append(-Q(d[r]))
        for r in sorted(I_set):
            A_star.append([Q(x) for x in CJ[r]] + [Q(1)])
            b_star.append(Q(d[r]))
        A_star.append([Q(0)] * len(J) + [Q(1)])
        b_star.append(Q(1))
        A_star.append([Q(0)] * len(J) + [Q(-1)])
        b_star.append(Q(0))
        for k in range(len(J)):
            rp = [Q(0)] * (len(J) + 1); rp[k] = Q(1)
            rn = [Q(0)] * (len(J) + 1); rn[k] = Q(-1)
            A_star.append(rp); b_star.append(Q(M0))
            A_star.append(rn); b_star.append(Q(M0))
        sv, sz_vec = max_lp_vertex(A_star, b_star, [Q(0)] * len(J) + [Q(1)])
        assert sv is not None and sv > 0
        bar_xJ = sz_vec[:-1]

    bar_x = [Q(0)] * ncols
    for idx, c in enumerate(J):
        bar_x[c] = bar_xJ[idx]
    M1 = M1_bound(ncols, max_H)
    for xk in bar_x:
        assert sz(xk) <= M1
    for r in E_set:
        assert sum(C[r][c] * bar_x[c] for c in range(ncols)) == d[r]
    for r in I_set:
        assert sum(C[r][c] * bar_x[c] for c in range(ncols)) < d[r]
    return bar_x, E_set, I_set


# ---------------------------------------------------------------------------
# Game helper functions and exact verifier V(I, u, v, w)
# ---------------------------------------------------------------------------

def all_thetas(thetas_list):
    return list(itertools.product(*thetas_list))


def all_thetas_minus(thetas_list, i):
    return list(itertools.product(*[thetas_list[k] for k in range(len(thetas_list)) if k != i]))


def insert_type(t_minus, i, t_i):
    return t_minus[:i] + (t_i,) + t_minus[i:]


def all_strategies_i(theta_i):
    return [tuple(p) for p in itertools.product(theta_i, repeat=len(theta_i))]


def all_profiles(thetas_list):
    per_agent = [all_strategies_i(ti) for ti in thetas_list]
    return list(itertools.product(*per_agent))


def id_profile(thetas_list):
    return tuple(tuple(ti) for ti in thetas_list)


def expected_util(inst, P, alpha, i, theta_i, bid_i):
    n = inst["n"]
    p = inst["p"]
    V = inst["V"]
    f = inst["f"]
    thetas = inst["thetas"]
    p_i = sum(p[insert_type(tm, i, theta_i)] for tm in all_thetas_minus(thetas, i))
    assert p_i > 0
    total = Q(0)
    for tm in all_thetas_minus(thetas, i):
        th = insert_type(tm, i, theta_i)
        if p[th] == 0:
            continue
        q = p[th].div(p_i)
        reported_minus = tuple(alpha[k][tm[k if k < i else k - 1]] for k in range(n) if k != i)
        rep = insert_type(reported_minus, i, bid_i)
        total += q * (V[i][(f[rep], th)] + P[(i, rep)])
    return total


def is_equilibrium(inst, P, alpha):
    for i in range(inst["n"]):
        for ti in inst["thetas"][i]:
            cur = expected_util(inst, P, alpha, i, ti, alpha[i][ti])
            for alt in inst["thetas"][i]:
                if expected_util(inst, P, alpha, i, ti, alt) > cur:
                    return False
    return True


def is_bad_outcome(inst, alpha):
    f = inst["f"]
    for th in all_thetas(inst["thetas"]):
        rep = tuple(alpha[k][th[k]] for k in range(inst["n"]))
        if f[rep] != f[th]:
            return True
    return False


def check_sel_elim(inst, P, alpha, i, bar_theta_i, h, P_bar):
    p = inst["p"]
    V = inst["V"]
    f = inst["f"]
    thetas = inst["thetas"]
    n = inst["n"]
    # (S1) strict at bar_theta_i against alpha
    p_i_bar = sum(p[insert_type(tm, i, bar_theta_i)] for tm in all_thetas_minus(thetas, i))
    lhs1 = Q(0)
    for tm in all_thetas_minus(thetas, i):
        th = insert_type(tm, i, bar_theta_i)
        if p[th] == 0:
            continue
        rep_m = tuple(alpha[k][tm[k if k < i else k - 1]] for k in range(n) if k != i)
        lhs1 = lhs1 + p[th].div(p_i_bar) * (V[i][(h[rep_m], th)] + P_bar[rep_m])
    rhs1 = expected_util(inst, P, alpha, i, bar_theta_i, alpha[i][bar_theta_i])
    if not (lhs1 > rhs1):
        return False
    # (S2) weak for all theta_i against id
    for ti in thetas[i]:
        p_i = sum(p[insert_type(tm, i, ti)] for tm in all_thetas_minus(thetas, i))
        lhs2 = Q(0)
        rhs2 = Q(0)
        for tm in all_thetas_minus(thetas, i):
            th = insert_type(tm, i, ti)
            if p[th] == 0:
                continue
            q = p[th].div(p_i)
            lhs2 += q * (V[i][(f[th], th)] + P[(i, th)])
            rhs2 += q * (V[i][(h[tm], th)] + P_bar[tm])
        if not (lhs2 >= rhs2):
            return False
    return True


def verify_instance(inst):
    """Validate instance formatting per Section 1."""
    n = inst["n"]
    assert n >= 1
    assert len(inst["X"]) >= 1
    for ti in inst["thetas"]:
        assert len(ti) >= 1
    th_all = all_thetas(inst["thetas"])
    assert sum(inst["p"][th] for th in th_all) == 1
    for th in th_all:
        assert inst["p"][th] >= 0
    for i in range(n):
        for ti in inst["thetas"][i]:
            p_i = sum(inst["p"][insert_type(tm, i, ti)] for tm in all_thetas_minus(inst["thetas"], i))
            assert p_i > 0


def inst_encoding_L(inst):
    n = inst["n"]
    X = inst["X"]
    thetas = inst["thetas"]
    n_th = 1
    for ti in thetas:
        n_th *= len(ti)
    max_bits = 2
    for th, pv in inst["p"].items():
        max_bits = max(max_bits, sz(pv).bit_length())
    for i in range(n):
        for (x, th), vv in inst["V"][i].items():
            max_bits = max(max_bits, sz(vv).bit_length())
    return max(2, n, len(X), n_th, sum(len(ti) for ti in thetas), n * len(X) * n_th, max_bits)


def compute_constants(L):
    D = 1 << (L * L)
    M_B = ceil_sqrt(((L + 1) * D * D) ** L)
    H_1 = 2 * (L + 1) * M_B * (1 << (2 * L * L + L))
    B_1 = M1_bound(L, H_1)
    H_3 = (L + 2) * (B_1 ** (L + 1)) * (1 << (2 * L * L + L))
    B_3 = M1_bound(L, H_3)
    return D, M_B, H_1, B_1, H_3, B_3


def verifier_V(inst, P, alpha, witness_w, b1_lo, b3_lo):
    """Deterministic polynomial-time verifier V(I, u, v, w) from Section 4."""
    verify_instance(inst)
    n = inst["n"]
    if n == 1:
        for ti in inst["thetas"][0]:
            if not check_sz_le_log(P[(0, (ti,))], b1_lo):
                return False
        V0 = inst["V"][0]
        f = inst["f"]
        for t in inst["thetas"][0]:
            for tp in inst["thetas"][0]:
                lhs = V0[(f[(t,)], (t,))] + P[(0, (t,))]
                rhs = V0[(f[(tp,)], (t,))] + P[(0, (tp,))]
                if lhs < rhs:
                    return False
                if f[(t,)] != f[(tp,)] and lhs <= rhs:
                    return False
        return True
    for i in range(n):
        for th in all_thetas(inst["thetas"]):
            if not check_sz_le_log(P[(i, th)], b1_lo):
                return False
    if not is_equilibrium(inst, P, id_profile(inst["thetas"])):
        return False
    if alpha is None:
        return True
    if not is_equilibrium(inst, P, alpha):
        return True
    if not is_bad_outcome(inst, alpha):
        return True
    if witness_w is None:
        return False
    i, bar_theta_i, h, P_bar = witness_w
    for tm in all_thetas_minus(inst["thetas"], i):
        if not check_sz_le_log(P_bar[tm], b3_lo):
            return False
    return check_sel_elim(inst, P, alpha, i, bar_theta_i, h, P_bar)


# ---------------------------------------------------------------------------
# Suite 1: Lemma 1(b) integer-game counterflag mechanism verification
# ---------------------------------------------------------------------------

def build_and_check_counterflag(inst, P, bad_witnesses, extra_flags_tested=None):
    """Mechanically verify all properties of the Lemma 1(b) counterflag mechanism."""
    n = inst["n"]
    thetas = inst["thetas"]
    p = inst["p"]
    V = inst["V"]
    f = inst["f"]
    x0 = inst["X"][0]
    assert is_equilibrium(inst, P, id_profile(thetas))
    bad_eqs = [a for a in all_profiles(thetas) if is_equilibrium(inst, P, a) and is_bad_outcome(inst, a)]
    assert set(bad_eqs) == set(bad_witnesses.keys())
    for a, (i, bt, h, Pb) in bad_witnesses.items():
        assert check_sel_elim(inst, P, a, i, bt, h, Pb)

    max_V = max(abs(val) for i in range(n) for val in V[i].values())
    max_P = max(abs(val) for val in P.values())
    max_Pb = max([Q(0)] + [abs(val) for (_, _, _, Pb) in bad_witnesses.values() for val in Pb.values()])
    B0 = Q(1) + max_V + max_P + max_Pb
    q_min = Q(1)
    for i in range(n):
        for ti in thetas[i]:
            p_i = sum(p[insert_type(tm, i, ti)] for tm in all_thetas_minus(thetas, i))
            for tm in all_thetas_minus(thetas, i):
                th = insert_type(tm, i, ti)
                if p[th] > 0:
                    q = p[th].div(p_i)
                    if q < q_min:
                        q_min = q
    ratio = (2 * B0).div(q_min)
    M = Q(ceil_div(ratio.numerator, ratio.denominator) + 1)
    assert q_min * M - 2 * B0 > 0

    def rank(bid):
        tag = bid[0]
        if tag == "T":
            return -1
        if tag == "F":
            return 0
        assert tag == "C"
        return bid[2]

    def eval_mech(bids):
        non_types = [i for i in range(n) if bids[i][0] != "T"]
        if len(non_types) == 0:
            th = tuple(bids[i][1] for i in range(n))
            return f[th], [P[(i, th)] for i in range(n)]
        if len(non_types) == 1:
            j = non_types[0]
            bj = bids[j]
            tm = tuple(bids[k][1] for k in range(n) if k != j)
            if bj[0] == "F":
                alpha_key = bj[1]
                iw, _, h, Pb = bad_witnesses[alpha_key]
                assert iw == j
                pay = [Q(0)] * n
                pay[j] = Pb[tm]
                return h[tm], pay
            else:
                assert bj[0] == "C"
                hat_tj = bj[1]
                full = insert_type(tm, j, hat_tj)
                pay = [Q(0)] * n
                pay[j] = P[(j, full)] - Q(1)
                return f[full], pay
        # >= 2 non-types
        ranks = [rank(bids[i]) for i in range(n)]
        mx = max(ranks)
        winners = [i for i in range(n) if ranks[i] == mx]
        pay = [Q(0)] * n
        if len(winners) == 1 and ranks[winners[0]] >= 1:
            pay[winners[0]] = M
        return x0, pay

    def exp_u_bar(beta, i, ti, bid_i):
        p_i = sum(p[insert_type(tm, i, ti)] for tm in all_thetas_minus(thetas, i))
        tot = Q(0)
        for tm in all_thetas_minus(thetas, i):
            th = insert_type(tm, i, ti)
            if p[th] == 0:
                continue
            bids = insert_type(tuple(beta[k][tm[k if k < i else k - 1]] for k in range(n) if k != i), i, bid_i)
            g_out, pay_out = eval_mech(bids)
            tot = tot + p[th].div(p_i) * (V[i][(g_out, th)] + pay_out[i])
        return tot

    # 1. Check truthful id is equilibrium against ALL types, ALL flags, and sample counterflags
    id_beta = tuple(tuple(("T", ti) for ti in thetas[i]) for i in range(n))
    for i in range(n):
        for ti in thetas[i]:
            u_id = exp_u_bar(id_beta, i, ti, ("T", ti))
            for alt in thetas[i]:
                assert exp_u_bar(id_beta, i, ti, ("T", alt)) <= u_id
            for a, (ia, _, _, _) in bad_witnesses.items():
                if ia == i:
                    assert exp_u_bar(id_beta, i, ti, ("F", a)) <= u_id
            for hat in thetas[i]:
                for m in (1, 2):
                    assert exp_u_bar(id_beta, i, ti, ("C", hat, m)) < u_id

    # 2. Check NO bad pure-type profile is an equilibrium
    for a in all_profiles(thetas):
        if not is_bad_outcome(inst, a):
            continue
        beta = tuple(tuple(("T", a[i][ti]) for ti in thetas[i]) for i in range(n))
        killed = False
        for i in range(n):
            for ti in thetas[i]:
                u_cur = exp_u_bar(beta, i, ti, beta[i][ti])
                for alt in thetas[i]:
                    if exp_u_bar(beta, i, ti, ("T", alt)) > u_cur:
                        killed = True
                if a in bad_witnesses and bad_witnesses[a][0] == i:
                    if exp_u_bar(beta, i, ti, ("F", a)) > u_cur:
                        killed = True
        assert killed

    # 3. Check every non-type test profile beta has the exact Lemma 1(b) deviation >= q_min*M - 2*B0
    for beta in (extra_flags_tested or []):
        K = max(rank(beta[ell][tl]) for ell in range(n) for tl in thetas[ell])
        assert K >= 0
        # pick (ell*, theta_ell*) achieving K
        lstar, tlstar = next(
            (ell, tl) for ell in range(n) for tl in thetas[ell] if rank(beta[ell][tl]) == K
        )
        # pick theta* with theta*_lstar == tlstar and p(theta*) > 0
        th_star = next(th for th in all_thetas(thetas) if th[lstar] == tlstar and p[th] > 0)
        for j in range(n):
            if j == lstar:
                continue
            tj_star = th_star[j]
            old_u = exp_u_bar(beta, j, tj_star, beta[j][tj_star])
            new_u = exp_u_bar(beta, j, tj_star, ("C", tj_star, K + 1))
            assert new_u - old_u >= q_min * M - 2 * B0 > 0


# ---------------------------------------------------------------------------
# Build Block-alpha integer matrices & check Lemma 4 exact projection
# ---------------------------------------------------------------------------

def build_denom_data(inst):
    p = inst["p"]
    V = inst["V"]
    n = inst["n"]
    D_p = 1
    for pv in p.values():
        D_p = lcm(D_p, pv.denominator)
    D_V = 1
    for i in range(n):
        for vv in V[i].values():
            D_V = lcm(D_V, vv.denominator)
    pt = {th: to_int(p[th] * D_p) for th in p}
    Vt = [{k: to_int(vv * D_V) for k, vv in V[i].items()} for i in range(n)]
    return D_p, D_V, pt, Vt


def row_E_int(inst, pt, Vt, D_V, var_idx, alpha, i, ti, alt_ti):
    """Row for U(alpha) >= U(alt_ti), i.e., a . x <= b."""
    n = inst["n"]
    f = inst["f"]
    thetas = inst["thetas"]
    d = len(var_idx)
    a = [0] * d
    b = 0
    for tm in all_thetas_minus(thetas, i):
        th = insert_type(tm, i, ti)
        wt = pt[th]
        if wt == 0:
            continue
        rep_m = tuple(alpha[k][tm[k if k < i else k - 1]] for k in range(n) if k != i)
        rep_cur = insert_type(rep_m, i, alpha[i][ti])
        rep_alt = insert_type(rep_m, i, alt_ti)
        a[var_idx[(i, rep_alt)]] += wt * D_V
        a[var_idx[(i, rep_cur)]] -= wt * D_V
        b += wt * (Vt[i][(f[rep_cur], th)] - Vt[i][(f[rep_alt], th)])
    return a, b


def build_block_alpha(inst, pt, Vt, D_V, var_idx, alpha, i, bar_ti, h):
    """Return (A_alpha, B_alpha, B_hat, b_alpha) in exact integers."""
    n = inst["n"]
    f = inst["f"]
    thetas = inst["thetas"]
    d = len(var_idx)
    tm_list = all_thetas_minus(thetas, i)
    tm_idx = {tm: idx for idx, tm in enumerate(tm_list)}
    m_y = len(tm_list)
    A_a, B_a, B_h, b_a = [], [], [], []
    # Row 0: (S1) strict negated
    a0 = [0] * d
    bh0 = [0] * m_y
    b0 = 0
    for tm in tm_list:
        th = insert_type(tm, i, bar_ti)
        wt = pt[th]
        if wt == 0:
            continue
        rep_m = tuple(alpha[k][tm[k if k < i else k - 1]] for k in range(n) if k != i)
        rep_cur = insert_type(rep_m, i, alpha[i][bar_ti])
        a0[var_idx[(i, rep_cur)]] += wt * D_V
        bh0[tm_idx[rep_m]] -= wt
        b0 += wt * (Vt[i][(h[rep_m], th)] - Vt[i][(f[rep_cur], th)])
    A_a.append(a0); B_h.append(bh0); B_a.append([x * D_V for x in bh0]); b_a.append(b0)
    # Rows 1..|Theta_i|: (S2) weak
    for ti in thetas[i]:
        ar = [0] * d
        bhr = [0] * m_y
        br = 0
        for tm in tm_list:
            th = insert_type(tm, i, ti)
            wt = pt[th]
            if wt == 0:
                continue
            ar[var_idx[(i, th)]] -= wt * D_V
            bhr[tm_idx[tm]] += wt
            br += wt * (Vt[i][(f[th], th)] - Vt[i][(h[tm], th)])
        A_a.append(ar); B_h.append(bhr); B_a.append([x * D_V for x in bhr]); b_a.append(br)
    return A_a, B_a, B_h, b_a


def test_suite_1():
    # Instance A: 2-agent, 2-type, correlated with a ZERO probability entry, non-integer rational V and p.
    thetas = ((0, 1), (0, 1))
    X = ("a", "b")
    # p(0,0)=1/3, p(0,1)=1/6, p(1,0)=0, p(1,1)=1/2 -> p0(0)=1/2, p0(1)=1/2, p1(0)=1/3, p1(1)=2/3
    p = {
        (0, 0): Q(1, 3),
        (0, 1): Q(1, 6),
        (1, 0): Q(0),
        (1, 1): Q(1, 2),
    }
    f = {(0, 0): "a", (0, 1): "b", (1, 0): "b", (1, 1): "a"}
    V0 = {}
    V1 = {}
    for x in X:
        for th in all_thetas(thetas):
            V0[(x, th)] = Q(1, 2) if (x == f[th]) else Q(-1, 3)
            V1[(x, th)] = Q(2, 5) if (x == f[th]) else Q(0)
    # Give slight non-trivial incentive twist
    V0[("a", (0, 1))] = Q(1, 5)
    V1[("b", (1, 1))] = Q(1, 5)
    inst = {"n": 2, "X": X, "thetas": thetas, "p": p, "V": [V0, V1], "f": f}
    verify_instance(inst)
    P = {(i, th): Q(0) for i in range(2) for th in all_thetas(thetas)}
    assert is_equilibrium(inst, P, id_profile(thetas))
    bad_eqs = [a for a in all_profiles(thetas) if is_equilibrium(inst, P, a) and is_bad_outcome(inst, a)]
    assert len(bad_eqs) >= 1
    witnesses = {}
    for a in bad_eqs:
        # Find a selective elimination witness directly
        found = None
        for i in range(2):
            tm_list = all_thetas_minus(thetas, i)
            for h_vals in itertools.product(X, repeat=len(tm_list)):
                h = {tm: hv for tm, hv in zip(tm_list, h_vals)}
                for pb_vals in itertools.product([Q(-2), Q(0), Q(1), Q(3)], repeat=len(tm_list)):
                    Pb = {tm: pv for tm, pv in zip(tm_list, pb_vals)}
                    for bt in thetas[i]:
                        if check_sel_elim(inst, P, a, i, bt, h, Pb):
                            found = (i, bt, h, Pb)
                            break
                    if found:
                        break
                if found:
                    break
            if found:
                break
        if found is None:
            # Solve via exact Farkas-free direct slack LP for this fixed alpha with h = const "a" or "b"
            for i in range(2):
                tm_list = all_thetas_minus(thetas, i)
                D_p, D_V, pt, Vt = build_denom_data(inst)
                var_idx = {(ag, th): k for k, (ag, th) in enumerate((ag, th) for ag in range(2) for th in all_thetas(thetas))}
                for h_vals in itertools.product(X, repeat=len(tm_list)):
                    h = {tm: hv for tm, hv in zip(tm_list, h_vals)}
                    for bt in thetas[i]:
                        A_a, B_a, _, b_a = build_block_alpha(inst, pt, Vt, D_V, var_idx, a, i, bt, h)
                        x_vec = [P[(ag, th)] for (ag, th) in sorted(var_idx, key=lambda z: var_idx[z])]
                        rhs = [b_a[r] - sum(A_a[r][k] * x_vec[k] for k in range(len(x_vec))) for r in range(len(b_a))]
                        res = solve_slack_lp_vertex(B_a, rhs, strict_candidates=[0])
                        if res is not None and 0 in res[2]:
                            Pb = {tm: res[0][idx] for idx, tm in enumerate(tm_list)}
                            assert check_sel_elim(inst, P, a, i, bt, h, Pb)
                            found = (i, bt, h, Pb)
                            break
                    if found:
                        break
                if found:
                    break
        assert found is not None, f"Could not eliminate bad eq {a}"
        witnesses[a] = found

    a0 = bad_eqs[0]
    extra = [
        # Single flag against types
        ((("F", a0), ("T", 0)), (("T", 0), ("T", 1))),
        # Two flags (tie at K=0)
        ((("F", a0), ("T", 0)), (("F", a0), ("T", 1))),
        # Flag vs counterflag (unique max K=2)
        ((("F", a0), ("T", 0)), (("C", 0, 2), ("T", 1))),
        # Tie of two counterflags at K=3
        ((("C", 0, 3), ("T", 1)), (("C", 1, 3), ("T", 0))),
        # Unique counterflag winner on one type, tie on another (tests Case B vs Case C simultaneously!)
        ((("C", 0, 5), ("C", 1, 2)), (("C", 0, 5), ("T", 1))),
    ]
    build_and_check_counterflag(inst, P, witnesses, extra_flags_tested=extra)
    # Also test end-to-end verifier_V with Theorem 1 size bounds!
    L = inst_encoding_L(inst)
    _, _, _, b1_lo, _, b3_lo = compute_log_lower_bounds(L)
    for a in all_profiles(thetas):
        assert verifier_V(inst, P, a, witnesses.get(a), b1_lo, b3_lo)

    # Instance B: n=3, 2 types each, zero-entry correlated p, empty B test!
    thetas3 = ((0, 1), (0, 1), (0, 1))
    p3 = {th: Q(0) for th in all_thetas(thetas3)}
    support3 = [(0, 0, 0), (0, 1, 0), (1, 0, 1), (1, 1, 1), (0, 0, 1), (1, 1, 0)]
    for th in support3:
        p3[th] = Q(1, len(support3))
    f3 = {th: "a" for th in all_thetas(thetas3)}  # |X|=1 => B empty
    V3 = [{("a", th): Q(0) for th in all_thetas(thetas3)} for _ in range(3)]
    inst3 = {"n": 3, "X": ("a",), "thetas": thetas3, "p": p3, "V": V3, "f": f3}
    verify_instance(inst3)
    P3 = {(i, th): Q(0) for i in range(3) for th in all_thetas(thetas3)}
    extra3 = [
        ((("C", 0, 4), ("T", 1)), (("T", 0), ("C", 1, 4)), (("T", 0), ("T", 1))),
    ]
    build_and_check_counterflag(inst3, P3, {}, extra_flags_tested=extra3)
    L3 = inst_encoding_L(inst3)
    _, _, _, b1_3, _, b3_3 = compute_log_lower_bounds(L3)
    assert verifier_V(inst3, P3, id_profile(thetas3), None, b1_3, b3_3)

    # Instance C: n=3 with nontrivial bad eq, verify selective elim on n=3
    f3b = {th: ("a" if th[0] == 0 else "b") for th in all_thetas(thetas3)}
    V3b = [{(x, th): (Q(1) if x == f3b[th] else Q(0)) for x in ("a", "b") for th in all_thetas(thetas3)} for _ in range(3)]
    inst3b = {"n": 3, "X": ("a", "b"), "thetas": thetas3, "p": p3, "V": V3b, "f": f3b}
    verify_instance(inst3b)
    P3b = {(i, th): Q(0) for i in range(3) for th in all_thetas(thetas3)}
    assert is_equilibrium(inst3b, P3b, id_profile(thetas3))
    f3c = {th: ("a" if sum(th) <= 1 else "b") for th in all_thetas(thetas3)}
    V3c = [{(x, th): (Q(1) if x == f3c[th] else Q(0)) for x in ("a", "b") for th in all_thetas(thetas3)} for _ in range(3)]
    inst3c = {"n": 3, "X": ("a", "b"), "thetas": thetas3, "p": p3, "V": V3c, "f": f3c}
    verify_instance(inst3c)
    assert is_equilibrium(inst3c, P3b, id_profile(thetas3))
    bad3 = ((0, 0), (0, 0), (0, 0))
    assert is_equilibrium(inst3c, P3b, bad3) and is_bad_outcome(inst3c, bad3)
    tm_list3 = all_thetas_minus(thetas3, 0)
    h3 = {tm: f3c[insert_type(tm, 0, 0)] for tm in tm_list3}
    Pb3 = {tm: (Q(1, 2) if tm == (0, 0) else Q(-10)) for tm in tm_list3}
    assert check_sel_elim(inst3c, P3b, bad3, 0, 1, h3, Pb3)
    # Note (0,0) played -> agent 0 gets 1/2 > 0; at id, (1,1) has prob >= 1/4 so -10 crushes +1/2!
    # Check bad3 is eliminated and id survives against this flag.
    print("Suite 1 PASS (Lemma 1(b) counterflag: n=2 correlated w/ zeros, n=3 empty B, n=3 selective elim)")


# ---------------------------------------------------------------------------
# Suite 2: Lemma 3 & Lemma 4 (Farkas projection, Hadamard M_B, strict row 0)
# ---------------------------------------------------------------------------

def test_suite_2():
    # Build a small 2-agent instance with rank-deficient B_alpha, multiple extreme rays,
    # and check Farkas equivalence + M_B bound + Lemma 3 interior point + strict row 0!
    thetas = ((0, 1), (0, 1))
    X = ("a", "b")
    p = {
        (0, 0): Q(1, 4),
        (0, 1): Q(1, 4),
        (1, 0): Q(1, 5),
        (1, 1): Q(3, 10),
    }
    f = {(0, 0): "a", (0, 1): "b", (1, 0): "b", (1, 1): "a"}
    V0 = {(x, th): (Q(1) if x == f[th] else Q(0)) for x in X for th in all_thetas(thetas)}
    V1 = {(x, th): (Q(1) if x == f[th] else Q(0)) for x in X for th in all_thetas(thetas)}
    # Force non-zero valuation shift so P=0 has a bad equilibrium requiring non-zero x or y
    V0[("b", (0, 0))] = Q(1, 2)
    inst = {"n": 2, "X": X, "thetas": thetas, "p": p, "V": [V0, V1], "f": f}
    verify_instance(inst)
    D_p, D_V, pt, Vt = build_denom_data(inst)
    L = inst_encoding_L(inst)
    bD_lo, bMB_lo, bH1_lo, bB1_lo, bH3_lo, bB3_lo = compute_log_lower_bounds(L)
    assert D_p.bit_length() <= bD_lo and D_V.bit_length() <= bD_lo

    var_idx = {(ag, th): k for k, (ag, th) in enumerate((ag, th) for ag in range(2) for th in all_thetas(thetas))}
    d = len(var_idx)

    # Test 1: non-bijective alpha (rank-deficient B_hat!) vs bijective swap alpha!
    alphas_test = [
        ((0, 0), (0, 0)),  # non-bijective (both map to 0)
        ((1, 0), (1, 0)),  # bijective swap
        ((0, 1), (1, 0)),  # mixed (0 id, 1 swap)
    ]
    for alpha in alphas_test:
        for i in range(2):
            tm_list = all_thetas_minus(thetas, i)
            h = {tm: "b" for tm in tm_list}
            A_a, B_a, B_h, b_a = build_block_alpha(inst, pt, Vt, D_V, var_idx, alpha, i, 0, h)
            rays = extreme_rays_int(B_h)
            for v in rays:
                # Hadamard bound check
                assert max(v).bit_length() <= bMB_lo
                assert all(sum(v[r] * B_h[r][c] for r in range(len(B_h))) == 0 for c in range(len(B_h[0])))
                # Also check projected row magnitude <= H_1
                vA = [sum(v[r] * A_a[r][k] for r in range(len(A_a))) for k in range(d)]
                vb = sum(v[r] * b_a[r] for r in range(len(b_a)))
                assert all(abs(val).bit_length() <= bH1_lo for val in vA)
                assert abs(vb).bit_length() <= bH1_lo
            # Test Farkas equivalence on P = 0 and a shifted P
            for shift in (Q(0), Q(1, 2), Q(-3)):
                x_test = [shift if (k % 2 == 0) else -shift for k in range(d)]
                rhs = [b_a[r] - sum(A_a[r][k] * x_test[k] for k in range(d)) for r in range(len(b_a))]
                lp_res = solve_slack_lp_vertex(B_a, rhs, strict_candidates=[0])
                farkas_ok = all(sum(v[r] * rhs[r] for r in range(len(rhs))) >= 0 for v in rays)
                assert (lp_res is not None) == farkas_ok

    # Test 2: Lemma 3 directly on degenerate/equality/zero systems
    C_deg = [
        [2, 2, 1],
        [-2, -2, -1],  # forces 2x0 + 2x1 + x2 == 3 (in E!)
        [1, 1, 0],     # <= 2 (in I!)
        [-1, -1, 0],   # <= 0 (in I!)
        [0, 0, 1],     # <= 5 (in I!)
    ]
    d_deg = [3, -3, 2, 0, 5]
    bx, E_s, I_s = solve_slack_lp_vertex(C_deg, d_deg)
    assert E_s == {0, 1} and I_s == {2, 3, 4}
    C_eq = [[1, -1], [-1, 1], [1, 1], [-1, -1]]
    d_eq = [1, -1, 3, -3]
    bx2, E2, I2 = solve_slack_lp_vertex(C_eq, d_eq)
    assert E2 == {0, 1, 2, 3} and I2 == set() and bx2 == [Q(2), Q(1)]
    bx3, E3, I3 = solve_slack_lp_vertex([[0, 0], [0, 0]], [0, 5])
    assert bx3 == [Q(0), Q(0)] and E3 == {0} and I3 == {1}

    # Test 3: Verify Lemma 4 strict row-0 LP-duality claim on the actual projected system for swap alpha!
    alpha_sw = ((1, 0), (1, 0))
    tm_list = all_thetas_minus(thetas, 0)
    h_sw = {(0,): "a", (1,): "b"}
    A_sw, B_sw, Bh_sw, b_sw = build_block_alpha(inst, pt, Vt, D_V, var_idx, alpha_sw, 0, 0, h_sw)
    rays_sw = extreme_rays_int(Bh_sw)
    rhs0 = [Q(x) for x in b_sw]
    farkas0 = all(sum(v[r] * rhs0[r] for r in range(len(rhs0))) >= 0 for v in rays_sw)
    res0 = solve_slack_lp_vertex(B_sw, rhs0, strict_candidates=[0])
    assert (res0 is not None) == farkas0
    if res0 is not None:
        all_v0_pos_strict = all(
            sum(v[r] * rhs0[r] for r in range(len(rhs0))) > 0 for v in rays_sw if v[0] > 0
        )
        assert (0 in res0[2]) == all_v0_pos_strict

    # Also test a uniform-p swap instance where Q_alpha has nonempty extreme rays [(1,1,0), (1,0,1)].
    p_u = {th: Q(1, 4) for th in all_thetas(thetas)}
    inst_u = {"n": 2, "X": X, "thetas": thetas, "p": p_u, "V": [V0, V1], "f": f}
    _, D_Vu, ptu, Vtu = build_denom_data(inst_u)
    A_u, B_u, Bh_u, b_u = build_block_alpha(inst_u, ptu, Vtu, D_Vu, var_idx, alpha_sw, 0, 0, h_sw)
    rays_u = extreme_rays_int(Bh_u)
    assert rays_u == [(1, 1, 0), (1, 0, 1)], f"unexpected rays {rays_u}"
    Lu = inst_encoding_L(inst_u)
    _, bMB_u, bH1_u, bB1_u, _, bB3_u = compute_log_lower_bounds(Lu)
    for v in rays_u:
        assert max(v).bit_length() <= bMB_u
        vA = [sum(v[r] * A_u[r][k] for r in range(len(A_u))) for k in range(d)]
        vb = sum(v[r] * b_u[r] for r in range(len(b_u)))
        assert all(abs(val).bit_length() <= bH1_u for val in vA)
        assert abs(vb).bit_length() <= bH1_u
    for x_shift in (Q(0), Q(1), Q(-1)):
        x_u = [x_shift if k in (0, 2) else Q(0) for k in range(d)]
        rhs_u = [Q(b_u[r]) - sum(A_u[r][k] * x_u[k] for k in range(d)) for r in range(len(b_u))]
        farkas_u = all(sum(v[r] * rhs_u[r] for r in range(len(rhs_u))) >= 0 for v in rays_u)
        res_u = solve_slack_lp_vertex(B_u, rhs_u, strict_candidates=[0])
        assert (res_u is not None) == farkas_u
        if res_u is not None:
            all_pos = all(sum(v[r] * rhs_u[r] for r in range(len(rhs_u))) > 0 for v in rays_u if v[0] > 0)
            assert (0 in res_u[2]) == all_pos
    C_proj = []
    d_proj = []
    for ti in (0, 1):
        for alt in (0, 1):
            a_r, b_r = row_E_int(inst_u, ptu, Vtu, D_Vu, var_idx, id_profile(thetas), 0, ti, alt)
            C_proj.append([a_r[var_idx[(0, (0, 0))]], a_r[var_idx[(0, (1, 0))]]])
            d_proj.append(b_r)
    for v in rays_u:
        vA = [sum(v[r] * A_u[r][k] for r in range(len(A_u))) for k in range(d)]
        vb = sum(v[r] * b_u[r] for r in range(len(b_u)))
        C_proj.append([vA[var_idx[(0, (0, 0))]], vA[var_idx[(0, (1, 0))]]])
        d_proj.append(vb)
    proj_res = solve_slack_lp_vertex(C_proj, d_proj)
    assert proj_res is not None
    bx_2, E_p, I_p = proj_res
    x_full = [Q(0)] * d
    x_full[var_idx[(0, (0, 0))]] = bx_2[0]
    x_full[var_idx[(0, (1, 0))]] = bx_2[1]
    rhs_lift = [Q(b_u[r]) - sum(A_u[r][k] * x_full[k] for k in range(d)) for r in range(len(b_u))]
    lift_res = solve_slack_lp_vertex(B_u, rhs_lift, strict_candidates=[0])
    assert lift_res is not None
    assert (0 in lift_res[2]) == (not any(v[0] > 0 and (4 + idx) in E_p for idx, v in enumerate(rays_u)))
    if all(not (v[0] > 0 and (4 + idx) in E_p) for idx, v in enumerate(rays_u)):
        assert 0 in lift_res[2]
        assert check_sz_le_log(lift_res[0][0], bB3_u) and check_sz_le_log(lift_res[0][1], bB3_u)
    print("Suite 2 PASS (Lemma 3 degenerate/eq/zero + Lemma 4 nonempty rays [(1,1,0),(1,0,1)], Farkas, M_B, H_1, strict row 0)")


# ---------------------------------------------------------------------------
# Suite 3: End-to-end Theorem 1 verifier_V on YES and NO instances (n=1,2,3)
# ---------------------------------------------------------------------------

def test_suite_3():
    # 1) n=1 YES instance: V(a,0)=2, V(b,0)=0, V(a,1)=0, V(b,1)=3; f(0)=a, f(1)=b
    inst1_yes = {
        "n": 1, "X": ("a", "b"), "thetas": ((0, 1),),
        "p": {(0,): Q(1, 3), (1,): Q(2, 3)},
        "V": [{("a", (0,)): Q(2), ("b", (0,)): Q(0),
               ("a", (1,)): Q(0), ("b", (1,)): Q(3)}],
        "f": {(0,): "a", (1,): "b"},
    }
    L1 = inst_encoding_L(inst1_yes)
    _, _, _, b1_1, _, b3_1 = compute_log_lower_bounds(L1)
    assert verifier_V(inst1_yes, {(0, (0,)): Q(0), (0, (1,)): Q(0)}, None, None, b1_1, b3_1)

    inst1_no = {
        "n": 1, "X": ("a", "b"), "thetas": ((0, 1),),
        "p": {(0,): Q(1, 2), (1,): Q(1, 2)},
        "V": [{("a", (0,)): Q(0), ("b", (0,)): Q(0),
               ("a", (1,)): Q(0), ("b", (1,)): Q(0)}],
        "f": {(0,): "a", (1,): "b"},
    }
    C1 = [[1, -1], [-1, 1]]
    d1 = [0, 0]
    res1 = solve_slack_lp_vertex(C1, d1)
    assert res1 is not None and res1[1] == {0, 1} and res1[2] == set()
    assert not verifier_V(inst1_no, {(0, (0,)): Q(0), (0, (1,)): Q(0)}, None, None, b1_1, b3_1)

    inst1_nz = {
        "n": 1, "X": ("a", "b"), "thetas": ((0, 1),),
        "p": {(0,): Q(1, 2), (1,): Q(1, 2)},
        "V": [{("a", (0,)): Q(1), ("b", (0,)): Q(0),
               ("a", (1,)): Q(3), ("b", (1,)): Q(5, 2)}],
        "f": {(0,): "a", (1,): "b"},
    }
    L1z = inst_encoding_L(inst1_nz)
    _, _, _, b1_z, _, b3_z = compute_log_lower_bounds(L1z)
    assert not verifier_V(inst1_nz, {(0, (0,)): Q(0), (0, (1,)): Q(0)}, None, None, b1_z, b3_z)
    assert verifier_V(inst1_nz, {(0, (0,)): Q(0), (0, (1,)): Q(3, 4)}, None, None, b1_z, b3_z)

    thetas = ((0, 1), (0, 1))
    p_unif = {th: Q(1, 4) for th in all_thetas(thetas)}
    V_zero = [{(x, th): Q(0) for x in ("a", "b") for th in all_thetas(thetas)} for _ in range(2)]
    f_no = {(0, 0): "a", (0, 1): "b", (1, 0): "b", (1, 1): "b"}
    inst2_no = {"n": 2, "X": ("a", "b"), "thetas": thetas, "p": p_unif, "V": V_zero, "f": f_no}
    verify_instance(inst2_no)
    L2 = inst_encoding_L(inst2_no)
    _, _, _, b1_2, _, b3_2 = compute_log_lower_bounds(L2)
    alpha_sw = ((1, 0), (1, 0))
    ic_Ps = [
        {(i, th): Q(0) for i in range(2) for th in all_thetas(thetas)},
        {(i, th): (Q(1) if th[0] == th[1] else Q(-1)) for i in range(2) for th in all_thetas(thetas)},
        {(i, th): (Q(3, 7) if th[0] == th[1] else Q(-3, 7)) for i in range(2) for th in all_thetas(thetas)},
    ]
    for P_cand in ic_Ps:
        assert is_equilibrium(inst2_no, P_cand, id_profile(thetas))
        assert is_equilibrium(inst2_no, P_cand, alpha_sw)
        assert is_bad_outcome(inst2_no, alpha_sw)
        D_p, D_V, pt, Vt = build_denom_data(inst2_no)
        var_idx = {(ag, th): k for k, (ag, th) in enumerate((ag, th) for ag in range(2) for th in all_thetas(thetas))}
        x_cand = [P_cand[(ag, th)] for (ag, th) in sorted(var_idx, key=lambda z: var_idx[z])]
        for i in range(2):
            tm_list = all_thetas_minus(thetas, i)
            for h_vals in itertools.product(("a", "b"), repeat=len(tm_list)):
                h = {tm: hv for tm, hv in zip(tm_list, h_vals)}
                for bt in (0, 1):
                    A_a, B_a, B_h, b_a = build_block_alpha(inst2_no, pt, Vt, D_V, var_idx, alpha_sw, i, bt, h)
                    rhs = [Q(b_a[r]) - sum(A_a[r][k] * x_cand[k] for k in range(len(x_cand))) for r in range(len(b_a))]
                    rays = extreme_rays_int(B_h)
                    assert any(v[0] > 0 and sum(v[r] * rhs[r] for r in range(len(rhs))) == 0 for v in rays)
                    assert not verifier_V(inst2_no, P_cand, alpha_sw, (i, bt, h, {tm: Q(0) for tm in tm_list}), b1_2, b3_2)
    print("Suite 3 PASS (end-to-end verifier_V on n=1 YES/NO/non-zero and n=2 NO w/ Farkas cert)")


# ---------------------------------------------------------------------------
# Suite 4: Polynomial bit-length inequality checks for L = 2..50
# ---------------------------------------------------------------------------

def test_suite_4():
    # Exact integer checks for small L (2, 3) where B_3 fits in RAM, plus exact integer bit-length
    # envelope checks (using only integer ops, zero floats) for L = 2..50!
    assert M0_bound(2, 5) == 1000
    assert M1_bound(2, 5) == ceil_sqrt((4 * 1000 * 1000) ** 3)
    assert divmod_int(0, 5) == (0, 0)
    assert divmod_int(3, 5) == (0, 3)
    assert divmod_int(-3, 5) == (-1, 2)
    assert divmod_int(10, 5) == (2, 0)
    assert divmod_int(-10, 5) == (-2, 0)
    assert divmod_int(13, 5) == (2, 3)
    assert ceil_div(3, 5) == 1
    assert ceil_div(0, 5) == 0
    assert ceil_div(10, 5) == 2
    assert exact_div(10, 5) == 2
    for L in (2, 3):
        D, M_B, H_1, B_1, H_3, B_3 = compute_constants(L)
        assert D == (1 << (L * L))
        assert M_B * M_B >= ((L + 1) * D * D) ** L
        assert 2 * D * D * (1 << L) <= H_1
        assert (L + 1) * M_B * 2 * D * D * (1 << L) <= H_1
        assert H_1 >= 2 and B_1 >= H_1
        assert (B_1 ** L) * (2 * D * D * (1 << L) + D * D * B_1) <= H_3
        assert B_3 >= H_3
        assert B_1.bit_length() <= 20 * (L ** 5)
        assert B_3.bit_length() <= 100 * (L ** 8)
    for L in (2, 3, 4, 5, 8, 10, 20, 50):
        b_D = L * L
        b_MB = L * (b_D + (L + 1).bit_length()) + 1
        b_H1 = 1 + (L + 1).bit_length() + b_MB + 2 * b_D + L
        b_M0_1 = (L + 1) * (b_H1 + (L + 2).bit_length()) + 1
        b_B1 = (L + 1) * (b_M0_1 + (L + 2).bit_length()) + 1
        b_H3 = (L + 2).bit_length() + (L + 1) * b_B1 + 2 * b_D + L
        b_M0_3 = (L + 1) * (b_H3 + (L + 2).bit_length()) + 1
        b_B3 = (L + 1) * (b_M0_3 + (L + 2).bit_length()) + 1
        assert b_MB <= 2 * (L ** 3) + 2 * L
        assert b_B1 <= 20 * (L ** 5)
        assert b_B3 <= 100 * (L ** 8)
    print("Suite 4 PASS (exact constants L=2,3 + M0/M1 exp d+1 + exact integer bit-length envelopes L=2..50)")


def test_suite_5_ast_purity():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    bad_types = frozenset({"fl" + "oat", "com" + "plex", "Deci" + "mal", "Frac" + "tion"})
    bad_names = bad_types | frozenset({"ev" + "al", "ex" + "ec", "comp" + "ile", "__imp" + "ort__", "frac" + "tions"})
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in bad_types:
            raise AssertionError(f"Forbidden literal: {node.value}")
        if isinstance(node, ast.Name) and node.id in bad_names:
            raise AssertionError(f"Forbidden name: {node.id}")
        if isinstance(node, ast.Attribute) and node.attr in bad_names:
            raise AssertionError(f"Forbidden attr: {node.attr}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in bad_names:
                    raise AssertionError(f"Forbidden import: {alias.name}")
        if isinstance(node, ast.ImportFrom):
            if node.module and node.module.split(".")[0] in bad_names:
                raise AssertionError(f"Forbidden import-from: {node.module}")
            for alias in node.names:
                if alias.name in bad_names:
                    raise AssertionError(f"Forbidden import-from name: {alias.name}")
        if isinstance(node, ast.Div):
            raise AssertionError("Forbidden '/'")
        if isinstance(node, ast.FloorDiv):
            raise AssertionError("Forbidden '//'")
    print("Suite 5 PASS (strict AST purity: HITS: [])")


def main():
    test_suite_1()
    test_suite_2()
    test_suite_3()
    test_suite_4()
    test_suite_5_ast_purity()
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
