"""Deterministic pure-integer verifier for Bendkowski (FSCD 2019, 7:15, Conj. 20).

Checks:
  1. Hardened AST self-audit (imports strictly {ast, signal, sys}; zero //, /, **,
     float, complex, random, ImportFrom, alias.asname, lambda, unsafe builtins,
     or CLI args; exactly 1 open(__file__) call; signal.alarm(30) present).
  2. Exact enumeration of T_n, S_n, N_n (n=1..6) vs Catalan numbers & GF recurrences (n=1..20).
  3. Exact enumeration of minimal erasing contexts P_c, P_{S,c} (c=1..8) vs exact
     series expansion of P(z) = z^4 / (z^4 + sqrt(1 - 4z)) up to z^20, exact
     rational identities at z = r*(1-r), and P(z) > 99/100 at r = 49999/100000.
  4. Exhaustive star-shielding preservation, star-free NF, exact step count k(C),
     and exact NF equality across ALL 98 contexts in P_8 x 28 terms u (2,744 pairs).
  5. Exact pairwise disjointness of E_n(C) for (B=5, n=11) and (B=6, n=13), plus
     exact enumeration of G_0 (L_inf) and G_1 on T_1..T_6 vs closed-form recurrences.
  6. Four non-tautological negative controls (r=0 unshielded hole, non-minimal
     nesting collision, n <= 2B collision, and RVarLift hole).
"""

import ast
import signal
import sys


ALLOWED_IMPORTS = frozenset({"ast", "signal", "sys"})
BANNED_NAMES = frozenset({
    "random",
    "float",
    "complex",
    "pow",
    "eval",
    "exec",
    "input",
    "bytes",
    "bytearray",
    "chr",
    "ord",
    "compile",
    "__import__",
    "round",
    "getattr",
    "setattr",
    "delattr",
    "globals",
    "locals",
    "vars",
})


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    imports = set()
    open_calls = 0
    has_alarm_30 = False
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom disallowed")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.asname is not None:
                    raise AssertionError("import alias disallowed")
                if alias.name not in ALLOWED_IMPORTS:
                    raise AssertionError("disallowed import: " + alias.name)
                imports.add(alias.name)
        if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Div, ast.FloorDiv, ast.Pow)):
            raise AssertionError("disallowed binary operator")
        if isinstance(node, ast.AugAssign) and isinstance(node.op, (ast.Div, ast.FloorDiv, ast.Pow)):
            raise AssertionError("disallowed augmented operator")
        if isinstance(node, ast.Lambda):
            raise AssertionError("lambda disallowed")
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            raise AssertionError("float/complex literal disallowed")
        if isinstance(node, ast.Name) and node.id in BANNED_NAMES:
            raise AssertionError("banned name: " + node.id)
        if isinstance(node, ast.Attribute) and node.attr in ("argv", "environ"):
            raise AssertionError("disallowed attribute: " + node.attr)
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "open":
                open_calls = open_calls + 1
                if not node.args or not (isinstance(node.args[0], ast.Name) and node.args[0].id == "__file__"):
                    raise AssertionError("open() must read __file__")
            if (
                isinstance(node.func, ast.Attribute)
                and isinstance(node.func.value, ast.Name)
                and node.func.value.id == "signal"
                and node.func.attr == "alarm"
                and len(node.args) == 1
                and isinstance(node.args[0], ast.Constant)
                and node.args[0].value == 30
            ):
                has_alarm_30 = True
    if open_calls != 1:
        raise AssertionError("expected exactly 1 open(__file__) call")
    if not has_alarm_30:
        raise AssertionError("expected signal.alarm(30)")
    return sorted(imports), sum(1 for _ in ast.walk(tree))


def idiv(a, b):
    q, r = divmod(a, b)
    assert r == 0, (a, b, r)
    return q


def igcd(a, b):
    a = -a if a < 0 else a
    b = -b if b < 0 else b
    while b:
        a, b = b, a % b
    return a


def catalan(n):
    num = 1
    den = 1
    for k in range(1, n + 1):
        num = num * (n + k)
        den = den * k
    return idiv(num, den * (n + 1))


# Exact rational arithmetic as normalized integer pairs (num, den) with den > 0
def q_norm(num, den):
    if den < 0:
        num = -num
        den = -den
    g = igcd(num, den)
    return (idiv(num, g), idiv(den, g))


def q_add(a, b):
    return q_norm(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def q_sub(a, b):
    return q_norm(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def q_mul(a, b):
    return q_norm(a[0] * b[0], a[1] * b[1])


def q_div(a, b):
    return q_norm(a[0] * b[1], a[1] * b[0])


def q_pow_int(a, e):
    out = (1, 1)
    for _ in range(e):
        out = q_mul(out, a)
    return out


# Exact enumeration of lambda-upsilon terms T_n, substitutions S_n, numerals N_n
# Terms: ('N', k) | ('L', a) | ('A', a, b) | ('C', a, s) | ('*', )
# Subst: ('/', a) | ('U', s) | ('^', )
def enum_grammar(max_n):
    t_sets = [[] for _ in range(max_n + 1)]
    s_sets = [[] for _ in range(max_n + 1)]
    n_sets = [[] for _ in range(max_n + 1)]
    for n in range(1, max_n + 1):
        n_sets[n].append(("N", n - 1))
        # S -> uparrow (1) | T/ (1 + |T|) | Uparrow(S) (1 + |S|)
        if n == 1:
            s_sets[n].append(("^",))
        else:
            for a in t_sets[n - 1]:
                s_sets[n].append(("/", a))
            for s in s_sets[n - 1]:
                s_sets[n].append(("U", s))
        # T -> N | lambda T | T T | T[S]
        for x in n_sets[n]:
            t_sets[n].append(x)
        if n >= 2:
            for a in t_sets[n - 1]:
                t_sets[n].append(("L", a))
            for i in range(1, n - 1):
                j = n - 1 - i
                for a in t_sets[i]:
                    for b in t_sets[j]:
                        t_sets[n].append(("A", a, b))
                    for s in s_sets[j]:
                        t_sets[n].append(("C", a, s))
    return t_sets, s_sets, n_sets


def enum_minimal_contexts(max_c, t_sets, s_sets):
    # p_sets[c]: minimal erasing contexts C[*] of sort T with |C| = c (so |C[*]| = c + 1)
    # ps_sets[c]: minimal erasing contexts C_S[*] of sort S with |C_S| = c
    p_sets = [[] for _ in range(max_c + 1)]
    ps_sets = [[] for _ in range(max_c + 1)]
    for c in range(1, max_c + 1):
        # P_S: C_1/ | Uparrow(C'_S)
        for ctx in p_sets[c - 1]:
            ps_sets[c].append(("/", ctx))
        for cs in ps_sets[c - 1]:
            ps_sets[c].append(("U", cs))
        # P:
        # 1. lambda C_1
        for ctx in p_sets[c - 1]:
            p_sets[c].append(("L", ctx))
        # 2, 3. C_1 b, a C_1
        for i in range(1, c - 1):
            j = c - 1 - i
            for ctx in p_sets[i]:
                for b in t_sets[j]:
                    p_sets[c].append(("A", ctx, b))
            for a in t_sets[i]:
                for ctx in p_sets[j]:
                    p_sets[c].append(("A", a, ctx))
        # 4. C_1[s]
        for i in range(1, c - 1):
            j = c - 1 - i
            for ctx in p_sets[i]:
                for s in s_sets[j]:
                    p_sets[c].append(("C", ctx, s))
        # 5. (S^r 0)[*/], r >= 1: |S^r 0| = r + 1 = c - 2
        if c >= 4:
            r = c - 3
            p_sets[c].append(("C", ("N", r), ("/", ("*",))))
        # 6. a[C_1/] with a not in N_+
        if c >= 3:
            for i in range(1, c - 2):
                j = c - 2 - i
                for a in t_sets[i]:
                    if not (a[0] == "N" and a[1] >= 1):
                        for ctx in p_sets[j]:
                            p_sets[c].append(("C", a, ("/", ctx)))
        # 7. a[Uparrow(C'_S)] with any a in T
        if c >= 3:
            for i in range(1, c - 2):
                j = c - 2 - i
                for a in t_sets[i]:
                    for cs in ps_sets[j]:
                        p_sets[c].append(("C", a, ("U", cs)))
    return p_sets, ps_sets


def has_star(t):
    if t[0] == "*":
        return True
    if t[0] == "N" or t[0] == "^":
        return False
    if t[0] == "L" or t[0] == "/" or t[0] == "U":
        return has_star(t[1])
    return has_star(t[1]) or has_star(t[2])


def is_star_shielded(t):
    if t[0] == "*":
        return False
    if t[0] == "N" or t[0] == "^":
        return True
    if t[0] == "L" or t[0] == "/" or t[0] == "U":
        return is_star_shielded(t[1])
    if t[0] == "C":
        a, s = t[1], t[2]
        if a[0] == "N" and a[1] >= 1 and s[0] == "/" and s[1][0] == "*":
            return True
        return is_star_shielded(a) and is_star_shielded(s)
    return is_star_shielded(t[1]) and is_star_shielded(t[2])


def subst_star(t, u):
    if t[0] == "*":
        return u
    if t[0] == "N" or t[0] == "^":
        return t
    if t[0] == "L" or t[0] == "/" or t[0] == "U":
        return (t[0], subst_star(t[1], u))
    return (t[0], subst_star(t[1], u), subst_star(t[2], u))


def has_redex(t):
    if t[0] == "C":
        return True
    if t[0] == "N":
        return False
    if t[0] == "L":
        return has_redex(t[1])
    if t[0] == "A":
        return has_redex(t[1]) or has_redex(t[2])
    return False


def lo_step_once(t):
    """Perform exactly one leftmost-outermost upsilon-reduction step on term t."""
    if t[0] == "C":
        a, s = t[1], t[2]
        if a[0] == "C":
            na, changed = lo_step_once(a)
            assert changed
            return ("C", na, s), True
        if a[0] == "A":
            return ("A", ("C", a[1], s), ("C", a[2], s)), True
        if a[0] == "L":
            return ("L", ("C", a[1], ("U", s))), True
        if a[0] == "N":
            k = a[1]
            if s[0] == "/":
                return (s[1] if k == 0 else ("N", k - 1)), True
            if s[0] == "U":
                return (("N", 0) if k == 0 else ("C", ("C", ("N", k - 1), s[1]), ("^",))), True
            return ("N", k + 1), True
        raise AssertionError("star reached head of closure")
    if t[0] == "L":
        na, changed = lo_step_once(t[1])
        return ("L", na), changed
    if t[0] == "A":
        if has_redex(t[1]):
            nl, changed = lo_step_once(t[1])
            assert changed
            return ("A", nl, t[2]), True
        if has_redex(t[2]):
            nr, changed = lo_step_once(t[2])
            assert changed
            return ("A", t[1], nr), True
        return t, False
    return t, False


def lo_normalize(t, cap=20000):
    cur = t
    steps = 0
    while has_redex(cur):
        if steps >= cap:
            raise AssertionError("step cap exceeded")
        cur, changed = lo_step_once(cur)
        assert changed
        steps = steps + 1
    return cur, steps


def lo_normalize_shielded(t_star, cap=20000):
    cur = t_star
    steps = 0
    assert is_star_shielded(cur)
    while has_redex(cur):
        if steps >= cap:
            raise AssertionError("step cap exceeded")
        cur, changed = lo_step_once(cur)
        assert changed
        assert is_star_shielded(cur)
        steps = steps + 1
    assert not has_star(cur)
    return cur, steps


def suite1_counts_and_gf():
    t_sets, s_sets, n_sets = enum_grammar(6)
    t_exp = [1, 2, 5, 14, 42, 132]
    s_exp = [1, 2, 4, 9, 23, 65]
    assert [len(t_sets[i]) for i in range(1, 7)] == t_exp
    assert [len(s_sets[i]) for i in range(1, 7)] == s_exp
    assert [len(n_sets[i]) for i in range(1, 7)] == [1, 1, 1, 1, 1, 1]
    assert [catalan(i) for i in range(1, 7)] == t_exp

    # Check exact GF recurrences up to z^20
    m = 20
    T = [0] * (m + 1)
    S = [0] * (m + 1)
    N = [0] * (m + 1)
    Np = [0] * (m + 1)
    L = [0] * (m + 1)
    P = [0] * (m + 1)
    PS = [0] * (m + 1)
    for n in range(1, m + 1):
        N[n] = 1
        Np[n] = 1 if n >= 2 else 0
        S[n] = T[n - 1] + S[n - 1] + (1 if n == 1 else 0)
        T[n] = (
            N[n]
            + T[n - 1]
            + sum(T[i] * T[n - 1 - i] for i in range(n))
            + sum(T[i] * S[n - 1 - i] for i in range(n))
        )
        L[n] = N[n] + L[n - 1] + sum(L[i] * L[n - 1 - i] for i in range(n))
        assert T[n] == catalan(n)

    for n in range(1, m + 1):
        PS[n] = P[n - 1] + PS[n - 1]
        t1 = P[n - 1]
        t2 = 2 * sum(T[i] * P[n - 1 - i] for i in range(n))
        t3 = sum(S[i] * P[n - 1 - i] for i in range(n))
        t4 = Np[n - 2] if n >= 2 else 0
        t5 = sum((T[i] - Np[i]) * P[n - 2 - i] for i in range(n - 1)) if n >= 2 else 0
        t6 = sum(T[i] * PS[n - 2 - i] for i in range(n - 1)) if n >= 2 else 0
        P[n] = t1 + t2 + t3 + t4 + t5 + t6

    # Closed form P(z) = z^4 / (z^4 + sqrt(1 - 4z)) via integer series inversion
    sq = [0] * (m + 1)
    sq[0] = 1
    for n in range(1, m + 1):
        sq[n] = -2 * catalan(n - 1)
    den = [sq[n] + (1 if n == 4 else 0) for n in range(m + 1)]
    P_closed = [0] * (m + 1)
    for n in range(m + 1):
        rhs = 1 if n == 4 else 0
        P_closed[n] = rhs - sum(den[k] * P_closed[n - k] for k in range(1, n + 1))
    assert P == P_closed
    assert P[1:9] == [0, 0, 0, 1, 2, 6, 20, 69]

    # Match exact context enumeration up to c = 8
    t_sets8, s_sets8, _ = enum_grammar(8)
    p_sets8, ps_sets8 = enum_minimal_contexts(8, t_sets8, s_sets8)
    assert [len(p_sets8[c]) for c in range(1, 9)] == P[1:9]
    assert [len(ps_sets8[c]) for c in range(1, 9)] == PS[1:9]

    # Exact rational identity checks at z = r*(1-r), sqrt(1-4z) = 1 - 2r
    r_vals = [(1, 10), (1, 5), (1, 3), (2, 5), (4, 9), (49, 100)]
    for r in r_vals:
        z = q_mul(r, q_sub((1, 1), r))
        sqz = q_sub((1, 1), q_mul((2, 1), r))
        assert q_mul(sqz, sqz) == q_sub((1, 1), q_mul((4, 1), z))
        tz = q_sub(q_div(q_sub((1, 1), sqz), q_mul((2, 1), z)), (1, 1))
        sz = q_div(q_mul(z, q_add((1, 1), tz)), q_sub((1, 1), z))
        nz = q_div(z, q_sub((1, 1), z))
        npz = q_sub(nz, z)
        assert tz == q_add(q_add(nz, q_mul(z, tz)), q_add(q_mul(z, q_mul(tz, tz)), q_mul(z, q_mul(tz, sz))))
        assert sz == q_add(q_mul(z, tz), q_add(q_mul(z, sz), z))
        z4 = q_pow_int(z, 4)
        z2 = q_pow_int(z, 2)
        pz = q_div(z4, q_add(z4, sqz))
        psz = q_div(q_mul(z, pz), q_sub((1, 1), z))
        assert psz == q_add(q_mul(z, pz), q_mul(z, psz))
        rhs = q_add(
            q_add(q_mul(z, pz), q_mul((2, 1), q_mul(z, q_mul(tz, pz)))),
            q_add(
                q_mul(z, q_mul(sz, pz)),
                q_add(
                    q_mul(z2, npz),
                    q_add(
                        q_mul(z2, q_mul(q_sub(tz, npz), pz)),
                        q_mul(z2, q_mul(tz, psz)),
                    ),
                ),
            ),
        )
        assert pz == rhs

    # Check P(z) > 99/100 at r = 49999/100000 (so sqrt(1 - 4z) = 1 - 2r = 1/50000)
    r_hi = (49999, 100000)
    z_hi = q_mul(r_hi, q_sub((1, 1), r_hi))
    sq_hi = q_sub((1, 1), q_mul((2, 1), r_hi))
    z4_hi = q_pow_int(z_hi, 4)
    p_hi = q_div(z4_hi, q_add(z4_hi, sq_hi))
    assert p_hi[0] * 100 > p_hi[1] * 99

    # Check G_0 (L_inf) and G_1 exact enumeration on T_1..T_6
    g0_cnt = [0] * 7
    g1_cnt = [0] * 7
    for n in range(1, 7):
        for term in t_sets[n]:
            _, st = lo_normalize(term)
            if st == 0:
                g0_cnt[n] = g0_cnt[n] + 1
            elif st == 1:
                g1_cnt[n] = g1_cnt[n] + 1
    assert g0_cnt[1:7] == L[1:7]
    # Exact G_1 recurrence from Example 5.10:
    # G_1 -> lam G_1 | G_0 G_1 | G_1 G_0 | 0[(G0G0)/] | 0[lam G0/] | 0[N/] | (SN)[T/] | 0[Up(S)] | N[up]
    G1 = [0] * 7
    for n in range(1, 7):
        reg = 0
        if n >= 4:
            reg = reg + sum(L[i] * L[n - 4 - i] for i in range(n - 3))
            reg = reg + L[n - 4]
        if n >= 3:
            reg = reg + N[n - 3]
            reg = reg + sum(N[i] * T[n - 3 - i] for i in range(n - 2))
            reg = reg + S[n - 3]
        if n >= 2:
            reg = reg + N[n - 2]
        self_r = G1[n - 1] + 2 * sum(L[i] * G1[n - 1 - i] for i in range(n))
        G1[n] = reg + self_r
    assert g1_cnt[1:7] == G1[1:7]
    assert G1[1:7] == [0, 0, 1, 4, 12, 36]
    # Also check 1 - 3z - z^2 - z^3 > 0 at z = 1/4 (11/64 > 0, so dominant singularity of L_inf > 1/4)
    val_num = 64 - 3 * 16 - 4 - 1
    assert val_num == 11
    print("SUITE1_COUNTS_GF=PASS T6=132 P8=69 gf_M=20 rat_ids=6 G1_6=36")
    return t_sets8, s_sets8, p_sets8


def suite2_exhaustive_shielding(t_sets8, p_sets8):
    # All 98 contexts in P_8 = union_{c=4..8} P[c]
    ctxs = []
    for c in range(4, 9):
        ctxs.extend(p_sets8[c])
    assert len(ctxs) == 98

    # All 22 terms of size 1..4 plus 6 larger nested/duplicating impure terms (28 total)
    u_terms = []
    for n in range(1, 5):
        u_terms.extend(t_sets8[n])
    u_terms.extend([
        ("C", ("A", ("N", 0), ("N", 0)), ("/", ("A", ("N", 0), ("N", 0)))),
        ("C", ("C", ("L", ("N", 0)), ("^",)), ("^",)),
        ("C", ("N", 0), ("/", ("C", ("N", 0), ("/", ("L", ("N", 0)))))),
        ("A", ("C", ("N", 0), ("^",)), ("C", ("N", 1), ("U", ("^",)))),
        ("C", ("A", ("L", ("N", 0)), ("N", 3)), ("U", ("/", ("N", 2)))),
        ("L", ("C", ("A", ("N", 0), ("N", 1)), ("/", ("A", ("N", 0), ("N", 0))))),
    ])
    assert len(u_terms) == 28

    pairs = 0
    for c in ctxs:
        nf_star, k_star = lo_normalize_shielded(c)
        nf0, k0 = lo_normalize(subst_star(c, ("N", 0)))
        assert nf_star == nf0 and k_star == k0
        for u in u_terms:
            nfu, ku = lo_normalize(subst_star(c, u))
            assert nfu == nf0 and ku == k0
            pairs = pairs + 1
    assert pairs == 98 * 28
    print("SUITE2_SHIELDING=PASS contexts=98 terms=28 pairs=%d" % pairs)


def suite3_disjointness_and_neg_controls(t_sets8, p_sets8):
    # Exact pairwise disjointness of E_n(C) for (B=5, n=11) and (B=6, n=13)
    t_sets9, _, _ = enum_grammar(9)
    for big_b, big_n in ((5, 11), (6, 13)):
        seen = set()
        total = 0
        for c_sz in range(4, big_b + 1):
            u_sz = big_n - c_sz
            assert u_sz >= 1
            for ctx in p_sets8[c_sz]:
                for u in t_sets9[u_sz]:
                    term = subst_star(ctx, u)
                    assert term not in seen
                    seen.add(term)
                    total = total + 1
        assert len(seen) == total
        # Cross-check exact count formula
        exp_total = sum(len(p_sets8[c_sz]) * catalan(big_n - c_sz) for c_sz in range(4, big_b + 1))
        assert total == exp_total

    # Negative control 1: unshielded hole 0[*/] (r = 0, FVar not RVar) breaks step & NF invariance
    c_bad1 = ("C", ("N", 0), ("/", ("*",)))
    assert not is_star_shielded(c_bad1)
    nf1a, k1a = lo_normalize(subst_star(c_bad1, ("N", 0)))
    nf1b, k1b = lo_normalize(subst_star(c_bad1, ("C", ("N", 0), ("^",))))
    assert (nf1a, k1a) != (nf1b, k1b) and k1a == 1 and k1b == 2

    # Negative control 2: non-minimal context (S0)[((S0)[*/])/] collides with (S0)[*/] even for n > 2B
    c_min = ("C", ("N", 1), ("/", ("*",)))
    c_nonmin = ("C", ("N", 1), ("/", ("C", ("N", 1), ("/", ("*",)))))
    u_big = ("N", 8)
    u_wrap = ("C", ("N", 1), ("/", u_big))
    assert subst_star(c_min, u_wrap) == subst_star(c_nonmin, u_big)

    # Negative control 3: two distinct minimal contexts of size 10 collide at n = 11 <= 2*10
    # C1 = ((S0)[*/])((S0)[0/]), C2 = ((S0)[0/])((S0)[*/])
    c_left = ("A", ("C", ("N", 1), ("/", ("*",))), ("C", ("N", 1), ("/", ("N", 0))))
    c_right = ("A", ("C", ("N", 1), ("/", ("N", 0))), ("C", ("N", 1), ("/", ("*",))))
    assert c_left != c_right
    assert is_star_shielded(c_left) and is_star_shielded(c_right)
    assert subst_star(c_left, ("N", 0)) == subst_star(c_right, ("N", 0))

    # Negative control 4: RVarLift hole (S0)[Uparrow(*/)] reduces to 0[*/][up], breaking invariance
    c_bad4 = ("C", ("N", 1), ("U", ("/", ("*",))))
    assert not is_star_shielded(c_bad4)
    nf4a, k4a = lo_normalize(subst_star(c_bad4, ("N", 0)))
    nf4b, k4b = lo_normalize(subst_star(c_bad4, ("C", ("N", 0), ("^",))))
    assert (nf4a, k4a) != (nf4b, k4b) and k4a == 3 and k4b == 4
    print("SUITE3_DISJOINT_NEG=PASS b5_n11=693 b6_n13=10296 neg_controls=4")


def main():
    signal.alarm(30)
    imports, ast_nodes = ast_self_audit()
    t_sets8, _, p_sets8 = suite1_counts_and_gf()
    suite2_exhaustive_shielding(t_sets8, p_sets8)
    suite3_disjointness_and_neg_controls(t_sets8, p_sets8)
    print("AST_SELF_AUDIT=PASS imports=%s ast_nodes=%d fdivs=0" % (",".join(imports), ast_nodes))
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
