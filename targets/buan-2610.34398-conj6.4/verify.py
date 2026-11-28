#!/usr/bin/env python3
"""
Exact-arithmetic verification of Buan-Hanson-Marsh (arXiv:2610.34398v1) Conjecture 6.4
(conj:nonisbijection): Delta_{mQ} coincides with Nonis's induction sigma = Lambda tensor_{kQ} -.

Tests exact Q-algebra representation categories for:
1. R = Q[x]/(x^2) with Q = A_2, A_3 (0->1->2), A_3 bipartite (0->1<-2)
2. R = Q[x]/(x^3) with Q = A_2, A_3 (0->1->2)
3. R = Q[x,y]/(x^2, xy, y^2) (non-uniserial, non-Frobenius local algebra) with Q = A_2, A_3
Verifies Lemma 1 (tau commutation with D(R)), Lemma 2 (single-step lift Z = R tensor C),
and Delta_{mQ} = sigma across all tau-exceptional sequences of length 1..rk(Q).
"""

from fractions import Fraction
from itertools import combinations, permutations
import random
import time


def rref_frac(M):
    if not M or not M[0]:
        return [list(r) for r in M], []
    m, n = len(M), len(M[0])
    A = [[Fraction(x) for x in row] for row in M]
    pivots = []
    r = 0
    for c in range(n):
        if r >= m:
            break
        piv = next((i for i in range(r, m) if A[i][c] != 0), None)
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        inv = Fraction(1) / A[r][c]
        A[r] = [x * inv for x in A[r]]
        for i in range(m):
            if i != r and A[i][c] != 0:
                fac = A[i][c]
                A[i] = [A[i][j] - fac * A[r][j] for j in range(n)]
        pivots.append(c)
        r += 1
    return A, pivots


def nullspace_frac(M):
    if not M:
        return []
    n = len(M[0])
    A, pivots = rref_frac(M)
    piv_set = set(pivots)
    basis = []
    for c in range(n):
        if c in piv_set:
            continue
        vec = [Fraction(0)] * n
        vec[c] = Fraction(1)
        for idx, pc in enumerate(pivots):
            vec[pc] = -A[idx][c]
        basis.append(vec)
    return basis


def mat_mul(A, B):
    m, k, n = len(A), len(B), (len(B[0]) if B else 0)
    if m == 0 or n == 0:
        return [[Fraction(0)] * n for _ in range(m)]
    return [[sum(A[i][t] * B[t][j] for t in range(k)) for j in range(n)] for i in range(m)]


def mat_T(A):
    if not A:
        return []
    m, n = len(A), len(A[0])
    return [[A[i][j] for i in range(m)] for j in range(n)]


def solve_linear_system(A, b):
    m = len(A)
    n = len(A[0]) if m > 0 else 0
    aug = [list(A[i]) + [Fraction(b[i])] for i in range(m)]
    R, pivots = rref_frac(aug)
    for i in range(len(pivots), m):
        if R[i][n] != 0:
            return None
    if any(p == n for p in pivots):
        return None
    x = [Fraction(0)] * n
    for row_idx, pc in enumerate(pivots):
        x[pc] = R[row_idx][n]
    return x


class Algebra:
    def __init__(self, n, basis_names, src, tgt, mult):
        self.n = n
        self.D = len(basis_names)
        self.names = basis_names
        self.src = src
        self.tgt = tgt
        self.mult = mult

    def zero_module(self):
        return Module(self, [0] * self.n, {})

    def proj_module(self, i):
        by_v = [[] for _ in range(self.n)]
        pos = {}
        for k in range(self.D):
            if self.src[k] == i:
                v = self.tgt[k]
                pos[k] = len(by_v[v])
                by_v[v].append(k)
        dims = [len(by_v[v]) for v in range(self.n)]
        actions = {}
        for k in range(self.D):
            u, v = self.src[k], self.tgt[k]
            if dims[u] == 0 or dims[v] == 0:
                continue
            mat = [[Fraction(0)] * dims[u] for _ in range(dims[v])]
            for col_idx, bk in enumerate(by_v[u]):
                for res_k, coeff in self.mult[k][bk].items():
                    if coeff != 0:
                        mat[pos[res_k]][col_idx] += coeff
            actions[k] = mat
        return Module(self, dims, actions)

    @classmethod
    def from_quiver_monomial(cls, n, arrows, zero_paths, max_len=20):
        path_list = [("id", i) for i in range(n)]
        path_to_idx = {("id", i): i for i in range(n)}
        src = list(range(n))
        tgt = list(range(n))
        cur_paths = []
        for idx, (_, u, v) in enumerate(arrows):
            p = (idx,)
            if p not in zero_paths:
                cur_paths.append((p, u, v))
                path_to_idx[p] = len(path_list)
                path_list.append(p)
                src.append(u)
                tgt.append(v)
        for _ in range(2, max_len + 1):
            nxt_paths = []
            for p, pu, pv in cur_paths:
                for idx, (_, u, v) in enumerate(arrows):
                    if u == pv:
                        np_ = p + (idx,)
                        if not any(np_[a:b] in zero_paths for a in range(len(np_)) for b in range(a + 1, len(np_) + 1)):
                            nxt_paths.append((np_, pu, v))
                            path_to_idx[np_] = len(path_list)
                            path_list.append(np_)
                            src.append(pu)
                            tgt.append(v)
            if not nxt_paths:
                break
            cur_paths = nxt_paths
        D = len(path_list)
        names = [f"e{p[1]}" if p[0] == "id" else "".join(arrows[x][0] for x in reversed(p)) for p in path_list]
        mult = [[{} for _ in range(D)] for _ in range(D)]
        for a in range(D):
            for b in range(D):
                if src[a] != tgt[b]:
                    continue
                pa, pb = path_list[a], path_list[b]
                if pa[0] == "id":
                    mult[a][b] = {b: Fraction(1)}
                elif pb[0] == "id":
                    mult[a][b] = {a: Fraction(1)}
                else:
                    comp = pb + pa
                    if comp in path_to_idx:
                        mult[a][b] = {path_to_idx[comp]: Fraction(1)}
        return cls(n, names, src, tgt, mult)


class Module:
    def __init__(self, alg, dims, actions):
        self.alg = alg
        self.dims = tuple(dims)
        self.tot = sum(dims)
        self.actions = {}
        for k in range(alg.D):
            u, v = alg.src[k], alg.tgt[k]
            if dims[u] == 0 or dims[v] == 0:
                continue
            if k < alg.n:
                self.actions[k] = [[Fraction(1) if r == c else Fraction(0) for c in range(dims[u])] for r in range(dims[v])]
            elif k in actions:
                self.actions[k] = actions[k]

    def get_act(self, k):
        u, v = self.alg.src[k], self.alg.tgt[k]
        if k in self.actions:
            return self.actions[k]
        return [[Fraction(0)] * self.dims[u] for _ in range(self.dims[v])]

    def direct_sum(self, other):
        dims = [self.dims[i] + other.dims[i] for i in range(self.alg.n)]
        actions = {}
        for k in range(self.alg.n, self.alg.D):
            u, v = self.alg.src[k], self.alg.tgt[k]
            if dims[u] == 0 or dims[v] == 0:
                continue
            A, B = self.get_act(k), other.get_act(k)
            mat = [[Fraction(0)] * dims[u] for _ in range(dims[v])]
            for r in range(self.dims[v]):
                for c in range(self.dims[u]):
                    mat[r][c] = A[r][c]
            for r in range(other.dims[v]):
                for c in range(other.dims[u]):
                    mat[self.dims[v] + r][self.dims[u] + c] = B[r][c]
            actions[k] = mat
        return Module(self.alg, dims, actions)


def hom_basis(X, Y):
    alg = X.alg
    n = alg.n
    offsets = []
    tot_vars = 0
    for v in range(n):
        offsets.append(tot_vars)
        tot_vars += Y.dims[v] * X.dims[v]
    if tot_vars == 0:
        return []
    eqs = []
    for k in range(n, alg.D):
        u, v = alg.src[k], alg.tgt[k]
        if X.dims[u] == 0 or Y.dims[v] == 0:
            continue
        Xk, Yk = X.get_act(k), Y.get_act(k)
        for r in range(Y.dims[v]):
            for c in range(X.dims[u]):
                row = [Fraction(0)] * tot_vars
                if Y.dims[u] > 0 and X.dims[u] > 0:
                    off_u = offsets[u]
                    for t in range(Y.dims[u]):
                        if Yk[r][t] != 0:
                            row[off_u + t * X.dims[u] + c] += Yk[r][t]
                if Y.dims[v] > 0 and X.dims[v] > 0:
                    off_v = offsets[v]
                    for s in range(X.dims[v]):
                        if Xk[s][c] != 0:
                            row[off_v + r * X.dims[v] + s] -= Xk[s][c]
                if any(val != 0 for val in row):
                    eqs.append(row)
    if not eqs:
        basis_vecs = [[Fraction(1) if j == idx else Fraction(0) for j in range(tot_vars)] for idx in range(tot_vars)]
    else:
        basis_vecs = nullspace_frac(eqs)
    res = []
    for vec in basis_vecs:
        mats = []
        for v in range(n):
            dv_y, dv_x, off = Y.dims[v], X.dims[v], offsets[v]
            mats.append([[vec[off + r * dv_x + c] for c in range(dv_x)] for r in range(dv_y)])
        res.append(mats)
    return res


def compose_homs(psi, phi):
    res = []
    for v in range(len(phi)):
        rows = len(psi[v])
        cols = len(phi[v][0]) if phi[v] and phi[v][0] else 0
        if rows == 0 or cols == 0 or not phi[v] or not psi[v][0]:
            res.append([[Fraction(0)] * cols for _ in range(rows)])
        else:
            res.append(mat_mul(psi[v], phi[v]))
    return res


def hom_dim(X, Y):
    return len(hom_basis(X, Y))


def are_isomorphic(X, Y):
    if X.dims != Y.dims:
        return False
    if X.tot == 0:
        return True
    hb = hom_basis(X, Y)
    if not hb:
        return False
    rng = random.Random(123)
    for trial in range(12):
        coeffs = [Fraction(1 if i == trial else 0) for i in range(len(hb))] if trial < len(hb) else [Fraction(rng.randint(-5, 5)) for _ in hb]
        ok = True
        for v in range(X.alg.n):
            d = X.dims[v]
            if d == 0:
                continue
            M = [[sum(coeffs[t] * hb[t][v][r][c] for t in range(len(hb))) for c in range(d)] for r in range(d)]
            if len(rref_frac(M)[1]) != d:
                ok = False
                break
        if ok:
            return True
    return False


def top_module(X):
    alg, n = X.alg, X.alg.n
    top_dims, proj_mats = [], []
    for v in range(n):
        dv = X.dims[v]
        if dv == 0:
            top_dims.append(0)
            proj_mats.append([])
            continue
        cols = []
        for k in range(n, alg.D):
            if alg.tgt[k] != v or X.dims[alg.src[k]] == 0:
                continue
            Xk = X.get_act(k)
            for c in range(X.dims[alg.src[k]]):
                col = [Xk[r][c] for r in range(dv)]
                if any(x != 0 for x in col):
                    cols.append(col)
        if not cols:
            top_dims.append(dv)
            proj_mats.append(list(range(dv)))
        else:
            _, pivs = rref_frac(cols)
            piv_set = set(pivs)
            free_cols = [c for c in range(dv) if c not in piv_set]
            top_dims.append(len(free_cols))
            proj_mats.append(free_cols)
    return tuple(top_dims), proj_mats


def minimal_proj_cover(X):
    alg, n = X.alg, X.alg.n
    top_dims, free_cols_by_v = top_module(X)
    P_indices, P_mods, img_vecs_by_P = [], [], []
    for i in range(n):
        if top_dims[i] == 0:
            continue
        for g in free_cols_by_v[i]:
            P_indices.append(i)
            Pi = alg.proj_module(i)
            P_mods.append(Pi)
            mats = []
            for v in range(n):
                bks = [k for k in range(alg.D) if alg.src[k] == i and alg.tgt[k] == v]
                dv_x, dv_p = X.dims[v], len(bks)
                if dv_x == 0 or dv_p == 0:
                    mats.append([[Fraction(0)] * dv_p for _ in range(dv_x)])
                else:
                    mat = [[Fraction(0)] * dv_p for _ in range(dv_x)]
                    for c, bk in enumerate(bks):
                        Xk = X.get_act(bk)
                        for r in range(dv_x):
                            mat[r][c] = Xk[r][g]
                    mats.append(mat)
            img_vecs_by_P.append(mats)
    if not P_mods:
        return [], alg.zero_module(), [[] for _ in range(n)]
    P0 = P_mods[0]
    for pm in P_mods[1:]:
        P0 = P0.direct_sum(pm)
    surj = []
    for v in range(n):
        dv_x = X.dims[v]
        tot_c = sum(pm.dims[v] for pm in P_mods)
        if dv_x == 0 or tot_c == 0:
            surj.append([[Fraction(0)] * tot_c for _ in range(dv_x)])
        else:
            row_blocks = [img_vecs_by_P[t][v] for t in range(len(P_mods))]
            surj.append([[x for blk in row_blocks for x in blk[r]] for r in range(dv_x)])
    return P_indices, P0, surj


def kernel_module_with_inc(alg, A, B, phi):
    n = alg.n
    ker_basis = []
    for v in range(n):
        if A.dims[v] == 0:
            ker_basis.append([])
        elif B.dims[v] == 0:
            ker_basis.append([[Fraction(1) if r == c else Fraction(0) for r in range(A.dims[v])] for c in range(A.dims[v])])
        else:
            ker_basis.append(nullspace_frac(phi[v]))
    dims = [len(ker_basis[v]) for v in range(n)]
    actions = {}
    for k in range(n, alg.D):
        u, v = alg.src[k], alg.tgt[k]
        if dims[u] == 0 or dims[v] == 0:
            continue
        Xk = A.get_act(k)
        B_mat = [[ker_basis[v][c][r] for c in range(dims[v])] for r in range(A.dims[v])]
        cols = []
        for vec in ker_basis[u]:
            img = [sum(Xk[r][t] * vec[t] for t in range(A.dims[u])) for r in range(A.dims[v])]
            coords = solve_linear_system(B_mat, img)
            assert coords is not None
            cols.append(coords)
        actions[k] = [[cols[c][r] for c in range(dims[u])] for r in range(dims[v])]
    inc = [
        [[Fraction(0)] * dims[v] for _ in range(A.dims[v])] if (A.dims[v] == 0 or dims[v] == 0)
        else [[ker_basis[v][c][r] for c in range(dims[v])] for r in range(A.dims[v])]
        for v in range(n)
    ]
    return Module(alg, dims, actions), inc


def image_module(alg, A, B, phi):
    n = alg.n
    img_basis = []
    for v in range(n):
        if A.dims[v] == 0 or B.dims[v] == 0:
            img_basis.append([])
            continue
        R, pivs = rref_frac(mat_T(phi[v]))
        img_basis.append([R[i] for i in range(len(pivs))])
    dims = [len(img_basis[v]) for v in range(n)]
    actions = {}
    for k in range(n, alg.D):
        u, v = alg.src[k], alg.tgt[k]
        if dims[u] == 0 or dims[v] == 0:
            continue
        Bk = B.get_act(k)
        B_mat = [[img_basis[v][c][r] for c in range(dims[v])] for r in range(B.dims[v])]
        cols = []
        for vec in img_basis[u]:
            img = [sum(Bk[r][t] * vec[t] for t in range(B.dims[u])) for r in range(B.dims[v])]
            coords = solve_linear_system(B_mat, img)
            assert coords is not None
            cols.append(coords)
        actions[k] = [[cols[c][r] for c in range(dims[u])] for r in range(dims[v])]
    return Module(alg, dims, actions)


def cokernel_with_proj(alg, A, B, phi):
    n = alg.n
    im_pivs, free_basis = [], []
    for v in range(n):
        dv_b = B.dims[v]
        if dv_b == 0:
            im_pivs.append(([], [])); free_basis.append([]); continue
        if A.dims[v] == 0:
            im_pivs.append(([], [])); free_basis.append(list(range(dv_b))); continue
        R, pivs = rref_frac(mat_T(phi[v]))
        im_pivs.append((R[:len(pivs)], pivs))
        piv_set = set(pivs)
        free_basis.append([c for c in range(dv_b) if c not in piv_set])
    dims = [len(free_basis[v]) for v in range(n)]

    def pv(v, w):
        R, pivs = im_pivs[v]
        vec = list(w)
        for row, p in zip(R, pivs):
            if vec[p] != 0:
                fac = vec[p]
                for j in range(len(vec)):
                    vec[j] -= fac * row[j]
        return [vec[c] for c in free_basis[v]]

    actions = {}
    for k in range(n, alg.D):
        u, v = alg.src[k], alg.tgt[k]
        if dims[u] == 0 or dims[v] == 0:
            continue
        Bk = B.get_act(k)
        cols = [pv(v, [Bk[r][c_idx] for r in range(B.dims[v])]) for c_idx in free_basis[u]]
        actions[k] = [[cols[c][r] for c in range(dims[u])] for r in range(dims[v])]
    proj = []
    for v in range(n):
        dv_b, dv_c = B.dims[v], dims[v]
        if dv_b == 0 or dv_c == 0:
            proj.append([[Fraction(0)] * dv_b for _ in range(dv_c)])
        else:
            cols = [pv(v, [Fraction(1) if r == c_idx else Fraction(0) for r in range(dv_b)]) for c_idx in range(dv_b)]
            proj.append([[cols[c][r] for c in range(dv_b)] for r in range(dv_c)])
    return Module(alg, dims, actions), proj


def nakayama_proj(alg, i):
    by_v = [[] for _ in range(alg.n)]
    pos = {}
    for k in range(alg.D):
        if alg.tgt[k] == i:
            v = alg.src[k]
            pos[k] = len(by_v[v])
            by_v[v].append(k)
    dims = [len(by_v[v]) for v in range(alg.n)]
    actions = {}
    for k in range(alg.n, alg.D):
        u, v = alg.src[k], alg.tgt[k]
        if dims[u] == 0 or dims[v] == 0:
            continue
        mat = [[Fraction(0)] * dims[u] for _ in range(dims[v])]
        for r, bm in enumerate(by_v[v]):
            for bt, coeff in alg.mult[bm][k].items():
                if coeff != 0:
                    mat[r][pos[bt]] += coeff
        actions[k] = mat
    return Module(alg, dims, actions)


def tau_module(X):
    alg = X.alg
    if X.tot == 0:
        return alg.zero_module()
    p0_idx, P0, surj0 = minimal_proj_cover(X)
    omega1, inc1 = kernel_module_with_inc(alg, P0, X, surj0)
    if omega1.tot == 0:
        return alg.zero_module()
    p1_idx, P1, surj1 = minimal_proj_cover(omega1)
    d1 = compose_homs(inc1, surj1)
    I1_mods = [nakayama_proj(alg, i) for i in p1_idx]
    I0_mods = [nakayama_proj(alg, i) for i in p0_idx]
    I1 = alg.zero_module()
    for m in I1_mods:
        I1 = I1.direct_sum(m)
    I0 = alg.zero_module()
    for m in I0_mods:
        I0 = I0.direct_sum(m)
    p1_v_off, off = [], [0] * alg.n
    for i in p1_idx:
        pm = alg.proj_module(i); p1_v_off.append(list(off))
        for v in range(alg.n): off[v] += pm.dims[v]
    p0_v_off, off0 = [], [0] * alg.n
    for j in p0_idx:
        pm = alg.proj_module(j); p0_v_off.append(list(off0))
        for v in range(alg.n): off0[v] += pm.dims[v]
    e_pos = {i: [k for k in range(alg.D) if alg.src[k] == i and alg.tgt[k] == i].index(i) for i in range(alg.n)}
    Pj_at_i = {(j, i): [k for k in range(alg.D) if alg.src[k] == j and alg.tgt[k] == i] for j in range(alg.n) for i in range(alg.n)}
    Ii_at_v = {(i, v): [k for k in range(alg.D) if alg.tgt[k] == i and alg.src[k] == v] for i in range(alg.n) for v in range(alg.n)}
    Ii_pos = {k_pair: {bk: idx for idx, bk in enumerate(lst)} for k_pair, lst in Ii_at_v.items()}
    i1_v_off, off1 = [], [0] * alg.n
    for im in I1_mods:
        i1_v_off.append(list(off1))
        for v in range(alg.n): off1[v] += im.dims[v]
    i0_v_off, off0_i = [], [0] * alg.n
    for im in I0_mods:
        i0_v_off.append(list(off0_i))
        for v in range(alg.n): off0_i[v] += im.dims[v]
    nu_d1 = [[[Fraction(0)] * I1.dims[v] for _ in range(I0.dims[v])] for v in range(alg.n)]
    for a, i in enumerate(p1_idx):
        col_ei = p1_v_off[a][i] + e_pos[i]
        for b, j in enumerate(p0_idx):
            bks_ji = Pj_at_i[(j, i)]
            a_coeffs = {bk: d1[i][p0_v_off[b][i] + r_loc][col_ei] for r_loc, bk in enumerate(bks_ji) if d1[i][p0_v_off[b][i] + r_loc][col_ei] != 0}
            if not a_coeffs:
                continue
            for v in range(alg.n):
                ys, mpos = Ii_at_v[(j, v)], Ii_pos[(i, v)]
                for r_y, yt in enumerate(ys):
                    for ak, ac in a_coeffs.items():
                        for bm, mc in alg.mult[ak][yt].items():
                            if bm in mpos:
                                nu_d1[v][i0_v_off[b][v] + r_y][i1_v_off[a][v] + mpos[bm]] += ac * mc
    return kernel_module_with_inc(alg, I1, I0, nu_d1)[0]


def trace_quotient_with_proj(U, X):
    alg = X.alg
    if U.tot == 0 or X.tot == 0:
        return X, [[[Fraction(1) if r == c else Fraction(0) for c in range(X.dims[v])] for r in range(X.dims[v])] for v in range(alg.n)]
    hb = hom_basis(U, X)
    if not hb:
        return X, [[[Fraction(1) if r == c else Fraction(0) for c in range(X.dims[v])] for r in range(X.dims[v])] for v in range(alg.n)]
    Ud = U
    for _ in range(len(hb) - 1):
        Ud = Ud.direct_sum(U)
    big_phi = [
        [[Fraction(0)] * (len(hb) * U.dims[v]) for _ in range(X.dims[v])] if (X.dims[v] == 0 or U.dims[v] == 0)
        else [[x for h in hb for x in h[v][r]] for r in range(X.dims[v])]
        for v in range(alg.n)
    ]
    return cokernel_with_proj(alg, Ud, X, big_phi)


def is_in_gen(U, X):
    return trace_quotient_with_proj(U, X)[0].tot == 0


def split_into_indecomposables(M):
    if M.tot == 0:
        return []
    hb = hom_basis(M, M)
    d = len(hb)
    if d == 1:
        return [M]
    def flatten(phi): return [x for v in range(M.alg.n) for row in phi[v] for x in row]
    flat_basis = [flatten(h) for h in hb]
    _, piv_rows = rref_frac(flat_basis)
    sub_B = [[flat_basis[c][r] for c in range(d)] for r in piv_rows]
    aug = [sub_B[i] + [Fraction(1) if i == j else Fraction(0) for j in range(d)] for i in range(d)]
    inv_B = [row[d:] for row in rref_frac(aug)[0]]
    def coeffs(phi):
        fv = flatten(phi); rhs = [fv[r] for r in piv_rows]
        return [sum(inv_B[i][j] * rhs[j] for j in range(d)) for i in range(d)]
    L_mats = [[[coeffs(compose_homs(hb[a], hb[b]))[c] for b in range(d)] for c in range(d)] for a in range(d)]
    G = [[sum(L_mats[a][i][j] * L_mats[b][j][i] for i in range(d) for j in range(d)) for b in range(d)] for a in range(d)]
    if d - len(nullspace_frac(G)) == 1:
        return [M]
    rng = random.Random(77)
    def eval_c(cs):
        return [[[sum(cs[t] * hb[t][v][r][c] for t in range(d)) for c in range(M.dims[v])] for r in range(M.dims[v])] for v in range(M.alg.n)]
    cands = [[Fraction(1 if i == a else 0) for i in range(d)] for a in range(d)] + [[Fraction(rng.randint(-3, 3)) for _ in range(d)] for _ in range(25)]
    for cs in cands:
        x = eval_c(cs); xk = x
        for _ in range(max(1, M.tot)):
            xk = compose_homs(xk, x)
        if any(any(val != 0 for row in mat for val in row) for mat in xk) and not all((M.dims[v] == 0 or len(rref_frac(xk[v])[1]) == M.dims[v]) for v in range(M.alg.n)):
            A = image_module(M.alg, M, M, xk)
            B = kernel_module_with_inc(M.alg, M, M, xk)[0]
            return split_into_indecomposables(A) + split_into_indecomposables(B)
    return [M]


def gen_union(mods):
    U = mods[0]
    for m in mods[1:]:
        U = U.direct_sum(m)
    return U


def find_all_stt(alg):
    ind_mods = []
    def get_id(M):
        for idx, ex in enumerate(ind_mods):
            if are_isomorphic(M, ex):
                return idx
        ind_mods.append(M)
        return len(ind_mods) - 1

    init_T = tuple(sorted(get_id(alg.proj_module(i)) for i in range(alg.n)))
    init_pair = (init_T, frozenset())
    visited = {init_pair}
    queue = [init_pair]
    head = 0
    while head < len(queue):
        T_ids, P_set = queue[head]; head += 1
        for pos, x_id in enumerate(T_ids):
            X = ind_mods[x_id]
            other_ids = [T_ids[k] for k in range(len(T_ids)) if k != pos]
            other_mods = [ind_mods[k] for k in other_ids]
            if other_mods and is_in_gen(gen_union(other_mods), X):
                continue
            # Minimal left approximation cokernel
            def flatten(phi, Y, Xm):
                vec = []
                for v in range(alg.n):
                    if Y.dims[v] == 0 or Xm.dims[v] == 0: continue
                    if not phi[v] or len(phi[v][0]) != Xm.dims[v]:
                        vec.extend([Fraction(0)] * (Y.dims[v] * Xm.dims[v]))
                    else:
                        for row in phi[v]: vec.extend(row)
                return vec
            homs_XM = [hom_basis(X, Ma) for Ma in other_mods]
            chosen = []
            for a, Ma in enumerate(other_mods):
                ha = homs_XM[a]
                if not ha: continue
                hb = hom_basis(Ma, Ma)
                rad_a = []
                if len(hb) > 1:
                    d = len(hb); fb = [flatten(h, Ma, Ma) for h in hb]
                    _, pr = rref_frac(fb)
                    sB = [[fb[c][r] for c in range(d)] for r in pr]
                    aug = [sB[i] + [Fraction(1 if i==j else 0) for j in range(d)] for i in range(d)]
                    iB = [row[d:] for row in rref_frac(aug)[0]]
                    def cc(phi): fv = flatten(phi, Ma, Ma); rhs = [fv[r] for r in pr]; return [sum(iB[i][j]*rhs[j] for j in range(d)) for i in range(d)]
                    Lm = [[[cc(compose_homs(hb[p], hb[q]))[r] for q in range(d)] for r in range(d)] for p in range(d)]
                    G = [[sum(Lm[p][i][j]*Lm[q][j][i] for i in range(d) for j in range(d)) for q in range(d)] for p in range(d)]
                    rad_a = [[[[sum(rv[t]*hb[t][v][r][c] for t in range(d)) for c in range(Ma.dims[v])] for r in range(Ma.dims[v])] for v in range(alg.n)] for rv in nullspace_frac(G)]
                fac_vecs = []
                for b, Mb in enumerate(other_mods):
                    if not homs_XM[b]: continue
                    h_ba = hom_basis(Mb, Ma) if b != a else rad_a
                    for psi in h_ba:
                        for phi in homs_XM[b]:
                            fac_vecs.append(flatten(compose_homs(psi, phi), Ma, X))
                if not fac_vecs:
                    chosen.extend((Ma, phi) for phi in ha)
                else:
                    Rf, pf = rref_frac(fac_vecs)
                    cR, cP = Rf[:len(pf)], list(pf)
                    for phi in ha:
                        w = flatten(phi, Ma, X)
                        for row, p in zip(cR, cP):
                            if w[p] != 0:
                                fac = w[p]
                                for j in range(len(w)): w[j] -= fac * row[j]
                        if any(val != 0 for val in w):
                            chosen.append((Ma, phi))
                            pn = next(j for j, val in enumerate(w) if val != 0)
                            inv = Fraction(1) / w[pn]
                            cR.append([val * inv for val in w]); cP.append(pn)
            if not chosen:
                coker = alg.zero_module()
            else:
                T_tgt = gen_union([m for m, _ in chosen])
                f_map = [
                    [[Fraction(0)] * X.dims[v] for _ in range(T_tgt.dims[v])] if (X.dims[v] == 0 or T_tgt.dims[v] == 0)
                    else [row for _, phi in chosen for row in phi[v]]
                    for v in range(alg.n)
                ]
                coker = cokernel_with_proj(alg, X, T_tgt, f_map)[0]
            if coker.tot == 0:
                new_T = tuple(sorted(other_ids))
                new_P = set(P_set)
                for i in range(alg.n):
                    if i not in new_P and (not other_mods or all(hom_dim(ind_mods[i], m) == 0 for m in other_mods)):
                        new_P.add(i)
                nxt = (new_T, frozenset(new_P))
            else:
                nxt = (tuple(sorted(other_ids + [get_id(split_into_indecomposables(coker)[0])])), P_set)
            if nxt not in visited:
                visited.add(nxt); queue.append(nxt)
    return ind_mods, queue


def tensor_combos_with_proj(M, I_combos):
    alg, n = M.alg, M.alg.n
    if M.tot == 0 or not I_combos:
        return M, [[[Fraction(1) if r == c else Fraction(0) for c in range(M.dims[v])] for r in range(M.dims[v])] for v in range(n)]
    im_pivs, free_basis = [], []
    for v in range(n):
        dv = M.dims[v]
        if dv == 0:
            im_pivs.append(([], [])); free_basis.append([]); continue
        rows = []
        for combo in I_combos:
            by_u = {}
            for k, coeff in combo.items():
                if alg.tgt[k] == v and coeff != 0 and M.dims[alg.src[k]] > 0:
                    by_u.setdefault(alg.src[k], []).append((k, coeff))
            for u, terms in by_u.items():
                du = M.dims[u]
                mat = [[Fraction(0)] * du for _ in range(dv)]
                for k, coeff in terms:
                    Mk = M.get_act(k)
                    for r in range(dv):
                        for c in range(du): mat[r][c] += coeff * Mk[r][c]
                for c in range(du):
                    col = [mat[r][c] for r in range(dv)]
                    if any(x != 0 for x in col): rows.append(col)
        if not rows:
            im_pivs.append(([], [])); free_basis.append(list(range(dv)))
        else:
            R, pivs = rref_frac(rows)
            im_pivs.append((R[:len(pivs)], pivs))
            piv_set = set(pivs)
            free_basis.append([c for c in range(dv) if c not in piv_set])
    dims = [len(free_basis[v]) for v in range(n)]
    def pv(v, w):
        R, pivs = im_pivs[v]; vec = list(w)
        for row, p in zip(R, pivs):
            if vec[p] != 0:
                fac = vec[p]
                for j in range(len(vec)): vec[j] -= fac * row[j]
        return [vec[c] for c in free_basis[v]]
    actions = {}
    for k in range(n, alg.D):
        u, v = alg.src[k], alg.tgt[k]
        if dims[u] == 0 or dims[v] == 0: continue
        Mk = M.get_act(k)
        cols = [pv(v, [Mk[r][c_idx] for r in range(M.dims[v])]) for c_idx in free_basis[u]]
        actions[k] = [[cols[c][r] for c in range(dims[u])] for r in range(dims[v])]
    proj = [
        [[Fraction(0)] * M.dims[v] for _ in range(dims[v])] if (M.dims[v] == 0 or dims[v] == 0)
        else [[cols[c][r] for c in range(M.dims[v])] for r in range(dims[v])]
        for v in range(n)
        for cols in [[pv(v, [Fraction(1) if r == c_idx else Fraction(0) for r in range(M.dims[v])]) for c_idx in range(M.dims[v])]]
    ]
    return Module(alg, dims, actions), proj


def build_end_op_algebra(mods_list):
    m, alg = len(mods_list), mods_list[0].alg
    def flatten(phi, Y, Xm):
        vec = []
        for v in range(alg.n):
            if Y.dims[v] == 0 or Xm.dims[v] == 0: continue
            if not phi[v] or len(phi[v][0]) != Xm.dims[v]: vec.extend([Fraction(0)]*(Y.dims[v]*Xm.dims[v]))
            else:
                for row in phi[v]: vec.extend(row)
        return vec
    basis_names, src, tgt, basis_homs = [], [], [], []
    for a in range(m):
        Qa = mods_list[a]
        basis_names.append(f"e{a}"); src.append(a); tgt.append(a)
        basis_homs.append((a, a, [[[Fraction(1 if r==c else 0) for c in range(Qa.dims[v])] for r in range(Qa.dims[v])] for v in range(alg.n)]))
    for a in range(m):
        Qa = mods_list[a]; hb = hom_basis(Qa, Qa)
        if len(hb) > 1:
            d = len(hb); fb = [flatten(h, Qa, Qa) for h in hb]; _, pr = rref_frac(fb)
            sB = [[fb[c][r] for c in range(d)] for r in pr]
            iB = [row[d:] for row in rref_frac([sB[i] + [Fraction(1 if i==j else 0) for j in range(d)] for i in range(d)])[0]]
            def cc(phi): fv = flatten(phi, Qa, Qa); rhs = [fv[r] for r in pr]; return [sum(iB[i][j]*rhs[j] for j in range(d)) for i in range(d)]
            Lm = [[[cc(compose_homs(hb[p], hb[q]))[r] for q in range(d)] for r in range(d)] for p in range(d)]
            G = [[sum(Lm[p][i][j]*Lm[q][j][i] for i in range(d) for j in range(d)) for q in range(d)] for p in range(d)]
            for idx_r, rv in enumerate(nullspace_frac(G)):
                phi = [[[[sum(rv[t]*hb[t][v][r][c] for t in range(d)) for c in range(Qa.dims[v])] for r in range(Qa.dims[v])] for v in range(alg.n)]][0]
                basis_names.append(f"r{a}_{idx_r}"); src.append(a); tgt.append(a); basis_homs.append((a, a, phi))
        for b in range(m):
            if a == b: continue
            for idx_h, phi in enumerate(hom_basis(mods_list[b], Qa)):
                basis_names.append(f"h_{a}_{b}_{idx_h}"); src.append(a); tgt.append(b); basis_homs.append((a, b, phi))
    D = len(basis_names)
    block_solvers = {}
    for a in range(m):
        for b in range(m):
            idxs = [k for k in range(D) if src[k] == a and tgt[k] == b]
            if idxs:
                fb = [flatten(basis_homs[k][2], mods_list[a], mods_list[b]) for k in idxs]
                _, pr = rref_frac(fb); db = len(idxs)
                sB = [[fb[c][r] for c in range(db)] for r in pr]
                iB = [row[db:] for row in rref_frac([sB[i] + [Fraction(1 if i==j else 0) for j in range(db)] for i in range(db)])[0]]
                block_solvers[(a, b)] = (pr, iB, idxs)
    mult = [[{} for _ in range(D)] for _ in range(D)]
    for k1 in range(D):
        a1, b1, phi1 = basis_homs[k1]
        for k2 in range(D):
            a2, b2, phi2 = basis_homs[k2]
            if a1 != b2 or (a2, b1) not in block_solvers: continue
            pr, iB, idxs = block_solvers[(a2, b1)]
            fv = flatten(compose_homs(phi2, phi1), mods_list[a2], mods_list[b1])
            rhs = [fv[r] for r in pr]
            cs = [sum(iB[i][j]*rhs[j] for j in range(len(idxs))) for i in range(len(idxs))]
            mult[k1][k2] = {idxs[i]: cs[i] for i in range(len(idxs)) if cs[i] != 0}
    return Algebra(m, basis_names, src, tgt, mult), basis_homs


def apply_hom_functor(Gamma, mods_list, basis_homs, X):
    alg, m = X.alg, len(mods_list)
    homs_QX = [hom_basis(Qa, X) for Qa in mods_list]
    dims = [len(h) for h in homs_QX]
    def flatten(phi, Xm, Q):
        vec = []
        for v in range(alg.n):
            if Xm.dims[v] == 0 or Q.dims[v] == 0: continue
            if not phi[v] or len(phi[v][0]) != Q.dims[v]: vec.extend([Fraction(0)]*(Xm.dims[v]*Q.dims[v]))
            else:
                for row in phi[v]: vec.extend(row)
        return vec
    solvers = {}
    for a in range(m):
        da = dims[a]
        if da == 0: continue
        fb = [flatten(h, X, mods_list[a]) for h in homs_QX[a]]
        _, pr = rref_frac(fb)
        sB = [[fb[c][r] for c in range(da)] for r in pr]
        solvers[a] = (pr, [row[da:] for row in rref_frac([sB[i] + [Fraction(1 if i==j else 0) for j in range(da)] for i in range(da)])[0]])
    actions = {}
    for k in range(Gamma.n, Gamma.D):
        a, b, hk = basis_homs[k]
        if dims[a] == 0 or dims[b] == 0: continue
        pr, iB = solvers[b]
        cols = []
        for phi in homs_QX[a]:
            fv = flatten(compose_homs(phi, hk), X, mods_list[b])
            rhs = [fv[r] for r in pr]
            cols.append([sum(iB[i][j]*rhs[j] for j in range(dims[b])) for i in range(dims[b])])
        actions[k] = [[cols[c][r] for c in range(dims[a])] for r in range(dims[b])]
    return Module(Gamma, dims, actions)


def gamma_to_lambda_module(Gamma, Q_list, basis_homs, Z_gamma):
    alg = Q_list[0].alg
    if Z_gamma.tot == 0: return alg.zero_module()
    p0_idx, P0, surj0 = minimal_proj_cover(Z_gamma)
    omega1, inc1 = kernel_module_with_inc(Gamma, P0, Z_gamma, surj0)
    Q_p0 = gen_union([Q_list[i] for i in p0_idx])
    if omega1.tot == 0: return Q_p0
    p1_idx, P1, surj1 = minimal_proj_cover(omega1)
    d1 = compose_homs(inc1, surj1)
    Q_p1 = gen_union([Q_list[i] for i in p1_idx])
    p1_v_off, off = [], [0] * Gamma.n
    for i in p1_idx:
        pm = Gamma.proj_module(i); p1_v_off.append(list(off))
        for v in range(Gamma.n): off[v] += pm.dims[v]
    p0_v_off, off0 = [], [0] * Gamma.n
    for j in p0_idx:
        pm = Gamma.proj_module(j); p0_v_off.append(list(off0))
        for v in range(Gamma.n): off0[v] += pm.dims[v]
    e_pos = {i: [k for k in range(Gamma.D) if Gamma.src[k]==i and Gamma.tgt[k]==i].index(i) for i in range(Gamma.n)}
    Pj_at_i = {(j, i): [k for k in range(Gamma.D) if Gamma.src[k]==j and Gamma.tgt[k]==i] for j in range(Gamma.n) for i in range(Gamma.n)}
    qp1_off, qo1 = [], [0] * alg.n
    for i in p1_idx:
        qp1_off.append(list(qo1))
        for v in range(alg.n): qo1[v] += Q_list[i].dims[v]
    qp0_off, qo0 = [], [0] * alg.n
    for j in p0_idx:
        qp0_off.append(list(qo0))
        for v in range(alg.n): qo0[v] += Q_list[j].dims[v]
    lift_d1 = [[[Fraction(0)] * Q_p1.dims[v] for _ in range(Q_p0.dims[v])] for v in range(alg.n)]
    for a, i in enumerate(p1_idx):
        col_ei = p1_v_off[a][i] + e_pos[i]
        for b, j in enumerate(p0_idx):
            for r_loc, bk in enumerate(Pj_at_i[(j, i)]):
                coeff = d1[i][p0_v_off[b][i] + r_loc][col_ei]
                if coeff == 0: continue
                _, _, phi_k = basis_homs[bk]
                for v in range(alg.n):
                    for r in range(Q_list[j].dims[v]):
                        for c in range(Q_list[i].dims[v]):
                            lift_d1[v][qp0_off[b][v]+r][qp1_off[a][v]+c] += coeff * phi_k[v][r][c]
    return cokernel_with_proj(alg, Q_p1, Q_p0, lift_d1)[0]


def lift_tau_exceptional_seq_combos(alg, I_combos, seq, _cache=None, _red_cache=None):
    t = len(seq)
    if t == 0: return []
    if _cache is None: _cache = find_all_stt(alg)
    if _red_cache is None: _red_cache = {}
    ind_mods, stt_pairs = _cache
    C_last = seq[-1]
    c_key = next((k for k, e in _red_cache.items() if are_isomorphic(e[0], C_last)), None)
    if c_key is None:
        matching_Ts = []
        for T_ids, _ in stt_pairs:
            if not T_ids: continue
            FT = tensor_combos_with_proj(gen_union([ind_mods[k] for k in T_ids]), I_combos)[0]
            if FT.tot > 0 and is_in_gen(C_last, FT) and is_in_gen(FT, C_last):
                matching_Ts.append(T_ids)
        T_max_ids = next(c for c in matching_Ts if all(is_in_gen(gen_union([ind_mods[k] for k in c]), gen_union([ind_mods[k] for k in o])) for o in matching_Ts))
        splits = [T_max_ids[p] for p, x in enumerate(T_max_ids) if len(T_max_ids)==1 or not is_in_gen(gen_union([ind_mods[T_max_ids[k]] for k in range(len(T_max_ids)) if k!=p]), ind_mods[x])]
        assert len(splits) == 1
        z_id = splits[0]; Z_last = ind_mods[z_id]
        cands_B = [T_ids for T_ids, _ in stt_pairs if z_id in T_ids]
        T_B_ids = next(c for c in cands_B if all(is_in_gen(gen_union([ind_mods[k] for k in c]), gen_union([ind_mods[k] for k in o])) for o in cands_B))
        Q_list = [trace_quotient_with_proj(Z_last, ind_mods[y])[0] for y in T_B_ids if y != z_id]
        if Q_list:
            Gamma, basis_homs = build_end_op_algebra(Q_list)
            pi_list = []
            for Qa in Q_list:
                FQa, pF = tensor_combos_with_proj(Qa, I_combos)
                _, pf = trace_quotient_with_proj(C_last, FQa)
                pi_list.append(compose_homs(pf, pF))
            def flatten(phi): return [x for v in range(alg.n) for row in phi[v] for x in row]
            I_Z_combos = []
            for a in range(Gamma.n):
                for b in range(Gamma.n):
                    idxs = [k for k in range(Gamma.n, Gamma.D) if Gamma.src[k]==a and Gamma.tgt[k]==b]
                    if not idxs: continue
                    img_vecs = [flatten(compose_homs(pi_list[a], basis_homs[k][2])) for k in idxs]
                    ker = nullspace_frac(mat_T(img_vecs)) if img_vecs[0] else [[Fraction(1 if i==j else 0) for j in range(len(idxs))] for i in range(len(idxs))]
                    for kv in ker:
                        combo = {idxs[t_i]: kv[t_i] for t_i in range(len(idxs)) if kv[t_i] != 0}
                        if combo: I_Z_combos.append(combo)
            gamma_stt, gamma_rc = find_all_stt(Gamma), {}
        else:
            Gamma = basis_homs = I_Z_combos = gamma_stt = gamma_rc = None
        c_key = len(_red_cache)
        _red_cache[c_key] = (C_last, Z_last, Q_list, Gamma, basis_homs, I_Z_combos, gamma_stt, gamma_rc)
    else:
        _, Z_last, Q_list, Gamma, basis_homs, I_Z_combos, gamma_stt, gamma_rc = _red_cache[c_key]
    if t == 1: return [Z_last]
    seq_gamma = [apply_hom_functor(Gamma, Q_list, basis_homs, C) for C in seq[:-1]]
    Z_gamma_seq = lift_tau_exceptional_seq_combos(Gamma, I_Z_combos, seq_gamma, _cache=gamma_stt, _red_cache=gamma_rc)
    return [gamma_to_lambda_module(Gamma, Q_list, basis_homs, Zg) for Zg in Z_gamma_seq] + [Z_last]


def enumerate_all_tau_ex_seqs(alg, _cache=None):
    """Recursively enumerate ALL tau-exceptional sequences of length 1..rk(alg) directly from definition."""
    if _cache is None: _cache = find_all_stt(alg)
    ind_mods, stt_pairs = _cache
    all_seqs = []
    for z_id, Z in enumerate(ind_mods):
        all_seqs.append([Z])
        if alg.n > 1:
            cands_B = [T_ids for T_ids, _ in stt_pairs if z_id in T_ids]
            T_B_ids = next(c for c in cands_B if all(is_in_gen(gen_union([ind_mods[k] for k in c]), gen_union([ind_mods[k] for k in o])) for o in cands_B))
            Q_list = [trace_quotient_with_proj(Z, ind_mods[y])[0] for y in T_B_ids if y != z_id]
            Gamma, basis_homs = build_end_op_algebra(Q_list)
            sub_seqs = enumerate_all_tau_ex_seqs(Gamma)
            for s in sub_seqs:
                all_seqs.append([gamma_to_lambda_module(Gamma, Q_list, basis_homs, x) for x in s] + [Z])
    return all_seqs


def make_tensor_algebra(R_dim, R_mult, R_names, alg_Q):
    """Construct R tensor_Q kQ explicitly, plus I_mQ, to_L, sigma = R tensor -, and D(R) tensor -."""
    D_Q = alg_Q.D
    names, src, tgt, keys = [], [], [], []
    for t in range(R_dim):
        for qi in range(D_Q):
            names.append(f"{R_names[t]}_{alg_Q.names[qi]}")
            src.append(alg_Q.src[qi]); tgt.append(alg_Q.tgt[qi]); keys.append((t, qi))
    k2i = {k: i for i, k in enumerate(keys)}
    D = len(names)
    mult = [[{} for _ in range(D)] for _ in range(D)]
    for i1, (t1, q1) in enumerate(keys):
        for i2, (t2, q2) in enumerate(keys):
            if (t1, t2) not in R_mult: continue
            q_prod = alg_Q.mult[q1][q2]
            if not q_prod: continue
            res = {}
            for tr, rc in R_mult[(t1, t2)].items():
                for qr, qc in q_prod.items():
                    if rc * qc != 0:
                        res[k2i[(tr, qr)]] = res.get(k2i[(tr, qr)], Fraction(0)) + rc * qc
            mult[i1][i2] = {k: v for k, v in res.items() if v != 0}
    Lam = Algebra(alg_Q.n, names, src, tgt, mult)
    I_mQ = [{k2i[(t, qi)]: Fraction(1)} for t in range(1, R_dim) for qi in range(D_Q)]

    def to_L(M):
        return Module(Lam, M.dims, {k2i[(0, qi)]: mat for qi, mat in M.actions.items() if qi >= alg_Q.n})

    def induce_sigma(M):
        dims = [R_dim * d for d in M.dims]
        actions = {}
        for t in range(R_dim):
            for qi in range(D_Q):
                if t == 0 and qi < alg_Q.n: continue
                u, v = alg_Q.src[qi], alg_Q.tgt[qi]
                if dims[u] == 0 or dims[v] == 0: continue
                du, dv = M.dims[u], M.dims[v]
                Mk = M.get_act(qi)
                mat = [[Fraction(0)] * dims[u] for _ in range(dims[v])]
                # Copy c_R -> r_R iff r_t * e_{c_R} = sum coeff * e_{r_R}
                for c_R in range(R_dim):
                    if (t, c_R) not in R_mult: continue
                    for r_R, rc in R_mult[(t, c_R)].items():
                        for r in range(dv):
                            for c in range(du):
                                mat[r_R * dv + r][c_R * du + c] += rc * Mk[r][c]
                actions[k2i[(t, qi)]] = mat
        return Module(Lam, dims, actions)

    def coinduce_DR(N):
        # D(R) tensor N: (r . psi)(r') = psi(r' * r) = psi(r * r') (R commutative)
        dims = [R_dim * d for d in N.dims]
        actions = {}
        for t in range(R_dim):
            for qi in range(D_Q):
                if t == 0 and qi < alg_Q.n: continue
                u, v = alg_Q.src[qi], alg_Q.tgt[qi]
                if dims[u] == 0 or dims[v] == 0: continue
                du, dv = N.dims[u], N.dims[v]
                Nk = N.get_act(qi)
                mat = [[Fraction(0)] * dims[u] for _ in range(dims[v])]
                # Dual basis e^*_a -> sum_b R_mult[(t, b)][a] * e^*_b
                for a in range(R_dim):
                    for b in range(R_dim):
                        if (t, b) in R_mult and a in R_mult[(t, b)]:
                            rc = R_mult[(t, b)][a]
                            for r in range(dv):
                                for c in range(du):
                                    mat[b * dv + r][a * du + c] += rc * Nk[r][c]
                actions[k2i[(t, qi)]] = mat
        return Module(Lam, dims, actions)

    return Lam, I_mQ, to_L, induce_sigma, coinduce_DR


def ring_truncated_poly(m):
    R_mult = {(a, b): {a + b: Fraction(1)} for a in range(m) for b in range(m) if a + b < m}
    return m, R_mult, ["1"] + [f"x^{t}" for t in range(1, m)]


def ring_non_uniserial_dim3():
    """R = Q[x, y] / (x^2, xy, y^2): non-uniserial and non-Frobenius local commutative algebra!"""
    # basis: 0: 1, 1: x, 2: y
    R_mult = {(0, 0): {0: Fraction(1)}, (0, 1): {1: Fraction(1)}, (1, 0): {1: Fraction(1)}, (0, 2): {2: Fraction(1)}, (2, 0): {2: Fraction(1)}}
    return 3, R_mult, ["1", "x", "y"]


def verify_pair(name, ring_spec, n_Q, arrows_Q):
    t0 = time.time()
    R_dim, R_mult, R_names = ring_spec
    alg_Q = Algebra.from_quiver_monomial(n_Q, arrows_Q, set())
    Lam, I_mQ, to_L, induce_sigma, coinduce_DR = make_tensor_algebra(R_dim, R_mult, R_names, alg_Q)
    cache_L, rc = find_all_stt(Lam), {}
    ind_Q, _ = find_all_stt(alg_Q)

    # Check Lemma 1(3) & Lemma 2 on all indecomposable tau-rigid kQ-modules
    for C in ind_Q:
        sig_C = induce_sigma(C)
        assert are_isomorphic(tau_module(sig_C), coinduce_DR(tau_module(C))), f"{name}: Lemma 1(3) failed"
        assert are_isomorphic(lift_tau_exceptional_seq_combos(Lam, I_mQ, [to_L(C)], _cache=cache_L, _red_cache=rc)[0], sig_C), f"{name}: Lemma 2 failed"

    # Check Conj 6.4 across ALL tau-exceptional sequences of length 1..n_Q
    all_Q_seqs = enumerate_all_tau_ex_seqs(alg_Q)
    for seq in all_Q_seqs:
        C_L = [to_L(C) for C in seq]
        Z_L = lift_tau_exceptional_seq_combos(Lam, I_mQ, C_L, _cache=cache_L, _red_cache=rc)
        S_L = [induce_sigma(C) for C in seq]
        assert len(Z_L) == len(S_L) and all(are_isomorphic(Z_L[i], S_L[i]) for i in range(len(Z_L))), f"{name}: Delta_mQ != sigma!"
    print(f"  {name}: {len(all_Q_seqs)} tau-exceptional seqs verified ({time.time() - t0:.2f}s)")


def main():
    t0 = time.time()
    A2 = (2, [("a", 0, 1)])
    A3_lin = (3, [("a", 0, 1), ("b", 1, 2)])
    A3_bip = (3, [("a", 0, 1), ("b", 2, 1)])
    for rname, rspec in [
        ("Q[x]/(x^2)", ring_truncated_poly(2)),
        ("Q[x]/(x^3)", ring_truncated_poly(3)),
        ("Q[x,y]/(x^2,xy,y^2)", ring_non_uniserial_dim3()),
    ]:
        verify_pair(f"{rname} x A2", rspec, *A2)
        verify_pair(f"{rname} x A3(lin)", rspec, *A3_lin)
    verify_pair("Q[x]/(x^2) x A3(bip)", ring_truncated_poly(2), *A3_bip)
    print(f"PASS ({time.time() - t0:.2f}s)")


if __name__ == "__main__":
    main()
