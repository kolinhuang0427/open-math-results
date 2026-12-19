"""Independent from-scratch exact-arithmetic verifier for CHSS11 (arXiv:1101.1169v1 / STOC 2011):
Commutator-ideal nilpotency k(A) determinant algorithm & radical hardness reductions.

Written directly from smalldet.tex and PROOF.md without reading verify.py.
Strictly zero floating point and zero true division (pure int and fractions.Fraction).
"""

from __future__ import annotations

import itertools
import random
from fractions import Fraction
from typing import List, Sequence, Tuple


def perm_sign(p: Sequence[int]) -> int:
    inv = 0
    for i in range(len(p)):
        for j in range(i + 1, len(p)):
            if p[i] > p[j]:
                inv += 1
    return -1 if (inv & 1) else 1


def alg_mul(a: Sequence[Fraction], b: Sequence[Fraction], mult: Sequence[Sequence[Sequence[Fraction]]]) -> List[Fraction]:
    D = len(a)
    out = [Fraction(0)] * D
    for i in range(D):
        if a[i]:
            for j in range(D):
                if b[j]:
                    c = a[i] * b[j]
                    row = mult[i][j]
                    for l in range(D):
                        if row[l]:
                            out[l] += c * row[l]
    return out


def alg_det_brute(M: Sequence[Sequence[List[Fraction]]], mult: Sequence[Sequence[Sequence[Fraction]]]) -> List[Fraction]:
    n = len(M)
    D = len(M[0][0])
    tot = [Fraction(0)] * D
    for p in itertools.permutations(range(n)):
        sgn = perm_sign(p)
        prod = M[0][p[0]]
        for i in range(1, n):
            prod = alg_mul(prod, M[i][p[i]], mult)
        for l in range(D):
            tot[l] += sgn * prod[l]
    return tot


def build_heisenberg_poly(d: int):
    """Local noncommutative-radical algebra A_d = H tensor Q[t]/(t^d), dim = 4d, k=2, d_rad=d+2."""
    # Basis: (h, j) for h in {0=1, 1=x, 2=y, 3=z}, j in 0..d-1 -> id = 4*j + h
    D = 4 * d
    mult = [[[Fraction(0)] * D for _ in range(D)] for _ in range(D)]
    # H table: 1*a=a, x*y=z, y*x=-z, others 0
    h_tab = {
        (0, 0): (0, 1), (0, 1): (1, 1), (0, 2): (2, 1), (0, 3): (3, 1),
        (1, 0): (1, 1), (2, 0): (2, 1), (3, 0): (3, 1),
        (1, 2): (3, 1), (2, 1): (3, -1),
    }
    for (h1, h2), (h3, sgn) in h_tab.items():
        for j1 in range(d):
            for j2 in range(d - j1):
                mult[4 * j1 + h1][4 * j2 + h2][4 * (j1 + j2) + h3] = Fraction(sgn)
    return D, mult


def test_theorem1_cocycle_telescoping() -> None:
    """Independently verify Lemma 1.1 & Theorem 1.2 on A_d = H tensor Q[t]/(t^3) (dim=12, k=2, d_rad=5)
    for random 4x4 matrices over Q, comparing against brute-force Cayley determinant!
    """
    d = 3
    D, mult = build_heisenberg_poly(d)
    # Quotient C = Q[t]/(t^3) (h=0), ideal I = span{z tensor t^j} (h=3), section iota(t^j) = (0,j) + ...
    # Test with a DELIBERATELY NON-ALGEBRA linear section iota(t^j) = (0,j) + (1,j) [x-part -> nonzero cocycle omega!]
    # Wait: for C = A/I, C has basis {(0,j), (1,j), (2,j)} (dim 9, commutative since [x,y]=2z in I)!
    # Make sure (1,j) in C -> iota maps (1,j) -> (1,j) + (3,0), giving nonzero omega((1,0),(2,0))!
    def iota(u: Sequence[Fraction]) -> List[Fraction]:
        # u length 9 indexed by 3*j + h (h in {0,1,2})
        out = [Fraction(0)] * D
        for j in range(d):
            for h in range(3):
                out[4 * j + h] = u[3 * j + h]
            # Deliberate twist into I so omega != 0!
            out[4 * j + 3] += u[3 * j + 1]
        return out

    def proj(a: Sequence[Fraction]) -> Tuple[List[Fraction], List[Fraction]]:
        u = [Fraction(0)] * (3 * d)
        for j in range(d):
            for h in range(3):
                u[3 * j + h] = a[4 * j + h]
        iu = iota(u)
        r = [a[i] - iu[i] for i in range(D)]
        assert all(r[4 * j + h] == 0 for j in range(d) for h in range(3))
        return u, r

    def c_mul(u: Sequence[Fraction], v: Sequence[Fraction]) -> List[Fraction]:
        out = [Fraction(0)] * (3 * d)
        for j1 in range(d):
            for h1 in range(3):
                if u[3 * j1 + h1]:
                    for j2 in range(d - j1):
                        for h2 in range(3):
                            if v[3 * j2 + h2]:
                                if h1 == 0: h3 = h2
                                elif h2 == 0: h3 = h1
                                else: continue
                                out[3 * (j1 + j2) + h3] += u[3 * j1 + h1] * v[3 * j2 + h2]
        return out

    def omega(u: Sequence[Fraction], v: Sequence[Fraction]) -> List[Fraction]:
        iu_iv = alg_mul(iota(u), iota(v), mult)
        i_uv = iota(c_mul(u, v))
        return [iu_iv[i] - i_uv[i] for i in range(D)]

    rng = random.Random(11011169)
    n = 4
    M = [[[Fraction(rng.randint(-2, 2)) for _ in range(D)] for _ in range(n)] for _ in range(n)]
    # Check Lemma 1.1(2) directly on all 24 permutations with k=2!
    # Verify k=2: I^2 == 0
    for j1 in range(d):
        for j2 in range(d):
            a = [Fraction(0)] * D; a[4 * j1 + 3] = Fraction(1)
            b = [Fraction(0)] * D; b[4 * j2 + 3] = Fraction(1)
            assert all(x == 0 for x in alg_mul(a, b, mult))
    tot_t = [Fraction(0)] * D
    for p in itertools.permutations(range(n)):
        sgn = perm_sign(p)
        us, rs = zip(*(proj(M[i][p[i]]) for i in range(n)))
        def prod_c(lo: int, hi: int) -> List[Fraction]:
            cur = [Fraction(0)] * (3 * d); cur[0] = Fraction(1)
            for idx in range(lo, hi):
                cur = c_mul(cur, us[idx])
            return cur
        def E_fn(lo: int, j: int) -> List[Fraction]:
            w = prod_c(lo, j)
            om = omega(w, us[j])
            ir = alg_mul(iota(w), rs[j], mult)
            return [om[x] + ir[x] for x in range(D)]
        # t = 0: S(1, n)
        term = iota(prod_c(0, n))
        # t = 1: sum_{j1=0}^{n-1} E(0, j1) * S(j1+1, n)
        for j1 in range(n):
            e1 = E_fn(0, j1)
            s2 = iota(prod_c(j1 + 1, n))
            pr = alg_mul(e1, s2, mult)
            for x in range(D):
                term[x] += pr[x]
        for x in range(D):
            tot_t[x] += sgn * term[x]
    brute = alg_det_brute(M, mult)
    assert tot_t == brute
    print("  [OK] Lemma 1.1(2) & Theorem 1.2 cocycle telescoping (twisted section, H tensor Q[t]/t^3, k=2, d=5) exact!")


def test_theorem2_3_4_identities() -> None:
    # 1. Theorem 2 (Lemma 2.3): Partitioned #PPM over local U_tilde_{2m+3} (m=2 => 7x7 upper tri)
    def ut_mul(A, B):
        sz = len(A)
        return [[sum((A[i][k] * B[k][j] for k in range(sz)), 0) for j in range(sz)] for i in range(sz)]

    def ut_det(M):
        n = len(M)
        sz = len(M[0][0])
        tot = [[0] * sz for _ in range(sz)]
        for p in itertools.permutations(range(n)):
            sgn = perm_sign(p)
            prod = M[0][p[0]]
            for i in range(1, n):
                prod = ut_mul(prod, M[i][p[i]])
            for a in range(sz):
                for b in range(sz):
                    tot[a][b] += sgn * prod[a][b]
        return tot

    # sigma = (2, 0, 3, 1) (N=4), pi = (1, 0) (m=2, inversions!), S1={0,1,2,3}, S2={0,1,2,3}
    # PartOcc = # of i1 < i2 with sigma(i1) > sigma(i2) = inversions of (2,0,3,1) = 4!
    N, m = 4, 2
    sigma = [2, 0, 3, 1]
    pi = [1, 0]
    sz = 2 * m + 3
    def E_mat(r, c):
        mat = [[0] * sz for _ in range(sz)]
        mat[r][c] = 1
        return mat
    I_mat = [[1 if i == j else 0 for j in range(sz)] for i in range(sz)]
    Z_mat = [[0] * sz for _ in range(sz)]
    # Build M' directly: skip huge n=12 brute force, use N=3, sigma=(1,2,0) (2 inversions), n=3+6=9 -> check directly via cycle formula!
    # Wait: use exact (i, t) sparse determinant! (9! = 362880 -> too slow? Write recursive sparse det!)
    def sparse_ut_det(M):
        n = len(M)
        nz = [[j for j in range(n) if any(any(row) for row in M[i][j])] for i in range(n)]
        tot = [[0] * sz for _ in range(sz)]
        used = [False] * n
        def rec(i: int, cur_p: List[int], prod):
            if i == n:
                sgn = perm_sign(cur_p)
                for a in range(sz):
                    for b in range(sz):
                        tot[a][b] += sgn * prod[a][b]
                return
            for j in nz[i]:
                if not used[j]:
                    np = ut_mul(prod, M[i][j])
                    if any(any(row) for row in np):
                        used[j] = True
                        cur_p.append(j)
                        rec(i + 1, cur_p, np)
                        cur_p.pop()
                        used[j] = False
        rec(0, [], I_mat)
        return tot

    # N=3, sigma=(1,2,0), pi=(1,0) -> 2 inversions (0,2) and (1,2)
    N = 3; sigma = [1, 2, 0]; pi = [1, 0]
    n_m = N + m * N
    R_list = [(j, t) for j in range(N) for t in range(m)]
    r_idx = {x: N + idx for idx, x in enumerate(R_list)}
    Mp = [[Z_mat for _ in range(n_m + 2)] for _ in range(n_m + 2)]
    Mp[0][0] = E_mat(0, 1)
    Mp[n_m + 1][n_m + 1] = E_mat(2 * m + 1, 2 * m + 2)
    for u in range(n_m):
        Mp[1 + u][1 + u] = I_mat
    for i in range(N):
        for t in range(m):
            c = r_idx[(sigma[i], t)]
            Mp[1 + i][1 + c] = E_mat(t + 1, t + 2)
            Mp[1 + c][1 + i] = E_mat(m + pi[t] + 1, m + pi[t] + 2)
    det_mp = sparse_ut_det(Mp)
    want_cnt = sum(1 for i1 in range(N) for i2 in range(i1 + 1, N) if (sigma[i1] > sigma[i2]))
    assert want_cnt == 2
    for a in range(sz):
        for b in range(sz):
            assert det_mp[a][b] == (((-1) ** m) * want_cnt if (a, b) == (0, sz - 1) else 0)

    # 2. Theorem 3.3: Q_{m+1} (quantum plane, m=2) matches det_{M_2(Q)}(X) identically!
    # Test on random 2x2 matrix over M_2(Q)
    rng = random.Random(3032011)
    def q_mul(a, b, mm=2):
        # dict (ax, ay) -> coeff in Q[x,y]/(xy+yx, x^{mm+1}, y^{mm+1})
        out = {}
        for (x1, y1), c1 in a.items():
            for (x2, y2), c2 in b.items():
                if x1 + x2 <= mm and y1 + y2 <= mm:
                    sgn = -1 if ((y1 * x2) & 1) else 1
                    k = (x1 + x2, y1 + y2)
                    out[k] = out.get(k, 0) + sgn * c1 * c2
        return {k: v for k, v in out.items() if v != 0}
    def m2_mul(A, B):
        return (
            A[0] * B[0] + A[1] * B[2], A[0] * B[1] + A[1] * B[3],
            A[2] * B[0] + A[3] * B[2], A[2] * B[1] + A[3] * B[3],
        )
    def psi(Y):
        # Y = (a, b, c, d) -> c0 I + c1 sz + c2 sx + c3 sz*sx
        # c0=(a+d)/2, c1=(a-d)/2, c2=(b+c)/2, c3=(b-c)/2 (use 2*Y to stay pure int!)
        a, b, c, d = Y
        return {
            (0, 0): Fraction(a + d, 2), (1, 0): Fraction(a - d, 2),
            (0, 1): Fraction(b + c, 2), (1, 1): Fraction(b - c, 2),
        }
    def lam(q_el):
        sz_m = (1, 0, 0, -1)
        sx_m = (0, 1, 1, 0)
        tot = [Fraction(0)] * 4
        for (ax, ay), val in q_el.items():
            cur = (1, 0, 0, 1)
            for _ in range(ax): cur = m2_mul(cur, sz_m)
            for _ in range(ay): cur = m2_mul(cur, sx_m)
            for idx in range(4):
                tot[idx] += val * cur[idx]
        return tuple(tot)
    X = [[tuple(rng.randint(-2, 2) for _ in range(4)) for _ in range(2)] for _ in range(2)]
    d_m2 = tuple(Fraction(a - b) for a, b in zip(m2_mul(X[0][0], X[1][1]), m2_mul(X[0][1], X[1][0])))
    t1 = q_mul(psi(X[0][0]), psi(X[1][1]))
    t2 = q_mul(psi(X[0][1]), psi(X[1][0]))
    d_q = dict(t1)
    for k, v in t2.items():
        d_q[k] = d_q.get(k, Fraction(0)) - v
    assert lam(d_q) == d_m2

    # 3. Theorem 4.1: #PartHom(K_3, G) exact full-algebra identity on 3-partite graph (N=2)!
    # K_3: 3 edges e1=(0,1), e2=(0,2), e3=(1,2), deg=(2,2,2), sz=2*3+1=7
    N = 2; m_e = 3; k_c = 3; sz4 = 2 * m_e + 1
    edges_H = [(0, 1), (0, 2), (1, 2)]
    # 3-partite edges
    EG = {(0, 0, 1, 0), (0, 0, 1, 1), (0, 1, 1, 1),
          (0, 0, 2, 0), (0, 1, 2, 1),
          (1, 0, 2, 0), (1, 1, 2, 1)}
    # True count of triangles
    want_tri = sum(1 for v0 in range(N) for v1 in range(N) for v2 in range(N)
                   if (0, v0, 1, v1) in EG and (0, v0, 2, v2) in EG and (1, v1, 2, v2) in EG)
    # Build matrix M over A_{3, 2}: block sizes [1, 2, 1, 2, 1, 2, 1] -> total dim 10
    bsz = 10
    F_pos = [0, 3, 6, 9]
    M_pos = [1, 4, 7]
    def I10(): return [[1 if i == j else 0 for j in range(bsz)] for i in range(bsz)]
    def Z10(): return [[0] * bsz for _ in range(bsz)]
    def E10(r, c):
        z = Z10(); z[r][c] = 1; return z
    # Vertex order: s0,s1,s2, then r=0..2: (r,L,0),(r,L,1),(r,R,0),(r,R,1)
    nv = 3 + 2 * m_e * N
    M4 = [[Z10() for _ in range(nv)] for _ in range(nv)]
    for u in range(3, nv):
        M4[u][u] = I10()
    def vid(r, side, v):
        return 3 + 4 * r + (0 if side == "L" else 2) + v
    slots = {0: [(0, "L"), (1, "L")], 1: [(0, "R"), (2, "L")], 2: [(1, "R"), (2, "R")]}
    for t in range(3):
        sl = slots[t]
        for v in range(N):
            p1 = vid(sl[0][0], sl[0][1], v)
            p2 = vid(sl[1][0], sl[1][1], v)
            M4[t][p1] = I10()
            # edge leaving p1 -> p2, p2 -> t
            for (r, side), dst in ((sl[0], p2), (sl[1], t)):
                if side == "L":
                    M4[vid(r, "L", v)][dst] = E10(F_pos[r], M_pos[r] + v)
                else:
                    mat = Z10()
                    a_c, b_c = edges_H[r]
                    for u in range(N):
                        if (a_c, u, b_c, v) in EG:
                            mat[M_pos[r] + u][F_pos[r + 1]] = 1
                    M4[vid(r, "R", v)][dst] = mat
    def m10_mul(A, B):
        return [[sum((A[i][x] * B[x][j] for x in range(bsz)), 0) for j in range(bsz)] for i in range(bsz)]
    # Sparse det over 10x10 integer matrices
    nz4 = [[j for j in range(nv) if any(any(row) for row in M4[i][j])] for i in range(nv)]
    tot4 = Z10()
    used4 = [False] * nv
    def rec4(i, cur_p, prod):
        if i == nv:
            sgn = perm_sign(cur_p)
            for a in range(bsz):
                for b in range(bsz):
                    tot4[a][b] += sgn * prod[a][b]
            return
        for j in nz4[i]:
            if not used4[j]:
                np = m10_mul(prod, M4[i][j])
                if any(any(row) for row in np):
                    used4[j] = True
                    cur_p.append(j)
                    rec4(i + 1, cur_p, np)
                    cur_p.pop()
                    used4[j] = False
    rec4(0, [], I10())
    assert want_tri == 2
    for a in range(bsz):
        for b in range(bsz):
            assert tot4[a][b] == (want_tri if (a, b) == (0, 9) else 0), (a, b, tot4[a][b])
    print("  [OK] Theorems 2 (U_tilde_7 #PPM=2), 3 (Q_3 quantum plane==det_{M_2}), and 4 (A_{3,2} #K_3=2) exact!")


def main() -> None:
    print("Running check-1 independent verifier for CHSS11 (arXiv:1101.1169v1 / STOC 2011)...")
    test_theorem1_cocycle_telescoping()
    test_theorem2_3_4_identities()
    print("PASS")


if __name__ == "__main__":
    main()
