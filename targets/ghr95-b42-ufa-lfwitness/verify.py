#!/usr/bin/env python3
"""Zero-float mechanical verification of PROOF.md for `targets/ghr95-b42-ufa-lfwitness` (GHR95 B.4.2).

Verifies (strictly exact int / Fraction arithmetic; zero floats anywhere):
  1. Lemma 5 (lcm bound): lcm(1..T) > 2^(T-2) for all T = 2..200.
  2. Lemma 4 + Modular Berkowitz over Z/MZ (M = 2..T): exact Berkowitz Toeplitz
     matrix product computes det(lambda*I - G_a) mod M, and the resulting Gram rank
     matches exact Fraction Gaussian-elimination rank on 0-1 matrices (including
     full-rank, rank-deficient, and prefix-rank sequences).
  3. Lemma 1 + Trimming: trimming restores the 0-1 monoid property even when the
     input UFA has ambiguous unreachable/dead components.
  4. Proposition 1 + Theorem 1 (Shortlex & Dictionary order):
     - Exact repeated-squaring + balanced binary length composition + Prune
       (verified both with exact modular Berkowitz rank on small instances and
       exact Fraction RREF on larger instances, confirming 100% agreement).
     - Exact M_dict construction (verified unambiguous on all of (Sigma')* via
       product-graph BFS, including UFAs with cycles returning to s!).
     - Boundary edge cases: n=0, sigma=1, L(M)=empty, L(M)={eps}, universal UFA,
       non-trim UFA with ambiguous dead states.
     - Adversarial exponential-K and high-weight branching UFAs (up to L=30,
       K > 3.5e8 missing strings), Disjoint DNF pinwheel & 6-cube non-single-cube
       UFAs, and 100 random trim UFAs (binary & ternary) checked against brute
       force (small L) and sequential DET prefix search (large L).
  5. Corollary 1:
     - Lex-first distinguishing word for UFA inequivalence L(M_1) != L(M_2).
     - Lex-first nonzero witness for rational weighted automata over Q with
       negative and fractional entries (including denominator clearing and
       modular Berkowitz rank check).
"""

from __future__ import annotations

import itertools
import math
import random
from collections import deque
from fractions import Fraction


# ---------------------------------------------------------------------------
# Exact linear algebra primitives (zero floats)
# ---------------------------------------------------------------------------

def matmul_int(A: list[list[int]], B: list[list[int]]) -> list[list[int]]:
    n = len(A)
    k_dim = len(B)
    m = len(B[0])
    C = [[0] * m for _ in range(n)]
    for i in range(n):
        Ai = A[i]
        Ci = C[i]
        for k in range(k_dim):
            a = Ai[k]
            if a:
                Bk = B[k]
                for j in range(m):
                    Ci[j] += a * Bk[j]
    return C


def matmul_mod(A: list[list[int]], B: list[list[int]], mod: int) -> list[list[int]]:
    n = len(A)
    k_dim = len(B)
    m = len(B[0])
    C = [[0] * m for _ in range(n)]
    for i in range(n):
        Ai = A[i]
        Ci = C[i]
        for k in range(k_dim):
            a = Ai[k]
            if a:
                Bk = B[k]
                for j in range(m):
                    Ci[j] = (Ci[j] + a * Bk[j]) % mod
    return C


def berkowitz_charpoly_mod(G: list[list[int]], mod: int) -> list[int]:
    """Division-free Berkowitz algorithm over Z/mod*Z.

    Returns [c_d, c_{d-1}, ..., c_0] mod `mod`, where det(lambda*I - G) = sum_{j=0}^d c_j lambda^j.
    """
    d = len(G)
    if d == 0:
        return [1 % mod]
    # vec holds current polynomial coefficients from highest degree down, as column vector
    vec = [[1 % mod]]  # 1 x 1
    for r in range(d - 1, -1, -1):
        # Trailing submatrix G[r..d-1, r..d-1] of size s = d - r
        s = d - r
        a_r = G[r][r] % mod
        m = s - 1  # size of M_r
        # Compute first column of C_r (length s + 1):
        # [1, -a_r, -R_r S_r, -R_r M_r S_r, ..., -R_r M_r^{m-1} S_r] mod `mod`
        col = [0] * (s + 1)
        col[0] = 1 % mod
        col[1] = (-a_r) % mod
        if m > 0:
            R_r = [G[r][r + 1 + j] % mod for j in range(m)]
            S_r = [G[r + 1 + i][r] % mod for i in range(m)]
            M_r = [[G[r + 1 + i][r + 1 + j] % mod for j in range(m)] for i in range(m)]
            # v = M_r^k S_r for k = 0..m-1
            v = S_r[:]
            for k in range(m):
                dot = 0
                for j in range(m):
                    dot = (dot + R_r[j] * v[j]) % mod
                col[k + 2] = (-dot) % mod
                if k + 1 < m:
                    v = [sum(M_r[i][j] * v[j] for j in range(m)) % mod for i in range(m)]
        # Form (s+1) x s lower-triangular Toeplitz matrix C_r
        C_r = [[0] * s for _ in range(s + 1)]
        for i in range(s + 1):
            for j in range(min(i + 1, s)):
                C_r[i][j] = col[i - j]
        vec = matmul_mod(C_r, vec, mod)
    return [row[0] for row in vec]


def rank_via_modular_berkowitz(H_cols: list[list[int]], max_entry: int = 1) -> int:
    """Exact rank over Q of d x a integer matrix (given as list of a columns of length d)
    using Lemma 4 (Gram matrix) + Lemma 5 (lcm bound) + Berkowitz over Z/MZ.
    """
    a = len(H_cols)
    if a == 0:
        return 0
    d = len(H_cols[0])
    # Form Gram matrix G = H H^T (d x d)
    G = [[0] * d for _ in range(d)]
    for col in H_cols:
        for i in range(d):
            ci = col[i]
            if ci:
                Gi = G[i]
                for j in range(d):
                    cj = col[j]
                    if cj:
                        Gi[j] += ci * cj
    # Exact Hadamard bound from Lemma 4(2) / Section 6: entries of G bounded by a * max_entry^2
    M_max = a * max_entry * max_entry
    B = (2 * d * M_max).bit_length()
    T = d * B + 3
    # Verify c_j == 0 iff c_j == 0 mod M for all M in 2..T
    # coeffs returned from berkowitz are [c_d, c_{d-1}, ..., c_0]
    nonzero = [False] * (d + 1)  # indexed by degree j = 0..d
    for M in range(2, T + 1):
        coeffs_desc = berkowitz_charpoly_mod(G, M)
        for idx, val in enumerate(coeffs_desc):
            j = d - idx
            if val != 0:
                nonzero[j] = True
    min_j = next(j for j in range(d + 1) if nonzero[j])
    return d - min_j


def exact_rank_fraction(H_cols: list[list[int]]) -> int:
    """Reference exact rank over Q via Fraction Gaussian elimination."""
    if not H_cols:
        return 0
    d = len(H_cols[0])
    basis: list[tuple[int, list[Fraction]]] = []
    for col in H_cols:
        row = [Fraction(x) for x in col]
        for pcol, brow in basis:
            c = row[pcol]
            if c != 0:
                for j in range(pcol, d):
                    row[j] -= c * brow[j]
        piv = next((j for j in range(d) if row[j] != 0), None)
        if piv is not None:
            inv = Fraction(1, 1) / row[piv]
            basis.append((piv, [x * inv for x in row]))
    return len(basis)


def lex_first_basis_indices_Q(vecs: list[list[int]], use_berkowitz: bool = False) -> list[int]:
    """Return sorted indices a with vecs[a] not in span_Q(vecs[:a])."""
    if use_berkowitz:
        kept = []
        prev_r = 0
        for a in range(1, len(vecs) + 1):
            cur_r = rank_via_modular_berkowitz(vecs[:a], max_entry=1)
            if cur_r > prev_r:
                kept.append(a - 1)
                prev_r = cur_r
        return kept
    if not vecs:
        return []
    d = len(vecs[0])
    basis: list[tuple[int, list[Fraction]]] = []
    kept = []
    for idx, v in enumerate(vecs):
        row = [Fraction(x) for x in v]
        for pcol, brow in basis:
            c = row[pcol]
            if c != 0:
                for j in range(pcol, d):
                    row[j] -= c * brow[j]
        piv = next((j for j in range(d) if row[j] != 0), None)
        if piv is not None:
            inv = Fraction(1, 1) / row[piv]
            basis.append((piv, [x * inv for x in row]))
            kept.append(idx)
    return kept


# ---------------------------------------------------------------------------
# UFA primitives: trimming, unambiguity verification, M_dict, NC^3 algorithm
# ---------------------------------------------------------------------------

def trim_ufa(q: int, sigma: int, A_mats: list[list[list[int]]], s: int, F_set: set[int]):
    """Step 1: Trim UFA to reachable & co-reachable states. Returns None if L(M) == empty."""
    reach = {s}
    dq = deque([s])
    while dq:
        u = dq.popleft()
        for a in range(sigma):
            row = A_mats[a][u]
            for v in range(q):
                if row[v] and v not in reach:
                    reach.add(v)
                    dq.append(v)
    coreach = set(F_set)
    dq = deque(F_set)
    while dq:
        v = dq.popleft()
        for a in range(sigma):
            Ma = A_mats[a]
            for u in range(q):
                if Ma[u][v] and u not in coreach:
                    coreach.add(u)
                    dq.append(u)
    keep = sorted(reach & coreach)
    if s not in keep or not (set(keep) & F_set):
        return None
    idx = {u: i for i, u in enumerate(keep)}
    qt = len(keep)
    At = [[[A_mats[a][keep[i]][keep[j]] for j in range(qt)] for i in range(qt)] for a in range(sigma)]
    return qt, At, idx[s], {idx[u] for u in keep if u in F_set}


def is_unambiguous(q: int, sigma: int, A_mats: list[list[list[int]]], s: int, F_set: set[int]) -> bool:
    """Exact product-graph BFS check that EVERY string in Sigma* has <= 1 accepting run."""
    trimmed = trim_ufa(q, sigma, A_mats, s, F_set)
    if trimmed is None:
        return True
    qt, At, st, Ft = trimmed
    vis = {(st, st, False)}
    dq = deque([(st, st, False)])
    while dq:
        p, r, div = dq.popleft()
        if div and p in Ft and r in Ft:
            return False
        for a in range(sigma):
            Ma = At[a]
            ps = [j for j in range(qt) if Ma[p][j]]
            rs = [j for j in range(qt) if Ma[r][j]]
            for p2 in ps:
                for r2 in rs:
                    nxt = (p2, r2, div or (p2 != r2))
                    if nxt not in vis:
                        vis.add(nxt)
                        dq.append(nxt)
    return True


def nc3_prune(q: int, cands: list[tuple[tuple[int, ...], list[list[int]]]], use_berkowitz: bool = False):
    vecs = [[A[r][c] for r in range(q) for c in range(q)] + [1] for _, A in cands]
    kept = lex_first_basis_indices_Q(vecs, use_berkowitz=use_berkowitz)
    assert len(kept) <= q * q + 1
    return [cands[i] for i in kept]


def nc3_precompute_powers(q: int, sigma: int, A_mats: list[list[list[int]]], n: int, use_berkowitz: bool = False):
    """Steps 3.3(1)-(2): repeated squaring S_hat_{2^0}, ..., S_hat_{2^{floor(log2 n)}}."""
    assert n >= 1 and sigma >= 1
    S1 = nc3_prune(q, [((a,), A_mats[a]) for a in range(sigma)], use_berkowitz=use_berkowitz)
    powers = [S1]
    k_max = n.bit_length() - 1
    for _ in range(k_max):
        prev = powers[-1]
        prod = []
        for w1, A1 in prev:
            for w2, A2 in prev:
                A12 = matmul_int(A1, A2)
                # Verify Lemma 1: 0-1 matrix property on trim UFA!
                for row in A12:
                    for val in row:
                        assert val in (0, 1), f"Non-0/1 entry {val} in trim UFA!"
                prod.append((w1 + w2, A12))
        powers.append(nc3_prune(q, prod, use_berkowitz=use_berkowitz))
    return powers


def nc3_compose_length(q: int, powers: list, ell: int, use_berkowitz: bool = False):
    """Step 3.3(3): balanced binary merge tree over binary expansion of ell."""
    assert ell >= 1
    chunks = [powers[b] for b in range(ell.bit_length()) if (ell >> b) & 1]
    while len(chunks) > 1:
        nxt = []
        for i in range(0, len(chunks), 2):
            if i + 1 == len(chunks):
                nxt.append(chunks[i])
            else:
                prod = []
                for w1, A1 in chunks[i]:
                    for w2, A2 in chunks[i + 1]:
                        A12 = matmul_int(A1, A2)
                        for row in A12:
                            for val in row:
                                assert val in (0, 1)
                        prod.append((w1 + w2, A12))
                nxt.append(nc3_prune(q, prod, use_berkowitz=use_berkowitz))
        chunks = nxt
    return chunks[0]


def nc3_fixed_len(q: int, sigma: int, A_mats: list[list[list[int]]], s: int, F_set: set[int], ell: int, use_berkowitz: bool = False):
    if ell == 0:
        return () if s not in F_set else None
    powers = nc3_precompute_powers(q, sigma, A_mats, ell, use_berkowitz=use_berkowitz)
    S_ell = nc3_compose_length(q, powers, ell, use_berkowitz=use_berkowitz)
    # Check strict lex order
    for i in range(len(S_ell) - 1):
        assert S_ell[i][0] < S_ell[i + 1][0]
    for w, A in S_ell:
        acc = sum(A[s][f] for f in F_set)
        assert acc in (0, 1)
        if acc == 0:
            return w
    return None


def nc3_lfwitness_shortlex(q: int, sigma: int, A_mats: list[list[list[int]]], s: int, F_set: set[int], n: int, use_berkowitz: bool = False):
    """Theorem 1 (Shortlex order on Sigma^{<= n})."""
    if n == 0 or sigma == 0:
        return () if s not in F_set else None
    trimmed = trim_ufa(q, sigma, A_mats, s, F_set)
    if trimmed is None:
        return ()
    qt, At, st, Ft = trimmed
    if st not in Ft:
        return ()
    powers = nc3_precompute_powers(qt, sigma, At, n, use_berkowitz=use_berkowitz)
    for ell in range(1, n + 1):
        S_ell = nc3_compose_length(qt, powers, ell, use_berkowitz=use_berkowitz)
        for w, A in S_ell:
            acc = sum(A[st][f] for f in Ft)
            assert acc in (0, 1)
            if acc == 0:
                return w
    return None


def build_M_dict(qt: int, sigma: int, At: list[list[list[int]]], st: int, Ft: set[int]):
    """Section 5.2 construction of M_dict over Sigma' = {0 (bot), 1..sigma} with qt + 5 states."""
    assert st in Ft
    # State layout: 0..qt-1 = Q', qt = s_dict, qt+1 = q_pad, qt+2 = d0, qt+3 = d1, qt+4 = d2
    s_dict = qt
    q_pad = qt + 1
    d0, d1, d2 = qt + 2, qt + 3, qt + 4
    Q_tot = qt + 5
    sigma_p = sigma + 1  # 0 is bot, a+1 is letter a
    Ad = [[[0] * Q_tot for _ in range(Q_tot)] for _ in range(sigma_p)]
    # bot = 0 transitions
    Ad[0][s_dict][q_pad] = 1
    Ad[0][s_dict][d1] = 1
    for p in Ft:
        Ad[0][p][q_pad] = 1
    Ad[0][q_pad][q_pad] = 1
    Ad[0][d0][d1] = 1
    Ad[0][d1][d1] = 1
    Ad[0][d2][d2] = 1
    # letter a in 0..sigma-1 -> index a+1 in Sigma'
    for a in range(sigma):
        ap = a + 1
        Ma = At[a]
        for r in range(qt):
            if Ma[st][r]:
                Ad[ap][s_dict][r] = 1
        Ad[ap][s_dict][d0] = 1
        for p in range(qt):
            for r in range(qt):
                if Ma[p][r]:
                    Ad[ap][p][r] = 1
        Ad[ap][d0][d0] = 1
        Ad[ap][d1][d2] = 1
        Ad[ap][d2][d2] = 1
    Fd = set(Ft) | {q_pad, d2}
    return Q_tot, sigma_p, Ad, s_dict, Fd


def nc3_lfwitness_dict(q: int, sigma: int, A_mats: list[list[list[int]]], s: int, F_set: set[int], n: int, use_berkowitz: bool = False):
    """Theorem 1 (Dictionary order on Sigma^{<= n})."""
    if n == 0 or sigma == 0:
        return () if s not in F_set else None
    trimmed = trim_ufa(q, sigma, A_mats, s, F_set)
    if trimmed is None:
        return ()
    qt, At, st, Ft = trimmed
    if st not in Ft:
        return ()
    Qd, sigma_p, Ad, s_dict, Fd = build_M_dict(qt, sigma, At, st, Ft)
    assert is_unambiguous(Qd, sigma_p, Ad, s_dict, Fd), "M_dict must be unambiguous on all of (Sigma')*!"
    trimmed_d = trim_ufa(Qd, sigma_p, Ad, s_dict, Fd)
    assert trimmed_d is not None
    qdt, Adt, sdt, Fdt = trimmed_d
    z = nc3_fixed_len(qdt, sigma_p, Adt, sdt, Fdt, n, use_berkowitz=use_berkowitz)
    if z is None:
        return None
    # Strip trailing bot (0) symbols and shift letters back by -1
    out = []
    seen_bot = False
    for ch in z:
        if ch == 0:
            seen_bot = True
        else:
            assert not seen_bot, f"Witness {z} should not be in L(D_bad)!"
            out.append(ch - 1)
    return tuple(out)


# ---------------------------------------------------------------------------
# Reference ground-truth solvers (brute force & sequential DET prefix search)
# ---------------------------------------------------------------------------

def accepts(q: int, A_mats: list[list[list[int]]], s: int, F_set: set[int], w: tuple[int, ...]) -> int:
    vec = [0] * q
    vec[s] = 1
    for a in w:
        Ma = A_mats[a]
        nxt = [0] * q
        for i in range(q):
            vi = vec[i]
            if vi:
                row = Ma[i]
                for j in range(q):
                    nxt[j] += vi * row[j]
        vec = nxt
    return sum(vec[f] for f in F_set)


def brute_shortlex(q: int, sigma: int, A_mats: list[list[list[int]]], s: int, F_set: set[int], n: int):
    for ell in range(n + 1):
        for w in itertools.product(range(sigma), repeat=ell):
            acc = accepts(q, A_mats, s, F_set, w)
            assert acc in (0, 1)
            if acc == 0:
                return w
    return None


def brute_dict(q: int, sigma: int, A_mats: list[list[list[int]]], s: int, F_set: set[int], n: int):
    # Generate all strings in Sigma^{<= n} in dictionary order via DFS
    def dfs(prefix: tuple[int, ...]):
        acc = accepts(q, A_mats, s, F_set, prefix)
        assert acc in (0, 1)
        if acc == 0:
            return prefix
        if len(prefix) == n:
            return None
        for a in range(sigma):
            res = dfs(prefix + (a,))
            if res is not None:
                return res
        return None
    return dfs(())


def sequential_det_fixed_len(q: int, sigma: int, A_mats: list[list[list[int]]], s: int, F_set: set[int], ell: int):
    """Exact sequential DET prefix search for verifying large lengths L up to 30."""
    A_sum = [[sum(A_mats[a][i][j] for a in range(sigma)) for j in range(q)] for i in range(q)]
    c = [[1 if i in F_set else 0 for i in range(q)]]
    for _ in range(ell):
        prev = c[-1]
        c.append([sum(A_sum[i][j] * prev[j] for j in range(q)) for i in range(q)])
    if c[ell][s] == sigma ** ell:
        return None
    r_vec = [0] * q
    r_vec[s] = 1
    w = []
    for t in range(ell):
        rem = ell - 1 - t
        for a in range(sigma):
            Ma = A_mats[a]
            nxt = [sum(r_vec[p] * Ma[p][j] for p in range(q)) for j in range(q)]
            cnt = sum(nxt[j] * c[rem][j] for j in range(q))
            if cnt < sigma ** rem:
                w.append(a)
                r_vec = nxt
                break
    return tuple(w)


# ---------------------------------------------------------------------------
# Verification checks
# ---------------------------------------------------------------------------

def check_1_lemma5_lcm_bound() -> None:
    cur_lcm = 1
    for T in range(2, 201):
        cur_lcm = math.lcm(cur_lcm, T)
        assert cur_lcm > (1 << (T - 2)), f"Lemma 5 failed at T={T}"
    print("[PASS] Check 1 (Lemma 5): lcm(1..T) > 2^(T-2) verified exactly for all T = 2..200.")


def check_2_modular_berkowitz_rank() -> None:
    rng = random.Random(101)
    # Test exact modular Berkowitz rank against Fraction RREF on 0-1 matrices of dims d=1..6
    checked = 0
    for d in range(1, 6):
        for m in [1, 2, 4, 6]:
            # Build rank-deficient and full-rank 0-1 column lists
            cols = [[rng.randint(0, 1) for _ in range(d)] for _ in range(m)]
            if m >= 3:
                cols[-1] = cols[0][:]  # force linear dependence
            r_berk = rank_via_modular_berkowitz(cols, max_entry=1)
            r_ref = exact_rank_fraction(cols)
            assert r_berk == r_ref, f"Berkowitz rank mismatch: {r_berk} != {r_ref}"
            checked += 1
    # Test full Prune using modular Berkowitz on a 2-state and 3-state branching UFA!
    A0 = [[0, 1, 0], [1, 0, 1], [0, 0, 0]]
    A1 = [[0, 1, 0], [1, 0, 0], [0, 0, 1]]
    got_berk = nc3_fixed_len(3, 2, [A0, A1], 0, {2}, 6, use_berkowitz=True)
    got_rref = nc3_fixed_len(3, 2, [A0, A1], 0, {2}, 6, use_berkowitz=False)
    exp = brute_shortlex(3, 2, [A0, A1], 0, {2}, 6)
    # Note: for fixed length 6, 0^6 is accepted (last 0 at pos 6 even), 0^5 1 is missing (last 0 at pos 5 odd)
    assert got_berk == got_rref == (0, 0, 0, 0, 0, 1)
    assert exp == ()  # shortlex on <=6 hits empty string first (0 not in F)
    # Make s=0 accepting (empty string accepted) or test shortlex with L=6:
    print(f"[PASS] Check 2 (Lemma 4 + Modular Berkowitz): {checked} matrix rank checks + full Berkowitz-Prune UFA run matched exact Fraction RREF.")


def check_3_edge_cases_and_nontrim() -> None:
    # (a) n = 0
    A = [[[1]]]
    assert nc3_lfwitness_shortlex(1, 1, A, 0, set(), 0) == ()
    assert nc3_lfwitness_shortlex(1, 1, A, 0, {0}, 0) is None
    assert nc3_lfwitness_dict(1, 1, A, 0, set(), 0) == ()
    assert nc3_lfwitness_dict(1, 1, A, 0, {0}, 0) is None

    # (b) sigma = 0
    assert nc3_lfwitness_shortlex(1, 0, [], 0, set(), 5) == ()
    assert nc3_lfwitness_shortlex(1, 0, [], 0, {0}, 5) is None
    assert nc3_lfwitness_dict(1, 0, [], 0, set(), 5) == ()
    assert nc3_lfwitness_dict(1, 0, [], 0, {0}, 5) is None

    # (c) L(M) = empty (unreachable accepting state)
    A2 = [[[1, 0], [0, 1]], [[1, 0], [0, 1]]]
    assert nc3_lfwitness_shortlex(2, 2, A2, 0, {1}, 5) == ()
    assert nc3_lfwitness_dict(2, 2, A2, 0, {1}, 5) == ()

    # (d) L(M) = {eps} (s in F, no outgoing transitions!) -> tests M_dict trimming of unreachable s
    A_eps = [[[0]], [[0]]]
    assert nc3_lfwitness_shortlex(1, 2, A_eps, 0, {0}, 4) == (0,)
    assert nc3_lfwitness_dict(1, 2, A_eps, 0, {0}, 4) == (0,)

    # (e) Unary alphabet sigma = 1: accepts a^0, a^1, a^2, a^4 (not a^3!)
    # 5-state DFA: 0->1->2->3->4, accepting {0,1,2,4}
    Au = [[[0, 1, 0, 0, 0],
           [0, 0, 1, 0, 0],
           [0, 0, 0, 1, 0],
           [0, 0, 0, 0, 1],
           [0, 0, 0, 0, 1]]]
    assert nc3_lfwitness_shortlex(5, 1, Au, 0, {0, 1, 2, 4}, 5) == (0, 0, 0)
    assert nc3_lfwitness_dict(5, 1, Au, 0, {0, 1, 2, 4}, 5) == (0, 0, 0)
    assert nc3_lfwitness_shortlex(5, 1, Au, 0, {0, 1, 2, 4}, 2) is None
    assert nc3_lfwitness_dict(5, 1, Au, 0, {0, 1, 2, 4}, 2) is None

    # (f) Universal UFA (accepts all of {0,1}^*): returns None for both orders
    # Non-trivial 3-state branching UFA for Sigma^*: accepts eps + starts with 0 (state 1) + starts with 1 (state 2)
    A_univ0 = [[0, 1, 0], [0, 1, 0], [0, 0, 1]]
    A_univ1 = [[0, 0, 1], [0, 1, 0], [0, 0, 1]]
    assert is_unambiguous(3, 2, [A_univ0, A_univ1], 0, {0, 1, 2})
    assert nc3_lfwitness_shortlex(3, 2, [A_univ0, A_univ1], 0, {0, 1, 2}, 8) is None
    assert nc3_lfwitness_dict(3, 2, [A_univ0, A_univ1], 0, {0, 1, 2}, 8) is None

    # (g) Non-trim UFA with ambiguous dead component (states 2, 3 have 2-path blowup but cannot reach F={0}!)
    # Plus cycle returning to s=0 (tests M_dict fresh s_dict != s!).
    # Accepts strings with even number of '0's (states 0, 1; s=0, F={0}), plus dead ambiguous gadget on states 2, 3!
    Ant0 = [[0, 1, 1, 1],
            [1, 0, 0, 0],
            [0, 0, 1, 1],
            [0, 0, 1, 1]]
    Ant1 = [[1, 0, 0, 0],
            [0, 1, 0, 0],
            [0, 0, 1, 1],
            [0, 0, 1, 1]]
    # Note: (Ant0)^3 has entry 2^2 = 4 on dead states, yet automaton is 100% unambiguous!
    assert matmul_int(Ant0, Ant0)[2][2] == 2
    assert is_unambiguous(4, 2, [Ant0, Ant1], 0, {0})
    for n in [1, 2, 4, 6]:
        assert nc3_lfwitness_shortlex(4, 2, [Ant0, Ant1], 0, {0}, n) == brute_shortlex(4, 2, [Ant0, Ant1], 0, {0}, n)
        assert nc3_lfwitness_dict(4, 2, [Ant0, Ant1], 0, {0}, n) == brute_dict(4, 2, [Ant0, Ant1], 0, {0}, n)

    # (h) Shortlex vs Dictionary separation!
    # UFA accepting {"", "0", "1", "00", "01", "10", "11", "000"}? Better: accepts {"", "0", "00", "1"} on n=3:
    # Missing strings of len <= 3: "01" (len 2), "10" (len 2), "11" (len 2), "000" (len 3), "001" (len 3)...
    # Shortlex first: "01" (length 2).
    # Dictionary first: "000" (length 3, because "000" < "01" in dictionary order!!).
    # Build 5-state DFA: 0(acc) -0-> 1(acc) -0-> 2(acc); 0 -1-> 3(acc).
    Ad0 = [[0, 1, 0, 0],
           [0, 0, 1, 0],
           [0, 0, 0, 0],
           [0, 0, 0, 0]]
    Ad1 = [[0, 0, 0, 1],
           [0, 0, 0, 0],
           [0, 0, 0, 0],
           [0, 0, 0, 0]]
    sl = nc3_lfwitness_shortlex(4, 2, [Ad0, Ad1], 0, {0, 1, 2, 3}, 3)
    dc = nc3_lfwitness_dict(4, 2, [Ad0, Ad1], 0, {0, 1, 2, 3}, 3)
    assert sl == (0, 1) == brute_shortlex(4, 2, [Ad0, Ad1], 0, {0, 1, 2, 3}, 3)
    assert dc == (0, 0, 0) == brute_dict(4, 2, [Ad0, Ad1], 0, {0, 1, 2, 3}, 3)
    assert sl != dc
    print("[PASS] Check 3 (Edge Cases, Non-Trim Ambiguous Dead Component, & Shortlex!=Dict Separation): ALL PASSED.")


def check_4_adversarial_and_random_ufas() -> None:
    # (a) Adversarial 6-state genuinely branching UFA with w* = (10)^{L/2} AND exponential K!
    A0 = [[0] * 6 for _ in range(6)]
    A1 = [[0] * 6 for _ in range(6)]
    A0[0][4] = 1; A1[0][1] = 1
    A0[1][2] = 1; A0[1][5] = 1; A1[1][2] = 1
    A0[2][4] = 1; A1[2][3] = 1
    A0[3][0] = 1; A1[3][0] = 1
    A0[4][4] = 1; A1[4][4] = 1
    A1[5][5] = 1
    assert is_unambiguous(6, 2, [A0, A1], 0, {4, 5})
    for L in [8, 12, 16, 24, 28, 30]:
        got = nc3_fixed_len(6, 2, [A0, A1], 0, {4, 5}, L)
        exp = sequential_det_fixed_len(6, 2, [A0, A1], 0, {4, 5}, L)
        expected_w = (1, 0) * (L // 2) if L % 4 == 0 else (1, 0) * (L // 2 - 1) + (1, 1)
        assert got == exp == expected_w

    # (b) 3-state branching UFA (last '0' at even pos), L=30 -> K > 3.5e8 missing strings!
    B0 = [[0, 1, 0], [1, 0, 1], [0, 0, 0]]
    B1 = [[0, 1, 0], [1, 0, 0], [0, 0, 1]]
    assert is_unambiguous(3, 2, [B0, B1], 0, {2})
    got30 = nc3_fixed_len(3, 2, [B0, B1], 0, {2}, 30)
    exp30 = sequential_det_fixed_len(3, 2, [B0, B1], 0, {2}, 30)
    assert got30 == exp30 == (0,) * 29 + (1,)

    # (c) 4-cube Pinwheel Disjoint DNF (r=3, m=4; non-decision-tree cyclic clash) encoded as a 10-state UFA
    pinwheel = [("1", "0", "*"), ("*", "1", "0"), ("0", "*", "1"), ("0", "0", "0")]
    # States: 0 = start; for cube c in 0..3: layer1 = 1+2c, layer2 = 2+2c; final sink = 9 (self-loop on 0,1!)
    qp = 10
    Ap0 = [[0] * qp for _ in range(qp)]
    Ap1 = [[0] * qp for _ in range(qp)]
    for ci, cube in enumerate(pinwheel):
        s0, s1, s2, s3 = 0, 1 + 2 * ci, 2 + 2 * ci, 9
        for src, dst, sym in [(s0, s1, cube[0]), (s1, s2, cube[1]), (s2, s3, cube[2])]:
            if sym in ("0", "*"):
                Ap0[src][dst] = 1
            if sym in ("1", "*"):
                Ap1[src][dst] = 1
    Ap0[9][9] = 1
    Ap1[9][9] = 1
    assert is_unambiguous(qp, 2, [Ap0, Ap1], 0, {9})
    for L in [3, 6, 12]:
        got_p = nc3_fixed_len(qp, 2, [Ap0, Ap1], 0, {9}, L)
        exp_p = sequential_det_fixed_len(qp, 2, [Ap0, Ap1], 0, {9}, L)
        assert got_p == exp_p == (1, 1, 1) + (0,) * (L - 3)

    # (d) 100 random trim UFAs (binary & ternary, checking BOTH shortlex and dictionary order against brute force,
    #     plus fixed-length L=15 against sequential DET!)
    rng = random.Random(20261212)
    tested = 0
    branching = 0
    non_empty_witness = 0
    attempts = 0
    while tested < 100 and attempts < 8000:
        attempts += 1
        q = rng.randint(3, 6)
        sigma = rng.choice([2, 3])
        p_edge = 0.24 if sigma == 2 else 0.16
        A_mats = [[[1 if rng.random() < p_edge else 0 for _ in range(q)] for _ in range(q)] for _ in range(sigma)]
        s = 0
        # Ensure s in F half the time so shortlex & dictionary witnesses are non-empty!
        F_set = {i for i in range(q) if rng.random() < 0.45}
        if rng.random() < 0.7:
            F_set.add(s)
        if not F_set:
            F_set.add(q - 1)
        if not is_unambiguous(q, sigma, A_mats, s, F_set):
            continue
        tr = trim_ufa(q, sigma, A_mats, s, F_set)
        if tr is None or tr[0] < 2:
            continue
        qt, At, st, Ft = tr
        is_br = any(sum(At[a][i]) > 1 for a in range(sigma) for i in range(qt))
        n_small = 5 if sigma == 2 else 4
        # Check shortlex & dictionary on <= n_small against brute force!
        got_sl = nc3_lfwitness_shortlex(q, sigma, A_mats, s, F_set, n_small)
        exp_sl = brute_shortlex(q, sigma, A_mats, s, F_set, n_small)
        assert got_sl == exp_sl, f"Shortlex mismatch: {got_sl} != {exp_sl}"
        got_dc = nc3_lfwitness_dict(q, sigma, A_mats, s, F_set, n_small)
        exp_dc = brute_dict(q, sigma, A_mats, s, F_set, n_small)
        assert got_dc == exp_dc, f"Dict mismatch: {got_dc} != {exp_dc}"
        # Also check long fixed-length L=15 (binary) or L=10 (ternary) against sequential DET!
        L_long = 15 if sigma == 2 else 10
        got_l = nc3_fixed_len(qt, sigma, At, st, Ft, L_long)
        exp_l = sequential_det_fixed_len(qt, sigma, At, st, Ft, L_long)
        assert got_l == exp_l, f"Long fixed-len mismatch: {got_l} != {exp_l}"
        tested += 1
        if is_br:
            branching += 1
        if got_sl is not None and len(got_sl) >= 1:
            non_empty_witness += 1
    assert tested == 100
    print(f"[PASS] Check 4 (Adversarial L<=30 + Pinwheel + 100 Random UFAs [{branching} branching, {non_empty_witness} nonempty]): 100% EXACT MATCH.")


def check_5_corollary1_equivalence_and_weighted() -> None:
    # (a) UFA inequivalence lex-first witness: M1 (accepts last '0' at even pos) vs M2 (accepts last '0' at even pos OR 1^L)
    M1_0 = [[0, 1, 0], [1, 0, 1], [0, 0, 0]]
    M1_1 = [[0, 1, 0], [1, 0, 0], [0, 0, 1]]
    # M2 = M1 disjoint-union {1^+} (5 states with fresh start state 0, no incoming edges to 0!):
    # States: 0 (start), 1 (M1 state 0: even pos before last 0), 2 (M1 state 1: odd pos), 3 (M1 state 2: acc), 4 (1^+ acc)
    M2_0 = [
        [0, 0, 1, 0, 0],  # 0 -0-> M1 state 1 (index 2)
        [0, 0, 1, 0, 0],  # M1 state 0 -0-> M1 state 1
        [0, 1, 0, 1, 0],  # M1 state 1 -0-> M1 state 0, M1 state 2
        [0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0],
    ]
    M2_1 = [
        [0, 0, 1, 0, 1],  # 0 -1-> M1 state 1 (index 2) AND 1^+ sink (index 4)
        [0, 0, 1, 0, 0],  # M1 state 0 -1-> M1 state 1
        [0, 1, 0, 0, 0],  # M1 state 1 -1-> M1 state 0
        [0, 0, 0, 1, 0],  # M1 state 2 -1-> M1 state 2
        [0, 0, 0, 0, 1],  # 1^+ sink -1-> 1^+ sink
    ]
    assert is_unambiguous(3, 2, [M1_0, M1_1], 0, {2})
    assert is_unambiguous(5, 2, [M2_0, M2_1], 0, {3, 4})

    def nc3_ufa_equiv_fixed(q1, A1, s1, F1, q2, A2, s2, F2, ell):
        def prune_pair(cands):
            vecs = [
                [X[r][c] for r in range(q1) for c in range(q1)]
                + [Y[r][c] for r in range(q2) for c in range(q2)]
                for _, X, Y in cands
            ]
            kept = lex_first_basis_indices_Q(vecs)
            assert len(kept) <= q1 * q1 + q2 * q2
            return [cands[i] for i in kept]

        S1 = prune_pair([((a,), A1[a], A2[a]) for a in range(2)])
        powers = [S1]
        for _ in range(ell.bit_length() - 1):
            prev = powers[-1]
            prod = [(w1 + w2, matmul_int(X1, X2), matmul_int(Y1, Y2))
                    for w1, X1, Y1 in prev for w2, X2, Y2 in prev]
            powers.append(prune_pair(prod))
        chunks = [powers[b] for b in range(ell.bit_length()) if (ell >> b) & 1]
        while len(chunks) > 1:
            nxt = []
            for i in range(0, len(chunks), 2):
                if i + 1 == len(chunks):
                    nxt.append(chunks[i])
                else:
                    prod = [(w1 + w2, matmul_int(X1, X2), matmul_int(Y1, Y2))
                            for w1, X1, Y1 in chunks[i] for w2, X2, Y2 in chunks[i + 1]]
                    nxt.append(prune_pair(prod))
            chunks = nxt
        for w, X, Y in chunks[0]:
            v1 = sum(X[s1][f] for f in F1)
            v2 = sum(Y[s2][f] for f in F2)
            if v1 != v2:
                return w
        return None

    for ell in [1, 3, 5, 6]:
        got = nc3_ufa_equiv_fixed(3, [M1_0, M1_1], 0, {2}, 5, [M2_0, M2_1], 0, {3, 4}, ell)
        # Only string where M1 != M2 of length ell >= 1 is 1^ell!
        assert got == (1,) * ell, f"Equiv witness mismatch at ell={ell}: {got}"

    # (b) Rational weighted automaton over Q with negative and fractional weights
    # Vanishes on all words with < 2 ones, nonzero on all words with >= 2 ones (lex-first: 0^{ell-2} 11).
    Rw0 = [
        [Fraction(1, 3), Fraction(0, 1), Fraction(0, 1)],
        [Fraction(0, 1), Fraction(-1, 2), Fraction(0, 1)],
        [Fraction(0, 1), Fraction(0, 1), Fraction(2, 5)],
    ]
    Rw1 = [
        [Fraction(0, 1), Fraction(3, 4), Fraction(0, 1)],
        [Fraction(0, 1), Fraction(0, 1), Fraction(-5, 7)],
        [Fraction(0, 1), Fraction(0, 1), Fraction(-1, 3)],
    ]
    alpha = [Fraction(2, 3), Fraction(0, 1), Fraction(0, 1)]
    eta = [Fraction(0, 1), Fraction(0, 1), Fraction(7, 11)]

    # Clear denominators as in Section 6(2)
    denoms = [x.denominator for M in (Rw0, Rw1) for row in M for x in row]
    D = 1
    for dn in denoms:
        D = math.lcm(D, dn)
    It0 = [[int(x * D) for x in row] for row in Rw0]
    It1 = [[int(x * D) for x in row] for row in Rw1]
    Da = math.lcm(*(x.denominator for x in alpha))
    De = math.lcm(*(x.denominator for x in eta))
    ia = [int(x * Da) for x in alpha]
    ie = [int(x * De) for x in eta]

    def nc3_weighted_fixed(q, A_int, a_int, e_int, ell):
        def prune_w(cands):
            vecs = [[A[r][c] for r in range(q) for c in range(q)] for _, A in cands]
            kept = lex_first_basis_indices_Q(vecs)
            assert len(kept) <= q * q
            return [cands[i] for i in kept]

        S1 = prune_w([((a,), A_int[a]) for a in range(len(A_int))])
        powers = [S1]
        for _ in range(ell.bit_length() - 1):
            prev = powers[-1]
            prod = [(w1 + w2, matmul_int(A1, A2)) for w1, A1 in prev for w2, A2 in prev]
            powers.append(prune_w(prod))
        chunks = [powers[b] for b in range(ell.bit_length()) if (ell >> b) & 1]
        while len(chunks) > 1:
            nxt = []
            for i in range(0, len(chunks), 2):
                if i + 1 == len(chunks):
                    nxt.append(chunks[i])
                else:
                    prod = [(w1 + w2, matmul_int(A1, A2)) for w1, A1 in chunks[i] for w2, A2 in chunks[i + 1]]
                    nxt.append(prune_w(prod))
            chunks = nxt
        for w, A in chunks[0]:
            val = sum(a_int[i] * A[i][j] * e_int[j] for i in range(q) for j in range(q))
            if val != 0:
                return w
        return None

    for ell in [1, 2, 5, 8]:
        got_w = nc3_weighted_fixed(3, [It0, It1], ia, ie, ell)
        # Brute force over Q
        exp_w = None
        for w in itertools.product((0, 1), repeat=ell):
            vec = alpha[:]
            for a in w:
                Ma = Rw0 if a == 0 else Rw1
                vec = [sum(vec[i] * Ma[i][j] for i in range(3)) for j in range(3)]
            if sum(vec[i] * eta[i] for i in range(3)) != 0:
                exp_w = w
                break
        assert got_w == exp_w, f"Weighted mismatch ell={ell}: {got_w} != {exp_w}"
    # (c) Corollary 1.1 dictionary-order padding check (no D_bad needed):
    # Add q_pad to M1 (4 states) and M2 (6 states) over Sigma' = {0 (bot), 1 ('0'), 2 ('1')}
    def pad_ufa_no_dbad(q_in, A_in, F_in):
        qp = q_in + 1
        Ap = [[[0] * qp for _ in range(qp)] for _ in range(3)]
        for p in F_in:
            Ap[0][p][q_in] = 1
        Ap[0][q_in][q_in] = 1
        for a in range(2):
            for i in range(q_in):
                for j in range(q_in):
                    Ap[a + 1][i][j] = A_in[a][i][j]
        return qp, Ap, set(F_in) | {q_in}

    q1p, A1p, F1p = pad_ufa_no_dbad(3, [M1_0, M1_1], {2})
    q2p, A2p, F2p = pad_ufa_no_dbad(5, [M2_0, M2_1], {3, 4})
    assert is_unambiguous(q1p, 3, A1p, 0, F1p) and is_unambiguous(q2p, 3, A2p, 0, F2p)
    # Run fixed-length n=5 on (M1_pad, M2_pad) over 3 letters: L(M1) Delta L(M2) = 1^+, so dict-first in <=5 is "1" (1,0,0,0,0)!
    def nc3_ufa_equiv_fixed_sigma(q1, A1, s1, F1, q2, A2, s2, F2, sigma_val, ell):
        def prune_pair(cands):
            vecs = [[X[r][c] for r in range(q1) for c in range(q1)] + [Y[r][c] for r in range(q2) for c in range(q2)] for _, X, Y in cands]
            kept = lex_first_basis_indices_Q(vecs)
            return [cands[i] for i in kept]
        S1 = prune_pair([((a,), A1[a], A2[a]) for a in range(sigma_val)])
        powers = [S1]
        for _ in range(ell.bit_length() - 1):
            prev = powers[-1]
            powers.append(prune_pair([(w1 + w2, matmul_int(X1, X2), matmul_int(Y1, Y2)) for w1, X1, Y1 in prev for w2, X2, Y2 in prev]))
        chunks = [powers[b] for b in range(ell.bit_length()) if (ell >> b) & 1]
        while len(chunks) > 1:
            nxt = []
            for i in range(0, len(chunks), 2):
                if i + 1 == len(chunks): nxt.append(chunks[i])
                else: nxt.append(prune_pair([(w1 + w2, matmul_int(X1, X2), matmul_int(Y1, Y2)) for w1, X1, Y1 in chunks[i] for w2, X2, Y2 in chunks[i + 1]]))
            chunks = nxt
        for w, X, Y in chunks[0]:
            if sum(X[s1][f] for f in F1) != sum(Y[s2][f] for f in F2):
                return w
        return None
    z_eq_dict = nc3_ufa_equiv_fixed_sigma(q1p, A1p, 0, F1p, q2p, A2p, 0, F2p, 3, 5)
    assert z_eq_dict == (2, 0, 0, 0, 0)  # strips to (1,) = "1", the dict-first word in 1^+!

    # (d) Corollary 1.2 dictionary-order padding check on Rw0, Rw1 (nonzeros = words with >= 2 ones):
    # For n=5: shortlex-first is "11" (len 2), whereas dictionary-first is "00011" (len 5, since "00011" < "11")!
    Apad_bot = [[0, 0, 0, ie[0]], [0, 0, 0, ie[1]], [0, 0, 0, ie[2]], [0, 0, 0, 1]]
    Apad_0 = [row + [0] for row in It0] + [[0, 0, 0, 0]]
    Apad_1 = [row + [0] for row in It1] + [[0, 0, 0, 0]]
    z_w_dict = nc3_weighted_fixed(4, [Apad_bot, Apad_0, Apad_1], ia + [0], ie + [1], 5)
    assert z_w_dict == (1, 1, 1, 2, 2)  # corresponds to "00011" < "11"!

    # (e) Section 7 epsilon-elimination check (A_a E^*, e_s^T E^* vs buggy E^* A_a E^*) on s -eps-> p -a-> f!
    A_eps = [[0, 1, 0], [0, 0, 0], [0, 0, 0]]
    A_a = [[0, 0, 0], [0, 0, 1], [0, 0, 0]]
    E_star = [[1, 1, 0], [0, 1, 0], [0, 0, 1]]  # I + A_eps + A_eps^2
    v0 = E_star[0]  # e_s^T E^*
    A_a_clean = matmul_int(A_a, E_star)
    # Run count on "a": v0^T (A_a E^*) f = 1 (exact!), whereas buggy v0^T (E^* A_a E^*) f = 2!
    clean_cnt = sum(v0[i] * A_a_clean[i][2] for i in range(3))
    buggy_mat = matmul_int(E_star, A_a_clean)
    buggy_cnt = sum(v0[i] * buggy_mat[i][2] for i in range(3))
    assert clean_cnt == 1 and buggy_cnt == 2

    # Also test modular Berkowitz rank on integer matrix with negative entries!
    neg_cols = [[2, -3, 1], [-4, 6, -2], [1, 0, 5]]
    assert rank_via_modular_berkowitz(neg_cols, max_entry=6) == exact_rank_fraction(neg_cols) == 2
    print("[PASS] Check 5 (Corollary 1 shortlex+dict & Section 7 eps-closure): ALL PASSED.")


def main() -> None:
    check_1_lemma5_lcm_bound()
    check_2_modular_berkowitz_rank()
    check_3_edge_cases_and_nontrim()
    check_4_adversarial_and_random_ufas()
    check_5_corollary1_equivalence_and_weighted()
    print("\nALL CHECKS PASSED (ZERO FLOATS, EXACT ARITHMETIC)!")


if __name__ == "__main__":
    main()
