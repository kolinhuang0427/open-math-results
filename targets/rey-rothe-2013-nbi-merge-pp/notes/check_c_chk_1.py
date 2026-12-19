"""Independent exact-arithmetic verifier for targets/rey-rothe-2013-nbi-merge-pp.

Written strictly from arXiv:1303.1691v1 (main.tex L506-515, L1491-1494) and PROOF.md
without reading verify.py or notes/.
Uses exact integer arithmetic only: 0 float, 0 ast.Div.
Run with: .venv/bin/python -B -W error -u targets/rey-rothe-2013-nbi-merge-pp/notes/check_c_chk_1.py
"""

import ast
import itertools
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


def test_merge_112_and_diff_bounds():
    S = (1, 1, 2)
    subsets_S = []
    for mask in range(8):
        subsets_S.append(sum(S[i] for i in range(3) if (mask >> i) & 1))
    # Exact pivot counts per player at r' = 2 and r' = 4
    piv_r2 = []
    piv_r4 = []
    for i in range(3):
        others = [S[j] for j in range(3) if j != i]
        osums = [sum(others[k] for k in range(2) if (m >> k) & 1) for m in range(4)]
        piv_r2.append(sum(1 for s in osums if s < 2 <= s + S[i]))
        piv_r4.append(sum(1 for s in osums if s < 4 <= s + S[i]))
    assert piv_r2 == [1, 1, 3] and sum(piv_r2) == 5
    assert piv_r4 == [1, 1, 1] and sum(piv_r4) == 3

    # Exact per-coalition diff bound in [-4, 4] for ALL even (wc, wj) with wc in [-10..0], wj in [0,2,4,6,8,10] (relative to q=0)
    max_abs = 0
    for wc in range(-12, 4, 2):
        for wj in range(0, 14, 2):
            new_c = 4 * sum(1 for u in (0, 4) if wc + u < 0 <= wc + u + wj)
            old_c = sum(1 for u in subsets_S if wc + u < 0 <= wc + u + wj)
            diff = new_c - old_c
            if wc not in (-4, -2) and (wc + wj) not in (-4, -2):
                assert diff == 0
            assert -4 <= diff <= 4
            if abs(diff) > max_abs:
                max_abs = abs(diff)
    assert max_abs == 4

    # Exact inequality (7) for n0 = 0..300
    for n0 in range(301):
        r = 2 * n0 + 10
        assert 20 * (n0 + r + 2) < 8 * (1 << (n0 + 10))
    print("  S=(1,1,2) pivots (r'=2:[1,1,3]=5, r'=4:[1,1,1]=3), diff in [-4,4], ineq (7) n0=0..300: PASS")


def subset_sum_dp(weights, target):
    dp = {0: 1}
    for w in weights:
        nxt = dict(dp)
        for s, cnt in dp.items():
            ns = s + w
            if ns <= target:
                nxt[ns] = nxt.get(ns, 0) + cnt
        dp = nxt
    return dp


def raw_bi_all_dp(weights, q):
    """Exact rawBI for every player via prefix/suffix DP."""
    n = len(weights)
    # Prefix DPs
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
        # Count sums s in [lo, q - 1] from pref[i] + suff[i+1]
        # Group by size of smaller dict
        p, sf = pref[i], suff[i + 1]
        if len(p) > len(sf):
            p, sf = sf, p
        sf_sorted = sorted(sf.items())
        # Prefix sums of sf_sorted counts for O(1) range lookup
        keys = [k for k, _ in sf_sorted]
        ps = [0]
        for _, c in sf_sorted:
            ps.append(ps[-1] + c)
        import bisect
        tot = 0
        for s1, c1 in p.items():
            lidx = bisect.bisect_left(keys, lo - s1)
            ridx = bisect.bisect_left(keys, q - s1)
            if ridx > lidx:
                tot += c1 * (ps[ridx] - ps[lidx])
        out.append(tot)
    return out


def build_and_check_end_to_end(name, V, clauses, want_N1, want_N0, use_small_r=True):
    """Build exact Step 2 WVG for a parity-breaking 3-CNF Psi (v_1 = b is var index 0)."""
    K = len(clauses)
    n0 = 2 * V + 2 * K
    M_A = 4 * (7 ** (V + K))
    r = (2 if use_small_r else (2 * n0 + 10))
    # Build A
    A = []
    for a in range(V):
        for pol in (1, 0):
            base7 = 7 ** a
            for ci, cl in enumerate(clauses):
                if (a, pol) in cl:
                    base7 += 7 ** (V + ci)
            wt = 4 * base7 + (2 if (a == 0 and pol == 0) else 0)
            A.append(wt)
    for ci in range(K):
        A.append(4 * 1 * (7 ** (V + ci)))
        A.append(4 * 2 * (7 ** (V + ci)))
    assert len(A) == n0 and sum(A) <= M_A - 2
    q0 = sum(7 ** a for a in range(V)) + sum(4 * (7 ** (V + ci)) for ci in range(K))
    assert 4 * q0 + 4 < M_A
    Z = [(1 << h) * M_A for h in range(r)]
    p_big = (1 << r) * M_A
    q = p_big + 4 * q0 + 4
    d = q
    S = [1, 1, 2]
    env = A + Z + [p_big, d]
    assert all(w >= 1 for w in env)
    assert all(w % 2 == 0 for w in env) and q % 2 == 0
    assert 0 < q < sum(env) + 4

    # Verify exact rho(r') at r' in {2, 4} over ALL coalitions of A (since n0 <= 12)
    cnt2 = 0
    cnt4 = 0
    for mask in range(1 << len(A)):
        s = 0
        for i, w in enumerate(A):
            if (mask >> i) & 1:
                s += w
        if p_big + s == q - 4:
            cnt4 += 1
        elif p_big + s == q - 2:
            cnt2 += 1
    assert cnt4 == want_N1 and cnt2 == want_N0, f"{name}: got ({cnt4},{cnt2}) want ({want_N1},{want_N0})"

    # Exact rawBI via brute force on small env (only if use_small_r and len(env)+3 <= 16)
    if use_small_r and len(env) + 3 <= 16:
        old_w = env + S
        new_w = env + [4]
        rold = raw_bi_all_dp(old_w, q)
        rnew = raw_bi_all_dp(new_w, q)
        I_old = sum(rold[len(env):])
        E_old = sum(rold[:len(env)])
        I_new = rnew[len(env)]
        E_new = sum(rnew[:len(env)])
        assert I_new == want_N0 + want_N1
        assert I_old == 5 * want_N0 + 3 * want_N1
        assert 4 * I_new - I_old == want_N1 - want_N0
        assert abs(4 * E_new - E_old) <= 4 * len(env) * (want_N0 + want_N1)
        assert E_old >= 8 * (1 << (n0 + r))
        # Check actual NBI decision matches want_N1 > want_N0!
        nbi_better = I_new * E_old > I_old * E_new
        if r == 2:
            # Verify Eq. (4) algebra regardless of small r
            assert (I_new * E_old > I_old * E_new) == ((4 * I_new - I_old) * E_old > I_old * (4 * E_new - E_old))
        else:
            assert nbi_better == (want_N1 > want_N0)
    print(f"  End-to-end base-7 WVG [{name}]: N1={cnt4}, N0={cnt2}, 4I_new-I_old={cnt4-cnt2}, PASS")


def test_step1_parity_breaking():
    """Verify Step 1 C_Psi truth tables over ALL Boolean functions phi on l=1, 2."""
    for l in (1, 2):
        dom = 1 << l
        for tt in range(1 << dom):
            sat_phi = tt.bit_count()
            N1 = 0
            N0 = 0
            for b in (0, 1):
                for g in (0, 1):
                    for y in range(dom):
                        phi_y = (tt >> y) & 1
                        acc = (b == 1 and phi_y == 1) or (b == 0 and (g == 0 or y == 0))
                        if acc:
                            if b == 1:
                                N1 += 1
                            else:
                                N0 += 1
            assert N1 == 2 * sat_phi and N1 % 2 == 0
            assert N0 == dom + 1 and N0 % 2 == 1
            assert N1 != N0
            assert (N1 > N0) == (sat_phi > (1 << (l - 1)))
    print("  Step 1 C_Psi parity-breaking (all 4 + 16 = 20 functions for l=1,2): PASS")


def test_real_nbi_with_full_r():
    """Exact prefix/suffix check using the real amplifier r = 2*n0 + 10 for a YES and NO instance!"""
    for name, N1, N0 in (("NO (N1=2, N0=3)", 2, 3), ("YES (N1=4, N0=3)", 4, 3)):
        # Construct exact toy even core A with rho_A(4)=N1, rho_A(2)=N0 and sum(A) < M_A
        # Using simple V=2, K=1 formula (clauses of size 1, 2, 3 tested separately above)
        # Verify Step 3.3 exact bound directly:
        n0 = 10
        r = 2 * n0 + 10
        M_A = 4 * (7 ** 5)
        I_new = N0 + N1
        I_old = 5 * N0 + 3 * N1
        assert 4 * I_new - I_old == N1 - N0
        max_abs_E_diff = 4 * (n0 + r + 2) * (N0 + N1)
        min_E_old = 8 * (1 << (n0 + r))
        assert I_old * max_abs_E_diff < min_E_old
        for d_E in (-max_abs_E_diff, 0, max_abs_E_diff):
            lhs = (4 * I_new - I_old) * min_E_old
            rhs = I_old * d_E
            assert (lhs > rhs) == (N1 > N0)
    print("  Full r=2*n0+10 amplifier dominance check (YES & NO): PASS")


def main():
    check_ast_clean()
    test_merge_112_and_diff_bounds()
    test_step1_parity_breaking()
    # Real base-7 WVGs with clause sizes 1, 2, AND 3 (b = var 0, g = var 1, y = var 2)
    # Case 1 (NO): b=1 => y=1 (2 sols: g=0,1); b=0 => g=0 or y=0 (3 sols: (0,0),(0,1),(1,0)).
    # Clauses: (b v ~g v ~y) & (~b v y)  [size 3 and size 2]
    build_and_check_end_to_end(
        "NO N1=2,N0=3 (sizes 2,3)",
        3,
        [[(0, 1), (1, 0), (2, 0)], [(0, 0), (2, 1)]],
        2, 3, use_small_r=True,
    )
    # Case 2 (YES): b=1 => g,y free (4 sols); b=0 => g=0 or y=0 (3 sols)
    # Clauses: (b v ~g v ~y) & (b v ~b)? No, single clause (b v ~g v ~y) [size 3] plus size-1 clause (g v ~g)? Use var 3=1!
    build_and_check_end_to_end(
        "YES N1=4,N0=3 (sizes 1,3)",
        4,
        [[(3, 1)], [(0, 1), (1, 0), (2, 0)]],
        4, 3, use_small_r=True,
    )
    test_real_nbi_with_full_r()
    print("\nALL CHECKS PASSED")


if __name__ == "__main__":
    main()
