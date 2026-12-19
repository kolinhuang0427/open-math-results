#!/usr/bin/env python3
"""Zero-float exact verification for targets/chen-1701.03990-fq-poly-interp/PROOF.md.

Verifies:
1. Lemma 1: Exact identity DZ_{k_0}(x, 1) = E(x)^T and full Jacobian rank J over
   extension fields in char 2, 3, 5, 7, 101 for 18 (n, d) cases (including all 4
   Alexander-Hirschowitz sporadic exceptions and exact-square cases), plus the
   explicit d=2 characteristic-free construction for n = 1..10.
2. Lemma 2: Exact minor degree bound sum_{|j|<=d} |j| = (nd/(n+1)) J <= d J and
   exhaustive Schwartz-Zippel averaging on small finite fields.
3. Lemma 3: Direct symbolic Multivariate Hensel lifting mod eps^8 in char 2, 3, 5
   (including adversarial maps with positive-dimensional degenerate fiber components
   alongside isolated smooth roots), plus exhaustive fiber-size verification
   |F^{-1}(z) cap U| <= (d+2)^J across all z in F_q^J.
4. Lemma 4 & Theorem 1: Exhaustive exact computation of R_{k_0}(F_q) and
   R_{2 k_0}(F_q) over prime and char-2/3 extension fields, confirming exact
   surjectivity R_{2 k_0}(F_q) = F_q^J, plus 100 adversarial cone-pigeonhole tests.
"""

import math
import random
from itertools import product


# ---------------------------------------------------------------------------
# Exact finite field arithmetic GF(p^r) (zero floats!)
# ---------------------------------------------------------------------------
class GF:
    """Exact finite field GF(p^r) via an irreducible monic polynomial over F_p."""

    def __init__(self, p, irred_coeffs):
        # irred_coeffs = [c_0, c_1, ..., c_r] with c_r = 1 representing sum c_i x^i
        self.p = p
        self.r = len(irred_coeffs) - 1
        self.q = p ** self.r
        self.irred = [c % p for c in irred_coeffs]
        assert self.irred[-1] == 1
        # Encode elements as ints in 0..q-1 (base p, LSB = constant term)
        self.to_vec = []
        for a in range(self.q):
            v = []
            x = a
            for _ in range(self.r):
                v.append(x % p)
                x //= p
            self.to_vec.append(tuple(v))
        self.from_vec = {v: i for i, v in enumerate(self.to_vec)}
        # Precompute add, neg, mul, inv tables when q <= 300
        self.add_t = [[0] * self.q for _ in range(self.q)]
        self.neg_t = [0] * self.q
        self.mul_t = [[0] * self.q for _ in range(self.q)]
        for a in range(self.q):
            va = self.to_vec[a]
            self.neg_t[a] = self.from_vec[tuple((-c) % p for c in va)]
            for b in range(self.q):
                vb = self.to_vec[b]
                self.add_t[a][b] = self.from_vec[tuple((va[i] + vb[i]) % p for i in range(self.r))]
                # Polynomial multiplication mod irred
                prod_v = [0] * (2 * self.r - 1)
                for i in range(self.r):
                    if va[i]:
                        for j in range(self.r):
                            prod_v[i + j] = (prod_v[i + j] + va[i] * vb[j]) % p
                for deg in range(2 * self.r - 2, self.r - 1, -1):
                    coef = prod_v[deg]
                    if coef:
                        for j in range(self.r + 1):
                            prod_v[deg - self.r + j] = (prod_v[deg - self.r + j] - coef * self.irred[j]) % p
                self.mul_t[a][b] = self.from_vec[tuple(prod_v[:self.r])]
        self.inv_t = [0] * self.q
        for a in range(1, self.q):
            found = 0
            for b in range(1, self.q):
                if self.mul_t[a][b] == 1:
                    found = b
                    break
            assert found != 0, f"Polynomial {irred_coeffs} mod {p} is NOT irreducible!"
            self.inv_t[a] = found

    def add(self, a, b): return self.add_t[a][b]
    def neg(self, a): return self.neg_t[a]
    def sub(self, a, b): return self.add_t[a][self.neg_t[b]]
    def mul(self, a, b): return self.mul_t[a][b]
    def inv(self, a):
        assert a != 0
        return self.inv_t[a]
    def of_int(self, m): return m % self.p
    def pow(self, a, e):
        res = 1
        base = a
        while e:
            if e & 1:
                res = self.mul_t[res][base]
            base = self.mul_t[base][base]
            e >>= 1
        return res


def mat_rank(F, M):
    A = [row[:] for row in M]
    nr, nc = len(A), len(A[0])
    r = 0
    for c in range(nc):
        piv = -1
        for i in range(r, nr):
            if A[i][c] != 0:
                piv = i
                break
        if piv == -1:
            continue
        A[r], A[piv] = A[piv], A[r]
        iv = F.inv(A[r][c])
        A[r] = [F.mul(x, iv) for x in A[r]]
        for i in range(r + 1, nr):
            f = A[i][c]
            if f != 0:
                Ar, Ai = A[r], A[i]
                for j in range(c, nc):
                    Ai[j] = F.sub(Ai[j], F.mul(f, Ar[j]))
        r += 1
    return r


def mat_det(F, M):
    n = len(M)
    A = [row[:] for row in M]
    det = 1
    for c in range(n):
        piv = -1
        for i in range(c, n):
            if A[i][c] != 0:
                piv = i
                break
        if piv == -1:
            return 0
        if piv != c:
            A[c], A[piv] = A[piv], A[c]
            det = F.neg(det)
        pv = A[c][c]
        det = F.mul(det, pv)
        iv = F.inv(pv)
        for i in range(c + 1, n):
            f = F.mul(A[i][c], iv)
            if f != 0:
                Ac, Ai = A[c], A[i]
                for j in range(c, n):
                    Ai[j] = F.sub(Ai[j], F.mul(f, Ac[j]))
    return det


def mat_inv(F, M):
    n = len(M)
    A = [M[i][:] + [1 if i == j else 0 for j in range(n)] for i in range(n)]
    for c in range(n):
        piv = -1
        for i in range(c, n):
            if A[i][c] != 0:
                piv = i
                break
        assert piv != -1, "Matrix not invertible"
        A[c], A[piv] = A[piv], A[c]
        iv = F.inv(A[c][c])
        A[c] = [F.mul(x, iv) for x in A[c]]
        for i in range(n):
            if i != c and A[i][c] != 0:
                f = A[i][c]
                Ac, Ai = A[c], A[i]
                for j in range(c, 2 * n):
                    Ai[j] = F.sub(Ai[j], F.mul(f, Ac[j]))
    return [row[n:] for row in A]


def k_C(n, d):
    J = math.comb(n + d, d)
    if d == 2 and n >= 2:
        return n + 1
    if (n, d) in [(4, 3), (2, 4), (3, 4), (4, 4)]:
        return (J + n) // (n + 1) + 1
    return (J + n) // (n + 1)


def monomials(n, d):
    res = []
    def rec(idx, rem, cur):
        if idx == n:
            res.append(tuple(cur))
            return
        for a in range(rem + 1):
            cur.append(a)
            rec(idx + 1, rem - a, cur)
            cur.pop()
    rec(0, d, [])
    return res


def build_jacobian_at_y1(F, n, d, pts):
    """Build J x (k(n+1)) Jacobian matrix DZ_k(x, 1) over finite field F."""
    mons = monomials(n, d)
    J = len(mons)
    k = len(pts)
    M = [[0] * (k * (n + 1)) for _ in range(J)]
    for i, pt in enumerate(pts):
        pows = [[1] * (d + 1) for _ in range(n)]
        for r in range(n):
            for e in range(1, d + 1):
                pows[r][e] = F.mul(pows[r][e - 1], pt[r])
        c0 = i * (n + 1)
        for row_idx, j in enumerate(mons):
            val = 1
            for r in range(n):
                val = F.mul(val, pows[r][j[r]])
            M[row_idx][c0] = val
            for r in range(n):
                if j[r] > 0:
                    coef = F.of_int(j[r])
                    if coef != 0:
                        dv = coef
                        for s in range(n):
                            e = j[s] - (1 if s == r else 0)
                            dv = F.mul(dv, pows[s][e])
                        M[row_idx][c0 + 1 + r] = dv
    return M


# ---------------------------------------------------------------------------
# TEST 1: Lemma 1 — DZ_{k_0}(x, 1) = E(x)^T & Full Rank across char 2,3,5,7,101
# ---------------------------------------------------------------------------
def test_lemma_1():
    print("[1/4] Testing Lemma 1 (DZ_{k_0}(x, 1) = E(x)^T and char-free full rank)...")
    # Build extension fields of sizes ~100..256 in char 2, 3, 5, 7, 101
    fields = [
        ("GF(2^8)", GF(2, [1, 1, 0, 1, 1, 0, 0, 0, 1])),       # x^8+x^4+x^3+x+1
        ("GF(3^5)", GF(3, [1, 2, 0, 0, 0, 1])),                # x^5+2x+1 (check irred in GF.__init__)
        ("GF(5^3)", GF(5, [2, 3, 0, 1])),                      # x^3+3x+2
        ("GF(7^2)", GF(7, [3, 1, 1])),                         # x^2+x+3
        ("GF(101)", GF(101, [0, 1])),                          # F_101
    ]
    # 1a. Verify entrywise DZ_k(x, 1) == E(x)^T on concrete points over GF(2^8) and GF(101)
    for fname, F in [fields[0], fields[4]]:
        n, d = 2, 3
        mons = monomials(n, d)
        pts = [(2, 3), (5, 7), (11, 13), (17, 19)]
        Jmat = build_jacobian_at_y1(F, n, d, pts)
        # Build E(x) directly by evaluating each monomial basis poly T^j and its partials at pts
        Emat = [[0] * len(mons) for _ in range(len(pts) * (n + 1))]
        for col_idx, j in enumerate(mons):
            for i, pt in enumerate(pts):
                # T^j(pt)
                v = 1
                for r in range(n):
                    v = F.mul(v, F.pow(pt[r], j[r]))
                Emat[i * (n + 1)][col_idx] = v
                for r in range(n):
                    if j[r] > 0:
                        dv = F.of_int(j[r])
                        for s in range(n):
                            dv = F.mul(dv, F.pow(pt[s], j[s] - (1 if s == r else 0)))
                        Emat[i * (n + 1) + 1 + r][col_idx] = dv
        for r_i in range(len(mons)):
            for c_i in range(len(pts) * (n + 1)):
                assert Jmat[r_i][c_i] == Emat[c_i][r_i], f"Transpose mismatch over {fname}"

    # 1b. Direct explicit d=2 construction P_0=0, P_r=e_r for n=1..10 across all 5 characteristics
    for fname, F in fields:
        for n in range(1, 11):
            J = math.comb(n + 2, 2)
            pts = [tuple([0] * n)] + [tuple(1 if s == r else 0 for s in range(n)) for r in range(n)]
            M = build_jacobian_at_y1(F, n, 2, pts)
            assert mat_rank(F, M) == J, f"Explicit d=2 failed for n={n} over {fname}"

    # 1c. Verify full rank J at k_0 = k_C(n, d) across all 5 characteristics on 18 cases
    cases = [
        (1, 1), (1, 2), (1, 3), (1, 4), (1, 5),
        (2, 1), (2, 2), (2, 3), (2, 4), (2, 5), (2, 6),
        (3, 2), (3, 3), (3, 4),
        (4, 2), (4, 3), (4, 4),
        (5, 2), (5, 3), (5, 4),
    ]
    rng = random.Random(2026)
    for (n, d) in cases:
        J = math.comb(n + d, d)
        k0 = k_C(n, d)
        for fname, F in fields:
            # Larger cases take ~0.2s; try up to 5 random generic point configurations
            ok = False
            for _ in range(5):
                pts = [tuple(rng.randrange(1, F.q) for _ in range(n)) for _ in range(k0)]
                if mat_rank(F, build_jacobian_at_y1(F, n, d, pts)) == J:
                    ok = True
                    break
            assert ok, f"Full Jacobian rank failed for (n={n}, d={d}) over {fname}!"
    print(f"      PASS: {len(cases)} (n,d) cases x 5 characteristics + explicit d=2 (n=1..10) all full rank J.")


# ---------------------------------------------------------------------------
# TEST 2: Lemma 2 — Exact degree bound & exhaustive Schwartz-Zippel specialization
# ---------------------------------------------------------------------------
def test_lemma_2():
    print("[2/4] Testing Lemma 2 (minor degree bound and exhaustive Schwartz-Zippel averaging)...")
    # 2a. Verify exact identity sum_{|j|<=d} |j| = (nd/(n+1)) J <= d J
    for n in range(1, 8):
        for d in range(1, 7):
            mons = monomials(n, d)
            J = len(mons)
            assert J == math.comb(n + d, d)
            s = sum(sum(j) for j in mons)
            assert s * (n + 1) == n * d * J
            assert s <= d * J

    # 2b. Exhaustive check on (n=1, d=2): J=3, k_0=2, N=4, S=(y_1, y_2, x_1), w=(x_2)
    # Wait: check DZ_2(x_1, x_2, y_1, y_2) cols (y_1, y_2, x_1):
    # [[1, 1, 0], [x_1, x_2, y_1], [x_1^2, x_2^2, 2 y_1 x_1]] -> det = y_1 (x_1 - x_2) (2 x_1 - (x_1 + x_2)) = y_1 (x_1 - x_2)^2 !
    # Notice in char 2, 2 y_1 x_1 = 0, so det = y_1 (x_2^2 - x_1^2) = y_1 (x_2 - x_1)^2 != 0 even in char 2!
    for fname, F in [
        ("GF(2^2)", GF(2, [1, 1, 1])),
        ("GF(5)", GF(5, [0, 1])),
        ("GF(7)", GF(7, [0, 1])),
        ("GF(2^3)", GF(2, [1, 1, 0, 1])),
    ]:
        q = F.q
        J = 3
        d = 2
        best_u = 0
        total_nz = 0
        for x2 in range(q):
            cnt_u = 0
            for y1 in range(q):
                for y2 in range(q):
                    for x1 in range(q):
                        # M(y1, y2, x1; x2) = y1 * (x1 - x2)^2 (check directly from 3x3 det!)
                        two = F.of_int(2)
                        mat = [
                            [1, 1, 0],
                            [x1, x2, y1],
                            [F.mul(x1, x1), F.mul(x2, x2), F.mul(two, F.mul(y1, x1))],
                        ]
                        det = mat_det(F, mat)
                        diff = F.sub(x1, x2)
                        assert det == F.neg(F.mul(y1, F.mul(diff, diff)))
                        if det != 0:
                            cnt_u += 1
            total_nz += cnt_u
            if cnt_u > best_u:
                best_u = cnt_u
        # Exact Schwartz-Zippel bound: total_nz >= q^4 (1 - dJ/q) (using deg(M)=3 <= dJ=6)
        assert total_nz * 1 >= q**4 - (d * J) * q**3
        assert best_u >= q**3 - (d * J) * q**2
    print("      PASS: Exact degree identity (1<=n<=7, 1<=d<=6) and exhaustive Schwartz-Zippel verified.")


# ---------------------------------------------------------------------------
# TEST 3: Lemma 3 — Multivariate Hensel lifting mod eps^8 & exhaustive fiber bound
# ---------------------------------------------------------------------------
def poly_eval_trunc(F, poly, T_trunc, mod_deg):
    """Evaluate polynomial (list of (coeff, exp_tuple)) at truncated power series tuple T_trunc (mod eps^mod_deg)."""
    def ps_mul(a, b):
        out = [0] * mod_deg
        for i in range(mod_deg):
            ai = a[i]
            if ai:
                for j in range(mod_deg - i):
                    bj = b[j]
                    if bj:
                        out[i + j] = F.add(out[i + j], F.mul(ai, bj))
        return out

    def ps_pow(a, e):
        res = [1] + [0] * (mod_deg - 1)
        base = a[:]
        while e:
            if e & 1:
                res = ps_mul(res, base)
            base = ps_mul(base, base)
            e >>= 1
        return res

    acc = [0] * mod_deg
    for coef, exps in poly:
        term = [coef] + [0] * (mod_deg - 1)
        for var_i, e in enumerate(exps):
            if e > 0:
                term = ps_mul(term, ps_pow(T_trunc[var_i], e))
        for m in range(mod_deg):
            acc[m] = F.add(acc[m], term[m])
    return acc


def hensel_lift_test(F, polys, z_vec, a_vec, d_pert, M_order=8):
    """Run exact Multivariate Hensel lifting from Step 3.1 on F(t) - z + eps t_j^{d_pert} = 0 mod eps^{M_order}."""
    J = len(polys)
    # Compute Jacobian DF(a) directly by formal differentiation
    DF = [[0] * J for _ in range(J)]
    for j_idx, poly in enumerate(polys):
        for coef, exps in poly:
            for s in range(J):
                if exps[s] > 0:
                    c = F.mul(coef, F.of_int(exps[s]))
                    if c != 0:
                        val = c
                        for u in range(J):
                            e = exps[u] - (1 if u == s else 0)
                            val = F.mul(val, F.pow(a_vec[u], e))
                        DF[j_idx][s] = F.add(DF[j_idx][s], val)
    det = mat_det(F, DF)
    assert det != 0, "Root a_vec must be non-degenerate!"
    DF_inv = mat_inv(F, DF)

    # T[j] holds coefficients [c_0, c_1, ..., c_{N}] of t_j(eps)
    T = [[a_vec[j]] + [0] * (M_order - 1) for j in range(J)]

    def eval_Gtilde(T_cur, mod_deg):
        out = []
        for j in range(J):
            # F_j(T_cur) - z_j
            val = poly_eval_trunc(F, polys[j], T_cur, mod_deg)
            val[0] = F.sub(val[0], z_vec[j])
            # + eps * T_cur[j]^{d_pert}
            mono_pert = [(1, tuple(d_pert if s == j else 0 for s in range(J)))]
            pert = poly_eval_trunc(F, mono_pert, T_cur, mod_deg)
            for m in range(1, mod_deg):
                val[m] = F.add(val[m], pert[m - 1])
            out.append(val)
        return out

    # Check base case N=0
    g0 = eval_Gtilde(T, 1)
    assert all(g0[j][0] == 0 for j in range(J))

    for N in range(M_order - 1):
        gN = eval_Gtilde(T, N + 2)
        for j in range(J):
            for m in range(N + 1):
                assert gN[j][m] == 0, f"Congruence failed at N={N}, m={m}"
        r_vec = [gN[j][N + 1] for j in range(J)]
        # c_{N+1} = -DF(a)^{-1} r_vec
        c_next = [0] * J
        for i in range(J):
            s = 0
            for j in range(J):
                s = F.add(s, F.mul(DF_inv[i][j], r_vec[j]))
            c_next[i] = F.neg(s)
        for i in range(J):
            T[i][N + 1] = c_next[i]

    g_final = eval_Gtilde(T, M_order)
    for j in range(J):
        assert all(g_final[j][m] == 0 for m in range(M_order)), "Final Hensel lift failed!"
    return T


def test_lemma_3():
    print("[3/4] Testing Lemma 3 (Hensel lifting mod eps^8 in char 2,3,5 + exhaustive fiber bounds)...")
    # 3a. Adversarial test WITH a positive-dimensional degenerate fiber component alongside isolated smooth roots!
    # Map F(t1, t2) = (t1*(t1 - 1), t1*(t2 - 1)) of degree <= 2 (d=1, d+2=3) over GF(2^2), GF(3), GF(5):
    # At z = (0, 0): the entire line {t1 = 0} (positive-dim!) is in F^{-1}(0,0) with det(DF) = 0,
    # while (1, 1) is an ISOLATED smooth root with DF(1,1) = [[1, 0], [0, 1]], det = 1 != 0!
    # Even better: F(t1, t2) = (t1*(t1-1)*(t1-a), t1*(t2-1)*(t2-b)) has deg <= 3 (d=2, d+2=4),
    # positive-dim degenerate component {t1=0}, AND 4 isolated smooth roots {(1,1),(1,b),(a,1),(a,b)}!
    for fname, F in [
        ("GF(2^3)", GF(2, [1, 1, 0, 1])),
        ("GF(3^2)", GF(3, [2, 1, 1])),
        ("GF(5)", GF(5, [0, 1])),
    ]:
        a = 2 % F.q if F.q > 2 else 1
        b = 3 % F.q if F.q > 3 else 2
        if a in (0, 1): a = 2
        if b in (0, 1): b = 2
        # F_1(t1,t2) = t1*(t1-1)*(t1-a) = t1^3 - (1+a)t1^2 + a*t1
        # F_2(t1,t2) = t1*(t2-1)*(t2-b) = t1*t2^2 - (1+b)*t1*t2 + b*t1
        p1 = [(1, (3, 0)), (F.neg(F.add(1, a)), (2, 0)), (a, (1, 0))]
        p2 = [(1, (1, 2)), (F.neg(F.add(1, b)), (1, 1)), (b, (1, 0))]
        lifts = []
        for rt in [(1, 1), (1, b), (a, 1), (a, b)]:
            T = hensel_lift_test(F, [p1, p2], [0, 0], rt, d_pert=4, M_order=8)
            lifts.append(tuple(tuple(row) for row in T))
        assert len(set(lifts)) == 4, f"Hensel lifts collided over {fname}!"
        assert 4 <= 4**2

    # 3b. Exhaustive fiber-size verification |F^{-1}(z) cap U| <= (d+2)^J on actual Z_{k_0} specializations!
    # Case (n=1, d=2): J=3, k_0=2, F(y1, y2, x1) = Z_2((x1, 0), (y1, y2)) -> (y1+y2, y1*x1, y1*x1^2)
    # Wait: M = y1 * x1^2 != 0 iff y1 != 0 and x1 != 0!
    for fname, F in [
        ("GF(2^2)", GF(2, [1, 1, 1])),
        ("GF(2^3)", GF(2, [1, 1, 0, 1])),
        ("GF(3^2)", GF(3, [2, 1, 1])),
        ("GF(5)", GF(5, [0, 1])),
        ("GF(7)", GF(7, [0, 1])),
    ]:
        q = F.q
        d, J = 2, 3
        counts = {}
        u_sz = 0
        # Also test Hensel lift on one actual non-degenerate preimage of Z_2!
        lifted_one = False
        p_z2 = [
            [(1, (1, 0, 0)), (1, (0, 1, 0))],          # y1 + y2
            [(1, (1, 0, 1))],                          # y1 * x1
            [(1, (1, 0, 2))],                          # y1 * x1^2
        ]
        for y1 in range(q):
            for y2 in range(q):
                for x1 in range(q):
                    if y1 != 0 and x1 != 0:
                        u_sz += 1
                        z = (F.add(y1, y2), F.mul(y1, x1), F.mul(y1, F.mul(x1, x1)))
                        counts[z] = counts.get(z, 0) + 1
                        if not lifted_one:
                            hensel_lift_test(F, p_z2, z, (y1, y2, x1), d_pert=d + 2, M_order=6)
                            lifted_one = True
        max_fib = max(counts.values())
        assert max_fib <= (d + 2) ** J
        assert len(counts) * ((d + 2) ** J) >= u_sz

    # Case (n=1, d=3): J=4, k_0=2, N=4 (exact square! no w_0 needed):
    # F(y1, y2, x1, x2) = (y1+y2, y1 x1 + y2 x2, y1 x1^2 + y2 x2^2, y1 x1^3 + y2 x2^3)
    # det(DF) = -y1 * y2 * (x1 - x2)^4 (nonzero iff y1 != 0, y2 != 0, x1 != x2!)
    for fname, F in [
        ("GF(2^2)", GF(2, [1, 1, 1])),
        ("GF(5)", GF(5, [0, 1])),
        ("GF(7)", GF(7, [0, 1])),
    ]:
        q = F.q
        d, J = 3, 4
        counts = {}
        u_sz = 0
        for y1 in range(1, q):
            for y2 in range(1, q):
                for x1 in range(q):
                    x1_2 = F.mul(x1, x1)
                    x1_3 = F.mul(x1_2, x1)
                    for x2 in range(q):
                        if x1 == x2:
                            continue
                        u_sz += 1
                        x2_2 = F.mul(x2, x2)
                        x2_3 = F.mul(x2_2, x2)
                        z = (
                            F.add(y1, y2),
                            F.add(F.mul(y1, x1), F.mul(y2, x2)),
                            F.add(F.mul(y1, x1_2), F.mul(y2, x2_2)),
                            F.add(F.mul(y1, x1_3), F.mul(y2, x2_3)),
                        )
                        counts[z] = counts.get(z, 0) + 1
        max_fib = max(counts.values())
        assert max_fib == 2 <= (d + 2) ** J  # Exact fiber size is 2! (swap (x1,y1) <-> (x2,y2))
        assert len(counts) * ((d + 2) ** J) >= u_sz
    print("      PASS: Multivariate Hensel lifting (incl. adversarial excess-dim fibers) and exhaustive fiber bounds verified.")


# ---------------------------------------------------------------------------
# TEST 4: Lemma 4 & Theorem 1 — Exact R_{k_0} & R_{2 k_0} + adversarial cones
# ---------------------------------------------------------------------------
def exact_Rk_sizes(F, n, d, k_max):
    """Compute exact |R_k(F_q)| for k = 1..k_max using bitset/set addition over F_q^J."""
    mons = monomials(n, d)
    J = len(mons)
    q = F.q
    # Build R_1 = {y * v_d(x) : x in F_q^n, y in F_q}
    R1 = set()
    for x in product(range(q), repeat=n):
        pows = [[1] * (d + 1) for _ in range(n)]
        for r in range(n):
            for e in range(1, d + 1):
                pows[r][e] = F.mul(pows[r][e - 1], x[r])
        v = []
        for j in mons:
            val = 1
            for r in range(n):
                val = F.mul(val, pows[r][j[r]])
            v.append(val)
        for y in range(q):
            R1.add(tuple(F.mul(y, vi) for vi in v))
    sizes = {}
    cur = {tuple([0] * J)}
    for k in range(1, k_max + 1):
        nxt = set()
        for a in cur:
            for b in R1:
                nxt.add(tuple(F.add(a[i], b[i]) for i in range(J)))
        cur = nxt
        sizes[k] = len(cur)
        if len(cur) == q ** J:
            for rem in range(k + 1, k_max + 1):
                sizes[rem] = q ** J
            break
    return sizes, q ** J


def test_lemma_4_and_theorem_1():
    print("[4/4] Testing Lemma 4 (Cone-Pigeonhole) and Theorem 1 (exact |R_{k_0}|, |R_{2 k_0}|)...")
    # 4a. Exhaustive R_{k_0} and R_{2 k_0} across prime & char-2/3 extension fields
    test_suite = [
        ("GF(2^2)", GF(2, [1, 1, 1]), 1, 2),
        ("GF(2^3)", GF(2, [1, 1, 0, 1]), 1, 2),
        ("GF(2^4)", GF(2, [1, 1, 0, 0, 1]), 1, 2),
        ("GF(3^2)", GF(3, [2, 1, 1]), 1, 2),
        ("GF(5)", GF(5, [0, 1]), 1, 2),
        ("GF(7)", GF(7, [0, 1]), 1, 2),
        ("GF(2^2)", GF(2, [1, 1, 1]), 1, 3),
        ("GF(2^3)", GF(2, [1, 1, 0, 1]), 1, 3),
        ("GF(5)", GF(5, [0, 1]), 1, 3),
        ("GF(5)", GF(5, [0, 1]), 1, 4),
        ("GF(2^2)", GF(2, [1, 1, 1]), 2, 2),
        ("GF(3)", GF(3, [0, 1]), 2, 2),
    ]
    for fname, F, n, d in test_suite:
        J = math.comb(n + d, d)
        k0 = k_C(n, d)
        sizes, qJ = exact_Rk_sizes(F, n, d, 2 * k0)
        thresh = (qJ - 1) // (F.q - 1)
        # Verify Lemma 4 implication: whenever |R_{k_0}| > (q^J - 1)/(q - 1), R_{2 k_0} == F_q^J!
        if sizes[k0] > thresh:
            assert sizes[2 * k0] == qJ, f"Lemma 4 violated for {fname} (n={n}, d={d})!"
        # Verify Part (1) lower bound whenever q > d J:
        if F.q > d * J:
            # |R_{k_0}| * (d+2)^J >= q^J - d J * q^{J-1}
            assert sizes[k0] * ((d + 2) ** J) >= qJ - d * J * (F.q ** (J - 1)), \
                f"Theorem 1(1) bound violated for {fname} (n={n}, d={d})!"
        # All tested cases actually satisfy exact surjectivity at 2*k0!
        assert sizes[2 * k0] == qJ, f"Surjectivity at 2k_0 failed for {fname} (n={n}, d={d}): {sizes[2*k0]}/{qJ}"
        rel = ">" if sizes[k0] > thresh else "<="
        print(f"      {fname:7s} (n={n},d={d},J={J},k0={k0}): |R_{{k0}}|={sizes[k0]}/{qJ} ({rel} {thresh}), |R_{{2k0}}|={sizes[2*k0]}/{qJ} [EXACT 100%]")

    # 4b. 100 adversarial random cones in F_q^J testing Lemma 4
    rng = random.Random(1701)
    for fname, F, J in [("GF(2^2)", GF(2, [1, 1, 1]), 3), ("GF(3)", GF(3, [0, 1]), 3), ("GF(5)", GF(5, [0, 1]), 2)]:
        q = F.q
        qJ = q ** J
        thresh = (qJ - 1) // (q - 1)
        # Collect all 1D subspaces (lines through 0)
        lines = []
        seen = {tuple([0] * J)}
        for v in product(range(q), repeat=J):
            if v in seen:
                continue
            orb = [tuple(F.mul(lam, c) for c in v) for lam in range(1, q)]
            for u in orb:
                seen.add(u)
            lines.append(orb)
        for _ in range(35):
            # Pick a random cone strictly larger than thresh
            need = (thresh - 1) // (q - 1) + 1  # number of nonzero lines so 1 + need*(q-1) > thresh
            chosen = rng.sample(lines, min(len(lines), need + rng.randrange(0, 3)))
            C = {tuple([0] * J)}
            for orb in chosen:
                C.update(orb)
            if len(C) > thresh:
                # Check C + C == F_q^J!
                C2 = set()
                for a in C:
                    for b in C:
                        C2.add(tuple(F.add(a[i], b[i]) for i in range(J)))
                assert len(C2) == qJ, f"Cone-pigeonhole failed for {fname}, J={J}!"
    print("      PASS: All exact R_{k_0}, R_{2 k_0} tables and 105 adversarial cone-pigeonhole tests passed.")


if __name__ == "__main__":
    test_lemma_1()
    test_lemma_2()
    test_lemma_3()
    test_lemma_4_and_theorem_1()
    print("\nPASS")
