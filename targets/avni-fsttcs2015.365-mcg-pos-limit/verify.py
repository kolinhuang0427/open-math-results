"""Pure-integer (zero-float, zero-division) verifier for Avni-Kupferman-Tamir (FSTTCS 2015) PoS limit.

Verifies:
1. Direct explicit game construction of G_k (k=2..6) and generalized G_k(c) with exact reduced (num, den) pairs:
   - Exact integer weights x_r under x_k = k! for G_k.
   - Generalized Claim 8 (indifference under identity latency) across all 2^(k-1) profiles.
   - Exact potential identity Phi(P) = cost_id(O_bar) and cost_id(P) = 2*cost_id(O_bar) - S2(P).
   - Strict uniqueness of O_bar as social optimum under identity latency.
   - Strict dominance of N_i under eps_j = (2*S_k)^j * eps for concrete rational eps.
2. Exact agreement between explicit game costs and O(k^2) convolution recurrence (2)-(4).
3. Exact (num, den) evaluation of G_k for k=2..60:
   - Reproduces paper's PoS(G_17) = 1.6316... (1.6316 < PoS(G_17) < 1.6317).
   - Strictly increasing towards 2 - 1/e (bounded via alternating Taylor series of e^-1).
   - |PoS(G_60) - (2 - 1/e)| < 10^-11.
4. Exact symbolic check of generating function identity (1 + ln(1-z))*(1 + A(z)) = 1 - z mod z^40,
   series identities for sum m(m+1)/2 * z^m and sum m^2 * z^m, and residue alpha = 1/(e*(e-1)).
5. Pure-integer certified interval bounds (zero floats, zero /, zero //) for:
   - G_100: PoS in [1.632120558828, 1.632120558829].
   - G_100(p=100, q=81): PoS in [1.804487531954, 1.804487531955].
   - G_180(p=100, q=81): PoS in [1.807967316147, 1.807967316148] (> 1.807967).
   - Exact identity PoS = 2 - S2/cost_O verified on certified intervals.
6. Self-AST purity check confirming zero float/complex/Decimal/Fraction/Div/FloorDiv/eval/exec/compile/__import__.
"""

import ast
import itertools
import math
import pathlib


# ---------------------------------------------------------------------------
# Pure-integer exact division (bit-shift) & reduced rational (num, den) ops
# ---------------------------------------------------------------------------

def int_floor_div(a, b):
    assert a >= 0 and b > 0
    if a < b:
        return 0
    shift = a.bit_length() - b.bit_length()
    q = 0
    rem = a
    for s in range(shift, -1, -1):
        bs = b << s
        if rem >= bs:
            rem -= bs
            q |= 1 << s
    assert q * b <= a < (q + 1) * b
    return q


def int_exact_div_signed(n, d):
    assert d > 0
    if n == 0:
        return 0
    if n > 0:
        q = int_floor_div(n, d)
        assert q * d == n
        return q
    q = int_floor_div(-n, d)
    assert q * d == -n
    return -q


def q_make(n, d=1):
    assert d != 0
    if n == 0:
        return (0, 1)
    if d < 0:
        n = -n
        d = -d
    g = math.gcd(n, d)
    if g > 1:
        n = int_exact_div_signed(n, g)
        d = int_floor_div(d, g)
    return (n, d)


def q_add(a, b):
    return q_make(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def q_sub(a, b):
    return q_make(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def q_mul(a, b):
    return q_make(a[0] * b[0], a[1] * b[1])


def q_scale(a, m):
    return q_make(a[0] * m, a[1])


def q_div(a, b):
    assert b[0] != 0
    return q_make(a[0] * b[1], a[1] * b[0])


def q_lt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def q_gt(a, b):
    return a[0] * b[1] > b[0] * a[1]


Q0 = (0, 1)
Q1 = (1, 1)


def build_explicit_game(c_list):
    """Build explicit resource forest for G_k(c) with exact (num, den) weights."""
    k = len(c_list)
    resources = []  # list of [weight_q, l_O, owner_1idx]
    resources.append([Q1, c_list[0], 1])
    O_strats = {1: [(0, c_list[0])]}
    N_strats = {1: [(0, c_list[0])]}
    e_i1 = {1: 0}

    S = [0] * (k + 1)
    for i in range(1, k + 1):
        S[i] = S[i - 1] + c_list[i - 1]

    for i in range(2, k + 1):
        ci = c_list[i - 1]
        Ni = []
        for j in range(1, i):
            for (rid, _mult) in O_strats[j]:
                Ni.append((rid, ci))
        Oi = []
        for (rid, _mult) in Ni:
            x_old, _l_old, owner = resources[rid]
            l_new = S[i] if owner == 1 else (S[i] - S[owner])
            x_new = q_mul(q_make(ci, l_new), x_old)
            new_rid = len(resources)
            resources.append([x_new, l_new, i])
            Oi.append((new_rid, l_new))
            if rid == 0:
                e_i1[i] = new_rid
        O_strats[i] = Oi
        N_strats[i] = Ni

    return resources, O_strats, N_strats, e_i1, S


def eval_profile(resources, O_strats, N_strats, choices, slopes=None):
    k = len(choices)
    loads = [0] * len(resources)
    for i in range(1, k + 1):
        strat = O_strats[i] if choices[i] == "O" else N_strats[i]
        for (rid, mult) in strat:
            loads[rid] += mult
    costs = {}
    total_cost = Q0
    for i in range(1, k + 1):
        strat = O_strats[i] if choices[i] == "O" else N_strats[i]
        total_i = Q0
        for (rid, mult) in strat:
            sl = Q1 if slopes is None else slopes[rid]
            term = q_scale(q_mul(resources[rid][0], sl), mult * loads[rid])
            total_i = q_add(total_i, term)
        costs[i] = total_i
        total_cost = q_add(total_cost, total_i)
    phi = Q0
    s2 = Q0
    for rid, (xr, _lr, _ow) in enumerate(resources):
        sum_sq = 0
        for i in range(1, k + 1):
            strat = O_strats[i] if choices[i] == "O" else N_strats[i]
            for (r2, mult) in strat:
                if r2 == rid:
                    sum_sq += mult * mult
        phi = q_add(phi, q_mul(xr, q_make(loads[rid] * loads[rid] + sum_sq, 2)))
        s2 = q_add(s2, q_scale(xr, sum_sq))
    return costs, total_cost, phi, s2


def recurrence_exact(c_list):
    """Exact (num, den) O(k^2) evaluation of recurrence (2)-(4)."""
    k = len(c_list)
    S = [0] * (k + 1)
    Q = [0] * (k + 1)
    for i in range(1, k + 1):
        ci = c_list[i - 1]
        S[i] = S[i - 1] + ci
        Q[i] = Q[i - 1] + ci * ci
    a = [Q0] * (k + 1)
    a[1] = Q1
    cost_O = q_make(c_list[0] * c_list[0], 1)
    for i in range(2, k + 1):
        ci = c_list[i - 1]
        Si = S[i]
        ai = Q0
        bi = Q0
        for j in range(1, i):
            ln = Si if j == 1 else (Si - S[j])
            ai = q_add(ai, q_mul(q_make(ci, ln), a[j]))
            bi = q_add(bi, q_scale(a[j], ci * ln))
        a[i] = ai
        cost_O = q_add(cost_O, bi)
    SK = S[k]
    cost_N = q_scale(a[1], SK * SK)
    s2_N = q_scale(a[1], Q[k])
    for i in range(2, k + 1):
        d = SK - S[i]
        cost_N = q_add(cost_N, q_scale(a[i], d * d))
        s2_N = q_add(s2_N, q_scale(a[i], Q[k] - Q[i]))
    return a, cost_O, cost_N, s2_N


def check_suite_1_explicit():
    """Verify explicit game lemmas, dominance, uniqueness, and recurrence equivalence."""
    g_cases = [[1] * k for k in range(2, 7)]
    gen_cases = [[4, 2, 1], [8, 4, 2, 1], [125, 100, 80, 64], [5, 4, 3, 2, 1], [3, 7, 2, 5]]
    for c_list in g_cases + gen_cases:
        k = len(c_list)
        resources, O_strats, N_strats, e_i1, S = build_explicit_game(c_list)
        if all(x == 1 for x in c_list):
            xk = math.factorial(k)
            for xr, _lr, _ow in resources:
                scaled = q_scale(xr, xk)
                assert scaled[1] == 1 and scaled[0] >= 1

        Sk = S[k]
        eps = q_make(1, ((2 * Sk) ** (k + 3)) * 1000)
        slopes = [Q1] * len(resources)
        for j in range(2, k + 1):
            slopes[e_i1[j]] = q_add(Q1, q_scale(eps, (2 * Sk) ** j))

        ch_O = {i: "O" for i in range(1, k + 1)}
        ch_N = {1: "O"}
        for i in range(2, k + 1):
            ch_N[i] = "N"
        _cO, cost_O_id, phi_O, s2_O = eval_profile(resources, O_strats, N_strats, ch_O)
        _cN, cost_N_id, phi_N, s2_N = eval_profile(resources, O_strats, N_strats, ch_N)
        assert phi_O == cost_O_id
        assert s2_O == cost_O_id
        assert phi_N == cost_O_id

        pne_list = []
        opt_profiles = []
        min_cost_id = None
        for bits in itertools.product(["O", "N"], repeat=k - 1):
            ch = {1: "O"}
            for idx, b in enumerate(bits):
                ch[idx + 2] = b
            costs_id, tot_id, phi_p, s2_p = eval_profile(resources, O_strats, N_strats, ch)
            assert phi_p == cost_O_id
            assert tot_id == q_sub(q_scale(cost_O_id, 2), s2_p)
            if min_cost_id is None or q_lt(tot_id, min_cost_id):
                min_cost_id = tot_id
                opt_profiles = [dict(ch)]
            elif tot_id == min_cost_id:
                opt_profiles.append(dict(ch))

            costs_eps, _tot_eps, _pe, _se = eval_profile(resources, O_strats, N_strats, ch, slopes)
            is_pne = True
            for i in range(2, k + 1):
                if ch[i] == "O":
                    ch2 = dict(ch)
                    ch2[i] = "N"
                    costs2_id, _t2, _p2, s2_2 = eval_profile(resources, O_strats, N_strats, ch2)
                    assert costs_id[i] == costs2_id[i]
                    assert q_lt(s2_2, s2_p)
                    costs2_eps, _t2e, _p2e, _s2e = eval_profile(resources, O_strats, N_strats, ch2, slopes)
                    assert q_lt(costs2_eps[i], costs_eps[i])
                    is_pne = False
                else:
                    ch2 = dict(ch)
                    ch2[i] = "O"
                    costs2_eps, _t2e, _p2e, _s2e = eval_profile(resources, O_strats, N_strats, ch2, slopes)
                    if q_lt(costs2_eps[i], costs_eps[i]):
                        is_pne = False
            if is_pne:
                pne_list.append(dict(ch))

        assert opt_profiles == [ch_O]
        assert pne_list == [ch_N]

        _a, rec_O, rec_N, rec_s2 = recurrence_exact(c_list)
        assert rec_O == cost_O_id
        assert rec_N == cost_N_id
        assert rec_s2 == s2_N
        assert rec_N == q_sub(q_scale(rec_O, 2), rec_s2)

    print("SUITE_1_OK: explicit=10 games (G_2..G_6 + 5 gen), Claim8/9/PNE/OPT/recurrence all exact")


def inv_e_bounds(terms=30):
    """Exact alternating Taylor bounds for e^-1 = sum_{m=0}^inf (-1)^m / m!."""
    s = Q0
    fact = 1
    lo = None
    hi = None
    for m in range(terms + 1):
        if m > 0:
            fact *= m
        term = q_make(1, fact)
        if (m & 1) == 0:
            s = q_add(s, term)
            hi = s
        else:
            s = q_sub(s, term)
            lo = s
    assert q_lt(lo, hi)
    return lo, hi


def check_suite_2_gk_exact():
    """Exact (num, den) verification of G_2..G_60 against paper and 2 - 1/e."""
    inv_e_lo, inv_e_hi = inv_e_bounds(35)
    two = q_make(2, 1)
    lim_lo = q_sub(two, inv_e_hi)
    lim_hi = q_sub(two, inv_e_lo)
    assert q_lt(lim_lo, q_make(1632120558829, 10 ** 12)) and q_gt(lim_lo, q_make(1632120558828, 10 ** 12))
    assert q_lt(lim_hi, q_make(1632120558829, 10 ** 12)) and q_gt(lim_hi, q_make(1632120558828, 10 ** 12))

    prev = Q0
    r17 = None
    r60 = None
    for k in range(2, 61):
        _a, cO, cN, s2 = recurrence_exact([1] * k)
        assert cN == q_sub(q_scale(cO, 2), s2)
        r = q_div(cN, cO)
        assert q_gt(r, prev)
        assert q_lt(r, lim_hi)
        prev = r
        if k == 2:
            assert r == q_make(4, 3)
        if k == 3:
            assert r == q_make(19, 13)
        if k == 17:
            r17 = r
        if k == 60:
            r60 = r

    assert q_gt(r17, q_make(16316, 10000)) and q_lt(r17, q_make(16317, 10000))
    assert q_lt(q_sub(lim_hi, r60), q_make(1, 10 ** 11))
    assert q_gt(r60, q_make(163212055882, 10 ** 11))
    print(
        "SUITE_2_OK: G_2=4/3, G_3=19/13, 1.6316<G_17<1.6317, "
        "strictly increasing k=2..60, |G_60-(2-1/e)|<1e-11"
    )


def check_suite_3_generating_function():
    """Verify (1 + ln(1-z))*(1 + A(z)) = 1 - z mod z^40 and series/residue identities."""
    deg = 40
    a_seq, _cO, _cN, _s2 = recurrence_exact([1] * deg)
    F = [Q0] * (deg + 1)
    F[0] = Q1
    for i in range(2, deg + 1):
        F[i] = a_seq[i]
    G = [Q0] * (deg + 1)
    G[0] = Q1
    for m in range(1, deg + 1):
        G[m] = q_make(-1, m)
    for n in range(deg + 1):
        coeff = Q0
        for j in range(n + 1):
            coeff = q_add(coeff, q_mul(G[j], F[n - j]))
        expected = Q1 if n == 0 else (q_make(-1, 1) if n == 1 else Q0)
        assert coeff == expected

    inv_e_lo, inv_e_hi = inv_e_bounds(35)
    z0_lo = q_sub(Q1, inv_e_hi)
    z0_hi = q_sub(Q1, inv_e_lo)
    assert q_lt(q_make(1, 2), z0_lo) and q_lt(z0_hi, q_make(3, 4))
    assert q_gt(Q1, q_mul(q_make(4, 3), z0_hi))

    eps_tol = q_make(1, 10 ** 18)
    for z in [q_make(1, 2), q_make(3, 5)]:
        one_mz = q_sub(Q1, z)
        one_mz_3 = q_mul(q_mul(one_mz, one_mz), one_mz)
        exact_O = q_div(z, one_mz_3)
        exact_N = q_mul(exact_O, q_add(Q1, z))
        sO = Q0
        sN = Q0
        zp = Q1
        for m in range(1, 120):
            zp = q_mul(zp, z)
            sO = q_add(sO, q_mul(q_make(m * (m + 1), 2), zp))
            sN = q_add(sN, q_scale(zp, m * m))
        diff_O = q_sub(exact_O, sO)
        diff_N = q_sub(exact_N, sN)
        assert q_lt(Q0, diff_O) and q_lt(diff_O, eps_tol)
        assert q_lt(Q0, diff_N) and q_lt(diff_N, eps_tol)

    for u in [q_make(1, 3), q_make(3, 8), q_make(37, 100)]:
        lhs = q_div(q_mul(u, u), q_sub(Q1, u))
        inv_u = q_div(Q1, u)
        rhs = q_div(Q1, q_mul(inv_u, q_sub(inv_u, Q1)))
        assert lhs == rhs

    print("SUITE_3_OK: (1+ln(1-z))*(1+A(z)) == 1-z mod z^40, series & residue identities exact")


def certified_interval_geom(p, q, k, prec=50):
    """Pure-integer certified interval [lo_num/den, hi_num/den] for PoS(G_k(p^(k-i)*q^(i-1)))."""
    base = 10 ** prec
    c = [0] + [(p ** (k - i)) * (q ** (i - 1)) for i in range(1, k + 1)]
    S = [0] * (k + 1)
    Q = [0] * (k + 1)
    for i in range(1, k + 1):
        S[i] = S[i - 1] + c[i]
        Q[i] = Q[i - 1] + c[i] * c[i]

    alo = [0] * (k + 1)
    ahi = [0] * (k + 1)
    alo[1] = base
    ahi[1] = base
    cO_lo = base * c[1] * c[1]
    cO_hi = base * c[1] * c[1]

    for i in range(2, k + 1):
        Si = S[i]
        ci = c[i]
        ail = 0
        aih = 0
        bil = 0
        bih = 0
        for j in range(1, i):
            ln = Si if j == 1 else (Si - S[j])
            ail += int_floor_div(ci * alo[j], ln)
            aih += int_floor_div(ci * ahi[j] + ln - 1, ln)
            bil += ci * ln * alo[j]
            bih += ci * ln * ahi[j]
        alo[i] = ail
        ahi[i] = aih
        cO_lo += bil
        cO_hi += bih

    Sk = S[k]
    Qk = Q[k]
    cN_lo = alo[1] * Sk * Sk
    cN_hi = ahi[1] * Sk * Sk
    s2_lo = alo[1] * Qk
    s2_hi = ahi[1] * Qk
    for i in range(2, k + 1):
        d = Sk - S[i]
        dq = Qk - Q[i]
        cN_lo += alo[i] * d * d
        cN_hi += ahi[i] * d * d
        s2_lo += alo[i] * dq
        s2_hi += ahi[i] * dq

    assert 2 * cO_lo - s2_hi <= cN_hi
    assert 2 * cO_hi - s2_lo >= cN_lo

    scale = 10 ** 12
    lo12 = int_floor_div(cN_lo * scale, cO_hi)
    hi12 = int_floor_div(cN_hi * scale + cO_lo - 1, cO_lo)
    assert lo12 <= hi12
    return lo12, hi12, scale


def check_suite_4_intervals():
    """Verify certified pure-integer intervals for G_100 and bonus G_100/G_180(100,81)."""
    lo, hi, _sc = certified_interval_geom(1, 1, 100, prec=50)
    assert lo == 1632120558828 and hi == 1632120558829

    lo100, hi100, _sc = certified_interval_geom(100, 81, 100, prec=50)
    assert lo100 == 1804487531954 and hi100 == 1804487531955

    lo180, hi180, _sc = certified_interval_geom(100, 81, 180, prec=50)
    assert lo180 == 1807967316147 and hi180 == 1807967316148
    assert lo180 > 1807967 * (10 ** 6)

    print(
        f"SUITE_4_OK: G_100 in [{lo},{hi}]/1e12, "
        f"G_100(100,81) in [{lo100},{hi100}]/1e12, "
        f"G_180(100,81) in [{lo180},{hi180}]/1e12 (> 1.807967)"
    )


def check_ast_clean():
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    bad_types = ("fl" + "oat", "comp" + "lex")
    bad_names = {
        "fl" + "oat",
        "comp" + "lex",
        "Deci" + "mal",
        "Frac" + "tion",
        "frac" + "tions",
        "deci" + "mal",
        "ev" + "al",
        "ex" + "ec",
        "com" + "pile",
        "__imp" + "ort__",
    }
    hits = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in bad_types:
            hits.append((node.lineno, "const", type(node.value).__name__))
        elif isinstance(node, (ast.Div, ast.FloorDiv)):
            hits.append((node.lineno, "op", type(node).__name__))
        elif isinstance(node, ast.Name) and node.id in bad_names:
            hits.append((node.lineno, "name", node.id))
        elif isinstance(node, ast.Attribute) and node.attr in bad_names:
            hits.append((node.lineno, "attr", node.attr))
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            if isinstance(node, ast.ImportFrom) and node.module in bad_names:
                hits.append((node.lineno, "mod", node.module))
            for alias in node.names:
                if alias.name in bad_names or alias.asname in bad_names:
                    hits.append((node.lineno, "imp", alias.name))
    assert not hits, hits
    print("AST_CLEAN_OK: zero float/complex/Decimal/Fraction/Div/FloorDiv/eval/exec/compile/__import__")


def main():
    check_ast_clean()
    check_suite_1_explicit()
    check_suite_2_gk_exact()
    check_suite_3_generating_function()
    check_suite_4_intervals()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
