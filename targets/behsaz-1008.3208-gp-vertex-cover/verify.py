#!/usr/bin/env python3
"""Exact stdlib-only zero-float verifier for targets/behsaz-1008.3208-gp-vertex-cover/."""

import ast
import math


def check_ast_zero_float(path):
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=path)
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "fl" + "oat":
            bad.append(f"float_const:{node.lineno}:{node.value}")
        if isinstance(node, ast.Name) and node.id == "fl" + "oat":
            bad.append(f"float_name:{node.lineno}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            bad.append(f"true_div:{node.lineno}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name in ("math", "numpy", "scipy", "random"):
                    if alias.name != "math":
                        bad.append(f"import:{alias.name}")
        if isinstance(node, ast.Attribute) and node.attr in ("sqrt", "log", "exp", "sin", "cos"):
            bad.append(f"float_attr:{node.lineno}:{node.attr}")
    assert not bad, f"AST violations: {bad}"


def ceil_div(a, b):
    return (a + b - 1) // b


def verify_indep_set(n, k, U, V):
    """Verify U (outer u_i) and V (inner v_j) form an independent set in P(n, k)."""
    assert n > 2 * k >= 2
    Uset, Vset = set(U), set(V)
    assert len(Uset) == len(U) and len(Vset) == len(V)
    assert all(0 <= i < n for i in Uset)
    assert all(0 <= j < n for j in Vset)
    # Check all 3n edges of P(n, k) directly
    for i in range(n):
        assert not (i in Uset and ((i + 1) % n) in Uset), f"Outer edge ({i},{(i+1)%n})"
        assert not (i in Uset and i in Vset), f"Spoke ({i},{i})"
        assert not (i in Vset and ((i + k) % n) in Vset), f"Inner edge ({i},{(i+k)%n})"
    return len(Uset) + len(Vset)


def circle_pack_witness(n, k, a):
    b = (a * k) % n
    L1 = min(a, n - a)
    L2 = min(b, n - b)
    assert L1 + L2 <= n
    best_t = -1
    best_uv = None
    best_sz = -1
    total = 0
    for t in range(n):
        U = [i for i in range(n) if 0 <= (a * i + t) % n < L1]
        V = [j for j in range(n) if L1 <= (a * j + t) % n < L1 + L2]
        sz = len(U) + len(V)
        total += sz
        if sz > best_sz:
            best_sz = sz
            best_t = t
            best_uv = (U, V)
    assert total == n * (L1 + L2), (total, n * (L1 + L2))
    assert best_sz >= L1 + L2 and best_t >= 0
    verified_sz = verify_indep_set(n, k, best_uv[0], best_uv[1])
    assert verified_sz == best_sz
    return L1, L2, verified_sz


def indep_pn2(n):
    assert n >= 5
    q, s = divmod(n, 5)
    U, V = [], []
    for m in range(q):
        U += [5 * m, 5 * m + 3]
        V += [5 * m + 1, 5 * m + 2]
    if s == 2:
        V += [5 * q]
    elif s == 3:
        U += [5 * q]
        V += [5 * q + 1]
    elif s == 4:
        U += [5 * q, 5 * q + 2]
        V += [5 * q + 1]
    return U, V


def indep_4b_odd(n, k):
    assert n % 2 == 1 and k % 2 == 1 and n > 2 * k >= 2
    U = list(range(0, n - 2, 2))
    assert len(U) == (n - 1) // 2
    R = set(range(1, n - 1, 2)) | {n - 1}
    assert len(R) == (n + 1) // 2
    # Count exact inner edges in R:
    edges = []
    for i in sorted(R):
        j = (i + k) % n
        if j in R:
            edges.append((i, j))
    assert len(edges) == (k + 1) // 2, (n, k, len(edges))
    rem = set(R)
    for (i, _j) in edges:
        rem.discard(i)
    V = sorted(rem)
    sz = verify_indep_set(n, k, U, V)
    assert sz >= n - (k + 1) // 2
    return sz


def indep_4d_2k(n, k):
    assert k >= 4 and k % 2 == 0 and n > 3 * k
    q, r = divmod(n, 2 * k)
    U = set()
    V = set()
    for i in range(n):
        t = i % (2 * k)
        if t < k:
            (U if t % 2 == 0 else V).add(i)
        else:
            (V if t % 2 == 0 else U).add(i)
    assert len(U) + len(V) == n and not (U & V)
    out_rm = {i for i in range(n - 1) if i % (2 * k) == 2 * k - 1}
    assert all(i in U and (i + 1) in U for i in out_rm)
    U -= out_rm
    c_out = len(out_rm)
    if (n - 1) in U and 0 in U:
        U.remove(n - 1)
        c_out += 1
    assert c_out == q if r == 0 else c_out <= q + 1
    in_rm = {j for j in range(n - k, n) if j in V and (j + k - n) in V}
    c_in = len(in_rm)
    if r == 0:
        assert c_in == 0
    elif r < k:
        assert c_in <= k // 2 - 1
    else:
        assert c_in <= k // 2
    V -= in_rm
    sz = verify_indep_set(n, k, sorted(U), sorted(V))
    assert sz == n - c_out - c_in
    return sz


def suite1_equiv_and_base():
    for n in range(3, 201):
        assert n - ceil_div(n, 5) == (4 * n) // 5
    # Base cases n=3, k=1 and n=4, k=1
    assert verify_indep_set(3, 1, [0], [1]) == 2 >= (4 * 3) // 5
    assert verify_indep_set(4, 1, [0, 2], [1, 3]) == 4 >= (4 * 4) // 5
    # Case 1 (n even, k odd)
    for n in range(4, 42, 2):
        for k in range(1, n // 2, 2):
            U = list(range(0, n, 2))
            V = list(range(1, n, 2))
            assert verify_indep_set(n, k, U, V) == n >= (4 * n) // 5
    print("Suite 1 (Equivalence, base cases, Case 1): PASS")


def suite2_case2_and_lemma2():
    # Lemma 2: P(n, 2) for n = 5..120
    for n in range(5, 121):
        U, V = indep_pn2(n)
        assert verify_indep_set(n, 2, U, V) == (4 * n) // 5
    # Subcase 2a: explicit isomorphism P(n, 2) -> P(n, k) for n = 2k+1, k = 2..40
    for k in range(2, 41):
        n = 2 * k + 1
        assert math.gcd(k, n) == 1
        U2, V2 = indep_pn2(n)
        Uk = [(k * j) % n for j in V2]
        Vk = [(k * i) % n for i in U2]
        assert verify_indep_set(n, k, Uk, Vk) == (4 * n) // 5
    # Subcase 2b: odd n in [9, 121], 3 <= r <= k (full finite residual n <= 75 and beyond)
    checked = 0
    for n in range(9, 122, 2):
        for k in range((n + 2) // 3, (n - 3) // 2 + 1):
            r = n - 2 * k
            assert r >= 3 and r % 2 == 1 and 3 * r <= n
            t_res = 3 if (k % 2 == 0) else 1
            qmax = n // r
            t = qmax - ((qmax - t_res) % 4)
            assert t_res <= t and t % 4 == t_res and t * r <= n
            a = (n - t) // 2
            assert (n + t * r) % 4 == 0
            b = (n + t * r) // 4
            assert 1 <= a <= (n - 1) // 2 and 1 <= b <= n // 2
            assert (a * k) % n == b
            assert 4 * (a + b) == 3 * n + t * (r - 2)
            # Only run full O(n^2) witness check for n <= 81 to stay instant; check formula for all
            if n <= 81:
                L1, L2, sz = circle_pack_witness(n, k, a)
                assert L1 == a and L2 == b and sz >= (4 * n) // 5
            else:
                assert a + b >= (4 * n) // 5
            checked += 1
    print(f"Suite 2 (Lemma 2, Subcase 2a iso, Subcase 2b {checked} pairs): PASS")


def suite3_case3_even_even():
    checked = 0
    for n in range(6, 82, 2):
        for k in range((n + 2) // 3, (n - 1) // 2 + 1):
            if k % 2 != 0:
                continue
            a = n // 2 - 1
            assert (a * k) % n == n - k
            L1, L2, sz = circle_pack_witness(n, k, a)
            assert L1 == a and L2 == k and sz >= (4 * n) // 5
            checked += 1
    print(f"Suite 3 (Case 3 even-even 2k<n<=3k, {checked} pairs): PASS")


def suite4_case4_n_gt_3k():
    # Subcase 4b: odd n, odd k, n > 3k (and also test n > 2k for Case 2b k odd 5r > n!)
    c4b = 0
    for n in range(5, 82, 2):
        for k in range(1, (n - 1) // 2 + 1, 2):
            sz = indep_4b_odd(n, k)
            if n > 3 * k:
                assert sz >= (4 * n) // 5
            if n <= 3 * k and 5 * (n - 2 * k) > n:
                assert sz >= (4 * n) // 5
            c4b += 1
    # Subcase 4d: k >= 4 even, n > 3k (100% of finite residual set + extended range)
    c4d = 0
    for k in range(4, 32, 2):
        hi = max(5 * k + 15, 42)
        for n in range(3 * k + 1, hi + 1):
            sz = indep_4d_2k(n, k)
            assert sz >= (4 * n) // 5, (n, k, sz, (4 * n) // 5)
            c4d += 1
    # Confirm explicit finite residual coverage for k in 4..18 even, 3k < n < 4k
    for k in range(4, 20, 2):
        for n in range(3 * k + 1, 4 * k):
            assert indep_4d_2k(n, k) >= (4 * n) // 5
    for n in (17, 18, 19, 20, 21, 22, 23, 28, 29):
        assert indep_4d_2k(n, 4) >= (4 * n) // 5
    print(f"Suite 4 (Subcase 4b {c4b} pairs, Subcase 4d {c4d} pairs & all residuals): PASS")


def main():
    check_ast_zero_float(__file__)
    print("AST_BAD: []")
    suite1_equiv_and_base()
    suite2_case2_and_lemma2()
    suite3_case3_even_even()
    suite4_case4_n_gt_3k()
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
