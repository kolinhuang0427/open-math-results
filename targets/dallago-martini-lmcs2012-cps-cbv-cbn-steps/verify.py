r"""Independent pure-integer, zero-float, AST-self-audited verifier for
dallago-martini-lmcs2012-cps-cbv-cbn-steps (Dal Lago & Martini, LMCS 8(3:12), 2012).

Imports strictly: ast, signal, sys.
Arithmetic strictly: integer +, -, * (zero floats, complex, /, //, %, **, bitwise, AugAssign, USub).
Uses a deterministic pure-integer LCG (no random module).

Suites:
  0. AST_SELF_AUDIT  - verifies imports, forbidden ops/calls, and single self-open.
  1. SUITE1_SUBST    - verifies de Bruijn Plotkin CPS substitution lemma
                       [[M{V/x}]] == [[M]]{Psi(V)/x} for both LTR and RTL CPS.
  2. SUITE2_CLOSED   - verifies |[[M]]| <= 7|M|-3, exact step identity
                       Time_h([[M]] I) == 6 * Time_v(M) + 2, normal form Psi(V),
                       both LTR & RTL CPS on >= 100 closed terms (incl. size-exploding),
                       plus divergence equivalence on 4 diverging terms.
  3. SUITE3_OPEN     - verifies bs_lam non-increase (incl. (((\x.xxxx) I) I) negative control
                       where bs_with_root jumps 7->9 while bs_lam drops 7->1), sharper
                       bound 4*bs_lam*sv + 4*ws + 1 and 4*|M|*(sv+1) + 1 across >= 120 open
                       terms (incl. stuck-M2 and stuck-M1 cases), and exact excess k*m + 2
                       on church(k) S_m I x (diagonal k=m in 1..5 and off-diagonal pairs).
"""

import ast
import signal
import sys

signal.alarm(30)


# ==============================================================================
# Suite 0: Strict AST self-audit
# ==============================================================================

def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    imports = []
    open_calls = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden")
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError("float/complex constant forbidden")
        elif isinstance(node, ast.BinOp):
            if not isinstance(node.op, (ast.Add, ast.Sub, ast.Mult)):
                raise AssertionError("forbidden BinOp: " + type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            if not isinstance(node.op, ast.Not):
                raise AssertionError("forbidden UnaryOp: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            raise AssertionError("AugAssign forbidden")
        elif isinstance(node, ast.Attribute):
            if node.attr == "argv":
                raise AssertionError("sys.argv forbidden")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                if node.func.id in ("eval", "exec", "__import__", "compile", "float", "complex", "pow", "input"):
                    raise AssertionError("forbidden call: " + node.func.id)
                if node.func.id == "open":
                    open_calls = open_calls + 1
    imports = sorted(set(imports))
    assert imports == ["ast", "signal", "sys"], imports
    assert open_calls == 1, open_calls
    nodes = sum(1 for _ in ast.walk(tree))
    print("AST_SELF_AUDIT=PASS imports=" + str(imports) + " nodes=" + str(nodes))


# ==============================================================================
# Pure-integer LCG (strictly +, -, * via binary long subtraction)
# ==============================================================================

def pure_mod(a, b):
    assert a >= 0 and b > 0
    if a < b:
        return a
    pows = [b]
    cur = b
    while cur + cur <= a:
        cur = cur + cur
        pows.append(cur)
    rem = a
    idx = len(pows) - 1
    while idx >= 0:
        if rem >= pows[idx]:
            rem = rem - pows[idx]
        idx = idx - 1
    return rem


MOD_LCG = 1048576  # 2^20


class LCG:
    def __init__(self, seed):
        self.state = pure_mod(seed, MOD_LCG)

    def next_int(self, bound):
        self.state = pure_mod(self.state * 1103 + 12345, MOD_LCG)
        return pure_mod(self.state, bound)


# ==============================================================================
# De Bruijn lambda calculus, weak CbV (LTR & RTL), weak-head CbN, Plotkin CPS
# ==============================================================================

def V(i):
    return ("V", i)


def L(b):
    return ("L", b)


def A(f, a):
    return ("A", f, a)


def is_val(t):
    return t[0] == "V" or t[0] == "L"


def term_size(t):
    if t[0] == "V":
        return 1
    if t[0] == "L":
        return term_size(t[1]) + 1
    return term_size(t[1]) + term_size(t[2]) + 1


def ws(t):
    if t[0] == "V" or t[0] == "L":
        return 1
    return 1 + ws(t[1]) + ws(t[2])


def bs_lam(t):
    # max({1} U {ws(s) : \x.s is a subterm of t})
    if t[0] == "V":
        return 1
    if t[0] == "L":
        a = ws(t[1])
        b = bs_lam(t[1])
        return a if a >= b else b
    a = bs_lam(t[1])
    b = bs_lam(t[2])
    return a if a >= b else b


def bs_with_root(t):
    # Old (faulty) variant including s = t, kept solely for the N1 negative control
    r = ws(t)
    b = bs_lam(t)
    return r if r >= b else b


def shift(t, d, cutoff):
    tag = t[0]
    if tag == "V":
        i = t[1]
        return V(i + d) if i >= cutoff else t
    if tag == "L":
        return L(shift(t[1], d, cutoff + 1))
    return A(shift(t[1], d, cutoff), shift(t[2], d, cutoff))


def subst(t, idx, val):
    tag = t[0]
    if tag == "V":
        i = t[1]
        if i == idx:
            return shift(val, idx, 0)
        if i > idx:
            return V(i - 1)
        return t
    if tag == "L":
        return L(subst(t[1], idx + 1, val))
    return A(subst(t[1], idx, val), subst(t[2], idx, val))


def is_closed_under(t, depth):
    tag = t[0]
    if tag == "V":
        return t[1] < depth
    if tag == "L":
        return is_closed_under(t[1], depth + 1)
    return is_closed_under(t[1], depth) and is_closed_under(t[2], depth)


def step_v_ltr(t):
    if t[0] != "A":
        return None
    f, a = t[1], t[2]
    # Try left subterm first
    f1 = step_v_ltr(f)
    if f1 is not None:
        return A(f1, a)
    # Left cannot step: contract redex if f is L and a is value, else step right
    if f[0] == "L" and is_val(a):
        return subst(f[1], 0, a)
    a1 = step_v_ltr(a)
    if a1 is not None:
        return A(f, a1)
    return None


def step_v_rtl(t):
    if t[0] != "A":
        return None
    f, a = t[1], t[2]
    a1 = step_v_rtl(a)
    if a1 is not None:
        return A(f, a1)
    if f[0] == "L" and is_val(a):
        return subst(f[1], 0, a)
    f1 = step_v_rtl(f)
    if f1 is not None:
        return A(f1, a)
    return None


def step_h(t):
    if t[0] != "A":
        return None
    f, a = t[1], t[2]
    if f[0] == "L":
        return subst(f[1], 0, a)
    f1 = step_h(f)
    if f1 is not None:
        return A(f1, a)
    return None


def eval_steps(t, step_fn, max_steps, check_bs_noninc=False):
    cur = t
    steps = 0
    while steps < max_steps:
        nxt = step_fn(cur)
        if nxt is None:
            return True, cur, steps
        if check_bs_noninc:
            assert bs_lam(nxt) <= bs_lam(cur), (cur, nxt, bs_lam(cur), bs_lam(nxt))
        cur = nxt
        steps = steps + 1
    return False, cur, steps


def psi_v(val, rtl=False):
    if val[0] == "V":
        return val
    return L(cps_v(val[1], rtl))


def cps_v(t, rtl=False):
    tag = t[0]
    if tag == "V" or tag == "L":
        return L(A(V(0), shift(psi_v(t, rtl), 1, 0)))
    m, n = t[1], t[2]
    cm = cps_v(m, rtl)
    cn = cps_v(n, rtl)
    if not rtl:
        # \k. [[m]] (\m. [[n]] (\n. m n k))
        inner_body = A(A(V(1), V(0)), V(2))
        return L(A(shift(cm, 1, 0), L(A(shift(cn, 2, 0), L(inner_body)))))
    # RTL: \k. [[n]] (\n. [[m]] (\m. m n k))
    inner_body = A(A(V(0), V(1)), V(2))
    return L(A(shift(cn, 1, 0), L(A(shift(cm, 2, 0), L(inner_body)))))


# Standard combinators & builders
ID = L(V(0))
K_COMB = L(L(V(1)))
DELTA = L(A(V(0), V(0)))
OMEGA = A(DELTA, DELTA)


def church(k):
    body = V(0)
    i = 0
    while i < k:
        body = A(V(1), body)
        i = i + 1
    return L(L(body))


def make_Sm(m):
    # \g. \z. (((g z) I) ... I) with m outer I's
    body = A(V(1), V(0))
    i = 0
    while i < m:
        body = A(body, ID)
        i = i + 1
    return L(L(body))


def gen_rand_term(rng, max_depth, num_vars):
    if max_depth <= 0:
        if num_vars == 0:
            return ID
        return V(rng.next_int(num_vars))
    if num_vars == 0:
        # Closed term: must be L or A of closed terms
        choice = rng.next_int(5)
        if choice <= 2:
            return L(gen_rand_term(rng, max_depth - 1, 1))
        return A(gen_rand_term(rng, max_depth - 1, 0), gen_rand_term(rng, max_depth - 1, 0))
    choice = rng.next_int(10)
    if choice <= 2:
        return V(rng.next_int(num_vars))
    if choice <= 5:
        return L(gen_rand_term(rng, max_depth - 1, num_vars + 1))
    return A(gen_rand_term(rng, max_depth - 1, num_vars), gen_rand_term(rng, max_depth - 1, num_vars))


def gen_rand_val(rng, max_depth, num_vars):
    if num_vars > 0 and rng.next_int(2) == 0:
        return V(rng.next_int(num_vars))
    return L(gen_rand_term(rng, max_depth, num_vars + 1))


# ==============================================================================
# Suite 1: Substitution lemma [[M{V/x}]] == [[M]]{Psi(V)/x} (LTR & RTL)
# ==============================================================================

def suite1_subst():
    rng = LCG(20270101)
    checked = 0
    i = 0
    while i < 80:
        M = gen_rand_term(rng, 4, 3)
        Val = gen_rand_val(rng, 3, 2)
        lhs_l = cps_v(subst(M, 0, Val), False)
        rhs_l = subst(cps_v(M, False), 0, psi_v(Val, False))
        assert lhs_l == rhs_l
        lhs_r = cps_v(subst(M, 0, Val), True)
        rhs_r = subst(cps_v(M, True), 0, psi_v(Val, True))
        assert lhs_r == rhs_r
        checked = checked + 1
        i = i + 1
    print("SUITE1_SUBST=PASS checked=" + str(checked) + " ltr_rtl=OK")


# ==============================================================================
# Suite 2: Closed terms (size <= 7|M|-3, exact 6n+2 LTR & RTL, divergence)
# ==============================================================================

def suite2_closed():
    c2 = church(2)
    c3 = church(3)
    # Size-exploding family: e_0 = I, e_{k+1} = (\x. x x) e_k? Use (\x. \y. x y y) nesting:
    # Better: classic weak-CbV size explosion using D = \x. x x on pairs or church numerals
    exp_terms = [A(DELTA, ID)]
    cur_e = A(c2, ID)
    k = 0
    while k < 4:
        exp_terms.append(cur_e)
        cur_e = A(A(c2, c2), cur_e)
        k = k + 1

    structured = [
        ID,
        A(ID, ID),
        A(A(K_COMB, ID), A(DELTA, ID)),
        A(A(c3, c2), ID),
        A(A(A(c3, c3), ID), ID),
        A(A(K_COMB, ID), A(A(DELTA, ID), A(DELTA, ID))),
    ] + exp_terms

    # Collect >= 120 terminating closed terms via deterministic LCG
    rng = LCG(314159)
    closed_pool = list(structured)
    attempts = 0
    while len(closed_pool) < 130 and attempts < 600:
        attempts = attempts + 1
        t = gen_rand_term(rng, 5, 0)
        assert is_closed_under(t, 0)
        ok, _, steps = eval_steps(t, step_v_ltr, 60)
        if ok and steps <= 50:
            closed_pool.append(t)
    assert len(closed_pool) >= 120

    max_sv = 0
    max_sz = 0
    max_margin = 9999
    for M in closed_pool:
        assert is_closed_under(M, 0)
        sz = term_size(M)
        # Check both LTR and RTL CPS
        for rtl in (False, True):
            cm = cps_v(M, rtl)
            csz = term_size(cm)
            assert csz <= 7 * sz - 3, (sz, csz)
            assert term_size(A(cm, ID)) <= 7 * sz
            margin = (7 * sz - 3) - csz
            if margin < max_margin:
                max_margin = margin
            v_step = step_v_rtl if rtl else step_v_ltr
            ok_v, nf_v, sv = eval_steps(M, v_step, 60)
            assert ok_v
            if sv > max_sv:
                max_sv = sv
            if sz > max_sz:
                max_sz = sz
            ok_h, nf_h, sh = eval_steps(A(cm, ID), step_h, 6 * sv + 10)
            assert ok_h
            assert sh == 6 * sv + 2, (rtl, sv, sh)
            assert nf_h == psi_v(nf_v, rtl)

    # Also verify LTR step count == RTL step count on every term (diamond property sanity)
    for M in structured:
        ok1, nf1, s1 = eval_steps(M, step_v_ltr, 80)
        ok2, nf2, s2 = eval_steps(M, step_v_rtl, 80)
        assert ok1 and ok2 and nf1 == nf2 and s1 == s2

    # Divergence equivalence on 4 closed diverging terms (LTR & RTL)
    div_terms = [
        OMEGA,
        A(ID, OMEGA),
        A(A(K_COMB, ID), OMEGA),
        A(OMEGA, ID),
    ]
    for D_t in div_terms:
        assert is_closed_under(D_t, 0)
        ok_v, _, _ = eval_steps(D_t, step_v_ltr, 40)
        assert not ok_v
        ok_vr, _, _ = eval_steps(D_t, step_v_rtl, 40)
        assert not ok_vr
        ok_h, _, _ = eval_steps(A(cps_v(D_t, False), ID), step_h, 250)
        assert not ok_h
        ok_hr, _, _ = eval_steps(A(cps_v(D_t, True), ID), step_h, 250)
        assert not ok_hr

    print(
        "SUITE2_CLOSED=PASS count="
        + str(len(closed_pool))
        + " max_sv="
        + str(max_sv)
        + " min_7M3_slack="
        + str(max_margin)
        + " div=4/4 ltr_rtl=OK"
    )


# ==============================================================================
# Suite 3: Open terms (N1 bs_lam fix, N2 exact bound, N3 tightness k*m+2)
# ==============================================================================

def suite3_open():
    # 1. N1 negative control: M = ((\x. x x x x) I) I
    quad = L(A(A(A(V(0), V(0)), V(0)), V(0)))
    m_n1 = A(A(quad, ID), ID)
    m_n1_next = step_v_ltr(m_n1)
    assert m_n1_next is not None
    assert bs_with_root(m_n1) == 7 and bs_with_root(m_n1_next) == 9
    assert bs_lam(m_n1) == 7 and bs_lam(m_n1_next) == 1
    assert bs_lam(m_n1_next) <= bs_lam(m_n1)

    # 2. Explicit stuck-M1 and stuck-M2 open cases + >= 120 LCG open terms
    stuck_cases = [
        A(V(0), A(ID, ID)),                     # M1 stuck var, M2 reduces
        A(ID, A(V(0), A(ID, ID))),              # M1 = I, M2 reduces to stuck
        A(A(V(0), V(1)), A(ID, ID)),            # M1 stuck app, M2 reduces
        A(L(V(0)), A(V(0), ID)),                # M1 lambda, M2 stuck app
        A(A(L(A(V(0), V(0))), V(0)), ID),       # beta subst of free var
    ]
    rng = LCG(987654)
    open_pool = list(stuck_cases)
    attempts = 0
    while len(open_pool) < 130 and attempts < 600:
        attempts = attempts + 1
        t = gen_rand_term(rng, 5, 3)
        ok, _, steps = eval_steps(t, step_v_ltr, 50, check_bs_noninc=True)
        if ok and steps <= 40:
            open_pool.append(t)
    assert len(open_pool) >= 120

    max_excess = 0
    for M in open_pool:
        ok_v, _, sv = eval_steps(M, step_v_ltr, 50, check_bs_noninc=True)
        assert ok_v
        sz = term_size(M)
        b = bs_lam(M)
        w = ws(M)
        # Check tighter bound: 4*bs_lam*sv + 4*ws + 1 <= 4*|M|*(sv+1) + 1
        bound_sharp = 4 * b * sv + 4 * w + 1
        bound_poly = 4 * sz * (sv + 1) + 1
        assert bound_sharp <= bound_poly
        ok_h, _, sh = eval_steps(A(cps_v(M, False), ID), step_h, bound_sharp + 5)
        assert ok_h
        assert sh <= bound_sharp <= bound_poly, (sv, sh, bound_sharp, bound_poly)
        excess = sh - (6 * sv + 2)
        if excess > max_excess:
            max_excess = excess

    # 3. Tightness family: church(k) S_m I x (free x = V(0))
    #    Verify exact excess sh - (6*sv + 2) == k*m + 2 on diagonal k=m (1..5) and off-diagonal pairs
    pairs = [
        (1, 1), (2, 2), (3, 3), (4, 4), (5, 5),
        (1, 10), (2, 10), (4, 10), (5, 2), (3, 7),
    ]
    for k, m in pairs:
        M = A(A(A(church(k), make_Sm(m)), ID), V(0))
        ok_v, _, sv = eval_steps(M, step_v_ltr, 100, check_bs_noninc=True)
        assert ok_v
        ok_h, _, sh = eval_steps(A(cps_v(M, False), ID), step_h, 6 * sv + k * m + 20)
        assert ok_h
        assert sv == 2 * k + 3, (k, m, sv)
        assert sh - (6 * sv + 2) == k * m + 2, (k, m, sv, sh)
        assert sh <= 4 * term_size(M) * (sv + 1) + 1

    # 4. Open-term divergence counterexample: M = (x y) Omega
    #    Time_v(M) = omega (self-loop), yet Time_h([[M]] I) = 6 < omega (stuck head app).
    m_open_div = A(A(V(0), V(1)), OMEGA)
    assert step_v_ltr(m_open_div) == m_open_div
    ok_hd, _, shd = eval_steps(A(cps_v(m_open_div, False), ID), step_h, 20)
    assert ok_hd and shd == 6, (ok_hd, shd)

    print(
        "SUITE3_OPEN=PASS count="
        + str(len(open_pool))
        + " bs_neg_7_9_to_7_1=OK max_excess="
        + str(max_excess)
        + " tight_pairs="
        + str(len(pairs))
        + " open_div_6=OK"
    )


def main():
    ast_self_audit()
    suite1_subst()
    suite2_closed()
    suite3_open()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
