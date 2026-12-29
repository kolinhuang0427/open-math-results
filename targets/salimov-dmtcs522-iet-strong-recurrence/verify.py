import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "sys"}
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    allowed_unops = (ast.Not, ast.USub)
    banned_names = {
        "eval", "exec", "compile", "__import__", "getattr", "setattr",
        "delattr", "globals", "locals", "vars", "system", "popen",
        "float", "complex", "round", "pow", "divmod", "Fraction",
        "Decimal", "from_float", "math", "fractions", "decimal",
        "numpy", "scipy", "sympy",
    }
    imports = set()
    binops = set()
    augops = set()
    unops = set()
    fconsts = 0
    cconsts = 0
    open_calls = 0
    bad_names = 0
    bad_attrs = 0
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            imports.add(node.module)
        elif isinstance(node, ast.BinOp):
            binops.add(type(node.op).__name__)
            if not isinstance(node.op, allowed_binops):
                raise AssertionError("disallowed binop: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            augops.add(type(node.op).__name__)
            raise AssertionError("disallowed augop: " + type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            unops.add(type(node.op).__name__)
            if not isinstance(node.op, allowed_unops):
                raise AssertionError("disallowed unop: " + type(node.op).__name__)
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ == "float":
                fconsts = fconsts + 1
            elif type(node.value).__name__ == "complex":
                cconsts = cconsts + 1
        elif isinstance(node, ast.Name):
            if node.id in banned_names:
                bad_names = bad_names + 1
        elif isinstance(node, ast.Attribute):
            if node.attr in banned_names:
                bad_attrs = bad_attrs + 1
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "open":
                open_calls = open_calls + 1
    if imports != allowed_imports:
        raise AssertionError("unexpected imports: " + str(sorted(imports)))
    if fconsts != 0 or cconsts != 0:
        raise AssertionError("float/complex constants found")
    if bad_names != 0 or bad_attrs != 0:
        raise AssertionError("banned names/attrs found")
    if open_calls != 1:
        raise AssertionError("unexpected open_calls: " + str(open_calls))
    print(
        "AST_SELF_AUDIT=PASS"
        + " imports=" + str(sorted(imports))
        + " binops=" + str(sorted(binops))
        + " augops=" + str(sorted(augops))
        + " unops=" + str(sorted(unops))
        + " fconsts=" + str(fconsts)
        + " cconsts=" + str(cconsts)
        + " open_calls=" + str(open_calls)
        + " bad_names=" + str(bad_names)
        + " bad_attrs=" + str(bad_attrs)
        + " nodes=" + str(nodes)
    )


def floor_div_pos(a, b):
    # Pure integer floor(a / b) for b > 0 using binary doubling (Add/Sub/Mult only).
    if a >= 0:
        q = 0
        rem = a
        while rem >= b:
            step = b
            mult = 1
            while step + step <= rem:
                step = step + step
                mult = mult + mult
            rem = rem - step
            q = q + mult
        return q
    pos = floor_div_pos(-a - 1, b)
    return -pos - 1


def ceil_div_pos(a, b):
    q = floor_div_pos(a, b)
    if q * b == a:
        return q
    return q + 1


def check_singular_fibonacci_pair():
    # Generate Fibonacci word f via 0->01, 1->0, then flip 0<->1 to get f'.
    a = "0"
    b = "01"
    for _ in range(12):
        nxt = b + a
        a = b
        b = nxt
    fp = ""
    for ch in b:
        if ch == "0":
            fp = fp + "1"
        else:
            fp = fp + "0"
    n_check = 200
    assert len(fp) >= n_check

    # Fibonacci convergent p/q to (sqrt(5)-1)/2: p = F_31, q = F_32 (exact: |n*p - q*n*alpha| < n/(2q) < 1).
    f0 = 1
    f1 = 1
    for _ in range(30):
        nf = f0 + f1
        f0 = f1
        f1 = nf
    p = f0
    q = f1
    disc = p * p + p * q - q * q
    assert disc == 1 or disc == -1
    # Verify n*p mod q stays at distance > 1000 from {0, q}, certifying floor/ceil match alpha.
    for n in range(1, n_check + 1):
        r = n * p - floor_div_pos(n * p, q) * q
        assert r > 1000 and q - r > 1000

    x = ""
    y = ""
    for n in range(n_check):
        xn = floor_div_pos(n * p, q) - floor_div_pos((n - 1) * p, q)
        yn = ceil_div_pos(n * p, q) - ceil_div_pos((n - 1) * p, q)
        x = x + str(xn)
        y = y + str(yn)

    assert x == "10" + fp[: n_check - 2]
    assert y == "01" + fp[: n_check - 2]
    diffs = [n for n in range(n_check) if x[n] != y[n]]
    assert diffs == [0, 1]

    # Confirm all length-m factors (m=1..8) of x[:100], y[:100] occur in fp[2:].
    checks = 0
    for m in range(1, 9):
        fp_set = set()
        for i in range(2, len(fp) - m + 1):
            fp_set.add(fp[i : i + m])
        for i in range(100):
            assert x[i : i + m] in fp_set
            assert y[i : i + m] in fp_set
            checks = checks + 1
    return (len(fp), q, disc, diffs, checks)


def iet3_step(t, l1, l2, l3):
    # Permutation pi = (3, 2, 1) on [0, D) where D = l1 + l2 + l3.
    if t < l1:
        return (1, t + l2 + l3)
    if t < l1 + l2:
        return (2, t + l3 - l1)
    return (3, t - l1 - l2)


def rot_step(t, alpha, big_l):
    nt = t + alpha
    if nt >= big_l:
        return nt - big_l
    return nt


def check_3iet_identities_and_cylinders():
    # Use a fixed integer triple (l1, l2, l3) to verify:
    # 1. Exact first-return identity T(t) = R_alpha^{r(t)}(t) on ALL D grid points.
    # 2. Exact left-limit T_- boundary images matching the proof text.
    # 3. Exact non-rotation / irreducibility check for pi = (3, 2, 1).
    # 4. Exact cylinder partition sum = D and Cauchy-Schwarz U_L > 0 for L=1..6.
    pi = [3, 2, 1]
    # Irreducible: pi({1..k}) != {1..k} for k = 1, 2.
    assert set(pi[:1]) != {1}
    assert set(pi[:2]) != {1, 2}
    # Not a rotation: pi(i+1) != pi(i) + 1 (mod 3), i.e. pi not in {[1,2,3], [2,3,1], [3,1,2]}.
    assert pi not in ([1, 2, 3], [2, 3, 1], [3, 1, 2])
    # Check IDOC linear-relation algebra:
    # beta_j - beta_i = -(k2+k3)*l1 + (k1-k3)*l2 + (k1+k2)*l3 in {0, l2, -l2}.
    # Over Q-linearly independent (l1,l2,l3): -(k2+k3)=0 and k1+k2=0 with k1,k2,k3>=0 => all 0.
    for k1 in range(6):
        for k2 in range(6):
            for k3 in range(6):
                c1 = -(k2 + k3)
                c3 = k1 + k2
                if c1 == 0 and c3 == 0:
                    assert k1 == 0 and k2 == 0 and k3 == 0

    # Exact first-return identity for ALL points in [0, D) and ALL boundary formulas.
    l1 = 19
    l2 = 29
    l3 = 37
    big_d = l1 + l2 + l3
    big_l = big_d + l2
    alpha = l2 + l3
    seen_images = set()
    for t in range(big_d):
        sym, img = iet3_step(t, l1, l2, l3)
        assert 0 <= img < big_d
        seen_images.add(img)
        r1 = rot_step(t, alpha, big_l)
        if sym == 1 or sym == 3:
            assert 0 <= r1 < big_d
            assert r1 == img
        else:
            assert big_d <= r1 < big_l
            r2 = rot_step(r1, alpha, big_l)
            assert 0 <= r2 < big_d
            assert r2 == img
    assert len(seen_images) == big_d

    # Boundary left-limit identities:
    # T_-(beta_1) = D, T_-(D) = l3 = T(beta_1), T_-(beta_2) = l2 + l3 = T(0) = T^2(beta_2).
    assert l1 + l2 + l3 == big_d
    assert big_d - l1 - l2 == l3
    sym_b1, t_b1 = iet3_step(l1, l1, l2, l3)
    assert sym_b1 == 2 and t_b1 == l3
    sym_b2, t_b2 = iet3_step(l1 + l2, l1, l2, l3)
    assert sym_b2 == 3 and t_b2 == 0
    sym_0, t_0 = iet3_step(0, l1, l2, l3)
    assert sym_0 == 1 and t_0 == l2 + l3
    assert (l1 + l2) + l3 - l1 == l2 + l3

    # Exact half-open cylinder partition (discontinuity cut points) for L = 1..6.
    # For a rational triple with large scale, refine via symbolic interval splitting.
    # Each interval is (lo, hi, word); split at l1, l1+l2 and translate forward.
    # Use a prime-like triple approximating rationally independent lengths.
    s1 = 100003
    s2 = 141421
    s3 = 173205
    sd = s1 + s2 + s3
    # Maintain intervals of [0, sd) mapped by T^0, ..., T^{L-1} as (cur_lo, cur_hi, word).
    # Track exact cylinder lengths via inverse image width = cur_hi - cur_lo.
    ivs = [(0, sd, "")]
    ul_stats = []
    for length in range(1, 7):
        next_ivs = []
        counts = {}
        for lo, hi, w in ivs:
            # Split [lo, hi) against cut points b1 = s1, b2 = s1 + s2.
            pts = [lo]
            if lo < s1 < hi:
                pts.append(s1)
            if lo < s1 + s2 < hi:
                pts.append(s1 + s2)
            pts.append(hi)
            for idx in range(len(pts) - 1):
                a = pts[idx]
                b = pts[idx + 1]
                sym, nlo = iet3_step(a, s1, s2, s3)
                nw = w + str(sym)
                width = b - a
                next_ivs.append((nlo, nlo + width, nw))
                counts[nw] = counts.get(nw, 0) + width
        ivs = next_ivs
        total_w = 0
        sum_sq = 0
        for val in counts.values():
            total_w = total_w + val
            sum_sq = sum_sq + val * val
        assert total_w == sd
        # Verify Cauchy-Schwarz: |L_L| * sum(w_u^2) >= D^2.
        num_words = len(counts)
        assert num_words * sum_sq >= sd * sd
        ul_stats.append((length, num_words, sum_sq))

    # Illustrative sanity check: exact integer orbit of two points in I_1 and I_2
    # on a large-denominator 3-IET, exhibiting both recurring <1,2> and long diagonal block.
    t1 = 12345
    t2 = 150000
    assert t1 < s1 and s1 <= t2 < s1 + s2
    off_12 = 0
    best_diag = 0
    cur_diag = 0
    for _ in range(20000):
        c1, t1 = iet3_step(t1, s1, s2, s3)
        c2, t2 = iet3_step(t2, s1, s2, s3)
        if c1 == 1 and c2 == 2:
            off_12 = off_12 + 1
        if c1 == c2:
            cur_diag = cur_diag + 1
            if cur_diag > best_diag:
                best_diag = cur_diag
        else:
            cur_diag = 0
    assert off_12 > 0 and best_diag >= 10
    return (big_d, ul_stats[-1], off_12, best_diag)


def main():
    ast_self_audit(sys.argv[0])
    fp_len, fib_q, disc, diffs, checks = check_singular_fibonacci_pair()
    big_d, ul6, off_12, best_diag = check_3iet_identities_and_cylinders()
    print(
        "DMTCS522_PUSH_OK"
        + " fib_len=" + str(fp_len)
        + " fib_q=" + str(fib_q)
        + " disc=" + str(disc)
        + " diffs=" + str(diffs)
        + " factor_checks=" + str(checks)
        + " iet3_grid_D=" + str(big_d)
        + " ul6_words=" + str(ul6[1])
        + " ul6_sumsq=" + str(ul6[2])
        + " demo_off12=" + str(off_12)
        + " demo_best_diag=" + str(best_diag)
        + " ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
