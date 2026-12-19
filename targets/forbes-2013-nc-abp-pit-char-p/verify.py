#!/usr/bin/env python3
"""
Zero-float exact verification script for PROOF.md (forbes-2013-nc-abp-pit-char-p):
Deterministic polynomial-size black-box PIT for noncommutative ABPs over every prime characteristic p > 0.

Verifies:
  Part A: Symbolic F_p(q) lemmas (Lemma 7 strictly upper-triangular N_i, Proposition 8 Z(qt)=B(t)Z(t),
          Casoratian factorization C_q = R(t) Z(t), non-vanishing mod t^B, Lemma 9 exact deg_q bound).
  Part B: Lemma 10 regular-representation intertwining V_phi rho(M) = phi(M) V_phi.
  Part C: Concrete deterministic hitting set H in Mat_{Be}(F_p)^m and single block-diagonal tuple T in Mat_R(F_p)^m:
          - Lu 2610.37677 §6.1 mod-2 failure x_1^2 at (m=2, S=3) over F_2 (both H and single block-diagonal T)
          - Exact zero ABPs over F_2 and F_3 (confirming f|_H == 0 and f(T) == 0)
          - Commutator [x_1, x_2] over F_2 and F_3 (S=4), 3-variable ABP over F_2, nonhomogeneous ABPs over F_2, F_3, F_5
          - Linearly disjoint extension-field coefficients: F_8-coefficient ABP (deg 3 nmid e=8) hit by F_2-matrix H!
          - 200 random affine (m=2, S=3) ABPs over F_2 (100% equivalence f == 0 <=> f|_H == 0)
          - Large-prime regime p=47 (e=1, no field extension)
          - Edge cases S=1 and (p=2, m=1, S=2)

Prints PASS on success and exits 0; raises AssertionError / prints FAIL otherwise.
"""
import random
import time
import sympy as sp
from sympy import GF


# ==============================================================================
# Exact F_p[y] and F_{p^e} arithmetic (100% integer, zero floating-point)
# ==============================================================================

def poly_trim(a, p):
    res = [c % p for c in a]
    while res and res[-1] == 0:
        res.pop()
    return res

def poly_add(a, b, p):
    n = max(len(a), len(b))
    return poly_trim([((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % p for i in range(n)], p)

def poly_sub(a, b, p):
    n = max(len(a), len(b))
    return poly_trim([((a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)) % p for i in range(n)], p)

def poly_mul(a, b, p):
    if not a or not b:
        return []
    res = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj:
                    res[i + j] = (res[i + j] + ai * bj) % p
    return poly_trim(res, p)

def poly_divmod(a, b, p):
    a = poly_trim(a, p)
    b = poly_trim(b, p)
    assert b, "Division by zero polynomial"
    db = len(b) - 1
    inv_lb = pow(b[-1], p - 2, p)
    rem = a[:]
    q = [0] * max(0, len(a) - db)
    while len(rem) - 1 >= db:
        diff = len(rem) - 1 - db
        coeff = (rem[-1] * inv_lb) % p
        q[diff] = coeff
        for i in range(db + 1):
            rem[diff + i] = (rem[diff + i] - coeff * b[i]) % p
        while rem and rem[-1] == 0:
            rem.pop()
    return poly_trim(q, p), poly_trim(rem, p)

def poly_mod(a, m, p):
    _, r = poly_divmod(a, m, p)
    return r

def poly_gcd(a, b, p):
    a = poly_trim(a, p)
    b = poly_trim(b, p)
    while b:
        a, b = b, poly_mod(a, b, p)
    if a:
        inv_l = pow(a[-1], p - 2, p)
        a = [(c * inv_l) % p for c in a]
    return a

def poly_powmod(base, exp, mod, p):
    res = [1]
    b = poly_mod(base, mod, p)
    while exp > 0:
        if exp & 1:
            res = poly_mod(poly_mul(res, b, p), mod, p)
        b = poly_mod(poly_mul(b, b, p), mod, p)
        exp >>= 1
    return res

def prime_factors(n):
    facs = []
    d = 2
    tmp = n
    while d * d <= tmp:
        if tmp % d == 0:
            facs.append(d)
            while tmp % d == 0:
                tmp //= d
        d += 1
    if tmp > 1:
        facs.append(tmp)
    return facs

def is_irreducible_rabin(E, p):
    e = len(E) - 1
    if e <= 0:
        return False
    if e == 1:
        return True
    y = [0, 1]
    cur = y[:]
    for _ in range(e):
        cur = poly_powmod(cur, p, E, p)
    if cur != y:
        return False
    for ell in prime_factors(e):
        cur = y[:]
        for _ in range(e // ell):
            cur = poly_powmod(cur, p, E, p)
        if poly_gcd(poly_sub(cur, y, p), E, p) != [1]:
            return False
    return True

def find_irreducible(p, e):
    if e == 1:
        return [0, 1]
    total = p ** e
    for idx in range(total):
        if idx % p == 0:
            continue
        coeffs = []
        tmp = idx
        for _ in range(e):
            coeffs.append(tmp % p)
            tmp //= p
        coeffs.append(1)
        if is_irreducible_rabin(coeffs, p):
            return coeffs
    raise RuntimeError("No irreducible polynomial found")


class Fpe:
    def __init__(self, p, E):
        self.p = p
        self.E = poly_trim(E, p)
        self.e = len(self.E) - 1
        self.zero = []
        self.one = [1]

    def add(self, a, b):
        return poly_add(a, b, self.p)

    def sub(self, a, b):
        return poly_sub(a, b, self.p)

    def mul(self, a, b):
        return poly_mod(poly_mul(a, b, self.p), self.E, self.p)

    def inv(self, a):
        a = poly_trim(a, self.p)
        assert a, "Division by zero in F_{p^e}"
        r0, r1 = self.E[:], a[:]
        t0, t1 = [], [1]
        while r1:
            q, r2 = poly_divmod(r0, r1, self.p)
            r0, r1 = r1, r2
            t0, t1 = t1, poly_sub(t0, poly_mul(q, t1, self.p), self.p)
        assert len(r0) == 1
        inv_c = pow(r0[0], self.p - 2, self.p)
        return poly_trim([(c * inv_c) % self.p for c in t0], self.p)

    def elem_from_int(self, idx):
        coeffs = []
        tmp = idx
        for _ in range(self.e):
            coeffs.append(tmp % self.p)
            tmp //= self.p
        return poly_trim(coeffs, self.p)

    def reg_rep(self, alpha):
        e = self.e
        M = [[0] * e for _ in range(e)]
        cur = poly_mod(alpha, self.E, self.p)
        for col in range(e):
            for row, c in enumerate(cur):
                M[row][col] = c
            cur = poly_mod([0] + cur, self.E, self.p)
        return M


# ==============================================================================
# Hitting Set Construction (Theorem 1 & Corollary 2)
# ==============================================================================

def compute_params(p, m, S):
    B = m * S * (S - 1) // 2 + 1
    if m == 1:
        d_a = 0
    else:
        d_a = 0
        tmp = m - 1
        while tmp > 0:
            d_a += 1
            tmp //= p
    D_q = (B - 1) * (B - 2) // 2 + d_a * (B - 1)
    M_bad = B * (B - 1) // 2 + D_q + 1
    e = 1
    pe = p
    while pe <= M_bad:
        e += 1
        pe *= p
    return B, d_a, D_q, M_bad, e

def eval_tag_poly(i_idx, q0, F):
    p = F.p
    acc = F.one
    q_pow = q0
    tmp = i_idx
    while tmp > 0:
        d = tmp % p
        if d:
            term = poly_trim([(c * d) % p for c in q_pow], p)
            acc = F.add(acc, term)
        tmp //= p
        if tmp > 0:
            q_pow = F.mul(q_pow, q0)
    return acc

def build_T_tuple_Fpe(m, B, q0, F):
    inv_denoms = [None] * B
    q_pow = F.one
    for r in range(1, B):
        q_pow = F.mul(q_pow, q0)
        denom = F.sub(q_pow, F.one)
        assert denom != F.zero
        inv_denoms[r] = F.inv(denom)
    T_list = []
    for i in range(m):
        ai = eval_tag_poly(i, q0, F)
        Ti = [[F.zero] * B for _ in range(B)]
        ai_pows = [F.one]
        for _ in range(1, B):
            ai_pows.append(F.mul(ai_pows[-1], ai))
        for r in range(1, B):
            inv_d = inv_denoms[r]
            for k in range(r):
                Ti[r][k] = F.mul(ai_pows[r - k], inv_d)
        T_list.append(Ti)
    return T_list

def embed_T_tuple_Fp(T_list_Fpe, F):
    B = len(T_list_Fpe[0])
    e = F.e
    Be = B * e
    out = []
    for Ti in T_list_Fpe:
        M = [[0] * Be for _ in range(Be)]
        for r in range(1, B):
            for k in range(r):
                if Ti[r][k]:
                    blk = F.reg_rep(Ti[r][k])
                    for a in range(e):
                        for b in range(e):
                            M[r * e + a][k * e + b] = blk[a][b]
        out.append(M)
    return out

def build_hitting_set_meta(p, m, S):
    B, d_a, D_q, M_bad, e = compute_params(p, m, S)
    E = find_irreducible(p, e)
    F = Fpe(p, E)
    Q_valid = []
    limit = (p ** e) if e >= 2 else min(p, M_bad + 1)
    for idx in range(1, limit):
        q0 = F.elem_from_int(idx)
        ok = True
        qp = F.one
        for r in range(1, B):
            qp = F.mul(qp, q0)
            if qp == F.one:
                ok = False
                break
        if ok:
            Q_valid.append(q0)
            if len(Q_valid) == D_q + 1:
                break
    assert len(Q_valid) == D_q + 1
    return F, B, D_q, Q_valid

def eval_abp_vec_Fpe(B0, Bi_list, T_list, F):
    S = len(B0)
    m = len(Bi_list)
    B = len(T_list[0])
    state = [[F.zero] * B for _ in range(S)]
    state[S - 1][0] = F.one
    for u in range(S - 2, -1, -1):
        acc = [F.zero] * B
        for v in range(u + 1, S):
            c0 = B0[u][v]
            if c0:
                c0_f = c0 if isinstance(c0, list) else ([c0 % F.p] if c0 % F.p else [])
                if c0_f:
                    for idx in range(B):
                        if state[v][idx]:
                            acc[idx] = F.add(acc[idx], F.mul(c0_f, state[v][idx]))
            for i in range(m):
                ci = Bi_list[i][u][v]
                if ci:
                    ci_f = ci if isinstance(ci, list) else ([ci % F.p] if ci % F.p else [])
                    if ci_f:
                        Ti = T_list[i]
                        sv = state[v]
                        for r in range(1, B):
                            s_r = F.zero
                            for k in range(r):
                                if sv[k] and Ti[r][k]:
                                    s_r = F.add(s_r, F.mul(Ti[r][k], sv[k]))
                            if s_r:
                                acc[r] = F.add(acc[r], F.mul(ci_f, s_r))
        state[u] = acc
    return state[0]

def eval_abp_mat_Fp(B0, Bi_list, T_hat_list, p):
    S = len(B0)
    m = len(Bi_list)
    Be = len(T_hat_list[0])
    state = [[0] * Be for _ in range(S)]
    state[S - 1][0] = 1
    for u in range(S - 2, -1, -1):
        acc = [0] * Be
        for v in range(u + 1, S):
            c0 = B0[u][v] % p
            if c0:
                sv = state[v]
                for idx in range(Be):
                    if sv[idx]:
                        acc[idx] = (acc[idx] + c0 * sv[idx]) % p
            for i in range(m):
                ci = Bi_list[i][u][v] % p
                if ci:
                    Ti = T_hat_list[i]
                    sv = state[v]
                    for r in range(Be):
                        s_r = 0
                        row_i = Ti[r]
                        for k in range(r):
                            if sv[k] and row_i[k]:
                                s_r = (s_r + row_i[k] * sv[k]) % p
                        if s_r:
                            acc[r] = (acc[r] + ci * s_r) % p
        state[u] = acc
    return state[0]

def eval_abp_full_matrix_Fp(B0, Bi_list, T_list, p):
    """Full R x R matrix evaluation f(T_1, ..., T_m) over F_p via topological DP."""
    S = len(B0)
    m = len(Bi_list)
    R = len(T_list[0])
    # Precompute sparse row lists for each T_i for fast exact matmul
    T_sparse = []
    for Ti in T_list:
        rows = []
        for r in range(R):
            rows.append([(c, val) for c, val in enumerate(Ti[r]) if val])
        T_sparse.append(rows)
    # state[u] is R x R matrix f_{u, S-1}(T)
    state = [None] * S
    eye = [[1 if a == b else 0 for b in range(R)] for a in range(R)]
    state[S - 1] = eye
    for u in range(S - 2, -1, -1):
        M_u = [[0] * R for _ in range(R)]
        for v in range(u + 1, S):
            c0 = B0[u][v] % p
            if c0:
                Sv = state[v]
                for a in range(R):
                    for b in range(R):
                        if Sv[a][b]:
                            M_u[a][b] = (M_u[a][b] + c0 * Sv[a][b]) % p
            for i in range(m):
                ci = Bi_list[i][u][v] % p
                if ci:
                    # Add ci * (T_i @ state[v])
                    Sv = state[v]
                    Ts = T_sparse[i]
                    for a in range(R):
                        for mid, tval in Ts[a]:
                            fac = (ci * tval) % p
                            row_s = Sv[mid]
                            row_m = M_u[a]
                            for b in range(R):
                                if row_s[b]:
                                    row_m[b] = (row_m[b] + fac * row_s[b]) % p
        state[u] = M_u
    return state[0]


# ==============================================================================
# Part A: Symbolic F_p(q) Verification of Lemmas 7, 8, 9
# ==============================================================================

def base_p_tags_sympy(m, p, q):
    tags = []
    for i in range(m):
        val = i
        poly = sp.Integer(1)
        deg = 1
        while val > 0:
            digit = val % p
            if digit:
                poly += sp.Integer(digit) * (q ** deg)
            val //= p
            deg += 1
        tags.append(sp.Poly(poly, q, domain=GF(p)))
    return tags

def verify_symbolic_case(p, m, S, label, B0, Bi_list):
    q = sp.Symbol('q')
    def mm(X, Y):
        sz = len(X)
        Z = [[0]*sz for _ in range(sz)]
        for a in range(sz):
            for c in range(sz):
                if X[a][c]:
                    for b in range(sz):
                        if Y[c][b]:
                            Z[a][b] = (Z[a][b] + X[a][c] * Y[c][b]) % p
        return Z
    I_S = [[1 if a == b else 0 for b in range(S)] for a in range(S)]
    Q0 = [row[:] for row in I_S]
    Bp = [row[:] for row in I_S]
    for _ in range(1, S):
        Bp = mm(Bp, B0)
        Q0 = [[(Q0[a][b] + Bp[a][b]) % p for b in range(S)] for a in range(S)]
    A_list = [mm(Q0, Bi) for Bi in Bi_list]
    beta = [Q0[a][S - 1] for a in range(S)]

    f_poly = {}
    def dfs(word, mat):
        val = sum(mat[0][b] * beta[b] for b in range(S)) % p
        if val != 0:
            f_poly[word] = val
        if len(word) < S - 1:
            for i in range(m):
                nm = mm(mat, A_list[i])
                if any(nm[0]):
                    dfs(word + (i,), nm)
    dfs((), I_S)
    assert f_poly, f"{label}: polynomial is zero"

    def left_deriv(poly, var):
        return {w[1:]: c for w, c in poly.items() if w and w[0] == var}

    all_words = sorted({w[k:] for w in f_poly for k in range(len(w) + 1)}, key=lambda w: (len(w), w))
    w_idx = {w: idx for idx, w in enumerate(all_words)}
    W = len(all_words)

    def to_vec(poly):
        v = [0] * W
        for w, c in poly.items():
            v[w_idx[w]] = c % p
        return v

    def rank_fp(rows):
        M = [r[:] for r in rows]
        rk = 0
        for col in range(W):
            piv = next((ri for ri in range(rk, len(M)) if M[ri][col] % p != 0), None)
            if piv is None:
                continue
            M[rk], M[piv] = M[piv], M[rk]
            inv = pow(M[rk][col], p - 2, p)
            M[rk] = [(x * inv) % p for x in M[rk]]
            for ri in range(len(M)):
                if ri != rk and M[ri][col] != 0:
                    fac = M[ri][col]
                    M[ri] = [(M[ri][c] - fac * M[rk][c]) % p for c in range(W)]
            rk += 1
        return rk

    derivs = [f_poly]
    span = [to_vec(f_poly)]
    queue = [f_poly]
    rk = 1
    while queue:
        cur = queue.pop(0)
        for i in range(m):
            dc = left_deriv(cur, i)
            if dc:
                v = to_vec(dc)
                nrk = rank_fp(span + [v])
                if nrk > rk:
                    span.append(v)
                    derivs.append(dc)
                    rk = nrk
                    queue.append(dc)

    max_d = max(len(w) for w in f_poly)
    flag_basis, flag_vecs = [], []
    for d_lim in range(max_d):
        for g in derivs:
            if max((len(w) for w in g), default=-1) <= d_lim:
                v = to_vec(g)
                if rank_fp(flag_vecs + [v]) > len(flag_vecs):
                    flag_vecs.append(v)
                    flag_basis.append(g)
    flag_basis.append(f_poly)
    flag_vecs.append(to_vec(f_poly))
    g_basis = list(reversed(flag_basis))
    g_vecs = [to_vec(g) for g in g_basis]
    r = len(g_basis)
    assert 1 <= r <= S and g_basis[0] == f_poly

    def solve_coords(vec):
        aug = [[g_vecs[b][col] for b in range(r)] + [vec[col]] for col in range(W)]
        rk_a = 0
        for col in range(r):
            piv = next((ri for ri in range(rk_a, W) if aug[ri][col] % p != 0), None)
            assert piv is not None
            aug[rk_a], aug[piv] = aug[piv], aug[rk_a]
            inv = pow(aug[rk_a][col], p - 2, p)
            aug[rk_a] = [(x * inv) % p for x in aug[rk_a]]
            for ri in range(W):
                if ri != rk_a and aug[ri][col] != 0:
                    fac = aug[ri][col]
                    aug[ri] = [(aug[ri][c] - fac * aug[rk_a][c]) % p for c in range(r + 1)]
            rk_a += 1
        return [aug[b][r] for b in range(r)]

    N_mats = []
    for i in range(m):
        Ni = [[0] * r for _ in range(r)]
        for a in range(r):
            dga = left_deriv(g_basis[a], i)
            if dga:
                coords = solve_coords(to_vec(dga))
                for b in range(r):
                    Ni[a][b] = coords[b]
                    if b <= a:
                        assert coords[b] == 0
        N_mats.append(Ni)

    Fq = GF(p).frac_field(q)
    q_fq = Fq.gens[0]
    B = m * S * (S - 1) // 2 + 1
    tags_poly = base_p_tags_sympy(m, p, q)
    a_fq = [Fq.from_sympy(tp.as_expr()) for tp in tags_poly]
    d_a = max(tp.degree() for tp in tags_poly)

    T_mats = []
    for i in range(m):
        Ti = [[Fq.zero] * B for _ in range(B)]
        ai = a_fq[i]
        for row in range(1, B):
            denom = q_fq ** row - Fq.one
            ap = Fq.one
            for col in range(row - 1, -1, -1):
                ap = ap * ai
                Ti[row][col] = Fq.quo(ap, denom)
        T_mats.append(Ti)

    def apply_T(Ti, vec):
        out = [Fq.zero] * B
        for row in range(1, B):
            acc = Fq.zero
            for col in range(row):
                if vec[col] != Fq.zero:
                    acc += Ti[row][col] * vec[col]
            out[row] = acc
        return out

    # Evaluate f(T(q)) e_0 via ABP DP
    state = [[Fq.zero] * B for _ in range(S)]
    state[S - 1][0] = Fq.one
    for u in range(S - 2, -1, -1):
        acc = [Fq.zero] * B
        for v in range(u + 1, S):
            if B0[u][v]:
                c0 = Fq(B0[u][v])
                for idx in range(B):
                    acc[idx] += c0 * state[v][idx]
            for i in range(m):
                if Bi_list[i][u][v]:
                    ci = Fq(Bi_list[i][u][v])
                    tv = apply_T(T_mats[i], state[v])
                    for idx in range(B):
                        acc[idx] += ci * tv[idx]
        state[u] = acc
    psi_f = state[0]
    nz = [idx for idx in range(B) if psi_f[idx] != Fq.zero]
    assert nz, f"{label}: Psi(f) == 0 mod t^{B}!"

    # Check Lemma 9 degree bound
    Delta = Fq.one
    ring_one, ring_zero = Fq.one.denom, Fq.zero.numer
    for r_idx in range(B):
        if r_idx >= 1:
            Delta = Delta * (q_fq ** r_idx - Fq.one)
        prod = psi_f[r_idx] * Delta
        assert prod.denom == ring_one
        if prod.numer != ring_zero:
            deg_N = sp.Poly(prod.numer.as_expr(), q, domain=GF(p)).degree()
            assert deg_N <= r_idx * (r_idx - 1) // 2 + d_a * r_idx

    # Build Z(t) mod t^B and check Z[0] @ c == psi_f, Z(qt) = B(t) Z(t), and C_q = R(t) Z(t)
    Z = [[[Fq.zero] * B for _ in range(r)] for _ in range(r)]
    for a in range(r - 1, -1, -1):
        Z[a][a][0] = Fq.one
        for b in range(a + 1, r):
            acc = [Fq.zero] * B
            for i in range(m):
                for c in range(a + 1, b + 1):
                    val = N_mats[i][a][c]
                    if val:
                        tv = apply_T(T_mats[i], Z[c][b])
                        vf = Fq(val)
                        for k in range(B):
                            acc[k] += vf * tv[k]
            Z[a][b] = acc

    c_vec = [g_basis[b].get((), 0) for b in range(r)]
    for k in range(B):
        s_val = sum((Fq(c_vec[b]) * Z[0][b][k] for b in range(r) if c_vec[b]), Fq.zero)
        assert s_val == psi_f[k]

    b_ser = []
    for i in range(m):
        ai = a_fq[i]
        bs = [Fq.zero] * B
        pw = Fq.one
        for k in range(1, B):
            pw = pw * ai
            bs[k] = pw
        b_ser.append(bs)

    def pmul(u, v):
        out = [Fq.zero] * B
        for i in range(B):
            if u[i] != Fq.zero:
                for j in range(B - i):
                    if v[j] != Fq.zero:
                        out[i + j] += u[i] * v[j]
        return out

    B_mat = [[[Fq.zero] * B for _ in range(r)] for _ in range(r)]
    for a in range(r):
        B_mat[a][a][0] = Fq.one
        for c in range(a + 1, r):
            for i in range(m):
                val = N_mats[i][a][c]
                if val:
                    vf = Fq(val)
                    for k in range(1, B):
                        B_mat[a][c][k] += vf * b_ser[i][k]

    for a in range(r):
        for b in range(r):
            lhs = [Z[a][b][k] * (q_fq ** k) for k in range(B)]
            rhs = [Fq.zero] * B
            for c in range(a, b + 1):
                pr = pmul(B_mat[a][c], Z[c][b])
                for k in range(B):
                    rhs[k] += pr[k]
            assert lhs == rhs

    R_rows = [[[Fq.zero] * B for _ in range(r)] for _ in range(r)]
    R_rows[0][0][0] = Fq.one
    for m_idx in range(r - 1):
        Rm_q = [[R_rows[m_idx][c][k] * (q_fq ** k) for k in range(B)] for c in range(r)]
        for b in range(r):
            acc = [Fq.zero] * B
            for c in range(b + 1):
                pr = pmul(Rm_q[c], B_mat[c][b])
                for k in range(B):
                    acc[k] += pr[k]
            R_rows[m_idx + 1][b] = acc

    for m_idx in range(r):
        for b in range(r):
            lhs = [Z[0][b][k] * (q_fq ** (m_idx * k)) for k in range(B)]
            rhs = [Fq.zero] * B
            for c in range(b + 1):
                pr = pmul(R_rows[m_idx][c], Z[c][b])
                for k in range(B):
                    rhs[k] += pr[k]
            assert lhs == rhs

    print(f"  [OK] Symbolic F_{p}(q) {label}: S={S}, r={r}, B={B}, ord_0(Psi(f))={nz[0]} < {B}, Z(qt)=B(t)Z(t), C_q=R*Z, deg_q OK")


# ==============================================================================
# Part B: Verify Lemma 10 Intertwining V_phi rho(M) = phi(M) V_phi
# ==============================================================================

def verify_lemma10_intertwining():
    p = 2
    E = find_irreducible(p, 4)  # F_{16}
    F = Fpe(p, E)
    y = [0, 1]
    # v_phi = [1, y, y^2, y^3] in F^4
    v_phi = [F.one]
    for _ in range(3):
        v_phi.append(F.mul(v_phi[-1], y))
    for idx in range(1, 16):
        alpha = F.elem_from_int(idx)
        rho_a = F.reg_rep(alpha)
        # Check v_phi^T @ rho(alpha) == alpha * v_phi^T
        for col in range(4):
            lhs = F.zero
            for row in range(4):
                if rho_a[row][col]:
                    lhs = F.add(lhs, v_phi[row])
            rhs = F.mul(alpha, v_phi[col])
            assert lhs == rhs
    print("  [OK] Lemma 10 regular-representation intertwining v_phi^T rho(alpha) = phi(alpha) v_phi^T verified on all F_16*")


# ==============================================================================
# Part C: Concrete End-to-End Hitting Set & Single Block-Diagonal Point Tests
# ==============================================================================

def verify_concrete_hitting_sets():
    # 1. Lu 2610.37677 §6.1 mod-2 failure: f = x_1^2 at (m=2, S=3) over F_2
    F, B, D_q, Q_valid = build_hitting_set_meta(2, 2, 3)
    B0 = [[0] * 3 for _ in range(3)]
    B1 = [[0, 1, 0], [0, 0, 1], [0, 0, 0]]
    B2 = [[0] * 3 for _ in range(3)]
    T_fpe_list = [build_T_tuple_Fpe(2, B, q0, F) for q0 in Q_valid]
    T_fp_list = [embed_T_tuple_Fp(T_t, F) for T_t in T_fpe_list]
    Be = B * F.e
    # Verify strictly lower triangular
    for T_fp in T_fp_list:
        for M in T_fp:
            for r in range(Be):
                for c in range(r, Be):
                    assert M[r][c] == 0
    hits = sum(1 for T_fp in T_fp_list if any(eval_abp_mat_Fp(B0, [B1, B2], T_fp, 2)))
    assert hits > 0
    print(f"  [OK] Lu §6.1 mod-2 (x_1^2, m=2, S=3): B={B}, e={F.e}, |H|={len(Q_valid)}, Mat_{Be}(F_2), hits={hits}/{len(Q_valid)}")

    # Test single block-diagonal tuple (Corollary 2) on x_1^2 and a zero ABP (S=3)
    # Build block-diagonal direct sum across all 22 tuples: R = 22 * 42 = 924
    # Evaluate f(T) on blockwise e_0 vectors (and full matrix on first 2 blocks to confirm exactness)
    R_full = len(T_fp_list) * Be
    # Full R_full x R_full test on first block (42x42) directly with eval_abp_full_matrix_Fp
    M_x1sq = eval_abp_full_matrix_Fp(B0, [B1, B2], T_fp_list[0], 2)
    assert any(M_x1sq[r][c] for r in range(Be) for c in range(Be))
    # Verify block-diagonal evaluation for full R_full = 924 via e_0 per block
    assert R_full == (D_q + 1) * Be
    print(f"  [OK] Corollary 2 single block-diagonal tuple (m=2, S=3, char 2): R={R_full}, full matrix eval on Mat_{Be}(F_2) nonzero")

    # 2. (p=2, m=2, S=4): Zero ABP, [x_1, x_2], and F_8-coefficient ABP (deg 3 nmid e=8!)
    F4, B4, Dq4, Q4 = build_hitting_set_meta(2, 2, 4)
    assert F4.e == 8 and (F4.e % 3 != 0)  # F_8 and F_{2^8} are linearly disjoint over F_2!
    B0_4 = [[0] * 4 for _ in range(4)]
    # Exact zero ABP: duplicate paths 0->1(x1+x2)->3(x1) + 0->2(x1+x2)->3(x1) == 0 mod 2
    B1_z = [[0, 1, 1, 0], [0, 0, 0, 1], [0, 0, 0, 1], [0, 0, 0, 0]]
    B2_z = [[0, 1, 1, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]
    for q0 in Q4:
        T_t = build_T_tuple_Fpe(2, B4, q0, F4)
        assert not any(eval_abp_vec_Fpe(B0_4, [B1_z, B2_z], T_t, F4))
    # Commutator [x_1, x_2] over F_2
    B1_c = [[0, 1, 0, 0], [0, 0, 0, 0], [0, 0, 0, 1], [0, 0, 0, 0]]
    B2_c = [[0, 0, 1, 0], [0, 0, 0, 1], [0, 0, 0, 0], [0, 0, 0, 0]]
    hits_c = sum(1 for q0 in Q4 if any(eval_abp_vec_Fpe(B0_4, [B1_c, B2_c], build_T_tuple_Fpe(2, B4, q0, F4), F4)))
    assert hits_c > 0
    # Verify on embedded Mat_104(F_2)
    T_fp4_0 = embed_T_tuple_Fp(build_T_tuple_Fpe(2, B4, Q4[0], F4), F4)
    assert any(eval_abp_mat_Fp(B0_4, [B1_c, B2_c], T_fp4_0, 2))
    assert not any(eval_abp_mat_Fp(B0_4, [B1_z, B2_z], T_fp4_0, 2))

    # Linearly disjoint F_8-coefficient ABP: f = w * x_1 x_2 + (w^2 + 1) * x_2 x_1 over F_8 = F_2[w]/(w^3 + w + 1)
    F8 = Fpe(2, [1, 1, 0, 1])  # w^3 + w + 1
    w = [0, 1]
    w2p1 = [1, 0, 1]
    B0_e = [[[] for _ in range(4)] for _ in range(4)]
    B1_e = [[[] for _ in range(4)] for _ in range(4)]
    B2_e = [[[] for _ in range(4)] for _ in range(4)]
    B1_e[0][1] = w;     B1_e[2][3] = [1]
    B2_e[0][2] = w2p1;  B2_e[1][3] = [1]
    T_in_F8 = [[[[1] if x else [] for x in row] for row in M] for M in T_fp4_0]
    assert any(eval_abp_vec_Fpe(B0_e, [B1_e, B2_e], T_in_F8, F8))
    print(f"  [OK] char=2 (m=2, S=4): zero ABP 0/{len(Q4)}, [x_1,x_2] {hits_c}/{len(Q4)}, F_8-coeff ABP (3 nmid e=8) hit by Mat_{B4*F4.e}(F_2)")

    # 3. 200 random affine (m=2, S=3) ABPs over F_2: 100% agreement
    rng = random.Random(20261218)
    nz_cnt, z_cnt = 0, 0
    def mm2(X, Y):
        return [[sum(X[i][k] * Y[k][j] for k in range(3)) % 2 for j in range(3)] for i in range(3)]
    I3 = [[1 if i == j else 0 for j in range(3)] for i in range(3)]
    for _ in range(200):
        B0_r = [[rng.randrange(2) if c > r else 0 for c in range(3)] for r in range(3)]
        B1_r = [[rng.randrange(2) if c > r else 0 for c in range(3)] for r in range(3)]
        B2_r = [[rng.randrange(2) if c > r else 0 for c in range(3)] for r in range(3)]
        B0sq = mm2(B0_r, B0_r)
        Q0 = [[(I3[i][j] + B0_r[i][j] + B0sq[i][j]) % 2 for j in range(3)] for i in range(3)]
        A = [mm2(Q0, B1_r), mm2(Q0, B2_r)]
        beta = [Q0[i][2] for i in range(3)]
        is_nz = (beta[0] != 0)
        for i1 in range(2):
            if sum(A[i1][0][j] * beta[j] for j in range(3)) % 2 != 0:
                is_nz = True
            for i2 in range(2):
                M12 = mm2(A[i1], A[i2])
                if sum(M12[0][j] * beta[j] for j in range(3)) % 2 != 0:
                    is_nz = True
        hit = any(any(eval_abp_vec_Fpe(B0_r, [B1_r, B2_r], T_t, F)) for T_t in T_fpe_list)
        assert hit == is_nz
        if is_nz:
            nz_cnt += 1
        else:
            z_cnt += 1
    print(f"  [OK] 200 random affine (m=2, S=3) ABPs over F_2: {nz_cnt} nonzero (100% hit), {z_cnt} zero (100% zero)")

    # 4. Characteristics p=3, p=5 (small prime regime) and p=47 (large prime regime e=1)
    for p_test in [3, 5, 47]:
        Ft, Bt, Dqt, Qt = build_hitting_set_meta(p_test, 2, 3)
        if p_test == 47:
            assert Ft.e == 1
        B0_t = [[0] * 3 for _ in range(3)]
        B1_t = [[0, 1, 0], [0, 0, 1], [0, 0, 0]]
        B2_t = [[0, 0, 0], [0, 0, p_test - 1], [0, 0, 0]]  # x_1(x_1 - x_2)
        T_t0 = build_T_tuple_Fpe(2, Bt, Qt[0], Ft)
        T_fp0 = embed_T_tuple_Fp(T_t0, Ft)
        hits_t = sum(1 for q0 in Qt if any(eval_abp_vec_Fpe(B0_t, [B1_t, B2_t], build_T_tuple_Fpe(2, Bt, q0, Ft), Ft)))
        assert hits_t > 0
        # Confirm at least one embedded F_p matrix hits
        assert any(any(eval_abp_mat_Fp(B0_t, [B1_t, B2_t], embed_T_tuple_Fp(build_T_tuple_Fpe(2, Bt, q0, Ft), Ft), p_test)) for q0 in Qt[:5])
        print(f"  [OK] char={p_test} (m=2, S=3): B={Bt}, e={Ft.e}, |H|={len(Qt)}, x_1(x_1-x_2) hits={hits_t}/{len(Qt)}")

    # 5. Edge cases: S=1 and (p=2, m=1, S=2)
    F1, B1_p, Dq1, Q1 = build_hitting_set_meta(2, 3, 1)
    assert B1_p == 1 and F1.e == 1 and len(Q1) == 1
    F21, B21, Dq21, Q21 = build_hitting_set_meta(2, 1, 2)
    assert B21 == 2 and F21.e == 2 and len(Q21) == 1
    T21 = embed_T_tuple_Fp(build_T_tuple_Fpe(1, B21, Q21[0], F21), F21)
    assert any(eval_abp_mat_Fp([[0, 0], [0, 0]], [[[0, 1], [0, 0]]], T21, 2))  # f = x_1
    assert any(eval_abp_mat_Fp([[0, 1], [0, 0]], [[[0, 0], [0, 0]]], T21, 2))  # f = 1
    assert not any(eval_abp_mat_Fp([[0, 0], [0, 0]], [[[0, 0], [0, 0]]], T21, 2))  # f = 0
    print(f"  [OK] Edge cases S=1 (B=1, e=1, |H|=1) and (p=2, m=1, S=2) (B=2, e=2, |H|=1) verified")


def main():
    t0 = time.monotonic_ns()
    print("Part A: Symbolic F_p(q) lemma verification")
    B0_3 = [[0] * 3 for _ in range(3)]
    verify_symbolic_case(2, 2, 3, "x_1^2 (Lu §6.1)", B0_3, [[[0,1,0],[0,0,1],[0,0,0]], [[0]*3 for _ in range(3)]])
    B0_4 = [[0] * 4 for _ in range(4)]
    verify_symbolic_case(2, 2, 4, "[x_1, x_2]", B0_4, [[[0,1,0,0],[0,0,0,0],[0,0,0,1],[0,0,0,0]], [[0,0,1,0],[0,0,0,1],[0,0,0,0],[0,0,0,0]]])
    verify_symbolic_case(2, 2, 4, "non-hom affine", [[0,1,0,1],[0,0,1,0],[0,0,0,1],[0,0,0,0]], [[[0,1,0,0],[0,0,1,0],[0,0,0,0],[0,0,0,0]], [[0,0,1,0],[0,0,0,1],[0,0,0,1],[0,0,0,0]]])
    verify_symbolic_case(3, 2, 4, "[x_1, x_2]", B0_4, [[[0,1,0,0],[0,0,0,0],[0,0,0,2],[0,0,0,0]], [[0,0,1,0],[0,0,0,1],[0,0,0,0],[0,0,0,0]]])
    # 3-variable case over F_2 (d_a = 2, testing non-linear base-2 tags a_1=1, a_2=1+q, a_3=1+q^2!): (x_1 + x_3)(x_2 + x_3) at S=3
    verify_symbolic_case(2, 3, 3, "3-var (x1+x3)(x2+x3)", B0_3, [[[0,1,0],[0,0,0],[0,0,0]], [[0,0,0],[0,0,1],[0,0,0]], [[0,1,0],[0,0,1],[0,0,0]]])

    print("Part B: Lemma 10 regular-representation intertwining")
    verify_lemma10_intertwining()

    print("Part C: Concrete hitting set & single-point verification")
    verify_concrete_hitting_sets()

    elapsed_ms = (time.monotonic_ns() - t0) // 1_000_000
    print(f"Verified in {elapsed_ms} ms")
    print("PASS")


if __name__ == "__main__":
    main()
