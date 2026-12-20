#!/usr/bin/env python3
"""Exact zero-float AST verification of the undecidability reduction for
min-cost of reg(Q, +c, *d) (Alur et al., arXiv:1111.0670v2, §6 L2872-2882).

Implements literal parameterized terms t' := +(t', c) | *(t', d) | c | HOLE,
literal substitution e1[e2], literal SSTT execution with copylessness check
on every transition and output rule, and exact Fraction evaluation.

Checks:
1. Parameter-Preserving Affine Lemma (Lemma 1) on literal ASTs.
2. Exact AM-GM gap g(e) = 2^e + 2^{-e} - 2 >= 1/2 for e in [-50..50] \\ {0}.
3. Halting 2-counter machine M1 exercising INC1, INC2, JZDEC1 (zero & nonzero),
   JZDEC2 (zero & nonzero), even & odd step parities:
   - valid halting run gives f(w*) = 0 (Thm 1) and f^+(w*) = 2 (Thm 2);
   - every single-counter +/-1 perturbation and malformed word gives f >= 1/2
     (Thm 1) and f^+ > 2 (Thm 2);
   - all transitions strictly copyless, all constants in exact stated sets.
4. One-step halting machine M2 (m=1, boundary case) gives f(w*) = 0, errors >= 1/2.
5. Non-halting machine M3 (infinite loop incrementing counter 1): all tested
   well-formed & malformed strings give f >= 1/2 (Thm 1) and f^+ > 2 (Thm 2).
6. Output independence from initial register values (tested with arbitrary
   non-zero/non-hole initial register trees).
"""
from fractions import Fraction
import random


# --- Literal parameterized term ASTs over G(+c, *d) ---
# ("HOLE",) | ("CONST", Fraction) | ("ADD", term, Fraction) | ("MUL", term, Fraction)

HOLE = ("HOLE",)


def T_CONST(c):
    return ("CONST", Fraction(c))


def T_ADD(t, c):
    return ("ADD", t, Fraction(c))


def T_MUL(t, d):
    return ("MUL", t, Fraction(d))


def count_holes(t):
    tag = t[0]
    if tag == "HOLE":
        return 1
    if tag == "CONST":
        return 0
    return count_holes(t[1])


def subst(t1, t2):
    """Literal substitution t1[t2] replacing the sole HOLE leaf of t1 with t2."""
    tag = t1[0]
    if tag == "HOLE":
        return t2
    if tag == "CONST":
        return t1
    if tag == "ADD":
        return ("ADD", subst(t1[1], t2), t1[2])
    if tag == "MUL":
        return ("MUL", subst(t1[1], t2), t1[2])
    raise ValueError(f"Bad tag {tag}")


def eval_term(t, u=None):
    """Exact Fraction evaluation of a literal term t at hole value u (or complete)."""
    tag = t[0]
    if tag == "HOLE":
        assert u is not None, "Unbound HOLE in complete term"
        return Fraction(u)
    if tag == "CONST":
        return t[1]
    if tag == "ADD":
        return eval_term(t[1], u) + t[2]
    if tag == "MUL":
        return eval_term(t[1], u) * t[2]
    raise ValueError(f"Bad tag {tag}")


def collect_constants(t, c_set, d_set):
    tag = t[0]
    if tag == "HOLE":
        return
    if tag == "CONST":
        c_set.add(t[1])
    elif tag == "ADD":
        c_set.add(t[2])
        collect_constants(t[1], c_set, d_set)
    elif tag == "MUL":
        d_set.add(t[2])
        collect_constants(t[1], c_set, d_set)


# --- Literal update expression ASTs over pexpr(+c, *d, X) ---
# ("HOLE",) | ("CONST", Fraction) | ("REG", name) | ("ADD", e, c) | ("MUL", e, d) | ("SUB", e1, e2)

def E_REG(name):
    return ("REG", name)


def E_SUB(e1, e2):
    return ("SUB", e1, e2)


def expr_regs(e):
    tag = e[0]
    if tag == "REG":
        return [e[1]]
    if tag in ("HOLE", "CONST"):
        return []
    if tag in ("ADD", "MUL"):
        return expr_regs(e[1])
    if tag == "SUB":
        return expr_regs(e[1]) + expr_regs(e[2])
    raise ValueError(f"Bad expr tag {tag}")


def expr_constants(e, c_set, d_set):
    tag = e[0]
    if tag == "CONST":
        c_set.add(e[1])
    elif tag == "ADD":
        c_set.add(e[2])
        expr_constants(e[1], c_set, d_set)
    elif tag == "MUL":
        d_set.add(e[2])
        expr_constants(e[1], c_set, d_set)
    elif tag == "SUB":
        expr_constants(e[1], c_set, d_set)
        expr_constants(e[2], c_set, d_set)


def eval_expr(e, regs):
    tag = e[0]
    if tag == "HOLE":
        return HOLE
    if tag == "CONST":
        return T_CONST(e[1])
    if tag == "REG":
        return regs[e[1]]
    if tag == "ADD":
        return T_ADD(eval_expr(e[1], regs), e[2])
    if tag == "MUL":
        return T_MUL(eval_expr(e[1], regs), e[2])
    if tag == "SUB":
        t1 = eval_expr(e[1], regs)
        assert count_holes(t1) == 1, "Substitution target must have exactly one HOLE"
        t2 = eval_expr(e[2], regs)
        return subst(t1, t2)
    raise ValueError(f"Bad expr tag {tag}")


def E_ONE():
    return T_ADD(HOLE, 1)


def E_DBL(e):
    return E_SUB(T_MUL(e, 2), T_MUL(HOLE, Fraction(1, 2)))


def E_HLF(e):
    return E_SUB(T_MUL(e, Fraction(1, 2)), T_MUL(HOLE, 2))


def E_UPD_DELTA(p_expr, q_expr, delta):
    if delta == 1:
        return E_HLF(p_expr), E_DBL(q_expr)
    if delta == -1:
        return E_DBL(p_expr), E_HLF(q_expr)
    assert delta == 0
    return p_expr, q_expr


# --- Build literal copyless SSTT T_M (Thm 1) or T_M^+ (Thm 2) ---

REGS = ["acc", "p1_0", "q1_0", "p2_0", "q2_0", "p1_1", "q1_1", "p2_1", "q2_1"]


def build_sstt(states, s0, shalf, rules, nonneg_mode=False):
    """
    rules: dict mapping s (in states \\ {shalf}) to either
      ("INC", r, s_next)  with r in (1, 2)
      ("JZDEC", r, s_z, s_p) with r in (1, 2)
    Returns (delta_fn, mu_fn, c_used, d_used).
    """
    assert s0 != shalf

    def step_M(s, z1, z2):
        rule = rules[s]
        if rule[0] == "INC":
            _, r, sn = rule
            return sn, (1 if r == 1 else 0), (1 if r == 2 else 0)
        _, r, sz, sp = rule
        zr = z1 if r == 1 else z2
        if zr == 1:
            return sz, 0, 0
        return sp, (-1 if r == 1 else 0), (-1 if r == 2 else 0)

    c_used, d_used = set(), set()

    def check_copyless(update):
        used = []
        for rname in REGS:
            e = update[rname]
            used.extend(expr_regs(e))
            expr_constants(e, c_used, d_used)
        assert len(used) == len(set(used)), f"Non-copyless update: {used}"

    def id_update():
        return {r: E_REG(r) for r in REGS}

    def delta_fn(q, sym):
        upd = id_update()
        if q == ("init",):
            if sym == s0:
                check_copyless(upd)
                return ("0a",), upd
            return ("bad",), upd
        if q == ("0a",):
            if sym == "#":
                check_copyless(upd)
                return ("0b",), upd
            return ("bad",), upd
        if q == ("0b",):
            if sym == "|":
                s1, d1, d2 = step_M(s0, 1, 1)
                upd["acc"] = T_ADD(HOLE, 2) if nonneg_mode else HOLE
                upd["p1_0"], upd["q1_0"] = E_UPD_DELTA(E_ONE(), E_ONE(), d1)
                upd["p2_0"], upd["q2_0"] = E_UPD_DELTA(E_ONE(), E_ONE(), d2)
                upd["p1_1"], upd["q1_1"] = E_ONE(), E_ONE()
                upd["p2_1"], upd["q2_1"] = E_ONE(), E_ONE()
                check_copyless(upd)
                return ("exp", 1, s1), upd
            return ("bad",), upd
        if q[0] == "exp":
            _, par, expected_s = q
            if sym == expected_s:
                check_copyless(upd)
                return ("c1", par, expected_s, 1), upd
            return ("bad",), upd
        if q[0] == "c1":
            _, par, s, z1 = q
            prev = 1 - par
            if sym == "a":
                upd[f"p1_{prev}"] = E_DBL(E_REG(f"p1_{prev}"))
                upd[f"q1_{prev}"] = E_HLF(E_REG(f"q1_{prev}"))
                upd[f"p1_{par}"] = E_HLF(E_REG(f"p1_{par}"))
                upd[f"q1_{par}"] = E_DBL(E_REG(f"q1_{par}"))
                check_copyless(upd)
                return ("c1", par, s, 0), upd
            if sym == "#":
                check_copyless(upd)
                return ("c2", par, s, z1, 1), upd
            return ("bad",), upd
        if q[0] == "c2":
            _, par, s, z1, z2 = q
            prev = 1 - par
            if sym == "b":
                upd[f"p2_{prev}"] = E_DBL(E_REG(f"p2_{prev}"))
                upd[f"q2_{prev}"] = E_HLF(E_REG(f"q2_{prev}"))
                upd[f"p2_{par}"] = E_HLF(E_REG(f"p2_{par}"))
                upd[f"q2_{par}"] = E_DBL(E_REG(f"q2_{par}"))
                check_copyless(upd)
                return ("c2", par, s, z1, 0), upd
            if sym == "|":
                p1, q1 = E_REG(f"p1_{prev}"), E_REG(f"q1_{prev}")
                p2, q2 = E_REG(f"p2_{prev}"), E_REG(f"q2_{prev}")
                if nonneg_mode:
                    sum_pq = E_SUB(p1, E_SUB(q1, E_SUB(p2, q2)))
                    inner = E_SUB(E_DBL(E_REG("acc")), sum_pq)
                    upd["acc"] = E_SUB(T_MUL(inner, Fraction(1, 4)), T_MUL(HOLE, 4))
                else:
                    tail = E_SUB(q2, T_ADD(HOLE, -4))
                    upd["acc"] = E_SUB(E_REG("acc"), E_SUB(p1, E_SUB(q1, E_SUB(p2, tail))))
                upd[f"p1_{prev}"] = E_ONE()
                upd[f"q1_{prev}"] = E_ONE()
                upd[f"p2_{prev}"] = E_ONE()
                upd[f"q2_{prev}"] = E_ONE()
                if s == shalf:
                    check_copyless(upd)
                    return ("acc",), upd
                sn, d1, d2 = step_M(s, z1, z2)
                upd[f"p1_{par}"], upd[f"q1_{par}"] = E_UPD_DELTA(
                    E_REG(f"p1_{par}"), E_REG(f"q1_{par}"), d1
                )
                upd[f"p2_{par}"], upd[f"q2_{par}"] = E_UPD_DELTA(
                    E_REG(f"p2_{par}"), E_REG(f"q2_{par}"), d2
                )
                check_copyless(upd)
                return ("exp", prev, sn), upd
            return ("bad",), upd
        return ("bad",), upd

    def mu_fn(q):
        if q == ("acc",):
            e = E_SUB(E_REG("acc"), T_CONST(0))
            assert len(expr_regs(e)) <= 1
            expr_constants(e, c_used, d_used)
            return e
        e = T_CONST(3 if nonneg_mode else 1)
        expr_constants(e, c_used, d_used)
        return e

    return delta_fn, mu_fn, c_used, d_used


def run_sstt(delta_fn, mu_fn, word, init_regs=None):
    q = ("init",)
    if init_regs is None:
        regs = {r: T_CONST(0) for r in REGS}
    else:
        regs = dict(init_regs)
    for sym in word:
        q, upd = delta_fn(q, sym)
        regs = {r: eval_expr(upd[r], regs) for r in REGS}
    out_term = eval_expr(mu_fn(q), regs)
    assert count_holes(out_term) == 0, "Output must be a complete term"
    return q, eval_term(out_term)


def encode_run(configs):
    toks = []
    for s, x, y in configs:
        toks.append(s)
        toks.extend(["a"] * x)
        toks.append("#")
        toks.extend(["b"] * y)
        toks.append("|")
    return toks


def simulate_2cm(s0, shalf, rules, max_steps):
    s, x, y = s0, 0, 0
    trace = [(s, x, y)]
    for _ in range(max_steps):
        if s == shalf:
            break
        rule = rules[s]
        if rule[0] == "INC":
            _, r, sn = rule
            if r == 1:
                x += 1
            else:
                y += 1
            s = sn
        else:
            _, r, sz, sp = rule
            if r == 1:
                if x == 0:
                    s = sz
                else:
                    x -= 1
                    s = sp
            else:
                if y == 0:
                    s = sz
                else:
                    y -= 1
                    s = sp
        trace.append((s, x, y))
    return trace


def main():
    # CHECK 1: Parameter-Preserving Affine Lemma (Lemma 1) on literal ASTs
    sample_terms = [
        HOLE,
        T_ADD(HOLE, 3),
        T_MUL(T_ADD(T_MUL(HOLE, Fraction(1, 3)), Fraction(-5, 7)), 3),
        T_ADD(T_MUL(T_ADD(HOLE, 2), Fraction(1, 5)), Fraction(7, 5)),  # D=1/5
    ]
    for t in [HOLE, T_ADD(HOLE, 3), T_MUL(T_ADD(T_MUL(HOLE, Fraction(1, 3)), Fraction(-5, 7)), 3)]:
        A = eval_term(t, 0)
        assert eval_term(t, 1) - A == 1  # confirm t in shift(A)
        t_dbl = eval_expr(E_DBL(E_REG("x")), {"x": t})
        t_hlf = eval_expr(E_HLF(E_REG("x")), {"x": t})
        assert count_holes(t_dbl) == 1 and count_holes(t_hlf) == 1
        for u in [Fraction(-3, 2), Fraction(0), Fraction(5, 7)]:
            assert eval_term(t_dbl, u) == u + 2 * A
            assert eval_term(t_hlf, u) == u + A / 2
    assert eval_term(sample_terms[3], 0) == Fraction(9, 5)
    print("CHECK 1: Parameter-Preserving Affine Lemma (literal ASTs) OK")

    # CHECK 2: Exact gap g(e) = 2^e + 2^{-e} - 2 >= 1/2 for e != 0
    def g(e):
        if e >= 0:
            return Fraction(1 << e) + Fraction(1, 1 << e) - 2
        return Fraction(1, 1 << (-e)) + Fraction(1 << (-e)) - 2
    assert g(0) == 0
    for e in range(-50, 51):
        if e != 0:
            assert g(e) >= Fraction(1, 2)
    assert g(1) == Fraction(1, 2) and g(-1) == Fraction(1, 2)
    print("CHECK 2: Exact gap g(e) = 2^e + 2^{-e} - 2 (0 at e=0, >= 1/2 for e in [-50..50]\\{0}) OK")

    # CHECK 3: Halting 2CM M1 exercising INC1, INC2, JZDEC1(0,>0), JZDEC2(0,>0), both parities
    # s0: INC1->s1; s1: INC1->s2; s2: INC2->s3; s3: JZDEC1(s4, s2); s4: JZDEC2(s6, s5);
    # s5: JZDEC1(s4, s4); s6: JZDEC1(H, H)
    # Wait: trace s0(0,0)->s1(1,0)->s2(2,0)->s3(2,1)->s2(1,1)->s3(1,2)->s2(0,2)->s3(0,3)->s4(0,3)->s5(0,2)->s4(0,2)->s5(0,1)->s4(0,1)->s5(0,0)->s4(0,0)->s6(0,0)->H(0,0)!
    rules1 = {
        "s0": ("INC", 1, "s1"),
        "s1": ("INC", 1, "s2"),
        "s2": ("INC", 2, "s3"),
        "s3": ("JZDEC", 1, "s4", "s2"),
        "s4": ("JZDEC", 2, "s6", "s5"),
        "s5": ("JZDEC", 1, "s4", "s4"),
        "s6": ("JZDEC", 1, "H", "H"),
    }
    trace1 = simulate_2cm("s0", "H", rules1, 100)
    assert trace1[-1] == ("H", 0, 0) and len(trace1) == 17  # 16 steps (exercises both parities!)
    w1 = encode_run(trace1)
    for nonneg in (False, True):
        delta, mu, c_used, d_used = build_sstt(set(rules1) | {"H"}, "s0", "H", rules1, nonneg_mode=nonneg)
        q_end, val = run_sstt(delta, mu, w1)
        assert q_end == ("acc",)
        target = Fraction(2) if nonneg else Fraction(0)
        assert val == target, f"Expected {target}, got {val}"
        if nonneg:
            assert c_used <= {Fraction(0), Fraction(1), Fraction(2), Fraction(3)}
            assert d_used <= {Fraction(1, 4), Fraction(1, 2), Fraction(2), Fraction(4)}
        else:
            assert c_used <= {Fraction(-4), Fraction(0), Fraction(1)}
            assert d_used <= {Fraction(1, 2), Fraction(2)}

        # Verify output is independent of initial register trees (even non-zero / HOLE)
        alt_init = {r: T_ADD(T_MUL(HOLE, 3), Fraction(-7, 5)) for r in REGS}
        q_end2, val2 = run_sstt(delta, mu, w1, init_regs=alt_init)
        assert q_end2 == ("acc",) and val2 == target

        # Perturb every intermediate configuration's x and y by +1 and -1 (where >= 0)
        for idx in range(1, len(trace1)):
            s, x, y = trace1[idx]
            for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1), (2, -1)]:
                nx, ny = x + dx, y + dy
                if nx < 0 or ny < 0:
                    continue
                mut = list(trace1)
                mut[idx] = (s, nx, ny)
                qm, vm = run_sstt(delta, mu, encode_run(mut))
                if nonneg:
                    assert vm > 2, f"Expected > 2 at idx={idx}, ({dx},{dy}), got {vm}"
                else:
                    assert vm >= Fraction(1, 2), f"Expected >= 1/2 at idx={idx}, ({dx},{dy}), got {vm}"
        # Malformed strings -> bad sink -> 1 (or 3)
        for bad in [[], ["s0"], ["s0", "#"], ["s0", "a", "#", "|"], w1 + ["a"], ["H", "#", "|"], ["s0", "#", "|", "H", "#", "|"]]:
            qb, vb = run_sstt(delta, mu, bad)
            assert vb == (Fraction(3) if nonneg else Fraction(1))
    print(f"CHECK 3: Halting 2CM M1 (m={len(trace1)-1} steps, Thm 1 & Thm 2, literal AST + copyless + all mutations) OK")

    # CHECK 4: 1-step boundary machine M2 (m=1)
    rules2 = {"s0": ("INC", 1, "H")}
    trace2 = simulate_2cm("s0", "H", rules2, 10)
    assert trace2 == [("s0", 0, 0), ("H", 1, 0)]
    for nonneg in (False, True):
        delta, mu, _, _ = build_sstt({"s0", "H"}, "s0", "H", rules2, nonneg_mode=nonneg)
        _, v_ok = run_sstt(delta, mu, encode_run(trace2))
        assert v_ok == (Fraction(2) if nonneg else Fraction(0))
        for nx in [0, 2, 3]:
            for ny in [0, 1]:
                if (nx, ny) == (1, 0):
                    continue
                _, v_err = run_sstt(delta, mu, encode_run([("s0", 0, 0), ("H", nx, ny)]))
                if nonneg:
                    assert v_err > 2
                else:
                    assert v_err >= Fraction(1, 2)
    print("CHECK 4: 1-step boundary machine M2 (m=1, Thm 1 & Thm 2) OK")

    # CHECK 5: Non-halting machine M3 (infinite loop)
    rules3 = {"s0": ("INC", 1, "s0"), "s1": ("JZDEC", 1, "H", "s0")}
    rng = random.Random(11110670)
    for nonneg in (False, True):
        delta, mu, _, _ = build_sstt({"s0", "s1", "H"}, "s0", "H", rules3, nonneg_mode=nonneg)
        for bad in [
            encode_run([("s0", 0, 0), ("s0", 1, 0), ("H", 2, 0)]),
            encode_run([("s0", 0, 0), ("s1", 1, 0), ("H", 0, 0)]),
            ["s0", "#", "|", "s0", "a", "#", "|"],
            [rng.choice(["s0", "s1", "H", "a", "b", "#", "|"]) for _ in range(12)],
        ]:
            _, v = run_sstt(delta, mu, bad)
            if nonneg:
                assert v > 2
            else:
                assert v >= Fraction(1, 2)
    print("CHECK 5: Non-halting machine M3 sanity checks (Thm 1 & Thm 2) OK")
    print("PASS")


if __name__ == "__main__":
    main()
