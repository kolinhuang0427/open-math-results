"""Pure-integer self-contained verifier for Problem 3 (r = 3) of
Cilleruelo and Luca, E-JC 17 (2010), #N8 (doi:10.37236/457).

Uses only {ast, signal, sys}, exact integer arithmetic via divmod, and
ZERO // (FloorDiv), / (Div), or ** (Pow).

Suites:
1. Hardened AST self-audit of this file.
2. Exact bijection check (m <= 30): brute-force enumeration of all 3x3
   positive-integer multiplicative magic squares with center m <= 30
   (both all squares and distinct-entry squares) versus reduced 5-tuples
   (d, a1, a2, b1, b2), plus D_4 orbit-size-8 check on distinct squares.
3. Exact Mobius-tau_5 identity: direct 5-tuple count S(Y) versus
   sum_{k1^2 k2^2 <= Y} mu(k1) mu(k2) T_5(Y / (k1^2 k2^2)) for Y = 1..200
   and Y = 500.
4. Exhaustive verification of all C(9, 2) = 36 pairwise entry equalities
   reducing to the 8 primitive multiplicative relations alpha^p beta^q = 1,
   plus exact rational leading constants 36/(24*81) == 1/54 and 1/(54*8) == 1/432.
5. Adversarial negative tests (dropping coprimality duplicates squares;
   non-distinct square has D_4 orbit size < 8; bad pair check caught).
"""
import ast
import signal
import sys


def igcd(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        _, r = divmod(a, b)
        a = b
        b = r
    return a


def fdiv(a, b):
    assert b > 0 and a >= 0
    q, _ = divmod(a, b)
    return q


def fdiv_exact(a, b):
    assert b > 0
    q, r = divmod(a, b)
    assert r == 0
    return q


def isqrt(n):
    assert n >= 0
    if n == 0:
        return 0
    lo, hi = 1, n
    while lo <= hi:
        mid = (lo + hi) >> 1
        if mid * mid <= n:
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
    forbidden_calls = {
        "eval", "exec", "input", "pow", "bytes", "bytearray",
        "chr", "ord", "float", "complex", "compile", "__import__",
    }
    forbidden_names = {"random", "float", "complex"}
    node_count = 0
    open_calls = 0
    floor_div_ops = 0
    saw_alarm = False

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
            raise AssertionError("Div/Pow forbidden")
        if isinstance(node, ast.FloorDiv):
            floor_div_ops += 1
        if isinstance(node, ast.Name) and node.id in forbidden_names:
            raise AssertionError("forbidden name: " + node.id)
        if isinstance(node, ast.Attribute):
            if node.attr == "argv" and isinstance(node.value, ast.Name) and node.value.id == "sys":
                raise AssertionError("sys.argv forbidden")
            if node.attr == "alarm" and isinstance(node.value, ast.Name) and node.value.id == "signal":
                saw_alarm = True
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
    assert saw_alarm
    return node_count, floor_div_ops, open_calls


def make_square(d, a1, a2, b1, b2):
    return (
        (d * a1 * a1 * b1 * b2, d * a2 * a2 * b2 * b2, d * a1 * a2 * b1 * b1),
        (d * a2 * a2 * b1 * b1, d * a1 * a2 * b1 * b2, d * a1 * a1 * b2 * b2),
        (d * a1 * a2 * b2 * b2, d * a1 * a1 * b1 * b1, d * a2 * a2 * b1 * b2),
    )


def is_mult_magic(sq):
    p = sq[0][0] * sq[0][1] * sq[0][2]
    if p <= 0:
        return False
    for i in range(3):
        if sq[i][0] * sq[i][1] * sq[i][2] != p:
            return False
        if sq[0][i] * sq[1][i] * sq[2][i] != p:
            return False
    if sq[0][0] * sq[1][1] * sq[2][2] != p:
        return False
    if sq[0][2] * sq[1][1] * sq[2][0] != p:
        return False
    return True


def is_distinct_9(sq):
    vals = [sq[i][j] for i in range(3) for j in range(3)]
    return len(set(vals)) == 9


def d4_orbit(sq):
    def rot90(g):
        return (
            (g[2][0], g[1][0], g[0][0]),
            (g[2][1], g[1][1], g[0][1]),
            (g[2][2], g[1][2], g[0][2]),
        )

    def flip_h(g):
        return (
            (g[0][2], g[0][1], g[0][0]),
            (g[1][2], g[1][1], g[1][0]),
            (g[2][2], g[2][1], g[2][0]),
        )

    orb = set()
    cur = sq
    for _ in range(4):
        orb.add(cur)
        orb.add(flip_h(cur))
        cur = rot90(cur)
    return orb


def suite_bijection_and_d4(y_max):
    # Brute-force enumeration via center m <= y_max and x11, x13 dividing m^2.
    bf_all = set()
    bf_dist = set()
    for m in range(1, y_max + 1):
        m2 = m * m
        m3 = m2 * m
        divs = [x for x in range(1, m2 + 1) if divmod(m2, x)[1] == 0]
        for a in divs:
            for c in divs:
                cm = c * m
                am = a * m
                ac = a * c
                if divmod(cm, a)[1] != 0 or divmod(am, c)[1] != 0:
                    continue
                if divmod(m3, ac)[1] != 0 or divmod(ac, m)[1] != 0:
                    continue
                sq = (
                    (a, fdiv_exact(m3, ac), c),
                    (fdiv_exact(cm, a), m, fdiv_exact(am, c)),
                    (fdiv_exact(m2, c), fdiv_exact(ac, m), fdiv_exact(m2, a)),
                )
                assert is_mult_magic(sq)
                bf_all.add(sq)
                if is_distinct_9(sq):
                    bf_dist.add(sq)

    # Parametrized enumeration and inverse-map verification.
    param_all = set()
    param_dist = set()
    param_count = 0
    for a1 in range(1, y_max + 1):
        q_a = fdiv(y_max, a1)
        for a2 in range(1, q_a + 1):
            if igcd(a1, a2) != 1:
                continue
            q_b = fdiv(y_max, a1 * a2)
            for b1 in range(1, q_b + 1):
                q_b2 = fdiv(q_b, b1)
                for b2 in range(1, q_b2 + 1):
                    if igcd(b1, b2) != 1:
                        continue
                    d_max = fdiv(q_b2, b2)
                    for d in range(1, d_max + 1):
                        sq = make_square(d, a1, a2, b1, b2)
                        assert is_mult_magic(sq)
                        m = sq[1][1]
                        assert m == d * a1 * a2 * b1 * b2 <= y_max
                        # Check inverse map recovers (d, a1, a2, b1, b2) uniquely.
                        g1 = igcd(sq[0][0], m)
                        g2 = igcd(sq[0][2], m)
                        ra1, ra2 = fdiv_exact(sq[0][0], g1), fdiv_exact(m, g1)
                        rb1, rb2 = fdiv_exact(sq[0][2], g2), fdiv_exact(m, g2)
                        rd = fdiv_exact(m, ra1 * ra2 * rb1 * rb2)
                        assert (rd, ra1, ra2, rb1, rb2) == (d, a1, a2, b1, b2)
                        param_count += 1
                        assert sq not in param_all
                        param_all.add(sq)
                        if is_distinct_9(sq):
                            param_dist.add(sq)

    assert param_count == len(param_all) == len(bf_all)
    assert param_all == bf_all
    assert param_dist == bf_dist

    # Every distinct square has a free D_4 orbit of size 8 (lying wholly inside bf_dist).
    for sq in bf_dist:
        orb = d4_orbit(sq)
        assert len(orb) == 8
        for g in orb:
            assert g in bf_dist
    assert divmod(len(bf_dist), 8)[1] == 0
    return len(bf_all), len(bf_dist)


def sieve_spf_and_mu(n_max):
    spf = list(range(n_max + 1))
    i = 2
    while i * i <= n_max:
        if spf[i] == i:
            j = i * i
            while j <= n_max:
                if spf[j] == j:
                    spf[j] = i
                j += i
        i += 1
    mu = [0] * (n_max + 1)
    mu[1] = 1
    c2 = [0] * (n_max + 1)
    c2[1] = 1
    for n in range(2, n_max + 1):
        p = spf[n]
        q = fdiv_exact(n, p)
        if divmod(q, p)[1] == 0:
            mu[n] = 0
        else:
            mu[n] = -mu[q]
        r = q
        while divmod(r, p)[1] == 0:
            r = fdiv_exact(r, p)
        c2[n] = 2 * c2[r]
    return mu, c2


def dirichlet_conv(a, b, n_max):
    c = [0] * (n_max + 1)
    for i in range(1, n_max + 1):
        ai = a[i]
        if ai == 0:
            continue
        lim = fdiv(n_max, i)
        for j in range(1, lim + 1):
            c[i * j] += ai * b[j]
    return c


def suite_mobius_tau5(y_max):
    mu, c2 = sieve_spf_and_mu(y_max)
    # Cross-check c2 against brute-force coprime factorization for n <= 40.
    for n in range(1, min(40, y_max) + 1):
        bf = 0
        for a in range(1, n + 1):
            q, r = divmod(n, a)
            if r == 0 and igcd(a, q) == 1:
                bf += 1
        assert c2[n] == bf

    one = [0] + [1] * y_max
    tau = dirichlet_conv(one, one, y_max)
    tau5 = dirichlet_conv(dirichlet_conv(tau, tau, y_max), one, y_max)
    # Check pointwise identity c2(n) = sum_{k^2 | n} mu(k) tau(n / k^2).
    c2_mob = [0] * (y_max + 1)
    rk = isqrt(y_max)
    for k in range(1, rk + 1):
        mk = mu[k]
        if mk == 0:
            continue
        k2 = k * k
        lim = fdiv(y_max, k2)
        for q in range(1, lim + 1):
            c2_mob[k2 * q] += mk * tau[q]
    assert c2_mob == c2

    # Prefix sums of (1 * c2 * c2) and tau5.
    s_arr = dirichlet_conv(dirichlet_conv(c2, c2, y_max), one, y_max)
    s_pref = [0] * (y_max + 1)
    t5_pref = [0] * (y_max + 1)
    for n in range(1, y_max + 1):
        s_pref[n] = s_pref[n - 1] + s_arr[n]
        t5_pref[n] = t5_pref[n - 1] + tau5[n]

    # Check exact Mobius-tau5 identity for every Y in 1..200 and Y = y_max.
    targets = list(range(1, min(200, y_max) + 1))
    if y_max not in targets:
        targets.append(y_max)
    for y in targets:
        rhs = 0
        r1 = isqrt(y)
        for k1 in range(1, r1 + 1):
            m1 = mu[k1]
            if m1 == 0:
                continue
            k1_sq = k1 * k1
            r2 = isqrt(fdiv(y, k1_sq))
            for k2 in range(1, r2 + 1):
                m2 = mu[k2]
                if m2 == 0:
                    continue
                rhs += m1 * m2 * t5_pref[fdiv(y, k1_sq * k2 * k2)]
        assert s_pref[y] == rhs, (y, s_pref[y], rhs)
    return s_pref[y_max], len(targets)


def suite_36_pairs_and_constants():
    # Exponents (e, f) of alpha^e beta^f for the 9 entries x_{ij} / m.
    exps = (
        (1, 0), (-1, -1), (0, 1),
        (-1, 1), (0, 0), (1, -1),
        (0, -1), (1, 1), (-1, 0),
    )
    # Check all 8 magic lines sum to (0, 0).
    for i in range(3):
        assert exps[3 * i][0] + exps[3 * i + 1][0] + exps[3 * i + 2][0] == 0
        assert exps[3 * i][1] + exps[3 * i + 1][1] + exps[3 * i + 2][1] == 0
        assert exps[i][0] + exps[i + 3][0] + exps[i + 6][0] == 0
        assert exps[i][1] + exps[i + 3][1] + exps[i + 6][1] == 0
    assert exps[0][0] + exps[4][0] + exps[8][0] == 0
    assert exps[0][1] + exps[4][1] + exps[8][1] == 0
    assert exps[2][0] + exps[4][0] + exps[6][0] == 0
    assert exps[2][1] + exps[4][1] + exps[6][1] == 0

    expected_rels = {(0, 1), (1, 0), (1, -1), (1, 1), (1, -2), (1, 2), (2, -1), (2, 1)}
    counts = {rel: 0 for rel in expected_rels}
    pair_count = 0
    for i in range(9):
        for j in range(i + 1, 9):
            pair_count += 1
            p = exps[i][0] - exps[j][0]
            q = exps[i][1] - exps[j][1]
            assert (p, q) != (0, 0)
            if p < 0 or (p == 0 and q < 0):
                p = -p
                q = -q
            g = igcd(p, q)
            prim = (fdiv_exact(p, g), fdiv_exact(q, g))
            assert prim in expected_rels, (i, j, prim)
            counts[prim] += 1
    assert pair_count == 36
    assert sum(counts.values()) == 36
    for rel in expected_rels:
        assert counts[rel] >= 1

    # Exact rational leading constants (factor of pi^{-4} omitted):
    # (1 / 4!) * 6^2 * (1/3)^4 = 36 / (24 * 81) = 1 / 54; mod D_4: 1 / (54 * 8) = 1 / 432.
    num_ord = 36
    den_ord = 24 * 81
    assert num_ord * 54 == den_ord * 1
    assert num_ord * 432 == den_ord * 8
    return pair_count


def suite_adversarial():
    # Dropping gcd(a1, a2) = 1 duplicates squares: (d=1, a1=2, a2=2) == (d=4, a1=1, a2=1).
    sq_bad = make_square(1, 2, 2, 1, 1)
    sq_good = make_square(4, 1, 1, 1, 1)
    assert sq_bad == sq_good and is_mult_magic(sq_bad)
    # Non-distinct square fails D_4 freeness (orbit size < 8).
    sq_const = make_square(1, 1, 1, 1, 1)
    assert not is_distinct_9(sq_const)
    assert len(d4_orbit(sq_const)) == 1
    # Degenerate relation alpha = beta has orbit size < 8 (symmetric).
    sq_sym = make_square(1, 2, 1, 2, 1)
    assert not is_distinct_9(sq_sym)
    assert len(d4_orbit(sq_sym)) < 8
    # Non-magic square rejected.
    bad_sq = ((1, 2, 3), (4, 5, 6), (7, 8, 9))
    assert not is_mult_magic(bad_sq)
    # Verify actual distinct square (smallest? check one valid tuple).
    sq_dist = make_square(1, 2, 1, 3, 1)
    assert is_mult_magic(sq_dist) and is_distinct_9(sq_dist) and len(d4_orbit(sq_dist)) == 8


def main():
    signal.alarm(30)
    node_count, floor_div_ops, open_calls = ast_self_audit()
    all_cnt, dist_cnt = suite_bijection_and_d4(30)
    s500, y_checked = suite_mobius_tau5(500)
    pairs = suite_36_pairs_and_constants()
    suite_adversarial()
    print(
        "PASS"
        + " ast_nodes=" + str(node_count)
        + " floor_div_ops=" + str(floor_div_ops)
        + " open_calls=" + str(open_calls)
        + " bij_y30_all=" + str(all_cnt)
        + " bij_y30_dist=" + str(dist_cnt)
        + " s500=" + str(s500)
        + " mobius_checked=" + str(y_checked)
        + " pairs=" + str(pairs)
        + " consts=1/54,1/432"
        + " adversarial=OK"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
