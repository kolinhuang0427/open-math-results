"""Exact pure-stdlib integer verifier for the counterexample refuting
Conjecture weneedconj of Gesmundo, Hauenstein, Ikenmeyer, and Landsberg
(arXiv:1310.1362 / Found. Comput. Math. 17:599-635, 2017, matrigidfinal.tex L1649-1656).

Counterexample: (r, n, S) = (2, 5, diag_5), where S = {(i, i) : 1 <= i <= 5}
(Proposition 3.2.1 of GHIL, matrigidfinal.tex L1983-1997).

Uses ONLY Python standard library and exact integer arithmetic (zero float,
zero complex, zero ast.Div, zero negative ast.Pow).
"""

import itertools
from collections import defaultdict


# =============================================================================
# 1. Exact integer arithmetic & polynomial helpers (0-indexed coordinates 0..N-1)
# =============================================================================

PMOD = 1000003


def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def perm_parity(seq):
    """Return 0 for even permutation, 1 for odd permutation of 0..k-1."""
    k = len(seq)
    seen = [False] * k
    par = 0
    for i in range(k):
        if not seen[i]:
            length = 0
            cur = i
            while not seen[cur]:
                seen[cur] = True
                cur = seq[cur]
                length += 1
            par ^= (length - 1) & 1
    return par


def poly_add(p1, p2, scale=1):
    out = dict(p1)
    for m, c in p2.items():
        v = out.get(m, 0) + scale * c
        if v == 0:
            out.pop(m, None)
        else:
            out[m] = v
    return out


def poly_mul(p1, p2):
    out = defaultdict(int)
    for m1, c1 in p1.items():
        for m2, c2 in p2.items():
            m = tuple(sorted(m1 + m2))
            out[m] += c1 * c2
    return {m: c for m, c in out.items() if c != 0}


def poly_scale_div_exact(p, divisor):
    """Exact integer division of every coefficient by divisor (asserts divisibility)."""
    out = {}
    for m, c in p.items():
        assert c % divisor == 0, f"Coefficient {c} not divisible by {divisor}"
        out[m] = c // divisor
    return out


def minor_poly(rows, cols):
    """Exact polynomial expansion of det(X[rows, cols]) in Z[x_{ij}]."""
    k = len(rows)
    assert len(cols) == k
    out = defaultdict(int)
    for perm in itertools.permutations(range(k)):
        sgn = -1 if perm_parity(perm) else 1
        m = tuple(sorted((rows[i], cols[perm[i]]) for i in range(k)))
        out[m] += sgn
    return {m: c for m, c in out.items() if c != 0}


def det_int(mat):
    """Exact integer determinant via fraction-free Bareiss algorithm (zero float/div)."""
    n = len(mat)
    if n == 0:
        return 1
    if n == 1:
        return mat[0][0]
    A = [list(row) for row in mat]
    sign = 1
    prev_pivot = 1
    for k in range(n - 1):
        if A[k][k] == 0:
            swap_row = -1
            for i in range(k + 1, n):
                if A[i][k] != 0:
                    swap_row = i
                    break
            if swap_row == -1:
                return 0
            A[k], A[swap_row] = A[swap_row], A[k]
            sign = -sign
        piv = A[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = A[i][j] * piv - A[i][k] * A[k][j]
                assert num % prev_pivot == 0
                A[i][j] = num // prev_pivot
            A[i][k] = 0
        prev_pivot = piv
    return sign * A[n - 1][n - 1]


def submatrix_det_int(M, rows, cols):
    return det_int([[M[r][c] for c in cols] for r in rows])


def eval_poly_int(poly, M):
    total = 0
    for mon, coeff in poly.items():
        prod = coeff
        for i, j in mon:
            prod *= M[i][j]
        total += prod
    return total


def poly_vars(poly):
    return {coord for mon in poly for coord in mon}


def poly_weights(poly, n):
    """Verify poly is a T_E x T_F weight vector and return (row_wt, col_wt)."""
    wts = set()
    for mon in poly:
        rw = [0] * n
        cw = [0] * n
        for i, j in mon:
            rw[i] += 1
            cw[j] += 1
        wts.add((tuple(rw), tuple(cw)))
    assert len(wts) == 1, f"Not weight-homogeneous: {wts}"
    return next(iter(wts))


def rank_mod_p(rows_in, p):
    """Exact rank over F_p (rows_in: list of lists of ints). Full rank mod p => full rank over Z & C."""
    if not rows_in:
        return 0
    ncols = len(rows_in[0])
    A = [[v % p for v in row] for row in rows_in]
    nrows = len(A)
    rk = 0
    for c in range(ncols):
        piv = -1
        for i in range(rk, nrows):
            if A[i][c] != 0:
                piv = i
                break
        if piv == -1:
            continue
        if piv != rk:
            A[rk], A[piv] = A[piv], A[rk]
        inv = pow(A[rk][c], p - 2, p)
        rr = [(v * inv) % p for v in A[rk]]
        A[rk] = rr
        for i in range(rk + 1, nrows):
            fac = A[i][c]
            if fac != 0:
                ri = A[i]
                for j in range(c, ncols):
                    ri[j] = (ri[j] - fac * rr[j]) % p
        rk += 1
    return rk


def lcg_stream(seed):
    """Deterministic pure-integer LCG yielding small nonzero integers in [-7, 7]."""
    state = seed
    while True:
        state = (1103515245 * state + 12345) & 0x7FFFFFFF
        val = (state % 15) - 7
        yield val


def deterministic_rank_r_matrix(n, r, gen):
    U = [[next(gen) for _ in range(r)] for _ in range(n)]
    V = [[next(gen) for _ in range(n)] for _ in range(r)]
    return [[sum(U[i][k] * V[k][j] for k in range(r)) for j in range(n)] for i in range(n)]


def exact_weight_monomials(n, S_coords, row_wt, col_wt):
    """Enumerate all monomials in S^c of exact torus weight (row_wt, col_wt)."""
    allowed = [(i, j) for i in range(n) for j in range(n) if (i, j) not in S_coords]
    by_row = [[] for _ in range(n)]
    for idx, (i, j) in enumerate(allowed):
        by_row[i].append((idx, j))
    results = []
    cur_col = list(col_wt)
    exps = [0] * len(allowed)

    def backtrack_row(r):
        if r == n:
            if all(c == 0 for c in cur_col):
                mon = []
                for idx, e in enumerate(exps):
                    for _ in range(e):
                        mon.append(allowed[idx])
                results.append(tuple(sorted(mon)))
            return
        need = row_wt[r]
        entries = by_row[r]

        def dist(pos, rem):
            if pos == len(entries):
                if rem == 0:
                    backtrack_row(r + 1)
                return
            max_cap = sum(cur_col[j] for _, j in entries[pos:])
            if rem > max_cap:
                return
            idx, j = entries[pos]
            hi = min(rem, cur_col[j])
            for e in range(hi, -1, -1):
                exps[idx] = e
                cur_col[j] -= e
                dist(pos + 1, rem - e)
                cur_col[j] += e
            exps[idx] = 0

        dist(0, need)

    backtrack_row(0)
    return results


# =============================================================================
# 2. Core Polynomials P6, Q5, R6 (in 0-indexed coordinates 0..4; 1-indexed = +1)
# =============================================================================

# Exact 6-term presentation of P6 from GHIL Proposition 3.2.1 (matrigidfinal.tex L1988-1995):
P6_SPECS = [
    (-1, (2, 3, 4), (0, 1, 2), ((0, 3), (0, 4), (1, 0))),
    (+1, (1, 2, 4), (0, 2, 3), ((0, 1), (0, 4), (3, 0))),
    (-1, (1, 2, 3), (0, 2, 4), ((0, 1), (0, 3), (4, 0))),
    (+1, (0, 2, 3), (1, 2, 4), ((0, 3), (1, 0), (4, 0))),
    (-1, (0, 1, 2), (2, 3, 4), ((0, 1), (3, 0), (4, 0))),
    (-1, (0, 2, 4), (1, 2, 3), ((0, 4), (1, 0), (3, 0))),
]


def build_P6():
    P6 = {}
    for sgn, r, c, xs in P6_SPECS:
        term = poly_mul(minor_poly(r, c), {tuple(sorted(xs)): 1})
        P6 = poly_add(P6, term, sgn)
    return P6


def build_Q5():
    """A5-alternating sum over the 24 five-cycles in S5."""
    base = (1, 2, 3, 4, 0)
    a5_orb = set()
    for tau in itertools.permutations(range(5)):
        if perm_parity(tau) == 0:
            conj = [0] * 5
            for i in range(5):
                conj[tau[i]] = tau[base[i]]
            a5_orb.add(tuple(conj))
    assert len(a5_orb) == 12
    Q5 = {}
    for pi in itertools.permutations(range(5)):
        cur = 0
        is_5cyc = True
        for _ in range(4):
            cur = pi[cur]
            if cur == 0:
                is_5cyc = False
                break
        if is_5cyc:
            mon = tuple(sorted((i, pi[i]) for i in range(5)))
            Q5[mon] = 1 if pi in a5_orb else -1
    assert len(Q5) == 24
    return Q5


def build_Q5_minor_sum_times_minus10():
    """Sum_{tau in S5} sgn(tau) M^{tau(0)tau(1)tau(2)}_{tau(0)tau(3)tau(4)} x_{tau(3),tau(1)} x_{tau(4),tau(2)}."""
    acc = {}
    for tau in itertools.permutations(range(5)):
        sgn = -1 if perm_parity(tau) else 1
        m3 = minor_poly((tau[0], tau[1], tau[2]), (tau[0], tau[3], tau[4]))
        xs = tuple(sorted([(tau[3], tau[1]), (tau[4], tau[2])]))
        acc = poly_add(acc, poly_mul(m3, {xs: 1}), sgn)
    return acc


def build_R6_minor_sum():
    """Sum_{pi in S_{1,2,3,4}} sgn(pi) M^{0,pi(1),pi(2)}_{0,pi(3),pi(4)} M^{0,pi(3)}_{0,pi(2)} x_{pi(4),pi(1)}."""
    acc = {}
    for pi in itertools.permutations((1, 2, 3, 4)):
        sgn = -1 if perm_parity([x - 1 for x in pi]) else 1
        m3 = minor_poly((0, pi[0], pi[1]), (0, pi[2], pi[3]))
        m2 = minor_poly((0, pi[2]), (0, pi[1]))
        x1 = {((pi[3], pi[0]),): 1}
        acc = poly_add(acc, poly_mul(poly_mul(m3, m2), x1), sgn)
    return acc


def build_boosted_q1():
    """Construct (P6)_1, (Q5)_1, (R6)_1 in Z[Mat_6] directly from the explicit minor presentations."""
    # (P6)_1 from GHIL's 6-term minor presentation (each factor boosted by row/col 5)
    P6_1 = {}
    for sgn, r, c, xs in P6_SPECS:
        term = minor_poly(r + (5,), c + (5,))
        for a, b in xs:
            term = poly_mul(term, minor_poly((a, 5), (b, 5)))
        P6_1 = poly_add(P6_1, term, sgn)

    # -10 * (Q5)_1 from the S5-alternating 3-factor minor presentation of -10 * Q5
    # Optimize using even stabilizer (1<->2, 3<->4): 60 terms instead of 120 -> equals -5*(Q5)_1!
    m5_Q5_1 = {}
    for tau in itertools.permutations(range(5)):
        if tau[1] > tau[2]:
            continue  # factor of 2 saved by even permutation (1 2)(3 4)
        sgn = -1 if perm_parity(tau) else 1
        m4 = minor_poly((tau[0], tau[1], tau[2], 5), (tau[0], tau[3], tau[4], 5))
        m2a = minor_poly((tau[3], 5), (tau[1], 5))
        m2b = minor_poly((tau[4], 5), (tau[2], 5))
        m5_Q5_1 = poly_add(m5_Q5_1, poly_mul(poly_mul(m4, m2a), m2b), sgn)
    Q5_1 = poly_scale_div_exact(m5_Q5_1, -5)

    # (R6)_1 from the 24-term S4-alternating (3,2,1) minor presentation of R6
    R6_1 = {}
    for pi in itertools.permutations((1, 2, 3, 4)):
        sgn = -1 if perm_parity([x - 1 for x in pi]) else 1
        m4 = minor_poly((0, pi[0], pi[1], 5), (0, pi[2], pi[3], 5))
        m3 = minor_poly((0, pi[2], 5), (0, pi[1], 5))
        m2 = minor_poly((pi[3], 5), (pi[0], 5))
        R6_1 = poly_add(R6_1, poly_mul(poly_mul(m4, m3), m2), sgn)

    return P6_1, Q5_1, R6_1


def eval_boosted_q_int(M, q):
    """Evaluate (P6)_q, (Q5)_q, (R6)_q at an exact integer (5+q)x(5+q) matrix M (ZERO division!)."""
    extra = tuple(range(5, 5 + q))

    # (P6)_q
    val_P6 = 0
    for sgn, r, c, xs in P6_SPECS:
        prod = sgn * submatrix_det_int(M, r + extra, c + extra)
        for a, b in xs:
            prod *= submatrix_det_int(M, (a,) + extra, (b,) + extra)
        val_P6 += prod

    # -5 * (Q5)_q (using even symmetry (1 2)(3 4))
    val_m5_Q5 = 0
    for tau in itertools.permutations(range(5)):
        if tau[1] > tau[2]:
            continue
        sgn = -1 if perm_parity(tau) else 1
        prod = (
            sgn
            * submatrix_det_int(M, (tau[0], tau[1], tau[2]) + extra, (tau[0], tau[3], tau[4]) + extra)
            * submatrix_det_int(M, (tau[3],) + extra, (tau[1],) + extra)
            * submatrix_det_int(M, (tau[4],) + extra, (tau[2],) + extra)
        )
        val_m5_Q5 += prod
    assert val_m5_Q5 % 5 == 0
    val_Q5 = val_m5_Q5 // (-5)

    # (R6)_q
    val_R6 = 0
    for pi in itertools.permutations((1, 2, 3, 4)):
        sgn = -1 if perm_parity([x - 1 for x in pi]) else 1
        prod = (
            sgn
            * submatrix_det_int(M, (0, pi[0], pi[1]) + extra, (0, pi[2], pi[3]) + extra)
            * submatrix_det_int(M, (0, pi[2]) + extra, (0, pi[1]) + extra)
            * submatrix_det_int(M, (pi[3],) + extra, (pi[0],) + extra)
        )
        val_R6 += prod

    return val_P6, val_Q5, val_R6


def canonical_rws(d):
    res = []

    def gen(rem, max_v, cur):
        if len(cur) == 5:
            if rem == 0:
                res.append(tuple(cur))
            return
        for v in range(min(rem, max_v), -1, -1):
            gen(rem - v, v, cur + [v])

    gen(d, d, [])
    return res


def stabilizer_cws(rw, d):
    blocks = []
    i = 0
    while i < 5:
        j = i
        while j < 5 and rw[j] == rw[i]:
            j += 1
        blocks.append((i, j))
        i = j
    block_lists = []
    for a, b in blocks:
        L = b - a

        def gen_b(pos, max_v, cur_sum, cur):
            if pos == L:
                yield tuple(cur)
                return
            for v in range(min(d - cur_sum, max_v), -1, -1):
                yield from gen_b(pos + 1, v, cur_sum + v, cur + [v])

        block_lists.append(list(gen_b(0, d, 0, [])))
    reps = []

    def combine(idx, rem, cur):
        if idx == len(block_lists):
            if rem == 0:
                reps.append(tuple(cur))
            return
        for tup in block_lists[idx]:
            s = sum(tup)
            if s <= rem:
                combine(idx + 1, rem - s, cur + list(tup))

    combine(0, d, [])
    return reps


def build_explicit_I5_basis(Q5):
    """Build explicit integer basis of all 27 minimal degree-5 generators of diag5 (5,2):
    - 20 generators of weight orbit ((2,1,1,1,0); (0,1,1,1,2)) of form eq (s1)
    - 7 generators of weight ((1,1,1,1,1); (1,1,1,1,1)): 6 of form eq (s1) + Q5.
    """
    S = {(i, i) for i in range(5)}
    # All eq (s1) polynomials M^I_J M^{K'}_{L'} - M^K_L M^{I'}_{J'} sharing one diagonal entry i0
    s1_by_wt = defaultdict(list)
    for i0 in range(5):
        rem = [x for x in range(5) if x != i0]
        # Submatrices of size 3 containing (i0, i0) and NO other diagonal entry:
        # Row set = {i0} U R2, Col set = {i0} U C2 where R2, C2 are DISJOINT 2-subsets of rem!
        pairs = []
        for R2 in itertools.combinations(rem, 2):
            C2 = tuple(x for x in rem if x not in R2)
            pairs.append((R2, C2))
        for idx1 in range(len(pairs)):
            for idx2 in range(idx1 + 1, len(pairs)):
                R2a, C2a = pairs[idx1]
                R2b, C2b = pairs[idx2]
                Ia = tuple(sorted((i0,) + R2a))
                Ja = tuple(sorted((i0,) + C2a))
                Ib = tuple(sorted((i0,) + R2b))
                Jb = tuple(sorted((i0,) + C2b))
                # Sign of (i0, i0) cofactor in M^{Ia}_{Ja}: row pos + col pos
                sgn_a = -1 if ((Ia.index(i0) + Ja.index(i0)) & 1) else 1
                sgn_b = -1 if ((Ib.index(i0) + Jb.index(i0)) & 1) else 1
                t1 = poly_mul(minor_poly(Ia, Ja), minor_poly(R2b, C2b))
                t2 = poly_mul(minor_poly(Ib, Jb), minor_poly(R2a, C2a))
                poly = poly_add(poly_add({}, t1, sgn_a), t2, -sgn_b)
                if poly:
                    assert poly_vars(poly).isdisjoint(S)
                    wt = poly_weights(poly, 5)
                    s1_by_wt[wt].append(poly)

    # Also add Q5 at weight ((1,1,1,1,1); (1,1,1,1,1))
    s1_by_wt[((1, 1, 1, 1, 1), (1, 1, 1, 1, 1))].append(Q5)
    return s1_by_wt


# =============================================================================
# 3. Main Verification Suite
# =============================================================================

def main():
    assert is_prime(PMOD), f"{PMOD} is not prime!"
    S = {(i, i) for i in range(5)}
    print(f"Prime modulus p = {PMOD} certified prime.")

    # --- CHECK 1: P6 exactness & GHIL Prop 3.2.1 match ---
    P6 = build_P6()
    assert len(P6) == 12
    assert poly_vars(P6).isdisjoint(S)
    w6 = (2, 1, 1, 1, 1)
    assert poly_weights(P6, 5) == (w6, w6)
    # Verify 2*P6 == - sum_{pi in S_{1,2,3,4}} sgn(pi) x_{0,pi0} x_{pi0,pi2} x_{pi2,0} x_{0,pi1} x_{pi1,pi3} x_{pi3,0}
    alt_2P6 = {}
    for pi in itertools.permutations((1, 2, 3, 4)):
        sgn = -1 if perm_parity([x - 1 for x in pi]) else 1
        mon = tuple(sorted([
            (0, pi[0]), (pi[0], pi[2]), (pi[2], 0),
            (0, pi[1]), (pi[1], pi[3]), (pi[3], 0),
        ]))
        alt_2P6 = poly_add(alt_2P6, {mon: 1}, -sgn)
    assert poly_add(poly_add({}, P6, 2), alt_2P6, -1) == {}
    print("[CHECK 1 PASS] P6 (12 terms, wt=(2,1,1,1,1)^2) avoids diag_5 and matches GHIL Prop 3.2.1 & S4-alt formula.")

    # --- CHECK 2: Q5 exactness & 3-factor minor identity ---
    Q5 = build_Q5()
    assert poly_vars(Q5).isdisjoint(S)
    assert poly_weights(Q5, 5) == ((1, 1, 1, 1, 1), (1, 1, 1, 1, 1))
    m10_Q5 = build_Q5_minor_sum_times_minus10()
    assert poly_add(m10_Q5, Q5, 10) == {}
    print("[CHECK 2 PASS] Q5 (24 terms, A5-alt 5-cycles) satisfies exact 3-factor minor identity -10*Q5 = Alt_S5[M^(3x3)*x*x].")

    # --- CHECK 3: R6 = 2*P6 - x_{00}*Q5 exact 24-term (3,2,1) minor identity ---
    R6_def = poly_add(poly_add({}, P6, 2), poly_mul({((0, 0),): 1}, Q5), -1)
    R6_min = build_R6_minor_sum()
    assert poly_add(R6_def, R6_min, -1) == {}
    print("[CHECK 3 PASS] R6 = 2*P6 - x_{11}*Q5 satisfies exact 24-term S4-alt (3x3)*(2x2)*(1x1) minor identity.")

    # --- CHECK 4: Certify over C that dim(I cap C[S^c])_{(w6;w6)} = 1 and (m_{S^c}*I)_{(w6;w6)} = 0 ---
    gen = lcg_stream(20261208)
    mons_w6 = exact_weight_monomials(5, S, w6, w6)
    assert len(mons_w6) == 42
    eval_rows_w6 = []
    for _ in range(45):
        M = deterministic_rank_r_matrix(5, 2, gen)
        assert eval_poly_int(P6, M) == 0
        row = []
        for mon in mons_w6:
            prod = 1
            for i, j in mon:
                prod = (prod * M[i][j]) % PMOD
            row.append(prod)
        eval_rows_w6.append(row)
    rk_w6 = rank_mod_p(eval_rows_w6, PMOD)
    assert rk_w6 == 41, f"Expected rank 41, got {rk_w6}"

    # Verify all 20 degree-5 subweights (w6 - e_i; w6 - e_j) for (i,j) not in S have full column rank mod PMOD!
    for i in range(5):
        for j in range(5):
            if i == j:
                continue
            rw = list(w6)
            rw[i] -= 1
            cw = list(w6)
            cw[j] -= 1
            mons_sub = exact_weight_monomials(5, S, tuple(rw), tuple(cw))
            rows_sub = []
            for _ in range(len(mons_sub) + 5):
                M = deterministic_rank_r_matrix(5, 2, gen)
                row = []
                for mon in mons_sub:
                    prod = 1
                    for a, b in mon:
                        prod = (prod * M[a][b]) % PMOD
                    row.append(prod)
                rows_sub.append(row)
            rk_sub = rank_mod_p(rows_sub, PMOD)
            assert rk_sub == len(mons_sub), f"Subweight ({i},{j}) not full rank: {rk_sub} < {len(mons_sub)}"
    print("[CHECK 4 PASS] Certified over C: dim(I cap C[S^c])_{(w6;w6)} = 1 (rk=41/42 mod p) and all 20 deg-5 subweights = 0.")

    # --- CHECK 5: Certify ALL degree <= 6 structure of diag_5 over C (rules out non-weight-vector generators too!) ---
    for d in (3, 4):
        for rw in canonical_rws(d):
            for cw in stabilizer_cws(rw, d):
                mons = exact_weight_monomials(5, S, rw, cw)
                if not mons:
                    continue
                rows = []
                for _ in range(len(mons) + 5):
                    M = deterministic_rank_r_matrix(5, 2, gen)
                    row = []
                    for mon in mons:
                        prod = 1
                        for a, b in mon:
                            prod = (prod * M[a][b]) % PMOD
                        row.append(prod)
                    rows.append(row)
                assert rank_mod_p(rows, PMOD) == len(mons), f"Nonzero ideal in deg {d} at {rw},{cw}"

    # Verify all 27 explicit degree-5 generators match exact rank bounds over C
    I5_explicit = build_explicit_I5_basis(Q5)
    # Also verify that eq (s1) alone spans 6 of the 7 dimensions at weight (1,1,1,1,1)^2, and Q5 is the 7th!
    w5 = (1, 1, 1, 1, 1)
    mons_w5 = exact_weight_monomials(5, S, w5, w5)
    assert len(mons_w5) == 44
    m5_idx = {m: idx for idx, m in enumerate(mons_w5)}
    s1_only_rows = []
    for poly in I5_explicit[(w5, w5)][:-1]:  # all except Q5
        rvec = [0] * len(mons_w5)
        for m, c in poly.items():
            rvec[m5_idx[m]] = c % PMOD
        s1_only_rows.append(rvec)
    rk_s1_w5 = rank_mod_p(s1_only_rows, PMOD)
    assert rk_s1_w5 == 6, f"Expected (s1)-only rank 6 at (1,1,1,1,1)^2, got {rk_s1_w5}"
    q5_vec = [0] * len(mons_w5)
    for m, c in Q5.items():
        q5_vec[m5_idx[m]] = c % PMOD
    assert rank_mod_p(s1_only_rows + [q5_vec], PMOD) == 7

    total_deg5_dim = 0
    for rw in canonical_rws(5):
        for cw in stabilizer_cws(rw, 5):
            mons = exact_weight_monomials(5, S, rw, cw)
            if not mons:
                continue
            rows = []
            for _ in range(len(mons) + 5):
                M = deterministic_rank_r_matrix(5, 2, gen)
                row = []
                for mon in mons:
                    prod = 1
                    for a, b in mon:
                        prod = (prod * M[a][b]) % PMOD
                    row.append(prod)
                rows.append(row)
            rk_eval = rank_mod_p(rows, PMOD)
            upper_dim = len(mons) - rk_eval
            # Lower bound from explicit generators in I5_explicit[(rw, cw)]
            mon_idx = {m: idx for idx, m in enumerate(mons)}
            exp_rows = []
            for poly in I5_explicit.get((rw, cw), []):
                rvec = [0] * len(mons)
                for m, c in poly.items():
                    rvec[mon_idx[m]] = c % PMOD
                exp_rows.append(rvec)
            lower_dim = rank_mod_p(exp_rows, PMOD)
            assert lower_dim == upper_dim, f"Deg 5 mismatch at {rw},{cw}: {lower_dim} != {upper_dim}"
            if upper_dim > 0:
                # Count S5 simultaneous-conjugation orbit size of (rw, cw)
                orb = set()
                for tau in itertools.permutations(range(5)):
                    trw = tuple(rw[tau[k]] for k in range(5))
                    tcw = tuple(cw[tau[k]] for k in range(5))
                    orb.add((trw, tcw))
                total_deg5_dim += upper_dim * len(orb)
    assert total_deg5_dim == 27, f"Expected 27 deg-5 generators, got {total_deg5_dim}"

    # Certify ALL canonical degree-6 weight orbits: ONLY (w6; w6) has primitive generators!
    prim_deg6_orbits = []
    for rw in canonical_rws(6):
        for cw in stabilizer_cws(rw, 6):
            mons = exact_weight_monomials(5, S, rw, cw)
            if not mons:
                continue
            rows = []
            for _ in range(len(mons) + 5):
                M = deterministic_rank_r_matrix(5, 2, gen)
                row = []
                for mon in mons:
                    prod = 1
                    for a, b in mon:
                        prod = (prod * M[a][b]) % PMOD
                    row.append(prod)
                rows.append(row)
            rk_eval = rank_mod_p(rows, PMOD)
            upper_dim = len(mons) - rk_eval
            if upper_dim == 0:
                continue
            # Build explicit spanning vectors of (m_{S^c} * I_5)_{(rw; cw)}
            mon_idx = {m: idx for idx, m in enumerate(mons)}
            mI_rows = []
            for i in range(5):
                if rw[i] == 0:
                    continue
                for j in range(5):
                    if cw[j] == 0 or i == j:
                        continue
                    rw_s = list(rw)
                    rw_s[i] -= 1
                    cw_s = list(cw)
                    cw_s[j] -= 1
                    for poly in I5_explicit.get((tuple(rw_s), tuple(cw_s)), []):
                        prod_poly = poly_mul(poly, {((i, j),): 1})
                        rvec = [0] * len(mons)
                        for m, c in prod_poly.items():
                            rvec[mon_idx[m]] = c % PMOD
                        mI_rows.append(rvec)
            rk_mI = rank_mod_p(mI_rows, PMOD)
            if (rw, cw) == (w6, w6):
                assert upper_dim == 1 and rk_mI == 0
                prim_deg6_orbits.append((rw, cw, 1))
            else:
                assert rk_mI == upper_dim, f"Unexpected deg-6 prim at {rw},{cw}: upper={upper_dim}, rk_mI={rk_mI}"
    assert prim_deg6_orbits == [(w6, w6, 1)]
    print("[CHECK 5 PASS] Certified over C: I_3=I_4=0, dim(I_5)=27, and dim(I_{prim,6})=5 (ONLY the 5 S5-conjugates of P6).")

    # --- CHECK 6: Certify f_min(P6) = 4 (NO presentation (pexpr) has f <= 3) ---
    # Concrete small integer witness (A0, b0, c0):
    # Pick A0 with A0[0,1]=A0[1,3]=A0[3,0]=A0[0,2]=A0[2,4]=A0[4,0]=1 (else 0)?
    # Better: explicit small witness where coeff(t^4) of P6(A0 - t*b0*c0^T) is clearly nonzero!
    A0 = [
        [0, 1, 0, 0, 0],
        [0, 0, 0, 0, 0],
        [0, 0, 0, 1, 0],
        [0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0],
    ]
    b0 = [1, 1, 1, 1, 1]
    c0 = [1, 1, 1, 1, 1]
    # Expand P6(A0 - t*b0*c0^T) as exact polynomial in Z[t] of degree <= 6!
    poly_t = [0] * 7
    for mon, coeff in P6.items():
        # Product of 6 linear factors (A0[i][j] - b0[i]*c0[j] * t)
        cur = [coeff]
        for i, j in mon:
            a_val = A0[i][j]
            bc_val = -b0[i] * c0[j]
            nxt = [0] * (len(cur) + 1)
            for k, v in enumerate(cur):
                nxt[k] += v * a_val
                nxt[k + 1] += v * bc_val
            cur = nxt
        for k, v in enumerate(cur):
            poly_t[k] += v
    assert poly_t == [0, 0, 0, 0, 1, 0, 0], f"Unexpected P6(A0 - t*b0*c0^T): {poly_t}"
    print("[CHECK 6 PASS] Explicit 0/1 witness (1-indexed A0=E_{1,2}+E_{3,4}, b0=c0=1): P6(A0 - t*b0*c0^T) = t^4 => f_min(P6) = 4!")

    # --- CHECK 7: Exact polynomial identity at q = 1 in Z[Mat_6] ---
    P6_1, Q5_1, R6_1 = build_boosted_q1()
    H_1 = poly_add(R6_1, poly_mul({((0, 0),): 1}, Q5_1), 1)
    assert len(P6_1) == 480 and len(Q5_1) == 444 and len(H_1) == 660
    assert poly_weights(P6_1, 6) == ((2, 1, 1, 1, 1, 4), (2, 1, 1, 1, 1, 4))
    assert poly_weights(Q5_1, 6) == ((1, 1, 1, 1, 1, 3), (1, 1, 1, 1, 1, 3))
    assert poly_weights(H_1, 6) == ((2, 1, 1, 1, 1, 3), (2, 1, 1, 1, 1, 3))
    assert poly_vars(P6_1).isdisjoint(S)
    assert poly_vars(Q5_1).isdisjoint(S)
    assert poly_vars(H_1).isdisjoint(S)
    # Exact identity: 2 * (P6)_1 == x_{5,5} * H_1 - x_{0,5} * x_{5,0} * (Q5)_1
    lhs = poly_add({}, P6_1, 2)
    rhs = poly_add(
        poly_mul({((5, 5),): 1}, H_1),
        poly_mul({((0, 5), (5, 0)): 1}, Q5_1),
        -1,
    )
    assert poly_add(lhs, rhs, -1) == {}, "q=1 exact polynomial identity FAILED!"
    # Direct rank-3 vanishing sanity check on 15 deterministic integer 6x6 rank-3 matrices
    for _ in range(15):
        M6 = deterministic_rank_r_matrix(6, 3, gen)
        assert eval_poly_int(P6_1, M6) == 0
        assert eval_poly_int(Q5_1, M6) == 0
        assert eval_poly_int(H_1, M6) == 0
    print(f"[CHECK 7 PASS] Exact Z[Mat_6] identity verified: 2*(P6)_1 == x_{{66}}*H_1 - x_{{16}}*x_{{61}}*(Q5)_1 (terms: {len(P6_1)}, {len(H_1)}, {len(Q5_1)}; all avoid diag_5).")

    # --- CHECK 8: Exact integer verification at q = 2 (7x7 matrices, including det(D) = 0!) ---
    for trial in range(10):
        M7 = [[next(gen) for _ in range(7)] for _ in range(7)]
        if trial < 3:
            # Force det(D) = 0 (rank-1 bottom-right 2x2 block!)
            M7[6][5] = 2 * M7[5][5]
            M7[6][6] = 2 * M7[5][6]
        val_P6_2, val_Q5_2, val_R6_2 = eval_boosted_q_int(M7, 2)
        val_H_2 = val_R6_2 + M7[0][0] * val_Q5_2
        # Check S-independence of H_2 by perturbing all 5 diagonal entries x_{00}..x_{44}!
        M7_pert = [list(row) for row in M7]
        for idx in range(5):
            M7_pert[idx][idx] += 3 * idx + 11
        _, val_Q5_2p, val_R6_2p = eval_boosted_q_int(M7_pert, 2)
        val_H_2p = val_R6_2p + M7_pert[0][0] * val_Q5_2p
        assert val_H_2 == val_H_2p, "H_2 depended on diag_5!"
        assert val_Q5_2 == val_Q5_2p, "(Q5)_2 depended on diag_5!"
        # Compute det(D) and (B * adj(D) * C)_{0,0} exactly in Z!
        d00, d01, d10, d11 = M7[5][5], M7[5][6], M7[6][5], M7[6][6]
        detD = d00 * d11 - d01 * d10
        adjD = [[d11, -d01], [-d10, d00]]
        BadjC_00 = sum(M7[0][5 + a] * adjD[a][b] * M7[5 + b][0] for a in range(2) for b in range(2))
        assert 2 * val_P6_2 == detD * val_H_2 - BadjC_00 * val_Q5_2, "q=2 exact identity FAILED!"
    # Check rank-4 vanishing at q=2 on 10 deterministic integer 7x7 rank-4 matrices
    for _ in range(10):
        M7_r4 = deterministic_rank_r_matrix(7, 4, gen)
        vP, vQ, vR = eval_boosted_q_int(M7_r4, 2)
        assert vP == 0 and vQ == 0 and vR == 0
    print("[CHECK 8 PASS] Exact Z verification at q=2 (7x7, incl. singular D): 2*(P6)_2 == det(D)*H_2 - (B*adj(D)*C)_{11}*(Q5)_2, S-avoiding, vanishes on rank<=4.")

    print("\nALL EXACT CHECKS: PASS")


if __name__ == "__main__":
    main()
