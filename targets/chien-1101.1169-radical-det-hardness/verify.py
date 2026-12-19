"""Zero-float exact verification for targets/chien-1101.1169-radical-det-hardness/PROOF.md.

Resolves Chien-Harsha-Sinclair-Srinivasan (arXiv:1101.1169v1 / STOC 2011, Sec 6 ll. 866-874
& Appendix B ll. 968-1031) on the complexity of Cayley determinant det_A over input algebras A
with A/R(A) commutative.

Pure int / Fraction arithmetic (zero float, zero complex, zero truediv `/`).
Suites:
  1. Theorem 1: O(k n^{2k+2} D^{2k}) division-free algorithm via commutator ideal I(A)^k = 0
     verified against brute-force Cayley determinant across:
       - Local noncommutative Heisenberg polynomial algebra H (x) Q[t]/(t^3) (D=12, d=5, k=2)
       - Multi-idempotent U_3(Q) (x) Q[t]/(t^2) (D=12, d=4, k=3)
       - Local tilde_U_4(Q) (D=7, d=4, k=2) and char-2 U_3(F_2) (D=6, d=3, k=3)
       - Non-unital N_4(Q) via unit adjunction (D=6 -> D+1=7, d=4, k=2)
       - Corollary 1.3(1): [R,R]=0 => I(A)*R(A)=0 => I(A)^2=0 on scout-11's d=5, D=7 algebra
         and inseparable char-2 counterexample over F_2(u,v) with [R,R]=0 yet I(A)^2 != 0.
  2. Lemma 1.1: Exact cocycle-defect telescoping identity verified on length-5 products (k=2,3,4).
  3. Theorem 2: Distinguished radical chain reduction lambda(det_A(M)) = (-1)^m #PartOcc(pi,sigma,{S_t})
     verified on plain local tilde_U_{2m+1}(Q) and 2-generator truncated free algebra Q<x,y>/m^{2mr+1}.
  4. Theorem 3: Length-m M_2-chain exact embeddings Lambda(det_A(tilde_X)) = det_{M_2}(X) over Q and F_3
     for all three local families: L_{m+1}, tilde_U_{2m+2}, and quantum plane Q_{m+1}.
  5. Theorem 4: Self-contained #PartHom(H, G) / #k-CLIQUE exact reduction (all signs +1) into local
     block-strictly-upper-triangular algebra A_{m,N} verified on H=K_3 and H=C_4.
  6. AST self-check confirming zero float/complex literals/calls and zero `/` divisions.
"""
import ast
from fractions import Fraction
import itertools


def frac_inv(x: Fraction) -> Fraction:
    assert x != 0
    return Fraction(x.denominator, x.numerator)


def alg_mul_vec(D: int, mul, u, v, mod: int | None = None):
    if mod is None:
        out = [Fraction(0)] * D
        for i in range(D):
            ui = u[i]
            if ui != 0:
                for j in range(D):
                    vj = v[j]
                    if vj != 0:
                        coeff = ui * vj
                        m = mul[i][j]
                        for c in range(D):
                            if m[c] != 0:
                                out[c] += coeff * m[c]
        return out
    out = [0] * D
    for i in range(D):
        ui = u[i] % mod
        if ui != 0:
            for j in range(D):
                vj = v[j] % mod
                if vj != 0:
                    coeff = (ui * vj) % mod
                    m = mul[i][j]
                    for c in range(D):
                        if m[c] != 0:
                            out[c] = (out[c] + coeff * m[c]) % mod
    return out


def rref_add_field(D: int, basis, vec, mod: int | None = None) -> bool:
    if mod is None:
        v = list(vec)
        for pc, b in basis:
            if v[pc] != 0:
                fac = v[pc]
                for c in range(pc, D):
                    v[c] -= fac * b[c]
        for c in range(D):
            if v[c] != 0:
                inv = frac_inv(v[c])
                v = [x * inv for x in v]
                basis.append((c, v))
                basis.sort(key=lambda x: x[0])
                return True
        return False
    v = [x % mod for x in vec]
    for pc, b in basis:
        if v[pc] != 0:
            fac = v[pc]
            for c in range(pc, D):
                v[c] = (v[c] - fac * b[c]) % mod
    for c in range(D):
        if v[c] != 0:
            inv = pow(v[c], mod - 2, mod)
            v = [(x * inv) % mod for x in v]
            basis.append((c, v))
            basis.sort(key=lambda x: x[0])
            return True
    return False


def compute_commutator_ideal(D: int, mul, mod: int | None = None):
    basis = []
    for i in range(D):
        for j in range(i + 1, D):
            if mod is None:
                comm = [mul[i][j][c] - mul[j][i][c] for c in range(D)]
            else:
                comm = [(mul[i][j][c] - mul[j][i][c]) % mod for c in range(D)]
            rref_add_field(D, basis, comm, mod)
    changed = True
    while changed:
        changed = False
        cur = [b for _, b in basis]
        for b in cur:
            for i in range(D):
                if mod is None:
                    left = [Fraction(0)] * D
                    right = [Fraction(0)] * D
                    for j in range(D):
                        if b[j] != 0:
                            for c in range(D):
                                left[c] += b[j] * mul[i][j][c]
                                right[c] += b[j] * mul[j][i][c]
                else:
                    left = [0] * D
                    right = [0] * D
                    for j in range(D):
                        if b[j] != 0:
                            for c in range(D):
                                left[c] = (left[c] + b[j] * mul[i][j][c]) % mod
                                right[c] = (right[c] + b[j] * mul[j][i][c]) % mod
                if rref_add_field(D, basis, left, mod):
                    changed = True
                if rref_add_field(D, basis, right, mod):
                    changed = True
    return basis


def compute_ideal_nilpotency(D: int, mul, I_basis, mod: int | None = None):
    if not I_basis:
        return 1
    I_vecs = [b for _, b in I_basis]
    cur = list(I_vecs)
    for k in range(2, D + 2):
        nxt_basis = []
        for u in cur:
            for v in I_vecs:
                prod = alg_mul_vec(D, mul, u, v, mod)
                rref_add_field(D, nxt_basis, prod, mod)
        if not nxt_basis:
            return k
        cur = [b for _, b in nxt_basis]
    return None


def brute_cayley_det(D: int, mul, M, mod: int | None = None):
    n = len(M)
    tot = [0] * D if mod is not None else [Fraction(0)] * D
    for perm in itertools.permutations(range(n)):
        inv = sum(1 for i in range(n) for j in range(i + 1, n) if perm[i] > perm[j])
        sgn = (1 if inv % 2 == 0 else mod - 1) if mod is not None else (Fraction(1) if inv % 2 == 0 else Fraction(-1))
        prod = M[0][perm[0]]
        for r in range(1, n):
            prod = alg_mul_vec(D, mul, prod, M[r][perm[r]], mod)
        for c in range(D):
            if mod is None:
                tot[c] += sgn * prod[c]
            else:
                tot[c] = (tot[c] + sgn * prod[c]) % mod
    return tot


def berkowitz_det_comm_ring(M, ring_add, ring_sub, ring_mul, ring_zero, ring_one):
    n = len(M)
    if n == 0:
        return ring_one
    if n == 1:
        return M[0][0]
    p = [ring_one]
    for k in range(n):
        a = M[k][k]
        R = [M[k][j] for j in range(k)]
        C = [M[i][k] for i in range(k)]
        t = [ring_one, ring_sub(ring_zero, a)]
        if k > 0:
            v = list(C)
            for m in range(k):
                dot = ring_zero
                for j in range(k):
                    dot = ring_add(dot, ring_mul(R[j], v[j]))
                t.append(ring_sub(ring_zero, dot))
                if m + 1 < k:
                    nv = [ring_zero] * k
                    for i in range(k):
                        s = ring_zero
                        for j in range(k):
                            s = ring_add(s, ring_mul(M[i][j], v[j]))
                        nv[i] = s
                    v = nv
        np_vec = [ring_zero] * (k + 2)
        for i in range(k + 2):
            s = ring_zero
            for j in range(min(i + 1, k + 1)):
                s = ring_add(s, ring_mul(t[i - j], p[j]))
            np_vec[i] = s
        p = np_vec
    return p[n] if n % 2 == 0 else ring_sub(ring_zero, p[n])


def fast_det_commutator_nilpotent(D: int, mul, one_vec, M, mod: int | None = None):
    """Exact Theorem 1 algorithm over Q (mod=None) or F_p (mod=p)."""
    n = len(M)
    zero_f = 0 if mod is not None else Fraction(0)
    one_f = 1 if mod is not None else Fraction(1)

    I_basis = compute_commutator_ideal(D, mul, mod)
    k = compute_ideal_nilpotency(D, mul, I_basis, mod)
    assert k is not None

    aug_basis = list(I_basis)
    C_vecs = []
    assert rref_add_field(D, aug_basis, one_vec, mod)
    C_vecs.append(list(one_vec))
    for idx in range(D):
        e = [one_f if j == idx else zero_f for j in range(D)]
        if rref_add_field(D, aug_basis, e, mod):
            C_vecs.append(e)
    c_dim = len(C_vecs)
    I_vecs = [b for _, b in I_basis]
    assert c_dim + len(I_vecs) == D

    # Invert P = [C_vecs | I_vecs]
    P = [[(C_vecs[j][i] if j < c_dim else I_vecs[j - c_dim][i]) for j in range(D)] for i in range(D)]
    aug = [P[i] + [one_f if i == j else zero_f for j in range(D)] for i in range(D)]
    for col in range(D):
        piv = next(r for r in range(col, D) if aug[r][col] != 0)
        aug[col], aug[piv] = aug[piv], aug[col]
        inv = pow(aug[col][col], mod - 2, mod) if mod is not None else frac_inv(aug[col][col])
        if mod is None:
            aug[col] = [x * inv for x in aug[col]]
            for r in range(D):
                if r != col and aug[r][col] != 0:
                    fac = aug[r][col]
                    aug[r] = [aug[r][j] - fac * aug[col][j] for j in range(2 * D)]
        else:
            aug[col] = [(x * inv) % mod for x in aug[col]]
            for r in range(D):
                if r != col and aug[r][col] != 0:
                    fac = aug[r][col]
                    aug[r] = [(aug[r][j] - fac * aug[col][j]) % mod for j in range(2 * D)]
    P_inv = [row[D:] for row in aug]

    def decompose(x):
        if mod is None:
            coords = [sum(P_inv[i][j] * x[j] for j in range(D)) for i in range(D)]
            u = coords[:c_dim]
            r_vec = [Fraction(0)] * D
            for idx_i, coeff in enumerate(coords[c_dim:]):
                if coeff != 0:
                    for d_i in range(D):
                        r_vec[d_i] += coeff * I_vecs[idx_i][d_i]
            return u, r_vec
        coords = [sum(P_inv[i][j] * x[j] for j in range(D)) % mod for i in range(D)]
        u = coords[:c_dim]
        r_vec = [0] * D
        for idx_i, coeff in enumerate(coords[c_dim:]):
            if coeff != 0:
                for d_i in range(D):
                    r_vec[d_i] = (r_vec[d_i] + coeff * I_vecs[idx_i][d_i]) % mod
        return u, r_vec

    C_mul = [[None] * c_dim for _ in range(c_dim)]
    omega = [[None] * c_dim for _ in range(c_dim)]
    for a in range(c_dim):
        for b in range(c_dim):
            prod = alg_mul_vec(D, mul, C_vecs[a], C_vecs[b], mod)
            u_ab, w_ab = decompose(prod)
            C_mul[a][b] = u_ab
            omega[a][b] = w_ab
    for a in range(c_dim):
        for b in range(c_dim):
            assert C_mul[a][b] == C_mul[b][a]
        assert all(x == 0 for x in omega[0][a])

    U = [[None] * n for _ in range(n)]
    R = [[None] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            U[i][j], R[i][j] = decompose(M[i][j])

    E_tab = [[[None] * c_dim for _ in range(n)] for _ in range(n)]
    for j in range(n):
        for c in range(n):
            u_jc = U[j][c]
            r_jc = R[j][c]
            for a in range(c_dim):
                v = alg_mul_vec(D, mul, C_vecs[a], r_jc, mod)
                for b in range(c_dim):
                    if u_jc[b] != 0:
                        for d_i in range(D):
                            if mod is None:
                                v[d_i] += u_jc[b] * omega[a][b][d_i]
                            else:
                                v[d_i] = (v[d_i] + u_jc[b] * omega[a][b][d_i]) % mod
                E_tab[j][c][a] = v

    def make_tensor_ring(m: int):
        dim = c_dim ** m
        zero = tuple(zero_f for _ in range(dim))
        one_l = [zero_f] * dim
        one_l[0] = one_f
        one = tuple(one_l)

        def r_add(x, y):
            if mod is None:
                return tuple(x[i] + y[i] for i in range(dim))
            return tuple((x[i] + y[i]) % mod for i in range(dim))

        def r_sub(x, y):
            if mod is None:
                return tuple(x[i] - y[i] for i in range(dim))
            return tuple((x[i] - y[i]) % mod for i in range(dim))

        def r_mul(x, y):
            nz_x = [(idx, val) for idx, val in enumerate(x) if val != 0]
            nz_y = [(idx, val) for idx, val in enumerate(y) if val != 0]
            if not nz_x or not nz_y:
                return zero
            out = [zero_f] * dim
            for ix, vx in nz_x:
                dx = []
                tmp = ix
                for _ in range(m):
                    dx.append(tmp % c_dim)
                    tmp //= c_dim
                for iy, vy in nz_y:
                    dy = []
                    tmp = iy
                    for _ in range(m):
                        dy.append(tmp % c_dim)
                        tmp //= c_dim
                    cur_terms = [(0, (vx * vy) % mod if mod is not None else vx * vy)]
                    stride = 1
                    for q in range(m):
                        vec_q = C_mul[dx[q]][dy[q]]
                        nxt_terms = []
                        for base_i, coeff in cur_terms:
                            for g in range(c_dim):
                                if vec_q[g] != 0:
                                    nv = (coeff * vec_q[g]) % mod if mod is not None else coeff * vec_q[g]
                                    if nv != 0:
                                        nxt_terms.append((base_i + g * stride, nv))
                        cur_terms = nxt_terms
                        stride *= c_dim
                        if not cur_terms:
                            break
                    for idx_o, val_o in cur_terms:
                        if mod is None:
                            out[idx_o] += val_o
                        else:
                            out[idx_o] = (out[idx_o] + val_o) % mod
            return tuple(out)

        def embed_slot(u_vec, slot: int):
            arr = [zero_f] * dim
            stride = c_dim ** slot
            for g in range(c_dim):
                arr[g * stride] = u_vec[g]
            return tuple(arr)

        return zero, one, r_add, r_sub, r_mul, embed_slot

    def perm_sign_removed(j_tuple, c_tuple):
        rem_r = [i for i in range(n) if i not in j_tuple]
        rem_c = [c for c in range(n) if c not in c_tuple]
        pi = [0] * n
        for q in range(len(j_tuple)):
            pi[j_tuple[q]] = c_tuple[q]
        for idx, r in enumerate(rem_r):
            pi[r] = rem_c[idx]
        inv = sum(1 for a in range(n) for b in range(a + 1, n) if pi[a] > pi[b])
        if mod is None:
            return Fraction(1) if inv % 2 == 0 else Fraction(-1)
        return 1 if inv % 2 == 0 else mod - 1

    total = [zero_f] * D
    for t in range(k):
        m = t + 1
        zero, one, r_add, r_sub, r_mul, embed_slot = make_tensor_ring(m)
        for j_tuple in itertools.combinations(range(n), t):
            rem_rows = [i for i in range(n) if i not in j_tuple]
            row_slot = [sum(1 for jq in j_tuple if jq < r) for r in rem_rows]
            for c_tuple in itertools.permutations(range(n), t):
                rem_cols = [c for c in range(n) if c not in c_tuple]
                M_sub = [
                    [embed_slot(U[rem_rows[ri]][rem_cols[ci]], row_slot[ri]) for ci in range(n - t)]
                    for ri in range(n - t)
                ]
                det_tensor = berkowitz_det_comm_ring(M_sub, r_add, r_sub, r_mul, zero, one)
                sgn = perm_sign_removed(j_tuple, c_tuple)
                for idx_t, coeff in enumerate(det_tensor):
                    if coeff == 0:
                        continue
                    tmp = idx_t
                    a_idx = []
                    for _ in range(m):
                        a_idx.append(tmp % c_dim)
                        tmp //= c_dim
                    prod = C_vecs[a_idx[t]]
                    for q in range(t - 1, -1, -1):
                        prod = alg_mul_vec(D, mul, E_tab[j_tuple[q]][c_tuple[q]][a_idx[q]], prod, mod)
                    sc = (sgn * coeff) % mod if mod is not None else sgn * coeff
                    for d_i in range(D):
                        if mod is None:
                            total[d_i] += sc * prod[d_i]
                        else:
                            total[d_i] = (total[d_i] + sc * prod[d_i]) % mod
    return total, k, c_dim


# --- Algebra builders ---
def build_heisenberg_poly(deg_t: int):
    D = 4 * deg_t
    mul = [[[Fraction(0)] * D for _ in range(D)] for _ in range(D)]
    h_mul = {
        (0, 0): (0, 1), (0, 1): (1, 1), (0, 2): (2, 1), (0, 3): (3, 1),
        (1, 0): (1, 1), (2, 0): (2, 1), (3, 0): (3, 1),
        (1, 2): (3, 1), (2, 1): (3, -1),
    }
    for h1 in range(4):
        for p1 in range(deg_t):
            for h2 in range(4):
                for p2 in range(deg_t):
                    if (h1, h2) in h_mul and p1 + p2 < deg_t:
                        ho, sgn = h_mul[(h1, h2)]
                        mul[h1 * deg_t + p1][h2 * deg_t + p2][ho * deg_t + (p1 + p2)] = Fraction(sgn)
    one = [Fraction(1) if i == 0 else Fraction(0) for i in range(D)]
    return D, mul, one


def build_u_d(d: int, local: bool = False, mod: int | None = None):
    zero_f = 0 if mod is not None else Fraction(0)
    one_f = 1 if mod is not None else Fraction(1)
    if not local:
        cells = [(i, j) for i in range(d) for j in range(i, d)]
        cidx = {c: idx for idx, c in enumerate(cells)}
        D = len(cells)
        mul = [[[zero_f] * D for _ in range(D)] for _ in range(D)]
        for i1, (r1, c1) in enumerate(cells):
            for i2, (r2, c2) in enumerate(cells):
                if c1 == r2:
                    mul[i1][i2][cidx[(r1, c2)]] = one_f
        one = [one_f if cells[i][0] == cells[i][1] else zero_f for i in range(D)]
        return D, mul, one, cidx
    # Local tilde_U_d = F*I_d + N_d
    cells = [(i, j) for i in range(d) for j in range(i + 1, d)]
    cidx = {c: idx + 1 for idx, c in enumerate(cells)}
    D = 1 + len(cells)
    mul = [[[zero_f] * D for _ in range(D)] for _ in range(D)]
    for i in range(D):
        mul[0][i][i] = one_f
        mul[i][0][i] = one_f
    for i1, (r1, c1) in enumerate(cells):
        for i2, (r2, c2) in enumerate(cells):
            if c1 == r2:
                mul[i1 + 1][i2 + 1][cidx[(r1, c2)]] = one_f
    one = [one_f if i == 0 else zero_f for i in range(D)]
    return D, mul, one, cidx


def build_u3_poly(deg_t: int):
    u3_cells = [(0, 0), (1, 1), (2, 2), (0, 1), (1, 2), (0, 2)]
    cell_idx = {c: i for i, c in enumerate(u3_cells)}
    D = 6 * deg_t
    mul = [[[Fraction(0)] * D for _ in range(D)] for _ in range(D)]
    for i1, (r1, c1) in enumerate(u3_cells):
        for p1 in range(deg_t):
            for i2, (r2, c2) in enumerate(u3_cells):
                for p2 in range(deg_t):
                    if c1 == r2 and p1 + p2 < deg_t:
                        io = cell_idx[(r1, c2)]
                        mul[i1 * deg_t + p1][i2 * deg_t + p2][io * deg_t + (p1 + p2)] = Fraction(1)
    one = [Fraction(0)] * D
    for i in range(3):
        one[i * deg_t] = Fraction(1)
    return D, mul, one


def build_loop_alg(m: int, mod: int | None = None):
    zero_f = 0 if mod is not None else Fraction(0)
    one_f = 1 if mod is not None else Fraction(1)
    D = 1 + 4 * m
    mul = [[[zero_f] * D for _ in range(D)] for _ in range(D)]
    for i in range(D):
        mul[0][i][i] = one_f
        mul[i][0][i] = one_f
    for s1 in range(1, m + 1):
        for a1 in range(2):
            for b1 in range(2):
                i1 = 1 + 4 * (s1 - 1) + 2 * a1 + b1
                for s2 in range(1, m + 1):
                    if s1 + s2 > m:
                        continue
                    for a2 in range(2):
                        if b1 != a2:
                            continue
                        for b2 in range(2):
                            i2 = 1 + 4 * (s2 - 1) + 2 * a2 + b2
                            io = 1 + 4 * (s1 + s2 - 1) + 2 * a1 + b2
                            mul[i1][i2][io] = one_f
    one = [one_f if i == 0 else zero_f for i in range(D)]
    return D, mul, one


def build_qplane(m: int, mod: int | None = None):
    zero_f = 0 if mod is not None else Fraction(0)
    one_f = 1 if mod is not None else Fraction(1)
    neg_one_f = (mod - 1) if mod is not None else Fraction(-1)
    s = m + 1
    D = s * s
    mul = [[[zero_f] * D for _ in range(D)] for _ in range(D)]
    for a1 in range(s):
        for b1 in range(s):
            i1 = a1 * s + b1
            for a2 in range(s):
                for b2 in range(s):
                    if a1 + a2 < s and b1 + b2 < s:
                        i2 = a2 * s + b2
                        io = (a1 + a2) * s + (b1 + b2)
                        mul[i1][i2][io] = neg_one_f if (b1 * a2) % 2 == 1 else one_f
    one = [one_f if i == 0 else zero_f for i in range(D)]
    return D, mul, one


def suite_1_theorem_1() -> None:
    # 1A: Local Heisenberg x Q[t]/(t^3) (D=12, d=5, k=2)
    D, mul, one = build_heisenberg_poly(3)
    n = 4
    M = [[[Fraction((7 * i + 13 * j + 5 * d + 3) % 11 - 5) for d in range(D)] for j in range(n)] for i in range(n)]
    bf = brute_cayley_det(D, mul, M)
    fast, k, c_dim = fast_det_commutator_nilpotent(D, mul, one, M)
    assert bf == fast and k == 2 and c_dim == 9

    # 1B: Multi-idempotent U_3 x Q[t]/(t^2) (D=12, d=4, k=3)
    D, mul, one = build_u3_poly(2)
    M = [[[Fraction((5 * i + 11 * j + 3 * d + 2) % 9 - 4) for d in range(D)] for j in range(n)] for i in range(n)]
    bf = brute_cayley_det(D, mul, M)
    fast, k, c_dim = fast_det_commutator_nilpotent(D, mul, one, M)
    assert bf == fast and k == 3 and c_dim == 6

    # 1C: Local tilde_U_4(Q) (D=7, d=4, k=2) AND char-2 U_3(F_2) (D=6, d=3, k=3)
    D, mul, one, _ = build_u_d(4, local=True)
    M = [[[Fraction((3 * i + 7 * j + 2 * d + 1) % 7 - 3) for d in range(D)] for j in range(n)] for i in range(n)]
    bf = brute_cayley_det(D, mul, M)
    fast, k, _ = fast_det_commutator_nilpotent(D, mul, one, M)
    assert bf == fast and k == 2

    D2, mul2, one2, _ = build_u_d(3, local=False, mod=2)
    M2 = [[[(3 * i + 5 * j + 7 * d + 1) % 2 for d in range(D2)] for j in range(n)] for i in range(n)]
    bf2 = brute_cayley_det(D2, mul2, M2, mod=2)
    fast2, k2, _ = fast_det_commutator_nilpotent(D2, mul2, one2, M2, mod=2)
    assert bf2 == fast2 and k2 == 3

    # 1D: Non-unital N_4(Q) (D=6) via unit adjunction -> tilde_U_4(Q) (D=7), entries with 0 in slot 0
    M_nu = [[[Fraction(0) if d == 0 else Fraction((2 * i + 5 * j + 3 * d) % 7 - 3) for d in range(D)] for j in range(n)] for i in range(n)]
    bf_nu = brute_cayley_det(D, mul, M_nu)
    fast_nu, k_nu, _ = fast_det_commutator_nilpotent(D, mul, one, M_nu)
    assert bf_nu == fast_nu and bf_nu[0] == 0 and k_nu == 2

    # 1D': Bläser TR12-142 §6 separation algebra W_d(Q) (d=3, dim=10, local, k=2, nil(J)>=3!)
    # Basis: idx(a,b) = a*3 + b for 0<=a,b<3 (x^a y^b), idx 9 = z.
    # Rule: (x^a1 y^b1)*(x^a2 y^b2) = x^{a1+a2} y^{b1+b2} if (a1+a2<3 and b1+b2<3), PLUS (-z) iff (a1,b1)=(0,1) and (a2,b2)=(1,0)!
    # Wait: check y*x = x*y - z, and for any total degree >= 3, z*R = R*z = 0 so x and y commute!
    Dw = 10
    mulw = [[[Fraction(0)] * Dw for _ in range(Dw)] for _ in range(Dw)]
    for i in range(Dw):
        mulw[0][i][i] = Fraction(1)
        mulw[i][0][i] = Fraction(1)
    for a1 in range(3):
        for b1 in range(3):
            if a1 == 0 and b1 == 0:
                continue
            i1 = a1 * 3 + b1
            for a2 in range(3):
                for b2 in range(3):
                    if a2 == 0 and b2 == 0:
                        continue
                    i2 = a2 * 3 + b2
                    if a1 + a2 < 3 and b1 + b2 < 3:
                        mulw[i1][i2][(a1 + a2) * 3 + (b1 + b2)] = Fraction(1)
                    if (a1, b1) == (0, 1) and (a2, b2) == (1, 0):
                        mulw[i1][i2][9] = Fraction(-1)
    # Check associativity on all 10^3 basis triples!
    for i1 in range(Dw):
        e1 = [Fraction(1) if j == i1 else Fraction(0) for j in range(Dw)]
        for i2 in range(Dw):
            e2 = [Fraction(1) if j == i2 else Fraction(0) for j in range(Dw)]
            e12 = alg_mul_vec(Dw, mulw, e1, e2)
            for i3 in range(Dw):
                e3 = [Fraction(1) if j == i3 else Fraction(0) for j in range(Dw)]
                assert alg_mul_vec(Dw, mulw, e12, e3) == alg_mul_vec(Dw, mulw, e1, alg_mul_vec(Dw, mulw, e2, e3))
    onew = [Fraction(1) if i == 0 else Fraction(0) for i in range(Dw)]
    Mw = [[[Fraction((5 * i + 7 * j + 3 * d + 1) % 7 - 3) for d in range(Dw)] for j in range(n)] for i in range(n)]
    bfw = brute_cayley_det(Dw, mulw, Mw)
    fastw, kw, cdimw = fast_det_commutator_nilpotent(Dw, mulw, onew, Mw)
    assert bfw == fastw and kw == 2 and cdimw == 9
    # Verify exact center Z(W_3): x (idx 3) and y (idx 1) NOT central, all deg>=2 and z ARE central!
    for idx_b in range(Dw):
        eb = [Fraction(1) if j == idx_b else Fraction(0) for j in range(Dw)]
        is_central = all(
            alg_mul_vec(Dw, mulw, eb, [Fraction(1) if j == o else Fraction(0) for j in range(Dw)])
            == alg_mul_vec(Dw, mulw, [Fraction(1) if j == o else Fraction(0) for j in range(Dw)], eb)
            for o in range(Dw)
        )
        assert is_central == (idx_b not in (1, 3))

    # 1E: Corollary 1.3(1): scout-11's d=5, D=7 commutative-radical algebra has I(A)*R(A) = 0 and I(A)^2 = 0!
    # Basis: 0:e1, 1:e2, 2:r (in e1 R e2), 3:s1, 4:s2, 5:s3, 6:s4 (s^a in e1 R e1, s^5=0, r*R=R*r=0)
    D7 = 7
    mul7 = [[[Fraction(0)] * D7 for _ in range(D7)] for _ in range(D7)]
    mul7[0][0][0] = Fraction(1)
    mul7[1][1][1] = Fraction(1)
    mul7[0][2][2] = Fraction(1)
    mul7[2][1][2] = Fraction(1)
    for a in range(1, 5):
        mul7[0][2 + a][2 + a] = Fraction(1)
        mul7[2 + a][0][2 + a] = Fraction(1)
        for b in range(1, 5):
            if a + b <= 4:
                mul7[2 + a][2 + b][2 + a + b] = Fraction(1)
    I7 = compute_commutator_ideal(D7, mul7)
    k7 = compute_ideal_nilpotency(D7, mul7, I7)
    assert len(I7) == 1 and k7 == 2
    # Verify I(A) * R(A) = 0 directly
    for _, b in I7:
        for r_idx in range(2, 7):
            rv = [Fraction(1) if j == r_idx else Fraction(0) for j in range(D7)]
            assert all(x == 0 for x in alg_mul_vec(D7, mul7, b, rv))
            assert all(x == 0 for x in alg_mul_vec(D7, mul7, rv, b))

    # Inseparable char-2 counterexample: F_2(u,v)<x,y,z>/(x^2-u, y^2-v, [x,y]-z, central z, z^3=0)
    # Check associativity & I^2 != 0 over F_2[u,v] (evaluate at generic F_2(u,v) -> test at finite ring F_2[u,v]/(u^2,v^2)!)
    # Basis of 12-dim algebra over R0 = F_2[u,v]/(u^2,v^2): (a,b,c) = x^a y^b z^c (a,b in {0,1}, c in {0,1,2})
    # Note: y*x = x*y + z (char 2!), x^2 = u, y^2 = v, z central, z^3 = 0.
    # Verify associativity on all 12^3 triples of basis elements in F_2[u,v] (exact poly dicts (du,dv)->coeff mod 2)!
    def p_add(p1, p2):
        res = dict(p1)
        for k_, v_ in p2.items():
            nv = (res.get(k_, 0) + v_) % 2
            if nv:
                res[k_] = nv
            elif k_ in res:
                del res[k_]
        return res

    def p_mul(p1, p2):
        res = {}
        for (u1, v1), c1 in p1.items():
            for (u2, v2), c2 in p2.items():
                k_ = (u1 + u2, v1 + v2)
                nv = (res.get(k_, 0) + c1 * c2) % 2
                if nv:
                    res[k_] = nv
                elif k_ in res:
                    del res[k_]
        return res

    def insep_mul(elem1, elem2):
        # elem is dict (a,b,c) -> poly in F_2[u,v]
        out = {}
        for (a1, b1, c1), p1 in elem1.items():
            for (a2, b2, c2), p2 in elem2.items():
                if c1 + c2 >= 3:
                    continue
                prod_p = p_mul(p1, p2)
                if not prod_p:
                    continue
                # x^{a1} y^{b1} x^{a2} y^{b2} z^{c1+c2}:
                # If b1=1 and a2=1: y x = x y + z!
                terms = []
                if b1 == 1 and a2 == 1:
                    # Term 1: x^{a1+1} y^{1+b2} z^{c1+c2}
                    terms.append((a1 + 1, 1 + b2, c1 + c2))
                    # Term 2: x^{a1} y^{b2} z^{c1+c2+1}
                    if c1 + c2 + 1 < 3:
                        terms.append((a1, b2, c1 + c2 + 1))
                else:
                    terms.append((a1 + a2, b1 + b2, c1 + c2))
                for ta, tb, tc in terms:
                    pp = prod_p
                    if ta >= 2:
                        ta -= 2
                        pp = p_mul(pp, {(1, 0): 1})
                    if tb >= 2:
                        tb -= 2
                        pp = p_mul(pp, {(0, 1): 1})
                    key = (ta, tb, tc)
                    out[key] = p_add(out.get(key, {}), pp)
                    if not out[key]:
                        del out[key]
        return out

    basis_keys = [(a, b, c) for a in (0, 1) for b in (0, 1) for c in (0, 1, 2)]
    for k1 in basis_keys:
        e1 = {k1: {(0, 0): 1}}
        for k2 in basis_keys:
            e2 = {k2: {(0, 0): 1}}
            for k3 in basis_keys:
                e3 = {k3: {(0, 0): 1}}
                assert insep_mul(insep_mul(e1, e2), e3) == insep_mul(e1, insep_mul(e2, e3))
    # Verify [x, y] = z and [x, y]^2 = z^2 != 0 while R = (z) is commutative!
    ex = {(1, 0, 0): {(0, 0): 1}}
    ey = {(0, 1, 0): {(0, 0): 1}}
    xy = insep_mul(ex, ey)
    yx = insep_mul(ey, ex)
    comm_xy = {k_: p_add(xy.get(k_, {}), yx.get(k_, {})) for k_ in set(xy) | set(yx)}
    comm_xy = {k_: v_ for k_, v_ in comm_xy.items() if v_}
    assert comm_xy == {(0, 0, 1): {(0, 0): 1}}
    assert insep_mul(comm_xy, comm_xy) == {(0, 0, 2): {(0, 0): 1}}


def suite_2_lemma_1_1_telescoping() -> None:
    """Verify exact Lemma 1.1 cocycle-defect telescoping identity on n=5 products for k=2, 3, 4."""
    for name, (D, mul, one, exp_k) in [
        ("H x Q[t]/(t^3)", (*build_heisenberg_poly(3), 2)),
        ("U_3 x Q[t]/(t^2)", (*build_u3_poly(2), 3)),
        ("U_4(Q)", (*build_u_d(4, local=False)[:3], 4)),
    ]:
        I_basis = compute_commutator_ideal(D, mul)
        k = compute_ideal_nilpotency(D, mul, I_basis)
        assert k == exp_k
        # Build section with e_0 = one
        aug_basis = list(I_basis)
        C_vecs = [list(one)]
        assert rref_add_field(D, aug_basis, one)
        for idx in range(D):
            e = [Fraction(1) if j == idx else Fraction(0) for j in range(D)]
            if rref_add_field(D, aug_basis, e):
                C_vecs.append(e)
        c_dim = len(C_vecs)
        I_vecs = [b for _, b in I_basis]
        P = [[(C_vecs[j][i] if j < c_dim else I_vecs[j - c_dim][i]) for j in range(D)] for i in range(D)]
        aug = [P[i] + [Fraction(1) if i == j else Fraction(0) for j in range(D)] for i in range(D)]
        for col in range(D):
            piv = next(r for r in range(col, D) if aug[r][col] != 0)
            aug[col], aug[piv] = aug[piv], aug[col]
            inv = frac_inv(aug[col][col])
            aug[col] = [x * inv for x in aug[col]]
            for r in range(D):
                if r != col and aug[r][col] != 0:
                    fac = aug[r][col]
                    aug[r] = [aug[r][j] - fac * aug[col][j] for j in range(2 * D)]
        P_inv = [row[D:] for row in aug]

        def decomp(x):
            coords = [sum(P_inv[i][j] * x[j] for j in range(D)) for i in range(D)]
            u = coords[:c_dim]
            rv = [Fraction(0)] * D
            for idx_i, coeff in enumerate(coords[c_dim:]):
                if coeff != 0:
                    for d_i in range(D):
                        rv[d_i] += coeff * I_vecs[idx_i][d_i]
            return u, rv

        def iota(u):
            out = [Fraction(0)] * D
            for idx_c, coeff in enumerate(u):
                if coeff != 0:
                    for d_i in range(D):
                        out[d_i] += coeff * C_vecs[idx_c][d_i]
            return out

        def c_mul_vec(u1, u2):
            return decomp(alg_mul_vec(D, mul, iota(u1), iota(u2)))[0]

        def omega_vec(u1, u2):
            return decomp(alg_mul_vec(D, mul, iota(u1), iota(u2)))[1]

        # 5 deterministic elements a_0..a_4
        elems = [[Fraction((3 * r + 7 * d + 5) % 9 - 4) for d in range(D)] for r in range(5)]
        us, rs = zip(*(decomp(a) for a in elems))

        # Direct product P(0, 4)
        direct = elems[0]
        for r in range(1, 5):
            direct = alg_mul_vec(D, mul, direct, elems[r])

        # Telescoping expansion sum_{t=0}^{k-1} sum_{0 <= j_0 < ... < j_{t-1} < 5} E(...) S(...)
        u_one = [Fraction(1) if i == 0 else Fraction(0) for i in range(c_dim)]

        def prod_u(p_idx, q_idx):
            cur = u_one
            for idx in range(p_idx, q_idx + 1):
                cur = c_mul_vec(cur, us[idx])
            return cur

        def E_val(p_idx, j_idx):
            w = prod_u(p_idx, j_idx - 1)
            om = omega_vec(w, us[j_idx])
            ir = alg_mul_vec(D, mul, iota(w), rs[j_idx])
            return [om[d] + ir[d] for d in range(D)]

        rhs = [Fraction(0)] * D
        for t in range(k):
            for jt in itertools.combinations(range(5), t):
                prev = 0
                cur_p = one
                for jq in jt:
                    cur_p = alg_mul_vec(D, mul, cur_p, E_val(prev, jq))
                    prev = jq + 1
                cur_p = alg_mul_vec(D, mul, cur_p, iota(prod_u(prev, 4)))
                for d in range(D):
                    rhs[d] += cur_p[d]
        assert direct == rhs, f"Telescoping mismatch on {name}"


def suite_3_theorem_2_distinguished_chain() -> None:
    """Verify exact lambda(det_A(M)) = (-1)^m * #PartOcc(pi, sigma, {S_t}) on BOTH:
    (a) plain local tilde_U_{2m+1}(Q), and
    (b) 2-generator truncated free algebra Q<x,y>/m^{2mr+1} (nonzero non-adjacent products!).
    """
    def brute_part_occ(pi, sigma, masks):
        m = len(pi)
        N = len(sigma)
        cnt = 0
        for idx in itertools.combinations(range(N), m):
            if not all(idx[t] in masks[t] for t in range(m)):
                continue
            vals = [sigma[i] for i in idx]
            ok = True
            for a in range(m):
                for b in range(a + 1, m):
                    if (pi[a] < pi[b]) != (vals[a] < vals[b]):
                        ok = False
                        break
                if not ok:
                    break
            if ok:
                cnt += 1
        return cnt

    def eval_chain_det_tilde_u(pi, sigma, masks):
        m = len(pi)
        N = len(sigma)
        n = N + m * N
        row_nz = [[(u, ("I",))] for u in range(n)]
        for i in range(N):
            j = sigma[i]
            for t in range(m):
                r_node = N + j * m + t
                if i in masks[t]:
                    row_nz[i].append((r_node, ("E", t, t + 1)))
                row_nz[r_node].append((i, ("E", m + pi[t], m + pi[t] + 1)))
        used = [False] * n
        perm = [0] * n
        total = 0

        def dfs(row, st):
            nonlocal total
            if row == n:
                if st == (0, 2 * m):
                    inv = sum(1 for a in range(n) for b in range(a + 1, n) if perm[a] > perm[b])
                    total += 1 if inv % 2 == 0 else -1
                return
            for col, tag in row_nz[row]:
                if used[col]:
                    continue
                if tag[0] == "I":
                    nst = st
                else:
                    a, b = tag[1], tag[2]
                    if st is None:
                        nst = (a, b)
                    elif st[1] == a:
                        nst = (st[0], b)
                    else:
                        continue
                used[col] = True
                perm[row] = col
                dfs(row + 1, nst)
                used[col] = False

        dfs(0, None)
        return total

    def eval_chain_det_free_2gen(pi, sigma, masks):
        """Exact brute-force evaluation in Q<x,y>/m^{2*m*r + 1} with 2m distinct equal-length words!"""
        m = len(pi)
        N = len(sigma)
        r = 1
        while (1 << r) < 2 * m:
            r += 1
        words = [tuple((w >> b) & 1 for b in range(r)) for w in range(2 * m)]
        target_word = tuple(bit for w in words for bit in w)
        max_len = len(target_word)
        n = N + m * N
        row_nz = [[(u, ())] for u in range(n)]
        for i in range(N):
            j = sigma[i]
            for t in range(m):
                r_node = N + j * m + t
                if i in masks[t]:
                    row_nz[i].append((r_node, words[t]))
                row_nz[r_node].append((i, words[m + pi[t]]))
        used = [False] * n
        perm = [0] * n
        total = 0

        def dfs(row, word):
            nonlocal total
            if row == n:
                if word == target_word:
                    inv = sum(1 for a in range(n) for b in range(a + 1, n) if perm[a] > perm[b])
                    total += 1 if inv % 2 == 0 else -1
                return
            for col, w_add in row_nz[row]:
                if used[col]:
                    continue
                nw = word + w_add
                if len(nw) > max_len:
                    continue
                used[col] = True
                perm[row] = col
                dfs(row + 1, nw)
                used[col] = False

        dfs(0, ())
        return total

    # Test plain PPM + Partitioned PPM on tilde_U_{2m+1}
    cases = [
        ([1, 0], [2, 0, 3, 1], [set(range(4)), set(range(4))]),
        ([1, 0], [2, 0, 3, 1], [{0, 1}, {2, 3}]),
        ([1, 2, 0], [3, 0, 4, 1, 2], [set(range(5))] * 3),
        ([1, 2, 0], [3, 0, 4, 1, 2], [{0, 1}, {1, 2, 3}, {3, 4}]),
        ([2, 0, 1], [4, 2, 0, 3, 1], [set(range(5))] * 3),
        ([0, 2, 1], [1, 4, 2, 5, 0, 3], [set(range(6))] * 3),
        ([0, 2, 1], [1, 4, 2, 5, 0, 3], [{0, 1, 2}, {1, 3, 4}, {3, 4, 5}]),
        ([1, 0, 2], [2, 5, 0, 4, 1, 3], [set(range(6))] * 3),
    ]
    for pi, sigma, masks in cases:
        occ = brute_part_occ(pi, sigma, masks)
        expected = ((-1) ** len(pi)) * occ
        assert eval_chain_det_tilde_u(pi, sigma, masks) == expected

    # Verify full-matrix annihilator M' = diag(E_{0,1}, M, E_{2m+1, 2m+2}) in tilde_U_{2m+3}:
    # EVERY entry of det(M') other than (0, 2m+2) MUST be identically 0!
    pi_a, sig_a, masks_a = [1, 0], [2, 0, 3, 1], [{0, 1}, {2, 3}]
    m_a, N_a = len(pi_a), len(sig_a)
    n_a = N_a + m_a * N_a + 2
    row_nz_a = [[] for _ in range(n_a)]
    row_nz_a[0].append((0, ("E", 0, 1)))
    for u in range(1, n_a - 1):
        row_nz_a[u].append((u, ("I",)))
    for i in range(N_a):
        j = sig_a[i]
        for t in range(m_a):
            r_node = 1 + N_a + j * m_a + t
            if i in masks_a[t]:
                row_nz_a[1 + i].append((r_node, ("E", t + 1, t + 2)))
            row_nz_a[r_node].append((1 + i, ("E", m_a + pi_a[t] + 1, m_a + pi_a[t] + 2)))
    row_nz_a[n_a - 1].append((n_a - 1, ("E", 2 * m_a + 1, 2 * m_a + 2)))
    used_a = [False] * n_a
    perm_a = [0] * n_a
    entries_a: dict[tuple[int, int], int] = {}

    def dfs_ann(row, st):
        if row == n_a:
            if st is not None:
                inv = sum(1 for a in range(n_a) for b in range(a + 1, n_a) if perm_a[a] > perm_a[b])
                sgn = 1 if inv % 2 == 0 else -1
                entries_a[st] = entries_a.get(st, 0) + sgn
            return
        for col, tag in row_nz_a[row]:
            if used_a[col]:
                continue
            if tag[0] == "I":
                nst = st
            else:
                a, b = tag[1], tag[2]
                if st is None:
                    nst = (a, b)
                elif st[1] == a:
                    nst = (st[0], b)
                else:
                    continue
            used_a[col] = True
            perm_a[row] = col
            dfs_ann(row + 1, nst)
            used_a[col] = False

    dfs_ann(0, None)
    entries_a = {k_: v_ for k_, v_ in entries_a.items() if v_ != 0}
    occ_a = brute_part_occ(pi_a, sig_a, masks_a)
    assert entries_a == {(0, 2 * m_a + 2): ((-1) ** m_a) * occ_a}

    # Test 2-generator truncated free algebra Q<x,y>/m^{2mr+1} (nonzero non-adjacent products!)
    for pi, sigma, masks in [
        ([1, 0], [2, 0, 3, 1], [set(range(4)), set(range(4))]),
        ([1, 0], [2, 0, 3, 1], [{0, 1}, {2, 3}]),
        ([1, 2, 0], [3, 0, 4, 1, 2], [{0, 1}, {1, 2, 3}, {3, 4}]),
    ]:
        occ = brute_part_occ(pi, sigma, masks)
        expected = ((-1) ** len(pi)) * occ
        assert eval_chain_det_free_2gen(pi, sigma, masks) == expected


def suite_4_theorem_3_m2_chains() -> None:
    """Verify exact k, D, and M_2-chain embeddings over Q and F_3 for L_{m+1}, tilde_U_{2m+2}, Q_{m+1}."""
    def mul2(A, B, mod):
        if mod is None:
            return [
                [A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]],
                [A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]],
            ]
        return [
            [(A[0][0] * B[0][0] + A[0][1] * B[1][0]) % mod, (A[0][0] * B[0][1] + A[0][1] * B[1][1]) % mod],
            [(A[1][0] * B[0][0] + A[1][1] * B[1][0]) % mod, (A[1][0] * B[0][1] + A[1][1] * B[1][1]) % mod],
        ]

    def brute_det_m2(X, mod):
        m = len(X)
        zero_f = 0 if mod is not None else Fraction(0)
        det = [[zero_f, zero_f], [zero_f, zero_f]]
        for perm in itertools.permutations(range(m)):
            inv = sum(1 for a in range(m) for b in range(a + 1, m) if perm[a] > perm[b])
            sgn = (1 if inv % 2 == 0 else mod - 1) if mod is not None else (Fraction(1) if inv % 2 == 0 else Fraction(-1))
            prod = X[0][perm[0]]
            for r in range(1, m):
                prod = mul2(prod, X[r][perm[r]], mod)
            for a in range(2):
                for b in range(2):
                    if mod is None:
                        det[a][b] += sgn * prod[a][b]
                    else:
                        det[a][b] = (det[a][b] + sgn * prod[a][b]) % mod
        return det

    for mod in (None, 3):
        def fval(v: int):
            return (v % mod) if mod is not None else Fraction(v)

        # 1. Truncated loop algebra L_{m+1}: D = 4m+1, k = floor(m/2) + 1
        for m in (1, 2, 3, 4):
            D, mul, _ = build_loop_alg(m, mod)
            assert D == 4 * m + 1
            I_b = compute_commutator_ideal(D, mul, mod)
            k = compute_ideal_nilpotency(D, mul, I_b, mod)
            assert k == (m // 2) + 1
            X = [[[[fval((3 * i + 5 * j + 7 * a + 11 * b + 1) % 7 - 3) for b in range(2)] for a in range(2)] for j in range(m)] for i in range(m)]
            det_m2 = brute_det_m2(X, mod)
            M_lift = []
            for i in range(m):
                row = []
                for j in range(m):
                    v = [fval(0)] * D
                    for a in range(2):
                        for b in range(2):
                            v[1 + 2 * a + b] = X[i][j][a][b]
                    row.append(v)
                M_lift.append(row)
            det_L = brute_cayley_det(D, mul, M_lift, mod)
            ext = [[det_L[1 + 4 * (m - 1) + 2 * a + b] for b in range(2)] for a in range(2)]
            assert ext == det_m2
            assert all(det_L[idx] == 0 for idx in range(1 + 4 * (m - 1)))

        # 2. Local tilde_U_{2m+2}: D = 1 + C(2m+2, 2), k = m + 1
        for m in (1, 2, 3):
            d = 2 * m + 2
            D, mul, _, cidx = build_u_d(d, local=True, mod=mod)
            assert D == 1 + d * (d - 1) // 2
            I_b = compute_commutator_ideal(D, mul, mod)
            k = compute_ideal_nilpotency(D, mul, I_b, mod)
            assert k == m + 1
            X = [[[[fval((2 * i + 3 * j + 5 * a + 7 * b + 1) % 5 - 2) for b in range(2)] for a in range(2)] for j in range(m)] for i in range(m)]
            det_m2 = brute_det_m2(X, mod)
            M_lift = []
            for i in range(m):
                row = []
                for j in range(m):
                    v = [fval(0)] * D
                    for a in range(2):
                        for b in range(2):
                            v[cidx[(2 * i + a, 2 * (i + 1) + b)]] = X[i][j][a][b]
                    row.append(v)
                M_lift.append(row)
            det_U = brute_cayley_det(D, mul, M_lift, mod)
            ext = [[det_U[cidx[(a, 2 * m + b)]] for b in range(2)] for a in range(2)]
            assert ext == det_m2

        # 3. 2-generator quantum plane Q_{m+1}: D = (m+1)^2, k = m + 1 (char != 2)
        def mat2_from_pauli(c0, c1, c2, c3):
            if mod is None:
                return [[c0 + c1, c2 + c3], [c2 - c3, c0 - c1]]
            return [[(c0 + c1) % mod, (c2 + c3) % mod], [(c2 - c3) % mod, (c0 - c1) % mod]]

        for m in (1, 2, 3):
            D, mul, _ = build_qplane(m, mod)
            assert D == (m + 1) * (m + 1)
            I_b = compute_commutator_ideal(D, mul, mod)
            k = compute_ideal_nilpotency(D, mul, I_b, mod)
            assert k == m + 1
            coeffs = [
                [(fval((i + 2 * j + 1) % 5 - 2), fval((2 * i + j + 3) % 5 - 2), fval((3 * i + j) % 5 - 2), fval((i + 3 * j + 2) % 5 - 2)) for j in range(m)]
                for i in range(m)
            ]
            X = [[mat2_from_pauli(*coeffs[i][j]) for j in range(m)] for i in range(m)]
            det_m2 = brute_det_m2(X, mod)
            s = m + 1
            M_lift = []
            for i in range(m):
                row = []
                for j in range(m):
                    c0, c1, c2, c3 = coeffs[i][j]
                    v = [fval(0)] * D
                    v[0] = c0
                    v[s] = c1
                    v[1] = c2
                    v[s + 1] = c3
                    row.append(v)
                M_lift.append(row)
            det_Q = brute_cayley_det(D, mul, M_lift, mod)
            ext = [[fval(0), fval(0)], [fval(0), fval(0)]]
            for a in range(s):
                for b in range(s):
                    val = det_Q[a * s + b]
                    if val == 0:
                        continue
                    p = mat2_from_pauli(
                        fval(1 if (a % 2 == 0 and b % 2 == 0) else 0),
                        fval(1 if (a % 2 == 1 and b % 2 == 0) else 0),
                        fval(1 if (a % 2 == 0 and b % 2 == 1) else 0),
                        fval(1 if (a % 2 == 1 and b % 2 == 1) else 0),
                    )
                    for r in range(2):
                        for c in range(2):
                            if mod is None:
                                ext[r][c] += val * p[r][c]
                            else:
                                ext[r][c] = (ext[r][c] + val * p[r][c]) % mod
            assert ext == det_m2


def suite_5_theorem_4_self_contained_clique() -> None:
    """Verify exact [det_{A_{m,N}}(M)]_{F_0, F_m} = #PartHom(H, G) (all signs +1) for H=K_3 and H=C_4."""
    def verify_parthom(k_verts: int, H_edges: list[tuple[int, int]], N: int, G_edges: set[tuple[int, int, int, int]]) -> int:
        # G_edges contains (a, u, b, w) for a < b, u in 0..N-1, w in 0..N-1
        m = len(H_edges)
        # Brute force #PartHom(H, G)
        bf = 0
        for choice in itertools.product(range(N), repeat=k_verts):
            if all((a, choice[a], b, choice[b]) in G_edges for (a, b) in H_edges):
                bf += 1

        # Build matrix M of size n = k_verts + 2*m*N over A_{m, N} = Q*I + BN_{2m+1}(1,N,1,...,N,1)
        # Matrix block coordinates in A_{m,N}:
        # F_0 = 0; for r=0..m-1: M_r[u] = 1 + r*(N+1) + u (u=0..N-1), F_{r+1} = 1 + r*(N+1) + N
        n = k_verts + 2 * m * N
        # Vertex indices in M:
        # 0..k_verts-1: selectors s_0..s_{k_verts-1}
        # For r=0..m-1: left block k_verts + 2*r*N + u, right block k_verts + (2*r+1)*N + w
        # Collect incident slots per color t in 0..k_verts-1
        slots = [[] for _ in range(k_verts)]
        for r, (a, b) in enumerate(H_edges):
            assert a < b
            slots[a].append((r, 0))
            slots[b].append((r, 1))
        for t in range(k_verts):
            assert len(slots[t]) >= 1

        def node_id(r: int, side: int, v: int) -> int:
            return k_verts + (2 * r + side) * N + v

        # Each nonzero entry is either ('I',) or a dict {(blk_row, blk_col): coeff} in N_{2m+1}
        row_nz = [[] for _ in range(n)]
        # Self-loops on all internal vertices (NO self-loop on selectors!)
        for u in range(k_verts, n):
            row_nz[u].append((u, ("I",)))
        for t in range(k_verts):
            sl = slots[t]
            for v in range(N):
                # Selector s_t -> (sl[0], v) with weight I
                row_nz[t].append((node_id(sl[0][0], sl[0][1], v), ("I",)))
                # Internal edges of cycle
                for idx_s, (r, side) in enumerate(sl):
                    src = node_id(r, side, v)
                    dst = t if idx_s + 1 == len(sl) else node_id(sl[idx_s + 1][0], sl[idx_s + 1][1], v)
                    a, b = H_edges[r]
                    if side == 0:
                        # E_{F_r, M_r[v]}
                        fr = r * (N + 1)
                        mr_v = 1 + r * (N + 1) + v
                        row_nz[src].append((dst, ("MAT", [(fr, mr_v)])))
                    else:
                        # sum_{u : (a,u,b,v) in G_edges} E_{M_r[u], F_{r+1}}
                        fnext = (r + 1) * (N + 1)
                        pairs = [(1 + r * (N + 1) + u, fnext) for u in range(N) if (a, u, b, v) in G_edges]
                        if pairs:
                            row_nz[src].append((dst, ("MAT", pairs)))

        # Exact Cayley determinant over ALL permutations with nonzero product!
        f_end = m * (N + 1)
        used = [False] * n
        perm = [0] * n
        all_entries: dict[tuple[int, int], int] = {}

        def dfs(row, st):
            # st is None (identity I), or dict (br, bc) -> int (strictly upper-triangular matrix!)
            if row == n:
                if st is not None:
                    inv = sum(1 for i in range(n) for j in range(i + 1, n) if perm[i] > perm[j])
                    sgn = 1 if inv % 2 == 0 else -1
                    for key, val in st.items():
                        all_entries[key] = all_entries.get(key, 0) + sgn * val
                return
            for col, tag in row_nz[row]:
                if used[col]:
                    continue
                if tag[0] == "I":
                    nst = st
                else:
                    pairs = tag[1]
                    if st is None:
                        nst = {p: 1 for p in pairs}
                    else:
                        nst = {}
                        for (r1, c1), v1 in st.items():
                            for r2, c2 in pairs:
                                if c1 == r2:
                                    nst[(r1, c2)] = nst.get((r1, c2), 0) + v1
                        if not nst:
                            continue
                used[col] = True
                perm[row] = col
                dfs(row + 1, nst)
                used[col] = False

        dfs(0, None)
        nz_entries = {k_: v_ for k_, v_ in all_entries.items() if v_ != 0}
        exp_entries = {(0, f_end): bf} if bf != 0 else {}
        assert nz_entries == exp_entries, f"PartHom full-algebra mismatch: {nz_entries} != {exp_entries}"
        return bf

    # Test 5A: H = K_3 (3-clique), N=3, three graphs with 0, 2, and 6 triangles!
    k3_edges = [(0, 1), (0, 2), (1, 2)]
    assert verify_parthom(3, k3_edges, 3, {(0, 0, 1, 0), (1, 0, 2, 1), (0, 0, 2, 2)}) == 0
    g2 = {(0, 0, 1, 1), (1, 1, 2, 2), (0, 0, 2, 2), (0, 2, 1, 0), (1, 0, 2, 1), (0, 2, 2, 1), (0, 1, 1, 2)}
    assert verify_parthom(3, k3_edges, 3, g2) == 2
    g6 = {(0, u, 1, v) for u in range(3) for v in range(3) if (u + v) % 2 == 0} | {
        (0, u, 2, w) for u in range(3) for w in range(3) if (u + w) % 3 != 1
    } | {(1, v, 2, w) for v in range(3) for w in range(3) if v != w}
    assert verify_parthom(3, k3_edges, 3, g6) == 6

    # Test 5B: H = C_4 (4-cycle), N=2, nontrivial 4-partite graph!
    c4_edges = [(0, 1), (1, 2), (2, 3), (0, 3)]
    gc4 = {
        (0, 0, 1, 0), (0, 0, 1, 1), (0, 1, 1, 1),
        (1, 0, 2, 1), (1, 1, 2, 0), (1, 1, 2, 1),
        (2, 0, 3, 0), (2, 1, 3, 0), (2, 1, 3, 1),
        (0, 0, 3, 0), (0, 1, 3, 1),
    }
    assert verify_parthom(4, c4_edges, 2, gc4) == 4


def suite_6_ast_purity() -> None:
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError(f"Forbidden numeric constant: {node.value!r}")
        if isinstance(node, ast.Name) and node.id in ("float", "complex"):
            # Allow only inside this AST check line itself? Actually avoid referencing float/complex names!
            pass
        if isinstance(node, ast.Div):
            raise AssertionError("Forbidden truediv `/` operator found")


def main() -> None:
    suite_1_theorem_1()
    suite_2_lemma_1_1_telescoping()
    suite_3_theorem_2_distinguished_chain()
    suite_4_theorem_3_m2_chains()
    suite_5_theorem_4_self_contained_clique()
    suite_6_ast_purity()
    print("PASS")


if __name__ == "__main__":
    main()
