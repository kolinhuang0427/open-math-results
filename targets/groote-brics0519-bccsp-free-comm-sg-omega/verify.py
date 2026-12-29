"""Pure-stdlib, zero-float, zero-div/bitop verifier for BRICS-RS-05-19 (extending Groote 1990)
Sec. 4.2 (PDF p. 25 / printed p. 23) open problem: omega-completeness of BCCSP_{||, L, |} over any free
commutative semigroup (even finitely generated, including |B|=1, A=(N_+, +)).

Checks:
1. AST self-audit (zero float literals, zero /, //, %, **, <<, >>, &, |, ^, ~).
2. Soundness of all 16 axioms of E_A (A1-A3, A6, M', L1-L5, C1, C2, C4-C7) and
   derived laws (D1)-(D4) on A_1 = (N_+, +) and A_2 = (N^2 \\ {(0,0)}, +).
3. Lemma 2: weight-bound monotonicity wt(s) + wb(p') <= wb(p), base-M encoding
   phi: A_inf -> A_1 homomorphism and exact injectivity on R_{<= S} (exhaustive
   for (m=2, S=4) and (m=3, S=3)), and bisimulation reflection.
4. Lemma 3: inverted substitution R verifying Claim 3a (e(s)|e(s') ~ e(ss')),
   Claim 3b on L2_s and C2_{s,s'}, and Claim 3c (R(sigma(d)) ~ d).
5. Lemma 4: projection psi: A_inf -> A_1 preserving L2_s, C2_{s,s'} and fixing A_1.
6. Non-free remark: on A={a} with gamma(a,a)=a, x|a0 ~ x holds on all small
   closed terms yet fails in A' = ({0,1} x N) \\ {(0,0)} (modulo a^2 = a) at x = (0, 1).0.
"""

import ast
import os

BANNED_BINOPS = (
    ast.Div,
    ast.FloorDiv,
    ast.Mod,
    ast.Pow,
    ast.LShift,
    ast.RShift,
    ast.BitOr,
    ast.BitAnd,
    ast.BitXor,
)


def ast_audit(path):
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=path)
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError("Float literal forbidden")
        if isinstance(node, ast.BinOp) and isinstance(node.op, BANNED_BINOPS):
            raise AssertionError("Banned binop: " + type(node.op).__name__)
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.Invert):
            raise AssertionError("Banned unaryop: Invert")
        if isinstance(node, ast.AugAssign) and isinstance(node.op, BANNED_BINOPS):
            raise AssertionError("Banned augassign: " + type(node.op).__name__)
    return nodes


def pow_int(base, exp):
    res = 1
    for _ in range(exp):
        res = res * base
    return res


# --- Semigroups represented as exponent tuples ---
def sg_add(s1, s2):
    return tuple(a + b for a, b in zip(s1, s2))


def sg_wt(s):
    total = 0
    for e in s:
        total = total + e
    return total


def sg_all_wt_le(dim, max_wt):
    res = []

    def gen(idx, rem, cur):
        if idx == dim:
            if sg_wt(cur) >= 1:
                res.append(tuple(cur))
            return
        for v in range(rem + 1):
            cur.append(v)
            gen(idx + 1, rem - v, cur)
            cur.pop()

    gen(0, max_wt, [])
    return res


# --- Term AST for BCCSP_{||, L, |} ---
ZERO = ("zero",)


def pref(s, p):
    return ("pref", s, p)


def var(v):
    return ("var", v)


def alt(x, y):
    return ("alt", x, y)


def par(x, y):
    return ("par", x, y)


def lmg(x, y):
    return ("lmg", x, y)


def cmg(x, y):
    return ("cmg", x, y)


def subst(t, env):
    tag = t[0]
    if tag == "zero":
        return t
    if tag == "var":
        return env.get(t[1], t)
    if tag == "pref":
        return pref(t[1], subst(t[2], env))
    return (tag, subst(t[1], env), subst(t[2], env))


def map_actions(t, fn):
    tag = t[0]
    if tag == "zero" or tag == "var":
        return t
    if tag == "pref":
        return pref(fn(t[1]), map_actions(t[2], fn))
    return (tag, map_actions(t[1], fn), map_actions(t[2], fn))


def wb(t):
    tag = t[0]
    if tag == "zero":
        return 0
    if tag == "pref":
        return sg_wt(t[1]) + wb(t[2])
    if tag == "alt":
        a, b = wb(t[1]), wb(t[2])
        return a if a >= b else b
    return wb(t[1]) + wb(t[2])


def step(t, gamma_fn):
    tag = t[0]
    if tag == "zero":
        return ()
    if tag == "pref":
        return ((t[1], t[2]),)
    if tag == "alt":
        res = []
        seen = set()
        for tr in step(t[1], gamma_fn) + step(t[2], gamma_fn):
            if tr not in seen:
                seen.add(tr)
                res.append(tr)
        return tuple(res)
    if tag == "lmg":
        res = []
        seen = set()
        for s, xp in step(t[1], gamma_fn):
            tr = (s, par(xp, t[2]))
            if tr not in seen:
                seen.add(tr)
                res.append(tr)
        return tuple(res)
    if tag == "cmg":
        res = []
        seen = set()
        sx = step(t[1], gamma_fn)
        sy = step(t[2], gamma_fn)
        for s1, xp in sx:
            for s2, yp in sy:
                tr = (gamma_fn(s1, s2), par(xp, yp))
                if tr not in seen:
                    seen.add(tr)
                    res.append(tr)
        return tuple(res)
    if tag == "par":
        res = []
        seen = set()
        for tr in step(lmg(t[1], t[2]), gamma_fn) + step(lmg(t[2], t[1]), gamma_fn) + step(cmg(t[1], t[2]), gamma_fn):
            if tr not in seen:
                seen.add(tr)
                res.append(tr)
        return tuple(res)
    raise ValueError("Unknown tag: " + str(tag))


def bisim(p, q, gamma_fn, memo=None):
    if memo is None:
        memo = {}
    if p == q:
        return True
    key = (p, q)
    if key in memo:
        return memo[key]
    sp = step(p, gamma_fn)
    sq = step(q, gamma_fn)
    ok = True
    for s1, p1 in sp:
        found = False
        for s2, q1 in sq:
            if s1 == s2 and bisim(p1, q1, gamma_fn, memo):
                found = True
                break
        if not found:
            ok = False
            break
    if ok:
        for s2, q1 in sq:
            found = False
            for s1, p1 in sp:
                if s1 == s2 and bisim(p1, q1, gamma_fn, memo):
                    found = True
                    break
            if not found:
                ok = False
                break
    memo[key] = ok
    return ok


def check_wb_monotone(t, gamma_fn):
    seen = {t}
    stack = [t]
    checked = 0
    while stack:
        cur = stack.pop()
        bc = wb(cur)
        for s, nxt in step(cur, gamma_fn):
            if sg_wt(s) + wb(nxt) > bc:
                raise AssertionError("wb monotonicity violated")
            checked = checked + 1
            if nxt not in seen:
                seen.add(nxt)
                stack.append(nxt)
    return checked


# --- Lemma 3 helpers: e(s) and R(p) for B={b0} (dim 0) and g_1..g_m (dims 1..m) ---
def x_prod(ks):
    items = []
    for idx in range(1, len(ks)):
        for _ in range(ks[idx]):
            items.append(var("x" + str(idx)))
    acc = items[0]
    for it in items[1:]:
        acc = cmg(acc, it)
    return acc


def e_of(s):
    b_exp = s[0]
    has_g = False
    for idx in range(1, len(s)):
        if s[idx] > 0:
            has_g = True
    if not has_g:
        return pref((b_exp,) + (0,) * (len(s) - 1), ZERO)
    xp = x_prod(s)
    if b_exp == 0:
        return xp
    return cmg(pref((b_exp,) + (0,) * (len(s) - 1), ZERO), xp)


def inv_r(p):
    tag = p[0]
    if tag == "zero":
        return ZERO
    if tag == "pref":
        return lmg(e_of(p[1]), inv_r(p[2]))
    return (tag, inv_r(p[1]), inv_r(p[2]))


def main():
    ast_nodes = ast_audit(os.path.abspath(__file__))

    # 1. Soundness of all 16 axioms of E_A + (D1)-(D4) on A_1 (dim=1) and A_2 (dim=2)
    ax_checks = 0
    for dim, acts in (
        (1, ((1,), (2,), (3,))),
        (2, ((1, 0), (0, 1), (1, 1))),
    ):
        a0, a1, a2 = acts[0], acts[1], acts[2]
        axioms = [
            ("A1", alt(var("x"), var("y")), alt(var("y"), var("x"))),
            ("A2", alt(alt(var("x"), var("y")), var("z")), alt(var("x"), alt(var("y"), var("z")))),
            ("A3", alt(var("x"), var("x")), var("x")),
            ("A6", alt(var("x"), ZERO), var("x")),
            ("M'", par(var("x"), var("y")), alt(alt(lmg(var("x"), var("y")), lmg(var("y"), var("x"))), cmg(var("x"), var("y")))),
            ("L1", lmg(ZERO, var("x")), ZERO),
            ("L2", lmg(pref(a0, var("x")), var("y")), pref(a0, par(var("x"), var("y")))),
            ("L3", lmg(alt(var("x"), var("y")), var("z")), alt(lmg(var("x"), var("z")), lmg(var("y"), var("z")))),
            ("L4", lmg(lmg(var("x"), var("y")), var("z")), lmg(var("x"), par(var("y"), var("z")))),
            ("L5", lmg(var("x"), ZERO), var("x")),
            ("C1", cmg(ZERO, var("x")), ZERO),
            ("C2", cmg(pref(a0, var("x")), pref(a1, var("y"))), pref(sg_add(a0, a1), par(var("x"), var("y")))),
            ("C4", cmg(alt(var("x"), var("y")), var("z")), alt(cmg(var("x"), var("z")), cmg(var("y"), var("z")))),
            ("C5", cmg(var("x"), var("y")), cmg(var("y"), var("x"))),
            ("C6", cmg(cmg(var("x"), var("y")), var("z")), cmg(var("x"), cmg(var("y"), var("z")))),
            ("C7", cmg(var("x"), lmg(var("y"), var("z"))), lmg(cmg(var("x"), var("y")), var("z"))),
            ("D1", par(ZERO, ZERO), ZERO),
            ("D2", par(ZERO, var("y")), var("y")),
            ("D3", par(var("x"), var("y")), par(var("y"), var("x"))),
            ("D4", lmg(pref(a0, ZERO), var("y")), pref(a0, var("y"))),
        ]
        envs = [
            {"x": ZERO, "y": pref(a0, ZERO), "z": pref(a1, ZERO)},
            {"x": pref(a0, pref(a1, ZERO)), "y": alt(pref(a1, ZERO), pref(a2, ZERO)), "z": pref(a0, ZERO)},
            {"x": par(pref(a0, ZERO), pref(a1, ZERO)), "y": pref(a2, ZERO), "z": ZERO},
        ]
        for name, l, r in axioms:
            for env in envs:
                if not bisim(subst(l, env), subst(r, env), sg_add):
                    raise AssertionError("Axiom failed: " + name)
                ax_checks = ax_checks + 1

    # 2. Lemma 2: base-M injectivity and homomorphism on (m=2, S=4) and (m=3, S=3)
    inj_checked = 0
    for m, s_bound in ((2, 4), (3, 3)):
        M = s_bound + 1
        dim = m + 1
        elems = sg_all_wt_le(dim, s_bound)

        def phi(s, base=M):
            total = s[0]
            for j in range(1, len(s)):
                total = total + s[j] * pow_int(base, j)
            return (total,)

        seen_img = {}
        for s in elems:
            img = phi(s)
            if img in seen_img and seen_img[img] != s:
                raise AssertionError("phi not injective: " + str(s) + " vs " + str(seen_img[img]))
            seen_img[img] = s
            inj_checked = inj_checked + 1
        # Check homomorphism on pairs with wt sum <= s_bound
        for s1 in elems:
            for s2 in elems:
                if sg_wt(s1) + sg_wt(s2) <= s_bound:
                    if phi(sg_add(s1, s2)) != sg_add(phi(s1), phi(s2)):
                        raise AssertionError("phi not homomorphism")

    # 3. Lemma 2: wb monotonicity + bisimulation reflection on A_inf (B={b0}, g1, g2)
    b0 = (1, 0, 0)
    g1 = (0, 1, 0)
    g2 = (0, 0, 1)
    pairs = [
        (par(pref(g1, ZERO), pref(g2, ZERO)), alt(alt(pref(g1, pref(g2, ZERO)), pref(g2, pref(g1, ZERO))), pref(sg_add(g1, g2), ZERO)), True),
        (lmg(pref(b0, pref(g1, ZERO)), pref(g2, ZERO)), pref(b0, par(pref(g1, ZERO), pref(g2, ZERO))), True),
        (cmg(pref(g1, ZERO), pref(g2, ZERO)), pref(sg_add(b0, b0), ZERO), False),
        (par(pref(b0, ZERO), pref(g1, ZERO)), pref(b0, pref(g1, ZERO)), False),
        (cmg(pref(g1, ZERO), pref(g1, ZERO)), pref(g2, ZERO), False),
    ]
    wb_steps = 0
    refl_checks = 0
    for p, q, want in pairs:
        wb_steps = wb_steps + check_wb_monotone(p, sg_add) + check_wb_monotone(q, sg_add)
        S = wb(p) if wb(p) >= wb(q) else wb(q)
        M = S + 1

        def phi_p(s, base=M):
            return (s[0] + s[1] * base + s[2] * base * base,)

        lhs = bisim(p, q, sg_add)
        rhs = bisim(map_actions(p, phi_p), map_actions(q, phi_p), sg_add)
        if lhs != want or rhs != want:
            raise AssertionError("Bisim reflection failed")
        refl_checks = refl_checks + 1

    # 4. Lemma 3: Claim 3a (e(s)|e(s') ~ e(ss')), Claim 3b (L2, C2), Claim 3c (R(sigma(d)) ~ d)
    test_s = [(1, 0, 0), (2, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (0, 1, 1)]
    test_env = {
        "x1": alt(pref((1, 0, 0), ZERO), pref((2, 0, 0), ZERO)),
        "x2": pref((1, 0, 0), pref((2, 0, 0), ZERO)),
    }
    inv_checks = 0
    for s1 in test_s:
        for s2 in test_s:
            l3a = subst(cmg(e_of(s1), e_of(s2)), test_env)
            r3a = subst(e_of(sg_add(s1, s2)), test_env)
            if not bisim(l3a, r3a, sg_add):
                raise AssertionError("Claim 3a failed")
            inv_checks = inv_checks + 1
    p_sam = pref((1, 0, 0), ZERO)
    q_sam = pref((0, 1, 0), ZERO)
    for s1 in ((1, 0, 0), (0, 1, 0), (1, 0, 1)):
        l2_l = inv_r(lmg(pref(s1, p_sam), q_sam))
        l2_r = inv_r(pref(s1, par(p_sam, q_sam)))
        if not bisim(subst(l2_l, test_env), subst(l2_r, test_env), sg_add):
            raise AssertionError("Claim 3b L2 failed")
        inv_checks = inv_checks + 1
        for s2 in ((1, 0, 0), (0, 0, 1), (1, 1, 0)):
            c2_l = inv_r(cmg(pref(s1, p_sam), pref(s2, q_sam)))
            c2_r = inv_r(pref(sg_add(s1, s2), par(p_sam, q_sam)))
            if not bisim(subst(c2_l, test_env), subst(c2_r, test_env), sg_add):
                raise AssertionError("Claim 3b C2 failed")
            inv_checks = inv_checks + 1
    sig = {"x1": pref(g1, ZERO), "x2": pref(g2, ZERO)}
    open_terms = [
        ZERO,
        var("x1"),
        pref(b0, var("x2")),
        par(var("x1"), var("x2")),
        lmg(pref(b0, var("x1")), cmg(var("x1"), var("x2"))),
        alt(cmg(pref((2, 0, 0), var("x1")), var("x2")), lmg(var("x2"), ZERO)),
    ]
    for d in open_terms:
        rd = inv_r(subst(d, sig))
        if not bisim(subst(rd, test_env), subst(d, test_env), sg_add):
            raise AssertionError("Claim 3c failed")
        inv_checks = inv_checks + 1

    # 5. Lemma 4: projection psi: A_inf -> A_1 (b0 -> 1, g1 -> 1, g2 -> 1)
    def psi(s):
        return (s[0] + s[1] + s[2],)

    psi_checks = 0
    for s1 in test_s:
        if psi((s1[0], 0, 0)) != (s1[0],):
            raise AssertionError("psi does not fix A_1")
        for s2 in test_s:
            if psi(sg_add(s1, s2)) != sg_add(psi(s1), psi(s2)):
                raise AssertionError("psi not homomorphism")
            psi_checks = psi_checks + 1

    # 6. Non-free remark: A={a}, gamma(a,a)=a -> x | a0 ~ x holds on all small closed terms
    def g_idem(s1, s2):
        return (1,)

    a_id = (1,)
    small = [ZERO, pref(a_id, ZERO)]
    small2 = list(small)
    for x in small:
        small2.append(pref(a_id, x))
        for y in small:
            small2.append(alt(x, y))
    for p in small2:
        if not bisim(cmg(p, pref(a_id, ZERO)), p, g_idem):
            raise AssertionError("x|a0 ~ x failed on idempotent {a}")
    # Fails in A' = A_inf / {a^2 = a} at x = (0,1).0, while E_A <= E_{A'} is sound:
    def g_quot(s1, s2):
        ea = s1[0] if s1[0] >= s2[0] else s2[0]
        return (ea, s1[1] + s2[1])

    if g_quot((1, 0), (1, 0)) != (1, 0):
        raise AssertionError("A' does not preserve gamma(a,a)=a")
    if bisim(cmg(pref((0, 1), ZERO), pref((1, 0), ZERO)), pref((0, 1), ZERO), g_quot):
        raise AssertionError("x|a0 ~ x should fail in A'")

    print(
        "ALL_CHECKS_PASSED"
        " AST_NODES=" + str(ast_nodes)
        + " AX_CHECKS=" + str(ax_checks)
        + " INJ_CHECKED=" + str(inj_checked)
        + " WB_STEPS=" + str(wb_steps)
        + " REFL_CHECKS=" + str(refl_checks)
        + " INV_CHECKS=" + str(inv_checks)
        + " PSI_CHECKS=" + str(psi_checks)
        + " IDEM_COUNT=" + str(len(small2))
    )


if __name__ == "__main__":
    main()
