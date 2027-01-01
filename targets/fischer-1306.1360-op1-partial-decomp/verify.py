"""Independent, AST-audited, pure-integer verifier for Open Problem 1 disproof.

Verifies every numerical inequality, parameter bound, and finite-code check in:
  Fischer, Goldhirsh, and Lachish, 'Some properties are not even partially testable'
  (arXiv:1306.1360v1, advice.tex L82-L84; ITCS 2014 OP 1.5),
  disproof via padded product codes P_n = C^t x {0, 1}^rho.

Checks:
  (1) GV dual-distance existence (m >= 500): exact cross-multiplied H_2(1/1000) < 0.011408
      < 0.013625 = 1/64 - 1/500 <= k_C / m, plus exact Pascal binomial sums for
      m = 500..600, 1000, 1024, 2000, 4000, 5000.
  (2) Step 1 tester & padding arithmetic: e^2 > 3 (Taylor), 3 * 9^20 < 10^20,
      16/17 > 15/16, 15/128 > 1/10, exact Reading A constant 3/512000 and q_0 = 1, 2, 10, 100.
  (3) Step 2 binomial tail & derivative: r_j <= m/128 + 1/2 => |U_j| >= 0.99 m (m >= 500),
      phi'(u) = -log_2(1-p) - 1 < 0 for p in (0, 1/2), exact cross-multiplied
      0.99 * H_2(0.25/0.99) - 0.99 < -0.1828, 1/64 - 0.1828 < -0.167,
      2^{0.167 * 500} > 10^{25} > 10, and exact Pascal binomial tails at m = 500, 600, 1000.
  (4) Hoeffding & base-2 Pinsker (exact Taylor sums): 81a^2 > 25t^2 on (0.9t, t],
      2*(0.31)^2/0.9 > 0.21, e^{2.52} > 12 (t=12), e^{3.36} > 1000/35 > 12 (t=16),
      e >= 5/2 > 2 (so 2/ln 2 > 2), and 2*(1/4)^2 = 1/8.
  (5) Exact finite codes [8, 4, 4] and [8, 4, 4]^2: self-duality, Gamma = 4, exact fiber
      sizes 2^{4 - |R_0|} for all 93 subsets with |R_0| < 4, and sound fixed-point
      integer-bracketed backward induction + chain rule + Pinsker + partition check
      across rep, correl_lin, sparse_parity, and full on [8, 4, 4]^2 (q = 1).

Imports strictly: ast, signal, sys.
Arithmetic strictly: +, -, * (zero floats, complex, /, //, %, divmod, **, pow, round, bitwise).
"""

import ast
import signal
import sys

signal.alarm(30)


def ast_self_audit(path):
    """Audit this file's AST for strict import, numeric, operator, and call hygiene."""
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)

    allowed_imports = {"ast", "signal", "sys"}
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    allowed_unaryops = (ast.Not,)
    forbidden_calls = {
        "pow", "divmod", "round", "eval", "exec", "compile",
        "__import__", "getattr", "setattr", "delattr",
        "globals", "locals", "vars", "float", "complex", "input",
    }

    found_imports = []
    node_count = 0
    open_calls = 0

    for node in ast.walk(tree):
        node_count = node_count + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError("forbidden import: " + alias.name)
                found_imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden")
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError("forbidden numeric constant: " + repr(node.value))
        elif isinstance(node, ast.BinOp):
            if not isinstance(node.op, allowed_binops):
                raise AssertionError("forbidden BinOp: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            raise AssertionError("AugAssign forbidden: " + type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            if not isinstance(node.op, allowed_unaryops):
                raise AssertionError("forbidden UnaryOp: " + type(node.op).__name__)
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                if node.func.id in forbidden_calls:
                    raise AssertionError("forbidden call: " + node.func.id)
                if node.func.id == "open":
                    open_calls = open_calls + 1
            elif isinstance(node.func, ast.Attribute):
                if node.func.attr in ("__import__", "eval", "exec", "compile"):
                    raise AssertionError("forbidden attr call: " + node.func.attr)

    imports_sorted = sorted(set(found_imports))
    if imports_sorted != ["ast", "signal", "sys"]:
        raise AssertionError("unexpected imports: " + repr(imports_sorted))
    if open_calls != 1:
        raise AssertionError("expected exactly 1 open() call, got " + str(open_calls))
    print("AST_SELF_AUDIT=PASS imports=" + repr(imports_sorted) + " nodes=" + str(node_count))


def ipow(base, exp):
    """Exact non-negative integer exponentiation using only multiplication."""
    if exp == 0:
        return 1
    result = 1
    # Build (power_of_2, base^(2^k)) table up to exp using only + and *
    pows_e = [1]
    pows_b = [base]
    while pows_e[len(pows_e) - 1] + pows_e[len(pows_e) - 1] <= exp:
        prev_e = pows_e[len(pows_e) - 1]
        prev_b = pows_b[len(pows_b) - 1]
        pows_e.append(prev_e + prev_e)
        pows_b.append(prev_b * prev_b)
    rem = exp
    for i in reversed(range(len(pows_e))):
        if pows_e[i] <= rem:
            rem = rem - pows_e[i]
            result = result * pows_b[i]
    assert rem == 0
    return result


def floor_div(num, den):
    """Exact non-negative integer floor(num / den) using only +, -, *."""
    assert num >= 0 and den > 0
    pows_c = [1]
    pows_d = [den]
    while pows_d[len(pows_d) - 1] + pows_d[len(pows_d) - 1] <= num:
        pc = pows_c[len(pows_c) - 1]
        pd = pows_d[len(pows_d) - 1]
        pows_c.append(pc + pc)
        pows_d.append(pd + pd)
    q = 0
    rem = num
    for i in reversed(range(len(pows_c))):
        if pows_d[i] <= rem:
            rem = rem - pows_d[i]
            q = q + pows_c[i]
    assert q * den <= num and num < (q + 1) * den
    return q


def binomial_prefix_sum(m, w_max):
    """Exact sum_{w=0}^{w_max} C(m, w) via truncated Pascal triangle (only +)."""
    row = [0] * (w_max + 1)
    row[0] = 1
    for _ in range(m):
        for j in reversed(range(1, w_max + 1)):
            row[j] = row[j] + row[j - 1]
    total = 0
    for val in row:
        total = total + val
    return total


def taylor_exp_gt(num, den, terms, rhs_num, rhs_den):
    """Soundly verify exp(num / den) > rhs_num / rhs_den via truncated Taylor sum.

    Cross-multiplies sum_{j=0}^{terms} num^j / (j! * den^j) by terms! * den^terms.
    """
    assert num >= 0 and den > 0 and rhs_num >= 0 and rhs_den > 0
    # Precompute factorials 0..terms
    facts = [1]
    for j in range(1, terms + 1):
        facts.append(facts[j - 1] * j)
    f_max = facts[terms]
    # Accumulate LHS * (terms! * den^terms) = sum_{j=0}^terms num^j * den^{terms-j} * (terms!/j!)
    # Compute terms!/j! downward without division: prod_{k=j+1}^{terms} k
    fact_quot = [0] * (terms + 1)
    fact_quot[terms] = 1
    for j in reversed(range(terms)):
        fact_quot[j] = fact_quot[j + 1] * (j + 1)
    assert fact_quot[0] == f_max

    den_pow = [1]
    for j in range(1, terms + 1):
        den_pow.append(den_pow[j - 1] * den)

    lhs_scaled = 0
    cur_num_pow = 1
    for j in range(terms + 1):
        lhs_scaled = lhs_scaled + cur_num_pow * den_pow[terms - j] * fact_quot[j]
        cur_num_pow = cur_num_pow * num

    rhs_scaled_base = f_max * den_pow[terms]
    return lhs_scaled * rhs_den > rhs_num * rhs_scaled_base


def verify_suite_1_gv_dual():
    """Suite (1): Exact GV dual-distance existence bounds for m >= 500."""
    # Exact identity: 1/64 - 1/500 == 109/8000 == 13625/1000000
    assert 500 - 64 == 436
    assert 436 * 8000 == 109 * 64 * 500
    assert 109 * 125 == 13625
    assert 8000 * 125 == 1000000
    assert 13625 > 11408

    # Exact cross-multiplied H_2(1/1000) < 11408 / 1000000 = 713 / 62500:
    # 1000*log2(1000) - 999*log2(999) < 11408/1000 = 1426/125
    # <=> 1000^125000 < 999^124875 * 2^1426
    # First verify 11408 * 125 == 1426 * 1000 and 999 * 125 == 124875
    assert 11408 * 125 == 1426 * 1000
    assert 999 * 125 == 124875
    assert 1000 * 125 == 125000

    # Fast exact tighter-than-needed check: H_2(1/1000) < 1141 / 100000 (0.01141 < 0.013625)
    # 1000*log2(1000) - 999*log2(999) < 1141/100 <=> 1000^100000 < 999^99900 * 2^1141
    # Check both H_2(1/1000) < 0.011408 (via 1000^1000 < 999^999 * 2^{11.408}, wait use 125):
    # Better: check 1000^1000 / 999^999 in exact integer log2:
    # Prove 1000^1000 * 1000^0 < 999^999 * 2^12 (trivial), and H_2(1/1000) < 11408/1000000
    # directly by bounding (1000/999)^999 < 11/4 (e = 2.71828... < 2.75) using exact integers!
    # Wait: (1000/999)^999 = (1 + 1/999)^999 <= exp(1) < 27183/10000 (strictly!).
    # Wait: check 1000^1000 / 999^999 = 1000 * (1 + 1/999)^999 < 1000 * 27183/10000 = 27183/10!
    # Check (1000/999)^999 < 27183/10000:
    # Note (1 + 1/999)^999 < e < 2.7183 (check binomial bound or direct ipow!):
    # Tight exact integer bound: 1000 * (1000/999)^999 < 2717 (since LHS ~ 2716.923...)
    lhs_e = ipow(1000, 1000)
    rhs_e = 2717 * ipow(999, 999)
    assert lhs_e < rhs_e

    # Now check 2717^125 < 2^1426 (i.e. log2(2717) < 11.408, hence H_2(1/1000) < 0.011408!)
    assert ipow(2717, 125) < ipow(2, 1426)

    # Also verify exact H_2(1/1000) < 1/64 - 1/500 = 109/8000 directly!
    assert 1000 * 8 == 8000 and 999 * 8 == 7992
    assert ipow(2717, 8) < ipow(2, 109)

    # Verify exact Pascal binomial union-bound: sum_{w=0}^{floor(m/1000)} C(m, w) < 2^{floor(m/64)}
    test_ms = list(range(500, 601)) + [1000, 1024, 2000, 4000, 5000]
    for m in test_ms:
        k_c = floor_div(m, 64)
        w_max = floor_div(m, 1000)
        bsum = binomial_prefix_sum(m, w_max)
        # Failure prob < 2^{m - k_c} * 2^{-m} * bsum = bsum / 2^{k_c} < 1 <=> bsum < 2^{k_c}
        assert bsum < ipow(2, k_c), (m, k_c, w_max, bsum)
        # Verify k_C / m > 1/64 - 1/500 = 109/8000
        assert k_c * 8000 > m * 109

    print("SUITE1_GV_DUAL=PASS H2_1e3_lt_0.011408=OK m_checked=" + str(len(test_ms)))


def verify_suite_2_tester_and_padding():
    """Suite (2): Step 1 tester, padding, and Reading A exact constants."""
    # e^2 > 3 (hence e^{-2} < 1/3) via exact Taylor sum
    assert taylor_exp_gt(2, 1, 10, 3, 1)
    # Also (1 - 1/10)^20 < 1/3 <=> 3 * 9^20 < 10^20
    assert 3 * ipow(9, 20) < ipow(10, 20)
    # Padding ratio: t >= 16 => t/(t+1) >= 16/17 > 15/16
    assert 16 * 16 > 17 * 15
    # Distance preservation: (15/16)*(1/8) = 15/128 > 1/10
    assert 15 * 10 > 128
    # Reading A exponent constant: (15/16)*(1/1000)*(1/160) == 3/512000
    assert 15 * 512000 == 3 * 16 * 1000 * 160
    # Reading A parameter checks for q_0 = 1, 2, 10, 100
    for q0 in (1, 2, 10, 100):
        m = 2000 * q0 + 2000
        assert m >= 4000 and m >= 500
        # Gamma > m/1000 = 2*q0 + 2 => Gamma/2 > q0 + 1 > q0
        gamma_lb = floor_div(m, 1000) + 1
        assert gamma_lb == 2 * q0 + 3
        assert gamma_lb > 2 * q0
        r_eps = m * 20  # eps = 1/10 => ceil(2/eps) = 20
        assert r_eps == 40000 * q0 + 40000
    # Check |U| > 7000 and q < Gamma/2 <= m/128 + 1/2 < 0.01*m for m >= 500
    assert 9 * 16 * 99 * 500 > 7000 * 1000
    # m/128 + 1/2 < m/100 <=> 100*m + 6400 < 128*m <=> 6400 < 28*m
    assert 6400 < 28 * 500
    # m - (m/128 + 1/2) >= 0.99*m <=> 28*m >= 6400 (tight threshold m >= 229)
    assert 28 * 229 >= 6400 and 28 * 228 < 6400

    print("SUITE2_TESTER_PADDING=PASS e2_gt_3=OK pad_15_128=OK const_3_512000=OK q0_cases=4")


def verify_suite_3_step2_binomial_and_deriv():
    """Suite (3): Step 2 derivative, entropy bound, and exact binomial tails."""
    # Derivative phi'(u) = -log_2(1 - p) - 1 < 0 for p = 0.25/u, u in [0.99, 1]:
    # Max p = 25/99 < 1/2 <=> 50 < 99, so 1 - p > 1/2 => log_2(1 - p) > -1 => phi'(u) < 0.
    assert 2 * 25 < 99

    # Exact cross-multiplied proof of 0.99 * H_2(0.25/0.99) - 0.99 < -0.1828:
    # 0.99 * H_2(25/99) - 0.99 = (99*log2(99) - 25*log2(25) - 74*log2(74) - 99) / 100
    # < -1828/10000 = -457/2500
    # <=> 25*(99*log2(99) - 25*log2(25) - 74*log2(74) - 99) < -457
    # <=> 99^2475 < 25^625 * 74^1850 * 2^2018
    assert 25 + 74 == 99
    assert 1828 * 2500 == 457 * 10000
    assert 25 * 99 == 2475
    assert 25 * 25 == 625
    assert 25 * 74 == 1850
    assert 2475 - 457 == 2018
    assert ipow(99, 2475) < ipow(25, 625) * ipow(74, 1850) * ipow(2, 2018)

    # Check 1/64 - 0.1828 < -0.167 <=> 10000 + 167*640 < 1828*64
    assert 10000 + 167 * 640 < 1828 * 64
    # Check 2^{-0.167 * 500} < 10^{-25} <=> 2^167 > 10^50 (since 0.167 * 500 = 167/2)
    assert 167 * 1000 == 2 * 167 * 500
    assert ipow(2, 167) > ipow(10, 50)
    assert ipow(10, 25) > 10

    # Exact Pascal binomial tail check: |C| * sum_{w=0}^{floor(m/4)} C(u_min, w) * 10 <= 2^{u_min}
    # where u_min = m - floor((m + 64)/128) (since Gamma <= floor(m/64) + 1 => r_j <= floor((m+64)/128))
    tail_ms = [500, 600, 1000]
    for m in tail_ms:
        k_c = floor_div(m, 64)
        gamma_ub = k_c + 1
        r_max = floor_div(gamma_ub, 2)
        u_min = m - r_max
        assert u_min * 100 >= 99 * m
        w_max = floor_div(m, 4)
        bsum = binomial_prefix_sum(u_min, w_max)
        # Pr[d_m <= 1/4] <= 2^{k_C} * bsum / 2^{u_min} <= 1/10
        assert 10 * ipow(2, k_c) * bsum <= ipow(2, u_min), (m, k_c, u_min, w_max)

    print("SUITE3_STEP2_TAIL=PASS phi_neg=OK ent_lt_m0.1828=OK tail_ms=" + repr(tail_ms))


def verify_suite_4_hoeffding_pinsker():
    """Suite (4): Hoeffding exponent, Taylor exp bounds, and base-2 Pinsker."""
    # Derivative of (0.9a - 0.5t)^2 / a is 0.81 - 0.25*(t/a)^2 > 0 for a in (0.9t, t]
    # <=> 81*a^2 > 25*t^2; at lower bound a = 0.9t: 81*81 = 6561 > 2500 = 25*100
    assert 81 * 81 > 25 * 100
    # At a = 0.9t: 0.9*0.9 - 0.5 = 0.31, and 2*(0.31)^2/0.9 = 1922/9000 > 21/100
    assert 81 - 50 == 31
    assert 2 * 31 * 31 == 1922
    assert 1922 * 100 > 21 * 9000

    # At t = 12: 0.21*12 = 252/100, e^{-2.52} < 1/12 <=> e^{252/100} > 12
    assert 21 * 12 == 252
    assert taylor_exp_gt(252, 100, 20, 12, 1)

    # At t = 16: 0.21*16 = 336/100, e^{-3.36} < 35/1000 < 1/12
    assert 21 * 16 == 336
    assert 35 * 12 < 1000
    assert taylor_exp_gt(336, 100, 24, 1000, 35)

    # Also verify exact integer Hoeffding bound for every integer a in [15, 16] at t = 16
    for a in (15, 16):
        # 2*(0.9a - 0.5*16)^2 / a = 2*(9a - 80)^2 / (100*a)
        num_exp = 2 * (9 * a - 80) * (9 * a - 80)
        den_exp = 100 * a
        assert taylor_exp_gt(num_exp, den_exp, 24, 12, 1)

    # Base-2 Pinsker: e >= 1 + 1 + 1/2 = 5/2 > 2 => ln 2 < 1 => 2 / ln 2 > 2
    assert 5 > 4
    assert taylor_exp_gt(1, 1, 5, 5, 2)
    # 2 * (1/4)^2 = 1/8
    assert 2 * 8 == ipow(4, 2)

    print("SUITE4_HOEFFDING_PINSKER=PASS t12_e252_gt_12=OK t16_e336_lt_0.035=OK pinsker_gt_2=OK")


def build_ext_hamming_844():
    """Exact [8, 4, 4] extended Hamming code using pure +,-,* (no bitwise)."""
    gen = (
        (1, 0, 0, 0, 0, 1, 1, 1),
        (0, 1, 0, 0, 1, 0, 1, 1),
        (0, 0, 1, 0, 1, 1, 0, 1),
        (0, 0, 0, 1, 1, 1, 1, 0),
    )
    code = []
    for a0 in (0, 1):
        for a1 in (0, 1):
            for a2 in (0, 1):
                for a3 in (0, 1):
                    coeffs = (a0, a1, a2, a3)
                    word = []
                    for col in range(8):
                        parity = 0
                        for row in range(4):
                            if coeffs[row] == 1 and gen[row][col] == 1:
                                parity = 1 - parity
                        word.append(parity)
                    code.append(tuple(word))
    code_set = set(code)
    assert len(code_set) == 16
    # Verify self-duality (all pairwise dot products 0 mod 2) and min nonzero weight 4
    min_wt = 8
    for u in code:
        wt = sum(u)
        if wt > 0 and wt < min_wt:
            min_wt = wt
        for v in code:
            dp = 0
            for i in range(8):
                if u[i] == 1 and v[i] == 1:
                    dp = 1 - dp
            assert dp == 0
    assert min_wt == 4
    return tuple(sorted(code_set))


def make_log2_brackets(max_n, prec):
    """Build exact integer brackets (lo[c], hi[c]) with 2^lo <= c^prec <= 2^hi, hi <= lo+1."""
    lo = [0] * (max_n + 1)
    hi = [0] * (max_n + 1)
    for c in range(1, max_n + 1):
        val = ipow(c, prec)
        p = 1
        k = 0
        while p + p <= val:
            p = p + p
            k = k + 1
        assert p <= val and val < p + p
        lo[c] = k
        hi[c] = k if p == val else k + 1
    return lo, hi


def entropy_bounds_mh(counts, total, lo, hi):
    """Return sound integer (lo_MH, hi_MH) bracketing total * PREC * H_2(counts / total)."""
    # total * H_2 = total * log2(total) - sum c_i * log2(c_i)
    lo_val = total * lo[total]
    hi_val = total * hi[total]
    for c in counts:
        if c > 0:
            lo_val = lo_val - c * hi[c]
            hi_val = hi_val - c * lo[c]
    assert lo_val <= hi_val
    return lo_val, hi_val


def verify_suite_5_finite_codes():
    """Suite (5): Exact [8,4,4] fiber sizes and [8,4,4]^2 backward induction (zero floats)."""
    C = build_ext_hamming_844()

    # Check ALL subsets R_0 subset [8] with |R_0| < 4 (1 + 8 + 28 + 56 = 93 subsets)
    subsets = []
    for k in range(4):
        if k == 0:
            subsets.append(())
        elif k == 1:
            for i in range(8):
                subsets.append((i,))
        elif k == 2:
            for i in range(8):
                for j in range(i + 1, 8):
                    subsets.append((i, j))
        else:
            for i in range(8):
                for j in range(i + 1, 8):
                    for l in range(j + 1, 8):
                        subsets.append((i, j, l))
    assert len(subsets) == 93
    for R0 in subsets:
        fibers = {}
        for w in C:
            key = tuple(w[idx] for idx in R0)
            fibers[key] = fibers.get(key, 0) + 1
        expected_num_fibers = ipow(2, len(R0))
        expected_size = ipow(2, 4 - len(R0))
        assert len(fibers) == expected_num_fibers
        for sz in fibers.values():
            assert sz == expected_size

    # Build [8,4,4]^2 (m=8, t=2, Gamma=4, q=1, k_C=4, Gamma/2=2 > 1=q)
    C2 = [c1 + c2 for c1 in C for c2 in C]
    assert len(C2) == 256
    # Define 4 test subsets P' subset C^2
    subsets_p = {
        "rep": [c + c for c in C],
        "correl_lin": [c1 + c2 for c1 in C for c2 in C if c2[0] == c1[0]],
        "sparse_parity": [c1 + c2 for c1 in C for c2 in C if c1[0] == 0 and c2[0] == 0],
        "full": list(C2),
    }
    assert len(subsets_p["rep"]) == 16
    assert len(subsets_p["correl_lin"]) == 128
    assert len(subsets_p["sparse_parity"]) == 64
    assert len(subsets_p["full"]) == 256

    prec = 512
    lo, hi = make_log2_brackets(256, prec)
    # Verify bracket sanity on powers of 2
    assert lo[1] == 0 and hi[1] == 0
    assert lo[2] == prec and hi[2] == prec
    assert lo[256] == 8 * prec and hi[256] == 8 * prec

    # Exact block-graduating backward induction (q = 1, halt when |S_full| >= 1)
    # At each valid history node, pick unread coordinate i in U maximizing |c1 - c0| (max d_TV).
    # Charge 1/8 whenever exact d_TV = |c1 - c0| / (2*M) >= 1/4 <=> 2*|c1 - c0| >= M.
    # Also verify exact chain rule + Pinsker (H_2(Y) <= 1 - 2*d_TV^2) + partition U = Q u W u U'!
    def check_subset(name, P_prime):
        nodes_checked = [0]
        good_steps = [0]

        def rec(elems, r_set, s_act, s_full):
            nodes_checked[0] = nodes_checked[0] + 1
            M = len(elems)
            assert M > 0
            u_set = tuple(i for i in range(16) if i not in r_set)
            # Verify invariant: r_j <= 2 for j in s_act, blk(j) subset r_set for j in s_full
            r_cnt = {0: 0, 1: 0}
            for i in r_set:
                b = 0 if i < 8 else 1
                r_cnt[b] = r_cnt[b] + 1
            for j in s_act:
                assert r_cnt[j] <= 2
            for j in s_full:
                assert r_cnt[j] == 8
            # Compute sound bounds on total * prec * H_2[X_U | h]
            xu_hist = {}
            for w in elems:
                k = tuple(w[i] for i in u_set)
                xu_hist[k] = xu_hist.get(k, 0) + 1
            lo_xu, hi_xu = entropy_bounds_mh(list(xu_hist.values()), M, lo, hi)
            cap_sum = 0
            for j in s_act:
                cap_sum = cap_sum + (4 - r_cnt[j])
            # Base case: |S_full| >= 1
            if len(s_full) >= 1:
                assert hi_xu <= M * prec * cap_sum
                return 0  # sum of s_good over elements

            # Choose unread coordinate maximizing |c1 - c0|
            best_i = u_set[0]
            best_gap = 0
            has_best = False
            best_c0 = 0
            best_c1 = 0
            for i in u_set:
                c1 = sum(1 for w in elems if w[i] == 1)
                c0 = M - c1
                gap = c1 - c0 if c1 >= c0 else c0 - c1
                if (not has_best) or (gap > best_gap):
                    has_best = True
                    best_gap = gap
                    best_i = i
                    best_c0 = c0
                    best_c1 = c1

            # Check Pinsker on Y_h = x[best_i]: d_TV = best_gap / (2*M),
            # 1 - 2*d_TV^2 = 1 - best_gap^2 / (2*M^2)
            # Multiply by 2 * M^2 * prec: 2*M * hi_y <= 2*M^2*prec - prec*best_gap^2
            lo_y, hi_y = entropy_bounds_mh([best_c0, best_c1], M, lo, hi)
            assert 2 * M * hi_y <= 2 * M * M * prec - prec * best_gap * best_gap

            is_good = 1 if 2 * best_gap >= M else 0
            if is_good == 1:
                good_steps[0] = good_steps[0] + 1
                # Must satisfy H_2[Y_h] <= 7/8 <=> 8 * hi_y <= 7 * M * prec
                assert 8 * hi_y <= 7 * M * prec

            blk_q = 0 if best_i < 8 else 1
            q_set = (best_i,)
            # Check graduation & exact partition U = Q u W u U'
            grad = (blk_q,) if (r_cnt[blk_q] + 1 > 2) else ()
            s_act_next = tuple(j for j in s_act if j not in grad)
            s_full_next = s_full + grad
            w_list = []
            for j in grad:
                b_start = 0 if j == 0 else 8
                for idx in range(b_start, b_start + 8):
                    if idx not in r_set and idx != best_i:
                        w_list.append(idx)
            w_set = tuple(w_list)
            u_next_list = []
            for j in s_act_next:
                b_start = 0 if j == 0 else 8
                for idx in range(b_start, b_start + 8):
                    if idx not in r_set and idx != best_i:
                        u_next_list.append(idx)
            u_next = tuple(u_next_list)
            assert sorted(q_set + w_set + u_next) == list(u_set)
            assert r_cnt[blk_q] + 1 < 4

            # Transition over y0 in {0, 1} and w0 values
            sum_s_good = is_good * M
            sum_lo_w = 0
            sum_hi_w = 0
            sum_lo_un = 0
            sum_hi_un = 0
            r_next = set(r_set)
            r_next.add(best_i)
            for idx in w_set:
                r_next.add(idx)
            r_next_t = frozenset(r_next)

            for y0 in (0, 1):
                sub_y = [w for w in elems if w[best_i] == y0]
                My = len(sub_y)
                if My == 0:
                    continue
                # Fiber bound for W given (h, y0)
                w_hist = {}
                for w in sub_y:
                    kw = tuple(w[idx] for idx in w_set)
                    w_hist[kw] = w_hist.get(kw, 0) + 1
                lw, hw = entropy_bounds_mh(list(w_hist.values()), My, lo, hi)
                sum_lo_w = sum_lo_w + lw
                sum_hi_w = sum_hi_w + hw
                # Check Lemma 1(3) upper bound on W
                cap_w = 0
                for j in grad:
                    q_j = 1 if j == blk_q else 0
                    cap_w = cap_w + (4 - r_cnt[j] - q_j)
                assert hw <= My * prec * cap_w

                for kw in sorted(w_hist.keys()):
                    sub_yw = [w for w in sub_y if tuple(w[idx] for idx in w_set) == kw]
                    Myw = len(sub_yw)
                    un_hist = {}
                    for w in sub_yw:
                        kun = tuple(w[idx] for idx in u_next)
                        un_hist[kun] = un_hist.get(kun, 0) + 1
                    lun, hun = entropy_bounds_mh(list(un_hist.values()), Myw, lo, hi)
                    sum_lo_un = sum_lo_un + lun
                    sum_hi_un = sum_hi_un + hun
                    sg_child = rec(sub_yw, r_next_t, s_act_next, s_full_next)
                    sum_s_good = sum_s_good + sg_child

            # Verify exact chain rule bracket overlap:
            # [lo_xu, hi_xu] overlaps [lo_y + sum_lo_w + sum_lo_un, hi_y + sum_hi_w + sum_hi_un]
            assert lo_xu <= hi_y + sum_hi_w + sum_hi_un
            assert lo_y + sum_lo_w + sum_lo_un <= hi_xu

            # Verify exact inductive inequality (sound upper bound hi_xu!):
            # 8 * hi_xu <= 8 * M * prec * cap_sum - prec * sum_s_good
            assert 8 * hi_xu <= 8 * M * prec * cap_sum - prec * sum_s_good
            return sum_s_good

        total_sg = rec(P_prime, frozenset(), (0, 1), ())
        return nodes_checked[0], good_steps[0], total_sg

    summary = []
    for name in ("rep", "correl_lin", "sparse_parity", "full"):
        nodes, good, tsg = check_subset(name, subsets_p[name])
        if name == "rep":
            assert good > 0 and tsg > 0
        summary.append(name + "=" + str(nodes) + "/" + str(good))

    print("SUITE5_FINITE_CODES=PASS fibers_93=OK " + " ".join(summary))


def main():
    ast_self_audit(sys.argv[0])
    verify_suite_1_gv_dual()
    verify_suite_2_tester_and_padding()
    verify_suite_3_step2_binomial_and_deriv()
    verify_suite_4_hoeffding_pinsker()
    verify_suite_5_finite_codes()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
