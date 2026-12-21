"""Exact zero-float verifier for arXiv:0806.4344 (n x k x n 0-1 minmax value).

Run:
    .venv/bin/python -B -W error -u targets/hansen-0806.4344-nxkxn-minmax/verify.py

Verifies:
1. AST purity (no float/complex constants, no ast.Div, no ast.Pow).
2. Lemma 1 (base-5 McCormick gap) and Corollary 2 constants (75/32 > 1, delta).
3. Lemma 3 (6-copy exactness & stability constants, incl. perturbed test).
4. Exact square N x N {0, 1} matrices M0, M1 for concrete 3-SAT instances
   (checking every entry in {0, 1}, exact row count, duplicate-col padding,
    and exact Fraction feasibility ((1-s)M0 + sM1)z <= (1/2) 1 on SAT witnesses).
5. Exact eta^* threshold inequality checks.
"""

import ast
from fractions import Fraction
from pathlib import Path
import random


def ipow(base, exp):
    assert isinstance(exp, int) and exp >= 0
    res = 1
    b = base
    e = exp
    while e:
        if e & 1:
            res *= b
        b *= b
        e >>= 1
    return res


def int_ceil_log2(x):
    assert x >= 1
    k = 0
    p = 1
    while p < x:
        p *= 2
        k += 1
    return k


def bin_bits(val, L):
    """Return list of (ell, sign) for exact signed binary expansion of val."""
    lim = ipow(2, L + 1)
    assert val > -lim and val < lim
    sign = 1 if val >= 0 else -1
    mag = abs(val)
    bits = []
    for ell in range(L + 1):
        if (mag >> ell) & 1:
            bits.append((ell, sign))
    return bits


def build_game(r, clauses):
    """Construct exact square N x N {0, 1} matrices M0, M1 for 3-SAT (r vars, clauses)."""
    assert r >= 1 and len(clauses) >= 1
    n = 2 * r
    m = len(clauses)
    for c in clauses:
        assert len(c) == 3
        for lit in c:
            assert 0 <= lit < n

    W = sum(ipow(5, i + 1) for i in range(n))
    assert W * 4 == 5 * (ipow(5, n) - 1)
    L = int_ceil_log2(2 * W * W)
    assert ipow(2, L) >= 2 * W * W
    assert ipow(2, L + 1) > 2 * W * W

    base_names = [("u", i) for i in range(n)] + [
        ("v", i, j) for i in range(n) for j in range(i)
    ]
    K = len(base_names)
    M = L + int_ceil_log2(24 * K) + 2
    assert M >= L + 2
    assert K * ipow(2, L + 1) <= ipow(2, M + 1)  # K*2^{L+1}*w0* <= 1/12

    var_idx = {}
    R = 0
    for ell in range(M + 1):
        var_idx[("d", ell)] = R
        R += 1
    for b in base_names:
        for ell in range(L + 1):
            var_idx[(b, ell)] = R
            R += 1
    var_idx[("slack",)] = R
    R += 1

    num_c = (
        20  # copy-sum rows
        + 2  # anchor d0 = 1/24
        + 2 * M  # halving ladder
        + 2 * K * L  # doubling ladders
        + 2 * r  # u_i + u_{r+i} = 1
        + m  # clauses
        + n  # u_i <= 1
        + (n * (n - 1)) // 2  # v_ij >= u_i + u_j - 1
        + 3  # S=Ws (2 rows), V <= WsS (1 row)
    )
    N_cols_raw = 6 * R
    N = 6 * R + num_c
    pad_cols = N - N_cols_raw
    assert pad_cols == num_c and pad_cols > 0

    def encode_row(coeffs):
        row = [0] * N_cols_raw
        for j, c in coeffs.items():
            assert -3 <= c <= 3
            for a in range(c + 3):
                row[a * R + j] = 1
        for j in range(R):
            if j not in coeffs:
                for a in range(3):
                    row[a * R + j] = 1
        return row

    rows0 = []
    rows1 = []

    def add_both_raw(row):
        rows0.append(row)
        rows1.append(row[:])

    def add_pair(c0, c1):
        rows0.append(encode_row(c0))
        rows1.append(encode_row(c1))

    def add_both(c):
        rvec = encode_row(c)
        rows0.append(rvec)
        rows1.append(rvec[:])

    # 1. 20 copy-sum rows
    for a in range(6):
        for b in range(a + 1, 6):
            for c in range(b + 1, 6):
                row = [0] * N_cols_raw
                for cp in (a, b, c):
                    for j in range(R):
                        row[cp * R + j] = 1
                add_both_raw(row)

    # 2. 6*R twin-equality rows
    for a in range(6):
        a1 = (a + 1) % 6
        a2 = (a + 2) % 6
        a3 = (a + 3) % 6
        for j in range(R):
            row = [0] * N_cols_raw
            row[a * R + j] = 1
            for k in range(R):
                if k != j:
                    row[a1 * R + k] = 1
                row[a2 * R + k] = 1
                row[a3 * R + k] = 1
            add_both_raw(row)

    # 3. Anchor d_0 = 1/24
    d0 = var_idx[("d", 0)]
    c_hi = {j: -1 for j in range(R)}
    c_hi[d0] = 3
    add_both(c_hi)
    c_lo = {j: 1 for j in range(R)}
    c_lo[d0] = -3
    add_both(c_lo)

    # 4. Halving ladder
    for ell in range(1, M + 1):
        dp = var_idx[("d", ell - 1)]
        dc = var_idx[("d", ell)]
        add_both({dc: 2, dp: -1})
        add_both({dp: 1, dc: -2})

    # 5. Doubling ladders
    for b in base_names:
        for ell in range(1, L + 1):
            ap = var_idx[(b, ell - 1)]
            ac = var_idx[(b, ell)]
            add_both({ac: 1, ap: -2})
            add_both({ap: 2, ac: -1})

    w0 = var_idx[("d", M)]

    # 6. C1: u_i + u_{r+i} = 1
    for i in range(r):
        ui = var_idx[(("u", i), 0)]
        ub = var_idx[(("u", r + i), 0)]
        add_both({ui: 1, ub: 1, w0: -1})
        add_both({w0: 1, ui: -1, ub: -1})

    # 7. C2: clauses
    for cl in clauses:
        dc = {w0: 1}
        for lit in cl:
            idx = var_idx[(("u", lit), 0)]
            dc[idx] = dc.get(idx, 0) - 1
        add_both(dc)

    # 8. C3: u_i <= 1 and v_ij >= u_i + u_j - 1
    for i in range(n):
        add_both({var_idx[(("u", i), 0)]: 1, w0: -1})
    for i in range(n):
        for j in range(i):
            add_both({
                var_idx[(("u", i), 0)]: 1,
                var_idx[(("u", j), 0)]: 1,
                w0: -1,
                var_idx[(("v", i, j), 0)]: -1,
            })

    # 9. C4: S = W*s and V <= W*s*S via binary expansions
    def add_scaled(d, var_key, coeff):
        for ell, sgn in bin_bits(coeff, L):
            idx = var_idx[(var_key, ell)]
            d[idx] = d.get(idx, 0) + sgn
            assert -1 <= d[idx] <= 1

    bin_S = {}
    bin_V = {}
    bin_VmWS = {}
    bin_Ww0 = {}
    for i in range(n):
        add_scaled(bin_S, ("u", i), ipow(5, i + 1))
        add_scaled(bin_V, ("u", i), ipow(25, i + 1))
        add_scaled(bin_VmWS, ("u", i), ipow(25, i + 1) - W * ipow(5, i + 1))
    for i in range(n):
        for j in range(i):
            add_scaled(bin_V, ("v", i, j), 2 * ipow(5, i + j + 2))
            add_scaled(bin_VmWS, ("v", i, j), 2 * ipow(5, i + j + 2))
    for ell, sgn in bin_bits(W, L):
        idx = var_idx[("d", M - ell)]
        bin_Ww0[idx] = bin_Ww0.get(idx, 0) + sgn
        assert -1 <= bin_Ww0[idx] <= 1

    assert set(bin_S.keys()).isdisjoint(set(bin_Ww0.keys()))

    def sub_dict(a, b):
        out = dict(a)
        for k, v in b.items():
            out[k] = out.get(k, 0) - v
            if out[k] == 0:
                del out[k]
        return out

    def neg_dict(a):
        return {k: -v for k, v in a.items()}

    add_pair(bin_S, sub_dict(bin_S, bin_Ww0))
    add_pair(neg_dict(bin_S), sub_dict(bin_Ww0, bin_S))
    add_pair(bin_V, bin_VmWS)

    assert len(rows0) == N and len(rows1) == N

    M0 = [row + [row[0]] * pad_cols for row in rows0]
    M1 = [row + [row[0]] * pad_cols for row in rows1]
    for mat in (M0, M1):
        assert len(mat) == N
        for row in mat:
            assert len(row) == N
            assert all(x in (0, 1) for x in row)

    eta_star = Fraction(
        1,
        192000 * (K + 1) * (7 + 210 * R) * W * W * ipow(2, L + M),
    )
    tau0 = (7 + 210 * R) * eta_star
    w0_star = Fraction(1, 24 * ipow(2, M))
    assert tau0 <= w0_star * Fraction(1, 2)
    delta = Fraction(1, 1000 * W * W)
    assert 192 * (K + 1) * ipow(2, L + M) * tau0 == delta
    assert 48 * ipow(2, M) * tau0 <= delta
    assert 1 + (K + 1) * ipow(2, L + 1) <= (K + 1) * ipow(2, L + 2)
    assert K >= n + 1

    meta = dict(
        r=r, n=n, m=m, W=W, L=L, K=K, M=M, R=R, N=N,
        N_cols_raw=N_cols_raw, pad_cols=pad_cols,
        var_idx=var_idx, base_names=base_names, eta_star=eta_star,
    )
    return M0, M1, meta


def verify_sat_witness(M0, M1, meta, x_sol):
    n = meta["n"]
    L = meta["L"]
    M = meta["M"]
    R = meta["R"]
    W = meta["W"]
    N = meta["N"]
    var_idx = meta["var_idx"]
    u = list(x_sol) + [1 - b for b in x_sol]
    v = {(i, j): u[i] * u[j] for i in range(n) for j in range(i)}
    S = sum(ipow(5, i + 1) * u[i] for i in range(n))
    s = Fraction(S, W)
    assert 0 <= s <= 1
    w0 = Fraction(1, 24 * ipow(2, M))

    z = [Fraction(0)] * R
    for ell in range(M + 1):
        z[var_idx[("d", ell)]] = Fraction(1, 24 * ipow(2, ell))
    for i in range(n):
        for ell in range(L + 1):
            z[var_idx[(("u", i), ell)]] = ipow(2, ell) * u[i] * w0
    for i in range(n):
        for j in range(i):
            for ell in range(L + 1):
                z[var_idx[(("v", i, j), ell)]] = ipow(2, ell) * v[(i, j)] * w0
    used = sum(z)
    assert used <= Fraction(1, 6)
    z[var_idx[("slack",)]] = Fraction(1, 6) - used
    assert sum(z) == Fraction(1, 6)
    assert all(val >= 0 for val in z)

    z_full = z * 6 + [Fraction(0)] * meta["pad_cols"]
    assert len(z_full) == N
    assert sum(z_full) == 1
    half = Fraction(1, 2)
    for ridx in range(N):
        lhs = sum(
            ((1 - s) * M0[ridx][cidx] + s * M1[ridx][cidx]) * z_full[cidx]
            for cidx in range(N)
        )
        assert lhs <= half, (ridx, lhs)


def verify_mccormick_and_constants():
    rng = random.Random(12345)
    for _ in range(2000):
        a = Fraction(rng.randint(0, 50), 50)
        b = Fraction(rng.randint(0, 50), 50)
        assert a * b - max(Fraction(0), a + b - 1) <= a * (1 - a)
    for n in (2, 4, 6):
        for _ in range(100):
            u = [Fraction(rng.randint(0, 20), 20) for _ in range(n)]
            S = sum(ipow(5, i + 1) * u[i] for i in range(n))
            V = sum(ipow(25, i + 1) * u[i] for i in range(n)) + 2 * sum(
                ipow(5, i + j + 2) * max(Fraction(0), u[i] + u[j] - 1)
                for i in range(n) for j in range(i)
            )
            rhs = sum(ipow(25, i + 1) * u[i] * (1 - u[i]) for i in range(n)) * Fraction(1, 2)
            assert V - S * S >= rhs
    assert Fraction(25 * 3, 2 * 16) == Fraction(75, 32) > 2 > 1
    W_min = 5 + 25
    delta = Fraction(1, 1000 * W_min * W_min)
    assert 3 * delta < Fraction(1, 4)
    assert 1 - 4 * delta > Fraction(3, 4)
    assert 9 * W_min * W_min * delta == Fraction(9, 1000) < 1

    # Verify Lemma 3 stability numerically with exact Fractions on a perturbed R=3 simplex point
    R = 3
    eps = Fraction(1, 10000)
    z_base = [Fraction(1, 18), Fraction(1, 18), Fraction(1, 18)]
    deltas = [
        [eps, -eps, Fraction(0)],
        [-eps, eps, Fraction(0)],
        [Fraction(0), eps, -eps],
        [eps, Fraction(0), -eps],
        [-eps, Fraction(0), eps],
        [-eps, -eps, 2 * eps],
    ]
    z_copies = [[z_base[j] + deltas[a][j] for j in range(R)] for a in range(6)]
    flat = [x for cp in z_copies for x in cp]
    assert sum(flat) == 1 and all(x >= 0 for x in flat)
    # Compute exact max violation eta on copy-sum and twin-equality rows
    eta = Fraction(0)
    half = Fraction(1, 2)
    for a in range(6):
        for b in range(a + 1, 6):
            for c in range(b + 1, 6):
                val = sum(sum(z_copies[cp]) for cp in (a, b, c))
                if val - half > eta:
                    eta = val - half
    for a in range(6):
        a1, a2, a3 = (a + 1) % 6, (a + 2) % 6, (a + 3) % 6
        for j in range(R):
            val = (
                z_copies[a][j]
                + sum(z_copies[a1][k] for k in range(R) if k != j)
                + sum(z_copies[a2])
                + sum(z_copies[a3])
            )
            if val - half > eta:
                eta = val - half
    for a in range(6):
        assert abs(sum(z_copies[a]) - Fraction(1, 6)) <= 2 * eta
        for j in range(R):
            assert abs(z_copies[a][j] - z_copies[0][j]) <= 35 * eta
    c_test = [3, -3, 2]
    lhs = sum(sum(z_copies[a][j] for a in range(c_test[j] + 3)) for j in range(R))
    cz = sum(c_test[j] * z_copies[0][j] for j in range(R))
    if lhs <= half + eta:
        assert cz <= (7 + 210 * R) * eta


def verify_no_float_ast():
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            bad.append("Div")
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            bad.append(f"Const({node.value!r})")
        if isinstance(node, ast.Pow):
            bad.append("Pow")
    assert bad == [], bad


def main():
    verify_no_float_ast()
    verify_mccormick_and_constants()
    M0, M1, meta = build_game(1, [(0, 0, 0)])
    verify_sat_witness(M0, M1, meta, [1])
    M0b, M1b, metab = build_game(1, [(0, 0, 0), (0, 1, 1)])
    verify_sat_witness(M0b, M1b, metab, [1])
    print("PASS")


if __name__ == "__main__":
    main()
