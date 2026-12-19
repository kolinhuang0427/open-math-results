#!/usr/bin/env python3
"""Independent clean-room zero-float verifier for Forbes-Shpilka / small-char ncABP PIT.

Written solely from `TARGET.md` and `PROOF.md`, without inspecting `verify.py`
or `notes/probe_qdiff_ncabp_f2.py`.
Uses exact integer, tuple-polynomial over F_p, and SymPy GF(p)(q) arithmetic only (zero floats).
"""

from __future__ import annotations

import sympy as sp
from sympy.polys.domains import GF


# ---------------------------------------------------------------------------
# Exact integer helpers (zero floats)
# ---------------------------------------------------------------------------

def floor_log_base(n: int, base: int) -> int:
    assert n >= 1 and base >= 2
    k = 0
    cur = 1
    while cur * base <= n:
        cur *= base
        k += 1
    return k


def ceil_log_base(n: int, base: int) -> int:
    assert n >= 1 and base >= 2
    k = 0
    cur = 1
    while cur < n:
        cur *= base
        k += 1
    return k


def prime_divisors(n: int) -> list[int]:
    divs = []
    d = 2
    rem = n
    while d * d <= rem:
        if rem % d == 0:
            divs.append(d)
            while rem % d == 0:
                rem //= d
        d += 1
    if rem > 1:
        divs.append(rem)
    return divs


# ---------------------------------------------------------------------------
# Pure F_p[y] polynomial arithmetic (coefficients low-to-high tuple)
# ---------------------------------------------------------------------------

def poly_trim(a: tuple[int, ...], p: int) -> tuple[int, ...]:
    lst = [c % p for c in a]
    while lst and lst[-1] == 0:
        lst.pop()
    return tuple(lst)


def poly_add(a: tuple[int, ...], b: tuple[int, ...], p: int) -> tuple[int, ...]:
    n = max(len(a), len(b))
    res = [((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % p for i in range(n)]
    return poly_trim(tuple(res), p)


def poly_sub(a: tuple[int, ...], b: tuple[int, ...], p: int) -> tuple[int, ...]:
    n = max(len(a), len(b))
    res = [((a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)) % p for i in range(n)]
    return poly_trim(tuple(res), p)


def poly_mul(a: tuple[int, ...], b: tuple[int, ...], p: int) -> tuple[int, ...]:
    if not a or not b:
        return ()
    res = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                res[i + j] = (res[i + j] + ai * bj) % p
    return poly_trim(tuple(res), p)


def poly_divmod(a: tuple[int, ...], b: tuple[int, ...], p: int) -> tuple[tuple[int, ...], tuple[int, ...]]:
    a = poly_trim(a, p)
    b = poly_trim(b, p)
    assert b
    if len(a) < len(b):
        return (), a
    deg_b = len(b) - 1
    inv_lc = pow(b[-1], p - 2, p)
    rem = list(a)
    quot = [0] * (len(a) - deg_b)
    for k in range(len(a) - 1, deg_b - 1, -1):
        coeff = rem[k] % p
        if coeff != 0:
            factor = (coeff * inv_lc) % p
            quot[k - deg_b] = factor
            for j in range(deg_b + 1):
                rem[k - deg_b + j] = (rem[k - deg_b + j] - factor * b[j]) % p
    return poly_trim(tuple(quot), p), poly_trim(tuple(rem), p)


def poly_gcd(a: tuple[int, ...], b: tuple[int, ...], p: int) -> tuple[int, ...]:
    a = poly_trim(a, p)
    b = poly_trim(b, p)
    while b:
        _, r = poly_divmod(a, b, p)
        a, b = b, r
    if a:
        inv_lc = pow(a[-1], p - 2, p)
        a = tuple((c * inv_lc) % p for c in a)
    return a


def poly_powmod(base: tuple[int, ...], exp: int, mod: tuple[int, ...], p: int) -> tuple[int, ...]:
    res: tuple[int, ...] = (1,)
    cur = poly_divmod(base, mod, p)[1]
    e = exp
    while e > 0:
        if e & 1:
            res = poly_divmod(poly_mul(res, cur, p), mod, p)[1]
        e >>= 1
        if e > 0:
            cur = poly_divmod(poly_mul(cur, cur, p), mod, p)[1]
    return res


def poly_invmod(a: tuple[int, ...], mod: tuple[int, ...], p: int) -> tuple[int, ...]:
    r0, r1 = poly_trim(mod, p), poly_divmod(a, mod, p)[1]
    t0, t1 = (), (1,)
    while r1:
        q, r2 = poly_divmod(r0, r1, p)
        t2 = poly_sub(t0, poly_mul(q, t1, p), p)
        r0, r1 = r1, r2
        t0, t1 = t1, t2
    assert len(r0) == 1
    inv_c = pow(r0[0], p - 2, p)
    return tuple((c * inv_c) % p for c in t0)


def rabin_irreducible(E: tuple[int, ...], p: int) -> bool:
    e = len(E) - 1
    assert e >= 1 and E[-1] == 1
    if e == 1:
        return True
    y_poly = (0, 1)
    # Check y^{p^e} == y mod E
    yp = y_poly
    for _ in range(e):
        yp = poly_powmod(yp, p, E, p)
    if yp != y_poly:
        return False
    for ell in prime_divisors(e):
        yk = y_poly
        for _ in range(e // ell):
            yk = poly_powmod(yk, p, E, p)
        g = poly_gcd(poly_sub(yk, y_poly, p), E, p)
        if g != (1,):
            return False
    return True


def find_irreducible_poly(p: int, e: int) -> tuple[int, ...]:
    if e == 1:
        return (0, 1)
    # Scan monic degree-e polynomials over F_p in lexicographic order
    total = p**e
    for code in range(total):
        coeffs = []
        tmp = code
        for _ in range(e):
            coeffs.append(tmp % p)
            tmp //= p
        coeffs.append(1)
        E = tuple(coeffs)
        if rabin_irreducible(E, p):
            return E
    raise AssertionError("No irreducible polynomial found")


# ---------------------------------------------------------------------------
# Theorem 1 construction (E, Q_valid, T_tilde, T_hat, regular rep rho)
# ---------------------------------------------------------------------------

def theorem1_params(p: int, m: int, S: int) -> tuple[int, int, int, int, int]:
    assert m >= 1 and S >= 1
    B = m * (S * (S - 1) // 2) + 1
    d_a = 0 if m == 1 else floor_log_base(m - 1, p) + 1
    D_q = ((B - 1) * (B - 2) // 2) + d_a * (B - 1)
    M_bad = (B * (B - 1) // 2) + D_q + 1
    e = max(1, ceil_log_base(M_bad + 1, p))
    return B, d_a, D_q, M_bad, e


def base_p_tag(i_1based: int, d_a: int, p: int) -> tuple[int, ...]:
    """a_i(q) = 1 + sum_{j=0}^{d_a-1} d_j(i-1) q^{j+1}."""
    if d_a == 0:
        return (1,)
    val = i_1based - 1
    coeffs = [1]
    for _ in range(d_a):
        coeffs.append(val % p)
        val //= p
    assert val == 0
    return poly_trim(tuple(coeffs), p)


def eval_poly_in_ext(poly_q: tuple[int, ...], q0: tuple[int, ...], E: tuple[int, ...], p: int) -> tuple[int, ...]:
    acc: tuple[int, ...] = ()
    for coeff in reversed(poly_q):
        acc = poly_divmod(poly_mul(acc, q0, p), E, p)[1]
        if coeff % p != 0:
            acc = poly_add(acc, (coeff % p,), p)
    return acc


def regular_rep_matrix(alpha: tuple[int, ...], E: tuple[int, ...], p: int) -> list[list[int]]:
    """e x e matrix rho(alpha) over F_p in basis (1, y, ..., y^{e-1})."""
    e = len(E) - 1
    mat = [[0] * e for _ in range(e)]
    cur = poly_divmod(alpha, E, p)[1]
    for k in range(e):
        for j in range(min(len(cur), e)):
            mat[j][k] = cur[j] % p
        if k + 1 < e:
            cur = poly_divmod(poly_mul(cur, (0, 1), p), E, p)[1]
    return mat


def construct_hitting_set(
    p: int, m: int, S: int
) -> tuple[tuple[int, ...], list[tuple[int, ...]], list[list[list[list[int]]]], list[list[list[list[int]]]], tuple[int, int, int, int, int]]:
    B, d_a, D_q, M_bad, e = theorem1_params(p, m, S)
    E = find_irreducible_poly(p, e)

    # Find D_q + 1 elements q0 in E^\times avoiding roots of Delta_{B-1}(q)
    Q_valid: list[tuple[int, ...]] = []
    # Enumerate nonzero elements of E = F_p[y]/(E(y))
    limit = p**e
    for code in range(1, limit):
        coeffs = []
        tmp = code
        for _ in range(e):
            coeffs.append(tmp % p)
            tmp //= p
        q0 = poly_trim(tuple(coeffs), p)
        if not q0:
            continue
        ok = True
        pow_q = (1,)
        for r in range(1, B):
            pow_q = poly_divmod(poly_mul(pow_q, q0, p), E, p)[1]
            if pow_q == (1,):
                ok = False
                break
        if ok:
            Q_valid.append(q0)
            if len(Q_valid) == D_q + 1:
                break
    assert len(Q_valid) == D_q + 1

    tags = [base_p_tag(i + 1, d_a, p) for i in range(m)]
    H_ext: list[list[list[list[tuple[int, ...]]]]] = []
    H_fp: list[list[list[list[int]]]] = []

    for q0 in Q_valid:
        # Compute powers of q0 and (q0^r - 1)^{-1}
        q0_r = (1,)
        denom_invs: list[tuple[int, ...] | None] = [None] * B
        for r in range(1, B):
            q0_r = poly_divmod(poly_mul(q0_r, q0, p), E, p)[1]
            denom_invs[r] = poly_invmod(poly_sub(q0_r, (1,), p), E, p)

        a_vals = [eval_poly_in_ext(tags[i], q0, E, p) for i in range(m)]
        mats_E: list[list[list[tuple[int, ...]]]] = []
        mats_Fp: list[list[list[int]]] = []
        for i in range(m):
            # Powers a_i^d for d=1..B-1
            ai_pows: list[tuple[int, ...]] = [(1,)]
            for d in range(1, B):
                ai_pows.append(poly_divmod(poly_mul(ai_pows[-1], a_vals[i], p), E, p)[1])

            T_tilde: list[list[tuple[int, ...]]] = [[() for _ in range(B)] for _ in range(B)]
            T_hat = [[0] * (B * e) for _ in range(B * e)]
            for r in range(1, B):
                d_inv = denom_invs[r]
                assert d_inv is not None
                for k in range(r):
                    entry = poly_divmod(poly_mul(ai_pows[r - k], d_inv, p), E, p)[1]
                    T_tilde[r][k] = entry
                    blk = regular_rep_matrix(entry, E, p)
                    for br in range(e):
                        for bc in range(e):
                            T_hat[r * e + br][k * e + bc] = blk[br][bc]
            # Verify strict lower-triangularity of T_tilde and T_hat
            for rr in range(B):
                for cc in range(rr, B):
                    assert T_tilde[rr][cc] == ()
            for rr in range(B * e):
                for cc in range(rr, B * e):
                    assert T_hat[rr][cc] == 0
            mats_E.append(T_tilde)
            mats_Fp.append(T_hat)
        H_ext.append(mats_E)
        H_fp.append(mats_Fp)

    return E, Q_valid, H_ext, H_fp, (B, d_a, D_q, M_bad, e)


# ---------------------------------------------------------------------------
# General acyclic affine ncABP representation & evaluation (over F_p or F_{p^d})
# ---------------------------------------------------------------------------

def mat_mul_mod(A: list[list[int]], B_mat: list[list[int]], p: int) -> list[list[int]]:
    n = len(A)
    k_len = len(B_mat)
    m_col = len(B_mat[0])
    out = [[0] * m_col for _ in range(n)]
    for i in range(n):
        for k in range(k_len):
            aik = A[i][k] % p
            if aik:
                for j in range(m_col):
                    out[i][j] = (out[i][j] + aik * B_mat[k][j]) % p
    return out


def eval_ncabp_fp(
    S: int,
    src: int,
    snk: int,
    edges: list[tuple[int, int, int, list[int]]],
    mats: list[list[list[int]]],
    p: int,
) -> list[list[int]]:
    """Evaluate general acyclic affine ncABP on matrix tuple over F_p.
    edges: list of (u, v, c0, [c1, ..., cm]) representing label c0 + sum c_i x_i.
    Works in DP topological order over vertices; handles arbitrary DAGs, parallel edges, constant edges.
    """
    R = len(mats[0])
    I_R = [[1 if i == j else 0 for j in range(R)] for i in range(R)]

    # Topological order of DAG
    adj: list[list[tuple[int, int, list[int]]]] = [[] for _ in range(S)]
    indeg = [0] * S
    for u, v, c0, cs in edges:
        adj[u].append((v, c0 % p, [c % p for c in cs]))
        indeg[v] += 1
    q = [u for u in range(S) if indeg[u] == 0]
    topo = []
    idx = 0
    while idx < len(q):
        u = q[idx]
        idx += 1
        topo.append(u)
        for v, _, _ in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)
    assert len(topo) == S, "ABP must be acyclic!"

    dp = [[[0] * R for _ in range(R)] for _ in range(S)]
    dp[src] = I_R
    for u in topo:
        du = dp[u]
        if all(all(x == 0 for x in row) for row in du):
            continue
        for v, c0, cs in adj[u]:
            # Build edge matrix L = c0*I + sum c_i * mats[i]
            L_mat = [[(c0 if r == c else 0) for c in range(R)] for r in range(R)]
            for ci, M_i in zip(cs, mats):
                if ci:
                    for r in range(R):
                        for c in range(R):
                            L_mat[r][c] = (L_mat[r][c] + ci * M_i[r][c]) % p
            prod = mat_mul_mod(du, L_mat, p)
            dv = dp[v]
            for r in range(R):
                for c in range(R):
                    dv[r][c] = (dv[r][c] + prod[r][c]) % p
    return dp[snk]


def eval_ncabp_ext(
    S: int,
    src: int,
    snk: int,
    edges: list[tuple[int, int, tuple[int, ...], list[tuple[int, ...]]]],
    mats: list[list[list[int]]],
    E_coeff: tuple[int, ...],
    p: int,
) -> list[list[tuple[int, ...]]]:
    """Evaluate ncABP with coefficients in F_{p^d} = F_p[z]/(E_coeff(z)) on F_p-matrices!"""
    R = len(mats[0])
    adj: list[list[tuple[int, tuple[int, ...], list[tuple[int, ...]]]]] = [[] for _ in range(S)]
    indeg = [0] * S
    for u, v, c0, cs in edges:
        adj[u].append((v, poly_divmod(c0, E_coeff, p)[1], [poly_divmod(c, E_coeff, p)[1] for c in cs]))
        indeg[v] += 1
    q = [u for u in range(S) if indeg[u] == 0]
    topo = []
    idx = 0
    while idx < len(q):
        u = q[idx]
        idx += 1
        topo.append(u)
        for v, _, _ in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)
    assert len(topo) == S

    dp: list[list[list[tuple[int, ...]]]] = [[[() for _ in range(R)] for _ in range(R)] for _ in range(S)]
    for i in range(R):
        dp[src][i][i] = (1,)

    for u in topo:
        du = dp[u]
        for v, c0, cs in adj[u]:
            L_mat: list[list[tuple[int, ...]]] = [[() for _ in range(R)] for _ in range(R)]
            if c0:
                for i in range(R):
                    L_mat[i][i] = c0
            for ci, M_i in zip(cs, mats):
                if ci:
                    for r in range(R):
                        for c in range(R):
                            m_rc = M_i[r][c] % p
                            if m_rc:
                                term = tuple((coeff * m_rc) % p for coeff in ci)
                                L_mat[r][c] = poly_add(L_mat[r][c], poly_trim(term, p), p)
            # Matrix multiply du * L_mat over F_{p^d}
            for r in range(R):
                for k in range(R):
                    dk = du[r][k]
                    if not dk:
                        continue
                    for c in range(R):
                        lc = L_mat[k][c]
                        if lc:
                            prod = poly_divmod(poly_mul(dk, lc, p), E_coeff, p)[1]
                            dp[v][r][c] = poly_add(dp[v][r][c], prod, p)
    return dp[snk]


def exact_nc_polynomial_from_abp(
    S: int,
    src: int,
    snk: int,
    edges: list[tuple[int, int, int, list[int]]],
    p: int,
) -> dict[tuple[int, ...], int]:
    """Exact noncommutative word expansion over F_p (ground-truth zero check)."""
    adj: list[list[tuple[int, int, list[int]]]] = [[] for _ in range(S)]
    indeg = [0] * S
    for u, v, c0, cs in edges:
        adj[u].append((v, c0 % p, [c % p for c in cs]))
        indeg[v] += 1
    q = [u for u in range(S) if indeg[u] == 0]
    topo = []
    idx = 0
    while idx < len(q):
        u = q[idx]
        idx += 1
        topo.append(u)
        for v, _, _ in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)
    assert len(topo) == S

    dp: list[dict[tuple[int, ...], int]] = [{} for _ in range(S)]
    dp[src][()] = 1
    for u in topo:
        if not dp[u]:
            continue
        for v, c0, cs in adj[u]:
            if c0 != 0:
                for w, val in dp[u].items():
                    nv = (dp[v].get(w, 0) + val * c0) % p
                    if nv:
                        dp[v][w] = nv
                    elif w in dp[v]:
                        del dp[v][w]
            for i_var, ci in enumerate(cs):
                if ci != 0:
                    for w, val in dp[u].items():
                        nw = w + (i_var,)
                        nv = (dp[v].get(nw, 0) + val * ci) % p
                        if nv:
                            dp[v][nw] = nv
                        elif nw in dp[v]:
                            del dp[v][nw]
    return dp[snk]


# ---------------------------------------------------------------------------
# Independent verification of symbolic q-difference lemmas (Lemmas 4, 5, 6, 7, Prop 8, Lemma 9, Lemma 10)
# ---------------------------------------------------------------------------

def check_symbolic_q_lemmas() -> None:
    q, t = sp.symbols("q t")
    for p, m in [(2, 2), (3, 3)]:
        dom = GF(p)
        # Work with rational functions in q over GF(p) via SymPy Poly / rational expressions mod p
        # Build truncated power series up to degree B-1 for S=3
        S = 3
        B = m * (S * (S - 1) // 2) + 1
        d_a = floor_log_base(m - 1, p) + 1
        tags = [base_p_tag(i + 1, d_a, p) for i in range(m)]
        a_exprs = [sum(sp.Integer(c) * q**k for k, c in enumerate(tag)) for tag in tags]

        # Build b_i(t) mod t^B = sum_{r=1}^{B-1} a_i^r t^r
        # And truncated operators T_i on polynomials of degree < B in F_p(q)[t]/(t^B)
        # Using SymPy Poly in q over GF(p) -> fractions in q over GF(p) via exact rational expressions
        K_field = sp.GF(p).frac_field(q)

        def to_K(expr: sp.Expr):
            return K_field.from_sympy(expr)

        a_K = [to_K(ae) for ae in a_exprs]
        q_K = to_K(q)

        def apply_Ti(vec: list) -> list:
            out = [K_field.zero] * B
            for r in range(1, B):
                denom = q_K**r - K_field.one
                acc = K_field.zero
                for k in range(r):
                    acc += (a_K[i_idx] ** (r - k)) * vec[k]
                out[r] = acc / denom
            return out

        # Check intertwining sigma_q(I_{x_i w}) == I_{x_i w} + b_i(t) I_w mod t^B
        def sigma_q_series(vec: list) -> list:
            return [vec[r] * (q_K**r) for r in range(B)]

        def mul_series(u: list, v: list) -> list:
            res = [K_field.zero] * B
            for r in range(B):
                acc = K_field.zero
                for k in range(r + 1):
                    acc += u[k] * v[r - k]
                res[r] = acc
            return res

        b_series = []
        for i_idx in range(m):
            bs = [K_field.zero] + [a_K[i_idx] ** r for r in range(1, B)]
            b_series.append(bs)

        # Check I_w for all words up to length 3
        e0 = [K_field.one] + [K_field.zero] * (B - 1)
        I_map: dict[tuple[int, ...], list] = {(): e0}
        words_to_check = [()]
        for length in range(1, 4):
            nxt_words = []
            for w in words_to_check:
                if len(w) == length - 1:
                    for i_idx in range(m):
                        nw = (i_idx,) + w
                        # Compute T_{i_idx}(I_w)
                        out = [K_field.zero] * B
                        for r in range(1, B):
                            denom = q_K**r - K_field.one
                            acc = K_field.zero
                            for k in range(r):
                                acc += (a_K[i_idx] ** (r - k)) * I_map[w][k]
                            out[r] = acc / denom
                        I_map[nw] = out
                        # Verify intertwining: sigma_q(I_{x_i w}) == I_{x_i w} + b_i * I_w mod t^B
                        lhs = sigma_q_series(out)
                        rhs_term = mul_series(b_series[i_idx], I_map[w])
                        rhs = [out[r] + rhs_term[r] for r in range(B)]
                        assert lhs == rhs
                        nxt_words.append(nw)
            words_to_check.extend(nxt_words)

        # Check Lemma 7, Prop 8 (Casoratian factorization Z(qt) = B(t) Z(t) mod t^B) on f = [x_0, x_1]
        # f = x_0 x_1 - x_1 x_0
        # Left derivatives: f (deg 2), x_1 (deg 1), -x_0 (deg 1), 1 (deg 0) -> r = 4?
        # Wait: V_R = span{x_0 x_1 - x_1 x_0, x_1, -x_0, 1} has dim r = 4!
        # Wait: for S=4, B = m * 6 + 1; for S=3, [x_0, x_1] requires 4 vertices if unmerged?
        # Actually f = x_0 x_1 + (p-1) x_1 x_0 can be computed by a 4-vertex ABP, and let's check
        # f = x_0^2 over F_2 (computable by S=3): V_R = span{x_0^2, x_0, 1}, r=3!
        if p == 2:
            # Test f = x_0^2 (S=3, r=3): g_1 = x_0^2, g_2 = x_0, g_3 = 1
            # N_0 = [[0,1,0],[0,0,1],[0,0,0]], N_1 = 0, c = [0, 0, 1]^T
            r_dim = 3
            N0 = [[K_field.zero, K_field.one, K_field.zero],
                  [K_field.zero, K_field.zero, K_field.one],
                  [K_field.zero, K_field.zero, K_field.zero]]
            N_mats = [N0] + [[[K_field.zero] * r_dim for _ in range(r_dim)] for _ in range(m - 1)]
            # Z(t) = I + I_{x0} N_0 + I_{x0 x0} N_0^2
            Z = [[e0 if a == b else [K_field.zero] * B for b in range(r_dim)] for a in range(r_dim)]
            Z[0][1] = I_map[(0,)]
            Z[1][2] = I_map[(0,)]
            Z[0][2] = I_map[(0, 0)]
            # Verify sigma_q(Z) == B(t) * Z mod t^B
            # B(t) = I + b_0(t) N_0
            for a in range(r_dim):
                for b_col in range(r_dim):
                    lhs_ab = sigma_q_series(Z[a][b_col])
                    rhs_ab = list(Z[a][b_col])
                    for c_mid in range(r_dim):
                        if N0[a][c_mid] != K_field.zero:
                            prod = mul_series(b_series[0], Z[c_mid][b_col])
                            rhs_ab = [rhs_ab[k] + N0[a][c_mid] * prod[k] for k in range(B)]
                    assert lhs_ab == rhs_ab
            # Verify Psi(x_0^2) != 0 mod t^B and numerator degree <= D_q
            psi_f = I_map[(0, 0)]
            assert any(coef != K_field.zero for coef in psi_f)
            # Check Lemma 9 denominator cancellation and q-degree
            delta = K_field.one
            for r in range(1, B):
                delta = delta * (q_K**r - K_field.one)
                nr = delta * psi_f[r]
                # nr must be a polynomial in q (denominator 1) of degree <= r*(r-1)//2 + d_a*r
                nr_sym = sp.Poly(K_field.to_sympy(nr), q, modulus=p)
                assert nr_sym.degree() <= r * (r - 1) // 2 + d_a * r


def check_lemma10_intertwining() -> None:
    """Verify Lemma 10: V_phi * rho(M) == phi(M) * V_phi over F_{2^e}."""
    p, m, S = 2, 2, 3
    E, Q_valid, H_ext, H_fp, (B, d_a, D_q, M_bad, e) = construct_hitting_set(p, m, S)
    # Here phi = id_E over E = F_2[y]/(E(y)), so phi(y) = y
    y_elem = (0, 1)
    v_phi = [(1,)]
    for k in range(1, e):
        v_phi.append(poly_divmod(poly_mul(v_phi[-1], y_elem, p), E, p)[1])

    M_tilde = H_ext[0][0]
    M_hat = H_fp[0][0]
    # V_phi is B x (Be)
    V_phi = [[() for _ in range(B * e)] for _ in range(B)]
    for r in range(B):
        for c in range(e):
            V_phi[r][r * e + c] = v_phi[c]

    # Compute V_phi * M_hat
    lhs = [[() for _ in range(B * e)] for _ in range(B)]
    for r in range(B):
        for c in range(B * e):
            acc: tuple[int, ...] = ()
            for k in range(B * e):
                if V_phi[r][k] and M_hat[k][c]:
                    term = tuple((coeff * M_hat[k][c]) % p for coeff in V_phi[r][k])
                    acc = poly_add(acc, poly_trim(term, p), p)
            lhs[r][c] = acc

    # Compute M_tilde * V_phi
    rhs = [[() for _ in range(B * e)] for _ in range(B)]
    for r in range(B):
        for c in range(B * e):
            acc2: tuple[int, ...] = ()
            for k in range(B):
                if M_tilde[r][k] and V_phi[k][c]:
                    prod = poly_divmod(poly_mul(M_tilde[r][k], V_phi[k][c], p), E, p)[1]
                    acc2 = poly_add(acc2, prod, p)
            rhs[r][c] = acc2

    assert lhs == rhs


# ---------------------------------------------------------------------------
# End-to-end tests on Lu mod-2 failure, commutators, extension fields, LCG ABPs
# ---------------------------------------------------------------------------

def build_block_diagonal_tuple(H_fp: list[list[list[list[int]]]], m: int) -> list[list[list[int]]]:
    num_pts = len(H_fp)
    order = len(H_fp[0][0])
    R = num_pts * order
    T_big = [[[0] * R for _ in range(R)] for _ in range(m)]
    for idx_pt, mats in enumerate(H_fp):
        off = idx_pt * order
        for i in range(m):
            mat = mats[i]
            for r in range(order):
                for c in range(order):
                    T_big[i][off + r][off + c] = mat[r][c]
    return T_big


def hits_polynomial_fp(
    S: int,
    src: int,
    snk: int,
    edges: list[tuple[int, int, int, list[int]]],
    H_fp: list[list[list[list[int]]]],
    p: int,
) -> bool:
    for mats in H_fp:
        res = eval_ncabp_fp(S, src, snk, edges, mats, p)
        if any(any(x % p != 0 for x in row) for row in res):
            return True
    return False


def main() -> None:
    check_symbolic_q_lemmas()
    check_lemma10_intertwining()

    # 1. Corner case S = 1 (nonzero and zero constants)
    for p in (2, 3):
        _, _, _, H_fp1, params1 = construct_hitting_set(p, 2, 1)
        assert params1[0] == 1 and params1[4] == 1
        assert hits_polynomial_fp(1, 0, 0, [], H_fp1, p) is True  # empty path = 1

    # 2. Lu arXiv:2610.37677v1 §6.1 explicit mod-2 failure: f = x_1^2 at (m=2, S=3)
    _, _, _, H_fp_23, params_23 = construct_hitting_set(2, 2, 3)
    assert params_23 == (7, 1, 21, 43, 6)  # B=7, d_a=1, D_q=21, M_bad=43, e=6, Be=42
    abp_x1sq = [(0, 1, 0, [1, 0]), (1, 2, 0, [1, 0])]
    assert hits_polynomial_fp(3, 0, 2, abp_x1sq, H_fp_23, 2) is True
    T_big_23 = build_block_diagonal_tuple(H_fp_23, 2)
    assert len(T_big_23[0]) == 22 * 42 == 924
    res_big = eval_ncabp_fp(3, 0, 2, abp_x1sq, T_big_23, 2)
    assert any(any(x != 0 for x in row) for row in res_big)

    # 3. Noncommutative commutator [x1, x2] = x1*x2 - x2*x1 (S=4) over F_2 and F_3,
    #    plus identically zero ABP (x1*x2 - x2*x1) - (x1*x2 - x2*x1)
    for p in (2, 3):
        _, _, _, H_fp_comm, _ = construct_hitting_set(p, 2, 4)
        edges_comm = [
            (0, 1, 0, [1, 0]), (1, 3, 0, [0, 1]),
            (0, 2, 0, [0, 1]), (2, 3, 0, [p - 1, 0]),
        ]
        assert exact_nc_polynomial_from_abp(4, 0, 3, edges_comm, p) == {(0, 1): 1, (1, 0): p - 1}
        assert hits_polynomial_fp(4, 0, 3, edges_comm, H_fp_comm, p) is True

        # Identically zero cancellation: 1*(x1 x2) + (p-1)*(x1 x2)
        edges_zero = [
            (0, 1, 0, [1, 0]), (1, 3, 0, [0, 1]),
            (0, 2, 0, [p - 1, 0]), (2, 3, 0, [0, 1]),
        ]
        assert exact_nc_polynomial_from_abp(4, 0, 3, edges_zero, p) == {}
        assert hits_polynomial_fp(4, 0, 3, edges_zero, H_fp_comm, p) is False

    # 4. Extension-field coefficients F_8 (p=2, [F_8:F_2]=3) and F_9 (p=3, [F_9:F_3]=2)
    #    evaluated on prime-field F_p matrices!
    E_f8 = (1, 1, 0, 1)  # z^3 + z + 1 over F_2
    assert rabin_irreducible(E_f8, 2)
    # f(x1, x2) = z*x1*x2 + (z^2+1)*x2*x1 + x1 + z (non-homogeneous over F_8)
    edges_f8 = [
        (0, 1, (), [(0, 1), ()]),
        (1, 3, (), [(), (1,)]),
        (0, 2, (), [(), (1, 0, 1)]),
        (2, 3, (), [(1,), ()]),
        (0, 3, (0, 1), [(1,), ()]),
    ]
    _, _, _, H_fp_24, _ = construct_hitting_set(2, 2, 4)
    hit_f8 = False
    for mats in H_fp_24:
        out = eval_ncabp_ext(4, 0, 3, edges_f8, mats, E_f8, 2)
        if any(any(cell != () for cell in row) for row in out):
            hit_f8 = True
            break
    assert hit_f8

    E_f9 = (1, 0, 1)  # z^2 + 1 over F_3
    assert rabin_irreducible(E_f9, 3)
    _, _, _, H_fp_34, _ = construct_hitting_set(3, 2, 4)
    edges_f9 = [
        (0, 1, (), [(0, 1), ()]),
        (1, 3, (), [(), (1,)]),
        (0, 2, (), [(), (2, 1)]),
        (2, 3, (), [(1,), ()]),
    ]
    hit_f9 = False
    for mats in H_fp_34:
        out = eval_ncabp_ext(4, 0, 3, edges_f9, mats, E_f9, 3)
        if any(any(cell != () for cell in row) for row in out):
            hit_f9 = True
            break
    assert hit_f9

    # 5. Multi-variable m=3 over F_2 (d_a = 2) and m=5 over F_2 (d_a = 3, S=2 -> B=6)
    _, _, _, H_fp_33, params_33 = construct_hitting_set(2, 3, 3)
    assert params_33[1] == 2
    edges_m3 = [(0, 1, 0, [0, 1, 0]), (1, 2, 1, [0, 0, 1])]  # x2 * (1 + x3) = x2 + x2 x3
    assert hits_polynomial_fp(3, 0, 2, edges_m3, H_fp_33, 2) is True

    _, _, _, H_fp_52, params_52 = construct_hitting_set(2, 5, 2)
    assert params_52[1] == 3
    edges_m5 = [(0, 1, 0, [0, 0, 0, 0, 1])]  # x5
    assert hits_polynomial_fp(2, 0, 1, edges_m5, H_fp_52, 2) is True

    # 6. Large-prime regime e = 1 (p = 47, m = 2, S = 3 => M_bad = 43 < 47)
    E_47, Q_47, _, H_fp_47, params_47 = construct_hitting_set(47, 2, 3)
    assert params_47 == (7, 1, 21, 43, 1)
    assert E_47 == (0, 1) and len(Q_47) == 22
    assert hits_polynomial_fp(3, 0, 2, [(0, 1, 0, [1, 0]), (1, 2, 0, [1, 0])], H_fp_47, 47) is True
    assert hits_polynomial_fp(3, 0, 2, [(0, 1, 0, [1, 0]), (1, 2, 0, [0, 0])], H_fp_47, 47) is False

    # 7. Deterministic LCG random non-layered affine ABPs (60 over F_2 with m=2,S=3; 30 over F_3 with m=2,S=3)
    seed = 20261218
    def next_int(mod: int) -> int:
        nonlocal seed
        seed = (seed * 6364136223846793005 + 1442695040888963407) & ((1 << 64) - 1)
        return seed % mod

    _, _, _, H_fp_f3, _ = construct_hitting_set(3, 2, 3)
    nonzero_cnt = 0
    zero_cnt = 0
    for p, H_fp, trials in [(2, H_fp_23, 60), (3, H_fp_f3, 30)]:
        for _ in range(trials):
            edges_r: list[tuple[int, int, int, list[int]]] = []
            for u in range(3):
                for v in range(u + 1, 3):
                    if next_int(3) != 0:
                        c0 = next_int(p)
                        cs = [next_int(p), next_int(p)]
                        edges_r.append((u, v, c0, cs))
            poly_exact = exact_nc_polynomial_from_abp(3, 0, 2, edges_r, p)
            is_nz = len(poly_exact) > 0
            hit_nz = hits_polynomial_fp(3, 0, 2, edges_r, H_fp, p)
            assert is_nz == hit_nz, f"Mismatch p={p}: is_nz={is_nz}, hit_nz={hit_nz}"
            if is_nz:
                nonzero_cnt += 1
            else:
                zero_cnt += 1
    assert nonzero_cnt > 0 and zero_cnt > 0

    print(f"PASS: clean-room exact small-char ncABP PIT verification passed (nz={nonzero_cnt}, z={zero_cnt}, Lemmas 4-10 + Theorem 1 + Lu mod-2 + F_8/F_9 + p=47).")


if __name__ == "__main__":
    main()
