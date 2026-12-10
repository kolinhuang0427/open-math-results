#!/usr/bin/env python3
"""Exact pure-stdlib verifier for targets/scheder-0708.2336-explicit-linear-kcnf.

Verifies Theorems 1-2 and Lemmas 4.1-4.8 of PROOF.md using strictly exact
integer / Fraction / GF(2^m) arithmetic (zero float, zero complex, zero
ast.Div, zero negative ast.Pow, zero randomness).

Run with:
    .venv/bin/python -B -W error -u targets/scheder-0708.2336-explicit-linear-kcnf/verify.py
"""

from __future__ import annotations

import ast
from collections import deque
from fractions import Fraction
from pathlib import Path
import sys


# ---------------------------------------------------------------------------
# Exact GF(2)[X] and GF(2^m) polynomial arithmetic (bitmask representation)
# ---------------------------------------------------------------------------

def poly_mul(a: int, b: int) -> int:
    res = 0
    while b:
        if b & 1:
            res ^= a
        a <<= 1
        b >>= 1
    return res


def poly_mod(a: int, mod: int, deg: int) -> int:
    while a.bit_length() - 1 >= deg:
        shift = (a.bit_length() - 1) - deg
        a ^= mod << shift
    return a


def poly_gcd(a: int, b: int) -> int:
    while b:
        da = a.bit_length() - 1
        db = b.bit_length() - 1
        if da < db:
            a, b = b, a
            continue
        a ^= b << (da - db)
    return a


def gf_mul(a: int, b: int, mod: int, deg: int) -> int:
    return poly_mod(poly_mul(a, b), mod, deg)


def gf_sq(a: int, mod: int, deg: int) -> int:
    # In GF(2)[X], squaring inserts a zero bit between consecutive bits.
    return gf_mul(a, a, mod, deg)


def gf_pow(a: int, exp: int, mod: int, deg: int) -> int:
    assert exp >= 0
    res = 1
    base = a
    e = exp
    while e > 0:
        if e & 1:
            res = gf_mul(res, base, mod, deg)
        base = gf_mul(base, base, mod, deg)
        e >>= 1
    return res


def gf_inv(a: int, mod: int, deg: int) -> int:
    assert a != 0
    # Extended Euclidean algorithm in GF(2)[X] (avoids (1<<deg)-2 for large deg)
    r0, r1 = mod, a
    t0, t1 = 0, 1
    while r1 != 0:
        dr0 = r0.bit_length() - 1
        dr1 = r1.bit_length() - 1
        if dr0 < dr1:
            r0, r1 = r1, r0
            t0, t1 = t1, t0
            continue
        shift = dr0 - dr1
        r0 ^= r1 << shift
        t0 ^= t1 << shift
    assert r0 == 1
    inv = poly_mod(t0, mod, deg)
    assert gf_mul(a, inv, mod, deg) == 1
    return inv


def gf_trace(a: int, mod: int, deg: int) -> int:
    acc = 0
    cur = a
    for _ in range(deg):
        acc ^= cur
        cur = gf_mul(cur, cur, mod, deg)
    assert acc in (0, 1)
    return acc


def serret_trinomial(t: int) -> tuple[int, int]:
    """Return (m, mod_mask) for P_t(X) = X^{2*3^t} + X^{3^t} + 1."""
    assert t >= 0
    half = 3 ** t
    m = 2 * half
    mod = (1 << m) | (1 << half) | 1
    return m, mod


def is_irreducible_gf2(mod: int, deg: int) -> bool:
    """Exact Rabin irreducibility test over GF(2)."""
    x = 2
    cur = x
    for _ in range(deg):
        cur = gf_sq(cur, mod, deg)
    if cur != x:
        return False
    rem = deg
    primes: list[int] = []
    p = 2
    while p * p <= rem:
        if rem % p == 0:
            primes.append(p)
            while rem % p == 0:
                rem //= p
        p += 1
    if rem > 1:
        primes.append(rem)
    for pr in primes:
        sub_deg = deg // pr
        cur = x
        for _ in range(sub_deg):
            cur = gf_sq(cur, mod, deg)
        if poly_gcd(cur ^ x, mod) != 1:
            return False
    return True


def gf2_vector_rank(vecs: list[int]) -> int:
    """Exact GF(2)-rank of a list of bitmask vectors via Gaussian elimination."""
    basis: dict[int, int] = {}
    for v in vecs:
        x = v
        while x:
            lead = x.bit_length() - 1
            if lead in basis:
                x ^= basis[lead]
            else:
                basis[lead] = x
                break
    return len(basis)


def gf_det(mat: list[list[int]], mod: int, deg: int) -> int:
    """Exact determinant over GF(2^deg) via Gaussian elimination."""
    n = len(mat)
    a = [row[:] for row in mat]
    det = 1
    for col in range(n):
        piv = -1
        for row in range(col, n):
            if a[row][col] != 0:
                piv = row
                break
        if piv == -1:
            return 0
        if piv != col:
            a[col], a[piv] = a[piv], a[col]
        p = a[col][col]
        det = gf_mul(det, p, mod, deg)
        inv_p = gf_inv(p, mod, deg)
        for row in range(col + 1, n):
            if a[row][col] != 0:
                fac = gf_mul(a[row][col], inv_p, mod, deg)
                for c in range(col, n):
                    a[row][c] ^= gf_mul(fac, a[col][c], mod, deg)
    return det


def choose_params_thm1(k: int) -> tuple[int, int, int, int]:
    """Return exact (t0, r, t, m) for Theorem 1 (eq. (1))."""
    assert k >= 2
    t0 = 0
    while (1 << (2 * (3 ** t0))) < 2 * k:
        t0 += 1
    r = 2 * (3 ** t0)
    # Exact threshold B_k = (2^(2k-1) - 2^k) * (2^k - 1)^(2^(k-1))
    # For k <= 14 we compute B_k exactly; for larger k we use M(k) check below.
    t = t0
    if k <= 14:
        bk = ((1 << (2 * k - 1)) - (1 << k)) * (((1 << k) - 1) ** (1 << (k - 1)))
        while True:
            m = 2 * (3 ** t)
            if m >= k * r and (1 << m) > bk:
                return t0, r, t, m
            t += 1
    else:
        # Exact bit-length of B_k is strictly less than M(k) = k*2^(k-1) + 2k - 1.
        # In fact, (2^k - 1)^(2^(k-1)) = 2^(k*2^(k-1)) * (1 - 2^(-k))^(2^(k-1))
        # and (1 - 2^(-k))^(2^(k-1)) >= 1 - 2^(k-1)*2^(-k) = 1/2 (Bernoulli),
        # while 2^(2k-1) - 2^k >= 2^(2k-2), so B_k >= 2^(k*2^(k-1) + 2k - 3).
        # Let's check whether any 2*3^t lands in the 2-bit window [M(k)-3, M(k)-1]:
        # for k >= 15, M(k) > 245788, and 2*3^t has gaps >= 2*3^10 = 118098.
        mk = k * (1 << (k - 1)) + 2 * k - 1
        while True:
            m = 2 * (3 ** t)
            if m >= k * r and m >= mk:
                # Confirm m/3 is strictly below the exact lower bound on log2(B_k)
                if t > t0:
                    prev_m = 2 * (3 ** (t - 1))
                    assert prev_m <= mk - 3, "Narrow threshold window; use exact B_k"
                return t0, r, t, m
            t += 1


def build_tower_constants(k: int, t0: int, t: int) -> tuple[int, int, int, int, list[int], list[int], list[int]]:
    """Build (r, m, mod, eta, gammas, alphas, cs) in GF(2^m) = GF(2)[theta]/(P_t)."""
    r = 2 * (3 ** t0)
    m, mod = serret_trinomial(t)
    assert r <= m and m % r == 0
    theta = 2
    eta = gf_pow(theta, 3 ** (t - t0), mod, m)
    # Check P_{t0}(eta) == 0
    p_t0_eta = gf_pow(eta, 2 * (3 ** t0), mod, m) ^ gf_pow(eta, 3 ** t0, mod, m) ^ 1
    assert p_t0_eta == 0
    eta_pows = [1]
    for _ in range(1, r):
        eta_pows.append(gf_mul(eta_pows[-1], eta, mod, m))
    zetas: list[int] = []
    for j in range(2 * k):
        val = 0
        for b in range(r):
            if (j >> b) & 1:
                val ^= eta_pows[b]
        zetas.append(val)
    assert len(set(zetas)) == 2 * k
    gammas = zetas[:k]
    alphas = zetas[k:2 * k]
    cs = [gf_pow(theta, i, mod, m) for i in range(k)]
    return r, m, mod, eta, gammas, alphas, cs


# ---------------------------------------------------------------------------
# Suite 1: Serret Irreducible Tower & K-Linear Independence (Lemma 4.1)
# ---------------------------------------------------------------------------

def suite_1_serret_tower() -> None:
    print("[Suite 1] Verifying Lemma 4.1 (Serret cyclotomic tower & K-linear independence)...")

    # 1a. Induction invariant 2^(2*3^t) = 1 + 3^(t+1)*u_t with 3 \nmid u_t,
    #     and exact multiplicative order ord_{3^(t+1)}(2) = 2*3^t for t = 0..8.
    for t in range(9):
        modulus = 3 ** (t + 1)
        exp_full = 2 * (3 ** t)
        val = pow(2, exp_full, 3 * modulus)
        assert (val - 1) % modulus == 0
        u_mod_3 = ((val - 1) // modulus) % 3
        assert u_mod_3 != 0
        assert pow(2, exp_full, modulus) == 1
        # Check maximal proper divisors of 2*3^t: namely 3^t and (if t >= 1) 2*3^(t-1)
        assert pow(2, 3 ** t, modulus) != 1
        if t >= 1:
            assert pow(2, 2 * (3 ** (t - 1)), modulus) != 1

    # 1b. Exact Rabin irreducibility of P_t(X) over GF(2) for t = 0, 1, 2, 3
    for t in range(4):
        m, mod = serret_trinomial(t)
        assert is_irreducible_gf2(mod, m), f"P_{t} failed Rabin irreducibility"

    # 1c. Verify subfield K, pairwise distinctness, and exact GF(2)-rank = k*r
    #     (proving K-linear independence of {1, theta, ..., theta^{k-1}}) for k = 2, 3, 4, 5.
    for k in (2, 3, 4, 5):
        t0, r, t, m = choose_params_thm1(k)
        r_chk, m_chk, mod, eta, gammas, alphas, cs = build_tower_constants(k, t0, t)
        assert r_chk == r and m_chk == m
        # All alpha_i + gamma_j are nonzero
        for i in range(k):
            for j in range(k):
                assert (alphas[i] ^ gammas[j]) != 0
        # Exact K-linear independence of {c_0, ..., c_{k-1}}:
        # The k*r vectors {eta^b * theta^i : 0 <= b < r, 0 <= i < k} in GF(2)^m
        # are GF(2)-linearly independent iff {theta^i} are K-linearly independent.
        eta_pows = [1]
        for _ in range(1, r):
            eta_pows.append(gf_mul(eta_pows[-1], eta, mod, m))
        basis_vecs: list[int] = []
        for i in range(k):
            for b in range(r):
                basis_vecs.append(gf_mul(eta_pows[b], cs[i], mod, m))
        rank = gf2_vector_rank(basis_vecs)
        assert rank == k * r, f"k={k}: rank={rank} != {k * r}"

    print("  PASS: Suite 1 verified (ord_{3^(t+1)}(2) for t=0..8, P_t irred t=0..3, K-lin-indep k=2..5).")


# ---------------------------------------------------------------------------
# Suite 2: Full End-to-End F_2 Construction, Linearity, UNSAT Witness, Fourier
# ---------------------------------------------------------------------------

def bfs_path(adj: list[list[int]], src: int, dst: int) -> list[int]:
    """Deterministic BFS returning shortest directed path from src to dst."""
    n = len(adj)
    parent = [-1] * n
    parent[src] = src
    q: deque[int] = deque([src])
    while q:
        u = q.popleft()
        if u == dst:
            break
        for w in adj[u]:
            if parent[w] == -1:
                parent[w] = u
                q.append(w)
    assert parent[dst] != -1, f"No path from {src} to {dst}"
    path: list[int] = []
    cur = dst
    while cur != src:
        path.append(cur)
        cur = parent[cur]
    path.append(src)
    path.reverse()
    return path


def suite_2_end_to_end_f2_and_linearity() -> None:
    print("[Suite 2] Verifying Lemmas 4.2-4.4 & Theorems 1-2 (full F_2 UNSAT + Fourier + linearity)...")

    k = 2
    t0, r, t, m = choose_params_thm1(k)
    assert (t0, r, t, m) == (0, 2, 1, 6)
    _, _, mod, _, gammas, alphas, cs = build_tower_constants(k, t0, t)
    q = 1 << m  # 64
    n_vars = k * q  # 128

    # Precompute sigma_i(z) = Tr(c_i * z^(2^k - 1))
    exp_val = (1 << k) - 1  # 3
    sig_tab = [
        [gf_trace(gf_mul(cs[i], gf_pow(z, exp_val, mod, m), mod, m), mod, m) for z in range(q)]
        for i in range(k)
    ]

    # Build ALL 4096 clauses of F_2 and verify exact width + strict linearity
    clauses: list[tuple[tuple[int, int], tuple[int, int]]] = []
    clause_set: set[tuple[tuple[int, int], tuple[int, int]]] = set()
    var_pair_seen: set[tuple[int, int]] = set()
    # Implication graph: node 2*v + 0 = literal v (True), node 2*v + 1 = literal ~v (False).
    # Clause falsified by (v0=s0, v1=s1) is (l0 v l1) where l_j = (v_j, s_j) -> node 2*v_j + s_j.
    # Equivalently: ~l0 -> l1 and ~l1 -> l0.
    adj: list[list[int]] = [[] for _ in range(2 * n_vars)]
    edge_to_clause: dict[tuple[int, int], tuple[tuple[int, int], tuple[int, int]]] = {}

    for a in range(q):
        for b in range(q):
            u0 = b ^ gf_mul(gammas[0], a, mod, m)
            u1 = b ^ gf_mul(gammas[1], a, mod, m)
            s0 = sig_tab[0][gf_mul(alphas[0], a, mod, m) ^ b]
            s1 = sig_tab[1][gf_mul(alphas[1], a, mod, m) ^ b]
            v0 = 0 * q + u0
            v1 = 1 * q + u1
            assert v0 != v1
            pair = (v0, v1) if v0 < v1 else (v1, v0)
            assert pair not in var_pair_seen, "Strict linearity violated in F_2!"
            var_pair_seen.add(pair)
            cl = ((v0, s0), (v1, s1))
            assert cl not in clause_set
            clause_set.add(cl)
            clauses.append(cl)
            lit0 = 2 * v0 + s0
            lit1 = 2 * v1 + s1
            adj[lit0 ^ 1].append(lit1)
            adj[lit1 ^ 1].append(lit0)
            edge_to_clause[(lit0 ^ 1, lit1)] = cl
            edge_to_clause[(lit1 ^ 1, lit0)] = cl

    assert len(clauses) == q * q == 4096

    # Tarjan SCC (iterative) to prove UNSAT of F_2
    idx_counter = 0
    indices = [-1] * (2 * n_vars)
    lowlink = [0] * (2 * n_vars)
    on_stack = [False] * (2 * n_vars)
    tarjan_stack: list[int] = []
    comp = [-1] * (2 * n_vars)
    comp_id = 0

    for start in range(2 * n_vars):
        if indices[start] != -1:
            continue
        call_stack: list[tuple[int, int]] = [(start, 0)]
        while call_stack:
            u, ni = call_stack[-1]
            if ni == 0:
                indices[u] = lowlink[u] = idx_counter
                idx_counter += 1
                tarjan_stack.append(u)
                on_stack[u] = True
            if ni < len(adj[u]):
                call_stack[-1] = (u, ni + 1)
                w = adj[u][ni]
                if indices[w] == -1:
                    call_stack.append((w, 0))
                elif on_stack[w] and indices[w] < lowlink[u]:
                    lowlink[u] = indices[w]
            else:
                call_stack.pop()
                if call_stack:
                    parent = call_stack[-1][0]
                    if lowlink[u] < lowlink[parent]:
                        lowlink[parent] = lowlink[u]
                if lowlink[u] == indices[u]:
                    while True:
                        w = tarjan_stack.pop()
                        on_stack[w] = False
                        comp[w] = comp_id
                        if w == u:
                            break
                    comp_id += 1

    unsat_vars = [v for v in range(n_vars) if comp[2 * v] == comp[2 * v + 1]]
    assert len(unsat_vars) > 0, "F_2 was satisfiable?!"

    # Extract and independently verify an explicit UNSAT implication cycle v -> ~v -> v
    v_wit = unsat_vars[0]
    path_fwd = bfs_path(adj, 2 * v_wit, 2 * v_wit + 1)
    path_bwd = bfs_path(adj, 2 * v_wit + 1, 2 * v_wit)
    for path in (path_fwd, path_bwd):
        for step in range(len(path) - 1):
            src_lit, dst_lit = path[step], path[step + 1]
            cl = edge_to_clause[(src_lit, dst_lit)]
            assert cl in clause_set
            # Verify clause cl literally implies src_lit -> dst_lit:
            # cl is (l_a v l_b), so one of {l_a, l_b} is ~src_lit and the other is dst_lit.
            cl_lits = {2 * cl[0][0] + cl[0][1], 2 * cl[1][0] + cl[1][1]}
            assert cl_lits == {src_lit ^ 1, dst_lit}

    # Verify exact Fourier identity (Lemma 4.3), Cauchy-Schwarz/Weyl (Lemma 4.4),
    # and partial-satisfaction lower bound unsat(rho) >= 256 across 32 diverse assignments.
    def make_assignments() -> list[tuple[list[int], list[int]]]:
        out: list[tuple[list[int], list[int]]] = []
        # 0: all 0; 1: all 1; 2: part0=0, part1=1; 3: part0=1, part1=0
        out.append(([0] * q, [0] * q))
        out.append(([1] * q, [1] * q))
        out.append(([0] * q, [1] * q))
        out.append(([1] * q, [0] * q))
        # 4..31: structured parity, bit-projections, quadratic, trace, thresholds
        for seed in range(28):
            f0 = [((u * (seed + 1) ^ (u >> 2) ^ (seed * 13)) & 1) for u in range(q)]
            f1 = [((gf_trace(gf_mul(u, (seed % (q - 1)) + 1, mod, m), mod, m)) ^ ((u + seed) & 1)) for u in range(q)]
            out.append((f0, f1))
        return out

    # Precompute Psi_S tables for S in {[0], [1], [0,1]}
    psi_0 = [[1 if sig_tab[0][gf_mul(alphas[0], a, mod, m) ^ b] == 0 else -1 for b in range(q)] for a in range(q)]
    psi_1 = [[1 if sig_tab[1][gf_mul(alphas[1], a, mod, m) ^ b] == 0 else -1 for b in range(q)] for a in range(q)]
    psi_01 = [[psi_0[a][b] * psi_1[a][b] for b in range(q)] for a in range(q)]

    # Precompute exact Lemma 4.4 eq. (3) RHS for each nonempty S in {0, 1}:
    # rhs_44[S] = E_{z1, x in F_q} |E_{a in F_q} (-1)^{G_{S, z1, x}(a)}|
    rhs_44: dict[tuple[int, ...], Fraction] = {}
    for S_tuple in ((0,), (1,), (0, 1)):
        s_len = len(S_tuple)
        i_last = S_tuple[-1]
        total_abs = 0
        for z1 in range(q):
            for x in range(q):
                esum = 0
                for a in range(q):
                    g_bit = 0
                    for i in S_tuple:
                        lam_i = alphas[i] ^ gammas[i_last]
                        mu1 = (alphas[i] ^ gammas[S_tuple[0]]) if s_len >= 2 else lam_i
                        y1 = gf_mul(mu1, z1, mod, m)
                        base = gf_mul(lam_i, a, mod, m) ^ x
                        g_bit ^= sig_tab[i][base] ^ sig_tab[i][base ^ y1]
                    esum += 1 if g_bit == 0 else -1
                total_abs += abs(esum)
        rhs_val = Fraction(total_abs, q * q * q)
        assert rhs_val <= Fraction(4, q)
        rhs_44[S_tuple] = rhs_val

    min_unsat = q * q + 1
    for f0, f1 in make_assignments():
        # Direct clause evaluation
        unsat_cnt = 0
        for (v0, s0), (v1, s1) in clauses:
            if f0[v0] == s0 and f1[v1 - q] == s1:
                unsat_cnt += 1
        if unsat_cnt < min_unsat:
            min_unsat = unsat_cnt

        # Exact Fourier expansion (Lemma 4.3)
        F0 = [1 if bit == 0 else -1 for bit in f0]
        F1 = [1 if bit == 0 else -1 for bit in f1]
        sum_0 = 0
        sum_1 = 0
        sum_01 = 0
        for a in range(q):
            ga0 = gf_mul(gammas[0], a, mod, m)
            ga1 = gf_mul(gammas[1], a, mod, m)
            for b in range(q):
                v0_val = F0[b ^ ga0]
                v1_val = F1[b ^ ga1]
                sum_0 += v0_val * psi_0[a][b]
                sum_1 += v1_val * psi_1[a][b]
                sum_01 += v0_val * v1_val * psi_01[a][b]
        A_0 = Fraction(sum_0, q * q)
        A_1 = Fraction(sum_1, q * q)
        A_01 = Fraction(sum_01, q * q)
        fourier_frac = Fraction(1, 4) * (1 + A_0 + A_1 + A_01)
        assert fourier_frac == Fraction(unsat_cnt, q * q)
        # Verify Lemma 4.4 eq. (3) and Lemma 4.7 eq. (7): |A_S|^2 <= rhs_44[S] <= 4 / q
        for S_tuple, A_S in (((0,), A_0), ((1,), A_1), ((0, 1), A_01)):
            assert A_S * A_S <= rhs_44[S_tuple] <= Fraction(4, q)
        # Verify Theorem 2 bound (delta = 3/4 -> unsat >= (1 - 3/4) * 1024 = 256)
        assert unsat_cnt >= 256

    # Verify strict linearity of k-partite transversal design on F_{2^6} for k = 3, 4, 5
    m6, mod6 = serret_trinomial(1)
    q6 = 1 << m6
    for k_lin in (3, 4, 5):
        gammas_lin = list(range(k_lin))
        pairs_lin: set[tuple[tuple[int, int], tuple[int, int]]] = set()
        for a in range(q6):
            for b in range(q6):
                verts = [(i, b ^ gf_mul(gammas_lin[i], a, mod6, m6)) for i in range(k_lin)]
                assert len(set(verts)) == k_lin
                for i in range(k_lin):
                    for j in range(i + 1, k_lin):
                        pair = (verts[i], verts[j])
                        assert pair not in pairs_lin
                        pairs_lin.add(pair)
        assert len(pairs_lin) == q6 * q6 * (k_lin * (k_lin - 1) // 2)

    print(
        f"  PASS: Suite 2 verified (F_2: 4096 clauses, strictly linear, UNSAT witness cycle len "
        f"{len(path_fwd) - 1}+{len(path_bwd) - 1}, min_unsat across 32 assignments = {min_unsat} >= 256; "
        f"transversal design linear for k=3,4,5)."
    )


# ---------------------------------------------------------------------------
# Suite 3: Characteristic-2 Moore Finite-Difference Identity (Lemma 4.5)
# ---------------------------------------------------------------------------

def suite_3_moore_identity() -> None:
    print("[Suite 3] Verifying Lemma 4.5 (characteristic-2 Moore finite-difference identity)...")

    def check_moore_for_k(k_val: int, t_field: int, num_trials: int) -> None:
        m, mod = serret_trinomial(t_field)
        exp_val = (1 << k_val) - 1
        for trial in range(num_trials):
            # Deterministic non-trivial field elements in GF(2^m)
            z = ((trial + 1) * 19 + 5) & ((1 << m) - 1)
            ys = [(((trial + 1) * (j + 3) * 29 + 7 * j + 1) & ((1 << m) - 1)) for j in range(k_val - 1)]

            def iter_diff(z0: int) -> int:
                acc = 0
                for mask in range(1 << (k_val - 1)):
                    arg = z0
                    for j in range(k_val - 1):
                        if (mask >> j) & 1:
                            arg ^= ys[j]
                    acc ^= gf_pow(arg, exp_val, mod, m)
                return acc

            # LHS - K_0(Y) = iter_diff(z) ^ iter_diff(0)
            lhs = iter_diff(z) ^ iter_diff(0)

            # RHS = sum_{nu=0}^{k-1} z^(2^nu) * c_nu(Y)
            rhs = 0
            c0_val = 0
            for nu in range(k_val):
                exps = [e for e in range(k_val) if e != nu]
                mat = [[gf_pow(ys[j], 1 << e, mod, m) for j in range(k_val - 1)] for e in exps]
                c_nu = gf_det(mat, mod, m)
                if nu == 0:
                    c0_val = c_nu
                rhs ^= gf_mul(gf_pow(z, 1 << nu, mod, m), c_nu, mod, m)
            assert lhs == rhs, f"Moore mismatch for k={k_val}, trial={trial}"

            # Check c_0(Y) == M_0(Y)^2
            mat0 = [[gf_pow(ys[j], 1 << e, mod, m) for j in range(k_val - 1)] for e in range(k_val - 1)]
            m0 = gf_det(mat0, mod, m)
            assert c0_val == gf_sq(m0, mod, m)

    check_moore_for_k(2, 1, 8)   # m = 6
    check_moore_for_k(3, 2, 6)   # m = 18
    check_moore_for_k(4, 2, 5)   # m = 18
    check_moore_for_k(4, 3, 3)   # m = 54
    check_moore_for_k(5, 3, 2)   # m = 54

    # Check exact homogeneous degree formula d_nu and strict dominance d_0 > d_nu for k = 2..30
    for k_val in range(2, 31):
        d0 = (1 << (2 * k_val - 1)) - (1 << k_val)
        for nu in range(1, k_val):
            d_nu = (1 << (k_val - 1 - nu)) * ((1 << k_val) - 1 - (1 << nu))
            gap = d0 - d_nu
            assert gap >= (1 << (k_val - 2)) * ((1 << k_val) - 1) > 0

    print("  PASS: Suite 3 verified (Moore identity & c_0=M_0^2 for k=2..5; degree gap d_0>d_nu for k=2..30).")


# ---------------------------------------------------------------------------
# Suite 4: Trace-Adjoint, Non-Vanishing C_S != 0, & Exhaustive Zero Counts
# ---------------------------------------------------------------------------

def suite_4_trace_adjoint_and_zeros() -> None:
    print("[Suite 4] Verifying Lemmas 4.6-4.7 (trace-adjoint, C_S != 0, exhaustive zero counts)...")

    # 4a. Exhaustive check for k = 2 on actual F_2 field GF(2^6) (q = 64)
    k = 2
    t0, r, t, m = choose_params_thm1(k)
    _, _, mod, _, gammas, alphas, cs = build_tower_constants(k, t0, t)
    q = 1 << m
    d2 = (1 << (2 * k - 1)) - (1 << k)  # 4
    exp2 = (1 << k) - 1  # 3
    for mask in range(1, 1 << k):
        S = [i for i in range(k) if (mask >> i) & 1]
        s = len(S)
        i_last = S[-1]
        zeros = 0
        for z1 in range(q):
            phi = 0
            psi_star = 0
            for i in S:
                lam_i = alphas[i] ^ gammas[i_last]
                mu1 = (alphas[i] ^ gammas[S[0]]) if s >= 2 else lam_i
                y1 = gf_mul(mu1, z1, mod, m)
                c_list = [gf_sq(y1, mod, m), y1]
                for nu in range(k):
                    term = gf_mul(cs[i], c_list[nu], mod, m)
                    phi ^= gf_mul(lam_i, gf_pow(term, 1 << (m - nu), mod, m), mod, m)
                    psi_star ^= gf_mul(gf_pow(lam_i, 1 << (k - 1), mod, m), gf_pow(term, 1 << (k - 1 - nu), mod, m), mod, m)
            assert gf_pow(phi, 1 << (k - 1), mod, m) == psi_star
            if phi == 0:
                zeros += 1
            # Check exact exponential sum over ALL a in GF(2^6) for two values of x
            for x in (0, 17):
                esum = 0
                for a in range(q):
                    g_bit = 0
                    for i in S:
                        lam_i = alphas[i] ^ gammas[i_last]
                        mu1 = (alphas[i] ^ gammas[S[0]]) if s >= 2 else lam_i
                        y1 = gf_mul(mu1, z1, mod, m)
                        base = gf_mul(lam_i, a, mod, m) ^ x
                        diff = gf_pow(base, exp2, mod, m) ^ gf_pow(base ^ y1, exp2, mod, m)
                        g_bit ^= gf_trace(gf_mul(cs[i], diff, mod, m), mod, m)
                    esum += 1 if g_bit == 0 else -1
                if phi != 0:
                    assert esum == 0
                else:
                    assert abs(esum) == q
        assert zeros <= d2

    # 4b. Exhaustive check for k = 3 on GF(2^9) (q = 512, subfield GF(2^3), 7 * 512^2 = 1,835,008 evals)
    m9 = 9
    mod9 = (1 << 9) | (1 << 4) | 1
    assert is_irreducible_gf2(mod9, m9)
    q9 = 1 << m9
    sub8 = [x for x in range(q9) if gf_pow(x, 8, mod9, m9) == x]
    assert len(sub8) == 8
    theta9 = 2
    c3 = [1, theta9, gf_sq(theta9, mod9, m9)]
    # Verify GF(2^3)-linear independence of c3 via GF(2)-rank = 9 using a GF(2)-basis of sub8
    sub8_basis: list[int] = []
    for u in sub8:
        if u != 0 and gf2_vector_rank(sub8_basis + [u]) > len(sub8_basis):
            sub8_basis.append(u)
    assert len(sub8_basis) == 3
    assert gf2_vector_rank([gf_mul(u, c_el, mod9, m9) for c_el in c3 for u in sub8_basis]) == 9

    gammas3 = sub8[:3]
    alphas3 = sub8[3:6]

    # Build exact discrete-log multiplication tables for GF(2^9) (511 = 7 * 73)
    gen = 2
    while gf_pow(gen, 73, mod9, m9) == 1 or gf_pow(gen, 7, mod9, m9) == 1:
        gen += 1
    exp_tab = [0] * (2 * 511)
    log_tab = [0] * q9
    cur = 1
    for idx in range(511):
        exp_tab[idx] = cur
        exp_tab[idx + 511] = cur
        log_tab[cur] = idx
        cur = gf_mul(cur, gen, mod9, m9)

    def mul9(a: int, b: int) -> int:
        if a == 0 or b == 0:
            return 0
        return exp_tab[log_tab[a] + log_tab[b]]

    def pow9(a: int, e: int) -> int:
        if a == 0:
            return 0 if e > 0 else 1
        return exp_tab[(log_tab[a] * e) % 511]

    p1 = list(range(q9))
    p2 = [pow9(z, 2) for z in range(q9)]
    p8 = [pow9(z, 8) for z in range(q9)]
    p16 = [pow9(z, 16) for z in range(q9)]
    d3 = (1 << 5) - (1 << 3)  # 24

    for mask in range(1, 8):
        S = [i for i in range(3) if (mask >> i) & 1]
        s = len(S)
        i_last = S[-1]
        lams = [alphas3[i] ^ gammas3[i_last] for i in S]
        mu1s = [alphas3[i] ^ gammas3[S[0]] if s >= 2 else lams[idx] for idx, i in enumerate(S)]
        mu2s = [alphas3[i] ^ gammas3[S[1]] if s >= 3 else lams[idx] for idx, i in enumerate(S)]
        cis = [c3[i] for i in S]

        C_S = 0
        for idx in range(s):
            beta_i = mul9(lams[idx], mul9(pow9(mu1s[idx], 2), pow9(mu2s[idx], 4)))
            assert beta_i in sub8 and beta_i != 0
            C_S ^= mul9(cis[idx], beta_i)
        assert C_S != 0

        coef_8_16 = coef_16_8 = coef_2_8 = coef_8_2 = coef_1_2 = coef_2_1 = 0
        for idx in range(s):
            lam4 = pow9(lams[idx], 4)
            lc4 = mul9(lam4, pow9(cis[idx], 4))
            lc2 = mul9(lam4, pow9(cis[idx], 2))
            lc1 = mul9(lam4, cis[idx])
            m1, m2 = mu1s[idx], mu2s[idx]
            coef_8_16 ^= mul9(lc4, mul9(pow9(m1, 8), pow9(m2, 16)))
            coef_16_8 ^= mul9(lc4, mul9(pow9(m1, 16), pow9(m2, 8)))
            coef_2_8 ^= mul9(lc2, mul9(pow9(m1, 2), pow9(m2, 8)))
            coef_8_2 ^= mul9(lc2, mul9(pow9(m1, 8), pow9(m2, 2)))
            coef_1_2 ^= mul9(lc1, mul9(m1, pow9(m2, 2)))
            coef_2_1 ^= mul9(lc1, mul9(pow9(m1, 2), m2))
        assert coef_8_16 == pow9(C_S, 4) and coef_8_16 != 0

        # Verify Phi_S^4 == Psi_S* AND exact exponential sum on 6 test points
        for z1, z2 in ((1, 2), (3, 5), (0, 7), (17, 17), (123, 456), (511, 255)):
            val_psi = (
                mul9(coef_8_16, mul9(p8[z1], p16[z2]))
                ^ mul9(coef_16_8, mul9(p16[z1], p8[z2]))
                ^ mul9(coef_2_8, mul9(p2[z1], p8[z2]))
                ^ mul9(coef_8_2, mul9(p8[z1], p2[z2]))
                ^ mul9(coef_1_2, mul9(p1[z1], p2[z2]))
                ^ mul9(coef_2_1, mul9(p2[z1], p1[z2]))
            )
            # Direct Phi_S evaluation
            phi_dir = 0
            for idx in range(s):
                y1 = mul9(mu1s[idx], z1)
                y2 = mul9(mu2s[idx], z2)
                c0_y = pow9(mul9(y1, pow9(y2, 2)) ^ mul9(y2, pow9(y1, 2)), 2)
                c1_y = mul9(y1, pow9(y2, 4)) ^ mul9(y2, pow9(y1, 4))
                c2_y = mul9(y1, pow9(y2, 2)) ^ mul9(y2, pow9(y1, 2))
                for nu, c_nu_y in enumerate((c0_y, c1_y, c2_y)):
                    term = mul9(cis[idx], c_nu_y)
                    phi_dir ^= mul9(lams[idx], pow9(term, 1 << (m9 - nu)))
            assert pow9(phi_dir, 4) == val_psi
            # Exact exponential sum over ALL a in GF(2^9)
            esum = 0
            for a in range(q9):
                g_bit = 0
                for idx in range(s):
                    base = mul9(lams[idx], a) ^ 42
                    y1 = mul9(mu1s[idx], z1)
                    y2 = mul9(mu2s[idx], z2)
                    diff = pow9(base, 7) ^ pow9(base ^ y1, 7) ^ pow9(base ^ y2, 7) ^ pow9(base ^ y1 ^ y2, 7)
                    g_bit ^= gf_trace(mul9(cis[idx], diff), mod9, m9)
                esum += 1 if g_bit == 0 else -1
            if val_psi != 0:
                assert esum == 0
            else:
                assert abs(esum) == q9

        # Exhaustive zero count over all 512 * 512 = 262,144 pairs (z1, z2)
        zeros = 0
        for z1 in range(q9):
            a16 = mul9(coef_8_16, p8[z1])
            a8 = mul9(coef_16_8, p16[z1]) ^ mul9(coef_2_8, p2[z1])
            a2 = mul9(coef_8_2, p8[z1]) ^ mul9(coef_1_2, p1[z1])
            a1 = mul9(coef_2_1, p2[z1])
            for z2 in range(q9):
                val = mul9(a16, p16[z2]) ^ mul9(a8, p8[z2]) ^ mul9(a2, p2[z2]) ^ mul9(a1, p1[z2])
                if val == 0:
                    zeros += 1
        assert zeros <= d3 * q9

    # 4c. Check C_S != 0 for ALL 2^k - 1 subsets in actual Serret tower fields F_k (k = 2, 3, 4, 5)
    #     and check Phi_S^(2^(k-1)) == Psi_S* on explicit points in F_3 (m=18) and F_4 (m=54).
    for k_val in (2, 3, 4, 5):
        t0, r, t, m = choose_params_thm1(k_val)
        _, _, mod, _, gammas_t, alphas_t, cs_t = build_tower_constants(k_val, t0, t)
        for mask in range(1, 1 << k_val):
            S = [i for i in range(k_val) if (mask >> i) & 1]
            s = len(S)
            i_last = S[-1]
            C_S = 0
            for i in S:
                lam_i = alphas_t[i] ^ gammas_t[i_last]
                prod = lam_i
                for j in range(1, k_val):
                    mu = (alphas_t[i] ^ gammas_t[S[j - 1]]) if j <= s - 1 else lam_i
                    prod = gf_mul(prod, gf_pow(mu, 1 << j, mod, m), mod, m)
                C_S ^= gf_mul(cs_t[i], prod, mod, m)
            assert C_S != 0, f"C_S vanished for k={k_val}, S={S}"

            # For k = 3 (m = 18) and k = 4 (m = 54) on full subset & singleton, verify Phi_S^(2^(k-1)) == Psi_S*
            if k_val in (3, 4) and (mask == (1 << k_val) - 1 or mask == 1):
                z_pt = [((j + 1) * 37 + 11) for j in range(k_val - 1)]
                phi_v = 0
                psi_v = 0
                for i in S:
                    lam_i = alphas_t[i] ^ gammas_t[i_last]
                    ys = [
                        gf_mul((alphas_t[i] ^ gammas_t[S[j]]) if j < s - 1 else lam_i, z_pt[j], mod, m)
                        for j in range(k_val - 1)
                    ]
                    for nu in range(k_val):
                        exps = [e for e in range(k_val) if e != nu]
                        mat = [[gf_pow(ys[j], 1 << e, mod, m) for j in range(k_val - 1)] for e in exps]
                        c_nu_y = gf_det(mat, mod, m)
                        term = gf_mul(cs_t[i], c_nu_y, mod, m)
                        # Compute term^(2^(m - nu)) by repeated squaring (m - nu <= 54)
                        sq_m_nu = term
                        for _ in range(m - nu):
                            sq_m_nu = gf_sq(sq_m_nu, mod, m)
                        phi_v ^= gf_mul(lam_i, sq_m_nu, mod, m)
                        sq_k_nu = term
                        for _ in range(k_val - 1 - nu):
                            sq_k_nu = gf_sq(sq_k_nu, mod, m)
                        psi_v ^= gf_mul(gf_pow(lam_i, 1 << (k_val - 1), mod, m), sq_k_nu, mod, m)
                assert gf_pow(phi_v, 1 << (k_val - 1), mod, m) == psi_v

    print(
        "  PASS: Suite 4 verified (k=2 on GF(2^6) exhaustive; k=3 on GF(2^9) all 1,835,008 evals; "
        "all 56 subsets C_S != 0 in Serret tower k=2..5; Phi_S^(2^(k-1))=Psi_S* in m=18,54)."
    )


# ---------------------------------------------------------------------------
# Suite 5: Exact Parameter Thresholds & Serret Factor-of-3 Bounds (Lemma 4.8)
# ---------------------------------------------------------------------------

def suite_5_parameter_bounds() -> None:
    print("[Suite 5] Verifying Lemma 4.8 & Theorems 1-2 (pure-integer Serret rounding bounds)...")

    # 5a. Verify induction bound 2^(floor(2^(k-1)/3)) >= 2k for k = 5..100
    for k in range(5, 101):
        s_k = (1 << (k - 1)) // 3
        # Check without computing huge 2^s_k for large k: since s_k >= k for k >= 5, 2^s_k >= 2^k >= 2k.
        if k <= 12:
            assert (1 << s_k) >= 2 * k
        else:
            assert s_k >= k and (2 * k).bit_length() <= s_k

    # 5b. Verify Theorem 1 parameter selection & strict size bounds for k = 2..60
    for k in range(2, 61):
        t0, r, t, m = choose_params_thm1(k)
        mk = k * (1 << (k - 1)) + 2 * k - 1
        assert (1 << r) >= 2 * k
        if t0 >= 1:
            assert (1 << (r // 3)) < 2 * k
        if k >= 4:
            assert k * r <= mk
        assert m >= k * r
        assert m < 2 * k * (1 << k)
        assert m < 3 * (k + 2) * (1 << (k - 1))
        assert 2 * m < 4 * k * (1 << k)
        assert 2 * m < 3 * (k + 2) * (1 << k)
        if k <= 14:
            bk = ((1 << (2 * k - 1)) - (1 << k)) * (((1 << k) - 1) ** (1 << (k - 1)))
            assert (1 << m) > bk
            # Verify minimality of t >= t0
            if t > t0:
                prev_m = 2 * (3 ** (t - 1))
                assert not (prev_m >= k * r and (1 << prev_m) > bk)

    # 5c. Verify exact Theorem 2 inequality (2) & bound m < 3*(k + L + 2)*2^(k-1)
    #     for k = 2..12 and rational delta = p1 / p2 in {1/2, 1/3, 1/4, 1/8, 1/10, 1/100, 1/1000}
    deltas = [
        (1, 2),
        (1, 3),
        (1, 4),
        (1, 8),
        (1, 10),
        (1, 100),
        (1, 1000),
        (3, 4),
    ]
    for k in range(2, 13):
        t0 = 0
        while (1 << (2 * (3 ** t0))) < 2 * k:
            t0 += 1
        r = 2 * (3 ** t0)
        pow_e = 1 << (k - 1)
        dk = (1 << (2 * k - 1)) - (1 << k)
        for p1, p2 in deltas:
            # L = ceil(log2(p2 / p1)), smallest integer L >= 1 with p1 * 2^L >= p2
            L = 1
            while p1 * (1 << L) < p2:
                L += 1
            assert p1 * (1 << L) >= p2 and p1 * (1 << (L - 1)) < p2
            mkl = (k + L) * pow_e + 2 * k - 1
            assert k * r <= mkl
            lhs_factor = p1 ** pow_e
            rhs_val = dk * ((p2 * ((1 << k) - 1)) ** pow_e)
            t = t0
            while True:
                m = 2 * (3 ** t)
                if m >= k * r and lhs_factor * (1 << m) >= rhs_val:
                    break
                t += 1
            assert m < 3 * (k + L + 2) * pow_e
            assert 2 * m < 3 * (k + L + 2) * (1 << k)

    # 5d. Compare with Scheder's explicit tower t(k): t(0)=1, t(k+1)=t(k)*2^t(k)
    t_sched = [1]
    for _ in range(4):
        prev = t_sched[-1]
        t_sched.append(prev * (1 << prev))
    assert t_sched[0] == 1 and t_sched[1] == 2 and t_sched[2] == 8 and t_sched[3] == 2048
    assert t_sched[4] == 2048 * (1 << 2048) == (1 << 2059)
    _, _, _, m4 = choose_params_thm1(4)
    assert m4 == 54 and (1 << (2 * m4)) == (1 << 108)
    assert (1 << 108) * (1 << 1951) == t_sched[4]

    print("  PASS: Suite 5 verified (k=2..60 Thm 1 bounds, k=2..12 x 8 deltas Thm 2 bounds, |F_4|=2^108 vs t(4)=2^2059).")


# ---------------------------------------------------------------------------
# Suite 6: AST Purity Audit (Self-Check)
# ---------------------------------------------------------------------------

def suite_6_ast_purity() -> None:
    print("[Suite 6] Running AST purity audit on verify.py...")
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)

    allowed_imports = {"__future__", "ast", "collections", "fractions", "pathlib", "sys"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root_mod = alias.name.split(".")[0]
                assert root_mod in allowed_imports, f"Disallowed import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert node.module is not None
            root_mod = node.module.split(".")[0]
            assert root_mod in allowed_imports, f"Disallowed import-from: {node.module}"
        elif isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            assert tname not in ("fl" + "oat", "comp" + "lex"), f"Float/complex literal: {node.value!r}"
        elif isinstance(node, ast.Name):
            assert node.id not in ("fl" + "oat", "comp" + "lex", "rand" + "om"), f"Disallowed identifier: {node.id}"
        elif isinstance(node, ast.Div):
            raise AssertionError("ast.Div (/) is forbidden in exact verifier!")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            # Reject syntactically negative exponents
            if isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub):
                raise AssertionError("Negative ast.Pow exponent is forbidden!")
            if isinstance(node.right, ast.Constant) and isinstance(node.right.value, int) and node.right.value < 0:
                raise AssertionError("Negative ast.Pow constant is forbidden!")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "pow" and len(node.args) >= 2:
                exp_arg = node.args[1]
                if isinstance(exp_arg, ast.UnaryOp) and isinstance(exp_arg.op, ast.USub):
                    raise AssertionError("Negative pow() exponent is forbidden!")

    print("  PASS: Suite 6 verified (pure stdlib, zero float/complex/ast.Div/negative ast.Pow/random).")


def main() -> int:
    suite_1_serret_tower()
    suite_2_end_to_end_f2_and_linearity()
    suite_3_moore_identity()
    suite_4_trace_adjoint_and_zeros()
    suite_5_parameter_bounds()
    suite_6_ast_purity()
    print("ALL 6 VERIFICATION SUITES PASSED: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
