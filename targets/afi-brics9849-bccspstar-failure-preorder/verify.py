"""Strict L15 mechanical verifier for afi-brics9849-bccspstar-failure-preorder.

Exhaustively verifies the 3-element ordered commutative idempotent monoid M_3
satisfying all axioms F U {F1-F5} (and all of E_R: RS1, RS2, R1, R2, R3) yet
refuting the closed failure-preorder-sound inequalities:
  a*1 + a.a*0 <= a*(1 + a.0)            (all |Act| >= 1)
  a*(b.0) + a.a*0 <= a*(b.0 + a.0)      (1-free, all |Act| >= 2)
disproving the conjecture of BRICS-RS-98-49 Section 5 (p. 13 / PDF p. 15, Dec 1998, 28.0 yr).

Pure stdlib, zero floats, zero banned operators (/, //, %, **, <<, >>, &, |, ^, ~).
"""

import ast
import itertools

BANNED_BINOPS = (
    ast.Div,
    ast.FloorDiv,
    ast.Mod,
    ast.Pow,
    ast.LShift,
    ast.RShift,
    ast.BitOr,
    ast.BitXor,
    ast.BitAnd,
)
BANNED_UNARYOPS = (ast.Invert,)
BANNED_CALLS = frozenset(
    {"eval", "exec", "compile", "__import__", "float", "pow", "divmod", "round"}
)
ALLOWED_IMPORTS = frozenset({"ast", "itertools"})


def audit_self():
    with open(__file__, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=__file__)
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError("Float constant forbidden")
        if isinstance(node, ast.BinOp) and isinstance(node.op, BANNED_BINOPS):
            raise AssertionError("Banned BinOp: " + type(node.op).__name__)
        if isinstance(node, ast.AugAssign) and isinstance(node.op, BANNED_BINOPS):
            raise AssertionError("Banned AugAssign: " + type(node.op).__name__)
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, BANNED_UNARYOPS):
            raise AssertionError("Banned UnaryOp: " + type(node.op).__name__)
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in ALLOWED_IMPORTS:
                    raise AssertionError("Disallowed import: " + alias.name)
        if isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in BANNED_CALLS:
                raise AssertionError("Banned call: " + node.func.id)
    return nodes


# M_3 = {0, 1, 2} with partial order 0 < 1, 2 < 1 (0 and 2 incomparable).
# m_add is the join of the auxiliary chain 0 < 2 < 1 (NOT the join of m_leq).
S = (0, 1, 2)


def m_leq(x, y):
    return x == y or y == 1


def m_add(x, y):
    if x == 0:
        return y
    if y == 0:
        return x
    if x == 2 and y == 2:
        return 2
    return 1


FA = (0, 1, 0)
SA = (1, 1, 2)
FB = (2, 1, 2)
SB = (2, 1, 2)
C_ZERO = 0
C_ONE = 2

# BCCS^{p*} syntax & exact failure-preorder decision procedure (no depth cutoff)
ZERO = ("0",)
ONE = ("1",)


def pref(a, p):
    return ("p", a, p)


def star(a, p):
    return ("*", a, p)


def plus(p, q):
    return ("+", p, q)


def steps(t):
    tag = t[0]
    if tag == "0":
        return ()
    if tag == "1":
        return (("V", ZERO),)
    if tag == "p":
        return ((t[1], t[2]),)
    if tag == "+":
        return steps(t[1]) + steps(t[2])
    if tag == "*":
        return ((t[1], t),) + steps(t[2])
    raise ValueError("Unknown tag: " + tag)


def initials(t):
    return frozenset(lbl for lbl, _ in steps(t))


def fail_leq_exact(P, Q, mask, allow_tick_trace):
    def step_set(qset, lbl):
        return frozenset(nxt for q in qset for l2, nxt in steps(q) if l2 == lbl)

    seen = set()
    stack = [(P, frozenset({Q}))]
    while stack:
        cur, rset = stack.pop()
        if (cur, rset) in seen:
            continue
        seen.add((cur, rset))
        in_cur = initials(cur).intersection(mask)
        if not any(initials(q).intersection(mask).issubset(in_cur) for q in rset):
            return False
        for lbl, nxt in steps(cur):
            if allow_tick_trace or lbl != "V":
                nxt_r = step_set(rset, lbl)
                if (nxt, nxt_r) not in seen:
                    stack.append((nxt, nxt_r))
    return True


def ready_leq_exact(P, Q, mask, allow_tick_trace):
    def step_set(qset, lbl):
        return frozenset(nxt for q in qset for l2, nxt in steps(q) if l2 == lbl)

    seen = set()
    stack = [(P, frozenset({Q}))]
    while stack:
        cur, rset = stack.pop()
        if (cur, rset) in seen:
            continue
        seen.add((cur, rset))
        in_cur = initials(cur).intersection(mask)
        if not any(initials(q).intersection(mask) == in_cur for q in rset):
            return False
        for lbl, nxt in steps(cur):
            if allow_tick_trace or lbl != "V":
                nxt_r = step_set(rset, lbl)
                if (nxt, nxt_r) not in seen:
                    stack.append((nxt, nxt_r))
    return True


def subst(t, env):
    tag = t[0]
    if tag == "0" or tag == "1":
        return t
    if tag == "v":
        return env[t[1]]
    if tag == "p":
        return pref(t[1], subst(t[2], env))
    if tag == "*":
        return star(t[1], subst(t[2], env))
    if tag == "+":
        return plus(subst(t[1], env), subst(t[2], env))
    raise ValueError("Unknown tag: " + tag)


def main():
    ast_nodes = audit_self()

    # 1. Poset axioms + A1-A4 + congruence on M_3
    ops = (("a", FA, SA), ("b", FB, SB))
    for x in S:
        assert m_leq(x, x)
        assert m_add(x, C_ZERO) == x and m_add(C_ZERO, x) == x
        assert m_add(x, x) == x
        for y in S:
            assert m_add(x, y) == m_add(y, x)
            if m_leq(x, y) and m_leq(y, x):
                assert x == y
            if m_leq(x, y):
                for _, fop, sop in ops:
                    assert m_leq(fop[x], fop[y])
                    assert m_leq(sop[x], sop[y])
            for z in S:
                if m_leq(x, y) and m_leq(y, z):
                    assert m_leq(x, z)
                assert m_add(m_add(x, y), z) == m_add(x, m_add(y, z))
                if m_leq(x, y):
                    assert m_leq(m_add(x, z), m_add(y, z))
                    assert m_leq(m_add(z, x), m_add(z, y))

    # 2. PA1, PA2, F1-F5, RS1, RS2, R1, R2, R3 on M_3 across all actions & assignments
    m3_axiom_checks = 0
    for _, fA, sA in ops:
        for x in S:
            assert m_add(fA[sA[x]], x) == sA[x]
            assert sA[sA[x]] == sA[x]
            m3_axiom_checks = m3_axiom_checks + 2
            for y in S:
                assert m_leq(fA[x], m_add(fA[x], fA[y]))  # RS1
                assert m_leq(sA[x], sA[m_add(x, fA[y])])  # F5 = RS2
                assert m_leq(fA[sA[x]], sA[fA[m_add(x, y)]])  # F3
                m3_axiom_checks = m3_axiom_checks + 3
                for z in S:
                    xy = m_add(x, y)
                    yz = m_add(y, z)
                    fyz = fA[yz]
                    assert m_leq(fA[xy], m_add(fA[x], fA[yz]))  # F1
                    assert m_leq(fA[sA[xy]], m_add(fA[sA[x]], fA[sA[yz]]))  # F2
                    assert m_leq(sA[m_add(xy, fyz)], m_add(sA[m_add(x, fyz)], y))  # F4
                    m3_axiom_checks = m3_axiom_checks + 3
        for _, fB, _ in ops:
            for x in S:
                for y in S:
                    for v in S:
                        for w in S:
                            by = fB[y]
                            bx = fB[x]
                            l1 = fA[m_add(m_add(bx, by), v)]
                            r1 = m_add(fA[m_add(bx, v)], fA[m_add(by, w)])
                            assert m_leq(l1, r1)  # R1
                            l2 = fA[sA[m_add(m_add(bx, by), v)]]
                            r2 = m_add(fA[sA[m_add(bx, v)]], fA[sA[m_add(by, w)]])
                            assert m_leq(l2, r2)  # R2
                            abw = fA[m_add(by, w)]
                            l3 = sA[m_add(m_add(m_add(bx, by), v), abw)]
                            r3 = m_add(sA[m_add(m_add(bx, v), abw)], by)
                            assert l3 == r3  # R3 (exact equality)
                            m3_axiom_checks = m3_axiom_checks + 3

    # 3. Failure of both closed inequalities in M_3
    lhs_with_one = m_add(SA[C_ONE], FA[SA[C_ZERO]])
    rhs_with_one = SA[m_add(C_ONE, FA[C_ZERO])]
    assert lhs_with_one == 1 and rhs_with_one == 2
    assert not m_leq(lhs_with_one, rhs_with_one)

    b0 = FB[C_ZERO]
    assert b0 == 2
    lhs_one_free = m_add(SA[b0], FA[SA[C_ZERO]])
    rhs_one_free = SA[m_add(b0, FA[C_ZERO])]
    assert lhs_one_free == 1 and rhs_one_free == 2
    assert not m_leq(lhs_one_free, rhs_one_free)

    # 4. Exact failure-preorder soundness checks across all 4 (trace, refusal) combinations
    vx = ("v", "x")
    vy = ("v", "y")
    vz = ("v", "z")
    vv = ("v", "v")
    vw = ("v", "w")
    f_laws = (
        (pref("a", plus(vx, vy)), plus(pref("a", vx), pref("a", plus(vy, vz)))),
        (
            pref("a", star("a", plus(vx, vy))),
            plus(pref("a", star("a", vx)), pref("a", star("a", plus(vy, vz)))),
        ),
        (pref("a", star("a", vx)), star("a", pref("a", plus(vx, vy)))),
        (
            star("a", plus(vx, plus(vy, pref("a", plus(vy, vz))))),
            plus(star("a", plus(vx, pref("a", plus(vy, vz)))), vy),
        ),
        (star("a", vx), star("a", plus(vx, pref("a", vy)))),  # F5 = RS2
        (pref("a", vx), plus(pref("a", vx), pref("a", vy))),  # RS1
    )
    r_ineq_laws = []
    r3_eq_laws = []
    for act_b in ("a", "b"):
        bx = pref(act_b, vx)
        by = pref(act_b, vy)
        abw = pref("a", plus(by, vw))
        r_ineq_laws.append(
            (
                pref("a", plus(plus(bx, by), vv)),
                plus(pref("a", plus(bx, vv)), pref("a", plus(by, vw))),
            )
        )
        r_ineq_laws.append(
            (
                pref("a", star("a", plus(plus(bx, by), vv))),
                plus(
                    pref("a", star("a", plus(bx, vv))),
                    pref("a", star("a", plus(by, vw))),
                ),
            )
        )
        r3_eq_laws.append(
            (
                star("a", plus(plus(plus(bx, by), vv), abw)),
                plus(star("a", plus(plus(bx, vv), abw)), by),
            )
        )
    pool = (
        ZERO,
        ONE,
        pref("a", ZERO),
        pref("b", ZERO),
        pref("c", ZERO),
        pref("a", ONE),
        plus(pref("b", ZERO), pref("c", ZERO)),
        star("a", pref("b", ZERO)),
        star("b", ZERO),
        pref("a", pref("b", ZERO)),
    )
    lab_mask = frozenset(("a", "b", "c", "V"))
    act_mask = frozenset(("a", "b", "c"))
    # Sanity check: Lab* traces distinguish a.1 <=_F a.0 (False) while Act* ignores tick-traces
    assert not fail_leq_exact(pref("a", ONE), pref("a", ZERO), lab_mask, True)

    w1_l = plus(star("a", ONE), pref("a", star("a", ZERO)))
    w1_r = star("a", plus(ONE, pref("a", ZERO)))
    w2_l = plus(star("a", pref("b", ZERO)), pref("a", star("a", ZERO)))
    w2_r = star("a", plus(pref("b", ZERO), pref("a", ZERO)))

    sound_checks = 0
    for allow_tick_trace in (True, False):
        for mask in (lab_mask, act_mask):
            for l_term, r_term in f_laws:
                for x, y, z in itertools.product(pool[:7], repeat=3):
                    env = {"x": x, "y": y, "z": z}
                    assert fail_leq_exact(
                        subst(l_term, env), subst(r_term, env), mask, allow_tick_trace
                    )
                    sound_checks = sound_checks + 1
            for l_term, r_term in r_ineq_laws:
                for x, y, v, w in itertools.product(pool[:4], repeat=4):
                    env = {"x": x, "y": y, "v": v, "w": w}
                    assert fail_leq_exact(
                        subst(l_term, env), subst(r_term, env), mask, allow_tick_trace
                    )
                    sound_checks = sound_checks + 1
            for l_term, r_term in r3_eq_laws:
                for x, y, v, w in itertools.product(pool[:4], repeat=4):
                    env = {"x": x, "y": y, "v": v, "w": w}
                    ls = subst(l_term, env)
                    rs = subst(r_term, env)
                    assert fail_leq_exact(ls, rs, mask, allow_tick_trace)
                    assert fail_leq_exact(rs, ls, mask, allow_tick_trace)
                    sound_checks = sound_checks + 2
            # Lemma 1: a*P + a.a*Q <=_F a*(P + a.Q) across full pool x pool
            for p in pool:
                for q in pool:
                    assert fail_leq_exact(
                        plus(star("a", p), pref("a", star("a", q))),
                        star("a", plus(p, pref("a", q))),
                        mask,
                        allow_tick_trace,
                    )
                    sound_checks = sound_checks + 1
            # Explicit closed witnesses: strict failure-preorder inclusion (not equivalence)
            assert fail_leq_exact(w1_l, w1_r, mask, allow_tick_trace)
            assert not fail_leq_exact(w1_r, w1_l, mask, allow_tick_trace)
            assert fail_leq_exact(w2_l, w2_r, mask, allow_tick_trace)
            assert not fail_leq_exact(w2_r, w2_l, mask, allow_tick_trace)
            sound_checks = sound_checks + 4
    # Exact readiness-preorder (BRICS-RS-98-49 Defn. 2.2: Lab* traces, Lab ready sets):
    # both witnesses are strictly incomparable under <=_R (hence neither is ready-sound or bisimilar)
    assert not ready_leq_exact(w1_l, w1_r, lab_mask, True)
    assert not ready_leq_exact(w1_r, w1_l, lab_mask, True)
    assert not ready_leq_exact(w2_l, w2_r, lab_mask, True)
    assert not ready_leq_exact(w2_r, w2_l, lab_mask, True)
    sound_checks = sound_checks + 4

    print(
        "ALL_CHECKS_PASSED"
        + " AST_NODES=" + str(ast_nodes)
        + " M3_AXIOM_CHECKS=" + str(m3_axiom_checks)
        + " SOUND_CHECKS=" + str(sound_checks)
        + " WITNESS_LHS=" + str(lhs_with_one)
        + " WITNESS_RHS=" + str(rhs_with_one)
        + " ONE_FREE_LHS=" + str(lhs_one_free)
        + " ONE_FREE_RHS=" + str(rhs_one_free)
    )


if __name__ == "__main__":
    main()
