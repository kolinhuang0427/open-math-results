"""Pure-stdlib exact integer verifier for the disproof of the cycle-vs-path
conjecture rho_R(C_n) = rho_R(P_n) for n >= 6 (arXiv:1201.5340v1, Section 5).

Zero floats, zero complex numbers, zero ast.Div, zero ast.Pow, zero pow().
"""

import ast


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            if tname in ("float", "complex"):
                raise AssertionError(f"Forbidden constant type {tname} at line {node.lineno}")
        elif isinstance(node, ast.Div):
            raise AssertionError(f"Forbidden ast.Div at line {node.lineno}")
        elif isinstance(node, ast.Pow):
            raise AssertionError(f"Forbidden ast.Pow at line {node.lineno}")
        elif isinstance(node, ast.Call):
            fn = node.func
            if isinstance(fn, ast.Name) and fn.id in ("pow", "float", "complex"):
                raise AssertionError(f"Forbidden call {fn.id} at line {node.lineno}")


def brute_omega_check(a, is_cycle):
    n = len(a)
    for v in a:
        assert isinstance(v, int) and v >= 1
    checked = 0
    for mask in range(1, 1 << n):
        k = mask.bit_count()
        om = 0
        for i in range(n):
            if (mask >> i) & 1:
                if a[i] > om:
                    om = a[i]
                if is_cycle:
                    j = (i + 1) % n
                    if ((mask >> j) & 1) and a[i] + a[j] > om:
                        om = a[i] + a[j]
                elif i + 1 < n and ((mask >> (i + 1)) & 1) and a[i] + a[i + 1] > om:
                    om = a[i] + a[i + 1]
        if om < k:
            bad = [i for i in range(n) if (mask >> i) & 1]
            return False, bad, om, k, checked
        checked += 1
    return True, None, None, None, checked


def threshold_alpha(a, T, is_cycle):
    n = len(a)
    ok = [v <= T for v in a]
    if not any(ok):
        return 0, []
    if is_cycle and all(ok) and all(a[i] + a[(i + 1) % n] > T for i in range(n)):
        return n // 2, [(list(range(n)), n // 2)]
    if is_cycle:
        brk = 0
        while brk < n:
            prev = (brk - 1) % n
            if not ok[brk] or not ok[prev] or a[prev] + a[brk] <= T:
                break
            brk += 1
        order = [(brk + off) % n for off in range(n)]
    else:
        order = list(range(n))
    segs = []
    cur = []
    for i in order:
        if not ok[i]:
            if cur:
                segs.append((cur, (len(cur) + 1) // 2))
                cur = []
        else:
            if cur and a[cur[-1]] + a[i] > T:
                cur.append(i)
            else:
                if cur:
                    segs.append((cur, (len(cur) + 1) // 2))
                cur = [i]
    if cur:
        segs.append((cur, (len(cur) + 1) // 2))
    return sum(al for _, al in segs), segs


def prove_pn_lower_bound(n, target):
    a = [0] * n
    nodes = [0]
    found = [None]

    def alpha_and_frozen(T, pos):
        tot = 0
        fr = 0
        i = 0
        while i < n:
            v = a[i]
            if v == 0 or v > T:
                i += 1
                continue
            j = i
            while j + 1 < n and a[j + 1] != 0 and a[j + 1] <= T and a[j] + a[j + 1] > T:
                j += 1
            L = j - i + 1
            tot += (L + 1) >> 1
            if L & 1:
                touch_l = i > pos and a[i - 1] == 0
                touch_r = j + 1 >= pos and j + 1 < n and a[j + 1] == 0
                if not touch_l and not touch_r:
                    fr += 1
            i = j + 1
        return tot, fr

    def dfs(T, pos, cur_sum, assigned):
        nodes[0] += 1
        if found[0] is not None:
            return
        rem = n - assigned
        if rem == 0:
            found[0] = list(a)
            return
        if cur_sum + rem * T >= target:
            return
        k_need = cur_sum + rem * (T + 1) - (target - 1)
        if k_need < 0:
            k_need = 0
        al_T, fr_T = alpha_and_frozen(T, pos)
        if al_T > T:
            return
        if k_need > 2 * T - assigned - fr_T:
            return
        avail = 0
        for i in range(pos, n):
            if a[i] == 0:
                avail += 1
        if k_need > avail:
            return
        while pos < n and a[pos] != 0:
            pos += 1
        if pos == n:
            dfs(T + 1, 0, cur_sum, assigned)
            return
        if T == 1 and assigned == 0 and pos > (n - 1) // 2:
            if k_need == 0:
                dfs(2, 0, 0, 0)
            return
        a[pos] = T
        ok = True
        for U in range(T, n):
            al_U, _ = alpha_and_frozen(U, n)
            if al_U > U:
                ok = False
                break
        if ok:
            dfs(T, pos + 1, cur_sum + T, assigned + 1)
        a[pos] = 0
        if found[0] is not None:
            return
        if k_need <= avail - 1:
            dfs(T, pos + 1, cur_sum, assigned)

    dfs(1, 0, 0, 0)
    return found[0], nodes[0]


def suite_c13_witness():
    a = [7, 6, 4, 2, 6, 5, 3, 1, 4, 5, 7, 3, 4]
    assert len(a) == 13 and sum(a) == 57
    ok, bad, om, k, checked = brute_omega_check(a, True)
    assert ok and checked == (1 << 13) - 1, f"Failed on {bad}: om={om} < k={k}"
    # Verify threshold table explicitly for T=1..12
    for T in range(1, 13):
        al, segs = threshold_alpha(a, T, True)
        assert al == T, f"T={T}: expected alpha={T}, got {al} ({segs})"
    # Sanity check: all 13 rotations fail for P_13
    for r in range(13):
        rot = a[r:] + a[:r]
        ok_p, bad_p, om_p, k_p, _ = brute_omega_check(rot, False)
        assert not ok_p and om_p < k_p
    print(f"SUITE 1 PASSED: C_13 witness sum=57, all {checked} subsets OK, T=1..12 tight, 13 rotations fail P_13")


def suite_p13_witnesses():
    w1 = [1, 3, 5, 5, 5, 6, 3, 3, 6, 7, 2, 5, 7]
    w2 = [1, 6, 5, 2, 3, 6, 6, 3, 3, 6, 4, 4, 9]
    for w in (w1, w2):
        assert len(w) == 13 and sum(w) == 58
        ok, bad, om, k, checked = brute_omega_check(w, False)
        assert ok and checked == (1 << 13) - 1, f"Failed on {bad}: om={om} < k={k}"
    print("SUITE 2 PASSED: Both P_13 sum=58 witnesses pass all 8191 subsets")


def suite_small_pn_bounds():
    expected = [
        (1, 1), (2, 2), (3, 4), (4, 7), (5, 10),
        (6, 14), (7, 18), (8, 23), (9, 29), (10, 35),
    ]
    total_nodes = 0
    for n, tgt in expected:
        sol, nd = prove_pn_lower_bound(n, tgt)
        assert sol is None, f"Unexpected P_{n} < {tgt}: {sol}"
        total_nodes += nd
    # Sanity: verify solver finds P_10 = 35 when target = 36
    sol10, _ = prove_pn_lower_bound(10, 36)
    assert sol10 is not None and sum(sol10) == 35
    ok, _, _, _, _ = brute_omega_check(sol10, False)
    assert ok
    print(f"SUITE 3 PASSED: Pure-Python proof of rho_R(P_n) for n=1..10 ({total_nodes} nodes); P_10=35 witness OK")


def suite_bonus_cycles():
    # Bonus threshold-criterion checks (not used in the disproof of Conjecture 3)
    c15 = [2, 7, 6, 3, 3, 7, 7, 3, 2, 6, 5, 4, 8, 7, 5]
    c17 = [2, 9, 7, 4, 3, 7, 6, 4, 1, 5, 7, 9, 4, 5, 9, 8, 6]
    assert len(c15) == 15 and sum(c15) == 75
    assert 75 < (5 * 15 * 15 + 6 * 15 + 1) // 16
    for T in range(1, 15):
        al, _ = threshold_alpha(c15, T, True)
        assert al <= T, f"C_15 failed at T={T}: {al}"
    assert len(c17) == 17 and sum(c17) == 96
    assert 96 < (5 * 17 * 17 + 6 * 17 + 5) // 16
    for T in range(1, 17):
        al, _ = threshold_alpha(c17, T, True)
        assert al <= T, f"C_17 failed at T={T}: {al}"
    print("SUITE 4 PASSED: Bonus C_15 (75 < 76) and C_17 (96 < 97) pass all threshold checks")


def main():
    ast_self_audit(__file__)
    suite_c13_witness()
    suite_p13_witnesses()
    suite_small_pn_bounds()
    suite_bonus_cycles()
    print("ALL 4 SUITES PASSED")


if __name__ == "__main__":
    main()
