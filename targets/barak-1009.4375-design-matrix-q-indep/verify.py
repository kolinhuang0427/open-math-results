"""Exact-arithmetic verification for:
Optimal q-Independent Rank Bounds for Complex Design Matrices and Exact {0, +/-1} Tightness
Target: targets/barak-1009.4375-design-matrix-q-indep (BDWY11 §9 L1591-1594; DSW14; DEPRS25).

Pure Python stdlib, exact int / Fraction arithmetic ONLY:
zero float, zero complex, zero ast.Div (/), zero negative ast.Pow (**), zero random.
"""

import ast
import math
import pathlib
from fractions import Fraction


# ---------------------------------------------------------------------------
# Exact arithmetic helpers (no float, no ast.Div, no negative ast.Pow)
# ---------------------------------------------------------------------------

def frac_div(a, b):
    """Exact rational division a / b without using the '/' operator."""
    fa = a if isinstance(a, Fraction) else Fraction(a, 1)
    fb = b if isinstance(b, Fraction) else Fraction(b, 1)
    assert fb != 0, "division by zero"
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def exact_sqrt_rat(x, scale_bits=40):
    """Exact rational approximation to sqrt(x) for Fraction x > 0 using math.isqrt."""
    fx = x if isinstance(x, Fraction) else Fraction(x, 1)
    assert fx > 0
    s = 1 << scale_bits
    # sqrt(num / den) = sqrt(num * den * s^2) / (den * s)
    num_scaled = fx.numerator * fx.denominator * s * s
    root = math.isqrt(num_scaled)
    if root == 0:
        root = 1
    return Fraction(root, fx.denominator * s)


def ceil_frac(x):
    """Exact ceiling of a Fraction without '/'."""
    fx = x if isinstance(x, Fraction) else Fraction(x, 1)
    q, r = divmod(fx.numerator, fx.denominator)
    return q + (1 if r > 0 else 0)


def exact_rank_Q(mat):
    """Exact rank over Q via incremental exact Fraction row-echelon basis."""
    basis = {}
    for raw_row in mat:
        # Sparse dict representation: col -> Fraction (nonzero only)
        row = {j: (Fraction(v, 1) if isinstance(v, int) else v) for j, v in enumerate(raw_row) if v != 0}
        while row:
            piv = min(row)
            if piv in basis:
                factor = row[piv]
                brow = basis[piv]
                for col, bval in brow.items():
                    nv = row.get(col, Fraction(0, 1)) - factor * bval
                    if nv == 0:
                        row.pop(col, None)
                    else:
                        row[col] = nv
            else:
                pv = row[piv]
                inv_pv = Fraction(pv.denominator, pv.numerator)
                basis[piv] = {col: val * inv_pv for col, val in row.items()}
                break
    return len(basis)


def exact_rank_mod_p(mat, p=1000000007):
    """Exact rank over F_p of an integer matrix (valid lower bound on rank_Q)."""
    m = len(mat)
    if m == 0:
        return 0
    n = len(mat[0])
    A = [[x % p for x in row] for row in mat]
    r = 0
    for c in range(n):
        piv = None
        for i in range(r, m):
            if A[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        inv_pv = pow(A[r][c], p - 2, p)
        row_r = [(val * inv_pv) % p for val in A[r]]
        A[r] = row_r
        for i in range(r + 1, m):
            factor = A[i][c]
            if factor != 0:
                row_i = A[i]
                for j in range(c, n):
                    row_i[j] = (row_i[j] - factor * row_r[j]) % p
        r += 1
    return r


# ---------------------------------------------------------------------------
# Finite field GF(2^e) arithmetic & Artin-Schreier construction
# ---------------------------------------------------------------------------

# Primitive / irreducible polynomials over GF(2):
# e=1: x + 1 (0b11)
# e=2: x^2 + x + 1 (0b111)
# e=3: x^3 + x + 1 (0b1011)
# e=4: x^4 + x + 1 (0b10011)
GF2E_POLYS = {
    1: 0b11,
    2: 0b111,
    3: 0b1011,
    4: 0b10011,
}


def build_gf2e(e):
    """Build exact multiplication, inverse, and absolute trace tables for GF(2^e)."""
    poly = GF2E_POLYS[e]
    q = 1 << e
    mul = [[0] * q for _ in range(q)]
    for a in range(q):
        for b in range(q):
            res = 0
            aa, bb = a, b
            for _ in range(e):
                if bb & 1:
                    res ^= aa
                aa <<= 1
                if aa & q:
                    aa ^= poly
                bb >>= 1
            mul[a][b] = res
    inv = [0] * q
    for a in range(1, q):
        found = 0
        for b in range(1, q):
            if mul[a][b] == 1:
                inv[a] = b
                found += 1
        assert found == 1, f"inverse failed in GF(2^{e}) for {a}"
    tr = [0] * q
    for a in range(q):
        s = 0
        cur = a
        for _ in range(e):
            s ^= cur
            cur = mul[cur][cur]
        assert s in (0, 1), f"trace not in GF(2) for {a}"
        tr[a] = s
    psi = [(-1 if tr[a] else 1) for a in range(q)]
    return q, mul, inv, tr, psi


def canonical_directions(q, d):
    """Return all (q^d - 1)/(q - 1) canonical direction vectors in GF(q)^d."""
    dirs = []
    for p in range(d):
        # first nonzero coordinate at index p is 1; indices < p are 0; indices > p arbitrary
        rem = d - 1 - p
        total = q ** rem
        for idx in range(total):
            v = [0] * d
            v[p] = 1
            tmp = idx
            for pos in range(d - 1, p, -1):
                v[pos] = tmp % q
                tmp //= q
            dirs.append((p, tuple(v)))
    return dirs


def missed_value_r(v, mul):
    """Missed value r(v) for canonical direction v = (v1, v2, ..., vd)."""
    if v[0] == 1:
        return mul[v[1]][v[1]]
    if v[1] == 1:
        return 0
    return 1


def artin_schreier_set(q, mul, inv, tr, d):
    """Return S_d = S_2 x {0}^{d-2} of size q(q-1)/2."""
    S = []
    for u2 in range(1, q):
        inv_u2_sq = inv[mul[u2][u2]]
        for u1 in range(q):
            if tr[mul[u1][inv_u2_sq]] == 1:
                S.append((u1, u2) + (0,) * (d - 2))
    return S


def point_to_index(x, q):
    idx = 0
    for coord in x:
        idx = idx * q + coord
    return idx


def index_to_point(idx, q, d):
    coords = [0] * d
    tmp = idx
    for pos in range(d - 1, -1, -1):
        coords[pos] = tmp % q
        tmp //= q
    return tuple(coords)


def build_AG_matrix(d, e, t_mult=1):
    """Build explicit {0, +1, -1} matrix A_{d,e,t} on t stacked copies of AG(d, 2^e)."""
    q, mul, inv, tr, psi = build_gf2e(e)
    n = q ** d
    dirs = canonical_directions(q, d)
    base_rows = []
    for p, v in dirs:
        rv = missed_value_r(v, mul)
        # Base points x0 have x0[p] = 0, other d-1 coordinates free in F_q
        other_positions = [pos for pos in range(d) if pos != p]
        num_lines_dir = q ** (d - 1)
        for line_idx in range(num_lines_dir):
            x0 = [0] * d
            tmp = line_idx
            for pos in reversed(other_positions):
                x0[pos] = tmp % q
                tmp //= q
            row = [0] * n
            for s in range(q):
                pt = [x0[pos] ^ mul[s][v[pos]] for pos in range(d)]
                col = point_to_index(pt, q)
                row[col] = psi[mul[rv][s]]
            base_rows.append(row)
    rows = []
    for _ in range(t_mult):
        for r in base_rows:
            rows.append(list(r))
    return rows, q, mul, inv, tr, psi


def build_PG2_matrix(e):
    """Embed A_{2,e,1} into square (q^2+q+1) x (q^2+q+1) projective plane PG(2, 2^e)."""
    ag_rows, q, mul, inv, tr, psi = build_AG_matrix(2, e, 1)
    dirs = canonical_directions(q, 2)
    assert len(dirs) == q + 1
    assert len(ag_rows) == q * (q + 1)
    pg_rows = []
    for dir_idx in range(q + 1):
        for c in range(q):
            row = ag_rows[dir_idx * q + c] + [0] * (q + 1)
            row[q * q + dir_idx] = 1
            pg_rows.append(row)
    # Line at infinity
    pg_rows.append([0] * (q * q) + [1] * (q + 1))
    return pg_rows, q, mul, inv, tr, psi


def check_design_params(mat):
    """Compute exact (q_max, k_min, t_max, S_max) directly from a matrix."""
    m = len(mat)
    n = len(mat[0])
    row_supps = [{j for j in range(n) if mat[i][j] != 0} for i in range(m)]
    col_supps = [{i for i in range(m) if mat[i][j] != 0} for j in range(n)]
    q_max = max((len(R) for R in row_supps), default=0)
    k_min = min((len(C) for C in col_supps), default=0)
    t_max = 0
    s_max = 0
    for j1 in range(n):
        c1 = col_supps[j1]
        s_j = 0
        for j2 in range(n):
            if j1 == j2:
                continue
            inter = len(c1 & col_supps[j2])
            if inter > t_max:
                t_max = inter
            s_j += inter
        if s_j > s_max:
            s_max = s_j
    return q_max, k_min, t_max, s_max, row_supps, col_supps


def thm2_bounds(n, k, t, s_max):
    """Compute exact Fraction bounds from Theorem 2."""
    b_smax = frac_div(n * k * k, k * k + t * s_max)
    b_qfree = frac_div(n * k * k, k * k + (n - 1) * t * t)
    b_lin = Fraction(n, 1) - frac_div(n * (n - 1) * t * t, k * k)
    return b_smax, b_qfree, b_lin


def deprs_bound(n, q, k, t):
    """Compute exact Fraction bound n / (1 + t(q-1)/k) from DEPRS25 Thm 1.12 / Cor 2.3."""
    return frac_div(n * k, k + t * (q - 1))


# ---------------------------------------------------------------------------
# Suite 1: GF(2^e) Field Arithmetic, Trace, and Artin-Schreier Avoidance
# ---------------------------------------------------------------------------

def suite1_gf2e_and_artin_schreier():
    print("[Suite 1] Verifying GF(2^e) field axioms, trace properties, and Artin-Schreier avoidance...")
    for e in (1, 2, 3, 4):
        q, mul, inv, tr, psi = build_gf2e(e)
        # Field axioms
        for a in range(q):
            assert mul[a][0] == 0 and mul[0][a] == 0
            assert mul[a][1] == a and mul[1][a] == a
            for b in range(q):
                assert mul[a][b] == mul[b][a]
                assert tr[a ^ b] == (tr[a] ^ tr[b])
                assert psi[a ^ b] == psi[a] * psi[b]
            assert tr[mul[a][a]] == tr[a]
        # Sample full associativity and distributivity exhaustively for e <= 3, full a,b,c for e=4
        for a in range(q):
            for b in range(q):
                for c in range(q):
                    assert mul[mul[a][b]][c] == mul[a][mul[b][c]]
                    assert mul[a][b ^ c] == (mul[a][b] ^ mul[a][c])
        # Exact trace fiber counts
        ones = sum(tr)
        assert ones == q // 2 and (q - ones) == q // 2
        # Character orthogonality
        for alpha in range(q):
            s = sum(psi[mul[alpha][x]] for x in range(q))
            assert s == (q if alpha == 0 else 0)
        # Artin-Schreier avoidance for d = 2 and (for e <= 3) d = 3
        d_list = (2, 3) if e <= 3 else (2,)
        for d in d_list:
            S = artin_schreier_set(q, mul, inv, tr, d)
            assert len(S) == (q * (q - 1)) // 2
            dirs = canonical_directions(q, d)
            assert len(dirs) == (q ** d - 1) // (q - 1)
            for _, v in dirs:
                rv = missed_value_r(v, mul)
                for u in S:
                    dot = 0
                    for pos in range(d):
                        dot ^= mul[u[pos]][v[pos]]
                    assert dot != rv, f"avoidance failed for e={e}, d={d}, u={u}, v={v}"
    print("  PASS: GF(2^e) axioms, trace surjectivity, character orthogonality, and Artin-Schreier avoidance verified for e=1..4.")


# ---------------------------------------------------------------------------
# Suite 2: Exact Equality on AG(2, 2^e) for e = 1, 2, 3, 4
# ---------------------------------------------------------------------------

def suite2_exact_equality_AG2():
    print("[Suite 2] Verifying exact equality on AG(2, 2^e) (e=1,2,3 via exact Q elimination; e=4 via exact dual certificate)...")
    cases = [(1, 1), (1, 2), (2, 1), (2, 2), (3, 1), (4, 1)]
    for e, t_mult in cases:
        rows, q, mul, inv, tr, psi = build_AG_matrix(2, e, t_mult)
        n = q * q
        m = len(rows)
        assert m == t_mult * q * (q + 1)
        q_max, k_min, t_max, s_max, row_supps, col_supps = check_design_params(rows)
        assert q_max == q and all(len(R) == q for R in row_supps)
        assert k_min == t_mult * (q + 1) and all(len(C) == k_min for C in col_supps)
        assert t_max == t_mult and s_max == t_mult * (n - 1)
        # Check all entries in {-1, 0, +1}
        for row in rows:
            for val in row:
                assert val in (-1, 0, 1)

        # Verify integer kernel A * chi_u = 0 and exact orthogonality of chi_u over Z
        S = artin_schreier_set(q, mul, inv, tr, 2)
        assert len(S) == (q * (q - 1)) // 2
        kernel_vecs = []
        for u in S:
            vec = []
            for x0 in range(q):
                for x1 in range(q):
                    vec.append(psi[mul[u[0]][x0] ^ mul[u[1]][x1]])
            kernel_vecs.append(vec)
        # Exact orthogonality of kernel basis over Z
        for i in range(len(kernel_vecs)):
            vi = kernel_vecs[i]
            assert sum(a * a for a in vi) == n
            for j in range(i + 1, len(kernel_vecs)):
                vj = kernel_vecs[j]
                assert sum(a * b for a, b in zip(vi, vj)) == 0
        # Exact A * vec = 0 over Z (using row supports for speed on e=4)
        for i, R in enumerate(row_supps):
            row_i = rows[i]
            for vec in kernel_vecs:
                dot = sum(row_i[c] * vec[c] for c in R)
                assert dot == 0

        expected_rk = (q * q + q) // 2
        b_smax, b_qfree, _ = thm2_bounds(n, k_min, t_max, s_max)
        b_deprs = deprs_bound(n, q_max, k_min, t_max)
        assert b_smax == Fraction(expected_rk, 1)
        assert b_qfree == Fraction(expected_rk, 1)
        assert b_deprs == Fraction(expected_rk, 1)

        if e <= 3:
            rk_Q = exact_rank_Q(rows)
            assert rk_Q == expected_rk, f"AG(2,{q}), t={t_mult}: got {rk_Q}, expected {expected_rk}"
            # Also verify 0/1 incidence matrix has FULL rank q^2 over Q
            if t_mult == 1:
                zero_one = [[(1 if v != 0 else 0) for v in r] for r in rows]
                assert exact_rank_Q(zero_one) == n
            method = "exact Q elimination"
        else:
            # Dual exact certificate:
            # Upper bound rank_Q <= n - |S| = 136 proved by A * kernel_vecs = 0 and Gram = 256*I_120.
            # Lower bound rank_Q >= rank_{F_p} = 136 proved by exact Gaussian elimination mod p=10^9+7.
            rk_mod = exact_rank_mod_p(rows)
            assert rk_mod == expected_rk
            rk_Q = rk_mod
            # Verify 0/1 incidence matrix has full rank 256 over Q via mod p
            zero_one = [[(1 if v != 0 else 0) for v in r] for r in rows]
            assert exact_rank_mod_p(zero_one) == n
            method = "exact Z-kernel upper + F_p-minor lower certificate"
        print(f"  AG(2, {q}), t={t_mult}: {m}x{n}, rank_Q={rk_Q} == Thm2={b_qfree} == DEPRS={b_deprs} ({method})")
    print("  PASS: Exact equality attained for all AG(2, 2^e) instances (e=1..4) and 0/1 matrices confirmed full rank.")


# ---------------------------------------------------------------------------
# Suite 3: Block-Diagonal Copies & Square Projective Planes PG(2, 2^e)
# ---------------------------------------------------------------------------

def suite3_blocks_and_PG2():
    print("[Suite 3] Verifying block-diagonal copies and square projective planes PG(2, 2^e) (e=1..4)...")
    # Block-diagonal copies of AG(2, 4) for b = 2, 3
    base_rows, q, _, _, _, _ = build_AG_matrix(2, 2, 1)
    m0, n0 = len(base_rows), len(base_rows[0])
    for b in (2, 3):
        blk = []
        for idx in range(b):
            for r in base_rows:
                blk.append([0] * (idx * n0) + r + [0] * ((b - 1 - idx) * n0))
        q_max, k_min, t_max, s_max, _, _ = check_design_params(blk)
        n = b * n0
        assert q_max == 4 and k_min == 5 and t_max == 1 and s_max == 15
        rk_Q = exact_rank_Q(blk)
        b_smax, _, _ = thm2_bounds(n, k_min, t_max, s_max)
        b_deprs = deprs_bound(n, q_max, k_min, t_max)
        assert rk_Q == 10 * b
        assert b_smax == Fraction(rk_Q, 1)
        assert b_deprs == Fraction(rk_Q, 1)
        print(f"  AG(2, 4)^(+{b}): {len(blk)}x{n}, rank_Q={rk_Q} == Thm2(S_max)={b_smax} == DEPRS={b_deprs}")

    # Square projective planes PG(2, 2^e) for e = 1, 2, 3, 4
    for e in (1, 2, 3, 4):
        pg_rows, q, mul, inv, tr, psi = build_PG2_matrix(e)
        n = q * q + q + 1
        assert len(pg_rows) == n and len(pg_rows[0]) == n
        q_max, k_min, t_max, s_max, row_supps, col_supps = check_design_params(pg_rows)
        assert q_max == q + 1 and all(len(R) == q + 1 for R in row_supps)
        assert k_min == q + 1 and all(len(C) == q + 1 for C in col_supps)
        assert t_max == 1 and s_max == n - 1

        # Verify extended kernel vectors (zero on the q+1 infinity points)
        S = artin_schreier_set(q, mul, inv, tr, 2)
        for u in S:
            vec = [psi[mul[u[0]][x0] ^ mul[u[1]][x1]] for x0 in range(q) for x1 in range(q)] + [0] * (q + 1)
            for i, R in enumerate(row_supps):
                assert sum(pg_rows[i][c] * vec[c] for c in R) == 0

        lb_frac = frac_div((q + 1) * n, 2 * q + 1)
        _, b_qfree, _ = thm2_bounds(n, k_min, t_max, s_max)
        assert b_qfree == lb_frac
        lb_ceil = ceil_frac(lb_frac)
        ub = (q * q + 3 * q + 2) // 2

        if e <= 3:
            rk_Q = exact_rank_Q(pg_rows)
            zero_one = [[(1 if v != 0 else 0) for v in r] for r in pg_rows]
            assert exact_rank_Q(zero_one) == n
            assert lb_ceil <= rk_Q <= ub
            print(f"  PG(2, {q}): {n}x{n} square, exact rank_Q={rk_Q} in [{lb_ceil}, {ub}] (0/1 rank={n})")
        else:
            # Dual exact certificate: rank_Q <= ub (from exact Z-kernel of dim (q^2-q)/2)
            # and rank_Q >= rank_{F_p}
            rk_mod = exact_rank_mod_p(pg_rows)
            assert lb_ceil <= rk_mod <= ub
            # In fact rk_mod == ub confirms exact equality rank_Q == ub!
            assert rk_mod == ub
            zero_one = [[(1 if v != 0 else 0) for v in r] for r in pg_rows]
            assert exact_rank_mod_p(zero_one) == n
            print(f"  PG(2, {q}): {n}x{n} square, exact rank_Q={rk_mod} in [{lb_ceil}, {ub}] (dual Z-kernel + F_p cert; 0/1 rank={n})")
    print("  PASS: Block-diagonal exactness and square PG(2, 2^e) bounds verified.")


# ---------------------------------------------------------------------------
# Suite 4: High-Rank Regime AG(d, 2^e) (d >= 3) & Non-Asymptotic Corank Bound
# ---------------------------------------------------------------------------

def suite4_high_rank_AGd():
    print("[Suite 4] Verifying high-rank AG(d, 2^e) (d >= 3) and non-asymptotic strict corank > (1/2)(tn/k)^2...")
    for d, e in ((3, 1), (3, 2), (4, 1)):
        rows, q, mul, inv, tr, psi = build_AG_matrix(d, e, 1)
        n = q ** d
        k_exp = (q ** d - 1) // (q - 1)
        m_exp = (q ** (d - 1)) * k_exp
        assert len(rows) == m_exp and len(rows[0]) == n
        q_max, k_min, t_max, s_max, row_supps, col_supps = check_design_params(rows)
        assert q_max == q and all(len(R) == q for R in row_supps)
        assert k_min == k_exp and all(len(C) == k_exp for C in col_supps)
        assert t_max == 1 and s_max == n - 1

        # Verify integer kernel A * chi_u = 0 for all u in S_d
        S = artin_schreier_set(q, mul, inv, tr, d)
        assert len(S) == (q * (q - 1)) // 2
        for u in S:
            vec = []
            for idx in range(n):
                pt = index_to_point(idx, q, d)
                dot = 0
                for pos in range(d):
                    dot ^= mul[u[pos]][pt[pos]]
                vec.append(psi[dot])
            for i, R in enumerate(row_supps):
                assert sum(rows[i][c] * vec[c] for c in R) == 0

        rk_Q = exact_rank_Q(rows)
        corank = n - rk_Q
        tn_over_k = Fraction(t_max * n, k_min)
        half_sq = Fraction(1, 2) * tn_over_k * tn_over_k
        full_sq = tn_over_k * tn_over_k
        _, b_qfree, _ = thm2_bounds(n, k_min, t_max, s_max)
        max_corank_thm2 = Fraction(n, 1) - b_qfree
        assert half_sq < Fraction(len(S), 1) <= Fraction(corank, 1) <= max_corank_thm2 < full_sq
        print(f"  AG({d}, {q}): {m_exp}x{n}, k={k_min}, rank_Q={rk_Q}, corank={corank}, (1/2)(tn/k)^2={half_sq} < {corank} <= Thm2_corank={max_corank_thm2} < (tn/k)^2={full_sq}")

    # Verify exact algebraic identity q(q^d - 1)^2 - (q - 1)q^{2d} = q^{d+1}(q^{d-1} - 2) + q > 0
    for q_val in range(2, 65):
        for d_val in range(2, 11):
            lhs = q_val * (q_val ** d_val - 1) ** 2 - (q_val - 1) * (q_val ** (2 * d_val))
            rhs = (q_val ** (d_val + 1)) * (q_val ** (d_val - 1) - 2) + q_val
            assert lhs == rhs and lhs > 0
    print("  PASS: High-rank AG(d, 2^e) constructions and non-asymptotic identity verified.")


# ---------------------------------------------------------------------------
# Suite 5: Iterative Peeling & Exact Weighted l2^2-Scaling Stress Tests
# ---------------------------------------------------------------------------

def peel_matrix(mat):
    """Run iterative weight-1 peeling (Lemma 3.1) exactly."""
    m = len(mat)
    n = len(mat[0])
    R = [{j for j in range(n) if mat[i][j] != 0} for i in range(m)]
    I_cur = {i for i in range(m) if R[i]}
    J_cur = set(range(n))
    peeled = []
    while True:
        found = None
        for i in sorted(I_cur):
            inter = R[i] & J_cur
            if len(inter) == 1:
                j = next(iter(inter))
                found = (i, j)
                break
        if found is None:
            break
        i_s, j_s = found
        peeled.append((i_s, j_s))
        J_cur.remove(j_s)
        I_cur = {i for i in I_cur if R[i] & J_cur}
    I_rem = sorted(I_cur)
    J_rem = sorted(J_cur)
    sub = [[mat[i][j] for j in J_rem] for i in I_rem]
    return len(peeled), I_rem, J_rem, sub


def round_frac_bits(x, bits=100):
    """Exact pure-integer relative rounding of Fraction x > 0 to ~bits significant bits."""
    fx = x if isinstance(x, Fraction) else Fraction(x, 1)
    assert fx > 0
    diff = fx.numerator.bit_length() - fx.denominator.bit_length()
    shift = bits - diff
    if shift >= 0:
        q = (fx.numerator << shift) // fx.denominator
        if q == 0:
            q = 1
        return Fraction(q, 1 << shift)
    q = fx.numerator // (fx.denominator << (-shift))
    if q == 0:
        q = 1
    return Fraction(q << (-shift), 1)


def exact_sinkhorn_weighted(A_rem, max_iters=2000, tol=Fraction(1, 10 ** 12)):
    """Run exact Fraction Sinkhorn scaling on P_ij = |a_ij|^2 with target x_ij = 1/(|R_i|-1)."""
    m = len(A_rem)
    n = len(A_rem[0])
    P = [[a * a for a in row] for row in A_rem]
    R_sizes = [sum(1 for a in row if a != 0) for row in A_rem]
    assert all(sz >= 2 for sz in R_sizes)
    r_target = [Fraction(sz, sz - 1) for sz in R_sizes]
    h_target = [
        sum(Fraction(1, R_sizes[i] - 1) for i in range(m) if A_rem[i][j] != 0)
        for j in range(n)
    ]
    row_mult = [Fraction(1, 1) for _ in range(m)]
    col_mult = [Fraction(1, 1) for _ in range(n)]

    max_row_err = Fraction(1, 1)
    max_col_err = Fraction(1, 1)
    used_iters = 0
    for it in range(1, max_iters + 1):
        used_iters = it
        # Normalize rows to exact r_target
        for i in range(m):
            s = sum(P[i][j] * col_mult[j] for j in range(n) if P[i][j] != 0)
            row_mult[i] = round_frac_bits(frac_div(r_target[i], s), bits=120)
        # Normalize cols to exact h_target
        for j in range(n):
            s = sum(row_mult[i] * P[i][j] for i in range(m) if P[i][j] != 0)
            col_mult[j] = round_frac_bits(frac_div(h_target[j], s), bits=120)
        if it % 20 == 0 or it == max_iters:
            row_sums = [sum(row_mult[i] * P[i][j] * col_mult[j] for j in range(n)) for i in range(m)]
            col_sums = [sum(row_mult[i] * P[i][j] * col_mult[j] for i in range(m)) for j in range(n)]
            max_row_err = max(abs(row_sums[i] - r_target[i]) for i in range(m))
            max_col_err = max(abs(col_sums[j] - h_target[j]) for j in range(n))
            if max_row_err < tol and max_col_err < tol:
                break

    return row_mult, col_mult, r_target, h_target, max_row_err, max_col_err, used_iters


def suite5_peeling_and_weighted_scaling():
    print("[Suite 5] Stress-testing iterative peeling & exact weighted l2^2-scaling on reducible/disconnected/extreme matrices...")

    # Test matrices (exact Fraction entries):
    # (a) Reducible block-triangular with bridge row and extreme entry ratios 10^6 vs 10^-6
    M_reducible = [
        [Fraction(1000000, 1), Fraction(1, 1000000), Fraction(7, 1), Fraction(1, 13)],
        [Fraction(1, 1), Fraction(1000000, 1), Fraction(0, 1), Fraction(0, 1)],
        [Fraction(3, 1), Fraction(5, 1), Fraction(0, 1), Fraction(0, 1)],
        [Fraction(0, 1), Fraction(0, 1), Fraction(1, 1000000), Fraction(11, 1)],
        [Fraction(0, 1), Fraction(0, 1), Fraction(2, 1), Fraction(19, 1)],
    ]
    # (b) Disconnected 2-component matrix (tests ker(T) dim = 2 quotienting in Lemma 2.1!)
    M_disconnected = [
        [Fraction(100, 1), Fraction(1, 1), Fraction(2, 1), Fraction(0, 1), Fraction(0, 1)],
        [Fraction(1, 1), Fraction(3, 1), Fraction(-5, 1), Fraction(0, 1), Fraction(0, 1)],
        [Fraction(0, 1), Fraction(0, 1), Fraction(0, 1), Fraction(100, 1), Fraction(1, 1)],
        [Fraction(0, 1), Fraction(0, 1), Fraction(0, 1), Fraction(7, 1), Fraction(-11, 1)],
    ]
    # (c) Multi-round cascading weight-1 peeling (columns 0 -> 1 -> 2 peel sequentially, leaving 3,4,5)
    M_cascade = [
        [Fraction(5, 1), Fraction(0, 1), Fraction(0, 1), Fraction(0, 1), Fraction(0, 1), Fraction(0, 1)],
        [Fraction(2, 1), Fraction(3, 1), Fraction(0, 1), Fraction(0, 1), Fraction(0, 1), Fraction(0, 1)],
        [Fraction(1, 1), Fraction(4, 1), Fraction(7, 1), Fraction(0, 1), Fraction(0, 1), Fraction(0, 1)],
        [Fraction(0, 1), Fraction(9, 1), Fraction(2, 1), Fraction(1, 1), Fraction(2, 1), Fraction(3, 1)],
        [Fraction(0, 1), Fraction(0, 1), Fraction(0, 1), Fraction(4, 1), Fraction(-1, 1), Fraction(0, 1)],
        [Fraction(0, 1), Fraction(0, 1), Fraction(0, 1), Fraction(0, 1), Fraction(5, 1), Fraction(-2, 1)],
        [Fraction(0, 1), Fraction(0, 1), Fraction(0, 1), Fraction(3, 1), Fraction(0, 1), Fraction(6, 1)],
    ]
    # (d) Heterogeneous row weights (|R_i| in {2, 3, 4}) with rank drop
    M_hetero = [
        [Fraction(1, 1), Fraction(-1, 1), Fraction(0, 1), Fraction(0, 1)],
        [Fraction(0, 1), Fraction(1, 1), Fraction(-1, 1), Fraction(0, 1)],
        [Fraction(0, 1), Fraction(0, 1), Fraction(1, 1), Fraction(-1, 1)],
        [Fraction(1, 1), Fraction(2, 1), Fraction(-3, 1), Fraction(0, 1)],
        [Fraction(2, 1), Fraction(-1, 1), Fraction(3, 1), Fraction(-4, 1)],
    ]
    # (e) Edge cases: n=1, t=0 (disjoint columns), rank-1 single all-ones row
    M_n1 = [[Fraction(7, 1)], [Fraction(-3, 1)]]
    M_t0 = [
        [Fraction(2, 1), Fraction(0, 1), Fraction(0, 1)],
        [Fraction(0, 1), Fraction(5, 1), Fraction(0, 1)],
        [Fraction(0, 1), Fraction(0, 1), Fraction(9, 1)],
    ]
    M_rk1 = [[Fraction(1, 1), Fraction(2, 1), Fraction(3, 1), Fraction(4, 1), Fraction(5, 1)]]

    all_tests = [
        ("reducible-extreme", M_reducible),
        ("disconnected-2comp", M_disconnected),
        ("cascade-peeling", M_cascade),
        ("heterogeneous", M_hetero),
        ("edge-n1", M_n1),
        ("edge-t0", M_t0),
        ("edge-rank1-row", M_rk1),
    ]

    for name, mat in all_tests:
        n = len(mat[0])
        q_max, k_min, t_max, s_max, _, _ = check_design_params(mat)
        rk_full = exact_rank_Q(mat)
        n1, I_rem, J_rem, sub = peel_matrix(mat)
        rk_rem = exact_rank_Q(sub) if J_rem else 0
        # Lemma 3.1(1): exact rank additivity
        assert rk_full == n1 + rk_rem, f"{name}: peeling rank mismatch {rk_full} != {n1} + {rk_rem}"

        # Theorem 2 bounds
        b_smax, b_qfree, b_lin = thm2_bounds(n, k_min, t_max, s_max)
        assert Fraction(rk_full, 1) >= b_smax >= b_qfree >= b_lin

        if J_rem:
            n_rem = len(J_rem)
            assert n_rem >= 2 and t_max >= 1
            # Run exact Fraction Sinkhorn scaling (even on reducible / disconnected / 10^6-ratio matrices!)
            tol = Fraction(1, 10 ** 10)
            row_mult, col_mult, r_tgt, h_tgt, r_err, c_err, used_iters = exact_sinkhorn_weighted(
                sub, max_iters=2000, tol=tol
            )
            assert r_err < tol and c_err < tol, f"{name}: Sinkhorn err r={r_err}, c={c_err} after {used_iters} iters"

            # Check Theorem 1 exact bound with uniform d_j = h_min and with raw d_j = h_j
            h_min = min(h_tgt)
            thm1_unif = Fraction(n1, 1) + frac_div(Fraction(n_rem, 1), Fraction(1, 1) + frac_div(t_max, h_min))
            sum_h = sum(h_tgt)
            sum_h2 = sum(h * h for h in h_tgt)
            thm1_raw = Fraction(n1, 1) + frac_div(sum_h * sum_h, sum_h2 + t_max * sum_h)
            assert Fraction(rk_full, 1) >= thm1_unif >= b_smax
            assert Fraction(rk_full, 1) >= thm1_raw

            # Construct explicit rational scaled matrix A'' = diag(sqrt(row_mult)) * sub * diag(sqrt(col_mult)*sqrt(h_min/h_j))
            # and verify exact Gram trace^2 / Frobenius^2 bound directly over Q!
            rho = [exact_sqrt_rat(rm, scale_bits=36) for rm in row_mult]
            gam = [
                exact_sqrt_rat(col_mult[j] * frac_div(h_min, h_tgt[j]), scale_bits=36)
                for j in range(n_rem)
            ]
            A2 = [[rho[i] * sub[i][j] * gam[j] for j in range(n_rem)] for i in range(len(sub))]
            # Exact Gram matrix M = A2^T * A2
            M = [
                [sum(A2[i][j1] * A2[i][j2] for i in range(len(sub))) for j2 in range(n_rem)]
                for j1 in range(n_rem)
            ]
            tr_M = sum(M[j][j] for j in range(n_rem))
            frob2_M = sum(M[j1][j2] * M[j1][j2] for j1 in range(n_rem) for j2 in range(n_rem))
            gram_lb = Fraction(n1, 1) + frac_div(tr_M * tr_M, frob2_M)
            assert Fraction(rk_full, 1) >= gram_lb
            # Gram bound must match or beat Theorem 1 uniform bound (up to 10^-7 rational sqrt rounding)
            assert gram_lb + Fraction(1, 10 ** 7) >= thm1_unif
            print(f"  {name}: rank={rk_full}, peeled={n1}, rem={n_rem}, Sinkhorn({used_iters} iters) err<{tol}, Thm1={thm1_unif.numerator}/{thm1_unif.denominator}, Thm2={b_qfree.numerator}/{b_qfree.denominator}")
        else:
            assert rk_full == n
            print(f"  {name}: rank={rk_full} == n={n} (fully peeled, n1={n1})")

    # Verify exact equality on the 1-row rank-1 matrix
    assert exact_rank_Q(M_rk1) == 1
    assert thm2_bounds(5, 1, 1, 4)[1] == Fraction(1, 1)
    print("  PASS: All peeling, reducible/disconnected scaling, and Gram trace/Frobenius checks passed.")


# ---------------------------------------------------------------------------
# Suite 6: Algebraic Dominance & Parameter-Grid Comparison vs BDWY11/DSW14/DEPRS25
# ---------------------------------------------------------------------------

def suite6_comparisons_and_identities():
    print("[Suite 6] Verifying exact algebraic comparisons vs BDWY11/DSW14/DEPRS25 and Corollary 2.2...")
    # Corollary 2.2 projective plane inequality: (p+1)(p^2+p+1)/(2p+1) > n/2 + (1/4)sqrt(n)
    # Equivalently, [ (p+1)n/(2p+1) - n/2 ]^2 > n / 16, i.e., n^2 / (4(2p+1)^2) > n / 16,
    # i.e., 4n > (2p+1)^2 <=> 4p^2 + 4p + 4 > 4p^2 + 4p + 1 (true with margin 3!).
    for p in range(2, 201):
        n = p * p + p + 1
        lhs = frac_div((p + 1) * n, 2 * p + 1) - Fraction(n, 2)
        assert lhs > 0
        assert lhs * lhs > Fraction(n, 16)
        # Compare Theorem 2 vs DSW14 Theorem 1.5 (corrected constant 36):
        # Thm 2 gives n / (1 + (p-1)/(p+1)) > n/2; DSW14 gives n / (1 + 36*n^2/(p+1)^4) < n / 30.
        dsw_corrected = frac_div(Fraction(n, 1), Fraction(1, 1) + frac_div(36 * n * n, (p + 1) ** 4))
        thm2_val = frac_div((p + 1) * n, 2 * p + 1)
        assert thm2_val > 13 * dsw_corrected
        if p >= 20:
            assert thm2_val > 17 * dsw_corrected

    # Verify DSW14 p. 15 squaring arithmetic check:
    # c = 6nt/k => L = k/c = k^2/(6nt) => L^2 = k^4/(36 n^2 t^2) => tm / (n L^2) = 36 m n t^3 / k^4
    for n, m, k, t in ((100, 1000, 20, 1), (64, 336, 21, 1), (73, 73, 9, 1)):
        c = frac_div(6 * n * t, k)
        L = frac_div(k, c)
        ratio = frac_div(t * m, n * L * L)
        assert ratio == frac_div(36 * m * n * (t ** 3), k ** 4)
        # And compare Theorem 2 against DSW14 Corollary 1.6 (corrected 36 n^3 t^3 / k^3)
        cor16_corank = frac_div(36 * (n ** 3) * (t ** 3), k ** 3)
        thm2_corank = frac_div(n * (n - 1) * t * t, k * k)
        assert thm2_corank < cor16_corank

    # Square matrix regime k = n^{1/4}: DSW14 Thm 4.1 gives k^4/(n t^3) = 1 (vacuous),
    # while Theorem 2 / Corollary 2.2 gives n k^2 / (k^2 + (n-1)t^2) > k^2 / 2 = sqrt(n)/2.
    for r in (2, 3, 4, 5, 10, 20):
        k = r
        n = r ** 4
        t = 1
        dsw_sq = frac_div(k ** 4, n * (t ** 3))
        assert dsw_sq == Fraction(1, 1)
        thm2_sq = frac_div(n * k * k, k * k + (n - 1) * t * t)
        assert thm2_sq > Fraction(k * k, 2)
        assert thm2_sq >= Fraction(r * r, 2)
    print("  PASS: All algebraic dominance and DSW14/BDWY11/DEPRS25 comparisons verified.")


# ---------------------------------------------------------------------------
# Suite 7: Self-AST Purity Audit
# ---------------------------------------------------------------------------

def suite7_ast_purity_audit():
    print("[Suite 7] Running self-AST purity audit...")
    src_path = pathlib.Path(__file__)
    source = src_path.read_text(encoding="utf-8")
    tree = ast.parse(source, filename=str(src_path))

    for node in ast.walk(tree):
        # Zero float or complex constants
        if isinstance(node, ast.Constant):
            assert not isinstance(node.value, (float, complex)), f"Forbidden constant {node.value!r} at line {node.lineno}"
        # Zero float() or complex() calls
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id not in ("float", "complex"), f"Forbidden call {node.func.id} at line {node.lineno}"
        # Zero ast.Div (/) operators
        if isinstance(node, ast.BinOp):
            assert not isinstance(node.op, ast.Div), f"Forbidden '/' operator at line {node.lineno}"
            if isinstance(node.op, ast.Pow):
                # Exponent must not be negative constant or UnaryOp(USub)
                if isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub):
                    raise AssertionError(f"Negative exponent at line {node.lineno}")
                if isinstance(node.right, ast.Constant) and isinstance(node.right.value, int) and node.right.value < 0:
                    raise AssertionError(f"Negative exponent at line {node.lineno}")
        # Zero random imports
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name != "random", f"Forbidden import random at line {node.lineno}"
        if isinstance(node, ast.ImportFrom):
            assert node.module != "random", f"Forbidden import from random at line {node.lineno}"
    print("  PASS: Zero float, zero complex, zero ast.Div, zero negative ast.Pow, zero random.")


def main():
    suite1_gf2e_and_artin_schreier()
    suite2_exact_equality_AG2()
    suite3_blocks_and_PG2()
    suite4_high_rank_AGd()
    suite5_peeling_and_weighted_scaling()
    suite6_comparisons_and_identities()
    suite7_ast_purity_audit()
    print("\nALL 7 VERIFICATION SUITES PASSED: PASS")


if __name__ == "__main__":
    main()
