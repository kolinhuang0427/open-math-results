"""Independent standalone pure-integer exact-rational verifier for:
targets/bastos-coregliano-dmtcs1313-layered-packing/PROOF.md

Strictly stdlib ast, signal, sys only (zero floats, zero '/', exact reduced
(num, den) integer rationals, deterministic LCG). Verifies:
  1. Exact splitting identity (Lemma 1):
       p_{N+1}(y - eps, eps, x) - p_N(y, x) == (eps^2 / 2)((y - eps)^2 S_1 - S_2)
     across 125 LCG exact rational tuples for N=2..6 (plus N=0,1 edge cases).
  2. Exact interior FOC algebraic identity (Theorem 1):
       - Exact [t^1] coefficient of phi(t) = p_m(y - t, x_1 + t, x') equals
         x_1(y^2 S_1' - S_2') - x_1^2 y S_1'
       - y^2 S_1 - S_2 == x_1(y - x_1) S_1' + x_1^2 y^2 > 0 when S_2' = y^2 S_1' - x_1 y S_1' > 0
     across 60 exact rational tuples.
  3. Exact Lemma 2 bounds: M_0 = M_1 = 0, M_2 = 1/1458 (AM-GM + grid + exact
     univariate derivative sign check showing unique max at y* = 1/3),
     p_3(97/300, 1/100, 1/3, 1/3) = 50039681/72900000000 > M_2 with exact
     difference 4409/8100000000, plus S_2' = 0 => p_N <= M_2 and x_{N+1}=0 / y=0 checks.
  4. Exact finite layered-permutation pattern counting for sigma = (hat{2}, 2, 2) = 124365
     (6!/(2!*2!) = 180) vs brute-force over all C(n, 6) subsets on host permutations
     of length n = 6..10.
"""

import ast
import signal
import sys

signal.alarm(30)


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    allowed_imports = {"ast", "signal", "sys"}
    forbidden_names = {
        "float",
        "complex",
        "round",
        "eval",
        "exec",
        "input",
        "compile",
        "__import__",
        "getattr",
        "setattr",
        "delattr",
    }
    found_imports = set()
    open_calls = 0
    node_count = 0
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden")
        elif isinstance(node, ast.Import):
            for alias in node.names:
                found_imports.add(alias.name.split(".")[0])
                assert alias.name in allowed_imports, alias.name
        elif isinstance(node, ast.Constant):
            assert type(node.value).__name__ not in ("float", "complex"), node.value
        elif isinstance(node, (ast.Div, ast.Pow)):
            raise AssertionError("forbidden operator: " + type(node).__name__)
        elif isinstance(node, ast.Attribute):
            assert node.attr != "argv", "sys.argv forbidden"
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id not in forbidden_names, node.func.id
            if node.func.id == "open":
                open_calls += 1
                assert (
                    len(node.args) >= 1
                    and isinstance(node.args[0], ast.Name)
                    and node.args[0].id == "__file__"
                ), "open() allowed only for __file__ self-audit"
        elif isinstance(node, ast.Name):
            assert node.id not in forbidden_names, node.id
    assert found_imports == allowed_imports, sorted(found_imports)
    assert open_calls == 1, open_calls
    print(
        "AST_SELF_AUDIT=PASS imports="
        + str(sorted(found_imports))
        + " nodes="
        + str(node_count)
    )


class LCG:
    def __init__(self, seed):
        self.state = seed & ((1 << 63) - 1)

    def next_int(self):
        self.state = (
            self.state * 6364136223846793005 + 1442695040888963407
        ) & ((1 << 63) - 1)
        return self.state >> 16

    def randrange(self, lo, hi):
        assert lo <= hi
        return lo + (self.next_int() % (hi - lo + 1))


def igcd(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        a, b = b, a % b
    return a


def q(num, den=1):
    assert den != 0
    if den < 0:
        num = -num
        den = -den
    if num == 0:
        return (0, 1)
    g = igcd(num, den)
    return (num // g, den // g)


def q_add(a, b):
    return q(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def q_sub(a, b):
    return q(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def q_mul(a, b):
    if a[0] == 0 or b[0] == 0:
        return (0, 1)
    g1 = igcd(a[0], b[1])
    g2 = igcd(b[0], a[1])
    return ((a[0] // g1) * (b[0] // g2), (a[1] // g2) * (b[1] // g1))


def q_div(a, b):
    assert b[0] != 0
    return q_mul(a, (b[1], b[0]))


def q_le(a, b):
    return a[0] * b[1] <= b[0] * a[1]


def q_lt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def q_gt(a, b):
    return a[0] * b[1] > b[0] * a[1]


def q_pow(a, e):
    res = (1, 1)
    for _ in range(e):
        res = q_mul(res, a)
    return res


def s1(xs):
    acc = (0, 1)
    for x in xs:
        acc = q_add(acc, q_mul(x, x))
    return acc


def s2(xs):
    n = len(xs)
    sq = [q_mul(x, x) for x in xs]
    acc = (0, 1)
    for i in range(n):
        for j in range(i + 1, n):
            acc = q_add(acc, q_mul(sq[i], sq[j]))
    return acc


def t1(xs):
    n = len(xs)
    sq = [q_mul(x, x) for x in xs]
    acc = (0, 1)
    for r in range(n):
        for i in range(r + 1, n):
            for j in range(i + 1, n):
                acc = q_add(acc, q_mul(xs[r], q_mul(sq[i], sq[j])))
    return acc


def t0(xs):
    n = len(xs)
    sq = [q_mul(x, x) for x in xs]
    acc = (0, 1)
    for r in range(n):
        for s in range(r + 1, n):
            rs = q_mul(xs[r], xs[s])
            for i in range(s + 1, n):
                for j in range(i + 1, n):
                    acc = q_add(acc, q_mul(rs, q_mul(sq[i], sq[j])))
    return acc


def p_eval(y, xs):
    half_y2 = q_mul(q(1, 2), q_mul(y, y))
    return q_add(
        q_add(q_mul(half_y2, s2(xs)), q_mul(y, t1(xs))),
        t0(xs),
    )


def fact(n):
    r = 1
    for i in range(2, n + 1):
        r *= i
    return r


def comb(n, k):
    if k < 0 or k > n:
        return 0
    num = 1
    den = 1
    if k > n - k:
        k = n - k
    for i in range(1, k + 1):
        num *= n - k + i
        den *= i
    return num // den


def suite1_splitting_identity():
    rng = LCG(151007312)
    # N = 0, 1 edge cases
    assert p_eval(q(1, 2), ()) == q(0)
    assert p_eval(q(1, 3), (q(2, 3),)) == q(0)
    assert q_sub(p_eval(q(1, 5), (q(3, 10),)), p_eval(q(1, 2), ())) == q(0)
    assert q_sub(
        p_eval(q(1, 5), (q(2, 5), q(2, 5))),
        p_eval(q(3, 5), (q(2, 5),)),
    ) == q_mul(
        q_mul(q(1, 2), q_pow(q(2, 5), 2)),
        q_sub(q_mul(q_pow(q(1, 5), 2), s1((q(2, 5),))), s2((q(2, 5),))),
    )
    checked = 0
    for N in (2, 3, 4, 5, 6):
        for idx in range(25):
            if idx < 15:
                # Simplex-like nonnegative rationals
                den = rng.randrange(3, 17)
                y = q(rng.randrange(1, 10), den)
                eps = q(rng.randrange(0, 8), den)
                xs = tuple(q(rng.randrange(0, 9), den) for _ in range(N))
            else:
                # Arbitrary signed rationals (polynomial identity holds on all R!)
                den = rng.randrange(2, 11)
                y = q(rng.randrange(-7, 7), den)
                eps = q(rng.randrange(-5, 5), den)
                xs = tuple(q(rng.randrange(-6, 6), den) for _ in range(N))
            lhs = q_sub(p_eval(q_sub(y, eps), (eps,) + xs), p_eval(y, xs))
            rhs = q_mul(
                q_mul(q(1, 2), q_mul(eps, eps)),
                q_sub(q_mul(q_mul(q_sub(y, eps), q_sub(y, eps)), s1(xs)), s2(xs)),
            )
            assert lhs == rhs, (N, y, eps, xs, lhs, rhs)
            checked += 1
    assert checked == 125
    print("SUITE1_SPLITTING_IDENTITY=PASS tuples=" + str(checked))


def poly_mul(a, b):
    out = [q(0)] * (len(a) + len(b) - 1)
    for i, ca in enumerate(a):
        for j, cb in enumerate(b):
            out[i + j] = q_add(out[i + j], q_mul(ca, cb))
    return out


def poly_add(a, b):
    n = max(len(a), len(b))
    out = [q(0)] * n
    for i in range(n):
        va = a[i] if i < len(a) else q(0)
        vb = b[i] if i < len(b) else q(0)
        out[i] = q_add(va, vb)
    return out


def suite2_foc_identity():
    rng = LCG(124365)
    # Verify exact [t^1] derivative of phi(t) = p_{m-1}(y+x1, x') + 0.5*(x1+t)^2*((y-t)^2*S1' - S2')
    # and verify y^2*S1 - S2 == x1*(y - x1)*S1' + x1^2*y^2 > 0!
    checked = 0
    for _ in range(60):
        den = rng.randrange(2, 13)
        x1 = q(rng.randrange(1, 8), den)
        # Pick y > x1
        y = q_add(x1, q(rng.randrange(1, 8), den))
        S1p = q(rng.randrange(1, 12), rng.randrange(1, 7))
        # Set S2' from FOC: S2' = y^2*S1' - x1*y*S1' = (y - x1)*y*S1' > 0
        S2p = q_sub(q_mul(q_mul(y, y), S1p), q_mul(q_mul(x1, y), S1p))
        assert q_gt(S2p, q(0))
        # Compute exact univariate polynomial in t:
        # 0.5 * (x1 + t)^2 * ((y - t)^2 * S1' - S2')
        p_x1t = [x1, q(1)]
        p_x1t2 = poly_mul(p_x1t, p_x1t)
        p_yt = [y, q(-1)]
        p_yt2 = poly_mul(p_yt, p_yt)
        p_inner = poly_add([q_mul(c, S1p) for c in p_yt2], [q_sub(q(0), S2p)])
        p_phi = [q_mul(q(1, 2), c) for c in poly_mul(p_x1t2, p_inner)]
        # Linear coefficient p_phi[1] is exact phi'(0)!
        expected_deriv = q_sub(
            q_mul(x1, q_sub(q_mul(q_mul(y, y), S1p), S2p)),
            q_mul(q_mul(q_mul(x1, x1), y), S1p),
        )
        assert p_phi[1] == expected_deriv == q(0), (p_phi[1], expected_deriv)
        # Check S1 = S1' + x1^2, S2 = S2' + x1^2 * S1'
        x1sq = q_mul(x1, x1)
        S1 = q_add(S1p, x1sq)
        S2 = q_add(S2p, q_mul(x1sq, S1p))
        lhs = q_sub(q_mul(q_mul(y, y), S1), S2)
        rhs = q_add(
            q_mul(q_mul(x1, q_sub(y, x1)), S1p),
            q_mul(x1sq, q_mul(y, y)),
        )
        assert lhs == rhs and q_gt(lhs, q(0)), (lhs, rhs)
        # Check y=0 reduction: p_m(0, x1, x') - p_{m-1}(x1, x') == -(x1^2/2) * S2' <= 0
        xs_m = (x1, q(1, 4), q(1, 4))
        y0_diff = q_sub(p_eval(q(0), xs_m), p_eval(x1, xs_m[1:]))
        y0_expected = q_mul(q(-1, 2), q_mul(q_mul(x1, x1), s2(xs_m[1:])))
        assert y0_diff == y0_expected and q_le(y0_diff, q(0))
        checked += 1

    # Concrete point check of y=0, x1=0, S2'=0 on N=3
    assert p_eval(q(1, 3), (q(0), q(1, 3), q(1, 3))) == p_eval(q(1, 3), (q(1, 3), q(1, 3)))
    assert q_sub(
        p_eval(q(0), (q(1, 3), q(1, 3), q(1, 3))),
        p_eval(q(1, 3), (q(1, 3), q(1, 3))),
    ) == q_mul(q(1, 2), q_mul(q(1, 9), q_sub(q(0), q(1, 81))))
    # S2' = 0 => at most 1 nonzero coord in x' => p_3 <= M_2 = 1/1458
    for a in range(1, 11):
        for b in range(1, 11 - a):
            y = q(a, 12)
            x1 = q(b, 12)
            x2 = q(12 - a - b, 12)
            assert q_le(p_eval(y, (x1, q(0), x2)), q(1, 1458))
    print("SUITE2_FOC_IDENTITY=PASS tuples=" + str(checked))


def suite3_base_m2_m3():
    assert fact(6) == 720 and fact(6) // (fact(2) * fact(2)) == 180
    M2 = q(1, 1458)
    assert p_eval(q(1, 3), (q(1, 3), q(1, 3))) == M2
    # Exact grid check over simplex Delta_2 (den = 12): unique max at (1/3, 1/3, 1/3)
    grid_cnt = 0
    for a in range(13):
        for b in range(13 - a):
            c = 12 - a - b
            val = p_eval(q(a, 12), (q(b, 12), q(c, 12)))
            if (a, b, c) == (4, 4, 4):
                assert val == M2
            else:
                assert q_lt(val, M2)
            grid_cnt += 1
    # Exact AM-GM check for p_2(y, (1-y)/2, (1-y)/2) = (1/32)*y^2*(1-y)^4
    # Derivative = (1/16)*y*(1-y)^3*(1 - 3*y)
    for num in range(1, 24):
        y = q(num, 24)
        p2_sym = p_eval(y, (q_div(q_sub(q(1), y), q(2)), q_div(q_sub(q(1), y), q(2))))
        assert p2_sym == q_mul(q(1, 32), q_mul(q_pow(y, 2), q_pow(q_sub(q(1), y), 4)))
        deriv = q_mul(
            q_mul(q(1, 16), y),
            q_mul(q_pow(q_sub(q(1), y), 3), q_sub(q(1), q_mul(q(3), y))),
        )
        if num < 8:
            assert q_gt(deriv, q(0)) and q_lt(p2_sym, M2)
        elif num == 8:
            assert deriv == q(0) and p2_sym == M2
        else:
            assert q_lt(deriv, q(0)) and q_lt(p2_sym, M2)

    # Exact M_3 > M_2 inequality
    p3 = p_eval(q(97, 300), (q(1, 100), q(1, 3), q(1, 3)))
    assert p3 == q(50039681, 72900000000)
    assert M2 == q(50000000, 72900000000)
    diff = q_sub(p3, M2)
    assert diff == q(4409, 8100000000) and q_gt(diff, q(0))
    # Cross-multiply check explicitly
    assert 50039681 * 1458 > 72900000000
    assert 50039681 * 1458 - 72900000000 == 39681 * 1458
    print("SUITE3_BASE_M2_M3=PASS grid=" + str(grid_cnt) + " diff=4409/8100000000")


def build_layered_perm(a0, bs):
    # Leading increasing antilayer of size a0, followed by decreasing layers bs
    perm = list(range(1, a0 + 1))
    cur = a0
    for b in bs:
        for v in range(cur + b, cur, -1):
            perm.append(v)
        cur += b
    return tuple(perm)


def is_124365(seq):
    # Relative order matches (1, 2, 4, 3, 6, 5)
    assert len(seq) == 6
    a, b, c, d, e, f = seq
    return a < b < d < c < f < e


def brute_count_124365(perm):
    n = len(perm)
    cnt = 0
    for i0 in range(n):
        v0 = perm[i0]
        for i1 in range(i0 + 1, n):
            v1 = perm[i1]
            if not (v0 < v1):
                continue
            for i2 in range(i1 + 1, n):
                v2 = perm[i2]
                if not (v1 < v2):
                    continue
                for i3 in range(i2 + 1, n):
                    v3 = perm[i3]
                    if not (v1 < v3 < v2):
                        continue
                    for i4 in range(i3 + 1, n):
                        v4 = perm[i4]
                        if not (v2 < v4):
                            continue
                        for i5 in range(i4 + 1, n):
                            if is_124365((v0, v1, v2, v3, v4, perm[i5])):
                                cnt += 1
    return cnt


def exact_finite_124365(a0, bs):
    N = len(bs)
    c2 = [comb(b, 2) for b in bs]
    u2 = comb(a0, 2) * sum(c2[i] * c2[j] for i in range(N) for j in range(i + 1, N))
    u1 = a0 * sum(
        bs[r] * c2[i] * c2[j]
        for r in range(N)
        for i in range(r + 1, N)
        for j in range(i + 1, N)
    )
    u0 = sum(
        bs[r] * bs[s] * c2[i] * c2[j]
        for r in range(N)
        for s in range(r + 1, N)
        for i in range(s + 1, N)
        for j in range(i + 1, N)
    )
    return u2 + u1 + u0


def suite4_pattern_counting():
    hosts = [
        (2, (2, 2)),       # n = 6 (sigma itself!)
        (3, (2, 2)),       # n = 7
        (2, (3, 2)),       # n = 7
        (2, (2, 2, 2)),    # n = 8
        (1, (1, 2, 2)),    # n = 6
        (1, (2, 2, 2)),    # n = 7
        (0, (1, 1, 2, 2)), # n = 6
        (0, (2, 1, 2, 2)), # n = 7
        (2, (2, 3, 2)),    # n = 9
        (2, (2, 2, 2, 2)), # n = 10
        (1, (1, 2, 3, 2)), # n = 9
        (2, (3, 3)),       # n = 8
        (3, (3, 3)),       # n = 9
        (3, (2, 3, 2)),    # n = 10
    ]
    checked = 0
    for a0, bs in hosts:
        perm = build_layered_perm(a0, bs)
        n = len(perm)
        assert 6 <= n <= 10
        bf = brute_count_124365(perm)
        ex = exact_finite_124365(a0, bs)
        assert bf == ex, (a0, bs, bf, ex)
        if (a0, bs) == (2, (2, 2)):
            assert bf == 1
        checked += 1
    # Check asymptotic density convergence on (k, (k, k)) approaching 180/1458 = 10/81
    target = q(180, 1458)
    assert target == q(10, 81)
    prev_gap = q(1)
    for k in (4, 8, 16, 32):
        n = 3 * k
        dens = q(exact_finite_124365(k, (k, k)), comb(n, 6))
        gap = q_sub(dens, target)
        assert q_gt(gap, q(0)) and q_lt(gap, prev_gap)
        prev_gap = gap
    assert q_lt(prev_gap, q(1, 100))
    print("SUITE4_PATTERN_COUNTING=PASS hosts=" + str(checked) + " lim=10/81")


def main():
    ast_self_audit()
    suite1_splitting_identity()
    suite2_foc_identity()
    suite3_base_m2_m3()
    suite4_pattern_counting()
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
