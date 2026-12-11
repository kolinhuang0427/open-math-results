"""Exact-arithmetic verifier for targets/agrawal-tr97-060-bp-obdd-sat-gap.

Mechanically verifies every key lemma, algorithm invariant, reduction, and
tightness construction in PROOF.md using pure exact integer/Fraction arithmetic
(zero float, zero complex, zero '/', zero '**', zero pow(), zero random).
"""

from fractions import Fraction
import itertools
import math


# ---------------------------------------------------------------------------
# Pure exact arithmetic helpers (no '/', no '**', no pow())
# ---------------------------------------------------------------------------

def frac_div(a: Fraction, b: Fraction) -> Fraction:
    assert b != 0
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def int_pow(base: int, exp: int) -> int:
    assert exp >= 0
    res = 1
    b = base
    e = exp
    while e > 0:
        if e & 1:
            res *= b
        b *= b
        e >>= 1
    return res


def frac_pow(a: Fraction, exp: int) -> Fraction:
    assert exp >= 0
    return Fraction(int_pow(a.numerator, exp), int_pow(a.denominator, exp))


def mod_pow(base: int, exp: int, mod: int) -> int:
    assert exp >= 0 and mod >= 1
    res = 1 % mod
    b = base % mod
    e = exp
    while e > 0:
        if e & 1:
            res = (res * b) % mod
        b = (b * b) % mod
        e >>= 1
    return res


def ceil_div(num: int, den: int) -> int:
    assert den > 0
    if num >= 0:
        return (num + den - 1) // den
    return -((-num) // den)


def ceil_frac(x: Fraction) -> int:
    return ceil_div(x.numerator, x.denominator)


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def next_prime(m: int) -> int:
    p = m if m >= 2 else 2
    while not is_prime(p):
        p += 1
    return p


def matrix_rank_exact(mat: list[list[Fraction]]) -> int:
    """Exact rank over Q via Gaussian elimination."""
    if not mat:
        return 0
    rows = [list(row) for row in mat]
    nrows = len(rows)
    ncols = len(rows[0])
    rank = 0
    for col in range(ncols):
        pivot_row = None
        for r in range(rank, nrows):
            if rows[r][col] != 0:
                pivot_row = r
                break
        if pivot_row is None:
            continue
        rows[rank], rows[pivot_row] = rows[pivot_row], rows[rank]
        piv = rows[rank][col]
        for r in range(rank + 1, nrows):
            factor_val = rows[r][col]
            if factor_val != 0:
                factor = frac_div(factor_val, piv)
                for c in range(col, ncols):
                    rows[r][c] -= factor * rows[rank][c]
        rank += 1
        if rank == nrows:
            break
    return rank


def lp_feasible(A: list[list[Fraction]], b: list[Fraction]) -> list[Fraction] | None:
    """Exact Phase-I Simplex with Bland's rule: find x >= 0 with A x <= b."""
    r = len(A)
    m = len(A[0]) if r > 0 else 0
    if r == 0:
        return [Fraction(0)] * m
    if all(bi >= 0 for bi in b):
        return [Fraction(0)] * m

    N_vars = list(range(m)) + [m + r]
    B_vars = [m + i for i in range(r)]
    T = [[A[i][j] for j in range(m)] + [Fraction(-1)] for i in range(r)]
    rhs = [b[i] for i in range(r)]
    obj = [Fraction(0)] * m + [Fraction(-1)]
    c0 = Fraction(0)

    def pivot(leave_row: int, enter_col: int) -> None:
        nonlocal c0
        piv = T[leave_row][enter_col]
        assert piv != 0
        inv_piv = frac_div(Fraction(1), piv)
        row = T[leave_row]
        new_row = [val * inv_piv for val in row]
        new_row[enter_col] = inv_piv
        new_rhs = rhs[leave_row] * inv_piv
        T[leave_row] = new_row
        rhs[leave_row] = new_rhs

        for i in range(r):
            if i == leave_row:
                continue
            factor = T[i][enter_col]
            if factor == 0:
                continue
            ri = T[i]
            for j in range(len(N_vars)):
                if j == enter_col:
                    ri[j] = -factor * new_row[j]
                else:
                    ri[j] = ri[j] - factor * new_row[j]
            rhs[i] -= factor * new_rhs

        ofactor = obj[enter_col]
        if ofactor != 0:
            c0 += ofactor * new_rhs
            for j in range(len(N_vars)):
                if j == enter_col:
                    obj[j] = -ofactor * new_row[j]
                else:
                    obj[j] = obj[j] - ofactor * new_row[j]

        B_vars[leave_row], N_vars[enter_col] = N_vars[enter_col], B_vars[leave_row]

    min_row = min(range(r), key=lambda i: (rhs[i], B_vars[i]))
    pivot(min_row, m)
    assert all(val >= 0 for val in rhs)

    while True:
        entering = [j for j in range(len(N_vars)) if obj[j] > 0]
        if not entering:
            break
        enter_col = min(entering, key=lambda j: N_vars[j])
        best_row = None
        best_ratio = None
        for i in range(r):
            a_ie = T[i][enter_col]
            if a_ie > 0:
                ratio = frac_div(rhs[i], a_ie)
                if (
                    best_row is None
                    or ratio < best_ratio
                    or (ratio == best_ratio and B_vars[i] < B_vars[best_row])
                ):
                    best_row = i
                    best_ratio = ratio
        assert best_row is not None
        pivot(best_row, enter_col)

    if c0 < 0:
        return None
    x = [Fraction(0)] * m
    for i, var in enumerate(B_vars):
        if var < m:
            x[var] = rhs[i]
    assert all(xj >= 0 for xj in x)
    for i in range(r):
        lhs = sum(A[i][j] * x[j] for j in range(m))
        assert lhs <= b[i]
    return x


# ---------------------------------------------------------------------------
# Layered BP-OBDD representation, evaluation, cross-product, and Theorem 1
# ---------------------------------------------------------------------------

def validate_layered_bp_obdd(B: dict, require_uniform: bool = False) -> int:
    """Validate structure and return exact width W."""
    n = B["n"]
    pl = B["prob_layers"]
    dl = B["det_layers"]
    assert len(pl) == n + 1
    assert len(dl) == n
    assert len(pl[0]) == 1

    for t in range(n):
        nxt_len = len(dl[t])
        for u_edges in pl[t]:
            assert len(u_edges) >= 1
            total = Fraction(0)
            deg = len(u_edges)
            for v, pr in u_edges.items():
                assert 0 <= v < nxt_len
                assert pr > 0
                if require_uniform:
                    assert pr == Fraction(1, deg)
                total += pr
            assert total == 1
        nxt_pl_len = len(pl[t + 1])
        for o0, o1 in dl[t]:
            assert 0 <= o0 < nxt_pl_len and 0 <= o1 < nxt_pl_len

    for w_edges in pl[n]:
        total = Fraction(0)
        for sink, pr in w_edges.items():
            assert sink in (0, 1)
            assert pr >= 0
            total += pr
        assert total == 1

    width = max(len(L) for L in pl)
    if dl:
        width = max(width, max(len(L) for L in dl))
    return width


def reachable_width(B: dict) -> int:
    """Compute exact width after layer-by-layer pruning of unreachable non-root nodes."""
    n = B["n"]
    pl = B["prob_layers"]
    dl = B["det_layers"]
    reach_p = {0}
    max_w = len(reach_p)
    for t in range(n):
        reach_d: set[int] = set()
        for u in reach_p:
            for v, pr in pl[t][u].items():
                if pr > 0:
                    reach_d.add(v)
        if len(reach_d) > max_w:
            max_w = len(reach_d)
        nxt_p: set[int] = set()
        for v in reach_d:
            o0, o1 = dl[t][v]
            nxt_p.add(o0)
            nxt_p.add(o1)
        reach_p = nxt_p
        if len(reach_p) > max_w:
            max_w = len(reach_p)
    return max_w


def eval_bp_obdd(B: dict, assignment: tuple[int, ...]) -> Fraction:
    n = B["n"]
    assert len(assignment) == n
    dist: dict[int, Fraction] = {0: Fraction(1)}
    for t in range(n):
        det_dist: dict[int, Fraction] = {}
        pl_t = B["prob_layers"][t]
        for u, pr in dist.items():
            for v, epr in pl_t[u].items():
                det_dist[v] = det_dist.get(v, Fraction(0)) + pr * epr
        bit = assignment[t]
        next_dist: dict[int, Fraction] = {}
        dl_t = B["det_layers"][t]
        for v, pr in det_dist.items():
            w = dl_t[v][bit]
            next_dist[w] = next_dist.get(w, Fraction(0)) + pr
        dist = next_dist
    acc = Fraction(0)
    pl_last = B["prob_layers"][n]
    for w, pr in dist.items():
        acc += pr * pl_last[w].get(1, Fraction(0))
    return acc


def lemma33_bound(W: int, eps: Fraction) -> Fraction:
    """Return R(W, eps) as defined in Theorem 1 / Lemma 3.3."""
    assert W >= 1 and 0 <= eps < Fraction(1, 2)
    if eps == 0:
        return Fraction(W)
    pack = frac_pow(Fraction(1) + frac_div(Fraction(1), Fraction(1) - 2 * eps), W)
    if eps <= Fraction(1, 4):
        d_raw = ceil_frac(32 * W * eps * eps)
        d = d_raw if d_raw >= 1 else 1
        had = 2 * frac_pow(Fraction(4, 3), d) * math.comb(W + d - 1, d)
        if W * eps * eps <= Fraction(1):
            lin = Fraction((40 * W) // 9)
            return min(lin, had, pack)
        return min(had, pack)
    return pack


def solve_bp_obdd_sat_lp(
    B: dict, eps: Fraction, max_rounds: int | None = None
) -> tuple[bool | None, int, list[int]]:
    """Run Theorem 1's LP-pruning algorithm, asserting invariants (I0)-(I4)."""
    W = validate_layered_bp_obdd(B)
    n = B["n"]
    R_bound = lemma33_bound(W, eps)

    if n == 0:
        acc = B["prob_layers"][0][0].get(1, Fraction(0))
        return (acc >= 1 - eps, 1, [])

    # Compute L_s and Delta_t for Invariant (I4)
    L_denoms = []
    for s in range(n + 1):
        l_s = 1
        for u_edges in B["prob_layers"][s]:
            for pr in u_edges.values():
                l_s = math.lcm(l_s, pr.denominator)
        L_denoms.append(l_s)

    Delta = L_denoms[0]
    P_dists: list[dict[int, Fraction]] = [dict(B["prob_layers"][0][0])]
    # Track a concrete reaching prefix for every active node to verify (I0) & (I1)
    P_prefixes: list[tuple[int, ...]] = [()]
    max_surv = 1
    surv_history: list[int] = []

    for t in range(n):
        dl_t = B["det_layers"][t]
        pl_next = B["prob_layers"][t + 1]
        m = len(pl_next)

        # Invariant (I4) check before swap
        for dist in P_dists:
            assert sum(dist.values()) == 1
            for pr in dist.values():
                assert Delta % pr.denominator == 0

        # Step 1: swap probabilistic layer P^{(t)} past deterministic layer V_{2t+1}
        q_cands: list[list[Fraction]] = []
        cand_prefixes: list[tuple[int, ...]] = []
        for dist, pref in zip(P_dists, P_prefixes):
            for bit in (0, 1):
                q = [Fraction(0)] * m
                for v, pr in dist.items():
                    w = dl_t[v][bit]
                    q[w] += pr
                assert sum(q) == 1
                for val in q:
                    assert Delta % val.denominator == 0
                q_cands.append(q)
                cand_prefixes.append(pref + (bit,))

        # Step 2: final round t == n - 1
        if t == n - 1:
            Delta_final = Delta * L_denoms[n]
            acc_vec = [pl_next[w].get(1, Fraction(0)) for w in range(m)]
            for q, full_inp in zip(q_cands, cand_prefixes):
                acc = sum(q[s] * acc_vec[s] for s in range(m))
                assert Delta_final % acc.denominator == 0
                # Exactness (I1) check against original B
                assert acc == eval_bp_obdd(B, full_inp)
                if acc >= 1 - eps:
                    return (True, max_surv, surv_history)
            return (False, max_surv, surv_history)

        # Step 3: LP pruning
        active = list(range(len(q_cands)))
        changed = True
        while changed and active:
            changed = False
            for idx in list(active):
                A = []
                rhs = []
                for s in range(m):
                    row = [Fraction(0)] * m
                    row[s] = Fraction(1)
                    A.append(row)
                    rhs.append(Fraction(1))
                A.append([-val for val in q_cands[idx]])
                rhs.append(-(1 - eps))
                for j in active:
                    if j != idx:
                        A.append(list(q_cands[j]))
                        rhs.append(eps)
                if lp_feasible(A, rhs) is None:
                    active.remove(idx)
                    changed = True
                    break

        r = len(active)
        # Invariant (I3): surviving width <= R(W, eps)
        assert Fraction(r) <= R_bound, f"r={r} exceeded R_bound={R_bound}"
        surv_history.append(r)
        if r > max_surv:
            max_surv = r
        if r == 0:
            return (False, max_surv, surv_history)

        # Step 4: Merge surviving nodes with U_{2t+2} = pl_next
        Delta *= L_denoms[t + 1]
        new_P: list[dict[int, Fraction]] = []
        new_pref: list[tuple[int, ...]] = []
        for idx in active:
            q = q_cands[idx]
            merged: dict[int, Fraction] = {}
            for s, qs in enumerate(q):
                if qs == 0:
                    continue
                for nxt, epr in pl_next[s].items():
                    merged[nxt] = merged.get(nxt, Fraction(0)) + qs * epr
            assert sum(merged.values()) == 1
            for pr in merged.values():
                assert Delta % pr.denominator == 0
            new_P.append(merged)
            new_pref.append(cand_prefixes[idx])
        P_dists = new_P
        P_prefixes = new_pref
        if max_rounds is not None and t + 1 >= max_rounds:
            return (None, max_surv, surv_history)

    return (False, max_surv, surv_history)


def cross_product_xor(B0: dict, B1: dict) -> dict:
    """Exact layered cross-product B0 XOR B1 (Corollary 1.3)."""
    n = B0["n"]
    assert B1["n"] == n
    prob_layers = []
    det_layers = []
    for t in range(n):
        pl0, pl1 = B0["prob_layers"][t], B1["prob_layers"][t]
        dl0, dl1 = B0["det_layers"][t], B1["det_layers"][t]
        m_det1 = len(dl1)
        m_pl1_next = len(B1["prob_layers"][t + 1])
        pl_t = []
        for u0 in range(len(pl0)):
            for u1 in range(len(pl1)):
                edges = {}
                for v0, p0 in pl0[u0].items():
                    for v1, p1 in pl1[u1].items():
                        edges[v0 * m_det1 + v1] = p0 * p1
                pl_t.append(edges)
        prob_layers.append(pl_t)

        dl_t = []
        for v0 in range(len(dl0)):
            for v1 in range(len(dl1)):
                o0 = dl0[v0][0] * m_pl1_next + dl1[v1][0]
                o1 = dl0[v0][1] * m_pl1_next + dl1[v1][1]
                dl_t.append((o0, o1))
        det_layers.append(dl_t)

    # Final layer: XOR acceptance probabilities
    pl0_n, pl1_n = B0["prob_layers"][n], B1["prob_layers"][n]
    pl_last = []
    for w0 in range(len(pl0_n)):
        a0 = pl0_n[w0].get(1, Fraction(0))
        for w1 in range(len(pl1_n)):
            a1 = pl1_n[w1].get(1, Fraction(0))
            acc_xor = a0 * (1 - a1) + (1 - a0) * a1
            edges = {}
            if acc_xor > 0:
                edges[1] = acc_xor
            if 1 - acc_xor > 0:
                edges[0] = 1 - acc_xor
            pl_last.append(edges)
    prob_layers.append(pl_last)
    return {"n": n, "prob_layers": prob_layers, "det_layers": det_layers}


# ---------------------------------------------------------------------------
# Construction 5.1: Reed-Solomon 3-SAT BP-OBDD B_{Phi, p}
# ---------------------------------------------------------------------------

def build_rs_3sat_bp_obdd(
    n_vars: int, clauses: list[tuple[tuple[int, int], ...]], p: int
) -> tuple[dict, int, int]:
    """Build layered uniform-coin BP-OBDD B_{Phi, p}. Returns (B, width, D)."""
    assert is_prime(p) and p >= 3
    m = len(clauses)
    assert n_vars >= 1 and m >= 1
    b = p.bit_length() - 1
    assert (1 << b) < p

    L = 3 * m
    D = ceil_div(L, b)
    N = n_vars + L

    lit_var = []
    lit_pol = []
    for cl in clauses:
        assert len(cl) == 3
        for v, pol in cl:
            assert 0 <= v < n_vars and pol in (0, 1)
            lit_var.append(v)
            lit_pol.append(pol)

    beta = [[0] * L for _ in range(p)]
    alpha = [[0] * n_vars for _ in range(p)]
    for r in range(p):
        r_pow = [1] * D
        for u in range(1, D):
            r_pow[u] = (r_pow[u - 1] * r) % p
        for k in range(L):
            u, v = divmod(k, b)
            val = ((1 << v) * r_pow[u]) % p
            beta[r][k] = val
            vi = lit_var[k]
            alpha[r][vi] = (alpha[r][vi] - val) % p

    prob_layers = []
    det_layers = []

    prob_layers.append([{r: Fraction(1, p) for r in range(p)}])

    for i in range(n_vars):
        d_layer = []
        if i == 0:
            for r in range(p):
                d_layer.append((r * p, r * p + alpha[r][0]))
        else:
            for r in range(p):
                for s in range(p):
                    d_layer.append((r * p + s, r * p + ((s + alpha[r][i]) % p)))
        det_layers.append(d_layer)
        prob_layers.append([{idx: Fraction(1)} for idx in range(p * p)])

    BOT_SMALL = p * p
    BOT_BIG = 2 * p * p

    for j in range(m):
        k0, k1, k2 = 3 * j, 3 * j + 1, 3 * j + 2
        pol0, pol1, pol2 = lit_pol[k0], lit_pol[k1], lit_pol[k2]

        d0 = []
        n_in0 = p * p if j == 0 else p * p + 1
        for idx in range(n_in0):
            if idx == BOT_SMALL:
                d0.append((BOT_BIG, BOT_BIG))
            else:
                r, s = divmod(idx, p)
                sig0 = 1 if (0 == pol0) else 0
                sig1 = 1 if (1 == pol0) else 0
                s1 = (s + beta[r][k0]) % p
                d0.append(((r * p + s) * 2 + sig0, (r * p + s1) * 2 + sig1))
        det_layers.append(d0)
        prob_layers.append([{idx: Fraction(1)} for idx in range(2 * p * p + 1)])

        d1 = []
        for idx in range(2 * p * p + 1):
            if idx == BOT_BIG:
                d1.append((BOT_BIG, BOT_BIG))
            else:
                rs, sig = divmod(idx, 2)
                r, s = divmod(rs, p)
                sig0 = 1 if (sig == 1 or 0 == pol1) else 0
                sig1 = 1 if (sig == 1 or 1 == pol1) else 0
                s1 = (s + beta[r][k1]) % p
                d1.append(((r * p + s) * 2 + sig0, (r * p + s1) * 2 + sig1))
        det_layers.append(d1)
        prob_layers.append([{idx: Fraction(1)} for idx in range(2 * p * p + 1)])

        d2 = []
        for idx in range(2 * p * p + 1):
            if idx == BOT_BIG:
                d2.append((BOT_SMALL, BOT_SMALL) if j < m - 1 else (0, 0))
            else:
                rs, sig = divmod(idx, 2)
                r, s = divmod(rs, p)
                outs = []
                for c in (0, 1):
                    sat = (sig == 1) or (c == pol2)
                    s_new = (s + c * beta[r][k2]) % p
                    if j < m - 1:
                        outs.append(r * p + s_new if sat else BOT_SMALL)
                    else:
                        outs.append(1 if (sat and s_new == 0) else 0)
                d2.append((outs[0], outs[1]))
        det_layers.append(d2)
        if j < m - 1:
            prob_layers.append([{idx: Fraction(1)} for idx in range(p * p + 1)])
        else:
            prob_layers.append([{0: Fraction(1)}, {1: Fraction(1)}])

    B = {"n": N, "prob_layers": prob_layers, "det_layers": det_layers}
    W = validate_layered_bp_obdd(B, require_uniform=True)
    return B, W, D


# ---------------------------------------------------------------------------
# Theorem 3(b): Tightness family B_RS(p, k)
# ---------------------------------------------------------------------------

def build_rs_eq_bp_obdd(p: int, k: int) -> tuple[dict, int, int]:
    """Build B_RS(p, k) of exact width W = p^2 and one-sided error k/p."""
    assert is_prime(p) and p >= 3 and 1 <= k and 2 * k < p
    b = p.bit_length() - 1
    L = b * (k + 1)
    N = 2 * L
    prob_layers = []
    det_layers = []

    prob_layers.append([{r: Fraction(1, p) for r in range(p)}])
    r_pows = [[mod_pow(r, j, p) for j in range(k + 1)] for r in range(p)]

    for pos in range(N):
        is_u = pos < L
        local_pos = pos if is_u else pos - L
        j, bit_idx = divmod(local_pos, b)
        sign = 1 if is_u else -1
        d_layer = []
        if pos == 0:
            for r in range(p):
                delta = (sign * (1 << bit_idx) * r_pows[r][j]) % p
                d_layer.append((r * p, r * p + delta))
        elif pos < N - 1:
            for r in range(p):
                delta = (sign * (1 << bit_idx) * r_pows[r][j]) % p
                for s in range(p):
                    d_layer.append((r * p + s, r * p + ((s + delta) % p)))
        else:
            for r in range(p):
                delta = (sign * (1 << bit_idx) * r_pows[r][j]) % p
                for s in range(p):
                    s0 = s
                    s1 = (s + delta) % p
                    d_layer.append((1 if s0 == 0 else 0, 1 if s1 == 0 else 0))
        det_layers.append(d_layer)
        if pos < N - 1:
            prob_layers.append([{idx: Fraction(1)} for idx in range(p * p)])
        else:
            prob_layers.append([{0: Fraction(1)}, {1: Fraction(1)}])

    B = {"n": N, "prob_layers": prob_layers, "det_layers": det_layers}
    W = validate_layered_bp_obdd(B, require_uniform=True)
    return B, W, L


# ---------------------------------------------------------------------------
# Verification Suites
# ---------------------------------------------------------------------------

def verify_lemmas_31_32_33() -> None:
    print("[1/6] Verifying Lemmas 3.1, 3.2, and 3.3 (rank & Hadamard-power bounds)...")

    # 1a. Lemma 3.1 & 3.2 on asymmetric nonnegative factorizations M = Q Y^T
    for m, r, d_max in [(3, 5, 3), (4, 6, 2), (5, 7, 2)]:
        Q = []
        Y = []
        for i in range(r):
            weights = [((i + 1) * (t + 2) + t * t) % 7 + 1 for t in range(m)]
            sw = sum(weights)
            Q.append([Fraction(w, sw) for w in weights])
            Y.append([Fraction(((i * 3 + t * 5 + 1) % 5), 4) for t in range(m)])
        M = [
            [sum(Q[i][t] * Y[j][t] for t in range(m)) for j in range(r)]
            for i in range(r)
        ]
        for d in range(1, d_max + 1):
            Md = [[frac_pow(M[i][j], d) for j in range(r)] for i in range(r)]
            rk = matrix_rank_exact(Md)
            assert rk <= math.comb(m + d - 1, d)
            tr = sum(Md[i][i] for i in range(r))
            frob2 = sum(Md[i][j] * Md[i][j] for i in range(r) for j in range(r))
            assert tr * tr <= rk * frob2

    # 1b. Exact check of Lemma 3.3(3) algebraic inequalities and piecewise R(W, eps) across (W, eps) grid
    for W in (1, 2, 3, 5, 9, 16, 25, 100, 1000):
        for eps in (
            Fraction(1, 4),
            Fraction(1, 5),
            Fraction(1, 10),
            Fraction(1, math.isqrt(W) + 4),
            Fraction(1, 2 * W + 3),
        ):
            if eps > Fraction(1, 4):
                continue
            d_raw = ceil_frac(32 * W * eps * eps)
            d = d_raw if d_raw >= 1 else 1
            N_Wd = math.comb(W + d - 1, d)
            lhs = 2 * N_Wd * frac_pow(eps, 2 * d)
            rhs = frac_pow(Fraction(1) - eps, 2 * d)
            assert lhs < rhs, f"Failed at W={W}, eps={eps}, d={d}"
            bound1 = 2 * frac_pow(Fraction(4, 3), d) * N_Wd
            bound2 = 2 * frac_pow(frac_div(Fraction(1), eps * eps), d)
            assert bound1 <= bound2
            R_val = lemma33_bound(W, eps)
            assert R_val <= bound1
            if W * eps * eps <= Fraction(1):
                assert R_val <= Fraction((40 * W) // 9)
    # Explicit Case-2 witness where Hadamard bound (d=1) beats linear bound (40*W)//9:
    # W=100, eps=1/200 => d=1, had = 800/3 < 444 = (40*100)//9
    assert lemma33_bound(100, Fraction(1, 200)) == Fraction(800, 3)
    # Explicit Case-2 witness where linear bound beats Hadamard bound:
    # W=100, eps=1/10 => W*eps^2 = 1 <= 1, lin = 444 < had (d=32)
    assert lemma33_bound(100, Fraction(1, 10)) == Fraction(444)

    # 1c. Polynomial-graph families (F_p x F_p, degree <= k): check inner products & Lemma 3.3
    for p, k in [(3, 1), (5, 1), (5, 2), (7, 1)]:
        W = p * p
        polys = list(itertools.product(range(p), repeat=k + 1))
        r = len(polys)
        assert r == int_pow(p, k + 1)
        graphs = []
        for coeffs in polys:
            pts = set()
            for x in range(p):
                val = 0
                xp = 1
                for c in coeffs:
                    val = (val + c * xp) % p
                    xp = (xp * x) % p
                pts.add((x, val))
            graphs.append(pts)
        # Check pairwise overlaps
        max_overlap = 0
        for i in range(r):
            assert len(graphs[i]) == p
            for j in range(i + 1, r):
                ov = len(graphs[i] & graphs[j])
                if ov > max_overlap:
                    max_overlap = ov
        assert max_overlap <= k
        eps = Fraction(k, p)
        if eps < Fraction(1, 2):
            assert Fraction(r) <= lemma33_bound(W, eps)

    print("  PASS: Lemmas 3.1, 3.2, 3.3 verified.")


def verify_theorem1_lp_algorithm() -> None:
    print("[2/6] Verifying Theorem 1 (LP-pruning algorithm in (1/(W+2), 1/sqrt(W)] and edge cases)...")

    # 2a. Edge cases: n=0 (SAT & UNSAT), n=1 (SAT & UNSAT), W=1 (SAT & UNSAT), eps=0, duplicate-q pruning
    B_n0_sat = {"n": 0, "prob_layers": [[{1: Fraction(4, 5), 0: Fraction(1, 5)}]], "det_layers": []}
    sat, _, _ = solve_bp_obdd_sat_lp(B_n0_sat, Fraction(1, 4))
    assert sat is True
    B_n0_unsat = {"n": 0, "prob_layers": [[{1: Fraction(1, 5), 0: Fraction(4, 5)}]], "det_layers": []}
    sat, _, _ = solve_bp_obdd_sat_lp(B_n0_unsat, Fraction(1, 4))
    assert sat is False

    # n=1 (SAT & UNSAT): executes final round t = 0 = n - 1 directly
    B_n1_sat = {
        "n": 1,
        "prob_layers": [
            [{0: Fraction(4, 5), 1: Fraction(1, 5)}],
            [{0: Fraction(1)}, {1: Fraction(1)}],
        ],
        "det_layers": [[(0, 1), (1, 0)]],
    }
    assert validate_layered_bp_obdd(B_n1_sat) == 2
    assert eval_bp_obdd(B_n1_sat, (0,)) == Fraction(1, 5)
    assert eval_bp_obdd(B_n1_sat, (1,)) == Fraction(4, 5)
    sat, _, hist_n1_sat = solve_bp_obdd_sat_lp(B_n1_sat, Fraction(1, 5))
    assert sat is True and hist_n1_sat == []

    B_n1_unsat = {
        "n": 1,
        "prob_layers": [
            [{0: Fraction(4, 5), 1: Fraction(1, 5)}],
            [{0: Fraction(1)}, {1: Fraction(1)}],
        ],
        "det_layers": [[(0, 0), (1, 0)]],
    }
    assert validate_layered_bp_obdd(B_n1_unsat) == 2
    assert eval_bp_obdd(B_n1_unsat, (0,)) == Fraction(1, 5)
    assert eval_bp_obdd(B_n1_unsat, (1,)) == Fraction(0)
    sat, _, hist_n1_unsat = solve_bp_obdd_sat_lp(B_n1_unsat, Fraction(1, 5))
    assert sat is False and hist_n1_unsat == []

    # W=1 (SAT & UNSAT), both eps=0 and eps=1/4
    B_w1_sat = {
        "n": 2,
        "prob_layers": [[{0: Fraction(1)}], [{0: Fraction(1)}], [{1: Fraction(1)}]],
        "det_layers": [[(0, 0)], [(0, 0)]],
    }
    sat, max_s, _ = solve_bp_obdd_sat_lp(B_w1_sat, Fraction(0))
    assert sat is True and max_s == 1

    B_w1_unsat = {
        "n": 2,
        "prob_layers": [[{0: Fraction(1)}], [{0: Fraction(1)}], [{0: Fraction(1)}]],
        "det_layers": [[(0, 0)], [(0, 0)]],
    }
    assert validate_layered_bp_obdd(B_w1_unsat) == 1
    for bits in itertools.product((0, 1), repeat=2):
        assert eval_bp_obdd(B_w1_unsat, bits) == 0
    sat, max_s, hist_w1 = solve_bp_obdd_sat_lp(B_w1_unsat, Fraction(0))
    assert sat is False and max_s == 1 and hist_w1 == [1]

    B_w1_unsat_noisy = {
        "n": 2,
        "prob_layers": [
            [{0: Fraction(1)}],
            [{0: Fraction(1)}],
            [{1: Fraction(1, 5), 0: Fraction(4, 5)}],
        ],
        "det_layers": [[(0, 0)], [(0, 0)]],
    }
    assert validate_layered_bp_obdd(B_w1_unsat_noisy) == 1
    for bits in itertools.product((0, 1), repeat=2):
        assert eval_bp_obdd(B_w1_unsat_noisy, bits) == Fraction(1, 5)
    sat, max_s, hist_w1_n = solve_bp_obdd_sat_lp(B_w1_unsat_noisy, Fraction(1, 4))
    assert sat is False and max_s == 1 and hist_w1_n == [1]

    # Duplicate-q pruning (SAT & UNSAT): W=3, eps=3/14 > 1/(W+2)=1/5.
    # At round t=1, the 4 candidates have exact duplicate pairs (q_A, q_B, q_B, q_A):
    # LP pruning deletes the first copy of q_A (prefix (0,0), which extends to a SAT witness)
    # and the first copy of q_B, leaving the second copies so (1,1,1) still witnesses SAT.
    eps_dup = Fraction(3, 14)
    B_dup_sat = {
        "n": 3,
        "prob_layers": [
            [{0: Fraction(11, 14), 1: Fraction(3, 14)}],
            [{0: Fraction(1)}, {1: Fraction(1)}, {2: Fraction(1)}],
            [{0: Fraction(1)}, {1: Fraction(1)}, {2: Fraction(1)}],
            [{0: Fraction(1)}, {1: Fraction(1)}],
        ],
        "det_layers": [
            [(0, 1), (2, 2)],
            [(0, 1), (1, 0), (2, 2)],
            [(0, 1), (0, 0), (1, 0)],
        ],
    }
    W_dup = validate_layered_bp_obdd(B_dup_sat)
    assert W_dup == 3 and eps_dup > Fraction(1, W_dup + 2) and eps_dup <= Fraction(1, 4)
    truth_dup_sat = False
    for bits in itertools.product((0, 1), repeat=3):
        pr = eval_bp_obdd(B_dup_sat, bits)
        assert pr <= eps_dup or pr >= 1 - eps_dup
        if pr >= 1 - eps_dup:
            truth_dup_sat = True
    assert truth_dup_sat is True
    alg_dup_sat, max_s_dup, hist_dup = solve_bp_obdd_sat_lp(B_dup_sat, eps_dup)
    assert alg_dup_sat is True and max_s_dup == 2 and hist_dup == [2, 2]

    B_dup_unsat = {
        "n": 3,
        "prob_layers": B_dup_sat["prob_layers"],
        "det_layers": [
            [(0, 1), (2, 2)],
            [(0, 1), (1, 0), (2, 2)],
            [(0, 0), (0, 0), (1, 0)],
        ],
    }
    for bits in itertools.product((0, 1), repeat=3):
        assert eval_bp_obdd(B_dup_unsat, bits) <= eps_dup
    alg_dup_unsat, max_s_dup_u, hist_dup_u = solve_bp_obdd_sat_lp(B_dup_unsat, eps_dup)
    assert alg_dup_unsat is False and max_s_dup_u == 2 and hist_dup_u == [2, 2]

    # 2b. Multi-layer ARBITRARY RATIONAL BP-OBDDs with error strictly > 1/(W+2) and <= 1/sqrt(W)!
    # Construct width W=4, 3-variable, 2 non-trivial probabilistic layers with non-uniform rationals.
    # For x=(1,0,1), accept w.p. >= 1 - 1/4 = 3/4; for all other x, accept w.p. <= 1/4!
    # Note: W=4 => 1/(W+2) = 1/6 < eps = 1/4 <= 1/sqrt(4) = 1/2!
    # Layer 0 (prob): root -> det0: node 0 w.p. 5/6, node 1 w.p. 1/6 (two noisy tracks)
    #   Track A (good, prob 5/6): checks x0=1, x1=0, x2=1; at layer 2 (prob), splits 9/10 to good, 1/10 to noise.
    #   Let's build a clean multi-layer rational example with exact two-sided error <= 1/4!
    #   Track 0 (prob 7/8): exact check (x0=1 & x1=0 & x2=1) -> at layer 2 branches 8/9 to check x2=1, 1/9 to reject;
    #     actually if x=(1,0,1): prob = (7/8)*(8/9) + (1/8)*... wait: (7/8)*(8/9) = 7/9 > 3/4!
    #   Track 1 (prob 1/8): always accepts if x0=0 (noise!) -> prob <= 1/8 <= 1/4 on x0=0, 0 on x0=1.
    #   Wait: on x=(1,0,1): acc = (7/8)*(8/9) = 7/9 >= 3/4 (error 2/9 <= 1/4)!
    #   On x=(1,0,0): Track 0 fails x2 -> goes to node with acc prob 1/10 => (7/8)*(1/10) = 7/80 <= 1/4!
    #   On x=(0,*,*): Track 0 fails x0 -> 0; Track 1 accepts w.p. 1 => acc = 1/8 <= 1/4!
    #   And 1/(W+2) = 1/6 < 2/9 <= 1/4 < 1/sqrt(4)!
    B_rat_sat = {
        "n": 3,
        "prob_layers": [
            # U_0 (1 node) -> V_1 (2 nodes: 0=trackA, 1=trackB)
            [{0: Fraction(7, 8), 1: Fraction(1, 8)}],
            # U_2 (3 nodes: 0=A_ok, 1=A_fail, 2=B_accept) -> V_3 (3 nodes: 0=check_x1, 1=dead, 2=pass)
            [
                {0: Fraction(1)},
                {1: Fraction(1)},
                {2: Fraction(1)},
            ],
            # U_4 (3 nodes: 0=A_ok2, 1=A_fail, 2=B_accept) -> V_5 (4 nodes: 0=check_x2, 1=dead, 2=pass, 3=noise)
            [
                {0: Fraction(8, 9), 3: Fraction(1, 9)},
                {1: Fraction(1)},
                {2: Fraction(1)},
            ],
            # U_6 (3 nodes: 0=acc, 1=rej, 2=weak_noise) -> sinks {0, 1}
            [
                {1: Fraction(1)},
                {0: Fraction(1)},
                {1: Fraction(1, 10), 0: Fraction(9, 10)},
            ],
        ],
        "det_layers": [
            # V_1 (x0): node 0 wants x0=1 -> (1, 0); node 1 (B) wants x0=0 -> (2, 1)
            [(1, 0), (2, 1)],
            # V_3 (x1): node 0 wants x1=0 -> (0, 1); node 1 dead -> (1, 1); node 2 pass -> (2, 2)
            [(0, 1), (1, 1), (2, 2)],
            # V_5 (x2): node 0 wants x2=1 -> (2, 0); node 1 dead -> (1, 1); node 2 pass -> (0, 0); node 3 noise -> (1, 1)
            [(2, 0), (1, 1), (0, 0), (1, 1)],
        ],
    }
    W_rat = validate_layered_bp_obdd(B_rat_sat)
    assert W_rat == 4
    eps_rat = Fraction(1, 4)
    assert eps_rat > Fraction(1, W_rat + 2) and eps_rat * eps_rat * W_rat <= 1
    # Exhaustive promise + truth check
    truth_sat = False
    for bits in itertools.product((0, 1), repeat=3):
        pr = eval_bp_obdd(B_rat_sat, bits)
        assert pr <= eps_rat or pr >= 1 - eps_rat, f"Promise failed on {bits}: {pr}"
        if pr >= 1 - eps_rat:
            truth_sat = True
    assert truth_sat is True
    alg_sat, max_s, _ = solve_bp_obdd_sat_lp(B_rat_sat, eps_rat)
    assert alg_sat == truth_sat

    # UNSAT variant: replace U_6[0] acceptance probability for Track A by sending V_5[0] on x2=1 to node 2 (prob 1/10)
    B_rat_unsat = {
        "n": 3,
        "prob_layers": B_rat_sat["prob_layers"],
        "det_layers": [
            [(1, 0), (2, 1)],
            [(0, 1), (1, 1), (2, 2)],
            [(2, 2), (1, 1), (0, 0), (1, 1)],
        ],
    }
    truth_unsat = False
    for bits in itertools.product((0, 1), repeat=3):
        pr = eval_bp_obdd(B_rat_unsat, bits)
        assert pr <= eps_rat or pr >= 1 - eps_rat, f"Promise failed on {bits}: {pr}"
        if pr >= 1 - eps_rat:
            truth_unsat = True
    assert truth_unsat is False
    alg_unsat, _, _ = solve_bp_obdd_sat_lp(B_rat_unsat, eps_rat)
    assert alg_unsat == truth_unsat

    # 2c. Uniform-coin UNSAT instance of width W=9, eps=1/3 = 1/sqrt(W) > 1/(W+2)=1/11:
    # Polynomial (u_1 - v_1) r - 1 mod 3 is nonzero of degree <= 1 for all inputs,
    # hence has at most 1 root in F_3, giving acceptance probability <= 1/3 on every input.
    p = 3
    B_u9 = {
        "n": 4,
        "prob_layers": [
            [{r: Fraction(1, p) for r in range(p)}],
            [{idx: Fraction(1)} for idx in range(p * p)],
            [{idx: Fraction(1)} for idx in range(p * p)],
            [{idx: Fraction(1)} for idx in range(p * p)],
            [{0: Fraction(1)}, {1: Fraction(1)}],
        ],
        "det_layers": [
            # u_0: dummy (adds 0 -> s=0 always)
            [(r * p, r * p) for r in range(p)],
            # u_1: adds u_1 * r mod 3
            [(r * p + s, r * p + ((s + r) % p)) for r in range(p) for s in range(p)],
            # v_0: dummy (adds 0)
            [(r * p + s, r * p + s) for r in range(p) for s in range(p)],
            # v_1: subtracts v_1 * r mod 3, accepts iff s' == 1 mod 3
            [
                (1 if s == 1 else 0, 1 if ((s - r) % p) == 1 else 0)
                for r in range(p)
                for s in range(p)
            ],
        ],
    }
    assert validate_layered_bp_obdd(B_u9, require_uniform=True) == 9
    for bits in itertools.product((0, 1), repeat=4):
        pr = eval_bp_obdd(B_u9, bits)
        assert pr <= Fraction(1, 3)
    alg_u9, max_s_u9, _ = solve_bp_obdd_sat_lp(B_u9, Fraction(1, 3))
    assert alg_u9 is False

    print(f"  PASS: Theorem 1 verified (W=4 rational SAT/UNSAT at eps=1/4 > 1/6; W=9 uniform UNSAT at eps=1/3 > 1/11, max_surv={max_s_u9}).")


def verify_corollary13_equivalence() -> None:
    print("[3/6] Verifying Corollary 1.3 (equivalence via B0 XOR B1 beyond 1/(2(W^2+2)))...")

    # Width W=3, eps=1/9: note 1/(2*(W^2+2)) = 1/22 < eps = 1/9 < 1/(2*W) = 1/6!
    # B0 computes (x0 AND x1) with error 1/9:
    #   root branches 8/9 to exact (x0 AND x1), 1/9 to constant 1 (noise).
    # B1 computes (x0 AND x1) with error 1/9 (different distribution: 8/9 exact, 1/9 constant 0).
    # B2 computes (x0 OR x1) with error 1/9 (non-equivalent to B0!).
    def make_noisy_2var(truth_fn, noise_acc: int, err: Fraction) -> dict:
        # W = 3: V_1 has 2 nodes (0=exact, 1=noise); U_2 has 3 nodes (0=x0=0, 1=x0=1, 2=noise);
        # V_3 has 3 nodes; U_4 has 2 sinks (0=rej, 1=acc).
        d0 = [(0, 1), (2, 2)]
        d1 = [
            (truth_fn(0, 0), truth_fn(0, 1)),
            (truth_fn(1, 0), truth_fn(1, 1)),
            (noise_acc, noise_acc),
        ]
        return {
            "n": 2,
            "prob_layers": [
                [{0: 1 - err, 1: err}],
                [{0: Fraction(1)}, {1: Fraction(1)}, {2: Fraction(1)}],
                [{0: Fraction(1)}, {1: Fraction(1)}],
            ],
            "det_layers": [d0, d1],
        }

    eps = Fraction(1, 9)
    B0 = make_noisy_2var(lambda a, b: a & b, 1, eps)
    B1 = make_noisy_2var(lambda a, b: a & b, 0, eps)
    B2 = make_noisy_2var(lambda a, b: a | b, 1, eps)
    assert validate_layered_bp_obdd(B0) == 3
    assert validate_layered_bp_obdd(B1) == 3
    assert validate_layered_bp_obdd(B2) == 3
    # Strictly beyond TR97-060 Corollary 5.3's 2*eps < 1/(W^2 + 2) = 1/11!
    assert 2 * eps > Fraction(1, 3 * 3 + 2)
    assert 2 * eps <= Fraction(1, 4)

    # B0 == B1 -> B0 XOR B1 must be UNSAT with error <= 2*eps = 2/9
    B_eq = cross_product_xor(B0, B1)
    assert validate_layered_bp_obdd(B_eq) <= 9
    for bits in itertools.product((0, 1), repeat=2):
        pr = eval_bp_obdd(B_eq, bits)
        assert pr <= 2 * eps
    sat_eq, _, _ = solve_bp_obdd_sat_lp(B_eq, 2 * eps)
    assert sat_eq is False

    # B0 != B2 -> B0 XOR B2 must be SAT with error <= 2*eps = 2/9
    B_neq = cross_product_xor(B0, B2)
    assert validate_layered_bp_obdd(B_neq) <= 9
    for bits in itertools.product((0, 1), repeat=2):
        pr = eval_bp_obdd(B_neq, bits)
        assert pr <= 2 * eps or pr >= 1 - 2 * eps
    sat_neq, _, _ = solve_bp_obdd_sat_lp(B_neq, 2 * eps)
    assert sat_neq is True

    print("  PASS: Corollary 1.3 equivalence check verified (W=3, 2*eps=2/9 > 1/11).")


def verify_theorem2_3sat_reduction() -> None:
    print("[4/6] Verifying Theorem 2 & Lemma 5.2 (Reed-Solomon 3-SAT reduction B_{Phi, p})...")

    # 4a. Exhaustive verification on SAT & UNSAT formulas (incl. repeated var in clause & unused var)
    test_cases = [
        # (name, n_vars, clauses, expected_sat, primes)
        (
            "sat_repeated_and_unused",
            3,  # x2 unused
            [((0, 1), (0, 0), (1, 1)), ((0, 0), (1, 1), (1, 1))],
            True,
            (3, 5, 7),
        ),
        (
            "unsat_1var_2clause",
            1,
            [((0, 1), (0, 1), (0, 1)), ((0, 0), (0, 0), (0, 0))],
            False,
            (3, 5, 7),
        ),
        (
            "sat_1clause_D1",
            2,
            [((0, 1), (1, 0), (1, 1))],
            True,
            (11,),  # b = 3, L = 3 => D = 1 => D - 1 = 0 (zero error!)
        ),
        (
            "unsat_2var_3clause",
            2,
            [
                ((0, 1), (1, 1), (1, 1)),  # x0 v x1
                ((0, 0), (1, 1), (1, 1)),  # ~x0 v x1
                ((1, 0), (1, 0), (1, 0)),  # ~x1
            ],
            False,
            (5,),
        ),
    ]

    for name, n_vars, clauses, exp_sat, primes in test_cases:
        m = len(clauses)
        lit_var = [v for cl in clauses for (v, _) in cl]
        lit_pol = [pol for cl in clauses for (_, pol) in cl]
        for p in primes:
            B, W, D = build_rs_3sat_bp_obdd(n_vars, clauses, p)
            assert W == 2 * p * p + 1
            W_reach = reachable_width(B)
            assert p <= W_reach <= W
            eps = Fraction(D - 1, p)
            found_yes = False
            for bits in itertools.product((0, 1), repeat=B["n"]):
                x = bits[:n_vars]
                y = bits[n_vars:]
                consistent = all(y[k] == x[lit_var[k]] for k in range(3 * m))
                cl_sat = all(
                    any(y[3 * j + t] == lit_pol[3 * j + t] for t in range(3))
                    for j in range(m)
                )
                pr = eval_bp_obdd(B, bits)
                if consistent and cl_sat:
                    assert pr == 1, f"{name} p={p}: valid witness got {pr}"
                    found_yes = True
                else:
                    assert pr <= eps, f"{name} p={p}: invalid input got {pr} > {eps}"
            assert found_yes == exp_sat

    # 4b. Exact integer-power check of Theorem 2 parameter bounds for rational delta = a / q in (0, 1/2)
    # Check: eps = (D - 1)/p < W^{-(1/2 - delta)} < 1/4, raised to power 2q:
    # (1) (D - 1)^{2q} * W^{q - 2a} < p^{2q}
    # (2) W^{q - 2a} > 4^{2q}
    for a, q in [(1, 4), (1, 6), (1, 8), (1, 10), (3, 10)]:
        assert 0 < 2 * a < q
        K1 = ceil_div(q, 2 * a)          # ceil(1 / (2*delta))
        K2 = ceil_div(q, q - 2 * a)      # ceil(1 / (1 - 2*delta))
        for m in (1, 2, 5, 10):
            M = max(7, int_pow(6 * m, K1), int_pow(4, K2))
            if M > 500000:
                # For large M, check the exact prime-independent lower bound p = M (Bertrand: p >= M)
                p_check = M
            else:
                p_check = next_prime(M)
            W = 2 * p_check * p_check + 1
            b = p_check.bit_length() - 1
            D = ceil_div(3 * m, b)
            # Check (1) and (2) in exact integer arithmetic!
            assert int_pow(D - 1, 2 * q) * int_pow(W, q - 2 * a) < int_pow(p_check, 2 * q)
            assert int_pow(W, q - 2 * a) > int_pow(4, 2 * q)

    print("  PASS: Theorem 2 & Lemma 5.2 verified.")


def verify_theorem3b_tightness() -> None:
    print("[5/6] Verifying Theorem 3(b) (tightness family B_RS(p, k) zero-deletion blowup)...")

    # 5a. Full Simplex LP-pruning execution on B_RS(3, 1) (W=9, eps=1/3, 2^L=4)
    #     and exact L-round Simplex midpoint check on B_RS(5, 1) (W=25, eps=1/5, 2^L=16)
    for p, k, full_run in [(3, 1, True), (5, 1, False)]:
        B, W, L = build_rs_eq_bp_obdd(p, k)
        assert W == p * p
        assert reachable_width(B) == p * p
        eps = Fraction(k, p)
        # Exhaustive check over all 2^{2L} inputs
        yes_count = 0
        for bits in itertools.product((0, 1), repeat=2 * L):
            u, v = bits[:L], bits[L:]
            pr = eval_bp_obdd(B, bits)
            if u == v:
                assert pr == 1
                yes_count += 1
            else:
                assert pr <= eps
        assert yes_count == (1 << L)

        # Exact LP-pruning run (full for (3,1), first L rounds to midpoint for (5,1))
        sat, max_s, hist = solve_bp_obdd_sat_lp(B, eps, max_rounds=None if full_run else L)
        if full_run:
            assert sat is True
        # First L rounds (t = 0 .. L-1) must retain ALL 2^{t+1} nodes (ZERO deletions!)
        for t in range(L):
            assert hist[t] == (1 << (t + 1)), f"p={p},k={k},t={t}: got {hist[t]}"
        assert hist[L - 1] == (1 << L) and max_s >= (1 << L)
        assert (1 << L) * int_pow(2, k + 1) > int_pow(p, k + 1)  # 2^L > (sqrt(W)/2)^{k+1}
        print(f"    B_RS(p={p}, k={k}): W={W}, eps={eps}, hist={hist}, |P^(L)|={hist[L-1]}=2^{L}")

    # 5b. Explicit witness & exhaustive verification for B_RS(5, 2) (W=25, eps=2/5, 2^L=64)
    p, k = 5, 2
    B, W, L = build_rs_eq_bp_obdd(p, k)
    assert W == 25 and L == 6
    assert reachable_width(B) == 25
    eps = Fraction(k, p)
    # Exhaustive check over all 2^{12} = 4096 inputs
    for bits in itertools.product((0, 1), repeat=2 * L):
        u, v = bits[:L], bits[L:]
        pr = eval_bp_obdd(B, bits)
        if u == v:
            assert pr == 1
        else:
            assert pr <= eps
    # Verify explicitly that for EVERY round t in 0..L-1 and EVERY prefix alpha in {0,1}^{t+1},
    # the suffix z_alpha = (0^{L-(t+1)}, alpha 0^{L-(t+1)}) witnesses feasibility of LP(v_alpha)
    for t in range(L):
        prefixes = list(itertools.product((0, 1), repeat=t + 1))
        pad = (0,) * (L - (t + 1))
        for alpha in prefixes:
            z_alpha = pad + alpha + pad
            for alpha_prime in prefixes:
                pr = eval_bp_obdd(B, alpha_prime + z_alpha)
                if alpha_prime == alpha:
                    assert pr == 1
                else:
                    assert pr <= eps
    assert (1 << L) * int_pow(2, k + 1) > int_pow(p, k + 1)

    print("  PASS: Theorem 3(b) verified (B_RS(3,1): 4/4, B_RS(5,1): 16/16, B_RS(5,2): 64/64 surviving nodes).")


def verify_corollary11_rational_eps_approx() -> None:
    print("[6/6] Verifying Corollary 1.1 rational approximation tilde_eps = min(C0/isqrt(W), 1/2 - d0)...")
    for C0 in (
        Fraction(1, 10),
        Fraction(7, 16),
        Fraction(1),
        Fraction(11, 10),
        Fraction(2),
        Fraction(5),
    ):
        for d0 in (Fraction(1, 10), Fraction(1, 4)):
            for W in (1, 2, 3, 4, 12, 13, 15, 16, 63, 64, 65, 77, 78, 256, 1000, 10000):
                s = math.isqrt(W)
                assert s * s <= W < (s + 1) * (s + 1)
                # Check C0 / sqrt(W) <= C0 / s < 2*C0 / sqrt(W) in exact integer squares:
                # W >= s^2 => (C0/s)^2 >= C0^2 / W; and (2s)^2 >= (s+1)^2 > W => (C0/s)^2 < 4 C0^2 / W
                assert s * s <= W and W < 4 * s * s
                tilde_eps = min(frac_div(C0, Fraction(s)), Fraction(1, 2) - d0)
                assert 0 < tilde_eps <= Fraction(1, 2) - d0
                if Fraction(W) > 64 * C0 * C0:
                    # Direct proof: 2s >= s + 1 > sqrt(W) > 8*C0 => s > 4*C0 => C0/s < 1/4
                    assert 2 * s >= s + 1
                    assert (s + 1) * (s + 1) > W
                    assert Fraction(s) > 4 * C0
                    assert frac_div(C0, Fraction(s)) < Fraction(1, 4)
                    assert tilde_eps < Fraction(1, 4)
                    # Check d <= max(1, ceil(128 * C0^2)) and piecewise R(W, tilde_eps) <= had_d <= had_d0
                    d = max(1, ceil_frac(32 * W * tilde_eps * tilde_eps))
                    d0_cap = max(1, ceil_frac(128 * C0 * C0))
                    assert d <= d0_cap
                    had_d = 2 * frac_pow(Fraction(4, 3), d) * math.comb(W + d - 1, d)
                    assert lemma33_bound(W, tilde_eps) <= had_d
                    if d0_cap <= 200:
                        had_d0 = 2 * frac_pow(Fraction(4, 3), d0_cap) * math.comb(W + d0_cap - 1, d0_cap)
                        assert had_d <= had_d0
    print("  PASS: Corollary 1.1 rational error parameter bounds verified.")


def main() -> None:
    verify_lemmas_31_32_33()
    verify_theorem1_lp_algorithm()
    verify_corollary13_equivalence()
    verify_theorem2_3sat_reduction()
    verify_theorem3b_tightness()
    verify_corollary11_rational_eps_approx()
    print("PASS: All 6 exact verification suites succeeded.")


if __name__ == "__main__":
    main()
