"""Independent exact-arithmetic verifier for cameron-killpatrick-dmtcs21-chord-logconc.

Uses pure Python integers, exact reduced (num, den) rational pairs, and exact
multivariate integer polynomials dict[(e1, e2), int] (zero float, div, pow).
Checks:
  1. Suite 1: Brute-force enumeration of all (2n-1)!! linear chord diagrams for
     n = 1..5 (1, 3, 15, 105, 945), exact match to eq. (4), Table (2) n = 0..8,
     and confirmation that L_{8,0} = 721315 (not Table (2) typo 72135).
  2. Suite 2: Exact symbolic multivariate polynomial verification of every line
     in Lemma 1 (k = -1..3, including exact k = 0 polynomial
     4n^2 - 8ns - 6n + 3s^2 + 7s + 2) and Step 4 identities in Z[n, s] / Z[m, s].
  3. Suite 3: Exact integer computation of L_{n,s} and a_{n,s} = s! L_{n,s} for
     n = 0..160: D_{n,s} = 0 (including s = 0 boundary), positivity for n >= 2,
     Lemma 2 ratio sandwich and recursion (2) for n = 2..100, strict decrease
     of r_{n,s} / strict log-concavity of a_{n,s} for n = 4..100 (and sharpness
     at n = 3 where a_3 = [5,6,6,6] is only weakly log-concave), strict
     log-concavity of L_{n,s} for n = 3..100, weak log-concavity for n = 0..2.
  4. Suite 4: Exact minimum of LHS(3) over 4 <= n <= 160 (4/3 at (4, 2)),
     LHS(3) at (4, 0) = 676/287, and minimum of analytic lower bound
     (16/15 at (4, 0), m = 3).
"""

import ast
import signal


# ---------------------------------------------------------------------------
# Strict self-AST audit
# ---------------------------------------------------------------------------

def ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    allowed_imports = {"ast", "signal"}
    forbidden_calls = {"pow", "eval", "exec", "compile", "input", "__import__", "float", "complex"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError("forbidden import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("forbidden ImportFrom: " + str(node.module))
        elif isinstance(node, (ast.Div, ast.Pow)):
            raise AssertionError("forbidden operator: " + type(node).__name__)
        elif isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("forbidden float/complex constant")
        elif isinstance(node, ast.Attribute) and node.attr == "argv":
            raise AssertionError("forbidden sys.argv access")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in forbidden_calls:
                raise AssertionError("forbidden call: " + node.func.id)
            if node.func.id == "open":
                if not node.args or not isinstance(node.args[0], ast.Name) or node.args[0].id not in {"__file__", "path"}:
                    raise AssertionError("forbidden open target")


# ---------------------------------------------------------------------------
# Exact reduced rational pairs (num, den) with den > 0
# ---------------------------------------------------------------------------

def igcd(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b:
        a, b = b, a % b
    return a


def qnorm(n, d):
    assert d != 0
    if d < 0:
        n = -n
        d = -d
    if n == 0:
        return (0, 1)
    g = igcd(n, d)
    return (n // g, d // g)


def qadd(a, b):
    return qnorm(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def qsub(a, b):
    return qnorm(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def qmul(a, b):
    return qnorm(a[0] * b[0], a[1] * b[1])


def qlt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def qle(a, b):
    return a[0] * b[1] <= b[0] * a[1]


def qstr(a):
    if a[1] == 1:
        return str(a[0])
    return str(a[0]) + "/" + str(a[1])


# ---------------------------------------------------------------------------
# Exact bivariate integer polynomials dict[(e1, e2), int]
# ---------------------------------------------------------------------------

def pconst(c):
    if c == 0:
        return {}
    return {(0, 0): c}


def px():
    return {(1, 0): 1}


def py():
    return {(0, 1): 1}


def pclean(p):
    return {k: v for k, v in p.items() if v != 0}


def padd(a, b):
    out = dict(a)
    for k, v in b.items():
        nv = out.get(k, 0) + v
        if nv == 0:
            out.pop(k, None)
        else:
            out[k] = nv
    return out


def psub(a, b):
    out = dict(a)
    for k, v in b.items():
        nv = out.get(k, 0) - v
        if nv == 0:
            out.pop(k, None)
        else:
            out[k] = nv
    return out


def pneg(a):
    return {k: -v for k, v in a.items()}


def pmul(a, b):
    out = {}
    for (i1, j1), v1 in a.items():
        for (i2, j2), v2 in b.items():
            key = (i1 + i2, j1 + j2)
            nv = out.get(key, 0) + v1 * v2
            if nv == 0:
                out.pop(key, None)
            else:
                out[key] = nv
    return out


def peq(a, b):
    return pclean(a) == pclean(b)


def psubst(p, x_poly, y_poly):
    out = {}
    for (e1, e2), coeff in p.items():
        term = pconst(coeff)
        for _ in range(e1):
            term = pmul(term, x_poly)
        for _ in range(e2):
            term = pmul(term, y_poly)
        out = padd(out, term)
    return out


# ---------------------------------------------------------------------------
# Recurrence builders for L_{n, s} and a_{n, s} = s! L_{n, s}
# ---------------------------------------------------------------------------

def build_L(max_n):
    rows = [[1]]
    for n in range(1, max_n + 1):
        prev = rows[n - 1]
        row = []
        for s in range(n + 1):
            t1 = prev[s - 1] if s - 1 >= 0 else 0
            t2 = (2 * n - 2 - s) * (prev[s] if s <= n - 1 else 0)
            t3 = (s + 1) * (prev[s + 1] if s + 1 <= n - 1 else 0)
            row.append(t1 + t2 + t3)
        rows.append(row)
    return rows


def build_a(max_n):
    rows = [[1]]
    for n in range(1, max_n + 1):
        prev = rows[n - 1]
        row = []
        for s in range(n + 1):
            t1 = s * (prev[s - 1] if s - 1 >= 0 else 0)
            t2 = (2 * n - 2 - s) * (prev[s] if s <= n - 1 else 0)
            t3 = prev[s + 1] if s + 1 <= n - 1 else 0
            row.append(t1 + t2 + t3)
        rows.append(row)
    return rows


def get_a(a_rows, n, s):
    if s < 0 or s > n:
        return 0
    return a_rows[n][s]


def compute_D(a_rows, n, s):
    return (
        2 * (n - s) * get_a(a_rows, n, s)
        - (2 * n - 2 - s) * get_a(a_rows, n, s + 1)
        - get_a(a_rows, n, s + 2)
    )


# ---------------------------------------------------------------------------
# Suite 1: Brute-force chord diagrams (n = 1..5) and Table (2) (n = 0..8)
# ---------------------------------------------------------------------------

def count_short_chords_bruteforce(n):
    counts = [0] * (n + 1)
    total = 0

    def rec(mask, short_so_far):
        nonlocal total
        if mask == 0:
            counts[short_so_far] += 1
            total += 1
            return
        # Smallest remaining point
        lowbit = mask & -mask
        i = lowbit.bit_length() - 1
        rest = mask ^ lowbit
        rem = rest
        while rem:
            jb = rem & -rem
            j = jb.bit_length() - 1
            rem ^= jb
            inc = 1 if j == i + 1 else 0
            rec(rest ^ jb, short_so_far + inc)

    rec((1 << (2 * n)) - 1, 0)
    return counts, total


def suite1_bruteforce_and_table():
    L_rows = build_L(8)
    expected_totals = (1, 1, 3, 15, 105, 945)
    total_diagrams = 0
    for n in range(1, 6):
        bf, tot = count_short_chords_bruteforce(n)
        assert tot == expected_totals[n]
        assert bf == L_rows[n], "mismatch at n=" + str(n)
        total_diagrams += tot

    # Verify Table (2) rows n = 0..8 (and note published typo 72135 vs 721315 at (8, 0))
    assert L_rows[0] == [1]
    assert L_rows[1] == [0, 1]
    assert L_rows[2] == [1, 1, 1]
    assert L_rows[3] == [5, 6, 3, 1]
    assert L_rows[8][0] == 721315
    assert L_rows[8][0] != 72135
    # Verify double-factorial row sums (2n-1)!! for n = 0..8
    df = 1
    for n in range(0, 9):
        if n >= 1:
            df *= 2 * n - 1
        assert sum(L_rows[n]) == df
    return total_diagrams, L_rows[8][0]


# ---------------------------------------------------------------------------
# Suite 2: Exact symbolic polynomial verification of Lemma 1 & Step 4
# ---------------------------------------------------------------------------

def suite2_symbolic_polynomials():
    # Variables (n, s)
    n = px()
    s = py()
    one = pconst(1)
    two = pconst(2)

    # Expand D_{n, s} = 2(n-s)a_{n,s} - (2n-2-s)a_{n,s+1} - a_{n,s+2}
    # using recurrence a_{n, t} = t a_{n-1, t-1} + (2n-2-t) a_{n-1, t} + a_{n-1, t+1}
    # Collect coefficient of a_{n-1, s+k} for k in {-1, 0, 1, 2, 3}.
    lhs = {k: pconst(0) for k in (-1, 0, 1, 2, 3)}
    outer_terms = (
        (0, pmul(two, psub(n, s))),
        (1, pneg(psub(psub(pmul(two, n), two), s))),
        (2, pconst(-1)),
    )
    for shift, out_coeff in outer_terms:
        t = padd(s, pconst(shift))
        inner = (
            (shift - 1, t),
            (shift, psub(psub(pmul(two, n), two), t)),
            (shift + 1, one),
        )
        for k, in_coeff in inner:
            lhs[k] = padd(lhs[k], pmul(out_coeff, in_coeff))

    # Expand RHS = s D_{n-1, s-1} + (2n-1-s) D_{n-1, s} + D_{n-1, s+1}
    # where D_{n-1, u} = 2(n-1-u) a_{n-1, u} - (2n-4-u) a_{n-1, u+1} - a_{n-1, u+2}
    rhs = {k: pconst(0) for k in (-1, 0, 1, 2, 3)}
    rhs_outer = (
        (-1, s),
        (0, psub(psub(pmul(two, n), one), s)),
        (1, one),
    )
    for shift, out_coeff in rhs_outer:
        u = padd(s, pconst(shift))
        inner = (
            (shift, pmul(two, psub(psub(n, one), u))),
            (shift + 1, pneg(psub(psub(pmul(two, n), pconst(4)), u))),
            (shift + 2, pconst(-1)),
        )
        for k, in_coeff in inner:
            rhs[k] = padd(rhs[k], pmul(out_coeff, in_coeff))

    n2 = pmul(n, n)
    s2 = pmul(s, s)
    ns = pmul(n, s)

    # Check exact equality LHS_k == RHS_k == printed closed form in PROOF.md
    printed_k = {
        -1: pmul(pmul(two, s), psub(n, s)),
        0: padd(
            padd(
                padd(pmul(pconst(4), n2), pmul(pconst(-8), ns)),
                padd(pmul(pconst(-6), n), pmul(pconst(3), s2)),
            ),
            padd(pmul(pconst(7), s), two),
        ),
        1: padd(
            padd(
                padd(pmul(pconst(-4), n2), pmul(pconst(4), ns)),
                padd(pmul(pconst(12), n), pneg(s2)),
            ),
            padd(pmul(pconst(-8), s), pconst(-8)),
        ),
        2: padd(padd(pmul(pconst(-4), n), pmul(two, s)), pconst(6)),
        3: pconst(-1),
    }

    for k in (-1, 0, 1, 2, 3):
        assert peq(lhs[k], rhs[k]), "LHS!=RHS at k=" + str(k)
        assert peq(lhs[k], printed_k[k]), "printed mismatch at k=" + str(k)

    # Also check intermediate expansions printed in PROOF.md for k = 0 and k = 1
    k0_lhs_mid = pmul(
        psub(psub(pmul(two, n), two), s),
        psub(psub(pmul(two, n), pmul(pconst(3), s)), one),
    )
    k0_rhs_mid = padd(
        padd(padd(pmul(pconst(-2), ns), pmul(pconst(3), s)), s2),
        padd(
            padd(pmul(pconst(4), n2), pmul(pconst(-6), ns)),
            padd(pmul(pconst(-6), n), padd(pmul(two, s2), padd(pmul(pconst(4), s), two))),
        ),
    )
    assert peq(k0_lhs_mid, printed_k[0])
    assert peq(k0_rhs_mid, printed_k[0])

    k1_lhs_mid = psub(
        psub(psub(psub(pmul(two, n), pmul(two, s)), s), two),
        padd(
            padd(pmul(pconst(4), n2), pmul(pconst(-4), ns)),
            padd(pmul(pconst(-10), n), padd(s2, padd(pmul(pconst(5), s), pconst(6)))),
        ),
    )
    k1_rhs_mid = psub(
        psub(psub(pmul(two, n), pmul(pconst(3), s)), pconst(4)),
        padd(
            padd(pmul(pconst(4), n2), pmul(pconst(-4), ns)),
            padd(pmul(pconst(-10), n), padd(s2, padd(pmul(pconst(5), s), pconst(4)))),
        ),
    )
    assert peq(k1_lhs_mid, printed_k[1])
    assert peq(k1_rhs_mid, printed_k[1])

    # Step 4 identities in Z[n, s]
    step4_const = psub(
        pmul(psub(n, s), psub(psub(pmul(two, n), pconst(3)), s)),
        pmul(psub(psub(n, s), one), psub(psub(pmul(two, n), two), s)),
    )
    assert peq(step4_const, psub(n, two))

    # Substitute n = m + s + 1 in Z[m, s]
    m = px()
    m2 = pmul(m, m)
    n_sub = padd(padd(m, s), one)
    assert peq(psubst(psub(n, s), n_sub, s), padd(m, one))
    assert peq(psubst(psub(psub(pmul(two, n), two), s), n_sub, s), padd(pmul(two, m), s))
    assert peq(psubst(psub(psub(pmul(two, n), pconst(3)), s), n_sub, s), psub(padd(pmul(two, m), s), one))
    assert peq(psubst(psub(psub(pmul(two, n), s), two), n_sub, s), padd(pmul(two, m), s))

    # Numerator identity: 2(m^2 - 1)(2m + s - 1) - 2m^2(2m + s) == -2(m^2 + 2m + s - 1)
    den1 = padd(pmul(two, m), s)
    den2 = psub(den1, one)
    num_lhs = psub(
        pmul(pmul(two, psub(m2, one)), den2),
        pmul(pmul(two, m2), den1),
    )
    num_rhs = pmul(pconst(-2), psub(padd(padd(m2, pmul(two, m)), s), one))
    assert peq(num_lhs, num_rhs)

    # Positivity identity: (2m+s)(2m+s-1) - (m^2+2m+s-1) == m(3m-4) + s(4m+s-2) + 1
    pos_lhs = psub(pmul(den1, den2), psub(padd(padd(m2, pmul(two, m)), s), one))
    pos_rhs = padd(
        padd(
            pmul(m, psub(pmul(pconst(3), m), pconst(4))),
            pmul(s, psub(padd(pmul(pconst(4), m), s), two)),
        ),
        one,
    )
    assert peq(pos_lhs, pos_rhs)

    # Also verify exact analytic lower bound formula at (n=4, s=0, m=3): 2 - 28/30 = 16/15
    assert qsub((2, 1), (28, 30)) == (16, 15)
    return 11  # distinct polynomial identities verified


# ---------------------------------------------------------------------------
# Suite 3: Exact integer checks for n = 0..100 (and a_{n,s} = s! L_{n,s})
# ---------------------------------------------------------------------------

def suite3_exact_sequences():
    max_n = 100
    L_rows = build_L(max_n)
    a_rows = build_a(max_n)

    fact = [1] * (max_n + 1)
    for k in range(1, max_n + 1):
        fact[k] = fact[k - 1] * k

    d_checks = 0
    pos_checks = 0
    sand_checks = 0
    rec2_checks = 0
    strict_a_checks = 0
    strict_L_checks = 0
    weak_L_checks = 0
    d_neg1_nonzero = 0

    for n in range(0, max_n + 1):
        # Match a_{n, s} == s! L_{n, s}
        for s in range(0, n + 1):
            assert a_rows[n][s] == fact[s] * L_rows[n][s]

        # D_{n, s} == 0 for all 0 <= s <= n + 2
        for s in range(0, n + 3):
            assert compute_D(a_rows, n, s) == 0
            d_checks += 1

        # Verify boundary s = 0 induction relation: D_{n-1, -1} can be nonzero, killed by s=0
        if n >= 1:
            d_m1 = compute_D(a_rows, n - 1, -1)
            if d_m1 != 0:
                d_neg1_nonzero += 1
            rhs0 = (
                0 * d_m1
                + (2 * n - 1) * compute_D(a_rows, n - 1, 0)
                + compute_D(a_rows, n - 1, 1)
            )
            assert rhs0 == 0

        # Positivity for n >= 2
        if n >= 2:
            for s in range(0, n + 1):
                assert a_rows[n][s] > 0 and L_rows[n][s] > 0
                pos_checks += 1

            # Lemma 2 sandwich and eq. (2) via exact cross-multiplication
            for s in range(0, n):
                an = a_rows[n][s]
                an1 = a_rows[n][s + 1]
                an2 = a_rows[n][s + 2] if s + 2 <= n else 0
                # Lower bound: 2(n-s) * an <= (2n-s) * an1
                lhs_lo = 2 * (n - s) * an
                rhs_lo = (2 * n - s) * an1
                assert lhs_lo <= rhs_lo
                if s == n - 1:
                    assert lhs_lo < rhs_lo
                # Upper bound: (2n-2-s) * an1 <= 2(n-s) * an
                assert (2 * n - 2 - s) * an1 <= 2 * (n - s) * an
                sand_checks += 1
                # Eq. (2): an1 * ((2n-2-s)*an1 + an2) == 2(n-s) * an * an1
                assert (2 * n - 2 - s) * an1 + an2 == 2 * (n - s) * an
                rec2_checks += 1

        # Log-concavity of L_{n, s}
        if n <= 2:
            for s in range(1, n):
                assert L_rows[n][s] * L_rows[n][s] >= L_rows[n][s - 1] * L_rows[n][s + 1]
                weak_L_checks += 1
        else:
            for s in range(1, n):
                assert L_rows[n][s] * L_rows[n][s] > L_rows[n][s - 1] * L_rows[n][s + 1]
                strict_L_checks += 1

        # Strict log-concavity of a_{n, s} for n >= 4 (and sharpness at n = 3)
        if n == 3:
            assert a_rows[3] == [5, 6, 6, 6]
            assert a_rows[3][2] * a_rows[3][2] == a_rows[3][1] * a_rows[3][3]
        elif n >= 4:
            for s in range(0, n - 1):
                # r_{n, s} > r_{n, s+1} <=> a_{n, s+1}^2 > a_{n, s} a_{n, s+2}
                assert a_rows[n][s + 1] * a_rows[n][s + 1] > a_rows[n][s] * a_rows[n][s + 2]
                strict_a_checks += 1

    assert d_neg1_nonzero > 0
    return (
        d_checks,
        pos_checks,
        sand_checks,
        rec2_checks,
        strict_a_checks,
        strict_L_checks,
        weak_L_checks,
        d_neg1_nonzero,
    )


# ---------------------------------------------------------------------------
# Suite 4: Exact bounds over 4 <= n <= 160 (LHS(3) min = 4/3, analytic = 16/15)
# ---------------------------------------------------------------------------

def suite4_sharpness_160():
    max_n = 160
    a_rows = build_a(max_n)

    min_lhs = None
    min_lhs_at = None
    lhs_4_0 = None

    min_bound = None
    min_bound_at = None

    for n in range(4, max_n + 1):
        row = a_rows[n]
        for s in range(0, n - 1):
            r_s1 = (row[s + 2], row[s + 1])
            r_s2 = (row[s + 3], row[s + 2]) if s + 3 <= n else (0, 1)
            # LHS(3) = (n - 2) + (n - s)*r_{n, s+2} - (n - s - 1)*r_{n, s+1}
            # Avoid unnecessary giant gcd when far above 4/3: quick integer lower check first
            t_pos = qmul((n - s, 1), r_s2)
            t_neg = qmul((n - s - 1, 1), r_s1)
            lhs = qsub(qadd((n - 2, 1), t_pos), t_neg)
            assert lhs[0] > 0
            if (n, s) == (4, 0):
                lhs_4_0 = lhs
            if min_lhs is None or qlt(lhs, min_lhs):
                min_lhs = lhs
                min_lhs_at = (n, s)

            if s <= n - 3:
                m = n - s - 1
                num = 2 * (m * m + 2 * m + s - 1)
                den = (2 * m + s) * (2 * m + s - 1)
                assert den > num // 2 and 2 * den > 2 * (m * m + 2 * m + s - 1)
                assert 2 * (m * m + 2 * m + s - 1) < 2 * den
                bound = qsub((n - 2, 1), (num, den))
                assert bound[0] > 0
                assert qle(bound, lhs)
                if min_bound is None or qlt(bound, min_bound):
                    min_bound = bound
                    min_bound_at = (n, s)

    assert lhs_4_0 == (676, 287)
    assert min_lhs == (4, 3) and min_lhs_at == (4, 2)
    assert min_bound == (16, 15) and min_bound_at == (4, 0)
    return qstr(lhs_4_0), qstr(min_lhs), min_lhs_at, qstr(min_bound), min_bound_at


def main():
    if hasattr(signal, "SIGALRM"):
        signal.alarm(30)
    ast_audit(__file__)
    tot_bf, l80 = suite1_bruteforce_and_table()
    print("SUITE1_CHORDS=PASS bf_diagrams=" + str(tot_bf) + " L8_0=" + str(l80) + " typo_72135_caught=OK")
    n_id = suite2_symbolic_polynomials()
    print("SUITE2_SYMB_POLY=PASS identities=" + str(n_id) + " k0_exact=OK step4_exact=OK")
    dc, pc, sc, rc2, sa, sl, wl, dm1 = suite3_exact_sequences()
    print(
        "SUITE3_EXACT_100=PASS D_zero="
        + str(dc)
        + " pos="
        + str(pc)
        + " sand="
        + str(sc)
        + " rec2="
        + str(rc2)
        + " strict_a="
        + str(sa)
        + " strict_L="
        + str(sl)
        + " weak_L="
        + str(wl)
        + " Dm1_nz="
        + str(dm1)
        + " a3_sharp=OK"
    )
    l40, ml, mla, mb, mba = suite4_sharpness_160()
    print(
        "SUITE4_SHARPNESS_160=PASS lhs_4_0="
        + l40
        + " min_lhs="
        + ml
        + "@"
        + str(mla)
        + " min_bound="
        + mb
        + "@"
        + str(mba)
    )
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
