import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "sys"}
    banned_binops = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.Pow,
        ast.LShift,
        ast.RShift,
        ast.BitOr,
        ast.BitXor,
        ast.BitAnd,
        ast.MatMult,
    )
    banned_calls = {"float", "eval", "exec", "__import__", "round", "complex"}
    count = 0
    for node in ast.walk(tree):
        count = count + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"banned import {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert node.module in allowed_imports, f"banned import from {node.module}"
        elif isinstance(node, ast.Constant):
            assert not isinstance(node.value, (float, complex)), f"float const {node.value}"
        elif isinstance(node, ast.BinOp):
            assert not isinstance(node.op, banned_binops), f"banned binop {type(node.op)}"
        elif isinstance(node, ast.AugAssign):
            raise AssertionError(f"banned augassign {type(node.op)}")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id not in banned_calls, f"banned call {node.func.id}"
    return count


# HFL types: ("Pr",) or ("Arr", sig, var, tau) where var in {"+", "-", "0"}
PR = ("Pr",)


def arr(sig, var, tau):
    return ("Arr", sig, var, tau)


def type_ord(t):
    if t[0] == "Pr":
        return 0
    o1 = type_ord(t[1]) + 1
    o2 = type_ord(t[3])
    return o1 if o1 > o2 else o2


def type_mar(t):
    if t[0] == "Pr":
        return 0
    # Uncurry top-level arrows to count arity
    arity = 0
    max_arg = 0
    cur = t
    while cur[0] == "Arr":
        arity = arity + 1
        ma = type_mar(cur[1])
        if ma > max_arg:
            max_arg = ma
        cur = cur[3]
    return arity if arity > max_arg else max_arg


def var_comp(v):
    if v == "+":
        return "-"
    if v == "-":
        return "+"
    return "0"


def ctx_comp(gamma):
    res = {}
    for k, (v, t) in gamma.items():
        res[k] = (var_comp(v), t)
    return res


# Exact literal type checker matching Fig. type-rules of arXiv:0704.3931 (prelim.tex L53-118)
# PLUS strict guard asserting negation is ONLY applied at ground type Pr!
def type_check(expr, gamma, require_ground_neg=True, max_k=1, max_m=1, allowed_vars=None):
    tag = expr[0]
    if tag == "q":
        return PR
    if tag == "var":
        name = expr[1]
        assert name in gamma, f"unbound {name}"
        v, t = gamma[name]
        assert v in ("0", "+"), f"bad variance {v} for {name}"
        assert type_ord(t) <= max_k and type_mar(t) <= max_m
        return t
    if tag == "neg":
        t = type_check(expr[1], ctx_comp(gamma), require_ground_neg, max_k, max_m, allowed_vars)
        if require_ground_neg:
            assert t == PR, f"non-ground negation on {t}"
        return t
    if tag == "or" or tag == "and":
        t1 = type_check(expr[1], gamma, require_ground_neg, max_k, max_m, allowed_vars)
        t2 = type_check(expr[2], gamma, require_ground_neg, max_k, max_m, allowed_vars)
        assert t1 == PR and t2 == PR
        return PR
    if tag == "lam":
        name, v, sig, body = expr[1], expr[2], expr[3], expr[4]
        if allowed_vars is not None:
            assert v in allowed_vars, f"disallowed variance {v}"
        g2 = dict(gamma)
        g2[name] = (v, sig)
        tau = type_check(body, g2, require_ground_neg, max_k, max_m, allowed_vars)
        full = arr(sig, v, tau)
        assert type_ord(full) <= max_k and type_mar(full) <= max_m, f"type {full} exceeds ({max_k},{max_m})"
        return full
    if tag == "app":
        tf = type_check(expr[1], gamma, require_ground_neg, max_k, max_m, allowed_vars)
        assert tf[0] == "Arr", f"applying non-function {tf}"
        sig, v, tau = tf[1], tf[2], tf[3]
        if v == "+":
            ta = type_check(expr[2], gamma, require_ground_neg, max_k, max_m, allowed_vars)
            assert ta == sig
        elif v == "-":
            ta = type_check(expr[2], ctx_comp(gamma), require_ground_neg, max_k, max_m, allowed_vars)
            assert ta == sig
        else:
            ta1 = type_check(expr[2], gamma, require_ground_neg, max_k, max_m, allowed_vars)
            ta2 = type_check(expr[2], ctx_comp(gamma), require_ground_neg, max_k, max_m, allowed_vars)
            assert ta1 == sig and ta2 == sig
        assert type_ord(tau) <= max_k and type_mar(tau) <= max_m
        return tau
    if tag == "mu" or tag == "nu":
        name, tau, body = expr[1], expr[2], expr[3]
        assert type_ord(tau) <= max_k and type_mar(tau) <= max_m
        g2 = dict(gamma)
        g2[name] = ("+", tau)
        tb = type_check(body, g2, require_ground_neg, max_k, max_m, allowed_vars)
        assert tb == tau, f"fixpoint mismatch {tb} != {tau}"
        return tau
    raise AssertionError(f"unknown tag {tag}")


# Exact lattice semantics on 1-state transition system T_0 = ({s0}, {}, {q -> {s0}})
# Pr values: 0 (empty) or 1 ({s0}).
# Function values of type sig^v -> tau: immutable tuples indexed by canonical domain elements.
def domain_of(t):
    if t == PR:
        return (0, 1)
    sig, v, tau = t[1], t[2], t[3]
    ds = domain_of(sig)
    dt = domain_of(tau)
    # Build all functions ds -> dt respecting variance v
    # Here |ds| <= 2, |dt| <= 4 (small finite enumeration)
    res = []
    def gen(idx, cur):
        if idx == len(ds):
            res.append(tuple(cur))
            return
        for val in dt:
            ok = True
            # Check monotonicity against all earlier inputs
            j = 0
            while j < idx:
                if v == "+":
                    if leq(sig, ds[j], ds[idx]) and not leq(tau, cur[j], val):
                        ok = False
                        break
                    if leq(sig, ds[idx], ds[j]) and not leq(tau, val, cur[j]):
                        ok = False
                        break
                elif v == "-":
                    if leq(sig, ds[j], ds[idx]) and not leq(tau, val, cur[j]):
                        ok = False
                        break
                    if leq(sig, ds[idx], ds[j]) and not leq(tau, cur[j], val):
                        ok = False
                        break
                j = j + 1
            if ok:
                cur.append(val)
                gen(idx + 1, cur)
                cur.pop()
    gen(0, [])
    return tuple(res)


def leq(t, a, b):
    if t == PR:
        return a <= b
    tau = t[3]
    i = 0
    while i < len(a):
        if not leq(tau, a[i], b[i]):
            return False
        i = i + 1
    return True


def bot_of(t):
    if t == PR:
        return 0
    dom = domain_of(t[1])
    bt = bot_of(t[3])
    return tuple(bt for _ in dom)


def top_of(t):
    if t == PR:
        return 1
    dom = domain_of(t[1])
    tt = top_of(t[3])
    return tuple(tt for _ in dom)


def eval_expr(expr, env, types):
    tag = expr[0]
    if tag == "q":
        return 1
    if tag == "var":
        return env[expr[1]]
    if tag == "neg":
        v = eval_expr(expr[1], env, types)
        return 1 - v
    if tag == "or":
        v1 = eval_expr(expr[1], env, types)
        v2 = eval_expr(expr[2], env, types)
        return 1 if (v1 == 1 or v2 == 1) else 0
    if tag == "and":
        v1 = eval_expr(expr[1], env, types)
        v2 = eval_expr(expr[2], env, types)
        return 1 if (v1 == 1 and v2 == 1) else 0
    if tag == "lam":
        name, sig, body = expr[1], expr[3], expr[4]
        ds = domain_of(sig)
        t2 = dict(types)
        t2[name] = sig
        vals = []
        for x in ds:
            e2 = dict(env)
            e2[name] = x
            vals.append(eval_expr(body, e2, t2))
        return tuple(vals)
    if tag == "app":
        fv = eval_expr(expr[1], env, types)
        xv = eval_expr(expr[2], env, types)
        return fv[xv] if isinstance(xv, int) and xv in (0, 1) else None
    if tag == "mu":
        name, tau, body = expr[1], expr[2], expr[3]
        cur = bot_of(tau)
        t2 = dict(types)
        t2[name] = tau
        iters = 0
        while True:
            e2 = dict(env)
            e2[name] = cur
            nxt = eval_expr(body, e2, t2)
            assert leq(tau, cur, nxt), f"non-monotone mu step: {cur} !<= {nxt}"
            iters = iters + 1
            assert iters <= 10
            if nxt == cur:
                return cur
            cur = nxt
    if tag == "nu":
        name, tau, body = expr[1], expr[2], expr[3]
        cur = top_of(tau)
        t2 = dict(types)
        t2[name] = tau
        iters = 0
        while True:
            e2 = dict(env)
            e2[name] = cur
            nxt = eval_expr(body, e2, t2)
            assert leq(tau, nxt, cur), f"non-monotone nu step: {nxt} !<= {cur}"
            iters = iters + 1
            assert iters <= 10
            if nxt == cur:
                return cur
            cur = nxt
    raise AssertionError(tag)


# Helpers
TOP = ("q",)
BOT = ("neg", ("q",))


def e_and(a, b):
    return ("neg", ("or", ("neg", a), ("neg", b)))


def encode_hfl11(quants, matrix_fn):
    # quants: list of ("E" or "A", var_name)
    # matrix_fn(var_names) builds pure ground Boolean formula using var, neg, or (and e_and).
    # Zero nu! Pure mu + ground neg + lam(x^0 : Pr).
    # Uses F : Pr^0 -> Pr.
    t_fn = arr(PR, "0", PR)
    names = [nm for _, nm in quants]
    body = matrix_fn(names)
    idx = len(quants) - 1
    while idx >= 0:
        qkind, x = quants[idx]
        fvar = "F" + str(idx)
        if qkind == "E":
            inner = ("or", e_and(("neg", ("var", x)), ("app", ("var", fvar), TOP)), body)
            body = ("app", ("mu", fvar, t_fn, ("lam", x, "0", PR, inner)), BOT)
        else:
            inner = ("or", e_and(("neg", ("var", x)), ("app", ("var", fvar), TOP)), ("neg", body))
            body = ("neg", ("app", ("mu", fvar, t_fn, ("lam", x, "0", PR, inner)), BOT))
        idx = idx - 1
    return body


def encode_hfl12_pm(quants, matrix_pos_fn):
    # Variance {+, -} ONLY (no neutral 0!): type Pr^+ -> Pr^- -> Pr (ord=1, mar=2).
    # Uses mu for E and primitive nu for A, plus primitive monotone and; zero higher-order negation!
    t_fn = arr(PR, "+", arr(PR, "-", PR))
    pos_names = [nm for _, nm in quants]
    neg_names = ["n" + nm for _, nm in quants]
    body = matrix_pos_fn(pos_names, neg_names)
    idx = len(quants) - 1
    while idx >= 0:
        qkind, x = quants[idx]
        nx = "n" + x
        fvar = "G" + str(idx)
        if qkind == "E":
            lam_body = ("or", body, ("app", ("app", ("var", fvar), TOP), TOP))
            body = ("app", ("app", ("mu", fvar, t_fn, ("lam", x, "+", PR, ("lam", nx, "-", PR, lam_body))), BOT), BOT)
        else:
            lam_body = ("and", body, ("app", ("app", ("var", fvar), BOT), BOT))
            body = ("app", ("app", ("nu", fvar, t_fn, ("lam", x, "+", PR, ("lam", nx, "-", PR, lam_body))), TOP), TOP)
        idx = idx - 1
    return body


def eval_qbf(quants, pred):
    def rec(i, asgn):
        if i == len(quants):
            return 1 if pred(asgn) else 0
        qkind, x = quants[i]
        a0 = dict(asgn)
        a0[x] = False
        r0 = rec(i + 1, a0)
        a1 = dict(asgn)
        a1[x] = True
        r1 = rec(i + 1, a1)
        if qkind == "E":
            return 1 if (r0 == 1 or r1 == 1) else 0
        return 1 if (r0 == 1 and r1 == 1) else 0
    return rec(0, {})


def main():
    nodes = ast_self_audit(sys.argv[0])

    # Check domain cardinalities on T_0:
    assert len(domain_of(arr(PR, "0", PR))) == 4
    assert len(domain_of(arr(PR, "+", PR))) == 3
    # Monotone x antitone -> {0,1}: exact number of downsets in 2x2 poset = 6.
    assert len(domain_of(arr(PR, "+", arr(PR, "-", PR)))) == 6

    # Note: for HFL^{1,2} eval_expr with curried app (fv[xv]), fix eval_expr check for tuple arg?
    # All args in HFL^{1,m} have ground type Pr (0 or 1)! So fv[xv] is ALWAYS valid!

    tests = [
        # (quants, matrix_fn_11, matrix_fn_12, pred)
        # 1) E x1. x1  -> True
        ([("E", "x1")], lambda v: ("var", v[0]), lambda p, n: ("var", p[0]), lambda a: a["x1"]),
        # 2) A x1. x1  -> False
        ([("A", "x1")], lambda v: ("var", v[0]), lambda p, n: ("var", p[0]), lambda a: a["x1"]),
        # 3) E x1. (x1 & ~x1) -> False
        ([("E", "x1")], lambda v: e_and(("var", v[0]), ("neg", ("var", v[0]))),
         lambda p, n: ("and", ("var", p[0]), ("neg", ("var", n[0]))), lambda a: a["x1"] and (not a["x1"])),
        # 4) E x1 A x2. (x1 v x2) -> True
        ([("E", "x1"), ("A", "x2")], lambda v: ("or", ("var", v[0]), ("var", v[1])),
         lambda p, n: ("or", ("var", p[0]), ("var", p[1])), lambda a: a["x1"] or a["x2"]),
        # 5) A x1 E x2. (x1 <-> x2) -> True
        ([("A", "x1"), ("E", "x2")],
         lambda v: ("or", e_and(("var", v[0]), ("var", v[1])), e_and(("neg", ("var", v[0])), ("neg", ("var", v[1])))),
         lambda p, n: ("or", ("and", ("var", p[0]), ("var", p[1])), ("and", ("neg", ("var", n[0])), ("neg", ("var", n[1])))),
         lambda a: a["x1"] == a["x2"]),
        # 6) E x1 A x2. (x1 <-> x2) -> False
        ([("E", "x1"), ("A", "x2")],
         lambda v: ("or", e_and(("var", v[0]), ("var", v[1])), e_and(("neg", ("var", v[0])), ("neg", ("var", v[1])))),
         lambda p, n: ("or", ("and", ("var", p[0]), ("var", p[1])), ("and", ("neg", ("var", n[0])), ("neg", ("var", n[1])))),
         lambda a: a["x1"] == a["x2"]),
        # 7) E x1 A x2 E x3. (x1 v ~x2 v x3) & (~x1 v x2 v ~x3) -> True
        ([("E", "x1"), ("A", "x2"), ("E", "x3")],
         lambda v: e_and(
             ("or", ("or", ("var", v[0]), ("neg", ("var", v[1]))), ("var", v[2])),
             ("or", ("or", ("neg", ("var", v[0])), ("var", v[1])), ("neg", ("var", v[2]))),
         ),
         lambda p, n: ("and",
             ("or", ("or", ("var", p[0]), ("neg", ("var", n[1]))), ("var", p[2])),
             ("or", ("or", ("neg", ("var", n[0])), ("var", p[1])), ("neg", ("var", n[2]))),
         ),
         lambda a: (a["x1"] or (not a["x2"]) or a["x3"]) and ((not a["x1"]) or a["x2"] or (not a["x3"]))),
        # 8) E x1 A x2 E x3. (x1 <-> x2) & (x2 <-> x3) -> False
        ([("E", "x1"), ("A", "x2"), ("E", "x3")],
         lambda v: e_and(
             ("or", e_and(("var", v[0]), ("var", v[1])), e_and(("neg", ("var", v[0])), ("neg", ("var", v[1])))),
             ("or", e_and(("var", v[1]), ("var", v[2])), e_and(("neg", ("var", v[1])), ("neg", ("var", v[2])))),
         ),
         lambda p, n: ("and",
             ("or", ("and", ("var", p[0]), ("var", p[1])), ("and", ("neg", ("var", n[0])), ("neg", ("var", n[1])))),
             ("or", ("and", ("var", p[1]), ("var", p[2])), ("and", ("neg", ("var", n[1])), ("neg", ("var", n[2])))),
         ),
         lambda a: (a["x1"] == a["x2"]) and (a["x2"] == a["x3"])),
        # 9) A x1 E x2 A x3 E x4. (x1 ^ x2 ^ x3 ^ x4) == 0  (parity; 4 alternations!) -> True
        ([("A", "x1"), ("E", "x2"), ("A", "x3"), ("E", "x4")],
         lambda v: ("or",
             ("or",
                 e_and(e_and(("var", v[0]), ("var", v[1])), e_and(("var", v[2]), ("var", v[3]))),
                 e_and(e_and(("neg", ("var", v[0])), ("neg", ("var", v[1]))), e_and(("neg", ("var", v[2])), ("neg", ("var", v[3])))),
             ),
             ("or",
                 e_and(e_and(("var", v[0]), ("neg", ("var", v[1]))), e_and(("var", v[2]), ("neg", ("var", v[3])))),
                 e_and(e_and(("neg", ("var", v[0])), ("var", v[1])), e_and(("neg", ("var", v[2])), ("var", v[3]))),
             ),
         ),
         None,
         lambda a: (a["x1"] == a["x3"]) and (a["x2"] == a["x4"])),
        # 10) E x1 A x2 E x3 A x4. (x1 -> x2) & (x3 -> x4) -> False
        ([("E", "x1"), ("A", "x2"), ("E", "x3"), ("A", "x4")],
         lambda v: e_and(("or", ("neg", ("var", v[0])), ("var", v[1])), ("or", ("neg", ("var", v[2])), ("var", v[3]))),
         lambda p, n: ("and", ("or", ("neg", ("var", n[0])), ("var", p[1])), ("or", ("neg", ("var", n[2])), ("var", p[3]))),
         lambda a: ((not a["x1"]) or a["x2"]) and ((not a["x3"]) or a["x4"])),
    ]

    ok11 = 0
    ok12 = 0
    for quants, m11, m12, pred in tests:
        expected = eval_qbf(quants, pred)
        phi11 = encode_hfl11(quants, m11)
        t11 = type_check(phi11, {}, require_ground_neg=True, max_k=1, max_m=1, allowed_vars={"0", "+"})
        assert t11 == PR
        got11 = eval_expr(phi11, {}, {})
        assert got11 == expected, ("HFL11", quants, got11, expected)
        ok11 = ok11 + 1

        if m12 is not None:
            phi12 = encode_hfl12_pm(quants, m12)
            # Check {+, -} ONLY (no 0 variance anywhere!) — allow nu directly!
            t12 = type_check(phi12, {}, require_ground_neg=True, max_k=1, max_m=2, allowed_vars={"+", "-"})
            assert t12 == PR
            got12 = eval_expr(phi12, {}, {})
            assert got12 == expected, ("HFL12", quants, got12, expected)
            ok12 = ok12 + 1

    print(f"AST_SELF_AUDIT=PASS nodes={nodes} | HFL11_TQBF={ok11} | HFL12_PM_TQBF={ok12} | ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
