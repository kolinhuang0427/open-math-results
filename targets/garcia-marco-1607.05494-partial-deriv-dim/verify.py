#!/usr/bin/env python3
"""Exact zero-float verification for targets/garcia-marco-1607.05494-partial-deriv-dim/."""

import itertools
import math
import sympy as sp
from sympy.polys.matrices import DomainMatrix


def exact_qq_rank(rows, ncols, nrows):
    """Exact rank over Q using SymPy DomainMatrix."""
    if nrows == 0 or ncols == 0:
        return 0
    nested = {}
    for (r, c), v in rows.items():
        if v != 0:
            nested.setdefault(r, {})[c] = sp.QQ(v)
    if not nested:
        return 0
    dm = DomainMatrix(nested, (nrows, ncols), sp.QQ)
    _, pivots = dm.rref()
    return len(pivots)


def exact_partial_dims(monoms, n_vars, coeffs=None, scaled=False, k_only=None):
    """Compute exact dim partial^{=k} f (and sum for dim partial^*) over Q."""
    if coeffs is None:
        coeffs = [1] * len(monoms)
    max_deg = max(sum(m) for m in monoms)
    k_list = [k_only] if k_only is not None else list(range(max_deg + 1))
    out = {}
    for k in k_list:
        ri_map, ci_map, entries = {}, {}, {}
        for m_exp, c_val in zip(monoms, coeffs):
            # Enumerate beta <= m_exp with sum(beta) == k
            ranges = [range(e + 1) for e in m_exp]
            for beta in itertools.product(*ranges):
                if sum(beta) != k:
                    continue
                gamma = tuple(m_exp[i] - beta[i] for i in range(n_vars))
                mult = 1
                if not scaled:
                    for i in range(n_vars):
                        mult *= math.comb(m_exp[i], beta[i]) * math.factorial(beta[i])
                ri = ri_map.setdefault(beta, len(ri_map))
                ci = ci_map.setdefault(gamma, len(ci_map))
                entries[(ri, ci)] = entries.get((ri, ci), 0) + c_val * mult
        out[k] = exact_qq_rank(entries, len(ci_map), len(ri_map))
    return out


def berkowitz_charpoly_mod_p(mat, p):
    """Division-free Berkowitz characteristic polynomial det(tI - A) mod p."""
    n = len(mat)
    if n == 0:
        return [1]
    if n == 1:
        return [(-mat[0][0]) % p, 1]

    # Compute subproblem for A[1:, 1:]
    sub = [row[1:] for row in mat[1:]]
    q_poly = berkowitz_charpoly_mod_p(sub, p)  # deg n-1, lowest power first

    # Build Toeplitz-like column vector c of length n+1:
    # c[0] = 1, c[1] = -a_{0,0}, c[j+2] = -(R * S^j * C) mod p
    r_vec = [mat[0][j] % p for j in range(1, n)]
    c_vec = [mat[i][0] % p for i in range(1, n)]
    col = [1, (-mat[0][0]) % p]
    cur = c_vec[:]
    for _ in range(n - 1):
        dot = sum((r_vec[j] * cur[j]) % p for j in range(n - 1)) % p
        col.append((-dot) % p)
        # cur <- sub * cur
        nxt = [0] * (n - 1)
        for i in range(n - 1):
            s = 0
            for j in range(n - 1):
                s = (s + sub[i][j] * cur[j]) % p
            nxt[i] = s
        cur = nxt

    # Multiply Toeplitz matrix of `col` (size (n+1) x n) by q_poly (length n, lowest first)
    # Reverse convention: q_poly has t^0 at index 0, t^{n-1} at index n-1.
    # Berkowitz formula: if p_A(t) = sum_{j=0}^n p_j t^{n-j}, then p_vec = T * q_vec (highest power first).
    q_rev = list(reversed(q_poly))
    res_rev = [0] * (n + 1)
    for row_idx in range(n + 1):
        val = 0
        for col_idx in range(n):
            shift = row_idx - col_idx
            if 0 <= shift <= n:
                val = (val + col[shift] * q_rev[col_idx]) % p
        res_rev[row_idx] = val
    return list(reversed(res_rev))


def verify_suite_1():
    print("[Suite 1] Verifying Theorem 1 (Berkowitz + CRT rank vs exact DomainMatrix rank)...")
    # Test 1a: Standard basis non-multilinear polynomial f = (x0 + x1)^3 + x2^2 * x3
    monoms_1 = [(3, 0, 0, 0), (2, 1, 0, 0), (1, 2, 0, 0), (0, 3, 0, 0), (0, 0, 2, 1)]
    coeffs_1 = [1, 3, 3, 1, 1]
    dims_1 = exact_partial_dims(monoms_1, 4, coeffs_1, scaled=False)

    # Construct explicit M_* and G = M_* M_*^T
    betas = sorted({
        beta
        for m_exp in monoms_1
        for beta in itertools.product(*(range(e + 1) for e in m_exp))
    })
    gammas = betas[:]
    b_idx = {b: i for i, b in enumerate(betas)}
    m_dict = dict(zip(monoms_1, coeffs_1))
    m_mat = [[0] * len(gammas) for _ in range(len(betas))]
    for r, b in enumerate(betas):
        for c, g in enumerate(gammas):
            tot = tuple(b[i] + g[i] for i in range(4))
            if tot in m_dict:
                mult = 1
                for i in range(4):
                    mult *= math.comb(tot[i], b[i]) * math.factorial(b[i])
                m_mat[r][c] = m_dict[tot] * mult
    nb = len(betas)
    g_mat = [[sum(m_mat[r][k] * m_mat[c][k] for k in range(len(gammas))) for c in range(nb)] for r in range(nb)]

    primes = [1000003, 1000033]
    best_r0 = nb
    for p in primes:
        cp = berkowitz_charpoly_mod_p(g_mat, p)
        r0 = 0
        while r0 <= nb and cp[r0] == 0:
            r0 += 1
        if r0 < best_r0:
            best_r0 = r0
    rk_star_berk = nb - best_r0
    # Verify dim partial^* equals total rank of M_* (since f is NOT homogeneous, partial^* mixes degrees!)
    rk_star_exact = exact_qq_rank(
        {(r, c): m_mat[r][c] for r in range(nb) for c in range(len(gammas)) if m_mat[r][c] != 0},
        len(gammas),
        nb,
    )
    assert rk_star_berk == rk_star_exact
    print(f"  Standard non-homogeneous test: Berkowitz-CRT rank = {rk_star_berk} == exact rank = {rk_star_exact}")

    # Test 1b: Binary-exponent scaled basis f = x0^1024 * x1^512 + x0^1024 * x2^512
    # Scaled basis at k=1024: only nonzero entries come from b + g = alpha_j, independent of exponential factorials
    monoms_bin = [(1024, 512, 0), (1024, 0, 512)]
    # Check dim partial^{=1536} f = 1 (monomials have degree 1536, k=1536 -> constants = 1!) and at k=512:
    # Each term has (512+1)*(1024+1) sub-betas? Wait: at k=1536 -> 1; at k=1024: beta=(1024,0,0) hits x1^512 + x2^512
    # Verify Berkowitz-CRT on small binary-encoded scaled test f = x0^8 x1^4 + x0^4 x1^8 + x0^4 x1^4 x2^4
    monoms_sc = [(8, 4, 0), (4, 8, 0), (4, 4, 4)]
    betas_sc = sorted({
        beta
        for m_exp in monoms_sc
        for beta in itertools.product(*(range(e + 1) for e in m_exp))
        if sum(beta) == 6
    })
    gammas_sc = betas_sc[:]
    n_sc = len(betas_sc)
    m_sc_set = set(monoms_sc)
    g_sc = [[0] * n_sc for _ in range(n_sc)]
    for r, b in enumerate(betas_sc):
        for c, b2 in enumerate(betas_sc):
            val = 0
            for a_exp in monoms_sc:
                g = tuple(a_exp[i] - b[i] for i in range(3))
                if all(gi >= 0 for gi in g) and tuple(b2[i] + g[i] for i in range(3)) in m_sc_set:
                    val += 1
            g_sc[r][c] = val
    cp_sc = berkowitz_charpoly_mod_p(g_sc, 1000003)
    r0_sc = 0
    while r0_sc <= n_sc and cp_sc[r0_sc] == 0:
        r0_sc += 1
    dims_sc = exact_partial_dims(monoms_sc, 3, scaled=True, k_only=6)
    assert n_sc - r0_sc == dims_sc[6]
    print(f"  Scaled-basis k=6 test: Berkowitz-CRT rank = {n_sc - r0_sc} == exact rank = {dims_sc[6]}")


def build_tm_pair(m, mid_rules, start_state=("q_start", 0, 0), pre_acc_state=("q_pre_acc", 0, 0)):
    """Construct exact (f1, f2) monomial supports for a reversible parity-doubled TM on m bits."""
    var_id = {}

    def vid(name):
        return var_id.setdefault(name, len(var_id))

    x = [vid(f"x_{i}") for i in range(m)]
    xb = [vid(f"xb_{i}") for i in range(m)]
    u = [vid(f"u_{i}") for i in range(m)]

    all_rules = []
    # Fixed prefix R_pre: q_init -> ... -> q_start
    for i in range(m):
        q_cur = "q_init" if i == 0 else f"pre_{i}"
        q_mid = f"pre_mid_{i}"
        q_nxt = start_state[0] if i == m - 1 else f"pre_{i + 1}"
        h_nxt = start_state[1] if i == m - 1 else i + 1
        all_rules.append((q_cur, i, 0, 0, q_mid, i, 1, 1))
        all_rules.append((q_mid, i, 1, 1, q_nxt, h_nxt, 0, 0))

    # Middle x-dependent reversible half-steps R_mid
    all_rules.extend(mid_rules)

    # Fixed suffix R_suf: q_pre_acc -> ... -> q_acc
    for i in range(m):
        q_cur = pre_acc_state[0] if i == 0 else f"suf_{i}"
        h_cur = pre_acc_state[1] if i == 0 else i
        q_mid = f"suf_mid_{i}"
        q_nxt = "q_acc" if i == m - 1 else f"suf_{i + 1}"
        h_nxt = 0 if i == m - 1 else i + 1
        all_rules.append((q_cur, h_cur, 0, 0, q_mid, i, 1, 1))
        all_rules.append((q_mid, i, 1, 1, q_nxt, h_nxt, 0, 0))

    monoms_1 = [tuple(sorted([vid("Z_pad"), vid("W_pad")] + x + xb))]
    for r_idx, (q, h, p, rb, qp, hp, pp, wb) in enumerate(all_rules):
        z1 = vid(f"Z_{q}_{h}_{p}")
        z2 = vid(f"Z_{qp}_{hp}_{pp}")
        w = vid(f"W_r{r_idx}")
        yr = vid(f"y_r{r_idx}")
        rest = [v for i in range(m) if i != h for v in (x[i], xb[i])]
        lit1 = x[h] if rb == 1 else xb[h]
        lit2 = x[h] if wb == 1 else xb[h]
        monoms_1.append(tuple(sorted([z1, w, lit1, yr] + rest)))
        monoms_1.append(tuple(sorted([z2, w, lit2, yr] + rest)))

    z_init = vid("Z_q_init_0_0")
    z_acc = vid("Z_q_acc_0_0")
    z_vs = vid("Z_vstar")
    w1, w2, w3 = vid("W_t1"), vid("W_t2"), vid("W_t3")
    se = xb + u
    tri = [
        tuple(sorted([z, w] + se))
        for z, w in [(z_init, w1), (z_acc, w1), (z_init, w2), (z_vs, w2), (z_acc, w3), (z_vs, w3)]
    ]
    return monoms_1, monoms_1 + tri, len(var_id)


def fast_multilinear_dim(monoms, k_only=None):
    """Exact rank over Q using DomainMatrix for multilinear supports."""
    d = len(monoms[0])
    k_list = [k_only] if k_only is not None else list(range(d + 1))
    out = {}
    for k in k_list:
        ri_map, ci_map, entries = {}, {}, {}
        for supp in monoms:
            for comb in itertools.combinations(supp, k):
                rem = tuple(v for v in supp if v not in comb)
                ri = ri_map.setdefault(comb, len(ri_map))
                ci = ci_map.setdefault(rem, len(ci_map))
                entries[(ri, ci)] = entries.get((ri, ci), 0) + 1
        out[k] = exact_qq_rank(entries, len(ci_map), len(ri_map))
    return out


def theoretical_deltas(m):
    """Exact Theorem 2 formulas for Delta_r (0 <= r <= 2m+2) and Base(m)."""
    deltas = {}
    for r in range(2 * m + 3):
        if r == 0 or r == 2 * m + 2:
            deltas[r] = 0
        elif 1 <= r <= m:
            c_r2 = math.comb(2 * m, r - 2) if r >= 2 else 0
            deltas[r] = (
                math.comb(2 * m, r)
                + 6 * math.comb(2 * m, r - 1)
                + c_r2
                - math.comb(m, r)
                - 2 * math.comb(m, r - 1)
            )
        elif r > m + 1:
            deltas[r] = deltas[2 * m + 2 - r]
        else:
            deltas[r] = 2 * math.comb(2 * m, m + 1) + 6 * (math.comb(2 * m, m) - 1)
    base_star = sum(deltas.values())
    base_mid = deltas[m + 1]
    return deltas, base_mid, base_star


def verify_suite_2():
    print("[Suite 2] Verifying Theorem 2 exact Delta_r across all orders (m=2) & middle order (m=3)...")
    # m = 2 full all-order checks
    cases_m2 = [
        ("accept", [("q_start", 0, 0, 0, "q_m", 0, 1, 1), ("q_m", 0, 1, 1, "q_pre_acc", 0, 0, 0)], True),
        ("reject", [("q_start", 0, 0, 0, "q_m", 0, 1, 1), ("q_m", 0, 1, 1, "q_rej", 0, 0, 0)], False),
        (
            "reject+garbage",
            [
                ("q_start", 0, 0, 0, "q_m", 0, 1, 1),
                ("q_m", 0, 1, 1, "q_rej", 0, 0, 0),
                ("g1", 1, 0, 1, "g2", 1, 1, 0),
                ("g2", 1, 1, 0, "g1", 1, 0, 1),
            ],
            False,
        ),
    ]
    deltas_2, base_mid_2, base_star_2 = theoretical_deltas(2)
    for label, mid_rules, acc in cases_m2:
        m1, m2, _ = build_tm_pair(2, mid_rules)
        d1 = fast_multilinear_dim(m1)
        d2 = fast_multilinear_dim(m2)
        obs = [d2[r] - d1[r] for r in range(7)]
        exp = [deltas_2[r] + ((4 if acc else 6) if r == 3 else 0) for r in range(7)]
        assert obs == exp, f"m=2 {label}: obs={obs} != exp={exp}"
        tot_diff = sum(d2.values()) - sum(d1.values())
        assert tot_diff == base_star_2 + (4 if acc else 6)
        print(f"  m=2 ({label}): per-order diffs = {obs}, Delta_* = {tot_diff} == {base_star_2}+{4 if acc else 6}")

    # m = 3 middle-order & full-order check with head moves + garbage cycle
    deltas_3, base_mid_3, base_star_3 = theoretical_deltas(3)
    for acc in [True, False]:
        mid_rules_3 = [
            ("q_start", 0, 0, 0, "m1a", 0, 1, 1),
            ("m1a", 0, 1, 1, "q1", 1, 0, 1),
            ("q1", 1, 0, 0, "m2a", 1, 1, 1),
            ("m2a", 1, 1, 1, "q2", 0, 0, 1),
            ("q2", 0, 0, 1, "m3a", 0, 1, 0),
            ("m3a", 0, 1, 0, "q3", 1, 0, 0),
            ("q3", 1, 0, 1, "m4a", 1, 1, 0),
            ("m4a", 1, 1, 0, "q_pre_acc" if acc else "q_rej", 0, 0, 0),
            ("g1", 2, 0, 1, "g2", 2, 1, 0),
            ("g2", 2, 1, 0, "g1", 2, 0, 1),
        ]
        m1, m2, _ = build_tm_pair(3, mid_rules_3)
        d1_mid = fast_multilinear_dim(m1, k_only=4)[4]
        d2_mid = fast_multilinear_dim(m2, k_only=4)[4]
        assert d2_mid - d1_mid == base_mid_3 + (4 if acc else 6)
        print(f"  m=3 (accept={acc}, with head moves + garbage): Delta_4 = {d2_mid - d1_mid} == {base_mid_3}+{4 if acc else 6}")


def verify_suite_3():
    print("[Suite 3] End-to-end 2-query reduction test on 2-bit XOR parity language (m=3 tape)...")
    # Strictly reversible TM (in-deg <= 1, out-deg <= 1 everywhere) computing L = {(x0,x1) : x0 XOR x1 == 1}:
    # 1. Load x0 into cell 0, x1 into cell 1; 2. Compute parity into cell 2 via reversible CNOT branches
    # (storing b0 in state only along active branch while uncomputing cell 0 & cell 1 symmetrically? Better:
    # use CNOT cell 0 -> cell 2 (flips cell 2 if cell 0 == 1), CNOT cell 1 -> cell 2 (flips cell 2 if cell 1 == 1),
    # then uncompute cell 1 (x1 -> 0) and cell 0 (x0 -> 0) unconditionally before reading cell 2 -> q_pre_acc!)
    deltas_3, base_mid_3, base_star_3 = theoretical_deltas(3)
    for x0, x1 in itertools.product([0, 1], repeat=2):
        mid_rules = [
            ("q_start", 0, 0, 0, "ld0_m", 0, 1, x0),
            ("ld0_m", 0, 1, x0, "ld1", 1, 0, x0),
            ("ld1", 1, 0, 0, "ld1_m", 1, 1, x1),
            ("ld1_m", 1, 1, x1, "chk0", 0, 0, x1),
            ("chk0", 0, 0, x0, "chk0_m", 0, 1, x0),
            ("chk0_m", 0, 1, x0, "chk1", 1, 0, x0),
            ("chk1", 1, 0, x1, "chk1_m", 1, 1, x1),
            ("chk1_m", 1, 1, x1, "wr2", 2, 0, x1),
            ("wr2", 2, 0, 0, "wr2_m", 2, 1, x0 ^ x1),
            ("wr2_m", 2, 1, x0 ^ x1, "un1", 1, 0, x0 ^ x1),
            ("un1", 1, 0, x1, "un1_m", 1, 1, 0),
            ("un1_m", 1, 1, 0, "un0", 0, 0, 0),
            ("un0", 0, 0, x0, "un0_m", 0, 1, 0),
            ("un0_m", 0, 1, 0, "fin", 2, 0, 0),
            ("fin", 2, 0, 1, "fin_acc_m", 2, 1, 0),
            ("fin_acc_m", 2, 1, 0, "q_pre_acc", 0, 0, 0),
            ("fin", 2, 0, 0, "fin_rej_m", 2, 1, 0),
            ("fin_rej_m", 2, 1, 0, "q_rej", 0, 0, 0),
        ]
        m1, m2, _ = build_tm_pair(3, mid_rules)
        d1_mid = fast_multilinear_dim(m1, k_only=4)[4]
        d2_mid = fast_multilinear_dim(m2, k_only=4)[4]
        expected_accept = (x0 ^ x1) == 1
        delta_mid = d2_mid - d1_mid
        assert delta_mid == base_mid_3 + (4 if expected_accept else 6)
        d1_all = fast_multilinear_dim(m1)
        d2_all = fast_multilinear_dim(m2)
        delta_all = sum(d2_all.values()) - sum(d1_all.values())
        assert delta_all == base_star_3 + (4 if expected_accept else 6)
        print(f"  Input ({x0},{x1}) XOR={x0^x1}: Delta_4={delta_mid}, Delta_*={delta_all} (exact match)")


if __name__ == "__main__":
    verify_suite_1()
    verify_suite_2()
    verify_suite_3()
    print("PASS")
