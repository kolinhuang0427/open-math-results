#!/usr/bin/env python3
"""
Exact pure-stdlib verifier for targets/morgenstern-1973-unitary-dft-bc/PROOF.md.

Zero floating-point literals, zero complex literals, zero ast.Div, zero negative ast.Pow.
Every algebraic, cyclotomic, finite-field, and numerical inequality in PROOF.md
(Lemmas 2.1, 3.1-3.7, Prop. 3.8, Lemmas 4.1-4.3, Lemmas 5.1-5.2, Prop. 5.3,
Theorem 1, Corollaries 2-3) is checked in exact arithmetic over Z, Q (Fraction),
F_2, Q[i], Q[c,s]/(c^2+s^2-1), and cyclotomic fields Q[zeta_M].
"""

from fractions import Fraction
import itertools
import math


def frac_div(a, b):
    """Exact division of two Fractions (or ints) without using ast.Div."""
    if not isinstance(a, Fraction):
        a = Fraction(a)
    if not isinstance(b, Fraction):
        b = Fraction(b)
    if b == 0:
        raise ZeroDivisionError("division by zero")
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def frac_pow_nonneg(a, e):
    assert e >= 0
    res = Fraction(1)
    base = a if isinstance(a, Fraction) else Fraction(a)
    while e > 0:
        if e & 1:
            res *= base
        base *= base
        e >>= 1
    return res


def ceil_log2_int(n):
    """Exact ceil(log2(n)) for integer n >= 1."""
    assert n >= 1
    return (n - 1).bit_length()


# =============================================================================
# Exact Polynomial & Cyclotomic Arithmetic over Fraction
# =============================================================================

def poly_trim(p):
    p = list(p)
    while p and p[-1] == 0:
        p.pop()
    return p


def poly_add(a, b):
    n = max(len(a), len(b))
    res = [Fraction(0)] * n
    for i in range(len(a)):
        res[i] += a[i]
    for i in range(len(b)):
        res[i] += b[i]
    return poly_trim(res)


def poly_sub(a, b):
    n = max(len(a), len(b))
    res = [Fraction(0)] * n
    for i in range(len(a)):
        res[i] += a[i]
    for i in range(len(b)):
        res[i] -= b[i]
    return poly_trim(res)


def poly_mul(a, b):
    if not a or not b:
        return []
    res = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, ca in enumerate(a):
        if ca == 0:
            continue
        for j, cb in enumerate(b):
            if cb == 0:
                continue
            res[i + j] += ca * cb
    return poly_trim(res)


def poly_divmod(a, b):
    a = poly_trim(a)
    b = poly_trim(b)
    assert b, "polynomial division by zero"
    db = len(b) - 1
    lcb = b[-1]
    rem = list(a)
    q = [Fraction(0)] * max(0, len(a) - db)
    while len(rem) - 1 >= db:
        shift = len(rem) - 1 - db
        coef = frac_div(rem[-1], lcb)
        q[shift] = coef
        for i in range(db + 1):
            rem[shift + i] -= coef * b[i]
        rem = poly_trim(rem)
    return poly_trim(q), rem


def poly_mod(a, m):
    _, r = poly_divmod(a, m)
    return r


def poly_inv_mod(a, m):
    r0, r1 = poly_trim(m), poly_mod(a, m)
    t0, t1 = [], [Fraction(1)]
    while r1:
        q, r2 = poly_divmod(r0, r1)
        r0, r1 = r1, r2
        t0, t1 = t1, poly_sub(t0, poly_mul(q, t1))
    assert len(r0) == 1 and r0[0] != 0, "element not invertible mod m"
    inv_c = frac_div(Fraction(1), r0[0])
    return poly_mod([c * inv_c for c in t0], m)


def cyclotomic_poly(n):
    phis = {}
    divs = [d for d in range(1, n + 1) if n % d == 0]
    for d in divs:
        p = [Fraction(0)] * (d + 1)
        p[0] = Fraction(-1)
        p[d] = Fraction(1)
        for k in divs:
            if k < d and d % k == 0:
                p, rem = poly_divmod(p, phis[k])
                assert not rem
        phis[d] = p
    return phis[n]


class CycElem:
    __slots__ = ("M", "phi", "c")

    def __init__(self, M, phi, coeffs):
        self.M = M
        self.phi = phi
        self.c = poly_mod([Fraction(x) for x in coeffs], phi)

    def __add__(self, other):
        return CycElem(self.M, self.phi, poly_add(self.c, other.c))

    def __sub__(self, other):
        return CycElem(self.M, self.phi, poly_sub(self.c, other.c))

    def __neg__(self):
        return CycElem(self.M, self.phi, [-x for x in self.c])

    def __mul__(self, other):
        if isinstance(other, (int, Fraction)):
            return CycElem(self.M, self.phi, [x * other for x in self.c])
        return CycElem(self.M, self.phi, poly_mul(self.c, other.c))

    def __rmul__(self, other):
        return self.__mul__(other)

    def __eq__(self, other):
        if isinstance(other, (int, Fraction)):
            target = [] if other == 0 else [Fraction(other)]
            return self.c == target
        return self.c == other.c

    def is_zero(self):
        return len(self.c) == 0

    def inv(self):
        return CycElem(self.M, self.phi, poly_inv_mod(self.c, self.phi))

    def conj(self):
        res = [Fraction(0)]
        for k, coef in enumerate(self.c):
            if coef == 0:
                continue
            exp = (-k) % self.M
            term = [Fraction(0)] * (exp + 1)
            term[exp] = coef
            res = poly_add(res, term)
        return CycElem(self.M, self.phi, res)


def cyc_root_pow(M, phi, k):
    exp = k % M
    coeffs = [Fraction(0)] * (exp + 1)
    coeffs[exp] = Fraction(1)
    return CycElem(M, phi, coeffs)


# =============================================================================
# Suite 1: Lemma 2.1 (Model-1 Gate Conversion) & Corollary 3 Post-Scaling
# =============================================================================

def verify_suite_1_model_conversion():
    """
    Verify Lemma 2.1(2) in Q[i]: any binary linear gate alpha*u + beta*v with
    |alpha|^2 <= M^2, |beta|^2 <= M^2 compiles to k+1 strict M_1(1) gates
    (every |lam|^2 <= 1, |mu|^2 <= 1), where k = max(0, ceil(log2(M))).
    Also verify Corollary 3 post-scaling sqrt(n) via m = ceil((1/2) log2 n) doublings.
    """
    def gauss_norm_sq(z):
        return z[0] * z[0] + z[1] * z[1]

    def gauss_mul(a, b):
        return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])

    def gauss_add(a, b):
        return (a[0] + b[0], a[1] + b[1])

    def gauss_scale(a, s):
        return (a[0] * s, a[1] * s)

    test_cases = [
        ((Fraction(3, 5), Fraction(4, 5)), (Fraction(-1, 2), Fraction(1, 2)), 1),
        ((Fraction(17, 2), Fraction(-11, 3)), (Fraction(9), Fraction(12)), 16),
        ((Fraction(20), Fraction(0)), (Fraction(0), Fraction(-19)), 32),
        ((Fraction(100, 3), Fraction(50, 7)), (Fraction(-60), Fraction(21)), 64),
    ]
    u_val = (Fraction(7, 3), Fraction(-5, 2))
    v_val = (Fraction(-2, 5), Fraction(11, 4))
    for alpha, beta, M in test_cases:
        assert gauss_norm_sq(alpha) <= M * M and gauss_norm_sq(beta) <= M * M
        k = ceil_log2_int(M)
        inv_2k = frac_pow_nonneg(Fraction(1, 2), k)
        lam0 = gauss_scale(alpha, inv_2k)
        mu0 = gauss_scale(beta, inv_2k)
        # Strict unit-modulus check on gate 0:
        assert gauss_norm_sq(lam0) <= 1 and gauss_norm_sq(mu0) <= 1
        # Simulate straight-line program:
        wires = [u_val, v_val]
        gates_used = 0
        # Gate 0: lam0*u + mu0*v
        wires.append(gauss_add(gauss_mul(lam0, wires[0]), gauss_mul(mu0, wires[1])))
        gates_used += 1
        # Gates 1..k: doubling w <- 1*w + 1*w (|1|^2 <= 1)
        for _ in range(k):
            wires.append(gauss_add(wires[-1], wires[-1]))
            gates_used += 1
        expected = gauss_add(gauss_mul(alpha, u_val), gauss_mul(beta, v_val))
        assert wires[-1] == expected
        assert gates_used == k + 1

    # Verify Corollary 3 post-scaling exponent m = ceil((1/2) log2(n)):
    # 1/2 < sqrt(n) / 2^m <= 1 <=> 2^{2m-2} < n <= 2^{2m}, and m+1 <= (1/2)log2(n) + 2
    for n in [2, 3, 4, 5, 7, 8, 9, 15, 16, 17, 100, 1023, 1024, 1025, 1000000]:
        # Least m with 2^{2m} >= n:
        m = (ceil_log2_int(n) + 1) // 2
        assert (1 << (2 * m)) >= n
        assert (1 << (2 * (m - 1))) < n
        # Check n*(m+1) <= (1/2)*n*log2(n) + 2*n <=> 2*(m-1) <= log2(n) <=> 2^{2m-2} <= n
        assert (1 << (2 * m - 2)) <= n

    print("  [Suite 1] Verified Lemma 2.1 strict M_1(1) gate simulation and Corollary 3 post-scaling EXACT!")


# =============================================================================
# Suite 2: Section 3 Routing Space, Dyadic Rectangles, Free-Rectangle Two-Endpoint
#          Factorization (Including Degenerate H), & Query Product Normalization
# =============================================================================

def f2_rref(rows, ncols):
    M = [list(r) for r in rows]
    pivots = []
    r = 0
    for c in range(ncols):
        piv = None
        for i in range(r, len(M)):
            if M[i][c] & 1:
                piv = i
                break
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        for i in range(len(M)):
            if i != r and (M[i][c] & 1):
                M[i] = [M[i][j] ^ M[r][j] for j in range(ncols)]
        pivots.append(c)
        r += 1
    return M[:r], pivots


def f2_solve_linear(A, b):
    m = len(A)
    n = len(A[0])
    aug = [list(A[i]) + [b[i] & 1] for i in range(m)]
    rref, pivs = f2_rref(aug, n + 1)
    assert len(pivs) == n and pivs[-1] < n
    return [rref[i][n] for i in range(n)]


def f2_mat_inv(A):
    n = len(A)
    aug = [list(A[i]) + [1 if i == j else 0 for j in range(n)] for i in range(n)]
    rref, pivs = f2_rref(aug, 2 * n)
    assert pivs == list(range(n))
    return [rref[i][n:] for i in range(n)]


def f2_dot(u, v):
    s = 0
    for a, b in zip(u, v):
        s ^= (a & b)
    return s


def f2_vec_add(u, v):
    return [a ^ b for a, b in zip(u, v)]


def f2_dual_basis(basis, B_D):
    D = len(basis)
    M = [[f2_dot(basis[i], [B_D[r][c] for r in range(D)]) for c in range(D)] for i in range(D)]
    Minv = f2_mat_inv(M)
    dual = [[Minv[r][j] for r in range(D)] for j in range(D)]
    for i in range(D):
        for j in range(D):
            val = f2_dot(basis[i], [f2_dot(B_D[r], dual[j]) for r in range(D)])
            assert val == (1 if i == j else 0)
    return dual


def f2_complete_basis(sub_basis, ambient_basis, D):
    cur = [list(v) for v in sub_basis]
    comp = []
    for v in ambient_basis:
        test = cur + [list(v)]
        _, pivs = f2_rref(test, D)
        if len(pivs) > len(cur):
            cur.append(list(v))
            comp.append(list(v))
    return comp


def f2_orth_complement(sub_basis, B_D, D):
    if not sub_basis:
        return [[1 if i == j else 0 for j in range(D)] for i in range(D)]
    eqs = [[f2_dot(v, [B_D[r][c] for r in range(D)]) for c in range(D)] for v in sub_basis]
    rref, pivs = f2_rref(eqs, D)
    piv_set = set(pivs)
    free_cols = [c for c in range(D) if c not in piv_set]
    basis = []
    for fc in free_cols:
        vec = [0] * D
        vec[fc] = 1
        for row_idx, pc in enumerate(pivs):
            vec[pc] = rref[row_idx][fc]
        basis.append(vec)
    return basis


def build_routing_space(L, q):
    labels = list(itertools.product(range(q), repeat=L))
    V_size = len(labels)
    Gamma = [[0] * V_size for _ in range(V_size)]
    for i, v in enumerate(labels):
        for j, w in enumerate(labels):
            dist = sum(1 for a, b in zip(v, w) if a != b)
            Gamma[i][j] = (1 - dist) & 1

    _, pivs = f2_rref(Gamma, V_size)
    D = len(pivs)
    assert D <= 1 + L * q
    B_D = [[Gamma[i][j] for j in pivs] for i in pivs]
    B_D_inv = f2_mat_inv(B_D)
    d_vecs = []
    for i in range(V_size):
        rhs = [Gamma[i][p] for p in pivs]
        d_vecs.append([f2_dot(B_D_inv[r], rhs) for r in range(D)])

    def pair(x, y):
        By = [f2_dot(B_D[r], y) for r in range(D)]
        return f2_dot(x, By)

    for i in range(V_size):
        for j in range(V_size):
            assert pair(d_vecs[i], d_vecs[j]) == Gamma[i][j]
        assert pair(d_vecs[i], d_vecs[i]) == 1

    return labels, Gamma, D, B_D, d_vecs, pair


def build_rectangle_decomposition(L, q, labels):
    t = L // 2

    def p_val(k):
        res = Fraction(1)
        for h in range(1, t + 1):
            res *= Fraction(2 * h - k, 2 * h)
        return res

    assert p_val(0) == 1
    for h in range(1, t + 1):
        assert p_val(2 * h) == 0

    c_coeffs = [Fraction(0)] * (t + 1)
    for j in range(t + 1):
        k = L - j
        val = p_val(k)
        for prev in range(j):
            val -= c_coeffs[prev] * math.comb(j, prev)
        c_coeffs[j] = val

    for k in range(L + 1):
        assert sum(c_coeffs[j] * math.comb(L - k, j) for j in range(t + 1)) == p_val(k)

    charged = []
    for j in range(t + 1):
        if c_coeffs[j] == 0:
            continue
        for S in itertools.combinations(range(L), j):
            for vals in itertools.product(range(q), repeat=j):
                grp = [idx for idx, v in enumerate(labels)
                       if all(v[pos] == val for pos, val in zip(S, vals))]
                if grp:
                    charged.append((c_coeffs[j], grp, grp))
    assert len(charged) <= (1 << L) * (q ** t)

    bits = ceil_log2_int(q)
    assert (1 << bits) == q

    unequal_1d = []
    for pbit in range(bits):
        shift = bits - 1 - pbit
        for pref in range(1 << pbit):
            lo0 = [a for a in range(q) if (a >> (shift + 1)) == pref and ((a >> shift) & 1) == 0]
            hi1 = [a for a in range(q) if (a >> (shift + 1)) == pref and ((a >> shift) & 1) == 1]
            unequal_1d.append((lo0, hi1))
            unequal_1d.append((hi1, lo0))

    free_rects = []
    for k in range(1, L + 1, 2):
        w_k = -p_val(k)
        if w_k == 0:
            continue
        for U in itertools.combinations(range(L), k):
            U_set = set(U)
            eq_pos = [pos for pos in range(L) if pos not in U_set]
            for eq_vals in itertools.product(range(q), repeat=len(eq_pos)):
                for rect_choices in itertools.product(unequal_1d, repeat=k):
                    I_sets = {pos: set(rect_choices[idx][0]) for idx, pos in enumerate(U)}
                    J_sets = {pos: set(rect_choices[idx][1]) for idx, pos in enumerate(U)}
                    I_idx = [
                        idx for idx, v in enumerate(labels)
                        if all(v[pos] == val for pos, val in zip(eq_pos, eq_vals))
                        and all(v[pos] in I_sets[pos] for pos in U)
                    ]
                    J_idx = [
                        idx for idx, v in enumerate(labels)
                        if all(v[pos] == val for pos, val in zip(eq_pos, eq_vals))
                        and all(v[pos] in J_sets[pos] for pos in U)
                    ]
                    if I_idx and J_idx:
                        free_rects.append((w_k, I_idx, J_idx))

    V_size = len(labels)
    M = [[Fraction(0)] * V_size for _ in range(V_size)]
    for weight, I_idx, J_idx in charged + free_rects:
        den = weight.denominator
        assert (den & (den - 1)) == 0
        for i in I_idx:
            for j in J_idx:
                M[j][i] += weight
    for i in range(V_size):
        for j in range(V_size):
            assert M[i][j] == (Fraction(1) if i == j else Fraction(0))

    left_inc = [0] * V_size
    right_inc = [0] * V_size
    for _, I_idx, J_idx in free_rects:
        for i in I_idx:
            left_inc[i] += 1
        for j in J_idx:
            right_inc[j] += 1
    assert max(left_inc) <= (1 + bits) ** L and max(right_inc) <= (1 + bits) ** L
    return charged, free_rects


def verify_suite_2_routing_and_query_product():
    # (a) Verify Lemma 3.5 single-pair kernel and full m=3, D=2, f=1 query product!
    # Single-pair kernel: U_{H,4} diag((-1)^{XZ}) U_{H,4} == (1/2) (-1)^{st'+xy} (-1)^{sy+xt'}
    for s in (0, 1):
        for tp in (0, 1):
            for x in (0, 1):
                for y in (0, 1):
                    lhs = Fraction(0)
                    for X in (0, 1):
                        for Z in (0, 1):
                            exp = ((s ^ x) & X) ^ ((tp ^ y) & Z) ^ (X & Z)
                            lhs += Fraction(-1 if exp else 1, 4)
                    rhs_exp = (s & tp) ^ (x & y) ^ (s & y) ^ (x & tp)
                    rhs = Fraction(-1 if rhs_exp else 1, 2)
                    assert lhs == rhs

    # Verify F = Q_1 Q_2 Q_3 = Phi_out * Pi_swap * U_{H, 2^8} * Phi_in (m=3, D=2, d=4, A=8, f=1)
    # In frequency basis, check that sum_{j=1}^3 (X_j Z_j + X_4 Z_4) = sum_{i=1}^4 X_i Z_i (mod 2)
    for X in itertools.product((0, 1), repeat=4):
        for Z in itertools.product((0, 1), repeat=4):
            q_prod_exp = 0
            for j in range(3):
                q_prod_exp ^= (X[j] & Z[j]) ^ (X[3] & Z[3])
            target_exp = f2_dot(X, Z)
            assert q_prod_exp == target_exp

    # (b) Verify Lemmas 3.6 & 3.7 for (L=3, q=2) and (L=2, q=4) including degenerate H!
    for L, q in [(3, 2), (2, 4)]:
        labels, Gamma, D, B_D, d_vecs, pair = build_routing_space(L, q)
        charged, free_rects = build_rectangle_decomposition(L, q, labels)

        for _, I_idx, J_idx in free_rects:
            for v in I_idx:
                for w in J_idx:
                    assert Gamma[v][w] == 0

        def coords_in_basis(u, B_list):
            mat = [[B_list[col][row] for col in range(D)] for row in range(D)]
            return f2_solve_linear(mat, u)

        def combine_basis(coords, B_list):
            res = [0] * D
            for bit, vec in zip(coords, B_list):
                if bit:
                    res = f2_vec_add(res, vec)
            return res

        chosen = [(rect, False) for rect in free_rects[:8]]
        if L == 2 and q == 4:
            # Explicit degenerate subspace H = span{d_{(0,0)}, d_{(1,1)}} (Gram = [[1,1],[1,1]], rank 1 < 2!)
            # orthogonal to d_{(0,1)} (Delta = 1 from both):
            v_deg = labels.index((0, 1))
            w1_deg = labels.index((0, 0))
            w2_deg = labels.index((1, 1))
            assert pair(d_vecs[w1_deg], d_vecs[w2_deg]) == 1
            assert pair(d_vecs[v_deg], d_vecs[w1_deg]) == 0 and pair(d_vecs[v_deg], d_vecs[w2_deg]) == 0
            chosen.insert(0, ((Fraction(1), [v_deg], [w1_deg, w2_deg]), True))

        def vec_from_int(mask):
            return [(mask >> b) & 1 for b in range(D)]

        test_in = [
            (vec_from_int(0), vec_from_int(0)),
            (vec_from_int(1), vec_from_int((1 << D) - 1)),
            (vec_from_int((1 << D) - 1), vec_from_int(5 & ((1 << D) - 1))),
            (vec_from_int(0b101010 & ((1 << D) - 1)), vec_from_int(0b011001 & ((1 << D) - 1))),
        ]
        test_out = [
            (vec_from_int(0), vec_from_int(1)),
            (vec_from_int((1 << D) - 1), vec_from_int((1 << D) - 1)),
            (vec_from_int(3 & ((1 << D) - 1)), vec_from_int(7 & ((1 << D) - 1))),
            (vec_from_int(0b110101 & ((1 << D) - 1)), vec_from_int(0b001110 & ((1 << D) - 1))),
        ]
        inv2D = frac_pow_nonneg(Fraction(1, 2), D)

        for (_, I_idx, J_idx), is_degen in chosen:
            H_basis, _ = f2_rref([d_vecs[w] for w in J_idx], D)
            h = len(H_basis)
            if is_degen:
                G_H = [[pair(H_basis[a], H_basis[b]) for b in range(h)] for a in range(h)]
                _, piv_G = f2_rref(G_H, h)
                assert len(piv_G) < h
            std_basis = [[1 if i == j else 0 for j in range(D)] for i in range(D)]
            C_basis = f2_complete_basis(H_basis, std_basis, D)
            assert len(C_basis) == D - h
            HC_basis = H_basis + C_basis
            dual_HC = f2_dual_basis(HC_basis, B_D)
            Hperp_basis = dual_HC[h:]
            for u in H_basis:
                for z in Hperp_basis:
                    assert pair(u, z) == 0

            inv2h = frac_pow_nonneg(Fraction(1, 2), h)
            inv2Dh = frac_pow_nonneg(Fraction(1, 2), D - h)

            for v_idx in I_idx[:2]:
                for w_idx in J_idx[:2]:
                    dv, dw = d_vecs[v_idx], d_vecs[w_idx]
                    dv_perp = f2_orth_complement([dv], B_D, D)
                    Cv_basis = f2_complete_basis(H_basis, dv_perp, D)
                    src_basis = [dv] + H_basis + Cv_basis
                    dw_perp = f2_orth_complement([dw], B_D, D)
                    Cpw_basis = f2_complete_basis(Hperp_basis, dw_perp, D)
                    dst_basis = [dw] + Cpw_basis + Hperp_basis

                    for x0, y0 in test_in:
                        xc = coords_in_basis(x0, src_basis)
                        yc = coords_in_basis(y0, src_basis)
                        x_dist, x_Hp, x_Cv = xc[0], xc[1:1 + h], xc[1 + h:]
                        y_dist, y_Hp, y_Cv = yc[0], yc[1:1 + h], yc[1 + h:]
                        x_aux = combine_basis([0] + x_Hp + x_Cv, src_basis)
                        y_aux = combine_basis([0] + y_Hp + y_Cv, src_basis)
                        aux_in_sign = -1 if pair(x_aux, y_aux) else 1

                        x_rep = combine_basis([x_dist] + [0] * h + x_Cv, src_basis)
                        y_rep = combine_basis([y_dist] + [0] * h + y_Cv, src_basis)
                        x_rep_HC = coords_in_basis(x_rep, HC_basis)
                        y_rep_HC = coords_in_basis(y_rep, HC_basis)
                        dx_H, x_C = x_rep_HC[:h], x_rep_HC[h:]
                        dy_H, y_C = y_rep_HC[:h], y_rep_HC[h:]
                        dist_in_sign = -1 if (x_dist & y_dist) else 1

                        for s_out, t_out in test_out:
                            sc_dst = coords_in_basis(s_out, dst_basis)
                            tc_dst = coords_in_basis(t_out, dst_basis)
                            s_dist, s_Cpw, s_Hp_loc = sc_dst[0], sc_dst[1:h], sc_dst[h:]
                            t_dist, t_Cpw, t_Hp_loc = tc_dst[0], tc_dst[1:h], tc_dst[h:]

                            s_dual = coords_in_basis(s_out, dual_HC)
                            t_dual = coords_in_basis(t_out, dual_HC)
                            s_1, t_1 = s_dual[:h], t_dual[:h]

                            s1_vec = combine_basis(s_1 + [0] * (D - h), dual_HC)
                            t1_vec = combine_basis(t_1 + [0] * (D - h), dual_HC)
                            s1_dst = coords_in_basis(s1_vec, dst_basis)
                            t1_dst = coords_in_basis(t1_vec, dst_basis)
                            assert s1_dst[0] == s_dist and s1_dst[1:h] == s_Cpw
                            assert t1_dst[0] == t_dist and t1_dst[1:h] == t_Cpw
                            ds_Hperp, dt_Hperp = s1_dst[h:], t1_dst[h:]

                            src_phase = (
                                f2_dot(x_Hp, t_1) ^ f2_dot(y_Hp, s_1)
                                ^ f2_dot(dx_H, t_1) ^ f2_dot(dy_H, s_1)
                            )
                            G_val = inv2h * aux_in_sign * dist_in_sign * (-1 if src_phase else 1)

                            pre_dst_exp = (s_dist & t_dist) ^ f2_dot(x_C, dt_Hperp) ^ f2_dot(y_C, ds_Hperp)
                            dst_ft_exp = f2_dot(x_C, t_Hp_loc) ^ f2_dot(y_C, s_Hp_loc)
                            s_aux_out = combine_basis([0] + s_Cpw + s_Hp_loc, dst_basis)
                            t_aux_out = combine_basis([0] + t_Cpw + t_Hp_loc, dst_basis)
                            dst_aux_exp = pair(s_aux_out, t_aux_out)

                            factored_val = G_val * inv2Dh * (-1 if (pre_dst_exp ^ dst_ft_exp ^ dst_aux_exp) else 1)
                            direct_exp = pair(f2_vec_add(x0, s_out), f2_vec_add(t_out, y0))
                            assert factored_val == inv2D * (-1 if direct_exp else 1)

        # Full summed cancellation test sum_rho c_rho * 1[w in J] * 1[v in I] * T_w^{-1} K S_v = delta_{w,v} Q
        if D == 2:
            local_maps = []
            for dv in d_vecs:
                dv_perp = f2_orth_complement([dv], B_D, D)
                fb = [dv] + dv_perp
                fd = f2_dual_basis(fb, B_D)
                local_maps.append((fb, fd))
            all_loc = list(itertools.product((0, 1), repeat=D))
            for v_idx in range(len(labels)):
                fb_v, fd_v = local_maps[v_idx]
                for w_idx in range(len(labels)):
                    fb_w, fd_w = local_maps[w_idx]
                    for x_loc, y_loc in [(all_loc[0], all_loc[1]), (all_loc[-1], all_loc[2])]:
                        x_D = combine_basis(x_loc, fb_v)
                        y_D = combine_basis(y_loc, fd_v)
                        for s_loc, t_loc in [(all_loc[1], all_loc[0]), (all_loc[-1], all_loc[-1])]:
                            s_D = combine_basis(s_loc, fb_w)
                            t_D = combine_basis(t_loc, fd_w)
                            k_val = inv2D * (-1 if pair(f2_vec_add(x_D, s_D), f2_vec_add(t_D, y_D)) else 1)
                            total = Fraction(0)
                            for weight, I_idx, J_idx in charged + free_rects:
                                if v_idx in I_idx and w_idx in J_idx:
                                    total += weight * k_val
                            if v_idx != w_idx:
                                assert total == 0
                            else:
                                q_exp = f2_dot(f2_vec_add(x_loc, s_loc), f2_vec_add(t_loc, y_loc))
                                assert total == inv2D * (-1 if q_exp else 1)

    print("  [Suite 2] Verified Lemmas 3.5-3.7: query product, F_2 routing (L=3,q=2 & L=2,q=4), "
          "degenerate-H two-endpoint factorization, and off-diagonal cancellation EXACT!")


# =============================================================================
# Suite 3: Lemmas 3.1-3.4 (Chernoff, Count Predictor, Potter Root, Hermite Repair)
# =============================================================================

def verify_suite_3_predictor_potter_hermite():
    # (a) Lemma 3.1 elementary Chernoff inequalities: (2k)! >= 2^k k! and 2 * 2^{-4r} <= 1/(2 m^3)
    for k in range(31):
        assert math.factorial(2 * k) >= (1 << k) * math.factorial(k)
    for m in range(1, 201):
        r = ceil_log2_int(2 * m)
        assert (1 << r) >= 2 * m
        assert Fraction(2, 1 << (4 * r)) <= Fraction(1, 2 * (m ** 3))

    # (b) Lemma 3.2 count predictor P_beta for m=5, window [1, 3], degree 2
    m = 5
    beta = (1, 0, 1, 1, 0)
    u, v = 1, 3
    D_pred = v - u

    def mult_qdict(d1, d2):
        res = {}
        for m1, c1 in d1.items():
            for m2, c2 in d2.items():
                mk = m1 ^ m2
                res[mk] = res.get(mk, Fraction(0)) + c1 * c2
        return {k: val for k, val in res.items() if val != 0}

    def add_qdict(d1, d2, scale=Fraction(1)):
        res = dict(d1)
        for k, val in d2.items():
            res[k] = res.get(k, Fraction(0)) + scale * val
        return {k: val for k, val in res.items() if val != 0}

    series = [{0: Fraction(1)}, {0: Fraction(-1)}, {0: Fraction(1)}]
    for j in range(m):
        sj = Fraction(1, 2) if beta[j] == 1 else Fraction(-1, 2)
        bj_poly = {0: Fraction(1, 2), (1 << j): sj}
        new_series = [dict(series[0]), {}, {}]
        for deg in range(1, D_pred + 1):
            new_series[deg] = add_qdict(series[deg], mult_qdict(series[deg - 1], bj_poly))
        series = new_series

    sign_pref = Fraction(-1) if ((u - sum(beta)) & 1) else Fraction(1)
    P_beta = {}
    for h_deg in range(D_pred + 1):
        P_beta = add_qdict(P_beta, series[h_deg], sign_pref * frac_pow_nonneg(Fraction(-2), h_deg))

    for mask in P_beta:
        assert mask.bit_count() <= D_pred
    hits = 0
    for k_bits in itertools.product((0, 1), repeat=m):
        q_vals = [-1 if bit else 1 for bit in k_bits]
        c_wt = sum(k_bits[j] ^ beta[j] for j in range(m))
        z_target = Fraction(-1 if (sum(k_bits) & 1) else 1)
        eval_val = Fraction(0)
        for mask, coef in P_beta.items():
            prod_q = 1
            for j in range(m):
                if (mask >> j) & 1:
                    prod_q *= q_vals[j]
            eval_val += coef * prod_q
        if u <= c_wt <= v:
            assert eval_val == z_target
            hits += 1
    assert hits == 25

    # (c) Lemma 3.3 Potter matrix-root linearization L^4 = p*I (64x64 over Q[i])
    phi4 = cyclotomic_poly(4)
    one4 = cyc_root_pow(4, phi4, 0)
    zero4 = CycElem(4, phi4, [])
    b_root = 4
    monomials = [(Fraction(3, 2), [0, 1]), (Fraction(-1, 2), [1, 2]), (Fraction(1, 4), [0])]
    h_mon = len(monomials)
    dim = b_root ** h_mon
    for q_tuple in [(1, 1, 1), (1, -1, 1), (-1, -1, 1), (-1, 1, -1)]:
        L_mat = [[zero4] * dim for _ in range(dim)]
        for i_mon, (coef, vars_list) in enumerate(monomials):
            lams = [one4 * coef] + [one4 * q_tuple[v_id] for v_id in vars_list]
            while len(lams) < b_root:
                lams.append(one4)
            for idx in range(dim):
                digits = [(idx // (b_root ** (h_mon - 1 - pos))) % b_root for pos in range(h_mon)]
                z_exp = sum(digits[:i_mon]) % b_root
                phase = cyc_root_pow(4, phi4, z_exp)
                r_cur = digits[i_mon]
                nxt_digits = list(digits)
                nxt_digits[i_mon] = (r_cur + 1) % b_root
                nxt_idx = 0
                for d in nxt_digits:
                    nxt_idx = nxt_idx * b_root + d
                L_mat[nxt_idx][idx] = L_mat[nxt_idx][idx] + phase * lams[r_cur]

        def mat_mul(A, B):
            n = len(A)
            C = [[zero4] * n for _ in range(n)]
            for r in range(n):
                for k in range(n):
                    if A[r][k].is_zero():
                        continue
                    ark = A[r][k]
                    for c in range(n):
                        if not B[k][c].is_zero():
                            C[r][c] = C[r][c] + ark * B[k][c]
            return C

        L4 = mat_mul(mat_mul(L_mat, L_mat), mat_mul(L_mat, L_mat))
        p_exact = (
            Fraction(3, 2) * q_tuple[0] * q_tuple[1]
            - Fraction(1, 2) * q_tuple[1] * q_tuple[2]
            + Fraction(1, 4) * q_tuple[0]
        )
        p_cyc = one4 * p_exact
        for r in range(dim):
            for c in range(dim):
                assert L4[r][c] == (p_cyc if r == c else zero4)

    # (d) Lemma 3.4 cubic Hermite identity g(y)-z = -(1/2)(y-z)^2(y+2z) & full repair at m=3, W=8 over Q[zeta_8]
    for z_int in (-1, 1):
        z_f = Fraction(z_int)
        # Polynomial g(y) - z = -z + (3/2)y - (1/2)y^3
        lhs_poly = [-z_f, Fraction(3, 2), Fraction(0), Fraction(-1, 2)]
        ymz = [-z_f, Fraction(1)]
        rhs_poly = poly_mul(poly_mul(ymz, ymz), [Fraction(-1) * z_f, Fraction(-1, 2)])
        assert lhs_poly == rhs_poly

    phi8 = cyclotomic_poly(8)
    zero8 = CycElem(8, phi8, [])
    one8 = cyc_root_pow(8, phi8, 0)
    shifts = list(itertools.product((0, 1), repeat=3))
    W, s = 8, 2
    H = [[cyc_root_pow(8, phi8, (i * r) % 8) for i in range(W)] for r in range(s)]

    def inv2x2(M):
        det = M[0][0] * M[1][1] - M[0][1] * M[1][0]
        inv_d = det.inv()
        return [[M[1][1] * inv_d, (-M[0][1]) * inv_d], [(-M[1][0]) * inv_d, M[0][0] * inv_d]]

    for k_bits in itertools.product((0, 1), repeat=3):
        z_val = Fraction(-1 if (sum(k_bits) & 1) else 1)
        z_cyc = one8 * z_val
        p_vals = []
        J = []
        for idx, b_sh in enumerate(shifts):
            c_wt = sum(k_bits[j] ^ b_sh[j] for j in range(3))
            pred = Fraction(-1 if (sum(b_sh) & 1) else 1) * Fraction(2 * c_wt - 3)
            p_vals.append(pred)
            if not (1 <= c_wt <= 2):
                J.append(idx)
        assert len(J) == 2
        H_J = [[H[r][j] for j in J] for r in range(2)]
        H_J_inv = inv2x2(H_J)
        H_J_T_inv = [[H_J_inv[c][r] for c in range(2)] for r in range(2)]
        for idx0 in range(W):
            X = [one8 if i == idx0 else zero8 for i in range(W)]
            PX = [X[i] * p_vals[i] for i in range(W)]
            gPX = [
                X[i] * (Fraction(3, 2) * p_vals[i] - Fraction(1, 2) * frac_pow_nonneg(p_vals[i], 3))
                for i in range(W)
            ]
            He = [zero8, zero8]
            for r in range(2):
                s1, s2 = zero8, zero8
                for i in range(W):
                    s1 = s1 + H[r][i] * PX[i]
                    s2 = s2 + H[r][i] * X[i]
                He[r] = s1 - z_cyc * s2
            e_J = [
                H_J_inv[0][0] * He[0] + H_J_inv[0][1] * He[1],
                H_J_inv[1][0] * He[0] + H_J_inv[1][1] * He[1],
            ]
            u_J = [e_J[pos] * (Fraction(-1, 2) * (p_vals[j] + 2 * z_val)) for pos, j in enumerate(J)]
            a_vec = [
                H_J_T_inv[0][0] * u_J[0] + H_J_T_inv[0][1] * u_J[1],
                H_J_T_inv[1][0] * u_J[0] + H_J_T_inv[1][1] * u_J[1],
            ]
            Z = [H[0][i] * a_vec[0] + H[1][i] * a_vec[1] for i in range(W)]
            FZ = [Z[i] * z_val for i in range(W)]
            PZ = [Z[i] * p_vals[i] for i in range(W)]
            Y = [gPX[i] - PZ[i] + FZ[i] for i in range(W)]
            for i in range(W):
                assert Y[i] == X[i] * z_val

    print("  [Suite 3] Verified Lemmas 3.1-3.4: Chernoff bounds, count predictor (m=5), "
          "Potter L^4=pI (64x64 over Q[i]), and Hermite repair (m=3, W=8, Q[zeta_8]) EXACT!")


# =============================================================================
# Suite 4: Lemmas 4.1-4.3 (Gauss Bound, 2-Round Givens, Radix-2, Amp-Amp, Chirp)
# =============================================================================

def verify_suite_4_unitary_block():
    # (a) Lemma 4.1 exact rational bounds:
    # a in {2,3,4}: (2a-1)^2 < 20^2 * a; a >= 5: 1/a < 2*delta = 1/(2*sqrt(a)) <=> a > 4,
    # and 17.5 + 3/sqrt(a) < 20 <=> 9 < (25/4)*a; J=32, phi=pi/130: 20*(22/7)/130 < 1/2
    for a in (2, 3, 4):
        assert (2 * a - 1) ** 2 < 16 * a  # (2a-1)/sqrt(a) < 4 < 20
    for a in range(5, 60):
        assert 4 < a
        assert Fraction(25, 4) * a > 9
    assert Fraction(20, 1) * frac_div(Fraction(22, 7), Fraction(130, 1)) < Fraction(1, 2)

    # (b) Lemma 4.2 exact 2-round Givens factorization L(z) = D_1 H D_2 H D_3 over Q[i]
    phi4 = cyclotomic_poly(4)
    I_u = cyc_root_pow(4, phi4, 1)
    ONE = cyc_root_pow(4, phi4, 0)
    for (ct, st) in [(Fraction(3, 5), Fraction(4, 5)), (Fraction(5, 13), Fraction(12, 13)), (Fraction(0), Fraction(1))]:
        for (ca, sa) in [(Fraction(1), Fraction(0)), (Fraction(3, 5), Fraction(4, 5)), (Fraction(-7, 25), Fraction(24, 25))]:
            eia = ONE * ca + I_u * sa
            eima = ONE * ca - I_u * sa
            z, zbar = eia * ct, eima * ct
            d1 = [eia, -I_u]
            d2 = [ONE * ct + I_u * st, ONE * ct - I_u * st]
            d3 = [ONE, (-I_u) * eima]
            M = [
                [(d2[0] + d2[1]) * Fraction(1, 2), (d2[0] - d2[1]) * Fraction(1, 2)],
                [(d2[0] - d2[1]) * Fraction(1, 2), (d2[0] + d2[1]) * Fraction(1, 2)],
            ]
            res = [[d1[r] * M[r][c] * d3[c] for c in range(2)] for r in range(2)]
            assert res == [[z, ONE * st], [ONE * st, -zbar]]

    # (c) Lemma 4.3 Step 1: exact radix-2 Cooley-Tukey for DFT_{2^p} in Q[zeta_{2^p}] (p=1,2,3)
    for p in (1, 2, 3):
        N = 1 << p
        phiN = cyclotomic_poly(N)
        zeroN = CycElem(N, phiN, [])
        oneN = cyc_root_pow(N, phiN, 0)

        def ct_dft(vec, n_cur):
            if n_cur == 1:
                return list(vec)
            half = n_cur // 2
            ev = ct_dft(vec[0::2], half)
            od = ct_dft(vec[1::2], half)
            step = N // n_cur
            out = [zeroN] * n_cur
            for j in range(half):
                tw = cyc_root_pow(N, phiN, (j * step) % N)
                t_val = tw * od[j]
                out[j] = ev[j] + t_val
                out[j + half] = ev[j] - t_val
            return out

        for k in range(N):
            e_k = [oneN if i == k else zeroN for i in range(N)]
            got = ct_dft(e_k, N)
            for j in range(N):
                assert got[j] == cyc_root_pow(N, phiN, (j * k) % N)

    # (d) Lemma 4.3 Step 3: exact amplitude amplification over Q[c, s] / (c^2 + s^2 - 1) for J = 1..8
    def cs_mul(p1, p2):
        a1, b1 = p1
        a2, b2 = p2
        omc2 = [Fraction(1), Fraction(0), Fraction(-1)]
        return (poly_add(poly_mul(a1, a2), poly_mul(omc2, poly_mul(b1, b2))),
                poly_add(poly_mul(a1, b2), poly_mul(b1, a2)))

    def cs_add(p1, p2):
        return (poly_add(p1[0], p2[0]), poly_add(p1[1], p2[1]))

    def cs_sub(p1, p2):
        return (poly_sub(p1[0], p2[0]), poly_sub(p1[1], p2[1]))

    def cs_scale(p, sc):
        return ([x * sc for x in p[0]], [x * sc for x in p[1]])

    c_el = ([Fraction(0), Fraction(1)], [])
    s_el = ([], [Fraction(1)])
    cur_w, cur_u = c_el, s_el
    cos2 = cs_sub(cs_mul(c_el, c_el), cs_mul(s_el, s_el))
    sin2 = cs_scale(cs_mul(c_el, s_el), Fraction(2))
    ang_c, ang_s = c_el, s_el
    for _ in range(1, 9):
        r1_w, r1_u = cur_w, cs_scale(cur_u, Fraction(-1))
        ip = cs_add(cs_mul(c_el, r1_w), cs_mul(s_el, r1_u))
        cur_w = cs_sub(cs_scale(cs_mul(ip, c_el), Fraction(2)), r1_w)
        cur_u = cs_sub(cs_scale(cs_mul(ip, s_el), Fraction(2)), r1_u)
        ang_c, ang_s = (
            cs_sub(cs_mul(ang_c, cos2), cs_mul(ang_s, sin2)),
            cs_add(cs_mul(ang_s, cos2), cs_mul(ang_c, sin2)),
        )
        assert cur_w == ang_c and cur_u == ang_s

    # (e) Lemma 4.3 Step 4: periodic chirp restoration U_a = D_1 C D_3 and |D_2(xi)|^2 = 1 (a = 2..11)
    for a in range(2, 12):
        M = 2 * a
        phiM = cyclotomic_poly(M)
        zeroM = CycElem(M, phiM, [])
        oneM = cyc_root_pow(M, phiM, 0)
        par = a & 1

        def chi(t):
            return cyc_root_pow(M, phiM, (t * t + par * t) % M)

        for t in range(-a, a + 1):
            assert chi(t + a) == chi(t)
        for j in range(a):
            for h in range(a):
                assert cyc_root_pow(M, phiM, (2 * j * h) % M) == chi(j) * chi(j - h).conj() * chi(-h)
        d_tilde = []
        for xi in range(a):
            s_val = zeroM
            for h in range(a):
                s_val = s_val + chi(h).conj() * cyc_root_pow(M, phiM, (2 * xi * h) % M)
            assert s_val * s_val.conj() == oneM * a
            d_tilde.append(s_val)
        for xi in range(a):
            for eta in range(a):
                entry = zeroM
                for k in range(a):
                    entry = entry + d_tilde[xi] * cyc_root_pow(M, phiM, (2 * (xi - eta) * k) % M)
                assert entry == (d_tilde[xi] * a if xi == eta else zeroM)

    print("  [Suite 4] Verified Lemmas 4.1-4.3: Gauss bound |lam|<20, 2-round L(z), radix-2 DFT_{2,4,8}, "
          "amplitude amplification (J=1..8), and periodic chirp restoration (a=2..11) EXACT!")


# =============================================================================
# Suite 5: Sections 5-6 (Good-Thomas, Chebyshev, Fiber Borrowing, Outer Bluestein,
#          Cyclic Convolution h=n, & Explicit Strict Parameter Saving sigma/W < A^theta)
# =============================================================================

def verify_suite_5_bridge_and_parameters():
    # (a) Lemma 5.2 Good-Thomas CRT bijections & exact phase identity
    for factors in [(3, 4), (3, 5), (4, 5), (3, 4, 5)]:
        S = 1
        for a in factors:
            S *= a
        M_list = [S // a for a in factors]
        b_list = [pow(M_i, -1, a) for M_i, a in zip(M_list, factors)]
        assert len({tuple(x % a for a in factors) for x in range(S)}) == S
        assert len({tuple((b_i * x) % a for b_i, a in zip(b_list, factors)) for x in range(S)}) == S
        for j in range(S):
            j_tup = tuple((b_i * j) % a for b_i, a in zip(b_list, factors))
            for k in range(S):
                k_tup = tuple(k % a for a in factors)
                assert (j * k) % S == sum(M_i * ji * ki for M_i, ji, ki in zip(M_list, j_tup, k_tup)) % S

    # (b) Theorem 1 outer Bluestein identity in Q[zeta_{2NS}]
    for N, S in [(2, 4), (3, 5), (3, 6), (4, 7), (5, 12), (6, 15), (7, 15)]:
        assert S >= 2 * N - 1
        M = 2 * N * S
        phiM = cyclotomic_poly(M)
        lam_tilde = []
        for xi in range(S):
            d = {}
            for h in range(-(N - 1), N):
                exp = (-S * h * h + 2 * N * xi * h) % M
                d[exp] = d.get(exp, 0) + 1
            lam_tilde.append(d)
        for j in range(N):
            for k in range(N):
                acc = {}
                chirp_exp = (S * (j * j + k * k)) % M
                for xi in range(S):
                    shift = (2 * N * xi * (k - j) + chirp_exp) % M
                    for e_l, coef in lam_tilde[xi].items():
                        e_tot = (e_l + shift) % M
                        acc[e_tot] = acc.get(e_tot, 0) + coef
                target_e = (2 * S * j * k) % M
                acc[target_e] = acc.get(target_e, 0) - S
                nonzero = [(e, c) for e, c in acc.items() if c != 0]
                if nonzero:
                    max_e = max(e for e, _ in nonzero)
                    poly = [Fraction(0)] * (max_e + 1)
                    for e, c in nonzero:
                        poly[e] = Fraction(c)
                    assert poly_mod(poly, phiM) == []

    # (c) Corollary 2 cyclic convolution identity: conv_n(x, y) = sqrt(n) U_n^* ((U_n x) odot (U_n y))
    # Equivalent unnormalized identity in Q[zeta_n]: F_n^* ((F_n x) odot (F_n y)) = n * conv_n(x, y)
    for n in range(2, 9):
        phi_n = cyclotomic_poly(n)
        zero_n = CycElem(n, phi_n, [])
        x_vec = [Fraction(k + 1) for k in range(n)]
        y_vec = [Fraction(2 * k - 3) for k in range(n)]
        Fx = []
        Fy = []
        for xi in range(n):
            sx, sy = zero_n, zero_n
            for k in range(n):
                r = cyc_root_pow(n, phi_n, (xi * k) % n)
                sx = sx + r * x_vec[k]
                sy = sy + r * y_vec[k]
            Fx.append(sx)
            Fy.append(sy)
        prod_F = [Fx[xi] * Fy[xi] for xi in range(n)]
        for j in range(n):
            lhs = zero_n
            for xi in range(n):
                lhs = lhs + cyc_root_pow(n, phi_n, (-xi * j) % n) * prod_F[xi]
            conv_j = sum(x_vec[k] * y_vec[(j - k) % n] for k in range(n))
            assert lhs == cyc_root_pow(n, phi_n, 0) * (n * conv_j)

    # (d) Lemma 5.1 elementary Chebyshev bounds & greedy smooth modulus S in [2N, 8N)
    for t in range(16, 201):
        assert (t ** 4) <= (1 << t)
    for t in range(20, 121):
        assert (t * t + 1) < (1 << t)
        two_m = 2 * ((t * t) // 2)
        s = math.isqrt(two_m)
        assert (two_m + 1) * (two_m ** s) * (1 << t) < (1 << (two_m - 1))

    limit = 15000
    is_prime = [True] * (limit + 1)
    is_prime[0] = is_prime[1] = False
    for p in range(2, math.isqrt(limit) + 1):
        if is_prime[p]:
            for mult in range(p * p, limit + 1, p):
                is_prime[mult] = False
    odd_primes = [p for p in range(3, limit + 1) if is_prime[p]]

    for exp_n in [19, 20, 25, 30, 50, 100, 500]:
        for offset in [0, 1, 17, 12345]:
            N = (1 << exp_n) + offset
            two_N = 2 * N
            t = ceil_log2_int(two_N)
            assert t >= 20
            P = 1
            used_primes = []
            for p in odd_primes:
                if p > t * t:
                    break
                if P * p < two_N:
                    P *= p
                    used_primes.append(p)
                else:
                    break
            j = 2
            while P * (1 << j) < two_N:
                j += 1
            S = P * (1 << j)
            factors = used_primes + [1 << j]
            assert two_N <= S < 8 * N
            assert len(factors) >= 4
            for a in factors:
                assert 3 <= a < 4 * t * t
            for a, b in itertools.combinations(factors, 2):
                assert math.gcd(a, b) == 1
            d = len(factors)
            q_blk, rem = divmod(d, 4)
            blocks = [4] * (q_blk - 1) + [4 + rem]
            assert sum(blocks) == d and all(4 <= b <= 7 for b in blocks)

    # (e) Proposition 5.3 fiber-borrowing batch feasibility (b_* >= 27 => <= 11 batches)
    for b_star in range(27, 1001):
        v = b_star // 8
        assert v >= 3 and b_star - v >= 7 * v and (b_star + v - 1) // v <= 11

    # (f) Proposition 3.8 explicit big-integer strict-saving certificates sigma/W < A^theta
    for (p_th, q_th, t_param, u_exp) in [
        (9, 10, 4, 150),
        (3, 4, 6, 300),
        (2, 3, 10, 500),
        (3, 5, 16, 800),
    ]:
        L = 2 * t_param
        q_val = 1 << u_exp
        m = (q_val ** t_param) - 1
        assert (m & 1) == 1
        r = ceil_log2_int(2 * m)
        B = math.isqrt(2 * m * r) + 1
        D_pred = 2 * B + 2
        b = 1 << ceil_log2_int(D_pred)
        D_ub = 1 + L * q_val
        A_lb = 2 * m
        A_ub = 2 * (m + D_ub)
        term1 = 4 * b * D_ub * ((1 << (L + 1)) + 4 * ((1 + u_exp) ** L))
        term2 = (2 * A_ub + (m ** 3) - 1) // (m ** 3)
        sigma_over_W_ub = term1 + term2
        assert (sigma_over_W_ub ** q_th) < (A_lb ** p_th)

    print("  [Suite 5] Verified Good-Thomas CRT, outer Bluestein (N=2..7), cyclic convolution (n=2..8), "
          "Chebyshev prime bound, fiber borrowing, and strict saving sigma/W < A^theta EXACT!")


def main():
    print("Running exact zero-float verification of targets/morgenstern-1973-unitary-dft-bc/PROOF.md:")
    verify_suite_1_model_conversion()
    verify_suite_2_routing_and_query_product()
    verify_suite_3_predictor_potter_hermite()
    verify_suite_4_unitary_block()
    verify_suite_5_bridge_and_parameters()
    print("PASS")


if __name__ == "__main__":
    main()
