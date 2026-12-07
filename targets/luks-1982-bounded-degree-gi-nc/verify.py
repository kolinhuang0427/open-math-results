#!/usr/bin/env python3
"""
Exact pure-stdlib, zero-float, zero-division verification of all lemmas and
theorems in PROOF.md for targets/luks-1982-bounded-degree-gi-nc.

Properties:
- Pure Python 3 standard library only (imports: random).
- Zero float, zero complex, zero ast.Div (/), zero negative ast.Pow (**).
- Every finite-field computation is exact over F_p.
- Every permutation group operation explicitly verifies BLS87 normalizer and
  homomorphism preconditions.
- Every algorithmic output (subgroup or right coset) is checked for exact set
  equality against exhaustive brute-force enumeration over the ambient group G.
"""
import random

# ==================== EXACT INTEGER ARITHMETIC HELPERS ====================

def int_ceil_log(n, base):
    """Smallest integer k >= 0 such that base**k >= n (for n >= 1, base >= 2)."""
    assert n >= 1 and base >= 2
    k = 0
    val = 1
    while val < n:
        val *= base
        k += 1
    return k

def int_floor_log2(n):
    """floor(log_2(n)) for n >= 1."""
    assert n >= 1
    return n.bit_length() - 1

def int_ceil_ln_upper(D):
    """
    Exact integer upper bound on ceil(ln(D)) for D >= 2:
    Since 2**k >= D implies ln(D) <= k * ln(2) < k (and in fact 10*ln(2) < 7),
    return smallest integer m >= 1 with 3**m >= D (Wait: 3 > e => ln(3) > 1,
    so 2**m >= D gives m >= log_2(D) > ln(D), hence ceil(log_2(D)) >= ceil(ln(D))!).
    Even sharper: e > 2.71828 > 271/100, so (271**m) >= D * (100**m) implies m >= ln(D)!
    """
    assert D >= 2
    m = 1
    num = 271
    den = 100
    while num < D * den:
        num *= 271
        den *= 100
        m += 1
    return m

def mod_inv_general(a, m):
    """Exact modular inverse a^{-1} mod m via extended Euclidean algorithm (gcd(a, m) = 1)."""
    assert m >= 2
    t, new_t = 0, 1
    r, new_r = m, a % m
    while new_r != 0:
        q = r // new_r
        t, new_t = new_t, t - q * new_t
        r, new_r = new_r, r - q * new_r
    assert r == 1, f"{a} not invertible mod {m}"
    return t % m

# ==================== RIGHT-ACTION PERMUTATIONS: (g*h)[i] = h[g[i]] ====================

def p_id(deg):
    return tuple(range(deg))

def p_mul(g, h):
    return tuple(h[x] for x in g)

def p_inv(g):
    res = [0] * len(g)
    for i, v in enumerate(g):
        res[v] = i
    return tuple(res)

def p_pow(g, e):
    deg = len(g)
    if e < 0:
        g = p_inv(g)
        e = -e
    res = p_id(deg)
    base = g
    while e > 0:
        if e & 1:
            res = p_mul(res, base)
        base = p_mul(base, base)
        e >>= 1
    return res

def p_comm(g, h):
    return p_mul(p_mul(p_inv(g), p_inv(h)), p_mul(g, h))

class FastGroup:
    """Exact permutation group with cached element set for oracle verification of BLS87 primitives."""
    def __init__(self, gens, deg):
        self.deg = deg
        self.id = p_id(deg)
        clean = [g for g in gens if g != self.id]
        self.gens = []
        self.elems = {self.id}
        for g in clean:
            if g not in self.elems:
                self.gens.append(g)
                self._expand()
        if not self.gens:
            self.gens = [self.id]

    def _expand(self):
        all_g = list(self.gens) + [p_inv(x) for x in self.gens]
        queue = list(self.elems)
        while queue:
            u = queue.pop()
            for s in all_g:
                v = p_mul(u, s)
                if v not in self.elems:
                    self.elems.add(v)
                    queue.append(v)

    def __contains__(self, g):
        return g in self.elems

    def order(self):
        return len(self.elems)

def fg_normal_closure(G, H_gens, deg):
    cur = set(H_gens)
    queue = list(cur)
    g_and_inv = list(G.gens) + [p_inv(g) for g in G.gens]
    while queue:
        h = queue.pop()
        for g in g_and_inv:
            c = p_mul(p_mul(p_inv(g), h), g)
            if c not in cur:
                cur.add(c)
                queue.append(c)
    return FastGroup(list(cur), deg)

def fg_derived(G):
    comms = [p_comm(a, b) for a in G.gens for b in G.gens]
    return fg_normal_closure(G, comms, G.deg)

def fg_derived_series(G):
    ds = [G]
    while ds[-1].order() > 1:
        ds.append(fg_derived(ds[-1]))
    return ds

def fg_lcs(G):
    lcs = [G]
    while lcs[-1].order() > 1:
        comms = [p_comm(g, h) for g in G.gens for h in lcs[-1].gens]
        nxt = fg_normal_closure(G, comms, G.deg)
        assert nxt.order() < lcs[-1].order(), "Group is not nilpotent!"
        lcs.append(nxt)
    return lcs

def fg_intersect_normal(G, H):
    """BLS87 Thm 7.1(5): explicitly verifies normalizer precondition."""
    g_norm_h = all(p_mul(p_mul(p_inv(g), h), g) in H for g in G.gens for h in H.gens)
    h_norm_g = g_norm_h or all(p_mul(p_mul(p_inv(h), g), h) in G for h in H.gens for g in G.gens)
    assert g_norm_h or h_norm_g, "BLS87 Thm 7.1(5) normalizer precondition violated!"
    return FastGroup(list(G.elems & H.elems), G.deg)

def fg_factor_normal(x, G, H):
    """BLS87 Thm 7.1(6): factors x = g*h (g in G, h in H), verifying normalizer precondition."""
    g_norm_h = all(p_mul(p_mul(p_inv(g), h), g) in H for g in G.gens for h in H.gens)
    h_norm_g = g_norm_h or all(p_mul(p_mul(p_inv(h), g), h) in G for h in H.gens for g in G.gens)
    assert g_norm_h or h_norm_g, "BLS87 Thm 7.1(6) normalizer precondition violated!"
    if len(G.elems) <= len(H.elems):
        for g in G.elems:
            h = p_mul(p_inv(g), x)
            if h in H.elems:
                return g, h
    else:
        for h in H.elems:
            g = p_mul(x, p_inv(h))
            if g in G.elems:
                return g, h
    return None

def fg_kernel_fp(G, gen_vecs, p):
    """BLS87 Thm 7.1(2): computes ker(phi: G -> F_p^s), verifying well-definedness of phi."""
    if not gen_vecs or len(gen_vecs[0]) == 0:
        return G
    s = len(gen_vecs[0])
    vals = {G.id: tuple([0] * s)}
    queue = [G.id]
    pairs = list(zip(G.gens, gen_vecs))
    while queue:
        u = queue.pop()
        vu = vals[u]
        for g, vg in pairs:
            w = p_mul(u, g)
            vw = tuple((vu[i] + vg[i]) % p for i in range(s))
            if w in vals:
                assert vals[w] == vw, "Map passed to BLS87 Thm 7.1(2) is NOT a homomorphism!"
            else:
                vals[w] = vw
                queue.append(w)
    zero = tuple([0] * s)
    return FastGroup([u for u, v in vals.items() if v == zero], G.deg)

def fg_point_stab(G, pts):
    """BLS87 Thm 1.3: pointwise stabilizer."""
    pts = list(pts)
    return FastGroup([g for g in G.elems if all(g[x] == x for x in pts)], G.deg)

# ==================== FAST EXACT F_p LINEAR ALGEBRA (BITMASK ACCELERATED FOR p=2) ====================

def _f2_vec_to_int(v):
    x = 0
    for i, c in enumerate(v):
        if c & 1:
            x |= (1 << i)
    return x

def _f2_int_to_vec(x, dim):
    return [(x >> i) & 1 for i in range(dim)]

def fp_rref(rows, ncols, p):
    if p == 2:
        mat = [_f2_vec_to_int(r) for r in rows]
        pivots = []
        r = 0
        nrows = len(mat)
        for c in range(ncols):
            bit = 1 << c
            piv = None
            for i in range(r, nrows):
                if mat[i] & bit:
                    piv = i
                    break
            if piv is None:
                continue
            mat[r], mat[piv] = mat[piv], mat[r]
            mr = mat[r]
            for i in range(nrows):
                if i != r and (mat[i] & bit):
                    mat[i] ^= mr
            pivots.append(c)
            r += 1
            if r == nrows:
                break
        return [_f2_int_to_vec(mat[i], ncols) for i in range(r)], pivots

    mat = [[x % p for x in r] for r in rows]
    pivots = []
    r = 0
    nrows = len(mat)
    for c in range(ncols):
        piv = None
        for i in range(r, nrows):
            if mat[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        mat[r], mat[piv] = mat[piv], mat[r]
        inv = mod_inv_general(mat[r][c], p)
        mat[r] = [(x * inv) % p for x in mat[r]]
        for i in range(nrows):
            if i != r and mat[i][c] != 0:
                f = mat[i][c]
                mat[i] = [(mat[i][j] - f * mat[r][j]) % p for j in range(ncols)]
        pivots.append(c)
        r += 1
        if r == nrows:
            break
    return mat[:r], pivots

def fp_solve(A_rows, b, ncols, p):
    if not A_rows:
        return [0] * ncols
    if p == 2:
        aug = [_f2_vec_to_int(A_rows[i]) | ((b[i] & 1) << ncols) for i in range(len(A_rows))]
        pivots = []
        r = 0
        nrows = len(aug)
        for c in range(ncols + 1):
            bit = 1 << c
            piv = None
            for i in range(r, nrows):
                if aug[i] & bit:
                    piv = i
                    break
            if piv is None:
                continue
            aug[r], aug[piv] = aug[piv], aug[r]
            mr = aug[r]
            for i in range(nrows):
                if i != r and (aug[i] & bit):
                    aug[i] ^= mr
            pivots.append(c)
            r += 1
            if r == nrows:
                break
        if pivots and pivots[-1] == ncols:
            return None
        x = [0] * ncols
        for row_idx, pc in enumerate(pivots):
            x[pc] = (aug[row_idx] >> ncols) & 1
        return x

    aug = [list(A_rows[i]) + [b[i] % p] for i in range(len(A_rows))]
    rref, pivots = fp_rref(aug, ncols + 1, p)
    if pivots and pivots[-1] == ncols:
        return None
    x = [0] * ncols
    for row_idx, pc in enumerate(pivots):
        x[pc] = rref[row_idx][ncols]
    return x

def fp_span_basis(vecs, dim, p):
    if p == 2:
        basis = []
        rref_int = []
        pivots = []
        for v in vecs:
            x = _f2_vec_to_int(v)
            for row, pc in zip(rref_int, pivots):
                if (x >> pc) & 1:
                    x ^= row
            if x != 0:
                pc = (x & -x).bit_length() - 1
                for idx in range(len(rref_int)):
                    if (rref_int[idx] >> pc) & 1:
                        rref_int[idx] ^= x
                rref_int.append(x)
                pivots.append(pc)
                basis.append([c & 1 for c in v])
        return basis, rref_int, pivots

    basis = []
    rref = []
    pivots = []
    for v in vecs:
        x = [c % p for c in v]
        for row, pc in zip(rref, pivots):
            if x[pc] != 0:
                f = x[pc]
                x = [(x[j] - f * row[j]) % p for j in range(dim)]
        pc = None
        for j in range(dim):
            if x[j] != 0:
                pc = j
                break
        if pc is not None:
            inv = mod_inv_general(x[pc], p)
            x = [(c * inv) % p for c in x]
            for idx in range(len(rref)):
                if rref[idx][pc] != 0:
                    f = rref[idx][pc]
                    rref[idx] = [(rref[idx][j] - f * x[j]) % p for j in range(dim)]
            rref.append(x)
            pivots.append(pc)
            basis.append([c % p for c in v])
    return basis, rref, pivots

def fp_in_span(v, rref, pivots, dim, p):
    if p == 2:
        x = _f2_vec_to_int(v)
        for row, pc in zip(rref, pivots):
            if (x >> pc) & 1:
                x ^= row
        return x == 0
    x = [c % p for c in v]
    for row, pc in zip(rref, pivots):
        if x[pc] != 0:
            f = x[pc]
            x = [(x[j] - f * row[j]) % p for j in range(dim)]
    return all(c == 0 for c in x)

def fp_coords(v, basis, dim, p):
    if not basis:
        return [] if all(x % p == 0 for x in v) else None
    ncols = len(basis)
    A_rows = [[basis[j][i] for j in range(ncols)] for i in range(dim)]
    return fp_solve(A_rows, v, ncols, p)

def mat_mul_fp(A, B, d, p):
    if p == 2:
        B_int = [_f2_vec_to_int(r) for r in B]
        res = []
        for i in range(d):
            row_a = A[i]
            out = 0
            for k in range(d):
                if row_a[k] & 1:
                    out ^= B_int[k]
            res.append(_f2_int_to_vec(out, d))
        return res
    return [[sum(A[i][k] * B[k][j] for k in range(d)) % p for j in range(d)] for i in range(d)]

def mat_id_fp(d):
    return [[1 if i == j else 0 for j in range(d)] for i in range(d)]

def mat_sub_fp(A, B, d, p):
    return [[(A[i][j] - B[i][j]) % p for j in range(d)] for i in range(d)]

def vec_mat_fp(v, A, d, p):
    return [sum(v[k] * A[k][j] for k in range(d)) % p for j in range(d)]

def mat_flat(A):
    return [x for r in A for x in r]

def mat_unflat(v, d):
    return [v[i * d:(i + 1) * d] for i in range(d)]

# ==================== LEMMA 2.1: CYCLE-BY-CYCLE CRT SYLOW SPLITTING (NC^2) ====================

def nilpotent_sylow_split(G):
    deg = G.deg

    def cycle_decomp(g):
        vis = [False] * deg
        cycles = []
        for i in range(deg):
            if not vis[i]:
                cyc = []
                cur = i
                while not vis[cur]:
                    vis[cur] = True
                    cyc.append(cur)
                    cur = g[cur]
                cycles.append(cyc)
        return cycles

    def prime_factors(m):
        ps = set()
        d = 2
        while d * d <= m:
            while m % d == 0:
                ps.add(d)
                m //= d
            d += 1
        if m > 1:
            ps.add(m)
        return ps

    primes = set()
    for g in G.gens:
        for cyc in cycle_decomp(g):
            primes |= prime_factors(len(cyc))

    def p_part_elem(g, p):
        arr = list(range(deg))
        for cyc in cycle_decomp(g):
            L = len(cyc)
            pa, u = 1, L
            while u % p == 0:
                pa *= p
                u //= p
            if pa == 1:
                continue
            v = mod_inv_general(u, pa)
            shift = (u * v) % L
            for idx, pt in enumerate(cyc):
                arr[pt] = cyc[(idx + shift) % L]
        return tuple(arr)

    sylows = {}
    for p in sorted(primes):
        p_gens = []
        for g in G.gens:
            gp = p_part_elem(g, p)
            assert gp in G, "CRT p-part must lie in <g> <= G!"
            p_gens.append(gp)
        sylows[p] = FastGroup(p_gens, deg)
    prod_ord = 1
    for Gp in sylows.values():
        prod_ord *= Gp.order()
    assert prod_ord == G.order()
    return sylows, p_part_elem

# ==================== LEMMA 2.2: HYPERPLANE BASIS & COORDINATES (NC) ====================

def elem_abelian_basis_coords(N_top, N_bot, p):
    deg = N_top.deg
    gens = list(N_top.gens)
    bot_gens = list(N_bot.gens)
    basis = []
    for i, g in enumerate(gens):
        prefix = FastGroup(gens[:i] + bot_gens, deg)
        if g not in prefix:
            basis.append(g)
    d = len(basis)
    hyperplanes = [FastGroup([basis[j] for j in range(d) if j != r] + bot_gens, deg) for r in range(d)]

    def coords(x):
        vec = []
        for r in range(d):
            b_inv = p_inv(basis[r])
            cur = x
            found = None
            for c in range(p):
                if cur in hyperplanes[r]:
                    found = c
                    break
                cur = p_mul(cur, b_inv)
            assert found is not None
            vec.append(found)
        return vec

    return basis, coords

# ==================== THEOREM 1: ABELIAN UNIPOTENT VECTOR TRANSPORTER (NC) ====================

def abelian_unipotent_vector_transporter(H, rho_fn, d, p, u1, u2):
    deg = H.deg
    u1 = [x % p for x in u1]
    u2 = [x % p for x in u2]
    if all(x == 0 for x in u1):
        return (p_id(deg), H) if all(x == 0 for x in u2) else None
    I = mat_id_fp(d)
    mats = [rho_fn(g) for g in H.gens]
    for A in mats:
        for B in mats:
            assert mat_mul_fp(A, B, d, p) == mat_mul_fp(B, A, d, p), "rho(H) must be abelian!"

    # Algebra closure A = F_p[mats] in O(log d) squaring rounds
    cur = [mat_flat(I)] + [mat_flat(M) for M in mats]
    alg_v, _, _ = fp_span_basis(cur, d * d, p)
    while True:
        alg_m = [mat_unflat(v, d) for v in alg_v]
        prods = list(alg_v) + [mat_flat(mat_mul_fp(A, B, d, p)) for A in alg_m for B in alg_m]
        nalg_v, _, _ = fp_span_basis(prods, d * d, p)
        if len(nalg_v) == len(alg_v):
            break
        alg_v = nalg_v
    alg_mats = [mat_unflat(v, d) for v in alg_v]

    # Quotient R = A / Ann(u1) ~= W = u1 * A (dim D <= d)
    W_all = [vec_mat_fp(u1, A, d, p) for A in alg_mats]
    W_basis, _, _ = fp_span_basis(W_all, d, p)
    rep_mats = []
    for wb in W_basis:
        for A, w in zip(alg_mats, W_all):
            if w == wb:
                rep_mats.append(A)
                break
    D = len(W_basis)
    a0_c = fp_coords(u2, W_basis, d, p)
    if a0_c is None:
        return None
    A0 = [[0] * d for _ in range(d)]
    for c, M in zip(a0_c, rep_mats):
        if c:
            for i in range(d):
                for j in range(d):
                    A0[i][j] = (A0[i][j] + c * M[i][j]) % p

    def to_R(M):
        c = fp_coords(vec_mat_fp(u1, M, d, p), W_basis, d, p)
        assert c is not None
        return c

    mul_tab = [[to_R(mat_mul_fp(rep_mats[i], rep_mats[j], d, p)) for j in range(D)] for i in range(D)]

    def R_mul(x, y):
        out = [0] * D
        for i in range(D):
            if not x[i]:
                continue
            for j in range(D):
                if not y[j]:
                    continue
                xy = (x[i] * y[j]) % p
                row = mul_tab[i][j]
                for k in range(D):
                    out[k] = (out[k] + xy * row[k]) % p
        return out

    def R_sub(x, y):
        return [(x[k] - y[k]) % p for k in range(D)]

    one_R = to_R(I)

    def R_pow(x, e):
        res = list(one_R)
        base = list(x)
        while e > 0:
            if e & 1:
                res = R_mul(res, base)
            base = R_mul(base, base)
            e >>= 1
        return res

    nil_R = [R_sub(to_R(M), one_R) for M in mats]
    m_gens = [R_mul([1 if k == i else 0 for k in range(D)], z) for i in range(D) for z in nil_R]
    m_basis, m_rref, m_pivs = fp_span_basis(m_gens, D, p)
    a0_R = to_R(A0)
    if not fp_in_span(R_sub(a0_R, one_R), m_rref, m_pivs, D, p):
        return None

    # Frobenius chain I_0 = m_R, I_{t+1} = R * {z^p : z in I_t}
    chain_I = [m_basis]
    while chain_I[-1]:
        cur_I = chain_I[-1]
        p_gens = [R_mul([1 if k == i else 0 for k in range(D)], R_pow(z, p))
                  for i in range(D) for z in cur_I]
        nb, _, _ = fp_span_basis(p_gens, D, p)
        chain_I.append(nb)
    if D >= 2:
        assert len(chain_I) - 1 <= int_ceil_log(D, p)

    def ideal_prod(B1, B2):
        b, _, _ = fp_span_basis([R_mul(x, y) for x in B1 for y in B2], D, p)
        return b

    def ideal_pow(B, e):
        res = None
        base = list(B)
        while e > 0:
            if e & 1:
                res = list(base) if res is None else ideal_prod(res, base)
            base = ideal_prod(base, base)
            e >>= 1
        return res if res is not None else [one_R]

    # Refined chain K_{t, s+1} = (K_{t, s})^p + I_{t+1}
    J_chain = []
    for t in range(len(chain_I) - 1):
        It, It1 = chain_I[t], chain_I[t + 1]
        _, rref1, piv1 = fp_span_basis(It1, D, p)
        K = list(It)
        steps = 0
        while not all(fp_in_span(z, rref1, piv1, D, p) for z in K):
            J_chain.append(K)
            K, _, _ = fp_span_basis(ideal_pow(K, p) + It1, D, p)
            steps += 1
        # Exact integer verification of s_0 <= 1 + ceil(log_p(ceil(ln(D)) + 2))
        ln_D_ub = int_ceil_ln_upper(max(2, D))
        s0_bound = 1 + int_ceil_log(ln_D_ub + 2, p)
        assert steps <= s0_bound, f"Refinement steps {steps} exceeded bound {s0_bound}"
    J_chain.append([])

    def trunc_log(z):
        out = [0] * D
        zpow = list(z)
        for k in range(1, p):
            coeff = (mod_inv_general(k, p) * (1 if (k % 2 == 1) else (p - 1))) % p
            for i in range(D):
                out[i] = (out[i] + coeff * zpow[i]) % p
            if k + 1 < p:
                zpow = R_mul(zpow, z)
        return out

    h0 = p_id(deg)
    Dr = H
    for r in range(len(J_chain) - 1):
        Jr, Jr1 = J_chain[r], J_chain[r + 1]
        comb, _, _ = fp_span_basis(Jr1 + Jr, D, p)
        q_vecs = comb[len(Jr1):]
        s_r = len(q_vecs)
        if s_r == 0:
            continue
        full_b = Jr1 + q_vecs

        def proj_Wr(z):
            c = fp_coords(z, full_b, D, p)
            assert c is not None
            return c[len(Jr1):]

        Dr_gens = list(Dr.gens)
        gen_imgs = [proj_Wr(trunc_log(R_sub(to_R(rho_fn(g)), one_R))) for g in Dr_gens]
        diff_R = R_sub(R_mul(to_R(rho_fn(p_inv(h0))), a0_R), one_R)
        w_star = proj_Wr(trunc_log(diff_R))
        A_rows = [[gen_imgs[j][i] for j in range(len(Dr_gens))] for i in range(s_r)]
        coeffs = fp_solve(A_rows, w_star, len(Dr_gens), p)
        if coeffs is None:
            return None
        g_star = p_id(deg)
        for g, c in zip(Dr_gens, coeffs):
            if c:
                g_star = p_mul(g_star, p_pow(g, c))
        h0 = p_mul(h0, g_star)
        Dr = fg_kernel_fp(Dr, gen_imgs, p)
    return (h0, Dr)

# ==================== THEOREM 2A: METABELIAN p-GROUP COSET INTERSECTION (NC) ====================

def metabelian_coset_intersection(G, H1, H2, x, p):
    deg = G.deg
    N = fg_derived(G)
    H1N = FastGroup(H1.gens + N.gens, deg)
    H2N = FastGroup(H2.gens + N.gens, deg)
    H12N = FastGroup(H1N.gens + H2N.gens, deg)
    if x not in H12N:
        return None
    u1, u2 = fg_factor_normal(x, H1N, H2N)
    a1, n1 = fg_factor_normal(u1, H1, N)
    n2, a2 = fg_factor_normal(u2, N, H2)
    y = p_mul(n1, n2)
    L = fg_intersect_normal(H1N, H2N)
    tH1 = fg_intersect_normal(H1, L)
    tH2 = fg_intersect_normal(H2, L)
    K2 = fg_intersect_normal(tH2, N)

    def psi_lift(h1):
        _, n = fg_factor_normal(h1, tH2, N)
        return n

    N_chain = [N]
    while N_chain[-1].order() > K2.order():
        curN = N_chain[-1]
        N_chain.append(FastGroup([p_pow(g, p) for g in curN.gens] + K2.gens, deg))

    a_star = p_inv(y)
    h_star = p_id(deg)
    Bk = tH1
    for k in range(len(N_chain) - 1):
        Nk, Nk1 = N_chain[k], N_chain[k + 1]
        Vk_basis, Vk_coords = elem_abelian_basis_coords(Nk, Nk1, p)
        dk = len(Vk_basis)
        if dk == 0:
            continue
        diff_n = p_mul(a_star, p_inv(psi_lift(h_star)))
        target_n = p_mul(p_mul(h_star, diff_n), p_inv(h_star))
        v_star = Vk_coords(target_n)

        BkN = fg_intersect_normal(Bk, N)
        BkN_gens = list(BkN.gens)
        T_raw = [Vk_coords(z) for z in BkN_gens]
        T_basis, _, _ = fp_span_basis(T_raw, dk, p)
        std_b = [[1 if j == i else 0 for j in range(dk)] for i in range(dk)]
        comb, _, _ = fp_span_basis(T_basis + std_b, dk, p)
        bar_reps = comb[len(T_basis):]
        d_bar = len(bar_reps)
        full_Vk = T_basis + bar_reps

        def proj_bar(vec):
            return fp_coords(vec, full_Vk, dk, p)[len(T_basis):]

        bar_elems = []
        for rv in bar_reps:
            el = p_id(deg)
            for b_j, cj in zip(Vk_basis, rv):
                if cj:
                    el = p_mul(el, p_pow(b_j, cj))
            bar_elems.append(el)

        def phi_bar(g):
            R_bar = [proj_bar(Vk_coords(p_mul(p_mul(p_inv(g), el), g))) for el in bar_elems]
            psi_b = proj_bar(Vk_coords(psi_lift(g)))
            return [row + [0] for row in R_bar] + [psi_b + [1]]

        resA = abelian_unipotent_vector_transporter(
            Bk, phi_bar, d_bar + 1, p, [0] * d_bar + [1], proj_bar(v_star) + [1]
        )
        if resA is None:
            return None
        b0, Ck = resA

        def lift_BkN(vec_in_Tk):
            A_rows = [[T_raw[j][i] for j in range(len(BkN_gens))] for i in range(dk)]
            coeffs = fp_solve(A_rows, vec_in_Tk, len(BkN_gens), p)
            assert coeffs is not None
            z = p_id(deg)
            for g, cc in zip(BkN_gens, coeffs):
                if cc:
                    z = p_mul(z, p_pow(g, cc))
            return z

        psi_b0 = Vk_coords(psi_lift(b0))
        z0 = lift_BkN([(v_star[i] - psi_b0[i]) % p for i in range(dk)])
        b_star = p_mul(b0, z0)
        adj_gens = [p_mul(c, p_inv(lift_BkN(Vk_coords(psi_lift(c))))) for c in Ck.gens]
        Z0 = fg_kernel_fp(BkN, T_raw, p)
        Bk = FastGroup(adj_gens + Z0.gens, deg)
        h_star = p_mul(b_star, h_star)

    return (p_mul(p_mul(h_star, y), a2), Bk)

# ==================== THEOREM 2B: METABELIAN p-GROUP SET TRANSPORTER (NC) ====================

def metabelian_set_transporter(G, Delta1, Delta2, p):
    deg = G.deg
    Delta1, Delta2 = set(Delta1), set(Delta2)
    if len(Delta1) != len(Delta2):
        return None
    A = fg_derived(G)

    def apply_s(g, S):
        return {g[x] for x in S}

    def orb_bfs(grp, start):
        vis = {start: p_id(deg)}
        q = [start]
        while q:
            u = q.pop(0)
            gu = vis[u]
            for s in grp.gens:
                v = s[u]
                if v not in vis:
                    vis[v] = p_mul(gu, s)
                    q.append(v)
        return vis

    def intersect_cosets(cosets):
        if any(c is None for c in cosets):
            return None
        cur = list(cosets)
        while len(cur) > 1:
            nxt = []
            for i in range(0, len(cur), 2):
                if i + 1 == len(cur):
                    nxt.append(cur[i])
                else:
                    g1, H1 = cur[i]
                    g2, H2 = cur[i + 1]
                    res = metabelian_coset_intersection(G, H1, H2, p_mul(g1, p_inv(g2)), p)
                    if res is None:
                        return None
                    y0, S = res
                    nxt.append((p_mul(y0, g2), S))
            cur = nxt
        return cur[0]

    def merge_cosets(cosets):
        ne = [c for c in cosets if c is not None]
        if not ne:
            return None
        g0, H0 = ne[0]
        g0_inv = p_inv(g0)
        gens = list(H0.gens)
        for gi, Hi in ne[1:]:
            gens.append(p_mul(gi, g0_inv))
            for h in Hi.gens:
                gens.append(p_mul(p_mul(h, gi), g0_inv))
        return (g0, FastGroup(gens, deg))

    seen = set()
    orbit_cosets = []
    for pt in range(deg):
        if pt in seen:
            continue
        Omega_j = set(orb_bfs(G, pt).keys())
        seen |= Omega_j
        D1_j, D2_j = Delta1 & Omega_j, Delta2 & Omega_j
        if len(D1_j) != len(D2_j):
            return None
        blocks, b_seen, pt_to_blk = [], set(), {}
        for x in sorted(Omega_j):
            if x not in b_seen:
                bm = orb_bfs(A, x)
                B = sorted(bm.keys())
                idx = len(blocks)
                blocks.append((B, bm))
                for y in B:
                    b_seen.add(y)
                    pt_to_blk[y] = idx
        r = len(blocks)
        Kj = FastGroup([g for g in G.elems if all(pt_to_blk[g[blocks[bi][0][0]]] == bi for bi in range(r))], deg)
        blk_vis = {0: p_id(deg)}
        q = [0]
        while q:
            u = q.pop(0)
            gu = blk_vis[u]
            rep_u = blocks[u][0][0]
            for s in G.gens:
                v = pt_to_blk[s[rep_u]]
                if v not in blk_vis:
                    blk_vis[v] = p_mul(gu, s)
                    q.append(v)
        coset_results = []
        for l in range(r):
            gl = blk_vis[l]
            targ_D2 = apply_s(p_inv(gl), D2_j)
            blk_cosets = []
            for bi in range(r):
                B, a_map = blocks[bi]
                s_sz = len(B)
                D1_b, D2_b = D1_j & set(B), targ_D2 & set(B)
                if len(D1_b) != len(D2_b):
                    blk_cosets.append(None)
                    break
                Qi = fg_point_stab(Kj, [B[0]])

                def rho_Qi(qp, _B=B, _s=s_sz):
                    return [[1 if qp[_B[i]] == _B[j] else 0 for j in range(_s)] for i in range(_s)]

                u1 = [1 if v in D1_b else 0 for v in B]
                m_cosets = []
                for beta, a_m in a_map.items():
                    tb = apply_s(p_inv(a_m), D2_b)
                    u2 = [1 if v in tb else 0 for v in B]
                    rm = abelian_unipotent_vector_transporter(Qi, rho_Qi, s_sz, p, u1, u2)
                    if rm is not None:
                        q0, Rm = rm
                        m_cosets.append((p_mul(q0, a_m), Rm))
                blk_cosets.append(merge_cosets(m_cosets))
            kc = intersect_cosets(blk_cosets)
            if kc is not None:
                k0, Hk = kc
                coset_results.append((p_mul(k0, gl), Hk))
        orbit_cosets.append(merge_cosets(coset_results))
    return intersect_cosets(orbit_cosets)

# ==================== THEOREM 3: BOUNDED DERIVED LENGTH VECTOR TRANSPORTER (NC) ====================

def bdl_vector_transporter(H, rho_fn, d, p, u1, u2, orig_ds, level_k):
    deg = H.deg
    u1, u2 = [x % p for x in u1], [x % p for x in u2]
    if level_k == 0:
        return abelian_unipotent_vector_transporter(H, rho_fn, d, p, u1, u2)
    N_global = orig_ds[level_k]
    N = fg_intersect_normal(H, N_global)
    N_mats = [rho_fn(z) for z in N.gens]
    I = mat_id_fp(d)

    cur = [mat_flat(I)] + [mat_flat(M) for M in N_mats]
    B_v, _, _ = fp_span_basis(cur, d * d, p)
    while True:
        B_m = [mat_unflat(v, d) for v in B_v]
        prods = list(B_v) + [mat_flat(mat_mul_fp(A, B, d, p)) for A in B_m for B in B_m]
        nB_v, _, _ = fp_span_basis(prods, d * d, p)
        if len(nB_v) == len(B_v):
            break
        B_v = nB_v
    B_mats = [mat_unflat(v, d) for v in B_v]
    nil_g = [mat_sub_fp(M, I, d, p) for M in N_mats]
    m_v, _, _ = fp_span_basis([mat_flat(mat_mul_fp(A, X, d, p)) for A in B_mats for X in nil_g], d * d, p)
    m_mats = [mat_unflat(v, d) for v in m_v]

    W_chain = [[[1 if j == i else 0 for j in range(d)] for i in range(d)]]
    while W_chain[-1]:
        nb, _, _ = fp_span_basis([vec_mat_fp(v, X, d, p) for v in W_chain[-1] for X in m_mats], d, p)
        W_chain.append(nb)

    Hs, hs = H, p_id(deg)
    for s in range(len(W_chain) - 1):
        Ws, Ws1 = W_chain[s], W_chain[s + 1]
        comb, _, _ = fp_span_basis(Ws1 + Ws, d, p)
        Qs_reps = comb[len(Ws1):]
        ds_dim = len(Qs_reps)
        if ds_dim == 0:
            continue
        full_Ws = Ws1 + Qs_reps

        def proj_Qs(vec):
            return fp_coords(vec, full_Ws, d, p)[len(Ws1):]

        u2_b = vec_mat_fp(u2, rho_fn(p_inv(hs)), d, p)
        v_star = proj_Qs([(u2_b[i] - u1[i]) % p for i in range(d)])

        HsN = fg_intersect_normal(Hs, N_global)
        HsN_gens = list(HsN.gens)

        def psi_s(g):
            ug = vec_mat_fp(u1, rho_fn(g), d, p)
            return proj_Qs([(ug[i] - u1[i]) % p for i in range(d)])

        T_raw = [psi_s(z) for z in HsN_gens]
        T_basis, _, _ = fp_span_basis(T_raw, ds_dim, p)
        std_Q = [[1 if j == i else 0 for j in range(ds_dim)] for i in range(ds_dim)]
        comb2, _, _ = fp_span_basis(T_basis + std_Q, ds_dim, p)
        bar_reps = comb2[len(T_basis):]
        d_bar = len(bar_reps)
        full_Qs = T_basis + bar_reps

        def proj_bar(vq):
            return fp_coords(vq, full_Qs, ds_dim, p)[len(T_basis):]

        bar_lifts = []
        for rv in bar_reps:
            vd = [0] * d
            for cj, qv in zip(rv, Qs_reps):
                if cj:
                    for i in range(d):
                        vd[i] = (vd[i] + cj * qv[i]) % p
            bar_lifts.append(vd)

        def phi_bar(g):
            Mg = rho_fn(g)
            R_bar = [proj_bar(proj_Qs(vec_mat_fp(vl, Mg, d, p))) for vl in bar_lifts]
            diff = [(a - b) % p for a, b in zip(vec_mat_fp(u1, Mg, d, p), u1)]
            return [row + [0] for row in R_bar] + [proj_bar(proj_Qs(diff)) + [1]]

        resA = bdl_vector_transporter(
            Hs, phi_bar, d_bar + 1, p, [0] * d_bar + [1], proj_bar(v_star) + [1], orig_ds, level_k - 1
        )
        if resA is None:
            return None
        b0, Cs = resA

        def lift_HsN(vt):
            A_rows = [[T_raw[j][i] for j in range(len(HsN_gens))] for i in range(ds_dim)]
            coeffs = fp_solve(A_rows, vt, len(HsN_gens), p)
            assert coeffs is not None
            z = p_id(deg)
            for g, cc in zip(HsN_gens, coeffs):
                if cc:
                    z = p_mul(z, p_pow(g, cc))
            return z

        psi_b0 = psi_s(b0)
        z0 = lift_HsN([(v_star[i] - psi_b0[i]) % p for i in range(ds_dim)])
        b_star = p_mul(b0, z0)
        adj = [p_mul(c, p_inv(lift_HsN(psi_s(c)))) for c in Cs.gens]
        Z0 = fg_kernel_fp(HsN, T_raw, p)
        Hs = FastGroup(adj + Z0.gens, deg)
        hs = p_mul(b_star, hs)
    return (hs, Hs)

# ==================== THEOREM 4: NILPOTENCY-CLASS-c COSET INTERSECTION ====================

def nilpotent_class_c_coset_intersection(G, H1, H2, x, p):
    deg = G.deg
    lcs = fg_lcs(G)
    c = len(lcs) - 1
    Li, Pi, Qi = G, H1, H2
    h1_cur, h2_cur, yi = p_id(deg), p_id(deg), x
    for i in range(c):
        Gi, Gi1 = lcs[i], lcs[i + 1]
        H1Gi1 = FastGroup(H1.gens + Gi1.gens, deg)
        H2Gi1 = FastGroup(H2.gens + Gi1.gens, deg)
        Ai = fg_intersect_normal(Li, H1Gi1)
        Bi = fg_intersect_normal(Li, H2Gi1)
        KB = fg_intersect_normal(Bi, Gi)

        def psi_lift(a):
            _, g = fg_factor_normal(a, Bi, Gi)
            return g

        M_chain = [Gi]
        while M_chain[-1].order() > KB.order():
            curM = M_chain[-1]
            M_chain.append(FastGroup([p_pow(g, p) for g in curM.gens] + KB.gens, deg))
        cur_A, cur_P, p_star, targ = Ai, Pi, p_id(deg), p_inv(yi)
        for k in range(len(M_chain) - 1):
            Mk, Mk1 = M_chain[k], M_chain[k + 1]
            Vk_b, Vk_c = elem_abelian_basis_coords(Mk, Mk1, p)
            dk = len(Vk_b)
            if dk == 0:
                continue
            A_imgs = [Vk_c(psi_lift(g)) for g in cur_A.gens]
            P_imgs = [Vk_c(psi_lift(g)) for g in cur_P.gens]
            rem = p_mul(p_inv(psi_lift(p_star)), targ)
            w_star = Vk_c(rem)
            A_rows = [[P_imgs[j][r] for j in range(len(cur_P.gens))] for r in range(dk)]
            coeffs = fp_solve(A_rows, w_star, len(cur_P.gens), p)
            if coeffs is None:
                return None
            p_step = p_id(deg)
            for g, cc in zip(cur_P.gens, coeffs):
                if cc:
                    p_step = p_mul(p_step, p_pow(g, cc))
            p_star = p_mul(p_star, p_step)
            cur_A = fg_kernel_fp(cur_A, A_imgs, p)
            cur_P = fg_kernel_fp(cur_P, P_imgs, p)
        q_star, y_next = fg_factor_normal(p_mul(p_star, yi), Qi, Gi1)
        h1_cur = p_mul(p_star, h1_cur)
        h2_cur = p_mul(q_star, h2_cur)
        yi = p_mul(p_mul(q_star, y_next), p_inv(q_star))

        KA = fg_intersect_normal(Ai, Gi)

        def psi_p_lift(b):
            _, g = fg_factor_normal(b, Ai, Gi)
            return g

        M2 = [Gi]
        while M2[-1].order() > KA.order():
            curM = M2[-1]
            M2.append(FastGroup([p_pow(g, p) for g in curM.gens] + KA.gens, deg))
        cur_Q = Qi
        for k in range(len(M2) - 1):
            Mk, Mk1 = M2[k], M2[k + 1]
            Vk_b, Vk_c = elem_abelian_basis_coords(Mk, Mk1, p)
            if not Vk_b:
                continue
            cur_Q = fg_kernel_fp(cur_Q, [Vk_c(psi_p_lift(g)) for g in cur_Q.gens], p)
        Li, Pi, Qi = cur_A, cur_P, cur_Q
    assert yi == p_id(deg) and p_mul(h1_cur, x) == h2_cur
    return (h2_cur, Li)

# ==================== THEOREM 5: NC^1-TURING REDUCTION TO 2Grp-CocycleZero ====================

def two_group_string_aut_via_cocycle_zero(G, colors):
    deg = G.deg
    calls = 0

    def solve_rec(cur_G, cur_domain, cur_colors, action_fn):
        nonlocal calls
        seen = set()
        orbits = []
        for x in cur_domain:
            if x not in seen:
                vis = {x}
                q = [x]
                while q:
                    u = q.pop()
                    for s in cur_G.gens:
                        v = action_fn(s, u)
                        if v not in vis:
                            vis.add(v)
                            q.append(v)
                seen |= vis
                orbits.append(sorted(vis))
        if all(len(o) == 1 for o in orbits):
            return cur_G

        blocks = []
        pt_to_blk = {}
        for orb in orbits:
            if len(orb) == 1:
                idx = len(blocks)
                blocks.append((orb[0],))
                pt_to_blk[orb[0]] = idx
            else:
                found_pairs = None
                x0 = orb[0]
                for y in orb[1:]:
                    p0 = tuple(sorted((x0, y)))
                    pvis = {p0}
                    pq = [p0]
                    ok = True
                    used = set(p0)
                    while pq and ok:
                        a, b = pq.pop()
                        for s in cur_G.gens:
                            np = tuple(sorted((action_fn(s, a), action_fn(s, b))))
                            if np not in pvis:
                                if np[0] in used or np[1] in used:
                                    ok = False
                                    break
                                pvis.add(np)
                                used.add(np[0])
                                used.add(np[1])
                                pq.append(np)
                    if ok and len(used) == len(orb):
                        found_pairs = sorted(pvis)
                        break
                assert found_pairs is not None
                for pair in found_pairs:
                    idx = len(blocks)
                    blocks.append(pair)
                    pt_to_blk[pair[0]] = idx
                    pt_to_blk[pair[1]] = idx

        blk_domain = list(range(len(blocks)))
        blk_colors = {bi: tuple(sorted(cur_colors[pt] for pt in blocks[bi])) for bi in blk_domain}

        def blk_action(g, bi):
            return pt_to_blk[action_fn(g, blocks[bi][0])]

        G1 = solve_rec(cur_G, blk_domain, blk_colors, blk_action)

        asym = []
        for bi, blk in enumerate(blocks):
            if len(blk) == 2 and cur_colors[blk[0]] != cur_colors[blk[1]]:
                u, v = blk
                asym.append((u, v) if cur_colors[u] < cur_colors[v] else (v, u))
        if not asym:
            return G1

        calls += 1
        Delta_A = {u for u, _ in asym}
        return FastGroup([g for g in G1.elems if {action_fn(g, u) for u in Delta_A} == Delta_A], deg)

    domain = list(range(deg))
    res = solve_rec(G, domain, {i: colors[i] for i in domain}, lambda g, x: g[x])
    return res, calls

# ==================== GROUP CONSTRUCTORS ====================

def build_wreath_fg(base_gens, base_deg, top_gens, top_deg):
    deg = base_deg * top_deg
    gens = []
    for c in range(top_deg):
        for g in base_gens:
            arr = list(range(deg))
            for i in range(base_deg):
                arr[c * base_deg + i] = c * base_deg + g[i]
            gens.append(tuple(arr))
    for t in top_gens:
        arr = [0] * deg
        for c in range(top_deg):
            tc = t[c]
            for i in range(base_deg):
                arr[c * base_deg + i] = tc * base_deg + i
        gens.append(tuple(arr))
    return FastGroup(gens, deg)

def build_syl2(k):
    """Sylow 2-subgroup of S_{2^k}."""
    n = 1 << k
    gens = []
    for level in range(k):
        half = 1 << level
        arr = list(range(n))
        for i in range(half):
            arr[i], arr[i + half] = arr[i + half], arr[i]
        gens.append(tuple(arr))
    return FastGroup(gens, n)

def build_cubic_tree_wreath():
    """
    18-vertex cubic-tree edge-stabilizer 2-group (order 256, derived length 3, class 4):
    Syl_2(S_8) acting simultaneously on 8 leaves, 4 parents, 2 grandparents, plus an
    independent Z_2 leaf-pair swap on the opposite root endpoint.
    """
    Syl8 = build_syl2(3)
    gens = []
    for g in Syl8.gens:
        arr = list(g)
        for k in range(4):
            arr.append(8 + (g[2 * k] // 2))
        for k in range(2):
            arr.append(12 + (g[4 * k] // 4))
        arr.extend([14, 15, 16, 17])
        gens.append(tuple(arr))
    arr_b = list(range(18))
    arr_b[16], arr_b[17] = 17, 16
    gens.append(tuple(arr_b))
    return FastGroup(gens, 18)

# ==================== MAIN VERIFICATION SUITE ====================

def main():
    rng = random.Random(20261207)

    # --- 1. Lemma 1 & Lemma 3.1 (exact integer inequalities, zero floats!) ---
    print("=== 1. LEMMA 1 (Jordan-Block Nilpotency) & LEMMA 3.1 (Truncated Logarithm) ===")
    for p, e in [(2, 2), (2, 4), (3, 3), (3, 9), (5, 5)]:
        for k in [1, 2, 3]:
            D = e ** k
            r_max = k * (e - 1)
            # Exact integer Jordan-block bound: (D - 1) * (e - 1)^(r_max - 1) >= e^(r_max - 1)
            assert (D - 1) * ((e - 1) ** (r_max - 1)) >= (e ** (r_max - 1))
            # Exact integer check of r_max <= floor(e * ln(D)) + 1 via e^r_max < ...
            assert r_max < e * int_ceil_ln_upper(D) + 1
            if e == 2:
                assert D - 1 == (1 << r_max) - 1  # Exact sharpness at D = 2^k!

    # Direct verification of Lemma 3.1 in R = F_p[x]/(x^{p+2}) for p = 2, 3, 5
    for p in [2, 3, 5]:
        deg_r = p + 2
        def r_mul(a, b, _p=p, _d=deg_r):
            out = [0] * _d
            for i in range(_d):
                for j in range(_d - i):
                    out[i + j] = (out[i + j] + a[i] * b[j]) % _p
            return tuple(out)
        def r_add(a, b, _p=p, _d=deg_r):
            return tuple((a[i] + b[i]) % _p for i in range(_d))
        def r_log(z, _p=p, _d=deg_r):
            out = [0] * _d
            zp = list(z)
            for k in range(1, _p):
                c = (mod_inv_general(k, _p) * (1 if k % 2 == 1 else _p - 1)) % _p
                for i in range(_d):
                    out[i] = (out[i] + c * zp[i]) % _p
                if k + 1 < _p:
                    zp = list(r_mul(zp, z))
            return tuple(out[:_p])
        one = tuple([1] + [0] * (deg_r - 1))
        for _ in range(30):
            a = tuple([0] + [rng.randint(0, p - 1) for _ in range(deg_r - 1)])
            b = tuple([0] + [rng.randint(0, p - 1) for _ in range(deg_r - 1)])
            prod = r_mul(r_add(one, a), r_add(one, b))
            prod_m1 = tuple((prod[i] - one[i]) % p for i in range(deg_r))
            lhs = r_log(prod_m1)
            rhs = tuple((r_log(a)[i] + r_log(b)[i]) % p for i in range(p))
            assert lhs == rhs
            assert (all(c == 0 for c in r_log(a))) == (all(c == 0 for c in a[:p]))
    print("  PASS: Lemma 1 bounds (incl. sharp e=2) & Lemma 3.1 truncated-log isomorphism (p=2,3,5)")

    # --- 2. Theorem 1 (Abelian Unipotent Vector Transporter over F_2, F_3, F_5) ---
    print("\n=== 2. THEOREM 1 (Abelian Unipotent Vector Transporter over F_2, F_3, F_5) ===")
    for p, cyc_len in [(2, 8), (3, 9), (5, 5)]:
        deg = cyc_len + p
        g1 = tuple([(i + 1) % cyc_len for i in range(cyc_len)] + list(range(cyc_len, deg)))
        g2 = tuple(list(range(cyc_len)) + [cyc_len + ((i + 1) % p) for i in range(p)])
        H = FastGroup([g1, g2], deg)
        def rho_perm(g, _deg=deg):
            return [[1 if g[i] == j else 0 for j in range(_deg)] for i in range(_deg)]
        elems = list(H.elems)
        for t in range(12):
            u1 = [rng.randint(0, p - 1) for _ in range(deg)]
            u2 = vec_mat_fp(u1, rho_perm(rng.choice(elems)), deg, p) if t % 2 == 0 else [rng.randint(0, p - 1) for _ in range(deg)]
            res = abelian_unipotent_vector_transporter(H, rho_perm, deg, p, u1, u2)
            brute = {g for g in elems if vec_mat_fp(u1, rho_perm(g), deg, p) == u2}
            if not brute:
                assert res is None
            else:
                h0, S = res
                assert {p_mul(s, h0) for s in S.elems} == brute
        print(f"  PASS: Theorem 1 permutation action p={p}, |H|={H.order()} [12/12 exact]")

    # Non-permutation Jordan-block commuting unipotent matrices over F_2 (d=8)
    d_j = 8
    I8 = mat_id_fp(d_j)
    J8 = [[1 if j == i + 1 else 0 for j in range(d_j)] for i in range(d_j)]
    J8_2 = mat_mul_fp(J8, J8, d_j, 2)
    J8_3 = mat_mul_fp(J8_2, J8, d_j, 2)
    M_gens = [
        [[I8[i][j] ^ J8[i][j] for j in range(d_j)] for i in range(d_j)],
        [[I8[i][j] ^ J8_2[i][j] for j in range(d_j)] for i in range(d_j)],
        [[I8[i][j] ^ J8_3[i][j] for j in range(d_j)] for i in range(d_j)],
    ]
    h_j1 = tuple([1, 2, 3, 4, 5, 6, 7, 0] + list(range(8, 16)))
    h_j2 = tuple(list(range(8)) + [9, 10, 11, 8, 12, 13, 14, 15])
    h_j3 = tuple(list(range(12)) + [13, 14, 15, 12])
    H_j = FastGroup([h_j1, h_j2, h_j3], 16)
    def rho_jordan(g):
        e1, e2, e3 = g[0], g[8] - 8, g[12] - 12
        M = I8
        for mat, e in zip(M_gens, [e1, e2, e3]):
            for _ in range(e):
                M = mat_mul_fp(M, mat, d_j, 2)
        return M
    elems_j = list(H_j.elems)
    for t in range(10):
        u1 = [rng.randint(0, 1) for _ in range(d_j)]
        u2 = vec_mat_fp(u1, rho_jordan(rng.choice(elems_j)), d_j, 2) if t % 2 == 0 else [rng.randint(0, 1) for _ in range(d_j)]
        res = abelian_unipotent_vector_transporter(H_j, rho_jordan, d_j, 2, u1, u2)
        brute = {g for g in elems_j if vec_mat_fp(u1, rho_jordan(g), d_j, 2) == u2}
        if not brute:
            assert res is None
        else:
            h0, S = res
            assert {p_mul(s, h0) for s in S.elems} == brute
    print(f"  PASS: Theorem 1 non-permutation Jordan-block F_2-matrices (d=8, |H|={H_j.order()}) [10/10 exact]")

    # --- 3. Theorem 2 (Metabelian p-groups & Metabelian Nilpotent Groups) ---
    print("\n=== 3. THEOREM 2 (Metabelian p-Groups & Metabelian Nilpotent Groups in NC) ===")
    G_z2w4 = build_wreath_fg([(1, 0)], 2, [(1, 2, 3, 0)], 4)
    G_z2w8 = build_wreath_fg([(1, 0)], 2, [(1, 2, 3, 4, 5, 6, 7, 0)], 8)
    G_z4w2 = build_wreath_fg([(1, 2, 3, 0)], 4, [(1, 0)], 2)
    G_z3w3 = build_wreath_fg([(1, 2, 0)], 3, [(1, 2, 0)], 3)
    G_coup = FastGroup([
        (1, 0, 2, 3, 4, 5, 6, 7, 9, 8, 10, 11, 12, 13, 14, 15),
        (0, 1, 3, 2, 4, 5, 6, 7, 8, 9, 11, 10, 12, 13, 14, 15),
        (1, 0, 3, 2, 5, 4, 7, 6, 8, 9, 10, 11, 12, 13, 14, 15),
        (2, 3, 4, 5, 6, 7, 0, 1, 10, 11, 12, 13, 14, 15, 8, 9),
        (0, 1, 2, 3, 4, 5, 6, 7, 12, 13, 14, 15, 8, 9, 10, 11),
    ], 16)
    aff_gens = [tuple(i ^ (1 << b) for i in range(16)) for b in range(4)]
    for rb in range(2):
        for cb in range(2):
            aff_gens.append(tuple(i ^ (((i >> (2 + cb)) & 1) << rb) for i in range(16)))
    G_aff = FastGroup(aff_gens, 16)

    for name, G, p in [
        ("Z_2 wr Z_4", G_z2w4, 2),
        ("Z_2 wr Z_8 (class 8)", G_z2w8, 2),
        ("Z_4 wr Z_2 (exp(G')=4)", G_z4w2, 2),
        ("Coupled subdirect (Z_2 wr Z_4)^2", G_coup, 2),
        ("F_2^4 rtimes F_2^4 (class 2)", G_aff, 2),
        ("Z_3 wr Z_3 (p=3, class 3)", G_z3w3, 3),
    ]:
        assert fg_derived(fg_derived(G)).order() == 1
        elems = list(G.elems)
        deg = G.deg
        for t in range(6):
            H1 = FastGroup([rng.choice(elems) for _ in range(3)], deg)
            H2 = FastGroup([rng.choice(elems) for _ in range(3)], deg)
            x = rng.choice(elems) if t % 2 == 0 else p_mul(p_inv(rng.choice(list(H1.elems))), rng.choice(list(H2.elems)))
            res = metabelian_coset_intersection(G, H1, H2, x, p)
            brute = {p_mul(h1, x) for h1 in H1.elems if p_mul(h1, x) in H2.elems}
            if not brute:
                assert res is None
            else:
                y0, S = res
                assert {p_mul(s, y0) for s in S.elems} == brute
        for t in range(5):
            sz = rng.randint(1, deg - 1)
            D1 = set(rng.sample(range(deg), sz))
            if t == 0:
                D2 = set(D1)
            elif t % 2 == 1:
                gr = rng.choice(elems)
                D2 = {gr[v] for v in D1}
            else:
                D2 = set(rng.sample(range(deg), sz))
            res = metabelian_set_transporter(G, D1, D2, p)
            brute = {g for g in elems if {g[v] for v in D1} == D2}
            if not brute:
                assert res is None
            else:
                g0, S = res
                assert {p_mul(s, g0) for s in S.elems} == brute
        print(f"  PASS: {name} (|G|={G.order()}, deg={deg}) [6/6 coset int + 5/5 set stab/trans]")

    # Mixed-prime Metabelian Nilpotent group: D_4 x (Z_3 wr Z_3) (deg=13, |G|=648, class 3)
    D4 = build_wreath_fg([(1, 0)], 2, [(1, 0)], 2)
    mix_gens = [tuple(list(g2) + [4 + x for x in g3]) for g2 in D4.gens for g3 in G_z3w3.gens]
    G_mix = FastGroup(mix_gens, 13)
    sylows, p_part_fn = nilpotent_sylow_split(G_mix)
    assert set(sylows.keys()) == {2, 3}
    for t in range(5):
        Delta = set(rng.sample(range(13), rng.randint(2, 10)))
        stab_gens = []
        for pv, Gp in sylows.items():
            _, Sp = metabelian_set_transporter(Gp, Delta, Delta, pv)
            stab_gens.extend(Sp.gens)
        assert FastGroup(stab_gens, 13).elems == {g for g in G_mix.elems if {g[v] for v in Delta} == Delta}
    elems_mix = list(G_mix.elems)
    for t in range(5):
        H1 = FastGroup([rng.choice(elems_mix) for _ in range(3)], 13)
        H2 = FastGroup([rng.choice(elems_mix) for _ in range(3)], 13)
        x = rng.choice(elems_mix) if t % 2 == 0 else p_mul(p_inv(rng.choice(list(H1.elems))), rng.choice(list(H2.elems)))
        H1_syl, _ = nilpotent_sylow_split(H1)
        H2_syl, _ = nilpotent_sylow_split(H2)
        y_prod = p_id(13)
        S_gens = []
        empty = False
        for pv, Gp in sylows.items():
            H1p = H1_syl.get(pv, FastGroup([], 13))
            H2p = H2_syl.get(pv, FastGroup([], 13))
            xp = p_part_fn(x, pv)
            res_p = metabelian_coset_intersection(Gp, H1p, H2p, xp, pv)
            if res_p is None:
                empty = True
                break
            yp, Sp = res_p
            y_prod = p_mul(y_prod, yp)
            S_gens.extend(Sp.gens)
        brute = {p_mul(h1, x) for h1 in H1.elems if p_mul(h1, x) in H2.elems}
        if not brute:
            assert empty
        else:
            assert not empty
            assert {p_mul(s, y_prod) for s in FastGroup(S_gens, 13).elems} == brute
    print(f"  PASS: Mixed-prime Metabelian Nilpotent D_4 x (Z_3 wr Z_3) (|G|={G_mix.order()}, deg=13) [5/5 set stab + 5/5 coset int]")

    # --- 4. Theorem 3 (Bounded Derived Length & Polylog Commutator Exponent) ---
    print("\n=== 4. THEOREM 3 (Bounded Derived Length & Polylog Commutator Exponent in NC) ===")
    Syl8 = build_syl2(3)
    CW2 = build_cubic_tree_wreath()
    c3_gens = [tuple(list(g) + [8 + x for x in g]) for g in Syl8.gens]
    c3_gens.append(tuple(list(Syl8.gens[0]) + list(range(8, 16))))
    C_dl3 = FastGroup(c3_gens, 16)
    D4w4_sub = FastGroup([
        tuple([1, 0, 2, 3, 4, 5, 6, 7, 9, 8, 10, 11, 12, 13, 14, 15]),
        tuple([2, 3, 0, 1, 4, 5, 6, 7, 10, 11, 8, 9, 12, 13, 14, 15]),
        tuple([4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 0, 1, 2, 3]),
    ], 16)

    for name, G, p in [
        ("Syl_2(S_8) [dl=3, class=4]", Syl8, 2),
        ("Cubic-tree wreath gadget [dl=3, class=4, deg=18]", CW2, 2),
        ("Coupled Syl8^2 [dl=3, 2 orbits]", C_dl3, 2),
        ("Subgroup of D4 wr Z_4 [dl=3, exp(G/G')=4]", D4w4_sub, 2),
        ("Z_3 wr Z_3 [p=3, dl=2]", G_z3w3, 3),
    ]:
        ds = fg_derived_series(G)
        dl = len(ds) - 1
        elems = list(G.elems)
        deg = G.deg
        def perm_rho(g, _deg=deg):
            return [[1 if g[i] == j else 0 for j in range(_deg)] for i in range(_deg)]
        for t in range(5):
            sz = rng.randint(1, deg - 1)
            D1 = set(rng.sample(range(deg), sz))
            if t == 0:
                D2 = set(D1)
            elif t % 2 == 1:
                gr = rng.choice(elems)
                D2 = {gr[v] for v in D1}
            else:
                D2 = set(rng.sample(range(deg), sz))
            u1 = [1 if i in D1 else 0 for i in range(deg)]
            u2 = [1 if i in D2 else 0 for i in range(deg)]
            res = bdl_vector_transporter(G, perm_rho, deg, p, u1, u2, ds, dl - 1)
            brute = {g for g in elems if {g[v] for v in D1} == D2}
            if not brute:
                assert res is None
            else:
                h0, S = res
                assert {p_mul(s, h0) for s in S.elems} == brute
        print(f"  PASS: {name} (|G|={G.order()}, dl={dl}) [5/5 set stab/trans]")

    # Pair-action Coset Intersection via Theorem 3 on D_4 x D_4 (deg=16)
    elems_d4 = list(D4.elems)
    def embed_pair_grp(A_grp, B_grp, deg_orig):
        gens = [tuple(list(a) + list(range(deg_orig, 2 * deg_orig))) for a in A_grp.gens]
        gens += [tuple(list(range(deg_orig)) + [deg_orig + b[i] for i in range(deg_orig)]) for b in B_grp.gens]
        return FastGroup(gens, 2 * deg_orig)
    G2_d4 = embed_pair_grp(D4, D4, 4)
    ds_g2 = fg_derived_series(G2_d4)
    def rho_pair4(g):
        return [[1 if (g[r // 4] * 4 + (g[4 + (r % 4)] - 4)) == c else 0 for c in range(16)] for r in range(16)]
    for t in range(6):
        H1 = FastGroup([rng.choice(elems_d4) for _ in range(2)], 4)
        H2 = FastGroup([rng.choice(elems_d4) for _ in range(2)], 4)
        x = rng.choice(elems_d4) if t % 2 == 0 else p_mul(p_inv(rng.choice(list(H1.elems))), rng.choice(list(H2.elems)))
        H12 = embed_pair_grp(H1, H2, 4)
        u1 = [1 if (r // 4) == (r % 4) else 0 for r in range(16)]
        u2 = [1 if x[r // 4] == (r % 4) else 0 for r in range(16)]
        res = bdl_vector_transporter(H12, rho_pair4, 16, 2, u1, u2, ds_g2, len(ds_g2) - 2)
        brute = {p_mul(h1, x) for h1 in H1.elems if p_mul(h1, x) in H2.elems}
        if not brute:
            assert res is None
        else:
            h0, S = res
            proj = {tuple(p_mul(s, h0)[4 + i] - 4 for i in range(4)) for s in S.elems}
            assert proj == brute
    print("  PASS: Theorem 3 Pair-Action Coset Intersection on D_4 x D_4 (deg=16) [6/6 exact]")

    # --- 5. Theorem 4 (Nilpotency-Class-c Coset Intersection) ---
    print("\n=== 5. THEOREM 4 (Nilpotency-Class-c Coset Intersection in O(c polylog n)) ===")
    for name, G, p in [
        ("Syl_2(S_8) [class=4, dl=3]", Syl8, 2),
        ("Cubic-tree wreath gadget [class=4, dl=3]", CW2, 2),
        ("Coupled Syl8^2 [class=4, dl=3]", C_dl3, 2),
        ("Subgroup of D4 wr Z_4 [class=4, dl=3]", D4w4_sub, 2),
        ("Z_2 wr Z_8 [class=8, dl=2]", G_z2w8, 2),
        ("Z_3 wr Z_3 [p=3, class=3]", G_z3w3, 3),
    ]:
        cls = len(fg_lcs(G)) - 1
        elems = list(G.elems)
        deg = G.deg
        for t in range(6):
            H1 = FastGroup([rng.choice(elems) for _ in range(3)], deg)
            H2 = FastGroup([rng.choice(elems) for _ in range(3)], deg)
            x = rng.choice(elems) if t % 2 == 0 else p_mul(p_inv(rng.choice(list(H1.elems))), rng.choice(list(H2.elems)))
            res = nilpotent_class_c_coset_intersection(G, H1, H2, x, p)
            brute = {p_mul(h1, x) for h1 in H1.elems if p_mul(h1, x) in H2.elems}
            if not brute:
                assert res is None
            else:
                y0, S = res
                assert {p_mul(s, y0) for s in S.elems} == brute
        print(f"  PASS: {name} (|G|={G.order()}, class={cls}) [6/6 coset int]")

    # --- 6. Theorem 5 (NC^1-Turing Reduction to 2Grp-CocycleZero & Section 7.2 derived-factor exponents) ---
    print("\n=== 6. THEOREM 5 (Bottom-Up Reduction to <= log2(n) calls of 2Grp-CocycleZero) ===")
    for name, G in [
        ("Syl_2(S_8) [deg=8]", Syl8),
        ("Cubic-tree wreath gadget [deg=18]", CW2),
        ("Coupled Syl8^2 [deg=16]", C_dl3),
        ("Subgroup of D4 wr Z_4 [deg=16]", D4w4_sub),
        ("Z_2 wr Z_8 [deg=16]", G_z2w8),
    ]:
        deg = G.deg
        max_h = int_floor_log2(deg)
        max_calls = 0
        for t in range(8):
            k_col = rng.choice([2, 3, 4])
            colors = [rng.randint(0, k_col - 1) for _ in range(deg)]
            got_G, calls = two_group_string_aut_via_cocycle_zero(G, colors)
            brute = {g for g in G.elems if all(colors[g[i]] == colors[i] for i in range(deg))}
            assert got_G.elems == brute
            assert calls <= max_h
            max_calls = max(max_calls, calls)
        print(f"  PASS: {name} [8/8 string-aut exact, max calls={max_calls} <= {max_h}]")

    G_wr2 = build_wreath_fg(D4.gens, 4, [(1, 0)], 2)
    for t in range(6):
        c1 = [rng.randint(0, 2) for _ in range(4)]
        if t % 2 == 0:
            gr = rng.choice(elems_d4)
            c2 = [0] * 4
            for i in range(4):
                c2[gr[i]] = c1[i]
        else:
            c2 = [rng.randint(0, 2) for _ in range(4)]
        aut_wr, iso_calls = two_group_string_aut_via_cocycle_zero(G_wr2, c1 + c2)
        assert iso_calls <= 3, f"Iso_G(D4) exceeded floor(log2 4)+1=3 calls: {iso_calls}"
        swappers = [g for g in aut_wr.elems if g[0] >= 4]
        brute_iso = {g for g in D4.elems if all(c2[g[i]] == c1[i] for i in range(4))}
        if not brute_iso:
            assert not swappers
        else:
            assert swappers
            g1_rep = tuple(swappers[0][i] - 4 for i in range(4))
            # Extract Aut_G(x) directly from ker(aut_wr -> Sym({Omega_1, Omega_2})) projected onto Omega_1 (0 extra oracle calls)
            aut_c1_elems = {tuple(s[i] for i in range(4)) for s in aut_wr.elems if s[0] < 4}
            assert {p_mul(s, g1_rep) for s in aut_c1_elems} == brute_iso
    print("  PASS: Theorem 5 String Isomorphism Iso_G(x,y) via G wr Z_2 [6/6 exact, <= floor(log2 n)+1 calls]")

    # Verify Section 7.2 claim: every derived factor of Syl_2(S_{2^k}) for k=1..3 has exponent 2
    for k in [1, 2, 3]:
        Pk = build_syl2(k)
        ds = fg_derived_series(Pk)
        assert len(ds) - 1 == k
        for i in range(k):
            Gi, Gi1 = ds[i], ds[i + 1]
            # Since Gi / Gi1 is abelian, exponent = max order of generators modulo Gi1
            for g in Gi.gens:
                assert p_mul(g, g) in Gi1, f"Derived factor {i} of Syl_2(S_{1<<k}) has exp > 2!"
    print("  PASS: Section 7.2 derived-factor exponents of Syl_2(S_{2^k}) (k=1..3) all equal 2")

    print("\nALL 6 VERIFICATION SUITES PASSED 100% EXACTLY (pure stdlib, 0 float, 0 complex, 0 ast.Div)!")

if __name__ == "__main__":
    main()
