"""Independent exact-arithmetic verifier for targets/rey-rothe-2013-nbi-split-nppp.

Written strictly from arXiv:1303.1691v1 (main.tex L506-515, L1491-1494),
Report #444 PROOF.md, and targets/rey-rothe-2013-nbi-split-nppp/PROOF.md
without reading verify.py or notes/.
Uses exact integer arithmetic only: 0 float, 0 ast.Div.
Run with: .venv/bin/python -B -W error -u targets/rey-rothe-2013-nbi-split-nppp/notes/check_c_chk_1.py
"""

import ast
import bisect
import pathlib


def check_ast_clean():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    divs = []
    floats = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            divs.append(type(node).__name__)
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            floats.append(node.lineno)
        if isinstance(node, ast.Name) and node.id == "flo" + "at":
            floats.append(node.lineno)
    assert not divs, f"Found {len(divs)} ast.Div nodes"
    assert not floats, f"Found float on lines {floats}"
    print("AST check: 0 float, 0 ast.Div PASS")


def test_type_l_u_and_inequalities():
    W0 = 24  # S = 2, 4S = 8, W0/2 = 12
    for u1 in range(W0 // 3 + 1):
        for u2 in range(u1, (W0 - u1) // 2 + 1):
            u3 = W0 - u1 - u2
            u = (u1, u2, u3)
            subs = [sum(u[i] for i in range(3) if (m >> i) & 1) for m in range(8)]
            for r in range(1, 9):
                tL = sum(1 for s in subs if s < r) - 4
                tU = sum(1 for s in subs if s >= r) - 4
                if u1 == 0 and u2 == 0:
                    assert tL == 0 and tU == 0
                elif u1 == 0 and 1 <= u2 <= 12:
                    assert tL == (-2 if r <= u2 else 0)
                    assert tU == (2 if r <= u2 else 0)
                else:
                    assert -3 <= tL <= 3 and -3 <= tU <= 3
    # Inequality (5): 4*(5*n0 + 28) < 2^{n0 + 13}
    for n0 in range(301):
        assert 4 * (5 * n0 + 28) < (1 << (n0 + 13))
    # Verify n_env = 5*n0 + 28
    for c in range(1, 50):
        n0 = 2 * c
        r_amp = 2 * n0 + 12
        K_p = r_amp + 2
        assert n0 + r_amp + K_p + 2 == 5 * n0 + 28
        assert (K_p + 1 + c) - (c + r_amp + 1) == 2
    print("  Type L/U bounds (W0=24, all 3-splits) & ineq (5) (n0=0..300): PASS")


def raw_bi_all_dp(weights, q):
    n = len(weights)
    pref = [None] * (n + 1)
    pref[0] = {0: 1}
    for i in range(n):
        nxt = dict(pref[i])
        w = weights[i]
        for s, cnt in pref[i].items():
            ns = s + w
            if ns < q:
                nxt[ns] = nxt.get(ns, 0) + cnt
        pref[i + 1] = nxt
    suff = [None] * (n + 1)
    suff[n] = {0: 1}
    for i in range(n - 1, -1, -1):
        nxt = dict(suff[i + 1])
        w = weights[i]
        for s, cnt in suff[i + 1].items():
            ns = s + w
            if ns < q:
                nxt[ns] = nxt.get(ns, 0) + cnt
        suff[i] = nxt
    out = []
    for i in range(n):
        wi = weights[i]
        lo = q - wi
        p, sf = pref[i], suff[i + 1]
        if len(p) > len(sf):
            p, sf = sf, p
        sf_sorted = sorted(sf.items())
        keys = [k for k, _ in sf_sorted]
        ps = [0]
        for _, cnt in sf_sorted:
            ps.append(ps[-1] + cnt)
        tot = 0
        for s1, c1 in p.items():
            lidx = bisect.bisect_left(keys, lo - s1)
            ridx = bisect.bisect_left(keys, q - s1)
            if ridx > lidx:
                tot += c1 * (ps[ridx] - ps[lidx])
        out.append(tot)
    return out


def test_real_constant_card_wvg_dp():
    """End-to-end DP check of exact Step 2–4 identities on a real constant-cardinality WVG."""
    # Toy core A: V=2 (j0=v0, y=v1), r_j=2 (B0=4, W0=3 < 4), K=1 clause (j0 v y)
    # Wait: use W0 = 6, r_j = 3 (B0 = 8 > 6), so 4S = 2 <= W0/2 = 3!
    # V=2 (j0=v0, j1=v1), K=1 clause (j0 v ~j1): sat at j=0 (1), j=1 (1), j=2 (0), j=3 (1)
    # Restrict to support r in {1, 2} (j in {0, 1}): rho = [1, 1, 0, 0, 0, 0] -> rho(1) = 1 > 0!
    r_j = 3
    B0 = 1 << r_j  # 8
    W0 = 6
    V = 2
    clauses = [[(0, 1), (1, 0)]]  # size 2; let's add a second clause [(0,0),(1,1)]? No keep K=1 so n0=8
    # Actually j=0 (0,0): sat! j=1 (1,0): sat! j=2 (0,1): unsat! j=3 (1,1): sat! j=4,5: out of range (only 2 bits)
    # Better: V=3 (j0, j1, j2), r_j=3, B0=8, W0=6, K=1 clause (j0 v ~j1 v ~j2) -> n0=10
    # Just use V=2, r_j=2 (B0=4), W0=2 (half=1, support [1,1]): check all u=(0,1,1), (0,0,2)
    # Even better: V=2, r_j=3 (B0=8), W0=6, clauses = [(0,1),(1,0)] with rho supported on [1, 2] via V=3?
    # Let's use a 2-var core A directly: V=2, K=1, r_j=3 (B0=8, W0=6) with clauses=[(0,1),(1,0)],
    # checking that rho(r) matches #sat(r-1) and ALL 3-splits satisfy the EXACT formula E_new - 4 E_old = 2(K_p - r_amp) * sum_{r<=u2} rho(r)!
    # Notice: for u = (0, u2, W0-u2) with 1 <= u2 <= 3 and r in [1, 4], W0 - u2 >= 3 >= r? Check strict W0-u2 > r when r in [1, 2]!
    # So pick clauses so rho(r) is supported on {1, 2}: (0, 0) [~j0] and (1, 1)? No: (~j0) & (~j2)...
    # Simple: V=2, r_j=3 (B0=8, W0=6): clause (~j0) & (~j1) gives j=0 (r=1) only; check exact formula directly with r_j=3, B0=8, W0=6!
    r_j = 3
    B0 = 1 << r_j  # 8
    W0 = 6
    V = 2
    clauses = [[(0, 0)], [(1, 0)]]  # size-1 clauses: sat ONLY at j=0 (r=1)! Wait n0 = 2*(2+2)=8
    # Actually 2 vars + 1 clause of size 2: (j0 v j1) -> wait with 3-bit j, use ~j0 in cl1, ~j1 in cl2 (K=2, c=6, n0=12)
    K = len(clauses)
    c = V + 2 * K
    n0 = 2 * c
    A = []
    for a in range(V):
        for pol in (1, 0):
            base7 = 7 ** a
            for ci, cl in enumerate(clauses):
                if (a, pol) in cl:
                    base7 += 7 ** (V + ci)
            wt = B0 * base7 + ((1 << a) if (a < r_j and pol == 0) else 0)
            A.append(wt)
    for ci in range(K):
        s1 = V + K + 2 * ci
        s2 = s1 + 1
        A.append(B0 * (7 ** s1))
        A.append(B0 * (7 ** s1 + 1 * (7 ** (V + ci))))
        A.append(B0 * (7 ** s2))
        A.append(B0 * (7 ** s2 + 2 * (7 ** (V + ci))))
    q0 = (
        sum(7 ** a for a in range(V))
        + sum(4 * (7 ** (V + ci)) for ci in range(K))
        + sum(7 ** (V + K + d) for d in range(2 * K))
    )
    q_core = (q0 + 1) * B0
    M_A = B0 * (7 ** (V + 3 * K))
    assert sum(A) < M_A and q_core < M_A
    assert all(w >= B0 > W0 for w in A)

    # Small r_amp = 2, K_p = r_amp + 2 = 4 to test the exact identity via full DP
    r_amp = 2
    K_p = r_amp + 2
    Z = [(1 << h) * M_A for h in range(r_amp)]
    p_big = (1 << r_amp) * M_A
    M_p = 2 * p_big
    P = [M_p] * K_p
    q = K_p * M_p + p_big + q_core
    d = q
    env = A + Z + [p_big] + P + [d]
    n_env = len(env)
    assert n_env == n0 + r_amp + K_p + 2
    assert all(w >= B0 > W0 for w in env)

    # Verify rho(r) on [1, W0] (here j=0 has r=1, count=1; plus j=4 (since var 2 absent!) Wait: j_2 isn't a variable so L_C in [0, 3], q_core - L_C = B0 - L_C in [5, 8], so make r_j=2!)
    # Re-do with r_j = 2 (B0 = 4, W0 = 3? No, we want W0 > 2*r_max): just set q_core = (q0 + 1)*B0 - 4 so r = 1!
    # Cleanest: make a 1-var core A with r_j = 1 (j0 in {0,1}), and just add B0 = 8, W0 = 6 directly!
    # Wait: if V=2, K=1, clause [(0,0), (1,0)], j=0 -> L_C = 3, q_core = q0*B0 + 4 => q_core - (q0*B0 + L_C) = 4 - L_C in [1, 4]!
    # That uses zero dummy j_2 bit!
    B0 = 8
    W0 = 6
    V = 2
    clauses = [[(0, 0), (1, 0)]]  # sat at (0,0)->r=1, (1,0)->r=2, (0,1)->r=3
    K = 1
    c = V + 2 * K
    n0 = 2 * c
    A = []
    for a in range(V):
        for pol in (1, 0):
            base7 = 7 ** a
            for ci, cl in enumerate(clauses):
                if (a, pol) in cl:
                    base7 += 7 ** (V + ci)
            wt = B0 * base7 + ((1 << a) if pol == 0 else 0)
            A.append(wt)
    for ci in range(K):
        s1 = V + K + 2 * ci
        s2 = s1 + 1
        A.append(B0 * (7 ** s1))
        A.append(B0 * (7 ** s1 + 1 * (7 ** (V + ci))))
        A.append(B0 * (7 ** s2))
        A.append(B0 * (7 ** s2 + 2 * (7 ** (V + ci))))
    q0 = (
        sum(7 ** a for a in range(V))
        + sum(4 * (7 ** (V + ci)) for ci in range(K))
        + sum(7 ** (V + K + d) for d in range(2 * K))
    )
    q_core = q0 * B0 + 4  # r = 4 - L_C: j=0 -> L_C=3 -> r=1; j=1 -> r=2; j=2 -> r=3!
    M_A = B0 * (7 ** (V + 3 * K))
    assert sum(A) < M_A and q_core < M_A
    r_amp = 2
    K_p = r_amp + 2
    Z = [(1 << h) * M_A for h in range(r_amp)]
    p_big = (1 << r_amp) * M_A
    M_p = 2 * p_big
    P = [M_p] * K_p
    q = K_p * M_p + p_big + q_core
    d = q
    env = A + Z + [p_big] + P + [d]
    n_env = len(env)
    # Check rho(r) directly via DP on A
    rho = [0] * (W0 + 1)
    for mask in range(1 << len(A)):
        s = sum(A[i] for i in range(len(A)) if (mask >> i) & 1)
        rv = q_core - s
        if 1 <= rv <= W0:
            assert mask.bit_count() == c
            rho[rv] += 1
    assert rho[1:] == [1, 1, 1, 0, 0, 0]

    # Exact rawBI via prefix/suffix DP for ALL 3-splits of W0 = 6!
    rold = raw_bi_all_dp(env + [W0], q)
    I_old = rold[n_env]
    E_old = sum(rold[:n_env])
    assert I_old == sum(rho[1:]) == 3
    for u1 in range(W0 // 3 + 1):
        for u2 in range(u1, (W0 - u1) // 2 + 1):
            u3 = W0 - u1 - u2
            rnew = raw_bi_all_dp(env + [u1, u2, u3], q)
            I_new = sum(rnew[n_env:])
            E_new = sum(rnew[:n_env])
            if u1 == 0 and u2 == 0:
                assert I_new - 4 * I_old == 0 and E_new - 4 * E_old == 0
            elif u1 == 0 and 1 <= u2 <= W0 // 2:
                want_e = 2 * (K_p - r_amp) * sum(rho[1:u2 + 1])
                assert I_new - 4 * I_old == 0
                assert E_new - 4 * E_old == want_e and want_e >= 4 * rho[1] > 0
            else:
                assert abs(E_new - 4 * E_old) <= 4 * n_env * sum(rho[1:])
    print(f"  Real constant-card WVG DP (n_env={n_env}, rho={rho[1:]}, ALL 3-splits of W0=6): PASS")


def main():
    check_ast_clean()
    test_type_l_u_and_inequalities()
    test_real_constant_card_wvg_dp()
    print("\nALL CHECKS PASSED")


if __name__ == "__main__":
    main()
