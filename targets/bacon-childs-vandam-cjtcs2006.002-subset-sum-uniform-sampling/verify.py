"""Pure-integer deterministic verifier for PROOF.md on Bacon-Childs-van Dam
(CJTCS 2006, Art. 2, pp. 1-25, Section 9, p. 20).

Strict whitelist: imports ['ast', 'sys'], exact integer Add/Sub/Mult only,
no augmented assignments, no floats/divisions/mods/powers/shifts/bitwise ops,
zero random.
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    imports = set()
    binops = set()
    augops = set()
    unops = set()
    fconsts = 0
    open_calls = 0
    nodes = 0
    for nd in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(nd, ast.Import):
            for al in nd.names:
                imports.add(al.name)
        elif isinstance(nd, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden")
        elif isinstance(nd, ast.Constant) and type(nd.value).__name__ in ("float", "complex"):
            fconsts = fconsts + 1
        elif isinstance(nd, ast.BinOp):
            binops.add(type(nd.op).__name__)
        elif isinstance(nd, ast.AugAssign):
            augops.add(type(nd.op).__name__)
        elif isinstance(nd, ast.UnaryOp):
            unops.add(type(nd.op).__name__)
        elif isinstance(nd, ast.Call) and isinstance(nd.func, ast.Name) and nd.func.id == "open":
            open_calls = open_calls + 1
        elif isinstance(nd, ast.Name) and nd.id in ("random", "float", "complex", "Decimal", "Fraction", "math"):
            raise AssertionError("banned name " + nd.id)
    assert sorted(imports) == ["ast", "sys"]
    assert sorted(binops) == ["Add", "Mult", "Sub"]
    assert sorted(augops) == []
    assert sorted(unops) == []
    assert fconsts == 0
    assert open_calls == 1
    return sorted(imports), sorted(binops), sorted(augops), sorted(unops), fconsts, open_calls, nodes


def mod_small(a, m):
    r = a
    while r < 0:
        r = r + m
    while r >= m:
        r = r - m
    return r


def floor_div(a, b):
    if a < b:
        return 0
    steps = [1]
    scaled = [b]
    while scaled[len(scaled) - 1] + scaled[len(scaled) - 1] <= a:
        s = steps[len(steps) - 1]
        v = scaled[len(scaled) - 1]
        steps.append(s + s)
        scaled.append(v + v)
    q = 0
    rem = a
    i = len(steps) - 1
    while i >= 0:
        if rem >= scaled[i]:
            rem = rem - scaled[i]
            q = q + steps[i]
        i = i - 1
    return q


def exact_div(a, b):
    q = floor_div(a, b)
    assert q * b == a
    return q


def ipow(base, exp):
    out = 1
    i = 0
    while i < exp:
        out = out * base
        i = i + 1
    return out


def binom(n, k):
    if k < 0 or k > n:
        return 0
    num = 1
    den = 1
    i = 0
    while i < k:
        num = num * (n - i)
        den = den * (i + 1)
        i = i + 1
    return exact_div(num, den)


def incl_excl_sum_count(m0, m1, K, U):
    m = m0 + m1
    total = 0
    j0 = 0
    while j0 <= m0:
        c0 = binom(m0, j0)
        j1 = 0
        while j1 <= m1:
            rem = U - j0 * K - j1 * (K + 1)
            if rem >= 0:
                term = c0 * binom(m1, j1) * binom(rem + m - 1, m - 1)
                if mod_small(j0 + j1, 2) == 0:
                    total = total + term
                else:
                    total = total - term
            j1 = j1 + 1
        j0 = j0 + 1
    return total


def brute_sum_count(ks):
    dist = [1]
    for k in ks:
        nxt = [0] * (len(dist) + k - 1)
        i = 0
        while i < len(dist):
            u = 0
            while u < k:
                nxt[i + u] = nxt[i + u] + dist[i]
                u = u + 1
            i = i + 1
        dist = nxt
    return dist


def check_fix_5_1():
    s_star = 1 + 1 + 1 + 0
    r_l = mod_small(1 + 1, 2)
    r_r = mod_small(1 + 0, 2)
    q_star = exact_div(s_star - r_l - r_r, 2)
    assert q_star == 1
    assert r_l + r_r + 2 * q_star == s_star
    q_star2 = exact_div(11 - mod_small(5, 2) - mod_small(6, 2), 2)
    assert q_star2 == 5
    return (q_star, q_star2)


def check_fix_5_2():
    weights = []
    total = 0
    q = 0
    while q <= 12:
        wl = incl_excl_sum_count(8, 0, 50, 4 * q)
        wr = incl_excl_sum_count(8, 0, 50, 4 * (12 - q))
        w = wl * wr
        weights.append(w)
        total = total + w
        q = q + 1
    assert total > 0
    assert weights[6] > weights[5] and weights[6] > weights[7]
    assert weights[0] == weights[12] and weights[3] == weights[9]
    assert weights[6] * 2080 >= total
    return (weights[6], total)


def check_fix_5_3():
    k_lo = floor_div(1153, 16)
    assert k_lo == 72
    assert 7 * k_lo <= 16 * 73
    assert 16 * 1153 <= 512 * k_lo
    return (k_lo, 7 * k_lo, 16 * 73)


def check_fix_5_4():
    h_big = 500
    l_big = 10000
    d_big = floor_div(l_big, h_big + 1)
    assert d_big == 19
    max_q_exp = (h_big - 1) + l_big - (h_big - 1) * d_big
    new_bound_exp = 2 * h_big + 2 * d_big
    assert max_q_exp == 1018 and new_bound_exp == 1038 and max_q_exp < new_bound_exp

    cases = (
        (0, 4, 6),
        (2, 2, 6),
        (3, 1, 2),
    )
    checked = 0
    for m0, m1, K in cases:
        ks = [K] * m0 + [K + 1] * m1
        brute = brute_sum_count(ks)
        u = 0
        while u < len(brute):
            got = incl_excl_sum_count(m0, m1, K, u)
            assert got == brute[u]
            checked = checked + 1
            u = u + 1
    return (max_q_exp, new_bound_exp, checked)


def check_fix_5_5():
    c0, c1 = 16, 9
    assert c0 * 2 * 2 <= 4 * 4 * c1
    assert ipow(2, 8) <= ipow(2, 21) + 1
    assert ipow(2, 4 * 2) == ipow(ipow(2, 2 * 2), 2)
    return (c0, c1)


def check_fix_3_1():
    N = 8
    p = 5
    seen = set()
    s1 = 0
    while s1 < N:
        s2 = 0
        while s2 < N:
            s3 = 0
            while s3 < N:
                s4 = mod_small(p + 3 * N - s1 - s2 - s3, N)
                r1 = mod_small(s1, 4)
                r2 = mod_small(s2, 4)
                r3 = mod_small(s3, 4)
                r4 = mod_small(s4, 4)
                r_l = mod_small(s1 + s2, 8)
                r_r = mod_small(s3 + s4, 8)
                assert mod_small(r_l + r_r, 8) == p
                v1 = floor_div(s1 - r1, 4)
                v3 = floor_div(s3 - r3, 4)
                key = (r1, r2, r3, r_l, v1, v3)
                assert key not in seen
                seen.add(key)
                s3 = s3 + 1
            s2 = s2 + 1
        s1 = s1 + 1
    assert len(seen) == 512
    q = 4 * (2 + 2 + 3)
    t1 = 4 * q
    q1 = exact_div(t1, 2)
    assert q1 == 2 * q and q1 >= q
    return len(seen)


def check_fix_3_2():
    N = 11
    xs = (1, 2, 4, 5, 7)
    dp = [[0] * N]
    dp[0][0] = 1
    for x in xs:
        prev = dp[len(dp) - 1]
        cur = [0] * N
        s = 0
        while s < N:
            cur[s] = prev[s] + prev[mod_small(s + N - x, N)]
            s = s + 1
        dp.append(cur)
    assert dp[5] == [3, 4, 3, 3, 2, 3, 3, 4, 3, 2, 2]
    total = 0
    for c in dp[5]:
        total = total + c
    assert total == 32
    r = 1
    while r <= 5:
        s = 0
        while s < N:
            assert dp[r - 1][s] + dp[r - 1][mod_small(s + N - xs[r - 1], N)] == dp[r][s]
            s = s + 1
        r = r + 1
    return total


def check_fix_3_3():
    assert 271 > 200
    assert ipow(271, 3) > 16 * ipow(100, 3)
    return (ipow(271, 3), 16 * ipow(100, 3))


def main():
    audit = ast_self_audit(__file__)
    print(
        "AST_SELF_AUDIT=PASS imports={} binops={} augops={} unops={} fconsts={} open_calls={} nodes={}".format(
            *audit
        )
    )
    f51 = check_fix_5_1()
    f52 = check_fix_5_2()
    f53 = check_fix_5_3()
    f54 = check_fix_5_4()
    f55 = check_fix_5_5()
    f31 = check_fix_3_1()
    f32 = check_fix_3_2()
    f33 = check_fix_3_3()
    print(
        f"BCVD06_UNIFORM_OK fix51={f51} fix52_mode={f52} fix53={f53} fix54={f54} "
        f"fix55={f55} fix31_bij={f31} fix32_dp={f32} fix33_e3={f33} | ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
