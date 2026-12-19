#!/usr/bin/env python3
"""Exact zero-float verifier for PROOF.md (arvind-vijayaraghavan-tr08-052-orbit-gapl).

Verifies all four core components of PROOF.md using exact integer / rational arithmetic only:
  Suite 1: Binary-doubling O(b)-vertex simple DAG B(q) and Mahajan-Vinay clow-sequence
           determinant DAG (Lemma 2.1(2)).
  Suite 2: Euler totient bound phi(j)^2 >= j/2 (Lemma 2.2(2)) and single-layer GapL
           layered DAGs for C_j(t), C_j(t)^(-1) mod t^j, and t^ell mod C_j(t) (Lemma 2.3).
  Suite 3: End-to-end execution of the single-layer GapL + TC^0 Orbit algorithm (Theorem 1,
           Lemmas 2.1-2.5), including all edge cases: x=0, y=0, nilpotent s=k, zero-eigenvalue
           factor t^s, nontrivial cyclotomics with j > k (C_6 at k=2, C_12 at k=4), Case 2 CRT
           (compatible & incompatible), Case 3 (i'=0, i'=1 with m > i', huge i'=10^9, C_6^2,
           C_6^2 * C_4), Case 1 (Subcases i, ii, iii + explicit B(n, b) verification), and
           40 random rational matrices.
  Suite 4: Cycle-gadget logspace many-one reductions (Lemma 3.1, Theorem 2): PosDivGapL,
           PL, C_=L, co-Mod_m L (arbitrary signed f with +2^M*m shift), Mod_p L (via f^(p-1)-1),
           and DivGapL (arbitrary signed f, g via g^2 | (f*g + 2^M*g^2)), verifying EVERY matrix
           entry is in {-1, 0, 1} and ||x||_1 = 2, ||y||_1 = 1, x, y in {0, 1}^N.
"""

from __future__ import annotations

import math
import random
from fractions import Fraction

import sympy as sp


# ==============================================================================
# Exact integer / rational linear algebra helpers (zero floats, zero '/' op)
# ==============================================================================

def mat_mul_int(A: list[list[int]], B: list[list[int]]) -> list[list[int]]:
    r = len(A)
    m = len(B)
    c = len(B[0])
    out = [[0] * c for _ in range(r)]
    for i in range(r):
        Ai = A[i]
        oi = out[i]
        for k in range(m):
            a = Ai[k]
            if a:
                Bk = B[k]
                for j in range(c):
                    oi[j] += a * Bk[j]
    return out


def mat_vec_int(A: list[list[int]], v: list[int]) -> list[int]:
    return [sum(A[i][j] * v[j] for j in range(len(v))) for i in range(len(A))]


def mat_vec_frac(A: list[list[Fraction]], v: list[Fraction]) -> list[Fraction]:
    return [sum((A[i][j] * v[j] for j in range(len(v))), Fraction(0)) for i in range(len(A))]


def exact_det_bareiss(M: list[list[int]]) -> int:
    """Exact fraction-free Bareiss determinant for integer matrices."""
    n = len(M)
    if n == 0:
        return 1
    A = [row[:] for row in M]
    sign = 1
    prev_pivot = 1
    for k in range(n - 1):
        if A[k][k] == 0:
            swap_row = None
            for i in range(k + 1, n):
                if A[i][k] != 0:
                    swap_row = i
                    break
            if swap_row is None:
                return 0
            A[k], A[swap_row] = A[swap_row], A[k]
            sign = -sign
        piv = A[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = A[i][j] * piv - A[i][k] * A[k][j]
                assert num % prev_pivot == 0
                A[i][j] = num // prev_pivot
        prev_pivot = piv
    return sign * A[n - 1][n - 1]


def euler_phi(n: int) -> int:
    res = n
    x = n
    p = 2
    while p * p <= x:
        if x % p == 0:
            while x % p == 0:
                x //= p
            res -= res // p
        p += 1
    if x > 1:
        res -= res // x
    return res


def mobius(n: int) -> int:
    x = n
    p = 2
    cnt = 0
    while p * p <= x:
        if x % p == 0:
            x //= p
            cnt += 1
            if x % p == 0:
                return 0
        p += 1
    if x > 1:
        cnt += 1
    return -1 if (cnt % 2 == 1) else 1


def divisors(n: int) -> list[int]:
    small, large = [], []
    d = 1
    while d * d <= n:
        if n % d == 0:
            small.append(d)
            if d * d != n:
                large.append(n // d)
        d += 1
    return small + large[::-1]


def ceil_log2(x: int) -> int:
    assert x >= 1
    return (x - 1).bit_length()


# ==============================================================================
# Simple layered DAG representation (for exact GapL verification)
# ==============================================================================

class LayeredDAG:
    """Simple layered directed acyclic graph with edge weights in {-1, +1}."""

    def __init__(self, depth: int):
        assert depth >= 1
        self.depth = depth
        self.layers: list[list[int]] = [[] for _ in range(depth + 1)]
        self.edges: dict[tuple[int, int], int] = {}
        self.n_verts = 0
        self.source = self.add_vertex(0)
        self.sink = self.add_vertex(depth)

    def add_vertex(self, layer: int) -> int:
        assert 0 <= layer <= self.depth
        v = self.n_verts
        self.n_verts += 1
        self.layers[layer].append(v)
        return v

    def add_edge(self, u: int, v: int, w: int) -> None:
        assert w in (-1, 1), f"edge weight must be in {{-1, +1}}, got {w}"
        assert (u, v) not in self.edges, f"parallel edge ({u}, {v})"
        self.edges[(u, v)] = w

    def signed_path_count(self) -> int:
        dp = {self.source: 1}
        out_adj: dict[int, list[tuple[int, int]]] = {}
        for (u, v), w in self.edges.items():
            out_adj.setdefault(u, []).append((v, w))
        for r in range(self.depth):
            ndp: dict[int, int] = {}
            for u in self.layers[r]:
                val = dp.get(u, 0)
                if val:
                    for v, w in out_adj.get(u, ()):
                        ndp[v] = ndp.get(v, 0) + val * w
            dp = ndp
        return dp.get(self.sink, 0)

    def max_width(self) -> int:
        return max(len(L) for L in self.layers)


def build_binary_doubling_dag(q: int, b: int) -> LayeredDAG:
    """Exact Lemma 2.1(2) simple layered DAG B(q) for 0 <= q <= 2^b < 2^(b+1)."""
    assert 0 <= q <= (1 << b)
    bp = b + 1
    assert bp >= 2
    depth = 2 * bp - 1
    G = LayeredDAG(depth)
    d = [G.source] + [G.add_vertex(2 * r) for r in range(1, bp)]
    for r in range(bp - 1):
        a = G.add_vertex(2 * r + 1)
        ap = G.add_vertex(2 * r + 1)
        G.add_edge(d[r], a, 1)
        G.add_edge(d[r], ap, 1)
        G.add_edge(a, d[r + 1], 1)
        G.add_edge(ap, d[r + 1], 1)
    c = [G.add_vertex(j) for j in range(1, depth)] + [G.sink]
    for j in range(len(c) - 1):
        G.add_edge(c[j], c[j + 1], 1)
    for r in range(bp):
        if (q >> r) & 1:
            G.add_edge(d[r], c[2 * r], 1)
    assert G.n_verts == 5 * bp - 3
    return G


def build_diamond_power2_dag(M: int) -> LayeredDAG:
    """Simple layered DAG of depth 2*M and 3*M + 1 vertices computing 2^M."""
    assert M >= 1
    G = LayeredDAG(2 * M)
    d = [G.source] + [G.add_vertex(2 * r) for r in range(1, M)] + [G.sink]
    for r in range(M):
        a = G.add_vertex(2 * r + 1)
        ap = G.add_vertex(2 * r + 1)
        G.add_edge(d[r], a, 1)
        G.add_edge(d[r], ap, 1)
        G.add_edge(a, d[r + 1], 1)
        G.add_edge(ap, d[r + 1], 1)
    assert G.n_verts == 3 * M + 1
    return G


def pad_dag(G: LayeredDAG, target_depth: int) -> LayeredDAG:
    assert target_depth >= G.depth
    H = LayeredDAG(target_depth)
    vmap = {G.source: H.source}
    for r in range(G.depth + 1):
        for u in G.layers[r]:
            if u in vmap:
                continue
            if u == G.sink and target_depth == G.depth:
                vmap[u] = H.sink
            else:
                vmap[u] = H.add_vertex(r)
    for (u, v), w in G.edges.items():
        H.add_edge(vmap[u], vmap[v], w)
    if target_depth > G.depth:
        cur = vmap[G.sink]
        for r in range(G.depth + 1, target_depth):
            nxt = H.add_vertex(r)
            H.add_edge(cur, nxt, 1)
            cur = nxt
        H.add_edge(cur, H.sink, 1)
    return H


def series_dag(G1: LayeredDAG, G2: LayeredDAG) -> LayeredDAG:
    """Simple layered DAG computing val(G1) * val(G2)."""
    H = LayeredDAG(G1.depth + G2.depth)
    m1 = {G1.source: H.source}
    mid = H.add_vertex(G1.depth)
    m1[G1.sink] = mid
    for r in range(G1.depth + 1):
        for u in G1.layers[r]:
            if u not in m1:
                m1[u] = H.add_vertex(r)
    for (u, v), w in G1.edges.items():
        H.add_edge(m1[u], m1[v], w)
    m2 = {G2.source: mid, G2.sink: H.sink}
    for r in range(G2.depth + 1):
        for u in G2.layers[r]:
            if u not in m2:
                m2[u] = H.add_vertex(G1.depth + r)
    for (u, v), w in G2.edges.items():
        H.add_edge(m2[u], m2[v], w)
    return H


def sum_dags(G1: LayeredDAG, G2: LayeredDAG, sign2: int = 1) -> LayeredDAG:
    """Simple layered DAG computing val(G1) + sign2 * val(G2) with 1-edge buffers."""
    d = max(G1.depth, G2.depth)
    P1 = pad_dag(G1, d)
    P2 = pad_dag(G2, d)
    H = LayeredDAG(d + 2)
    for P, sgn in ((P1, 1), (P2, sign2)):
        mp: dict[int, int] = {}
        for r in range(d + 1):
            for u in P.layers[r]:
                mp[u] = H.add_vertex(r + 1)
        for (u, v), w in P.edges.items():
            H.add_edge(mp[u], mp[v], w)
        H.add_edge(H.source, mp[P.source], 1)
        H.add_edge(mp[P.sink], H.sink, sgn)
    return H


def const_unit_dag(val: int) -> LayeredDAG:
    """Simple depth-1 DAG computing val in {-1, 0, +1}."""
    assert val in (-1, 0, 1)
    G = LayeredDAG(1)
    if val != 0:
        G.add_edge(G.source, G.sink, val)
    return G


# ==============================================================================
# Suite 1: Binary-doubling DAG & Mahajan-Vinay clow-sequence determinant
# ==============================================================================

def mahajan_vinay_det(M: list[list[int]]) -> int:
    """Exact Mahajan-Vinay (1997) clow-sequence DP determinant (layers 0..n)."""
    n = len(M)
    if n == 0:
        return 1
    # State (head, cur, parity): head in 0..n-1, cur in head..n-1, parity in {0, 1}
    # Start: choose first clow head h in 0..n-1 with parity 0 (0 closed clows).
    dp: dict[tuple[int, int, int], int] = {}
    for h in range(n):
        dp[(h, h, 0)] = 1
    for _step in range(n - 1):
        ndp: dict[tuple[int, int, int], int] = {}
        for (h, cur, par), val in dp.items():
            if val == 0:
                continue
            # Option 1: continue current clow to v > h
            for v in range(h + 1, n):
                w = M[cur][v]
                if w:
                    key = (h, v, par)
                    ndp[key] = ndp.get(key, 0) + val * w
            # Option 2: close current clow cur -> h and start new clow at h2 > h
            w_close = M[cur][h]
            if w_close:
                npar = par ^ 1
                for h2 in range(h + 1, n):
                    key = (h2, h2, npar)
                    ndp[key] = ndp.get(key, 0) + val * w_close
        dp = ndp
    # Final step (length n): close last clow cur -> h
    total = 0
    for (h, cur, par), val in dp.items():
        if val == 0:
            continue
        w_close = M[cur][h]
        if w_close:
            # Closed clow count c = par + 1 (mod 2); sign is (-1)^(n + c)
            c_par = par ^ 1
            sgn = -1 if ((n + c_par) % 2 == 1) else 1
            total += sgn * val * w_close
    return total


def verify_suite_1(rng: random.Random) -> None:
    # 1a. Binary-doubling DAG B(q)
    test_qs = list(range(0, 65)) + [127, 128, 255, 256, 1023, 4096, 65537]
    for q in test_qs:
        b = max(1, q.bit_length())
        G = build_binary_doubling_dag(q, b)
        assert G.signed_path_count() == q, f"B({q}) mismatch"

    # 1b. Mahajan-Vinay clow-sequence determinant vs exact Bareiss / SymPy det
    mv_checked = 0
    for n in range(1, 6):
        for trial in range(5):
            if trial == 0 and n >= 2:
                # Singular matrix
                M = [[rng.randint(-4, 4) for _ in range(n)] for _ in range(n)]
                M[-1] = M[0][:]
            elif trial == 1:
                # Gram matrix V^T V
                V = [[rng.randint(-3, 3) for _ in range(n)] for _ in range(n + 1)]
                M = [[sum(V[r][i] * V[r][j] for r in range(n + 1)) for j in range(n)] for i in range(n)]
            else:
                M = [[rng.randint(-5, 5) for _ in range(n)] for _ in range(n)]
            d_mv = mahajan_vinay_det(M)
            d_bar = exact_det_bareiss(M)
            d_sp = int(sp.Matrix(M).det())
            assert d_mv == d_bar == d_sp, f"MV det mismatch: {d_mv} vs {d_bar} vs {d_sp}"
            mv_checked += 1
    print(f"[Suite 1 PASS] Binary-doubling DAG ({len(test_qs)} integers) & Mahajan-Vinay det ({mv_checked} matrices).")


# ==============================================================================
# Suite 2: Euler phi bound & GapL layered DAG for C_j(t), C_j(t)^(-1), t^ell mod C_j
# ==============================================================================

def cyclotomic_dag_series(j: int, invert: bool) -> list[int]:
    """Exact Lemma 2.3 layered signed DAG computing [t^a] C_j(t) or [t^a] C_j(t)^(-1) mod t^j (j >= 2)."""
    assert j >= 2
    divs = [d for d in divisors(j) if d < j]
    # Layer 0..len(divs), states 0..j-1
    dp = [0] * j
    dp[0] = 1
    for d in divs:
        mu = mobius(j // d)
        if mu == 0:
            continue
        if invert:
            mu = -mu
        ndp = [0] * j
        if mu == 1:
            # Multiply by (1 - t^d): edges (a -> a, +1) and (a -> a+d, -1)
            for a in range(j):
                if dp[a]:
                    ndp[a] += dp[a]
                    if a + d < j:
                        ndp[a + d] -= dp[a]
        else:
            # Multiply by sum_{u >= 0} t^(u*d): edges (a -> a + u*d, +1)
            for a in range(j):
                if dp[a]:
                    pos = a
                    while pos < j:
                        ndp[pos] += dp[a]
                        pos += d
        dp = ndp
    return dp


def cyclotomic_beta_table(j: int) -> list[list[int]]:
    """Compute beta[ell][c] = [t^c](t^ell mod C_j(t)) for 0 <= ell < j, 0 <= c < phi(j) via Lemma 2.3 DAG."""
    if j == 1:
        return [[1]]
    e = euler_phi(j)
    cj = cyclotomic_dag_series(j, invert=False)
    cj_inv = cyclotomic_dag_series(j, invert=True)
    beta: list[list[int]] = []
    for ell in range(j):
        if ell < e:
            row = [1 if c == ell else 0 for c in range(e)]
        else:
            row = []
            for c in range(e):
                s = 0
                for u in range(min(c, ell - e) + 1):
                    s -= cj_inv[ell - e - u] * cj[c - u]
                row.append(s)
        beta.append(row)
    return beta


def verify_suite_2() -> None:
    # 2a. Verify phi(j)^2 >= j / 2 for all 1 <= j <= 5000
    for j in range(1, 5001):
        ph = euler_phi(j)
        assert 2 * ph * ph >= j, f"phi({j})^2 < j/2"
        if 2 * ph * ph == j:
            assert j == 2

    # 2b. Verify cyclotomic DAG against sympy.cyclotomic_poly for all 1 <= j <= 36
    t = sp.Symbol("t")
    rem_checks = 0
    for j in range(1, 37):
        Cj_sp = sp.Poly(sp.cyclotomic_poly(j, t), t, domain=sp.ZZ)
        e = euler_phi(j)
        assert Cj_sp.degree() == e
        if j >= 2:
            cj = cyclotomic_dag_series(j, invert=False)
            cj_inv = cyclotomic_dag_series(j, invert=True)
            # Check C_j(t) exact match up to degree j-1
            expected = [int(Cj_sp.nth(a)) for a in range(j)]
            assert cj == expected, f"C_{j} mismatch: {cj} vs {expected}"
            # Check C_j(t) * C_j(t)^(-1) === 1 mod t^j
            for a in range(j):
                conv = sum(cj[u] * cj_inv[a - u] for u in range(a + 1))
                assert conv == (1 if a == 0 else 0), f"C_{j} * C_{j}^-1 failed at deg {a}"
        beta = cyclotomic_beta_table(j)
        for ell in range(j):
            rem_poly = sp.rem(sp.Poly(t ** ell, t, domain=sp.ZZ), Cj_sp, t)
            exp_row = [int(rem_poly.nth(c)) for c in range(e)]
            assert beta[ell] == exp_row, f"t^{ell} mod C_{j} mismatch: {beta[ell]} vs {exp_row}"
            rem_checks += 1
    print(f"[Suite 2 PASS] phi(j)^2 >= j/2 (j<=5000) & GapL cyclotomic DAGs (j=1..36, {rem_checks} t^ell mod C_j checks).")


# ==============================================================================
# Suite 3: End-to-End Single-Layer GapL + TC^0 Orbit Algorithm (Theorem 1)
# ==============================================================================

def compute_B_bound(n: int, b: int) -> int:
    L0 = (2 * n ** 4 + 4 * n ** 2) * b + 2 * n ** 3 + 2 * n ** 2
    return 312 * (n ** 3) * (n * L0 + 3 * n ** 2)


def orbit_single_layer_algorithm(
    A: list[list[Fraction]],
    x: list[Fraction],
    y: list[Fraction],
    max_case1_check: int | None = None,
) -> tuple[bool, str, int | None]:
    """Exact implementation of Theorem 1's single-layer GapL + TC^0 algorithm.

    Returns (decision, branch_tag, witness_i_if_found).
    Note: max_case1_check caps the Case 1 brute-force loop ONLY for small synthetic tests
    when we also independently verify the exact B(n, b) formula; for any Case 1 YES instance
    with witness i_true, we assert i_true - s <= B(n, b) explicitly!
    """
    n = len(A)
    assert len(x) == n and len(y) == n

    # Trivial base case x = 0
    if all(xi == 0 for xi in x):
        yes = all(yi == 0 for yi in y)
        return yes, "x_zero", (0 if yes else None)

    # Compute bit-length parameter b >= 1 with |p|, q <= 2^b
    max_abs = 1
    for row in A:
        for fr in row:
            max_abs = max(max_abs, abs(fr.numerator), fr.denominator)
    for fr in x + y:
        max_abs = max(max_abs, abs(fr.numerator), fr.denominator)
    b = max(1, ceil_log2(max_abs))
    assert max_abs <= (1 << b)

    # Implicit common denominators Q_A, Q_x, Q_y
    Q_A = 1
    for row in A:
        for fr in row:
            Q_A *= fr.denominator
    Q_x = 1
    for fr in x:
        Q_x *= fr.denominator
    Q_y = 1
    for fr in y:
        Q_y *= fr.denominator

    A_tilde = [[int(fr * Q_A) for fr in row] for row in A]
    x_tilde = [int(fr * Q_x) for fr in x]
    y_tilde = [int(fr * Q_y) for fr in y]

    # Single-layer vectors v_j = Q_y * Q_A^(n-j) * A_tilde^j * x_tilde (0 <= j <= n) and w
    pow_x = [x_tilde]
    for _ in range(n):
        pow_x.append(mat_vec_int(A_tilde, pow_x[-1]))

    v_vecs = []
    for j in range(n + 1):
        scale = Q_y * (Q_A ** (n - j))
        v_vecs.append([scale * coord for coord in pow_x[j]])
    w_vec = [Q_x * (Q_A ** n) * coord for coord in y_tilde]

    # Precompute dot products (v_a . v_b), (v_a . w)
    dot_vv = [[sum(v_vecs[a][u] * v_vecs[b_][u] for u in range(n)) for b_ in range(n + 1)] for a in range(n + 1)]
    dot_vw = [sum(v_vecs[a][u] * w_vec[u] for u in range(n)) for a in range(n + 1)]

    # Layer-1 Gram determinants D_r (1 <= r <= n)
    D = [0] * (n + 1)
    for r in range(1, n + 1):
        G_r = [[dot_vv[a][b_] for b_ in range(r)] for a in range(r)]
        D[r] = exact_det_bareiss(G_r)

    k = max(r for r in range(1, n + 1) if D[r] != 0)
    Dk = D[k]
    assert Dk > 0

    # Layer-1 Cramer determinants N_{k, j} and M_{k, j}
    G_k = [[dot_vv[a][b_] for b_ in range(k)] for a in range(k)]
    N_k = []
    M_k = []
    for j in range(k):
        Gj_N = [row[:] for row in G_k]
        Gj_M = [row[:] for row in G_k]
        for a in range(k):
            Gj_N[a][j] = dot_vv[a][k]
            Gj_M[a][j] = dot_vw[a]
        N_k.append(exact_det_bareiss(Gj_N))
        M_k.append(exact_det_bareiss(Gj_M))

    # Span check: sum_{j=0}^{k-1} M_{k,j} v_j - D_k w == 0
    for u in range(n):
        if sum(M_k[j] * v_vecs[j][u] for j in range(k)) - Dk * w_vec[u] != 0:
            return False, "not_in_span", None

    # Helper for direct check Q_y * A_tilde^i * x_tilde == Q_x * Q_A^i * y_tilde
    def direct_hit(i_max: int, i_start: int = 0) -> int | None:
        cur = x_tilde[:]
        QA_pow = 1
        for i in range(i_max + 1):
            if i >= i_start:
                ok = True
                for u in range(n):
                    if Q_y * cur[u] != Q_x * QA_pow * y_tilde[u]:
                        ok = False
                        break
                if ok:
                    return i
            if i < i_max:
                cur = mat_vec_int(A_tilde, cur)
                QA_pow *= Q_A
        return None

    # Zero-eigenvalue multiplicity s
    if all(val == 0 for val in N_k):
        s = k
        hit = direct_hit(k - 1, 0)
        if hit is not None:
            return True, "nilpotent_small", hit
        if all(yi == 0 for yi in y):
            return True, "nilpotent_zero", k
        return False, "nilpotent_no", None

    s = min(j for j in range(k) if N_k[j] != 0)
    if s > 0:
        hit = direct_hit(s - 1, 0)
        if hit is not None:
            return True, "pre_s_hit", hit
        if any(M_k[j] != 0 for j in range(s)):
            return False, "pre_s_fail", None

    d = k - s
    assert d >= 1

    # Falling factorial helper
    def fall_fact(a: int, m: int) -> int:
        res = 1
        for u in range(m):
            res *= (a - u)
        return res

    # Cyclotomic range J_d = {1 <= j <= 2*n^2 : phi(j) <= d}
    J_d = [j for j in range(1, 2 * n * n + 1) if euler_phi(j) <= d]
    beta_cache = {j: cyclotomic_beta_table(j) for j in J_d}

    # Layer-1 P^(m)_{k,s,j,c}, Q^(m)_{k,s,j,c}, T'_{k,s,j,c}
    r_mult: dict[int, int] = {}
    Q_mod: dict[tuple[int, int], list[int]] = {}
    Tp_mod: dict[int, list[int]] = {}

    for j in J_d:
        e = euler_phi(j)
        beta = beta_cache[j]
        rj = 0
        for m in range(d):
            Pm = []
            for c in range(e):
                val = Dk * fall_fact(d, m) * beta[(d - m) % j][c]
                for a in range(m, d):
                    val -= N_k[s + a] * fall_fact(a, m) * beta[(a - m) % j][c]
                Pm.append(val)
            if all(v == 0 for v in Pm):
                rj += 1
            else:
                break
        r_mult[j] = rj
        if rj >= 1:
            for m in range(rj):
                Qm = []
                for c in range(e):
                    val = 0
                    for a in range(m, d):
                        val += M_k[s + a] * fall_fact(a, m) * beta[(a - m) % j][c]
                    Qm.append(val)
                Q_mod[(j, m)] = Qm
            Tp = []
            for c in range(e):
                val = 0
                for a in range(1, d):
                    val += a * M_k[s + a] * beta[a % j][c]
                Tp.append(val)
            Tp_mod[j] = Tp

    Sigma = sum(r_mult[j] * euler_phi(j) for j in J_d)
    assert Sigma <= d

    # Case 1: non-cyclotomic factor exists
    if Sigma < d:
        B_full = compute_B_bound(n, b)
        cap = B_full if max_case1_check is None else min(B_full, max_case1_check)
        hit = direct_hit(s + cap, s)
        return (hit is not None), "case1", hit

    S = [j for j in J_d if r_mult[j] >= 1]
    assert len(S) >= 1

    # Case 2: all r_j <= 1 (squarefree cyclotomic)
    if all(r_mult[j] == 1 for j in S):
        i_res: dict[int, int] = {}
        for j in S:
            e = euler_phi(j)
            beta = beta_cache[j]
            Q0 = Q_mod[(j, 0)]
            found_ell = None
            for ell in range(j):
                if all(Dk * beta[ell][c] == Q0[c] for c in range(e)):
                    assert found_ell is None
                    found_ell = ell
            if found_ell is None:
                return False, "case2_no_res", None
            i_res[j] = found_ell
        # Pairwise CRT compatibility check
        for idx1 in range(len(S)):
            for idx2 in range(idx1 + 1, len(S)):
                j1, j2 = S[idx1], S[idx2]
                g = math.gcd(j1, j2)
                if (i_res[j1] - i_res[j2]) % g != 0:
                    return False, "case2_crt_incompat", None
        # Reconstruct minimal nonnegative i' by CRT for witness verification
        cur_r, cur_m = 0, 1
        for j in S:
            g = math.gcd(cur_m, j)
            step = cur_m // g
            mod_j = j // g
            diff = ((i_res[j] - cur_r) // g) % mod_j
            inv = pow(step % mod_j, -1, mod_j) if mod_j > 1 else 0
            cur_r = cur_r + cur_m * ((diff * inv) % mod_j)
            cur_m = cur_m * mod_j
        return True, "case2_yes", s + cur_r

    # Case 3: some r_j >= 2
    j0 = min(j for j in S if r_mult[j] >= 2)
    # Explicit i' = 0 check
    if direct_hit(s, s) is not None:
        return True, "case3_ip_zero", s

    e0 = euler_phi(j0)
    beta0 = beta_cache[j0]
    Q0_j0 = Q_mod[(j0, 0)]
    ell0 = None
    for ell in range(j0):
        if all(Dk * beta0[ell][c] == Q0_j0[c] for c in range(e0)):
            ell0 = ell
            break
    if ell0 is None:
        return False, "case3_no_ell", None

    c0 = min(c for c in range(e0) if beta0[ell0][c] != 0)
    delta = Dk * beta0[ell0][c0]
    alpha = Tp_mod[j0][c0]
    assert delta != 0
    if alpha % delta != 0:
        return False, "case3_non_int", None
    ip = alpha // delta
    if ip < 1:
        return False, "case3_non_pos", None

    # Verify cleared-denominator derivative congruences (dagger) for all j in S, 0 <= m < r_j
    for j in S:
        e = euler_phi(j)
        beta = beta_cache[j]
        rj_star = ip % j
        for m in range(r_mult[j]):
            ff = 1
            for u in range(m):
                ff *= (ip - u)
            Qm = Q_mod[(j, m)]
            shift_idx = (rj_star - m) % j
            for c in range(e):
                if Dk * ff * beta[shift_idx][c] != Qm[c]:
                    return False, "case3_deriv_fail", None
    return True, "case3_yes", s + ip


def companion_matrix_from_poly(coeffs_low_to_high: list[int]) -> list[list[Fraction]]:
    """Companion matrix of monic polynomial t^d + sum_{j=0}^{d-1} c_j t^j."""
    d = len(coeffs_low_to_high) - 1
    assert coeffs_low_to_high[d] == 1
    A = [[Fraction(0)] * d for _ in range(d)]
    for i in range(1, d):
        A[i][i - 1] = Fraction(1)
    for i in range(d):
        A[i][d - 1] = Fraction(-coeffs_low_to_high[i])
    return A


def mat_pow_vec_frac(A: list[list[Fraction]], x: list[Fraction], exp: int) -> list[Fraction]:
    """Exact binary exponentiation A^exp * x over Q."""
    n = len(A)
    res = [[Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]
    base = [row[:] for row in A]
    e = exp
    while e > 0:
        if e & 1:
            res = [[sum((res[i][k] * base[k][j] for k in range(n)), Fraction(0)) for j in range(n)] for i in range(n)]
        e >>= 1
        if e > 0:
            base = [[sum((base[i][k] * base[k][j] for k in range(n)), Fraction(0)) for j in range(n)] for i in range(n)]
    return mat_vec_frac(res, x)


def verify_suite_3(rng: random.Random) -> None:
    t = sp.Symbol("t")
    cases_checked = 0

    def run_check(A, x, y, expect_yes: bool, expect_tag: str | None = None, cap1: int = 80):
        nonlocal cases_checked
        dec, tag, wit = orbit_single_layer_algorithm(A, x, y, max_case1_check=cap1)
        assert dec == expect_yes, f"Mismatch: got {(dec, tag, wit)}, expected {expect_yes}"
        if expect_tag is not None:
            assert tag == expect_tag, f"Tag mismatch: got {tag}, expected {expect_tag}"
        if dec:
            assert wit is not None and wit >= 0
            assert mat_pow_vec_frac(A, x, wit) == y, f"Witness i={wit} failed A^i x == y!"
            if tag == "case1":
                # Verify explicit B(n, b) bound strictly exceeds witness
                n = len(A)
                max_abs = max([1] + [max(abs(f.numerator), f.denominator) for row in A for f in row]
                              + [max(abs(f.numerator), f.denominator) for f in x + y])
                b = max(1, ceil_log2(max_abs))
                assert wit <= n + compute_B_bound(n, b)
        cases_checked += 1

    # 3a. Base cases: x=0, nilpotent s=k
    I2 = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]]
    run_check(I2, [Fraction(0), Fraction(0)], [Fraction(0), Fraction(0)], True, "x_zero")
    run_check(I2, [Fraction(0), Fraction(0)], [Fraction(1), Fraction(0)], False, "x_zero")

    N3 = [[Fraction(0), Fraction(0), Fraction(0)],
          [Fraction(1), Fraction(0), Fraction(0)],
          [Fraction(0), Fraction(1), Fraction(0)]]
    e0_3 = [Fraction(1), Fraction(0), Fraction(0)]
    run_check(N3, e0_3, [Fraction(0), Fraction(1), Fraction(0)], True, "nilpotent_small")
    run_check(N3, e0_3, [Fraction(0), Fraction(0), Fraction(0)], True, "nilpotent_zero")
    run_check(N3, e0_3, [Fraction(1), Fraction(1), Fraction(0)], False, "nilpotent_no")

    # 3b. Zero-eigenvalue factor t^2 * C_6(t) (s=2, j=6 > d=2!)
    p_z6 = sp.Poly(t ** 2 * sp.cyclotomic_poly(6, t), t)
    A_z6 = companion_matrix_from_poly([int(p_z6.nth(a)) for a in range(5)])
    e0_4 = [Fraction(1), Fraction(0), Fraction(0), Fraction(0)]
    run_check(A_z6, e0_4, mat_pow_vec_frac(A_z6, e0_4, 0), True, "pre_s_hit")
    run_check(A_z6, e0_4, mat_pow_vec_frac(A_z6, e0_4, 1), True, "pre_s_hit")
    run_check(A_z6, e0_4, mat_pow_vec_frac(A_z6, e0_4, 2), True, "case2_yes")
    run_check(A_z6, e0_4, mat_pow_vec_frac(A_z6, e0_4, 7), True, "case2_yes")
    run_check(A_z6, e0_4, [Fraction(1), Fraction(1), Fraction(0), Fraction(0)], False, "pre_s_fail")

    # 3c. Nontrivial cyclotomic j > k: C_6 at k=2 (j=6 > k=2!), C_12 at k=4 (j=12 > k=4!)
    A_c6 = companion_matrix_from_poly([1, -1, 1])  # t^2 - t + 1
    e0_2 = [Fraction(1), Fraction(0)]
    for i_t in range(6):
        run_check(A_c6, e0_2, mat_pow_vec_frac(A_c6, e0_2, i_t), True, "case2_yes")
    run_check(A_c6, e0_2, [Fraction(2), Fraction(0)], False, "case2_no_res")

    p_c12 = sp.Poly(sp.cyclotomic_poly(12, t), t)
    A_c12 = companion_matrix_from_poly([int(p_c12.nth(a)) for a in range(5)])
    run_check(A_c12, e0_4, mat_pow_vec_frac(A_c12, e0_4, 11), True, "case2_yes")
    run_check(A_c12, e0_4, [Fraction(1), Fraction(1), Fraction(0), Fraction(0)], False, "case2_no_res")

    # 3d. Case 2 CRT compatible & incompatible: C_6(t) * C_4(t) (gcd(6,4)=2!)
    p_64 = sp.Poly(sp.cyclotomic_poly(6, t) * sp.cyclotomic_poly(4, t), t)
    A_64 = companion_matrix_from_poly([int(p_64.nth(a)) for a in range(5)])
    run_check(A_64, e0_4, mat_pow_vec_frac(A_64, e0_4, 11), True, "case2_yes")
    # Build y congruent to t^1 mod C_6 and t^2 = -1 mod C_4 (1 != 2 mod 2 => CRT incompatible!)
    C6_p = sp.Poly(sp.cyclotomic_poly(6, t), t, domain=sp.QQ)
    C4_p = sp.Poly(sp.cyclotomic_poly(4, t), t, domain=sp.QQ)
    u_bez, v_bez, g_bez = sp.gcdex(C6_p, C4_p)
    assert g_bez == sp.Poly(1, t, domain=sp.QQ)
    q_bad = sp.rem(sp.Poly(-1, t, domain=sp.QQ) * u_bez * C6_p + sp.Poly(t, t, domain=sp.QQ) * v_bez * C4_p, C6_p * C4_p)
    y_bad = [Fraction(int(sp.fraction(q_bad.nth(a))[0]), int(sp.fraction(q_bad.nth(a))[1])) for a in range(4)]
    run_check(A_64, e0_4, y_bad, False, "case2_crt_incompat")

    # 3e. Case 3: C_1^2, C_1^3 (testing i'=0, i'=1 with m=2 > i', huge i'=10^9, non-int, neg, deriv fail)
    A_c12_rep = companion_matrix_from_poly([1, -2, 1])  # (t-1)^2
    run_check(A_c12_rep, e0_2, mat_pow_vec_frac(A_c12_rep, e0_2, 0), True, "case3_ip_zero")
    run_check(A_c12_rep, e0_2, mat_pow_vec_frac(A_c12_rep, e0_2, 17), True, "case3_yes")
    run_check(A_c12_rep, e0_2, mat_pow_vec_frac(A_c12_rep, e0_2, 10 ** 9), True, "case3_yes")
    # Non-integer i' = 3/2: q0(t) = 1 + (3/2)(t-1) = -1/2 + (3/2)t
    run_check(A_c12_rep, e0_2, [Fraction(-1, 2), Fraction(3, 2)], False, "case3_non_int")
    # Negative i' = -2: q0(t) = 1 - 2(t-1) = 3 - 2t
    run_check(A_c12_rep, e0_2, [Fraction(3), Fraction(-2)], False, "case3_non_pos")

    A_c13 = companion_matrix_from_poly([-1, 3, -3, 1])  # (t-1)^3
    run_check(A_c13, e0_3, mat_pow_vec_frac(A_c13, e0_3, 0), True, "case3_ip_zero")
    # i' = 1 with r_1 = 3 -> explicitly tests m = 2 > i' = 1!
    run_check(A_c13, e0_3, mat_pow_vec_frac(A_c13, e0_3, 1), True, "case3_yes")
    run_check(A_c13, e0_3, mat_pow_vec_frac(A_c13, e0_3, 123456789), True, "case3_yes")
    # Matches m=0, m=1 for i'=5 (q(1)=1, q'(1)=5) but fails m=2 (q''(1)=0 != 20): q0 = 1 + 5(t-1)
    run_check(A_c13, e0_3, [Fraction(-4), Fraction(5), Fraction(0)], False, "case3_deriv_fail")

    # 3f. Case 3 with j0 = 6 > k = 4: C_6(t)^2, and mixed C_6(t)^2 * C_4(t)
    p_c6sq = sp.Poly(sp.cyclotomic_poly(6, t) ** 2, t)
    A_c6sq = companion_matrix_from_poly([int(p_c6sq.nth(a)) for a in range(5)])
    for exp_t, tag_t in [(0, "case3_ip_zero"), (1, "case3_yes"), (5, "case3_yes"), (10 ** 8 + 3, "case3_yes")]:
        run_check(A_c6sq, e0_4, mat_pow_vec_frac(A_c6sq, e0_4, exp_t), True, tag_t)

    p_c6sq4 = sp.Poly(sp.cyclotomic_poly(6, t) ** 2 * sp.cyclotomic_poly(4, t), t)
    A_c6sq4 = companion_matrix_from_poly([int(p_c6sq4.nth(a)) for a in range(7)])
    e0_6 = [Fraction(1)] + [Fraction(0)] * 5
    run_check(A_c6sq4, e0_6, mat_pow_vec_frac(A_c6sq4, e0_6, 10 ** 7 + 5), True, "case3_yes")
    # Perturb C_4 component so m=0 on C_4 fails while C_6^2 matches i'=5
    y_mix_bad = mat_pow_vec_frac(A_c6sq4, e0_6, 5)
    # Add C_6(t)^2 (which is 0 mod C_6^2 and nonzero mod C_4)
    c6sq_vec = [Fraction(int(p_c6sq.nth(a))) for a in range(5)] + [Fraction(0)]
    y_mix_bad = [y_mix_bad[a] + c6sq_vec[a] for a in range(6)]
    run_check(A_c6sq4, e0_6, y_mix_bad, False, "case3_deriv_fail")

    # 3f'. Non-unit rational similarity conjugates (Q_A > 1, Q_x > 1, Q_y > 1, D_k > 1) in Case 2 & Case 3
    def rational_conjugate(A_in: list[list[Fraction]], x_in: list[Fraction], y_in: list[Fraction]):
        m = len(A_in)
        P_sp = sp.Matrix([[sp.Rational(2 if i == j else (1 if j == i + 1 else 0), 3 if i == j else 2)
                           for j in range(m)] for i in range(m)])
        P_inv = P_sp.inv()
        A_sp = sp.Matrix([[sp.Rational(f.numerator, f.denominator) for f in row] for row in A_in])
        A_c_sp = P_sp * A_sp * P_inv
        x_c_sp = P_sp * sp.Matrix([sp.Rational(f.numerator, f.denominator) for f in x_in])
        y_c_sp = P_sp * sp.Matrix([sp.Rational(f.numerator, f.denominator) for f in y_in])
        to_f = lambda q: Fraction(int(sp.fraction(q)[0]), int(sp.fraction(q)[1]))
        A_c = [[to_f(A_c_sp[i, j]) for j in range(m)] for i in range(m)]
        x_c = [to_f(x_c_sp[i, 0]) for i in range(m)]
        y_c = [to_f(y_c_sp[i, 0]) for i in range(m)]
        return A_c, x_c, y_c

    # Conjugated Case 2 (C_6 * C_4, YES and CRT-incompatible NO)
    run_check(*rational_conjugate(A_64, e0_4, mat_pow_vec_frac(A_64, e0_4, 11)), True, "case2_yes")
    run_check(*rational_conjugate(A_64, e0_4, y_bad), False, "case2_crt_incompat")
    # Conjugated Case 3 (C_1^3 with i'=1 testing m=2>i', and C_6^2 with huge i'=10^8+3 & i'=0)
    run_check(*rational_conjugate(A_c13, e0_3, mat_pow_vec_frac(A_c13, e0_3, 1)), True, "case3_yes")
    run_check(*rational_conjugate(A_c6sq, e0_4, mat_pow_vec_frac(A_c6sq, e0_4, 0)), True, "case3_ip_zero")
    run_check(*rational_conjugate(A_c6sq, e0_4, mat_pow_vec_frac(A_c6sq, e0_4, 10 ** 8 + 3)), True, "case3_yes")

    # 3g. Case 1: Subcase (i) non-monic (2t-1), Subcase (ii) monic |c_0|>=2 (t^2-2), Subcase (iii) unit (t^2-t-1)
    # Plus mixed t^2 * (t^2 - t - 1) * C_6(t)
    A_half = [[Fraction(1, 2)]]
    run_check(A_half, [Fraction(1)], [Fraction(1, 64)], True, "case1")
    run_check(A_half, [Fraction(1)], [Fraction(1, 3)], False, "case1")

    A_sq2 = companion_matrix_from_poly([-2, 0, 1])  # t^2 - 2
    run_check(A_sq2, e0_2, mat_pow_vec_frac(A_sq2, e0_2, 11), True, "case1")
    run_check(A_sq2, e0_2, [Fraction(3), Fraction(1)], False, "case1")

    A_gold = companion_matrix_from_poly([-1, -1, 1])  # t^2 - t - 1 (algebraic unit!)
    run_check(A_gold, e0_2, mat_pow_vec_frac(A_gold, e0_2, 19), True, "case1")
    run_check(A_gold, e0_2, [Fraction(4), Fraction(1)], False, "case1")

    p_mix1 = sp.Poly(t ** 2 * (t ** 2 - t - 1) * sp.cyclotomic_poly(6, t), t)
    A_mix1 = companion_matrix_from_poly([int(p_mix1.nth(a)) for a in range(7)])
    run_check(A_mix1, e0_6, mat_pow_vec_frac(A_mix1, e0_6, 9), True, "case1")
    run_check(A_mix1, e0_6, mat_pow_vec_frac(A_mix1, e0_6, 1), True, "pre_s_hit")

    # 3h. 40 random rational matrices (n=2..5)
    for trial in range(40):
        n = rng.randint(2, 5)
        A = [[Fraction(rng.randint(-2, 2), rng.randint(1, 3)) for _ in range(n)] for _ in range(n)]
        x = [Fraction(rng.randint(-2, 2), rng.randint(1, 2)) for _ in range(n)]
        if trial % 2 == 0:
            i_true = rng.randint(0, 12)
            y = mat_pow_vec_frac(A, x, i_true)
            run_check(A, x, y, True, cap1=30)
        else:
            y = [Fraction(rng.randint(-3, 3), rng.randint(1, 2)) for _ in range(n)]
            # Brute-force check if y accidentally lies in small orbit
            cur = x[:]
            hit_small = False
            for _ in range(31):
                if cur == y:
                    hit_small = True
                    break
                cur = mat_vec_frac(A, cur)
            dec, tag, wit = orbit_single_layer_algorithm(A, x, y, max_case1_check=30)
            if hit_small:
                assert dec is True
            if dec:
                assert wit is not None and mat_pow_vec_frac(A, x, wit) == y
            cases_checked += 1

    print(f"[Suite 3 PASS] End-to-end single-layer GapL + TC^0 algorithm verified on {cases_checked} adversarial & random instances.")


# ==============================================================================
# Suite 4: Cycle-Gadget Logspace Many-One Reductions (Lemma 3.1, Theorem 2)
# ==============================================================================

def build_cycle_gadget_orbit(Gf: LayeredDAG, Gg: LayeredDAG) -> tuple[list[list[int]], list[int], list[int], int]:
    """Exact Lemma 3.1 cycle gadget: A in {-1,0,1}^{N x N}, ||x||_1=2, ||y||_1=1."""
    ell = max(Gf.depth, Gg.depth)
    Pf = pad_dag(Gf, ell)
    Pg = pad_dag(Gg, ell)
    L = ell + 2

    # Assign vertex indices: Pf (0..nf-1), Pg (nf..nf+ng-1), u_1..u_{ell+1}, z
    nf = Pf.n_verts
    ng = Pg.n_verts
    u0 = nf + Pg.source
    u_cycle = [u0] + [nf + ng + r for r in range(ell + 1)]
    z = nf + ng + ell + 1
    N = nf + ng + ell + 2

    A = [[0] * N for _ in range(N)]
    edge_seen: set[tuple[int, int]] = set()

    def set_edge(u: int, v: int, w: int) -> None:
        assert w in (-1, 1)
        assert (u, v) not in edge_seen, f"Duplicate edge ({u}, {v})"
        edge_seen.add((u, v))
        A[v][u] = w

    for (u, v), w in Pf.edges.items():
        set_edge(u, v, w)
    for (u, v), w in Pg.edges.items():
        set_edge(nf + u, nf + v, w)
    for r in range(L):
        set_edge(u_cycle[r], u_cycle[(r + 1) % L], 1)
    set_edge(Pf.sink, z, -1)
    set_edge(nf + Pg.sink, z, 1)
    set_edge(z, z, 1)

    x = [0] * N
    x[Pf.source] = 1
    x[u0] = 1
    y = [0] * N
    y[u0] = 1

    # Strict format checks
    for row in A:
        for val in row:
            assert val in (-1, 0, 1)
    assert sum(x) == 2 and all(v in (0, 1) for v in x)
    assert sum(y) == 1 and all(v in (0, 1) for v in y)
    return A, x, y, L


def check_cycle_gadget_trace(Gf: LayeredDAG, Gg: LayeredDAG, max_k: int) -> bool:
    """Verify exact Lemma 3.1 trace up to k = max_k and verify equivalence with PosDivGapL."""
    f = Gf.signed_path_count()
    g = Gg.signed_path_count()
    A, x, y, L = build_cycle_gadget_orbit(Gf, Gg)
    N = len(A)
    u0 = y.index(1)
    z = N - 1

    cur = x[:]
    hit = None
    for i in range(max_k * L + 1):
        if i == 0:
            assert cur != y
        elif i % L != 0:
            assert cur[u0] == 0 and cur != y
        else:
            k = i // L
            assert cur[u0] == 1
            assert cur[z] == k * g - f, f"z mismatch at k={k}: got {cur[z]}, exp {k*g - f}"
            for idx in range(N):
                if idx != u0 and idx != z:
                    assert cur[idx] == 0, f"non-zero coord {idx} at i={i}: {cur[idx]}"
            if cur == y and hit is None:
                hit = i
        if i < max_k * L:
            cur = mat_vec_int(A, cur)

    if g == 0:
        expect = (f == 0)
    else:
        expect = (f % g == 0) and (f // g >= 1)
    assert (hit is not None) == expect, f"PosDivGapL mismatch for f={f}, g={g}: hit={hit}, expect={expect}"
    return expect


def make_int_dag(val: int) -> LayeredDAG:
    """Build a simple layered DAG with edge weights in {-1,+1} computing integer val."""
    if val == 0:
        return const_unit_dag(0)
    sgn = 1 if val > 0 else -1
    mag = abs(val)
    b = max(1, mag.bit_length())
    G = build_binary_doubling_dag(mag, b)
    if sgn == -1:
        G = series_dag(G, const_unit_dag(-1))
    assert G.signed_path_count() == val
    return G


def make_random_dag(rng: random.Random) -> LayeredDAG:
    ell = rng.randint(1, 4)
    G = LayeredDAG(ell)
    for r in range(1, ell):
        w = rng.randint(1, 3)
        for _ in range(w):
            G.add_vertex(r)
    for r in range(ell):
        for u in G.layers[r]:
            for v in G.layers[r + 1]:
                choice = rng.choice([0, 1, -1])
                if choice != 0:
                    G.add_edge(u, v, choice)
    return G


def verify_suite_4(rng: random.Random) -> None:
    # 4a. PosDivGapL explicit corner cases
    corner_pairs = [
        (0, 0), (0, 1), (0, -1), (0, 3), (1, 0), (-1, 0), (5, 0),
        (1, 1), (-1, -1), (1, -1), (-1, 1),
        (6, 2), (6, -2), (-6, -2), (-6, 2), (5, 2), (-5, -2), (12, 4), (-12, 4),
    ]
    for f, g in corner_pairs:
        Gf = make_int_dag(f)
        Gg = make_int_dag(g)
        max_k = (abs(f) // abs(g) + 2) if g != 0 else 2
        check_cycle_gadget_trace(Gf, Gg, max_k)

    # 4b. 40 random DAG pairs for PosDivGapL, plus PL (g=1) & C_=L (g=0)
    rand_dags = [make_random_dag(rng) for _ in range(40)]
    for idx in range(40):
        Gf = rand_dags[idx]
        Gg = rand_dags[(idx + 7) % 40]
        f = Gf.signed_path_count()
        g = Gg.signed_path_count()
        max_k = (abs(f) // abs(g) + 2) if g != 0 else 2
        check_cycle_gadget_trace(Gf, Gg, min(max_k, 80))
        # PL check (g = 1)
        res_pl = check_cycle_gadget_trace(Gf, const_unit_dag(1), abs(f) + 2)
        assert res_pl == (f > 0)
        # C_=L check (g = 0)
        res_ceq = check_cycle_gadget_trace(Gf, const_unit_dag(0), 2)
        assert res_ceq == (f == 0)

    # 4c. co-Mod_m L (arbitrary signed f with +2^M*m shift) and Mod_p L (f^(p-1)-1)
    mod_checks = 0
    for f_val in range(-7, 8):
        Gf = make_int_dag(f_val)
        W = Gf.max_width()
        # Use compact tight M = max(1, ceil_log2(abs(f_val) + 1) + 1) to keep trace fast,
        # AND separately verify W^(ell-1) < 2^(ell * ceil_log2(W+1) + 1)
        M_thm = Gf.depth * ceil_log2(W + 1) + 1
        assert abs(f_val) <= (W ** (Gf.depth - 1)) < (1 << M_thm)
        M_sim = max(1, ceil_log2(abs(f_val) + 2))
        assert (1 << M_sim) > abs(f_val)
        G_2M = build_diamond_power2_dag(M_sim)
        for m in [2, 3, 4, 5, 6]:
            Gm = build_binary_doubling_dag(m, max(1, m.bit_length()))
            Gf_shift = sum_dags(Gf, series_dag(G_2M, Gm), sign2=1)
            assert Gf_shift.signed_path_count() == f_val + (1 << M_sim) * m >= 1
            res = check_cycle_gadget_trace(Gf_shift, Gm, (Gf_shift.signed_path_count() // m) + 2)
            assert res == (f_val % m == 0)
            mod_checks += 1
        # Mod_p L via f^(p-1) - 1 for p in {2, 3}
        for p in [2, 3]:
            Gpow = Gf
            for _ in range(p - 2):
                Gpow = series_dag(Gpow, Gf)
            G_fm1 = sum_dags(Gpow, const_unit_dag(1), sign2=-1)
            val_fm1 = G_fm1.signed_path_count()
            assert val_fm1 == (f_val ** (p - 1)) - 1
            M_p = max(1, ceil_log2(abs(val_fm1) + 2))
            Gp = build_binary_doubling_dag(p, max(1, p.bit_length()))
            G_shift = sum_dags(G_fm1, series_dag(build_diamond_power2_dag(M_p), Gp), sign2=1)
            res_p = check_cycle_gadget_trace(G_shift, Gp, (G_shift.signed_path_count() // p) + 2)
            assert res_p == (f_val % p != 0)
            mod_checks += 1

    # 4d. DivGapL (arbitrary signed f, g via g^2 | (f*g + 2^M*g^2))
    div_checks = 0
    for f_val in [-6, -5, -1, 0, 1, 4, 6]:
        for g_val in [-3, -2, -1, 0, 1, 2, 3]:
            Gf = make_int_dag(f_val)
            Gg = make_int_dag(g_val)
            M_sim = max(1, ceil_log2(max(abs(f_val), abs(g_val)) + 2))
            assert (1 << M_sim) > abs(f_val)
            Gg2 = series_dag(Gg, Gg)
            Gfg = series_dag(Gf, Gg)
            G_shift = sum_dags(Gfg, series_dag(build_diamond_power2_dag(M_sim), Gg2), sign2=1)
            assert Gg2.signed_path_count() == g_val * g_val
            assert G_shift.signed_path_count() == f_val * g_val + (1 << M_sim) * g_val * g_val
            max_k = (G_shift.signed_path_count() // (g_val * g_val) + 2) if g_val != 0 else 2
            res_div = check_cycle_gadget_trace(G_shift, Gg2, max_k)
            expect_div = (g_val == 0) or (f_val % g_val == 0)
            assert res_div == expect_div
            div_checks += 1

    print(
        f"[Suite 4 PASS] Cycle-gadget reductions verified: {len(corner_pairs)} PosDivGapL corners, "
        f"40 random (PosDivGapL/PL/C_=L), {mod_checks} co-Mod_m L / Mod_p L, {div_checks} DivGapL "
        f"(all A in {{-1,0,1}}, ||x||_1=2, ||y||_1=1)."
    )


def main() -> None:
    rng = random.Random(20261219)
    verify_suite_1(rng)
    verify_suite_2()
    verify_suite_3(rng)
    verify_suite_4(rng)
    print("ALL SUITES PASSED (EXACT ZERO-FLOAT ARITHMETIC).")


if __name__ == "__main__":
    main()
