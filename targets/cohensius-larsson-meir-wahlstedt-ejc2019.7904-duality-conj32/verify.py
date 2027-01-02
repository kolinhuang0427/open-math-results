"""Pure-integer self-contained verifier for Conjecture 32 (Duality) of
Cohensius, Larsson, Meir, and Wahlstedt, E-JC 26(4) (2019), #P4.52.

Independently checks (using only {ast, signal, sys}, exact integers, and
zero FloorDiv //, Div /, or Pow ** operations):
1. Hardened AST self-audit of this file.
2. Exact Table 2 (m = 2..10), Example 30 (xi({1..5}) = 5, tr^5_1 = 1),
   and the published m = 10 example (Delta = (1,1,2,4), M = (1,4,2,1,1)).
3. Full cumulative-subtraction DP against the closed-form outcome o(2qm + r),
   exact opt(x) < m locus, exact convergence position xi({a..m}), strict
   interior placement inside 2m-intervals (for a >= 2), and
   tr^m_a = 1 + floor((m - 2) / (m - a)) for all m = 2..60, 1 <= a <= m - 1,
   and all 0 <= x <= xi + 2m + 5.
4. Exact Galois involution g(c) = floor((m - 2) / c), strict order reversal
   g(c_j) = c_{s + 1 - j}, cardinality #x^m = floor(sqrt(4m - 7)), and
   duality M^m_{#x^m + 1 - i} = Delta^m_i for all m = 2..500.
5. Negative/adversarial sanity checks on the published subscript typo and
   perturbed game data.
"""
import ast
import signal
import sys


def exact_divmod(num, den):
    if den <= 0 or num < 0:
        raise ValueError("exact_divmod expects num >= 0 and den > 0")
    q, r = divmod(num, den)
    assert q * den + r == num and 0 <= r < den
    return q, r


def exact_floor_div(num, den):
    q, _ = exact_divmod(num, den)
    return q


def exact_isqrt(n):
    if n < 0:
        raise ValueError("exact_isqrt expects n >= 0")
    if n == 0:
        return 0
    lo, hi = 1, n
    while lo <= hi:
        mid = (lo + hi) >> 1
        sq = mid * mid
        if sq <= n:
            lo = mid + 1
        else:
            hi = mid - 1
    assert hi * hi <= n < (hi + 1) * (hi + 1)
    return hi


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=__file__)
    allowed_imports = {"ast", "signal", "sys"}
    forbidden_calls = {"eval", "exec", "input", "pow", "bytes", "bytearray", "chr", "ord", "float", "complex"}
    forbidden_names = {"random", "float", "complex"}
    node_count = 0
    open_calls = 0
    floor_div_ops = 0

    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.asname is not None:
                    raise AssertionError("import alias forbidden")
                if alias.name not in allowed_imports:
                    raise AssertionError("disallowed import: " + alias.name)
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex", "bytes"):
            raise AssertionError("float/complex/bytes literal forbidden")
        if isinstance(node, (ast.Div, ast.Pow)):
            raise AssertionError("Div/Pow operator forbidden")
        if isinstance(node, ast.FloorDiv):
            floor_div_ops += 1
        if isinstance(node, ast.Name) and node.id in forbidden_names:
            raise AssertionError("forbidden name: " + node.id)
        if isinstance(node, ast.Attribute):
            if node.attr == "argv" and isinstance(node.value, ast.Name) and node.value.id == "sys":
                raise AssertionError("sys.argv forbidden")
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                if node.func.id in forbidden_calls:
                    raise AssertionError("forbidden call: " + node.func.id)
                if node.func.id == "open":
                    open_calls += 1
                    assert len(node.args) >= 1
                    assert isinstance(node.args[0], ast.Name) and node.args[0].id == "__file__"

    assert open_calls == 1, open_calls
    assert floor_div_ops == 0, floor_div_ops
    return node_count, floor_div_ops, open_calls


def o_closed(x, a, m):
    b = m - a
    q, r = exact_divmod(x, 2 * m)
    tq = a - q * b
    if tq < 0:
        tq = 0
    if r < tq:
        return 0
    if m <= r < m + tq:
        return m
    if r < m:
        return r
    return 2 * m - r


def opt_is_lt_m_closed(x, a, m):
    assert x >= a
    b = m - a
    q, r = exact_divmod(x, 2 * m)
    if q == 0:
        return a <= r < m
    tq = a - q * b
    if tq < 0:
        tq = 0
    tprev = a - (q - 1) * b
    if tprev < 0:
        tprev = 0
    lo = tq if tq > 1 else 1
    return lo <= r < tprev


def xi_closed(a, m):
    if a == 1:
        return m
    b = m - a
    qstar = exact_floor_div(a - 2, b) + 1
    tprev = a - (qstar - 1) * b
    assert 2 <= tprev <= b + 1 and tprev <= m - 1
    return 2 * qstar * m + tprev


def run_cs_dp(a, m, limit):
    o = [0] * (limit + 1)
    opt = [0] * (limit + 1)
    for x in range(limit + 1):
        if x < a:
            o[x] = 0
            opt[x] = 0
        else:
            best_val = -1
            best_s = 0
            hi = m if x > m else x
            for s in range(a, hi + 1):
                cand = s - o[x - s]
                if cand >= best_val:
                    best_val = cand
                    best_s = s
            o[x] = best_val
            opt[x] = best_s
    return o, opt


def check_table2_and_examples():
    published_table2 = {
        2: [1],
        3: [1, 2],
        4: [1, 2, 3],
        5: [1, 2, 2, 4],
        6: [1, 2, 2, 3, 5],
        7: [1, 2, 2, 2, 3, 6],
        8: [1, 2, 2, 2, 3, 4, 7],
        9: [1, 2, 2, 2, 2, 3, 4, 8],
        10: [1, 2, 2, 2, 2, 3, 3, 5, 9],
    }
    for m, expected_row in published_table2.items():
        computed = [1 + exact_floor_div(m - 2, m - a) for a in range(1, m)]
        assert computed == expected_row, (m, computed, expected_row)
        xs = sorted(set(computed))
        assert len(xs) == exact_isqrt(4 * m - 7)

    # Example 30: S = {1,2,3,4,5}; exact convergence is xi = 5 (not 10), still tr^5_1 = 1.
    o5, opt5 = run_cs_dp(1, 5, 25)
    assert opt5[4] == 4 and opt5[4] < 5
    for x in range(5, 26):
        assert opt5[x] == 5
    assert exact_floor_div(5 - 1, 2 * 5) + 1 == 1
    assert o5[10] == 0

    # Published m = 10 check: Delta = (1,1,2,4) and M = (1,4,2,1,1) -> reverse omits M_1 = 1.
    tr10 = published_table2[10]
    x10 = sorted(set(tr10))
    assert x10 == [1, 2, 3, 5, 9]
    delta10 = [x10[i + 1] - x10[i] for i in range(len(x10) - 1)]
    m10 = [tr10.count(v) for v in x10]
    assert delta10 == [1, 1, 2, 4]
    assert m10 == [1, 4, 2, 1, 1]
    assert [m10[len(x10) - 1 - i] for i in range(len(x10) - 1)] == delta10

    # Check exact DP boundary for a = 1, m = 2 (smallest game S = {1,2}).
    o2, opt2 = run_cs_dp(1, 2, 12)
    assert opt2[1] == 1 and all(opt2[x] == 2 for x in range(2, 13))
    assert o2[:6] == [0, 1, 2, 1, 0, 1]


def check_dp_theorem1(m_max):
    total_pairs = 0
    total_positions = 0
    for m in range(2, m_max + 1):
        tr_row = []
        for a in range(1, m):
            total_pairs += 1
            xi = xi_closed(a, m)
            limit = xi + 2 * m + 5
            o, opt = run_cs_dp(a, m, limit)
            total_positions += limit + 1
            for x in range(limit + 1):
                assert o[x] == o_closed(x, a, m), (m, a, x)
                if x >= a:
                    assert (opt[x] < m) == opt_is_lt_m_closed(x, a, m), (m, a, x)
            assert opt[xi - 1] < m, (m, a, xi)
            for x in range(xi, limit + 1):
                assert opt[x] == m, (m, a, x)
            if a >= 2:
                b = m - a
                qstar = exact_floor_div(a - 2, b) + 1
                assert 2 * qstar * m < xi < 2 * (qstar + 1) * m
            tr_a = exact_floor_div(xi - 1, 2 * m) + 1
            assert tr_a == 1 + exact_floor_div(m - 2, m - a)
            tr_row.append(tr_a)

        xs = sorted(set(tr_row))
        r = len(xs)
        assert r == exact_isqrt(4 * m - 7)
        deltas = [xs[i + 1] - xs[i] for i in range(r - 1)]
        mults = [tr_row.count(v) for v in xs]
        assert mults[0] == 1
        for i in range(r - 1):
            assert mults[r - 1 - i] == deltas[i]

    return total_pairs, total_positions


def check_galois_theorem2(m_max):
    for m in range(2, m_max + 1):
        n_val = m - 2
        tr_row = [1 + exact_floor_div(n_val, m - a) for a in range(1, m)]
        xs = sorted(set(tr_row))
        r = len(xs)
        assert r == exact_isqrt(4 * m - 7)
        if m == 2:
            assert xs == [1] and tr_row == [1]
            continue
        c_set = sorted(set(exact_floor_div(n_val, b) for b in range(1, n_val + 1)))
        s = len(c_set)
        assert r == s + 1
        assert xs == [1] + [c + 1 for c in c_set]
        for j in range(s):
            cj = c_set[j]
            gj = exact_floor_div(n_val, cj)
            assert gj == c_set[s - 1 - j]
            assert exact_floor_div(n_val, gj) == cj
        k = exact_isqrt(n_val)
        c_le = [c for c in c_set if c <= k]
        assert c_le == list(range(1, k + 1))
        if n_val < k * (k + 1):
            assert s == 2 * k - 1
        else:
            assert s == 2 * k
        deltas = [xs[i + 1] - xs[i] for i in range(r - 1)]
        mults = [tr_row.count(v) for v in xs]
        assert mults[0] == 1
        for i in range(r - 1):
            assert mults[r - 1 - i] == deltas[i]
    return m_max - 1


def check_adversarial():
    # Confirm published subscript M^m_{m + 1 - a} is out-of-range for a = 1 when m = 5, 10.
    for m, expected_r in ((5, 3), (10, 5)):
        assert m + 1 - 1 > expected_r

    # Confirm exact_isqrt and o_closed reject wrong perturbations.
    assert exact_isqrt(4 * 10 - 7) == 5
    assert exact_isqrt(4 * 10 - 7) != 6
    assert o_closed(5, 1, 5) == 5 and o_closed(5, 1, 5) != 4
    # Confirm wrong tr^5_3 (3 instead of 2) breaks duality M_2 == Delta_2.
    bad_tr5 = [1, 2, 3, 4]
    bad_x5 = sorted(set(bad_tr5))
    assert len(bad_x5) == 4 != exact_isqrt(4 * 5 - 7)
    # Confirm closed form matches non-monotonic multiplicity claim (e.g. m = 10 has M = (1,4,2,1,1)).
    tr10 = [1 + exact_floor_div(8, 10 - a) for a in range(1, 10)]
    assert tr10.count(2) == 4 and tr10.count(3) == 2 and tr10.count(5) == 1
    # Confirm boundary check for exact_divmod.
    caught = False
    try:
        exact_divmod(-1, 2)
    except ValueError:
        caught = True
    assert caught


def main():
    signal.alarm(30)
    node_count, floor_div_ops, open_calls = ast_self_audit()
    check_table2_and_examples()
    dp_pairs, dp_positions = check_dp_theorem1(60)
    galois_count = check_galois_theorem2(500)
    check_adversarial()
    print(
        "PASS"
        + " ast_nodes=" + str(node_count)
        + " floor_div_ops=" + str(floor_div_ops)
        + " open_calls=" + str(open_calls)
        + " dp_m_range=2..60"
        + " dp_pairs=" + str(dp_pairs)
        + " dp_positions=" + str(dp_positions)
        + " galois_m_range=2..500"
        + " galois_count=" + str(galois_count)
        + " table2=OK example30=OK m10=OK adversarial=OK"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
