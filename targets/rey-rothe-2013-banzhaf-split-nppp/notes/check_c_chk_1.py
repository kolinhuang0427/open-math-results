"""Independent exact-arithmetic verifier for targets/rey-rothe-2013-banzhaf-split-nppp.

Written strictly from arXiv:1303.1691v1 (main.tex) and PROOF.md without reading verify.py or notes/.
Uses exact integer arithmetic only: 0 float, 0 ast.Div.
Run with: .venv/bin/python -B -W error -u targets/rey-rothe-2013-banzhaf-split-nppp/notes/check_c_chk_1.py
"""

import ast
import pathlib


def check_ast_clean():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    divs = []
    floats = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            divs.append(node.lineno)
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            floats.append(node.lineno)
        if isinstance(node, ast.Name) and node.id == "flo" + "at":
            floats.append(node.lineno)
    assert not divs, f"Found ast.Div on lines {divs}"
    assert not floats, f"Found float on lines {floats}"
    print("AST check: 0 float, 0 ast.Div PASS")


def edges_direct(u, r):
    u1, u2, u3 = u
    tot = 0
    for h, (a, b, uh) in enumerate(((u2, u3, u1), (u1, u3, u2), (u1, u2, u3))):
        for s in (0, a, b, a + b):
            if s < r <= s + uh:
                tot += 1
    return tot


def g_val(u, W0, j):
    return sum((1 if j >= uh else 0) - (1 if j >= W0 - uh else 0) for uh in u)


def phi_formula(D, S, x):
    if x <= 2 * S - D:
        return 5 * D + 4
    if x <= 2 * S + D + 1:
        return 4 * D + 4 + (2 * S - x)
    if x <= 4 * S - 2 * D - 1:
        return 3 * D + 3
    if x <= 4 * S - D - 1:
        return D + 2 + (4 * S - x)
    if x <= 4 * S - 1:
        return 1 + 2 * (4 * S - x)
    return 0


def build_rho0(k, l, c_table):
    D = 1 << k
    S = 2 * D + 2
    W0 = 12 * S
    theta = 1 << (l - 1)
    p = k + l + 10
    H = 1 << p
    assert len(c_table) == D
    assert H > 2 * D * (1 << l) + theta
    # Index separation check
    assert 0 < 2 * S - D
    assert 2 * S + D < 4 * S - 2 * D - 1
    assert 4 * S - 1 < W0
    rho0 = [0] * W0
    for j in range(2 * S - D, 2 * S + D + 1):
        rho0[j] += H
    for j in range(4 * S - 2 * D - 1, 4 * S):
        rho0[j] += H
    for j in range(4 * S - D - 1, 4 * S):
        rho0[j] += H
    rho0[4 * S - 1] += H
    for X in range(1, D + 1):
        cv = c_table[X - 1]
        rho0[2 * S + X] += cv
        rho0[2 * S - X] += cv
    rho0[0] += (3 * D + 4) * H + theta
    return D, S, W0, theta, H, rho0


def test_lemma1_and_eq1():
    # Exhaustive Lemma 1 for W0 = 1..18
    checked = 0
    for W0 in range(1, 19):
        for u1 in range(W0 + 1):
            for u2 in range(u1, W0 - u1 + 1):
                u3 = W0 - u1 - u2
                if u3 < u2:
                    continue
                u = (u1, u2, u3)
                for j in range(W0):
                    lhs = edges_direct(u, j + 1) - 4
                    rhs = g_val(u, W0, j) - 1
                    assert lhs == rhs, f"W0={W0}, u={u}, j={j}: {lhs} != {rhs}"
                    checked += 1
    # Direct Eq. (1) verification against brute-force coalition enumeration on a concrete WVG
    other_w = [1, 2, 3, 5]
    wi = 9
    q = 11
    # Compute rho(r) for r = 1..wi directly
    rho = {r: 0 for r in range(1, wi + 1)}
    for mask in range(1 << len(other_w)):
        s = sum(other_w[i] for i in range(len(other_w)) if (mask >> i) & 1)
        r = q - s
        if 1 <= r <= wi:
            rho[r] += 1

    def raw_bi(weights, idx):
        others = [weights[i] for i in range(len(weights)) if i != idx]
        w_me = weights[idx]
        cnt = 0
        for mask in range(1 << len(others)):
            s = sum(others[i] for i in range(len(others)) if (mask >> i) & 1)
            if s < q <= s + w_me:
                cnt += 1
        return cnt

    base_raw = raw_bi(other_w + [wi], len(other_w))
    for u1 in range(wi + 1):
        for u2 in range(u1, wi - u1 + 1):
            u3 = wi - u1 - u2
            if u3 < u2:
                continue
            new_w = other_w + [u1, u2, u3]
            split_sum = sum(raw_bi(new_w, len(other_w) + h) for h in range(3))
            lhs = split_sum - 4 * base_raw
            rhs = sum(rho[r] * (edges_direct((u1, u2, u3), r) - 4) for r in range(1, wi + 1))
            assert lhs == rhs
    print(f"  Lemma 1 ({checked} triples) & Eq. (1) brute-force WVG check: PASS")


def test_lemma2_exhaustive():
    # Test k = 1 (D=2, S=6, W0=72), k = 2 (D=4, S=10, W0=120), k = 3 (D=8, S=18, W0=216)
    configs = [
        (1, 1, [1, 1]),         # NO: all == theta = 1
        (1, 1, [0, 2]),         # YES: t = 2 > 1
        (1, 2, [3, 2]),         # YES: t = 1 > 2
        (2, 2, [2, 1, 2, 0]),   # NO: max == theta = 2
        (2, 2, [0, 2, 3, 1]),   # YES: t = 3 > 2
        (3, 2, [2, 2, 2, 2, 2, 2, 2, 2]),  # NO: all == theta = 2
        (3, 2, [0, 1, 2, 0, 4, 2, 1, 2]),  # YES: t = 5 > 2
    ]
    for k, l, c_tbl in configs:
        D, S, W0, theta, H, rho0 = build_rho0(k, l, c_tbl)
        # Check Phi formula directly against piece counts
        piece_arr = [0] * W0
        for j in range(2 * S - D, 2 * S + D + 1):
            piece_arr[j] += 1
        for j in range(4 * S - 2 * D - 1, 4 * S):
            piece_arr[j] += 1
        for j in range(4 * S - D - 1, 4 * S):
            piece_arr[j] += 1
        piece_arr[4 * S - 1] += 1
        assert sum(piece_arr) == 5 * D + 4
        for x in range(W0 + 1):
            assert phi_formula(D, S, x) == sum(piece_arr[x:])

        # Exhaustively test ALL 0 <= u1 <= u2 <= u3 summing to W0
        pos_splits = []
        eq_H_splits = []
        # Precompute nonzero indices of rho0 for fast exact dot product
        nz = [(j, rho0[j]) for j in range(W0) if rho0[j] != 0]
        for u1 in range(W0 // 3 + 1):
            for u2 in range(u1, (W0 - u1) // 2 + 1):
                u3 = W0 - u1 - u2
                u = (u1, u2, u3)
                if u1 == 0:
                    delta = sum(rv * (edges_direct(u, j + 1) - 4) for j, rv in nz)
                    assert delta == 0
                    continue
                s = u1 + u2
                f_h = phi_formula(D, S, u1) + phi_formula(D, S, u2) - phi_formula(D, S, s) - (8 * D + 8)
                assert f_h <= 0
                if s < 4 * S:
                    if s >= 4 * S - 2 * D - 1:
                        assert f_h <= -2
                    else:
                        assert f_h <= -3
                if f_h == 0:
                    eq_H_splits.append(u)
                    t = 2 * S - u1
                    assert 0 <= t <= D and u == (2 * S - t, 2 * S + t, 8 * S)
                    # Check exact Kronecker delta identity
                    for X in range(1, D + 1):
                        g_hi = g_val(u, W0, 2 * S + X) - 1
                        g_lo = g_val(u, W0, 2 * S - X) - 1
                        assert g_hi == (1 if X >= t else 0)
                        assert g_lo == (1 if X <= t else 0) - 1
                        assert g_hi + g_lo == (1 if X == t else 0)
                delta = sum(rv * (g_val(u, W0, j) - 1) for j, rv in nz)
                if f_h == 0:
                    t = 2 * S - u1
                    want_d = -theta if t == 0 else (c_tbl[t - 1] - theta)
                    assert delta == want_d
                else:
                    assert delta < 0
                if delta > 0:
                    pos_splits.append(u)

        assert len(eq_H_splits) == D + 1
        want_pos = [(2 * S - (idx + 1), 2 * S + (idx + 1), 8 * S) for idx, cv in enumerate(c_tbl) if cv > theta]
        assert sorted(pos_splits) == sorted(want_pos)
        print(f"  Lemma 2 exhaustive (k={k}, l={l}, W0={W0}, c={c_tbl}): {len(pos_splits)} positive splits == {len(want_pos)} PASS")


def test_section5_low_j_base7_wvg():
    """Exhaustive 2^{|N|-1} coalition check of Section 5 low-j / high-base-7 WVG realization."""
    # Toy 3-CNF with V=4 vars (j0=v0, j1=v1, j2=v2, y=v3), r_j=3 (B_0=8, W_0=5 < 8),
    # and clauses of sizes 1, 2, AND 3 (covering all three clause sizes & slack {1,2}!).
    # Psi(j0, j1, j2, y) = (y) & (j0 v ~j1) & (j0 v j1 v ~j2)
    r_j = 3
    B0 = 1 << r_j  # 8
    W0 = 5
    V = 4
    clauses = [
        [(3, 1)],                    # size 1: y = 1
        [(0, 1), (1, 0)],            # size 2: j0 v ~j1
        [(0, 1), (1, 1), (2, 0)],    # size 3: j0 v j1 v ~j2
    ]
    K = len(clauses)
    # Build exact WVG weights from PROOF.md Section 5.2
    weights = []
    labels = []
    for a in range(V):
        for pol in (1, 0):
            base7 = 7 ** a
            for c_idx, cl in enumerate(clauses):
                if (a, pol) in cl:
                    base7 += 7 ** (V + c_idx)
            w = B0 * base7
            if a < r_j and pol == 0:
                w += (1 << a)  # +2^d on f_{j_d}
            weights.append(w)
            labels.append(("var", a, pol))
    for c_idx in range(K):
        weights.append(1 * B0 * (7 ** (V + c_idx)))
        labels.append(("slack", c_idx, 1))
        weights.append(2 * B0 * (7 ** (V + c_idx)))
        labels.append(("slack", c_idx, 2))
    q0 = sum(7 ** a for a in range(V)) + sum(4 * (7 ** (V + c_idx)) for c_idx in range(K))
    q = (q0 + 1) * B0
    # Add padding player w_pad = q (check it never contributes to r in [1, W0])
    weights.append(q)
    labels.append(("pad", 0, 0))
    assert all(w >= 1 for w in weights)
    assert 0 < q <= sum(weights)

    # Brute-force ALL 2^15 = 32,768 coalitions!
    rho = [0] * W0
    for mask in range(1 << len(weights)):
        s = 0
        for i, w in enumerate(weights):
            if (mask >> i) & 1:
                s += w
        r = q - s
        if 1 <= r <= W0:
            rho[r - 1] += 1

    # Compare against direct truth-table count of Psi for j = 0..W0-1
    for j in range(W0):
        j0, j1, j2 = j & 1, (j >> 1) & 1, (j >> 2) & 1
        want = 0
        for y in (0, 1):
            asgn = {0: j0, 1: j1, 2: j2, 3: y}
            if all(any(asgn[v] == pol for v, pol in cl) for cl in clauses):
                want += 1
        assert rho[j] == want, f"j={j}: rho={rho[j]} != want={want}"
    print(f"  Section 5 low-j/high-base-7 WVG (2^{len(weights)}={1 << len(weights)} coalitions, sizes 1/2/3): rho={rho} PASS")

    # Verify parameter bounds for k = 1..50, l = 1..50
    for k in range(1, 51):
        D = 1 << k
        S = 2 * D + 2
        W0_k = 12 * S
        r_jk = k + 6
        assert W0_k < (1 << r_jk)
        for l in range(1, 20):
            p = k + l + 10
            H = 1 << p
            theta = 1 << (l - 1)
            p_prime = p + k + 4
            M_neg = (3 * D + 4) * H + theta
            assert H > 2 * D * (1 << l) + theta
            assert M_neg < (1 << p_prime)
    print("  Section 5 parameter bounds (k=1..50, l=1..19): PASS")


def test_ssi_and_const_card_wvg():
    """Verify updated PROOF.md Lemma 1(2), Corollary 1, and no-padding constant-cardinality WVG."""
    import math
    # 1. Exact Lemma 1(2) identity across c=1..4, W0=1..12
    for c in range(1, 5):
        n = 2 * c + 1
        w = (
            math.factorial(c) * math.factorial(c + 2),
            math.factorial(c + 1) * math.factorial(c + 1),
            math.factorial(c + 2) * math.factorial(c),
        )
        scale = math.factorial(c) * math.factorial(c) * (c + 1) * c
        sub = (n + 2) * (n + 1) * math.factorial(c) * math.factorial(c)
        for W0 in range(1, 13):
            for u1 in range(W0 // 3 + 1):
                for u2 in range(u1, (W0 - u1) // 2 + 1):
                    u3 = W0 - u1 - u2
                    u = (u1, u2, u3)
                    for j in range(W0):
                        lhs = 0
                        for h, (a, b, uh) in enumerate(((u2, u3, u1), (u1, u3, u2), (u1, u2, u3))):
                            for t_sz, s in ((0, 0), (1, a), (1, b), (2, a + b)):
                                if s <= j < s + uh:
                                    lhs += w[t_sz]
                        lhs -= sub
                        rhs = scale * (edges_direct(u, j + 1) - 4)
                        assert lhs == rhs
    print("  Lemma 1(2) exact SSI identity (c=1..4, W0=1..12): PASS")

    # 2. Constant-cardinality WVG (NO padding player!) on a toy 3-CNF with clauses of sizes 1, 2, 3
    #    V=3 (j0=v0, j1=v1, y=v2), r_j=2 (B0=4, W0=3 < 4), K=2 clauses: (y) and (j0 v j1 v ~y)
    #    -> c = V + 2K = 7 -> 2c = 14 env players (2^14 = 16,384 coalitions!)
    r_j = 2
    B0 = 1 << r_j  # 4
    W0 = 3
    V = 3
    clauses = [
        [(2, 1)],                  # size 1: y = 1
        [(0, 1), (1, 1), (2, 0)],  # size 3: j0 v j1 v ~y
    ]
    K = len(clauses)
    c = V + 2 * K
    n = 2 * c + 1
    weights = []
    for a in range(V):
        for pol in (1, 0):
            base7 = 7 ** a
            for ci, cl in enumerate(clauses):
                if (a, pol) in cl:
                    base7 += 7 ** (V + ci)
            wt = B0 * base7 + ((1 << a) if (a < r_j and pol == 0) else 0)
            weights.append(wt)
    for ci in range(K):
        s1 = V + K + 2 * ci
        s2 = s1 + 1
        weights.append(B0 * (7 ** s1))
        weights.append(B0 * (7 ** s1 + 1 * (7 ** (V + ci))))
        weights.append(B0 * (7 ** s2))
        weights.append(B0 * (7 ** s2 + 2 * (7 ** (V + ci))))
    q0 = (
        sum(7 ** a for a in range(V))
        + sum(4 * (7 ** (V + ci)) for ci in range(K))
        + sum(7 ** (V + K + d) for d in range(2 * K))
    )
    q = (q0 + 1) * B0
    wi = W0
    assert len(weights) == 2 * c
    assert all(wt >= 1 for wt in weights)
    assert 0 < q <= sum(weights) + wi

    # Brute-force ALL 2^{2c} = 16,384 coalitions, check |C| == c AND exact rho(j+1)!
    rho = [0] * W0
    for mask in range(1 << (2 * c)):
        s = 0
        pop = 0
        for idx, wt in enumerate(weights):
            if (mask >> idx) & 1:
                s += wt
                pop += 1
        r = q - s
        if 1 <= r <= W0:
            assert pop == c, f"non-constant coalition size {pop} != {c} at r={r}"
            rho[r - 1] += 1

    for j in range(W0):
        j0, j1 = j & 1, (j >> 1) & 1
        want = sum(
            1 for y in (0, 1)
            if all(any({0: j0, 1: j1, 2: y}[v] == pol for v, pol in cl) for cl in clauses)
        )
        assert rho[j] == want

    # Check Corollary 1 directly against brute-force SSI and BI on this exact WVG (for 3-splits of wi=3)
    def raw_ssi(ws, me):
        others = [ws[i] for i in range(len(ws)) if i != me]
        nn = len(ws)
        tot = 0
        for mask in range(1 << len(others)):
            s = sum(others[i] for i in range(len(others)) if (mask >> i) & 1)
            if s < q <= s + ws[me]:
                sz = mask.bit_count()
                tot += math.factorial(sz) * math.factorial(nn - 1 - sz)
        return tot

    base_bi = sum(rho)
    base_ssi = raw_ssi(weights + [wi], 2 * c)
    scale = math.factorial(c) * math.factorial(c) * (c + 1) * c
    for u1, u2, u3 in ((0, 0, 3), (0, 1, 2), (1, 1, 1)):
        new_ws = weights + [u1, u2, u3]
        # BI gain
        d_bi = sum(rho[r - 1] * (edges_direct((u1, u2, u3), r) - 4) for r in range(1, wi + 1))
        # Direct SSI gain (scaled by (2c+3)!)
        d_ssi = sum(raw_ssi(new_ws, 2 * c + h) for h in range(3)) - (n + 2) * (n + 1) * base_ssi
        assert d_ssi == scale * d_bi
    print(f"  Constant-card |C|={c} no-padding WVG (2^{2*c} coalitions, rho={rho}) & Corollary 1 exact SSI==scale*BI: PASS")


def main():
    check_ast_clean()
    test_lemma1_and_eq1()
    test_lemma2_exhaustive()
    test_section5_low_j_base7_wvg()
    test_ssi_and_const_card_wvg()
    print("\nALL CHECKS PASSED")


if __name__ == "__main__":
    main()
