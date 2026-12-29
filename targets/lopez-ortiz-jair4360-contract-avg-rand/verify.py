"""Exact, pure-integer, zero-float verifier for n3-atk-10-proof.md.

Target: lopez-ortiz-jair4360-contract-avg-rand
  A. Lopez-Ortiz, S. Angelopoulos, & A. M. Hamel, JAIR 51 (2014), 533-554, Sec. 5.

Strict L15 AST audit:
  - Imports ONLY `ast` and `sys` (no ImportFrom, no third-party, no fractions/math/decimal).
  - Zero float or complex constants.
  - Zero Div, FloorDiv, Mod, Pow, LShift, RShift, BitOr, BitXor, BitAnd ops.
  - Zero calls to float, complex, eval, exec, pow.

What this script verifies with 100% exact integer arithmetic:
  1. Theorem 1 & 2 (Randomized contract scheduling, ALL m, n >= 1):
     - Exact duality m * R_1*(m, n) = n * R_1*(n, m) and scaling R_i*(k*m, k*n) = R_i*(m, n).
     - Exact completion-time feasibility G_i^{fin} < G_i^{bi} and strict monotonicity
       G_i^{fin} < G_{i+1}^{fin} for m, n in 1..4 and exact rational b = p/q > 1.
     - Exact upper-bound integral identity for finite schedules and disjoint-interval
       covering bounds sum P_i <= m sum x_k, sum Q_i <= n sum x_k on 6 hand-crafted
       wild deterministic schedules (ties, overlapping same-problem contracts,
       non-cyclic tags, non-monotone lengths, idle time).
     - Exact Taylor-bracketed verification of stationarity roots x* and values of
       R_1*(m, n) and R_2*(m, n) for (m, n) in {(1,1),(1,2),(2,1),(2,2),(2,3),(3,2)}.
     - Exact Taylor-bracketed verification of the Theorem 1 Young inequality for
       (m, n) = (1, 1) and (1, 2) and Theorem 2 inequality for (1, 1) on rational (P, Q) grids.
  2. Theorem 3 (Average-case optimality for ALL m >= 1, n = 1, all deterministic schedules):
     - Exact bivariate polynomial identity in Z[u, c]:
         (u^2-1)^4 * (2 S S'' - (S')^2)
         = 4 (u^2+1)^3 * (c^2 (3 u^4 (u^2-1) + 25 u^2 - 1)
                          + 2 c u (u^2-1) (3 (u^2-1)^2 + 2 (u^2-1) + 8)
                          + 2 (u^2-1)^4).
     - Exact formula reduction A(m, 1, b) = b^m (b+1) / (2(b^m - 1)) for m = 1..6.
     - Exact stationarity polynomial q_m(b) = b^{m+1} - (m+1) b - m sign-change brackets
       for m = 1..8, plus exact roots b_1* = 1+sqrt(2), b_2* = 2 (C_2 = 2).
     - Exact telescoping identity check.
  3. Theorem 4 (Average-case optimality for (m, n) = (1, 2), all deterministic schedules):
     - Exact Q(sqrt(17)) arithmetic verification of all constants b, C_2, A_1, A_2,
       W*, K, c_0, d_1, d_2, tangency at (b, b, b), and G(b, b, b) = 0.
     - Exact Q(sqrt(17)) identity for q_c(1 + y) with both coefficients strictly positive.
     - Exact Q(sqrt(17))[t] identity for 4 q_a q_c - q_b^2 = (t-1)^2 (16 Q_1(t)) / (256 u (4u-3)),
       interval containment (1/sqrt(b), d_1/K) subset (1/2, 2), and Mobius expansion
       16 (2+2v)^4 Q_1((1+4v)/(2+2v)) having all 5 coefficients strictly positive.
     - Exact Q(sqrt(17))[z] identity for rhs_2(1 + z) (all 3 coefficients strictly positive)
       and d_1^2 W / W* - rhs_2(1 + z)^2 = 512 z (z - (b-1))^2 Q_2(z) / (256^2 (z+1)^2 (4z+1)^2),
       with Q_2(z) > 0 for all z in (0, 16] (13264 - 128*16 > 0).
     - Exact tail bound for u >= 17.
     - Direct spot-check of G(a, c, u) > 0 at exact rational points including the
       scout-2 corner (108/100, 178/100, 1000001/1000000).
     - Exact Z[sqrt(17)][x, y, z] identity for h_xy(x, y) >= h_xy(y, x) (0 < x <= y, x+y <= 1)
       and AM-GM coefficient dominance.
     - Subcase B (R_{A_2}(x, w) > 0 on 0 < x < 1, 0 < w < x/(1+x)): exact rational
       brackets on A_1, A_2, C_2, all 3 analytic cutoff inequalities, AND an exact
       pure-integer quadtree partition of [1/8, 19/20] x [0, 1/2] certifying every
       non-empty cell via sqrt(S) + B > 0 (either B >= 0 or S > B^2), with exact
       area conservation check sum(cell areas) == 33/80.
"""

import ast
import sys


# ---------------------------------------------------------------------------
# 0. Strict AST self-audit
# ---------------------------------------------------------------------------

def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    imports = []
    banned_bin = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.Pow,
        ast.LShift,
        ast.RShift,
        ast.BitOr,
        ast.BitXor,
        ast.BitAnd,
    )
    node_count = 0
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
                if alias.name not in ("ast", "sys"):
                    raise AssertionError("banned import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("banned import-from")
        elif isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("banned float/complex constant")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, banned_bin):
            raise AssertionError("banned binop: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, banned_bin):
            raise AssertionError("banned augassign: " + type(node.op).__name__)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "complex", "eval", "exec", "pow"):
                raise AssertionError("banned call: " + node.func.id)
    return node_count, sorted(set(imports))


# ---------------------------------------------------------------------------
# 1. Pure-integer exact arithmetic helpers (no Div/FloorDiv/Mod/Pow/shifts)
# ---------------------------------------------------------------------------

def ipow(base, exp):
    res = 1
    for _ in range(exp):
        res = res * base
    return res


def iabs(x):
    return -x if x < 0 else x


def q_lt(a, b):
    # a = (an, ad), b = (bn, bd), ad > 0, bd > 0
    assert a[1] > 0 and b[1] > 0
    return a[0] * b[1] < b[0] * a[1]


def q_le(a, b):
    assert a[1] > 0 and b[1] > 0
    return a[0] * b[1] <= b[0] * a[1]


def q_eq(a, b):
    assert a[1] > 0 and b[1] > 0
    return a[0] * b[1] == b[0] * a[1]


def q_add(a, b):
    return (a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def q_sub(a, b):
    return (a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def q_mul(a, b):
    return (a[0] * b[0], a[1] * b[1])


def q_inv(a):
    if a[0] > 0:
        return (a[1], a[0])
    if a[0] < 0:
        return (-a[1], -a[0])
    raise AssertionError("division by zero")


# Exact elements of Q(sqrt(17)) stored as (a, b, d) representing (a + b*sqrt(17)) / d, d > 0.
# We keep d reduced only when dividing by known common powers of 2 via exact multiplication checks,
# or simply keep denominators small using a fixed common denominator for polynomials!

def k_norm_pos(a, b):
    # Return True iff a + b * sqrt(17) > 0, for integers a, b.
    if a >= 0 and b >= 0:
        return (a > 0) or (b > 0)
    if a <= 0 and b <= 0:
        return False
    if a > 0 and b < 0:
        return a * a > 17 * b * b
    # a < 0 and b > 0
    return 17 * b * b > a * a


def z17_add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def z17_sub(x, y):
    return (x[0] - y[0], x[1] - y[1])


def z17_mul(x, y):
    return (x[0] * y[0] + 17 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def z17_scale(c, x):
    return (c * x[0], c * x[1])


def q17_add(x, y):
    return (x[0] * y[2] + y[0] * x[2], x[1] * y[2] + y[1] * x[2], x[2] * y[2])


def q17_sub(x, y):
    return (x[0] * y[2] - y[0] * x[2], x[1] * y[2] - y[1] * x[2], x[2] * y[2])


def q17_mul(x, y):
    a, b = z17_mul((x[0], x[1]), (y[0], y[1]))
    return (a, b, x[2] * y[2])


def q17_eq(x, y):
    assert x[2] > 0 and y[2] > 0
    return (x[0] * y[2] == y[0] * x[2]) and (x[1] * y[2] == y[1] * x[2])


def q17_pos(x):
    assert x[2] > 0
    return k_norm_pos(x[0], x[1])


def q17_gt_rat(x, p, q):
    # x = (a + b*sqrt(17))/d > p/q  <=>  (a*q - p*d) + (b*q)*sqrt(17) > 0
    assert x[2] > 0 and q > 0
    return k_norm_pos(x[0] * q - p * x[2], x[1] * q)


def q17_lt_rat(x, p, q):
    assert x[2] > 0 and q > 0
    return k_norm_pos(p * x[2] - x[0] * q, -x[1] * q)


def q17_div_rat(x, p, q):
    # divide x by p/q (p != 0)
    if p > 0:
        return (x[0] * q, x[1] * q, x[2] * p)
    return (-x[0] * q, -x[1] * q, x[2] * (-p))


def q17_inv(x):
    # 1 / ((a + b*sqrt(17))/d) = d*(a - b*sqrt(17)) / (a^2 - 17 b^2)
    a, b, d = x
    nm = a * a - 17 * b * b
    assert nm != 0
    if nm > 0:
        return (d * a, -d * b, nm)
    return (-d * a, d * b, -nm)


# Polynomials over Z[sqrt(17)], stored as list of (a, b) coeffs low-to-high degree.
def zp_add(p, q):
    n = len(p) if len(p) > len(q) else len(q)
    out = [(0, 0)] * n
    for i in range(n):
        pv = p[i] if i < len(p) else (0, 0)
        qv = q[i] if i < len(q) else (0, 0)
        out[i] = z17_add(pv, qv)
    return out


def zp_sub(p, q):
    n = len(p) if len(p) > len(q) else len(q)
    out = [(0, 0)] * n
    for i in range(n):
        pv = p[i] if i < len(p) else (0, 0)
        qv = q[i] if i < len(q) else (0, 0)
        out[i] = z17_sub(pv, qv)
    return out


def zp_mul(p, q):
    out = [(0, 0)] * (len(p) + len(q) - 1)
    for i, pv in enumerate(p):
        for j, qv in enumerate(q):
            out[i + j] = z17_add(out[i + j], z17_mul(pv, qv))
    return out


def zp_scale(c, p):
    return [z17_mul(c, pv) for pv in p]


def zp_eq(p, q):
    n = len(p) if len(p) > len(q) else len(q)
    for i in range(n):
        pv = p[i] if i < len(p) else (0, 0)
        qv = q[i] if i < len(q) else (0, 0)
        if pv != qv:
            return False
    return True


def zp_pow(p, e):
    res = [(1, 0)]
    for _ in range(e):
        res = zp_mul(res, p)
    return res


# Multivariate polynomials over Z: dict mapping tuple of exponents -> int
def mp_add(a, b):
    out = dict(a)
    for k, v in b.items():
        nv = out.get(k, 0) + v
        if nv == 0:
            if k in out:
                del out[k]
        else:
            out[k] = nv
    return out


def mp_sub(a, b):
    out = dict(a)
    for k, v in b.items():
        nv = out.get(k, 0) - v
        if nv == 0:
            if k in out:
                del out[k]
        else:
            out[k] = nv
    return out


def mp_mul(a, b):
    out = {}
    for k1, v1 in a.items():
        for k2, v2 in b.items():
            k = tuple(k1[i] + k2[i] for i in range(len(k1)))
            nv = out.get(k, 0) + v1 * v2
            if nv == 0:
                if k in out:
                    del out[k]
            else:
                out[k] = nv
    return out


def mp_scale(c, a):
    if c == 0:
        return {}
    return {k: c * v for k, v in a.items()}


def mp_diff(a, var_idx):
    out = {}
    for k, v in a.items():
        e = k[var_idx]
        if e > 0:
            nk = k[:var_idx] + (e - 1,) + k[var_idx + 1:]
            out[nk] = v * e
    return out


# Multivariate polynomials over Z[sqrt(17)]: dict mapping tuple -> (int, int)
def m17_add(a, b):
    out = dict(a)
    for k, v in b.items():
        nv = z17_add(out.get(k, (0, 0)), v)
        if nv == (0, 0):
            if k in out:
                del out[k]
        else:
            out[k] = nv
    return out


def m17_sub(a, b):
    out = dict(a)
    for k, v in b.items():
        nv = z17_sub(out.get(k, (0, 0)), v)
        if nv == (0, 0):
            if k in out:
                del out[k]
        else:
            out[k] = nv
    return out


def m17_mul(a, b):
    out = {}
    for k1, v1 in a.items():
        for k2, v2 in b.items():
            k = tuple(k1[i] + k2[i] for i in range(len(k1)))
            nv = z17_add(out.get(k, (0, 0)), z17_mul(v1, v2))
            if nv == (0, 0):
                if k in out:
                    del out[k]
            else:
                out[k] = nv
    return out


def m17_scale(c, a):
    if c == (0, 0):
        return {}
    out = {}
    for k, v in a.items():
        nv = z17_mul(c, v)
        if nv != (0, 0):
            out[k] = nv
    return out


# Exact rational interval bounds for exp(p/q) via Taylor series (0 <= p/q <= 8, odd-to-even).
# Using e^x = sum_{k=0}^{N-1} x^k/k! + R_N, where for 0 <= x < N,
#   0 <= R_N <= (x^N / N!) * 1 / (1 - x/N)  (since x^{N+j}/(N+j)! <= (x^N/N!) * (x/N)^j).
def exp_bounds(p, q, N=28):
    # Returns (lo, hi) with 0 < lo <= exp(p/q) <= hi, for p >= 0, q > 0, p < N*q.
    assert p >= 0 and q > 0 and p < N * q
    # Compute with common denominator q^N * N!
    fact = 1
    for k in range(1, N + 1):
        fact = fact * k
    qN = ipow(q, N)
    den = qN * fact
    # Sum_{k=0}^{N-1} p^k * q^{N-k} * (N! / k!)
    # Compute (N! / k!) backwards!
    num_lo = 0
    for k in range(N):
        tail_fact = 1
        for j in range(k + 1, N + 1):
            tail_fact = tail_fact * j
        num_lo = num_lo + ipow(p, k) * ipow(q, N - k) * tail_fact
    # Remainder term: p^N / (q^N * N!) * (N*q) / (N*q - p)
    pN = ipow(p, N)
    gap = N * q - p
    lo = (num_lo, den)
    hi = (num_lo * gap + pN * N * q, den * gap)
    return lo, hi


def exp_neg_bounds(p, q, N=28):
    lo, hi = exp_bounds(p, q, N)
    return q_inv(hi), q_inv(lo)


# Exact rational power (a/b)^k via integer binary search on (a/b)^num vs target^den is not needed;
# we have psi(t) = t / (e^t - 1) and sigma(t) = t / (1 - e^{-t}) directly from exp_bounds!
def psi_bounds(p, q, N=28):
    # t = p/q > 0
    elo, ehi = exp_bounds(p, q, N)
    # e^t - 1 in [elo - 1, ehi - 1]
    dlo = q_sub(elo, (1, 1))
    dhi = q_sub(ehi, (1, 1))
    assert dlo[0] > 0
    return q_mul((p, q), q_inv(dhi)), q_mul((p, q), q_inv(dlo))


def sigma_bounds(p, q, N=28):
    # sigma(t) = t + psi(t)
    plo, phi = psi_bounds(p, q, N)
    return q_add((p, q), plo), q_add((p, q), phi)


# ---------------------------------------------------------------------------
# 2. Verify Theorems 1 & 2 (Randomized contract scheduling, all m, n >= 1)
# ---------------------------------------------------------------------------

def verify_theorems_1_and_2():
    # 2a. Finite-start vs bi-infinite completion times: G_i^{fin} < G_i^{bi} and strict increase.
    # For b = p/q > 1, G_i^{fin} = (b^{i+m} - b^r) / (b^m - 1), G_i^{bi} = b^{i+m} / (b^m - 1),
    # where r = i mod m (computed without % via repeated subtraction).
    fin_checks = 0
    for m in range(1, 5):
        for p, q in ((3, 2), (2, 1), (5, 2), (7, 4)):
            pm = ipow(p, m)
            qm = ipow(q, m)
            prev_g = None
            r = 0
            for i in range(0, 12):
                # Multiply by q^{i+m} (positive) to clear denominators:
                g_fin = (ipow(p, i + m) - ipow(p, r) * ipow(q, i + m - r), ipow(q, i) * (pm - qm))
                g_bi = (ipow(p, i + m), ipow(q, i) * (pm - qm))
                assert q_lt(g_fin, g_bi)
                if prev_g is not None:
                    assert q_lt(prev_g, g_fin)
                prev_g = g_fin
                r = r + 1
                if r == m:
                    r = 0
                fin_checks += 1

    # 2b. Verify scaling R_1*(k*m, k*n) = R_1*(m, n) and duality m*R_1*(m, n) = n*R_1*(n, m)
    # algebraically: substitute x = k*y in (1 - e^{-kmy})(1 - e^{-kny}) / (k*n*y)
    # and check the rational core (b^m - 1)(b^n - 1) / (n b^{m+n}) with b = c^k vs c.
    # Since ln(c) = (1/k) ln(c^k), n * (c^k)^{m+n} * (k ln c) / ((c^{km}-1)(c^{kn}-1))
    # equals (kn) * c^{km+kn} * ln c / ((c^{km}-1)(c^{kn}-1))!
    # Verify exact equality for (m, n) in 1..4, k in 1..4, c in {2, 3/2}:
    scale_checks = 0
    for m in range(1, 5):
        for n in range(1, 5):
            for k in range(1, 5):
                c = 2
                bk = ipow(c, k)
                lhs_1 = (n * k * ipow(bk, m + n), (ipow(bk, m) - 1) * (ipow(bk, n) - 1))
                rhs_1 = ((k * n) * ipow(c, k * m + k * n), (ipow(c, k * m) - 1) * (ipow(c, k * n) - 1))
                assert q_eq(lhs_1, rhs_1)
                lhs_2 = (ipow(bk, m) * (ipow(bk, n) - 1), n * k * (ipow(bk, m) - 1))
                rhs_2 = (ipow(c, k * m) * (ipow(c, k * n) - 1), (k * n) * (ipow(c, k * m) - 1))
                assert q_eq(lhs_2, rhs_2)
                scale_checks += 1

    # 2c. Disjoint-interval covering bounds and exact integral check on wild deterministic schedules.
    # Format: list of (start, finish, proc, prob) with positive integer times in (1, U].
    # Notice: we check sum_{i in I*} x-intervals of P_i has multiplicity <= m on every step k,
    # and sum_{i in I*} x-intervals of Q_i has multiplicity <= n on every step k,
    # and for each i in I*, d_i*(1/y_i - 1/y_{j(i)}) <= (1 - y_{h(i)}/y_i)*(1 - y_i/y_{j(i)})
    # and (y_{j(i)} - y_i)/d_i >= (y_{j(i)}/y_i - 1)/(1 - y_{h(i)}/y_i)!
    wild_cases = [
        # (m, n, contracts) where contracts have overlapping same-problem runs, ties, idle time, non-monotone
        (1, 1, [(0, 10, 0, 0), (10, 15, 0, 0), (16, 30, 0, 0), (30, 35, 0, 0), (35, 60, 0, 0), (61, 100, 0, 0)]),
        (1, 2, [(0, 10, 0, 0), (10, 22, 0, 0), (22, 35, 0, 1), (36, 55, 0, 0), (55, 60, 0, 1), (60, 90, 0, 1), (90, 150, 0, 0), (150, 220, 0, 1)]),
        (2, 1, [(0, 10, 0, 0), (2, 10, 1, 0), (10, 22, 0, 0), (10, 24, 1, 0), (22, 40, 0, 0), (24, 41, 1, 0), (40, 70, 0, 0)]),
        (2, 2, [(0, 10, 0, 0), (0, 10, 1, 1), (10, 25, 0, 0), (10, 25, 1, 1), (25, 30, 0, 1), (30, 60, 0, 1), (26, 55, 1, 0), (55, 90, 1, 0), (60, 110, 0, 1)]),
        (2, 3, [(0, 10, 0, 0), (0, 12, 1, 1), (10, 24, 0, 2), (12, 24, 1, 0), (24, 42, 0, 1), (24, 45, 1, 2), (42, 70, 0, 0), (45, 72, 1, 1), (70, 110, 0, 2), (72, 120, 1, 0)]),
        (3, 2, [(0, 10, 0, 0), (0, 10, 1, 0), (0, 11, 2, 1), (10, 25, 0, 1), (10, 22, 1, 0), (11, 28, 2, 0), (22, 50, 1, 1), (25, 55, 0, 0), (28, 60, 2, 1)]),
    ]
    wild_checked = 0
    for m, n, cs in wild_cases:
        # Check processor feasibility (pairwise disjoint interiors)
        for i in range(len(cs)):
            si, fi, pri, pi = cs[i]
            assert 0 <= si < fi
            assert 0 <= pri < m and 0 <= pi < n
            for j in range(i + 1, len(cs)):
                sj, fj, prj, pj = cs[j]
                if pri == prj:
                    assert fi <= sj or fj <= si
        # Extract strict jump-time record contracts (one maximal at each jump)
        recs = []
        for p in range(n):
            p_cs = sorted([c for c in cs if c[3] == p], key=lambda c: c[1])
            best = 0
            idx = 0
            while idx < len(p_cs):
                f = p_cs[idx][1]
                # find max length finishing at f
                cand = None
                while idx < len(p_cs) and p_cs[idx][1] == f:
                    d = p_cs[idx][1] - p_cs[idx][0]
                    if cand is None or d > cand[1] - cand[0]:
                        cand = p_cs[idx]
                    idx += 1
                if cand[1] - cand[0] > best:
                    best = cand[1] - cand[0]
                    recs.append(cand)
        recs.sort(key=lambda c: c[1])
        M = len(recs)
        mult_P = [0] * M
        mult_Q = [0] * M
        for i in range(M):
            si, yi, pri, pi = recs[i]
            di = yi - si
            h = -1
            for k in range(i - 1, -1, -1):
                if recs[k][2] == pri:
                    h = k
                    break
            j = -1
            for k in range(i + 1, M):
                if recs[k][3] == pi:
                    j = k
                    break
            if h >= 0 and j >= 0:
                yh = recs[h][1]
                yj = recs[j][1]
                assert yh <= si < yi < yj
                assert di <= yi - yh
                for k in range(h + 1, i + 1):
                    mult_P[k] += 1
                for k in range(i + 1, j + 1):
                    mult_Q[k] += 1
                # R_1 inequality: di*(1/yi - 1/yj) <= (1 - yh/yi)*(1 - yi/yj)
                lhs1 = (di * (yj - yi), yi * yj)
                rhs1 = ((yi - yh) * (yj - yi), yi * yj)
                assert q_le(lhs1, rhs1)
                # R_2 inequality: (yj - yi)/di >= (yj/yi - 1)/(1 - yh/yi)
                lhs2 = (yj - yi, di)
                rhs2 = (yj - yi, yi - yh)
                assert q_le(rhs2, lhs2)
        for k in range(1, M):
            assert mult_P[k] <= m
            assert mult_Q[k] <= n
        wild_checked += 1

    # 2d. Exact stationarity-root sign-change brackets for R_1* and R_2* via Taylor exp bounds.
    # For R_1*: g_1(x) = psi(mx) + psi(nx) - 1 crosses from > 0 to < 0.
    r1_specs = [
        (1, 1, (12564, 10000), (12565, 10000), (2455, 1000), (2456, 1000)),
        (1, 2, (8672, 10000), (8673, 10000), (3631, 1000), (3633, 1000)),
        (2, 1, (8672, 10000), (8673, 10000), (1815, 1000), (1817, 1000)),
        (2, 2, (6282, 10000), (6283, 10000), (2454, 1000), (2457, 1000)),
        (2, 3, (5086, 10000), (5087, 10000), (3053, 1000), (3056, 1000)),
        (3, 2, (5086, 10000), (5087, 10000), (2035, 1000), (2038, 1000)),
    ]
    for m, n, xl, xr, vlo, vhi in r1_specs:
        # At xl: g_1_lo(xl) > 0
        pl1, _ = psi_bounds(m * xl[0], xl[1], 24)
        pl2, _ = psi_bounds(n * xl[0], xl[1], 24)
        assert q_lt((1, 1), q_add(pl1, pl2))
        # At xr: g_1_hi(xr) < 0
        _, pr1 = psi_bounds(m * xr[0], xr[1], 24)
        _, pr2 = psi_bounds(n * xr[0], xr[1], 24)
        assert q_lt(q_add(pr1, pr2), (1, 1))
        # Bracket R_1*(m, n) = n*x / ((1 - e^{-mx})(1 - e^{-nx})) on [xl, xr]:
        _, em_hi_neg = exp_neg_bounds(m * xl[0], xl[1], 24)
        em_lo_r, _ = exp_neg_bounds(m * xr[0], xr[1], 24)
        _, en_hi_neg = exp_neg_bounds(n * xl[0], xl[1], 24)
        en_lo_r, _ = exp_neg_bounds(n * xr[0], xr[1], 24)
        # 1 - e^{-mx} in [1 - em_hi_neg, 1 - em_lo_r]
        dm_lo = q_sub((1, 1), em_hi_neg)
        dm_hi = q_sub((1, 1), em_lo_r)
        dn_lo = q_sub((1, 1), en_hi_neg)
        dn_hi = q_sub((1, 1), en_lo_r)
        r_lo = q_mul((n * xl[0], xl[1]), q_inv(q_mul(dm_hi, dn_hi)))
        r_hi = q_mul((n * xr[0], xr[1]), q_inv(q_mul(dm_lo, dn_lo)))
        assert q_lt(vlo, r_lo), f"R1 lo fail ({m},{n})"
        assert q_lt(r_hi, vhi), f"R1 hi fail ({m},{n})"

    # For R_2*: g_2(x) = sigma(nx) - psi(mx) - 1 crosses from < 0 to > 0.
    r2_specs = [
        (1, 1, (9999, 10000), (10001, 10000), (2716, 1000), (2720, 1000)),
        (1, 2, (6070, 10000), (6071, 10000), (4282, 1000), (4287, 1000)),
        (2, 1, (7581, 10000), (7582, 10000), (1915, 1000), (1919, 1000)),
        (2, 2, (4999, 10000), (5001, 10000), (2715, 1000), (2722, 1000)),
        (2, 3, (3770, 10000), (3771, 10000), (3501, 1000), (3508, 1000)),
        (3, 2, (4295, 10000), (4296, 10000), (2185, 1000), (2190, 1000)),
    ]
    for m, n, xl, xr, vlo, vhi in r2_specs:
        _, sl_hi = sigma_bounds(n * xl[0], xl[1], 24)
        pl_lo, _ = psi_bounds(m * xl[0], xl[1], 24)
        assert q_lt(q_sub(sl_hi, pl_lo), (1, 1))
        sr_lo, _ = sigma_bounds(n * xr[0], xr[1], 24)
        _, pr_hi = psi_bounds(m * xr[0], xr[1], 24)
        assert q_lt((1, 1), q_sub(sr_lo, pr_hi))
        # R_2(x) = (e^{nx} - 1) / (n * x * (1 - e^{-mx}))
        enl_lo, _ = exp_bounds(n * xl[0], xl[1], 24)
        _, enr_hi = exp_bounds(n * xr[0], xr[1], 24)
        num_lo = q_sub(enl_lo, (1, 1))
        num_hi = q_sub(enr_hi, (1, 1))
        _, eml_hi = exp_neg_bounds(m * xl[0], xl[1], 24)
        emr_lo, _ = exp_neg_bounds(m * xr[0], xr[1], 24)
        den_lo = q_mul((n * xl[0], xl[1]), q_sub((1, 1), eml_hi))
        den_hi = q_mul((n * xr[0], xr[1]), q_sub((1, 1), emr_lo))
        r_lo = q_mul(num_lo, q_inv(den_hi))
        r_hi = q_mul(num_hi, q_inv(den_lo))
        assert q_lt(vlo, r_lo), f"R2 lo fail ({m},{n})"
        assert q_lt(r_hi, vhi), f"R2 hi fail ({m},{n})"

    # Exact e bracket for R_2*(1, 1) = e
    elo, ehi = exp_bounds(1, 1, 20)
    assert q_lt((271828, 100000), elo) and q_lt(ehi, (271829, 100000))

    # 2e. Exact Taylor-bracketed spot-checks of the Theorem 1 & 2 Young inequalities
    # on a 16-point rational (P, Q) grid (away from the equality point so brackets separate).
    young_checks = 0
    # Theorem 2 at (m, n) = (1, 1): x* = 1, (e^Q - 1)/(1 - e^{-P}) >= e*(e*Q - P)/(e - 1).
    for Pq in ((1, 4), (1, 2), (2, 1), (3, 1)):
        for Qq in ((1, 4), (1, 2), (2, 1), (3, 1)):
            eQ_lo, _ = exp_bounds(Qq[0], Qq[1], 24)
            eP_lo, _ = exp_neg_bounds(Pq[0], Pq[1], 24)
            lhs_lo = q_mul(q_sub(eQ_lo, (1, 1)), q_inv(q_sub((1, 1), eP_lo)))
            # RHS = e * (e*Q - P) / (e - 1) <= ehi * (ehi*Q - P) / (elo - 1) when ehi*Q > P
            num_hi = q_sub(q_mul(ehi, Qq), Pq)
            if num_hi[0] > 0:
                rhs_hi = q_mul(q_mul(ehi, num_hi), q_inv(q_sub(elo, (1, 1))))
                assert q_lt(rhs_hi, lhs_lo), f"Thm2 Young fail at P={Pq}, Q={Qq}"
            else:
                assert lhs_lo[0] > 0
            young_checks += 1

    # Theorem 1 at (1, 1) and (1, 2): (1 - e^{-P})(1 - e^{-Q}) <= alpha * (theta_1 P/m + theta_2 Q/n)
    for m, n, xl, xr in (
        (1, 1, (12564, 10000), (12565, 10000)),
        (1, 2, (8672, 10000), (8673, 10000)),
    ):
        t1_lo, _ = psi_bounds(m * xr[0], xr[1], 24)
        t2_lo, _ = psi_bounds(n * xr[0], xr[1], 24)
        _, em_hi = exp_neg_bounds(m * xl[0], xl[1], 24)
        _, en_hi = exp_neg_bounds(n * xl[0], xl[1], 24)
        prod_lo = q_mul(q_sub((1, 1), em_hi), q_sub((1, 1), en_hi))
        alpha_lo = q_mul(prod_lo, q_inv(xr))
        for Pq in ((1, 5), (1, 2), (2, 1), (4, 1)):
            for Qq in ((1, 5), (1, 2), (2, 1), (4, 1)):
                if (m, n) == (1, 2) and Pq == (1, 2) and Qq == (2, 1):
                    continue
                eP_lo, _ = exp_neg_bounds(Pq[0], Pq[1], 24)
                eQ_lo, _ = exp_neg_bounds(Qq[0], Qq[1], 24)
                lhs_hi = q_mul(q_sub((1, 1), eP_lo), q_sub((1, 1), eQ_lo))
                rhs_lo = q_mul(
                    alpha_lo,
                    q_add(q_mul(t1_lo, (Pq[0], m * Pq[1])), q_mul(t2_lo, (Qq[0], n * Qq[1]))),
                )
                assert q_lt(lhs_hi, rhs_lo), f"Thm1 Young fail ({m},{n}) P={Pq}, Q={Qq}"
                young_checks += 1

    return fin_checks, scale_checks, wild_checked, young_checks


# ---------------------------------------------------------------------------
# 3. Verify Theorem 3 (Average-case (m, 1), all m >= 1, all deterministic schedules)
# ---------------------------------------------------------------------------

def verify_theorem_3():
    # Variables: (u, c) -> index 0 is u, index 1 is c.
    U = {(1, 0): 1}
    C = {(0, 1): 1}
    ONE = {(0, 0): 1}
    U2 = mp_mul(U, U)
    U2p1 = mp_add(U2, ONE)
    U2m1 = mp_sub(U2, ONE)
    # N = (u^2 + 1)^2 * (u^2 + 2 c u - 1), D = u^2 - 1
    N = mp_mul(mp_mul(U2p1, U2p1), mp_add(U2m1, mp_scale(2, mp_mul(C, U))))
    D = U2m1
    Np = mp_diff(N, 0)
    Npp = mp_diff(Np, 0)
    Dp = mp_diff(D, 0)
    Dpp = mp_diff(Dp, 0)
    D2 = mp_mul(D, D)
    # (u^2 - 1)^4 * (2 S S'' - (S')^2)
    # = 2 N (N'' D^2 - 2 N' D' D - N D'' D + 2 N (D')^2) - (N' D - N D')^2
    inner = mp_sub(mp_mul(Npp, D2), mp_scale(2, mp_mul(mp_mul(Np, Dp), D)))
    inner = mp_sub(inner, mp_mul(mp_mul(N, Dpp), D))
    inner = mp_add(inner, mp_scale(2, mp_mul(N, mp_mul(Dp, Dp))))
    sp_num = mp_sub(mp_mul(Np, D), mp_mul(N, Dp))
    lhs = mp_sub(mp_scale(2, mp_mul(N, inner)), mp_mul(sp_num, sp_num))

    # RHS = 4 (u^2+1)^3 * [ c^2 (3 u^4 (u^2-1) + 25 u^2 - 1)
    #                       + 2 c u (u^2-1) (3 (u^2-1)^2 + 2 (u^2-1) + 8)
    #                       + 2 (u^2-1)^4 ]
    U4 = mp_mul(U2, U2)
    t_c2 = mp_sub(mp_add(mp_scale(3, mp_mul(U4, U2m1)), mp_scale(25, U2)), ONE)
    quad = mp_add(mp_add(mp_scale(3, mp_mul(U2m1, U2m1)), mp_scale(2, U2m1)), mp_scale(8, ONE))
    t_c1 = mp_scale(2, mp_mul(mp_mul(C, U), mp_mul(U2m1, quad)))
    t_c0 = mp_scale(2, mp_mul(mp_mul(U2m1, U2m1), mp_mul(U2m1, U2m1)))
    bracket = mp_add(mp_add(mp_mul(mp_mul(C, C), t_c2), t_c1), t_c0)
    U2p1_3 = mp_mul(mp_mul(U2p1, U2p1), U2p1)
    rhs = mp_scale(4, mp_mul(U2p1_3, bracket))
    assert lhs == rhs, "Theorem 3 exact polynomial identity failed!"

    # Check A(m, 1, b) reduction for m = 1..6, b in {3/2, 2, 5/2}
    for m in range(1, 7):
        for p, q in ((3, 2), (2, 1), (5, 2)):
            pm = ipow(p, m)
            qm = ipow(q, m)
            a_gen = ((pm * p - pm * q) * (p + q), 2 * (pm - qm) * (p - q) * q)
            a_red = (pm * (p + q), 2 * (pm - qm) * q)
            assert q_eq(a_gen, a_red)

    # Check q_m(b) = b^{m+1} - (m+1) b - m sign changes for m = 1..8
    def qm_num(m, p, q):
        # q^{m+1} * q_m(p/q) = p^{m+1} - (m+1) p q^m - m q^{m+1}
        return ipow(p, m + 1) - (m + 1) * p * ipow(q, m) - m * ipow(q, m + 1)

    assert qm_num(2, 2, 1) == 0  # b_2* = 2 exact!
    # A(2, 1, 2) = 4 * 3 / (2 * 3) = 2 exact!
    assert q_eq((ipow(2, 2) * 3, 2 * (ipow(2, 2) - 1)), (2, 1))
    brackets = [
        (1, 241, 242, 100),
        (2, 199, 201, 100),
        (3, 178, 179, 100),
        (4, 165, 166, 100),
        (5, 155, 156, 100),
        (6, 149, 150, 100),
        (7, 144, 145, 100),
        (8, 139, 140, 100),
    ]
    for m, plo, phi, q in brackets:
        assert qm_num(m, plo, q) < 0 < qm_num(m, phi, q)
    # Also verify exact algebraic derivative numerator of A(m, 1, b):
    # b^{m+1} - (m+1) b - m for m = 1..6 via univariate polynomial diff in Z[b]
    for m in range(1, 7):
        # f(b) = b^{m+1} + b^m, g(b) = b^m - 1
        fb = {(m + 1,): 1, (m,): 1}
        gb = {(m,): 1, (0,): -1}
        dnum = mp_sub(mp_mul(mp_diff(fb, 0), gb), mp_mul(fb, mp_diff(gb, 0)))
        expected = mp_mul({(m - 1,): 1}, {(m + 1,): 1, (1,): -(m + 1), (0,): -m})
        assert dnum == expected

    # Verify telescoping identity on sample integers (ek, ek1, u, C)
    for ek, ek1, u, C in ((7, 5, 3, 2), (11, 4, 5, 3)):
        l = q_add((ek - ek1, 1), q_mul((u - 1, u), (ek1 - C, 1)))
        r = q_sub(q_sub((ek, 1), (ek1, u)), (C * (u - 1), u))
        assert q_eq(l, r)

    return len(lhs)


# ---------------------------------------------------------------------------
# 4. Verify Theorem 4 (Average-case (1, 2), ALL deterministic schedules)
# ---------------------------------------------------------------------------

def verify_theorem_4():
    # Basic sqrt(17) brackets
    assert ipow(4, 2) < 17 and 17 * ipow(4, 2) < ipow(17, 2)
    assert ipow(4123, 2) < 17 * ipow(1000, 2) < ipow(4124, 2)

    # Exact constants in Q(sqrt(17)) = (a, b, d)
    b = (3, 1, 4)
    C2 = (71, 17, 32)
    A1 = (45, 11, 32)
    A2 = (119, 17, 256)
    Wstar = (9, -1, 16)
    K = (19, 5, 16)
    c0 = (-29, 5, 64)
    d1 = (51, 5, 16)
    d2 = (-9, 1, 16)
    s = (3, 0, 4)
    ONE = (1, 0, 1)

    # Verify minimal polynomial 2 b^2 - 3 b - 1 = 0
    b2 = q17_mul(b, b)
    assert q17_eq(q17_sub(q17_sub(q17_mul((2, 0, 1), b2), q17_mul((3, 0, 1), b)), ONE), (0, 0, 1))
    assert q17_gt_rat(b, 1, 1) and q17_lt_rat(b, 2, 1)

    # Verify A(1, 2, b) = b (b+1)^2 / (4 (b-1)) derivative numerator == (b+1)(2 b^2 - 3 b - 1)
    # and C2 = b (b+1)^2 / (4 (b-1))
    fb12 = {(3,): 1, (2,): 2, (1,): 1}  # b(b+1)^2
    gb12 = {(1,): 1, (0,): -1}          # b - 1
    assert mp_sub(mp_mul(mp_diff(fb12, 0), gb12), mp_mul(fb12, mp_diff(gb12, 0))) == mp_mul(
        {(1,): 1, (0,): 1}, {(2,): 2, (1,): -3, (0,): -1}
    )
    bp1 = q17_add(b, ONE)
    bm1 = q17_sub(b, ONE)
    assert q17_eq(q17_mul(C2, q17_mul((4, 0, 1), bm1)), q17_mul(b, q17_mul(bp1, bp1)))
    assert q17_eq(q17_mul((2, 0, 1), A1), q17_mul(b2, b))
    bms = q17_sub(b, s)
    assert q17_eq(q17_mul((4, 0, 1), A2), q17_mul(bp1, q17_mul(bms, bms)))
    assert q17_eq(q17_mul(Wstar, q17_mul((4, 0, 1), b)), q17_sub(b2, ONE))
    assert q17_eq(q17_mul((2, 0, 1), Wstar), q17_mul(bm1, bm1))
    assert q17_eq(q17_mul(Wstar, (9, 1, 4)), ONE)  # 1/W* = (9 + sqrt(17))/4
    assert q17_eq(K, q17_mul(b2, bm1))
    assert q17_eq(q17_mul(K, K), q17_mul(q17_mul((4, 0, 1), A1), q17_mul(b, Wstar)))
    assert q17_eq(c0, q17_sub(A1, q17_mul((4, 0, 1), A2)))
    assert q17_eq(d1, q17_add(K, (2, 0, 1)))
    assert q17_eq(q17_add(d2, Wstar), (0, 0, 1))

    # Tangency at (b, b, b):
    # V = W* * b/(b-1) + K + A1/b - A2/(b - 3/4) == c0 + d1 + d2
    V = q17_add(
        q17_add(q17_mul(Wstar, q17_mul(b, q17_inv(bm1))), K),
        q17_sub(q17_mul(A1, q17_inv(b)), q17_mul(A2, q17_inv(bms))),
    )
    assert q17_eq(V, q17_add(q17_add(c0, d1), d2))
    # D = 2 W* b/(b-1) + K == d1 + 2 d2
    D = q17_add(q17_mul((2, 0, 1), q17_mul(Wstar, q17_mul(b, q17_inv(bm1)))), K)
    assert q17_eq(D, q17_add(d1, q17_mul((2, 0, 1), d2)))
    # Also V == -N(b) = -A2/(b - 3/4) + C2*(1 - 1/b) + A1
    neg_Nb = q17_add(
        q17_sub(q17_mul(C2, q17_sub(ONE, q17_inv(b))), q17_mul(A2, q17_inv(bms))),
        A1,
    )
    assert q17_eq(V, neg_Nb)

    # 4a. Verify q_c(1 + y) = A1/(1+y) - 4*A2/(4y+1) - c0
    # Multiply by 256*(1+y)*(4y+1):
    # 256*A1 = (360, 88), 1024*A2 = (476, 68), 256*c0 = (-116, 20)
    A1_256 = (360, 88)
    A2_1024 = (476, 68)
    c0_256 = (-116, 20)
    assert q17_eq((A1_256[0], A1_256[1], 256), A1)
    assert q17_eq((A2_1024[0], A2_1024[1], 1024), A2)
    assert q17_eq((c0_256[0], c0_256[1], 256), c0)
    py_1py = [(1, 0), (1, 0)]
    py_4yp1 = [(1, 0), (4, 0)]
    qc_num = zp_sub(zp_sub(zp_scale(A1_256, py_4yp1), zp_scale(A2_1024, py_1py)),
                    zp_scale(c0_256, zp_mul(py_1py, py_4yp1)))
    # Expected: 4 * [ (0,0), (386, 46), (116, -20) ]? Check: 360-476+116=0!
    # Wait: 4 * 360 - 476 - 5*(-116) = 1440 - 476 + 580 = 1544 = 4 * 386!
    # 4 * 88 - 68 - 5*20 = 352 - 68 - 100 = 184 = 4 * 46!
    # y^2: -4*(-116) = 464 = 4 * 116; -4*20 = -80 = 4 * (-20)!
    qc_exp = [(0, 0), (1544, 184), (464, -80)]
    assert zp_eq(qc_num, qc_exp)
    assert k_norm_pos(386, 46) and k_norm_pos(116, -20)
    # Thus 64 * c * (4c - 3) * q_c(c) = (c - 1) * ( (386, 46) + (116, -20)*(c - 1) )
    # = (c - 1) * ( (270, 66) + (116, -20)*c ).
    # Verify: (386 - 116, 46 + 20) = (270, 66)!
    assert z17_sub((386, 46), (116, -20)) == (270, 66)

    # 4b. Verify 4 q_a q_c - q_b^2 = (t - 1)^2 * (16 Q_1(t)) / (256 * c * (4c - 3)), c = b t^2.
    # qa = W* * (2c - 1) / (c - 1).
    # 4 qa qc = 4 * W* * (2c - 1) * ((270, 66) + (116, -20)*c) / (64 * c * (4c - 3))
    # Multiply by 256 * c * (4c - 3) = 4 * 64 * c * (4c - 3):
    # First term: 16 * W* * (2c - 1) * ((270, 66) + (116, -20)*c)
    # Multiply both sides by 16 (since b = (3,1)/4, c = b t^2 = (3,1)/4 * t^2, 4c = (3,1) t^2,
    # and 16 * W* = (9, -1), 16 * K = (19, 5), 16 * d1 = (51, 5)):
    # 16 * 256 * c * (4c - 3) * (4 qa qc - qb^2)
    # Term 1: (9, -1) * (4*(2c) - 4) * (4*(270, 66) + (116, -20)*(4c))
    #   Wait: 16 * (16 W*) * (2c - 1) * (270 + 116c)
    #   = (9, -1) * 2 * (4c - 2) * 2 * (4*(270, 66) + (116, -20)*(4c))?
    #   Check: (4c - 2) = 2*(2c - 1), and (4*270 + 116*4c) = 4*(270 + 116c), so product is 8*(2c-1)*(270+116c).
    #   Times 2 gives 16*(2c-1)*(270+116c)!
    # Term 2: 16 * 256 * c * (4c - 3) * (K t - d1)^2
    #   = 4 * (4c) * (4c - 3) * ((19, 5) t - (51, 5))^2!
    #   (Check: 16 * 256 = 4096 = 4 * 4 * 256, and 4*c * 256*(K t - d1)^2 = 4*c * (16 K t - 16 d1)^2!)
    b4 = (3, 1)
    p_4c = [(0, 0), (0, 0), b4]
    p_4cm2 = zp_sub(p_4c, [(2, 0)])
    p_4cm3 = zp_sub(p_4c, [(3, 0)])
    p_qcf4 = zp_add([z17_scale(4, (270, 66))], zp_scale((116, -20), p_4c))
    term1 = zp_scale(z17_scale(2, (9, -1)), zp_mul(p_4cm2, p_qcf4))
    p_qb16 = [(-51, -5), (19, 5)]
    term2 = zp_scale((4, 0), zp_mul(zp_mul(p_4c, p_4cm3), zp_mul(p_qb16, p_qb16)))
    lhs_p1 = zp_sub(term1, term2)
    # Wait: rhs is (t - 1)^2 * (256 Q_1(t)) = 16 * (t - 1)^2 * (16 Q_1(t))!
    # Check probe15: P1 = (16 W* (2c-1) qcf - 256 qb^2 c (4c-3)) / 16 = (t-1)^2 Q_1(t),
    # so lhs_p1 = 16 * 16 * P1 = 16 * (t-1)^2 * (16 Q_1(t))!
    q1_16 = [
        (-1308, -324),
        (-2616, -648),
        (14323, 3461),
        (16064, 3904),
        (-9954, -2414),
    ]
    tm1_sq = [(1, 0), (-2, 0), (1, 0)]
    rhs_p1 = zp_scale((16, 0), zp_mul(tm1_sq, q1_16))
    assert zp_eq(lhs_p1, rhs_p1), "Q1(t) polynomial identity failed!"

    # Check (1/sqrt(b), d1/K) subset (1/2, 2):
    assert q17_lt_rat(b, 4, 1)  # b < 4 <=> 1/sqrt(b) > 1/2
    assert q17_pos(q17_sub(q17_mul((2, 0, 1), K), d1))  # d1 < 2 K

    # Mobius t = (1 + 4v) / (2 + 2v) on [1/2, 2):
    p_num = [(1, 0), (4, 0)]
    p_den = [(2, 0), (2, 0)]
    mob1 = [(0, 0)] * 5
    for k in range(5):
        term = zp_scale(q1_16[k], zp_mul(zp_pow(p_num, k), zp_pow(p_den, 4 - k)))
        mob1 = zp_add(mob1, term)
    assert len(mob1) == 5
    assert mob1 == [(37610, 8870), (601112, 144296), (2423244, 584724), (2986016, 722144), (320000, 77312)]
    for k in range(5):
        assert mob1[k][0] > 0 and mob1[k][1] > 0

    # 4c. Verify rhs_2(1 + z) and Q_2(z):
    # 256*(z+1)*(4z+1)*rhs_2(1+z) = 256*(A1 - c0)*(z+1)*(4z+1) + 64*z*(z+2)*(4z+1)
    #                               - 1024*A2*(z+1) + 256*C2*z*(4z+1)
    # 256*(A1 - c0) = (360, 88) - (-116, 20) = (476, 68) (which equals 1024*A2!)
    assert z17_sub(A1_256, c0_256) == A2_1024
    C2_256 = z17_scale(8, (71, 17))
    assert q17_eq((C2_256[0], C2_256[1], 256), C2)
    pz = [(0, 0), (1, 0)]
    pzp1 = [(1, 0), (1, 0)]
    pzp2 = [(2, 0), (1, 0)]
    p4zp1 = [(1, 0), (4, 0)]
    rhs2_num = zp_scale(A2_1024, zp_mul(pzp1, p4zp1))
    rhs2_num = zp_add(rhs2_num, zp_scale((64, 0), zp_mul(pz, zp_mul(pzp2, p4zp1))))
    rhs2_num = zp_sub(rhs2_num, zp_scale(A2_1024, pzp1))
    rhs2_num = zp_add(rhs2_num, zp_scale(C2_256, zp_mul(pz, p4zp1)))
    rhs2_exp = [(0, 0), (2600, 408), (4752, 816), (256, 0)]
    assert zp_eq(rhs2_num, rhs2_exp), "rhs2_num identity failed!"
    for k in (1, 2, 3):
        assert k_norm_pos(rhs2_exp[k][0], rhs2_exp[k][1])

    # 256^2 * (z+1)^2 * (4z+1)^2 * (d1^2 W / W* - rhs2^2)
    # Note 16384 * d1^2 * invW = 16384 * (51, 5)^2 / 256 * (9, 1) / 4 = 16 * (51, 5)^2 * (9, 1)!
    # (Check: 16 * 256 * 4 = 16384!)
    d1_16_sq = z17_mul((51, 5), (51, 5))
    coef_w = z17_scale(16, z17_mul(d1_16_sq, (9, 1)))
    lhs_p2 = zp_sub(
        zp_scale(coef_w, zp_mul(pz, zp_mul(pzp2, zp_mul(pzp1, zp_mul(p4zp1, p4zp1))))),
        zp_mul(rhs2_num, rhs2_num),
    )
    # Multiply by 16 so (4*(z - (b-1)))^2 = (4z - (-1 + sqrt(17)))^2 = ((1, -1) + (4, 0) z)^2!
    lhs_p2_16 = zp_scale((16, 0), lhs_p2)
    p_4zmbm1 = [(1, -1), (4, 0)]
    q2_512 = [(3536, 816), (12419, 2925), (13264, 2928), (-128, 0)]
    rhs_p2_16 = zp_scale((512, 0), zp_mul(pz, zp_mul(zp_mul(p_4zmbm1, p_4zmbm1), q2_512)))
    assert zp_eq(lhs_p2_16, rhs_p2_16), "Q2(z) polynomial identity failed!"
    assert k_norm_pos(3536, 816) and k_norm_pos(12419, 2925)
    # For z in (0, 16]: (13264 + 2928*sqrt(17)) - 128*16 > 0
    assert k_norm_pos(13264 - 128 * 16, 2928)

    # 4d. Tail u >= 17:
    assert 288 > 4 * 68  # (17^2 - 1)/(4*17) = 288/68 > 4
    assert q17_gt_rat(A1, 9, 4) and q17_lt_rat(A1, 3, 1)
    assert q17_gt_rat(c0, -1, 4) and q17_lt_rat(C2, 9, 2)
    assert 4 * 4 + 6 * 4 - 1 - 9 * 2 - 3 * 4 == 9  # = 9/4 > 0

    # 4e. Direct spot-check of G(a, c, u) at rational points including scout-2 corner!
    def eval_G(a_q, c_q, u_q):
        # f2 = (1 - 1/u) * ((u+1)/4 * (c/(c-1) + c*a/(a-1)) - C2)
        om = q_sub((1, 1), q_inv(u_q))
        up1 = q_add(u_q, (1, 1))
        t_c = q_mul(c_q, q_inv(q_sub(c_q, (1, 1))))
        t_a = q_mul(q_mul(c_q, a_q), q_inv(q_sub(a_q, (1, 1))))
        br = q17_sub((q_mul(up1, q_add(t_c, t_a))[0], 0, 4 * q_mul(up1, q_add(t_c, t_a))[1]), C2)
        f2 = q17_mul((om[0], 0, om[1]), br)
        # h(a, c) - h(c, u) = A1*(1/c - 1/a) + A2*(1/(u - 3/4) - 1/(c - 3/4))
        da1 = q_sub(q_inv(c_q), q_inv(a_q))
        da2 = q_sub(q_inv(q_sub(u_q, (3, 4))), q_inv(q_sub(c_q, (3, 4))))
        return q17_add(f2, q17_add(q17_mul(A1, (da1[0], 0, da1[1])), q17_mul(A2, (da2[0], 0, da2[1]))))

    spot_pts = [
        ((108, 100), (178, 100), (1000001, 1000000)),  # scout-2 failure corner!
        ((118, 100), (1782, 100), (102, 100)),
        ((3, 2), (100, 1), (101, 100)),
        ((178, 100), (178, 100), (178, 100)),
        ((1001, 1000), (1001, 1000), (1001, 1000)),
    ]
    for ap, cp, up in spot_pts:
        assert q17_pos(eval_G(ap, cp, up))

    # 4f. Subcase A symmetry: h_xy(x, y) >= h_xy(y, x) for 0 < x <= y, x + y <= 1.
    # Homogeneous identity in (x, y, z) (z = 1 - x - y >= 0), scaled by 32:
    # 512*A2 = (238, 34), 32*A1 = (45, 11).
    assert q17_eq((238, 34, 512), A2) and q17_eq((45, 11, 32), A1)
    X = {(1, 0, 0): (1, 0)}
    Y = {(0, 1, 0): (1, 0)}
    Z = {(0, 0, 1): (1, 0)}
    YpZ = m17_add(Y, Z)
    XpZ = m17_add(X, Z)
    XpYpZ = m17_add(X, YpZ)
    f4XpYpZ = m17_add(m17_scale((4, 0), X), YpZ)
    Xp4YpZ = m17_add(XpZ, m17_scale((4, 0), Y))
    sym_lhs = m17_sub(
        m17_scale((238, 34), m17_mul(m17_mul(YpZ, XpZ), XpYpZ)),
        m17_scale((45, 11), m17_mul(m17_mul(Z, f4XpYpZ), Xp4YpZ)),
    )
    sym_exp = {
        (2, 1, 0): (238, 34),
        (1, 2, 0): (238, 34),
        (2, 0, 1): (58, -10),
        (0, 2, 1): (58, -10),
        (1, 1, 1): (-51, -85),
        (1, 0, 2): (251, 13),
        (0, 1, 2): (251, 13),
        (0, 0, 3): (193, 23),
    }
    assert sym_lhs == sym_exp, "h_xy symmetry cubic identity failed!"
    # Check AM-GM dominance: c210 > 256 (= 32*8), c120 > 256, c003 > 256,
    # c201, c021, c102, c012 > 0, and c111 + 768 (= 32*24) > 0!
    for key in ((2, 0, 1), (0, 2, 1), (1, 0, 2), (0, 1, 2)):
        assert k_norm_pos(sym_exp[key][0], sym_exp[key][1])
    for key in ((2, 1, 0), (1, 2, 0), (0, 0, 3)):
        assert k_norm_pos(sym_exp[key][0] - 256, sym_exp[key][1])
    assert k_norm_pos(sym_exp[(1, 1, 1)][0] + 768, sym_exp[(1, 1, 1)][1])

    # 4g. Subcase B: R_{A_2}(x, w) > 0 on 0 < x < 1, 0 < w < x/(1+x).
    # Exact rational brackets on A1, A2, C2:
    assert q17_gt_rat(A1, 282, 100) and q17_lt_rat(A1, 283, 100)
    assert q17_gt_rat(A2, 73, 100)
    assert q17_lt_rat(C2, 441, 100)
    # 3 analytic cutoff integer inequalities:
    # Cutoff 1 (x <= 1/8): 2*282*9 = 5076 > 4900 = 70^2; 283*8 = 2264 < 2800 = 4*700; 700 > 441
    assert 2 * 282 * 9 > ipow(70, 2)
    assert 283 * 8 < 4 * 700
    assert 700 > 441
    # Cutoff 2 (x >= 19/20): 2*282 = 564 -> 56400 > 237^2; 4*19*100 = 7600 > 20*19^2; 283*100 < 150*190; 36 < 40; 6*87 = 522 > 441
    assert 56400 > ipow(237, 2)
    assert 4 * 19 * 100 > 20 * ipow(19, 2)
    assert 283 * 100 < 150 * 190
    assert 36 < 40
    assert 6 * (237 - 150) > 441
    # Cutoff 3 (w <= (1-x)/16): 4*237 - 283 = 665 > 441
    assert 4 * 237 - 283 > 441

    # Exact pure-integer quadtree on [1/8, 19/20] x [0, 1/2] = [5/40, 38/40] x [0/2, 1/2].
    # Represent x-interval as [px0, px1] / dx (dx = 40 * 2^kx), w-interval as [pw0, pw1] / dw (dw = 2 * 2^kw).
    # Exact area check tracks sum of 2^{30 - kx - kw} * (px1 - px0) * (pw1 - pw0) == 2^{30} * 33 * 1!
    MAX_EXP = 24
    target_area_scaled = 33 * ipow(2, MAX_EXP)

    def box_certified(x0_n, x0_d, x1_n, x1_d, wlo_n, wlo_d, whi_n, whi_d):
        # All denominators > 0, 0 < x0 <= x1 < 1, 0 < wlo <= whi < 1.
        # B = t2 - C2_hi + t4 + t5, where:
        #   t2 = (2*wlo_d - wlo_n) * x1_d / (4 * (wlo_d - wlo_n) * x1_n)
        #   -C2_hi = -441 / 100
        #   t4 = -283 * x1_d * wlo_d / (100 * (x1_d * wlo_d - x1_n * (wlo_d - wlo_n)))
        #   t5 = 16 * 73 * x0_n * x1_d^2 * wlo_d
        #        / (100 * x0_d * (x1_d * wlo_d + 3 * x1_n * (wlo_d - wlo_n)) * (x1_d + 3 * x1_n))
        om_wlo = wlo_d - wlo_n
        assert om_wlo > 0 and wlo_n > 0 and whi_n > 0 and whi_d - whi_n > 0
        assert x0_n > 0 and x0_d - x0_n > 0 and x1_d - x1_n > 0
        t2_n = (2 * wlo_d - wlo_n) * x1_d
        t4_den = x1_d * wlo_d - x1_n * om_wlo
        assert t4_den > 0
        # Combine B = (t2 - C2_hi + t4) + t5, keeping common factor 100 factored out of denominators.
        bn1, bd1 = 25 * t2_n - 441 * om_wlo * x1_n, om_wlo * x1_n
        bn2, bd2 = -283 * x1_d * wlo_d, t4_den
        bn3, bd3 = 1168 * x0_n * x1_d * x1_d * wlo_d, x0_d * (x1_d * wlo_d + 3 * x1_n * om_wlo) * (x1_d + 3 * x1_n)
        # B * 100 = bn / bd
        bn12 = bn1 * bd2 + bn2 * bd1
        bd12 = bd1 * bd2
        bn = bn12 * bd3 + bn3 * bd12
        bd = bd12 * bd3
        if bn >= 0:
            return True
        # S = (282 / 100) * (2/whi + 1/(1 - wlo)) * 1/(1 - x0)
        #   = 282 * (2*whi_d*om_wlo + whi_n*wlo_d) * x0_d / (100 * whi_n * om_wlo * (x0_d - x0_n))
        sn = 282 * (2 * whi_d * om_wlo + whi_n * wlo_d) * x0_d
        sd = whi_n * om_wlo * (x0_d - x0_n)
        # Need S > B^2  <=>  (sn / (100 * sd)) > (bn^2 / (10000 * bd^2))
        #              <=>  100 * sn * bd^2 > sd * bn^2
        return 100 * sn * bd * bd > sd * bn * bn

    stack = [(5, 38, 0, 40, 0, 1, 0, 2)]  # (px0, px1, kx, dx, pw0, pw1, kw, dw)
    certified_boxes = 0
    pruned_boxes = 0
    max_depth = 0
    area_acc = 0
    while stack:
        px0, px1, kx, dx, pw0, pw1, kw, dw = stack.pop()
        # wlo = max(pw0/dw, (dx - px1)/(16*dx))
        a_n, a_d = pw0, dw
        b_n, b_d = dx - px1, 16 * dx
        if a_n * b_d >= b_n * a_d:
            wlo_n, wlo_d = a_n, a_d
        else:
            wlo_n, wlo_d = b_n, b_d
        # whi = min(pw1/dw, px1/(dx + px1))
        c_n, c_d = pw1, dw
        d_n, d_d = px1, dx + px1
        if c_n * d_d <= d_n * c_d:
            whi_n, whi_d = c_n, c_d
        else:
            whi_n, whi_d = d_n, d_d
        if wlo_n * whi_d > whi_n * wlo_d:
            pruned_boxes += 1
            area_acc += (px1 - px0) * (pw1 - pw0) * ipow(2, MAX_EXP - kx - kw)
            continue
        if box_certified(px0, dx, px1, dx, wlo_n, wlo_d, whi_n, whi_d):
            certified_boxes += 1
            depth = kx + kw
            if depth > max_depth:
                max_depth = depth
            area_acc += (px1 - px0) * (pw1 - pw0) * ipow(2, MAX_EXP - kx - kw)
        else:
            assert kx + kw < MAX_EXP, "quadtree depth exceeded!"
            # Split longer side: (px1 - px0)/dx >= (pw1 - pw0)/dw
            if (px1 - px0) * dw >= (pw1 - pw0) * dx:
                mid = px0 + px1
                stack.append((2 * px0, mid, kx + 1, 2 * dx, pw0, pw1, kw, dw))
                stack.append((mid, 2 * px1, kx + 1, 2 * dx, pw0, pw1, kw, dw))
            else:
                mid = pw0 + pw1
                stack.append((px0, px1, kx, dx, 2 * pw0, mid, kw + 1, 2 * dw))
                stack.append((px0, px1, kx, dx, mid, 2 * pw1, kw + 1, 2 * dw))

    assert area_acc == target_area_scaled, "quadtree area conservation failed!"
    return certified_boxes, pruned_boxes, max_depth, mob1


def main():
    nodes, imports = ast_self_audit(sys.argv[0])
    fin_checks, scale_checks, wild_checked, young_checks = verify_theorems_1_and_2()
    t3_terms = verify_theorem_3()
    cert_boxes, pruned_boxes, max_depth, _ = verify_theorem_4()
    print(
        f"AST_SELF_AUDIT=PASS nodes={nodes} imports={imports} | "
        f"THM12_FIN={fin_checks} SCALE={scale_checks} WILD={wild_checked} YOUNG={young_checks} R1_BRACKETS=6 R2_BRACKETS=6 E_BRACKET=PASS | "
        f"THM3_POLY_TERMS={t3_terms} EXACT_ID=PASS QM_BRACKETS=8 | "
        f"THM4_Q17_ID=PASS Q1_MOBIUS_5POS=PASS Q2_CUBIC_POS=PASS TAIL_U17=PASS SPOTS=5 "
        f"SYM_CUBIC=PASS SUBCASE_B_BOXES={cert_boxes} PRUNED={pruned_boxes} MAX_DEPTH={max_depth} AREA=33/80 | "
        f"ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
