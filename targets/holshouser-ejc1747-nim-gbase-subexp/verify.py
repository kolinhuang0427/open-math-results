"""Pure-integer exact verifier for Holshouser & Reiter (E-JC 2003, #N7) g-base growth refutation.

Verifies using exact integer arithmetic only (zero floats, zero divisions, zero ** ops):
1. Literal game-table F(N, x) from the move rule (N, x) -> (N - k, f(k)) (p. 1 & p. 3),
   the direct recursion for g(N) (p. 4), the generating algorithm for B_f and g' (pp. 2-3),
   and greedy representation g_bar(N) (Definition 3), verifying exact identity
   g_table(N) == g_rec(N) == g'(g_bar(N)) on f(n) = n^2 for all 1 <= N <= 220.
2. Theorem 1 (f(n) = n^2): exact generating algorithm up to k = 500, verifying
   g'(b_k) == b_k, g-base slow-growth condition b_{k+1} <= 2*b_k, exact integer bounds
   4*b_k >= k*k + 1 (all k >= 0), b_k <= (k+1)*(k+1) (all k >= 0), and b_k <= k*k (all k >= 2),
   plus exact agreement with direct g(N) on all N <= 2500.
3. Theorem 2 (concrete dyadic-block instance): explicit strictly increasing f constructed
   from K_0 = 1, K_m = 4 * K_{m-1} + 2 (i.e. K_1=6, K_2=26, K_3=106, K_4=426), verifying
   strict monotonicity of f, g'(b_k) == b_k, the Claim b_k <= 2^m * (k + 1) for all
   0 <= k <= K_{m+1} (m = 1, 2, 3), and exact agreement with the literal game table F(N, x)
   for all 1 <= N <= 200.
4. Proposition 3(b) & Holshouser-Reiter sanity checks: Fibonacci Nim f(n) = 2*n satisfies
   2*b_{k+1} >= 3*b_k and 2^{k-1}*b_k >= 2*3^{k-1} for k = 1..60; Example 3 (f(1)=4, f(n)=2)
   matches Holshouser & Reiter p. 7 (B_f = Z^+, g periodic of period 4).
5. Hardened AST self-audit forbidding float, complex, Decimal, Fraction, Div, FloorDiv,
   Pow, eval, exec, compile, __import__, Attribute access to banned names, and unapproved imports.
"""

import ast
from pathlib import Path


def ipow2(exp):
    """Exact integer 2^exp without ** (ast.Pow)."""
    res = 1
    for _ in range(exp):
        res = res + res
    return res


def ipow(base, exp):
    """Exact integer base^exp without ** (ast.Pow)."""
    res = 1
    for _ in range(exp):
        res *= base
    return res


def compute_g_from_game_table(f, n_max):
    """Literal p. 3 game-position table F(N, x):
    F(0, x) = 0; for N >= 1, F(N, x) = 1 iff some k in 1..min(N, x) has F(N - k, f(k)) == 0.
    g(N) = min {x >= 1 : F(N, x) == 1}.
    Note: for any fixed N >= 1, F(N, x) = 1 whenever x >= N, so we store F(N, x) for 1 <= x <= N
    and interpret F(N, x) = 1 for x > N (and F(0, x) = 0 for all x >= 1).
    """
    # F_row[N][x] for 1 <= x <= N
    f_row = [None] * (n_max + 1)
    g_table = [0] * (n_max + 1)

    def eval_F(n_val, x_val):
        if n_val == 0:
            return 0
        if x_val >= n_val:
            return 1
        return f_row[n_val][x_val]

    for n_val in range(1, n_max + 1):
        row = [0] * (n_val + 1)
        found_zero_move = False
        first_one = 0
        for x_val in range(1, n_val + 1):
            # Check new move k = x_val: (n_val, x_val) -> (n_val - x_val, f(x_val))
            if eval_F(n_val - x_val, f(x_val)) == 0:
                found_zero_move = True
            row[x_val] = 1 if found_zero_move else 0
            if row[x_val] == 1 and first_one == 0:
                first_one = x_val
        assert first_one >= 1
        # Verify monotonicity of F(N, x) in x (finite block of 0s then all 1s)
        for x_val in range(1, n_val + 1):
            expected = 0 if x_val < first_one else 1
            assert row[x_val] == expected
        f_row[n_val] = row
        g_table[n_val] = first_one
    return g_table


def compute_g_direct(f, n_max):
    """Exact p. 4 direct recursion: g(1)=1, g(2)=2;
    for k >= 3, g(k) is smallest x in 1..k with f(x) < g(k - x) (g(0) = infinity).
    """
    g = [0] * (n_max + 1)
    g[1] = 1
    if n_max >= 2:
        g[2] = 2
    for k in range(3, n_max + 1):
        val = k
        for x in range(1, k):
            if f(x) < g[k - x]:
                val = x
                break
        g[k] = val
    return g


def g_bar(base_list, n_val):
    """Exact greedy representation smallest summand g_bar(N) (Definition 3, p. 2)."""
    rem = n_val
    last = 0
    for idx in range(len(base_list) - 1, -1, -1):
        b = base_list[idx]
        if b <= rem:
            rem -= b
            last = b
            if rem == 0:
                return last
    raise AssertionError(f"Failed to represent {n_val}")


def generate_bf_general(f, k_max):
    """Exact pp. 2-3 general Generating g-bases algorithm (no monotonicity shortcut)."""
    b_list = [1, 2]
    gp = {1: 1, 2: 2}
    for k in range(1, k_max):
        bk = b_list[k]
        gpbk = gp[bk]
        bi = None
        for b in b_list:
            if gp[b] == b and f(b) >= gpbk:
                bi = b
                break
        if bi is None:
            break
        bk1 = bk + bi
        assert bk1 <= bk + bk, f"g-base violation at k={k}"
        best = bk1
        for x_bar in range(1, bk):
            if f(bi + x_bar) < gp[g_bar(b_list, bk - x_bar)]:
                best = bi + x_bar
                break
        b_list.append(bk1)
        gp[bk1] = best
    return b_list, gp


def generate_bf_monotone(f, k_max):
    """Fast Lemma 1 recurrence for non-decreasing f with f(n) >= n (cross-checked against general)."""
    b_list = [1, 2]
    ptr = 0
    for k in range(1, k_max):
        bk = b_list[k]
        while ptr <= k and f(b_list[ptr]) < bk:
            ptr += 1
        assert ptr <= k, f"f(b_k) < b_k at k={k}"
        bk1 = bk + b_list[ptr]
        assert bk1 <= bk + bk
        b_list.append(bk1)
    return b_list


def suite1_literal_game_table():
    f_sq = lambda n: n * n
    n_lim = 220
    g_tbl = compute_g_from_game_table(f_sq, n_lim)
    g_dir = compute_g_direct(f_sq, n_lim)
    assert g_tbl == g_dir, "Table F(N,x) disagrees with p. 4 direct recursion"

    # Generate B_f using the exact general pp. 2-3 algorithm (no monotonicity shortcut)
    b_list, gp = generate_bf_general(f_sq, 35)
    assert b_list[-1] > n_lim
    # Check exact Main Theorem identity g(N) == g'(g_bar(N)) for all 1 <= N <= n_lim
    for n_val in range(1, n_lim + 1):
        gb = g_bar(b_list, n_val)
        assert g_tbl[n_val] == gp[gb] == gb, (n_val, g_tbl[n_val], gp[gb], gb)
    # Verify initial terms listed in COUNTEREXAMPLE.md
    assert b_list[:8] == [1, 2, 4, 6, 10, 14, 18, 24]
    print(f"SUITE1_OK literal_game_table_N={n_lim} B_f_prefix={b_list[:8]}")


def suite2_theorem1_quadratic():
    f_sq = lambda n: n * n
    # Cross-check general algorithm against monotone Lemma 1 algorithm up to k = 55
    b_gen, gp_gen = generate_bf_general(f_sq, 55)
    b_mon = generate_bf_monotone(f_sq, 500)
    assert b_gen == b_mon[:56]
    assert all(gp_gen[b] == b for b in b_gen)

    # Check Theorem 1 exact pure-integer bounds for all k = 0..500
    for k, bk in enumerate(b_mon):
        assert 4 * bk >= k * k + 1, f"Lower bound failed at k={k}: 4*{bk} < {k*k+1}"
        assert bk <= (k + 1) * (k + 1), f"Upper bound (k+1)^2 failed at k={k}: {bk}"
        if k >= 2:
            assert bk <= k * k, f"Upper bound k^2 failed at k={k}: {bk}"
        if k >= 1:
            assert b_mon[k - 1] < bk <= 2 * b_mon[k - 1]

    # Cross-check direct g(N) up to N = 2500
    n_dir = 2500
    g_dir = compute_g_direct(f_sq, n_dir)
    for n_val in range(1, n_dir + 1):
        assert g_dir[n_val] == g_bar(b_mon, n_val)
    b_in_range = [b for b in b_mon if b <= n_dir]
    for b in b_in_range:
        assert g_dir[b] == b
    print(
        f"SUITE2_OK theorem1_k_max=500 b_500={b_mon[500]} "
        f"direct_g_checked_N={n_dir} base_elems_in_range={len(b_in_range)}"
    )


def suite3_theorem2_dyadic():
    # Concrete strictly increasing K_m sequence: K_0 = 1, K_m = 4*K_{m-1} + 2
    # K = [1, 6, 26, 106, 426]
    k_seq = [1]
    for _ in range(4):
        k_seq.append(4 * k_seq[-1] + 2)
    assert k_seq == [1, 6, 26, 106, 426]

    # L_m = 2^{m+1} * K_{m+1} for m = 1, 2, 3 (and extend cleanly for m >= 4)
    def l_val(m):
        while len(k_seq) <= m + 1:
            k_seq.append(4 * k_seq[-1] + 2)
        return ipow2(m + 1) * k_seq[m + 1]

    def f_dyadic(n):
        if n == 1:
            return 1
        # Find unique m >= 1 with 2^{m-1} < n <= 2^m without divisions
        m = 1
        hi = 2
        while n > hi:
            m += 1
            hi = hi + hi
        return l_val(m) + n

    # Check strict monotonicity and f(n) >= n for n = 1..500
    prev = 0
    for n in range(1, 501):
        val = f_dyadic(n)
        assert val > prev and val >= n
        prev = val

    # Cross-check general algorithm vs monotone up to k = 45
    b_gen, gp_gen = generate_bf_general(f_dyadic, 45)
    b_mon = generate_bf_monotone(f_dyadic, k_seq[4])
    assert b_gen == b_mon[:46]
    assert all(gp_gen[b] == b for b in b_gen)

    # Verify literal game-table F(N, x) agreement on 1 <= N <= 200
    g_tbl = compute_g_from_game_table(f_dyadic, 200)
    for n_val in range(1, 201):
        assert g_tbl[n_val] == g_bar(b_mon, n_val)

    # Verify Claim of Theorem 2: b_k <= 2^m * (k + 1) for all 0 <= k <= K_{m+1}, m = 1, 2, 3
    for m in (1, 2, 3):
        two_m = ipow2(m)
        limit_k = k_seq[m + 1]
        for k in range(0, limit_k + 1):
            assert b_mon[k] <= two_m * (k + 1), (m, k, b_mon[k], two_m * (k + 1))

    print(
        f"SUITE3_OK theorem2_dyadic K={k_seq[:5]} "
        f"b_K2={b_mon[k_seq[2]]} b_K3={b_mon[k_seq[3]]} b_K4={b_mon[k_seq[4]]}"
    )


def suite4_prop3_and_paper_examples():
    # Proposition 3(b): Fibonacci Nim f(n) = 2*n (c = 2)
    f_fib = lambda n: 2 * n
    b_fib = generate_bf_monotone(f_fib, 60)
    # First terms must be Fibonacci 1, 2, 3, 5, 8, 13, 21, 34
    assert b_fib[:8] == [1, 2, 3, 5, 8, 13, 21, 34]
    for k in range(1, 60):
        assert 2 * b_fib[k + 1] >= 3 * b_fib[k]
    for k in range(1, 61):
        assert ipow(2, k - 1) * b_fib[k] >= 2 * ipow(3, k - 1)

    # Sanity check Holshouser & Reiter Example 3 (p. 7): f(1) = 4, f(n) = 2 for n >= 2
    f_ex3 = lambda n: 4 if n == 1 else 2
    b_ex3, gp_ex3 = generate_bf_general(f_ex3, 40)
    assert b_ex3 == list(range(1, 42))
    g_tbl_ex3 = compute_g_from_game_table(f_ex3, 41)
    for n_val in range(1, 42):
        assert g_tbl_ex3[n_val] == gp_ex3[n_val]
    # Check period-4 pattern from p. 7: g(1)=1, and for k>=0: g(2+4k)=2, g(3+4k)=3, g(4+4k)=4, g(5+4k)=2
    assert g_tbl_ex3[1] == 1
    for k in range(0, 10):
        assert g_tbl_ex3[2 + 4 * k] == 2
        assert g_tbl_ex3[3 + 4 * k] == 3
        assert g_tbl_ex3[4 + 4 * k] == 4
        assert g_tbl_ex3[5 + 4 * k] == 2
    print(f"SUITE4_OK fib_b60={b_fib[60]} example3_verified_N=41")


def ast_self_audit():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    allowed_imports = {"ast", "pathlib"}
    banned_names = {
        "float", "complex", "Decimal", "Fraction",
        "eval", "exec", "compile", "__import__",
        "math", "cmath", "decimal", "fractions",
    }
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in {"float", "complex"}:
            bad.append(("const", node.lineno, type(node.value).__name__))
        elif isinstance(node, ast.Name) and node.id in banned_names:
            bad.append(("name", node.lineno, node.id))
        elif isinstance(node, ast.Attribute) and node.attr in banned_names:
            bad.append(("attr", node.lineno, node.attr))
        elif isinstance(node, (ast.BinOp, ast.AugAssign)) and isinstance(
            node.op, (ast.Div, ast.FloorDiv, ast.Pow)
        ):
            bad.append(("op", node.lineno, type(node.op).__name__))
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] not in allowed_imports:
                    bad.append(("import", node.lineno, alias.name))
        elif isinstance(node, ast.ImportFrom):
            if node.module and node.module.split(".")[0] not in allowed_imports:
                bad.append(("from_import", node.lineno, node.module))
    assert not bad, f"AST self-audit failed: {bad}"
    print("AST_SELF_AUDIT=PASS")


def main():
    suite1_literal_game_table()
    suite2_theorem1_quadratic()
    suite3_theorem2_dyadic()
    suite4_prop3_and_paper_examples()
    ast_self_audit()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
