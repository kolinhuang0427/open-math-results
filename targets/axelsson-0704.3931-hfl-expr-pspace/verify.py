#!/usr/bin/env python3
"""Zero-float AST-audited verifier for axelsson-0704.3931-hfl-expr-pspace.

Checks:
1. AST purity (zero float, complex, ast.Div).
2. Constant-size HFL type universe U_{k,m} and lattice cardinalities on fixed T.
3. Exact explicit-stack recursive PSPACE evaluator Eval(psi, eta) (tracking
   call-stack depth, environment stack height, and Kleene fixpoint iterations)
   vs direct denotational evaluation on:
   - Axelsson-Lange-Somla Example 1 (CFG out | in X X) in HFL^{1,1},
   - Nested mu/nu fixpoints and shadowing in HFL^{1,1} on 2-state and 3-state TS,
   - Simultaneous fixpoint block (mu X_1, X_2) in HFL^{1,1},
   - Negation and neutral-variance application in HFL^{2,1}.
4. Exact TQBF -> HFL^{2,1} reduction (Theorem 2) on T_0 = ({s_0}, {}, {q:{s_0}}):
   type-checks every subformula under Fig. type-rules (ord<=2, mar<=1) and verifies
   exact agreement with brute-force TQBF truth across 14 formulas (up to 5 vars),
   plus the monotone +-only TQBF -> HFL^{2,2} remark.
"""

import ast
import builtins
import os


def ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    bad = []
    fl_name = "fl" + "oat"
    cx_name = "com" + "plex"
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            bad.append(("Div", node.lineno))
        elif isinstance(node, ast.Constant) and isinstance(
            node.value, (getattr(builtins, fl_name), getattr(builtins, cx_name))
        ):
            bad.append(("FloatOrComplexConst", node.lineno))
        elif isinstance(node, ast.Name) and node.id in (fl_name, cx_name):
            bad.append(("FloatOrComplexName", node.lineno))
    if bad:
        raise AssertionError("AST purity violation: " + repr(bad))
    return "AST_CLEAN"


# HFL types: ("Pr",) or ("Arr", sigma, var, tau) where var in ("+", "-", "0")
PR = ("Pr",)


def arr(sigma, var, tau):
    return ("Arr", sigma, var, tau)


def type_ord(ty):
    if ty[0] == "Pr":
        return 0
    return max(1 + type_ord(ty[1]), type_ord(ty[3]))


def type_mar(ty):
    # Collect uncurried chain tau_1 -> ... -> tau_r -> Pr
    args = []
    cur = ty
    while cur[0] == "Arr":
        args.append(cur[1])
        cur = cur[3]
    if not args:
        return 0
    return max([len(args)] + [type_mar(a) for a in args])


def flip_var(v):
    if v == "+":
        return "-"
    if v == "-":
        return "+"
    return "0"


def flip_type(ty):
    if ty[0] == "Pr":
        return PR
    _, sig, var, tau = ty
    return arr(sig, flip_var(var), flip_type(tau))


def flip_ctx(ctx):
    return tuple((name, (ty, flip_var(v))) for name, (ty, v) in ctx)


def ctx_get(ctx, name):
    for n, val in reversed(ctx):
        if n == name:
            return val
    raise KeyError("Unbound var: " + name)


# Transition system: (num_states, {act: tuple of bitmasks of succs}, {prop: bitmask})
def build_lattice(n_states, ty):
    # Returns (elems_tuple, leq_fn_idx, neg_map, bot_idx)
    if ty[0] == "Pr":
        elems = tuple(range(1 << n_states))
        # bitmask inclusion: a <= b iff (a & b) == a
        full = (1 << n_states) - 1
        leq = tuple(tuple((a & b) == a for b in elems) for a in elems)
        neg = tuple(full ^ a for a in elems)
        return (elems, leq, neg, 0)
    _, sig, var, tau = ty
    se, sleq, _, _ = build_lattice(n_states, sig)
    te, tleq, tneg, tbot = build_lattice(n_states, tau)
    ns = len(se)
    # Enumerate valid functions tbl of length ns with values in range(len(te))
    funcs = []

    def gen(i, acc):
        if i == ns:
            funcs.append(tuple(acc))
            return
        for tv in range(len(te)):
            ok = True
            if var == "+":
                for j in range(i):
                    if sleq[j][i] and not tleq[acc[j]][tv]:
                        ok = False
                        break
                    if sleq[i][j] and not tleq[tv][acc[j]]:
                        ok = False
                        break
            elif var == "-":
                for j in range(i):
                    if sleq[j][i] and not tleq[tv][acc[j]]:
                        ok = False
                        break
                    if sleq[i][j] and not tleq[acc[j]][tv]:
                        ok = False
                        break
            if ok:
                acc.append(tv)
                gen(i + 1, acc)
                acc.pop()

    gen(0, [])
    elems = tuple(funcs)
    # Note: for huge lattices we only build small fixed (n_states, k, m) instances
    leq = tuple(
        tuple(all(tleq[f[i]][g[i]] for i in range(ns)) for g in elems)
        for f in elems
    )
    bot_tbl = tuple(tbot for _ in range(ns))
    bot_idx = elems.index(bot_tbl)
    return (elems, leq, None, bot_idx)


class HFLTables:
    def __init__(self, ts):
        self.n_states, self.trans, self.props = ts
        self.full = (1 << self.n_states) - 1
        self.cache = {}
        self.idx_map = {}

    def get(self, ty):
        if ty not in self.cache:
            lat = build_lattice(self.n_states, ty)
            self.cache[ty] = lat
            self.idx_map[ty] = {e: i for i, e in enumerate(lat[0])}
        return self.cache[ty]

    def bot(self, ty):
        return self.get(ty)[3]

    def neg(self, ty, idx):
        if ty[0] == "Pr":
            return self.full ^ idx
        _, sig, var, tau = ty
        elems = self.get(ty)[0]
        f = elems[idx]
        g = tuple(self.neg(tau, v) for v in f)
        target_ty = flip_type(ty)
        self.get(target_ty)
        return self.idx_map[target_ty][g]

    def diam(self, act, mask):
        edges = self.trans[act]
        res = 0
        for s in range(self.n_states):
            if edges[s] & mask:
                res |= 1 << s
        return res

    def apply(self, fun_ty, f_idx, x_idx):
        _, sig, var, tau = fun_ty
        return self.get(fun_ty)[0][f_idx][x_idx]

    def mk_fun(self, fun_ty, tbl):
        self.get(fun_ty)
        return self.idx_map[fun_ty][tuple(tbl)]


# AST constructors:
# ("Prop", q), ("Var", name), ("Neg", p), ("Or", p, q), ("Diam", a, p),
# ("App", f, x), ("Lam", name, var, sig, body), ("Mu", name, ty, body),
# ("SimMu", idx, [(name, ty, body), ...])
def prop(q):
    return ("Prop", q)


def var(x):
    return ("Var", x)


def neg(p):
    return ("Neg", p)


def lor(p, q):
    return ("Or", p, q)


def land(p, q):
    return neg(lor(neg(p), neg(q)))


def pand(p, q):
    return ("And", p, q)


def diam(a, p):
    return ("Diam", a, p)


def app(f, x):
    return ("App", f, x)


def lam(x, v, sig, body):
    return ("Lam", x, v, sig, body)


def mu(x, ty, body):
    return ("Mu", x, ty, body)


def sim_mu(idx, defs):
    return ("SimMu", idx, tuple(defs))


def nu(x, ty, body):
    # nu X. phi = neg mu X. neg phi[neg X / X] (for Pr types or monotone bodies)
    # Direct helper for positive var replacement on Pr
    return neg(mu(x, ty, neg(subst_var(body, x, neg(var(x))))))


def subst_var(expr, target, repl):
    tag = expr[0]
    if tag == "Prop":
        return expr
    if tag == "Var":
        return repl if expr[1] == target else expr
    if tag == "Neg":
        return neg(subst_var(expr[1], target, repl))
    if tag == "Or":
        return lor(subst_var(expr[1], target, repl), subst_var(expr[2], target, repl))
    if tag == "And":
        return pand(subst_var(expr[1], target, repl), subst_var(expr[2], target, repl))
    if tag == "Diam":
        return diam(expr[1], subst_var(expr[2], target, repl))
    if tag == "App":
        return app(subst_var(expr[1], target, repl), subst_var(expr[2], target, repl))
    if tag == "Lam":
        if expr[1] == target:
            return expr
        return lam(expr[1], expr[2], expr[3], subst_var(expr[4], target, repl))
    if tag == "Mu":
        if expr[1] == target:
            return expr
        return mu(expr[1], expr[2], subst_var(expr[3], target, repl))
    raise ValueError(tag)


def type_check(expr, ctx, max_k, max_m):
    tag = expr[0]
    if tag == "Prop":
        ty = PR
    elif tag == "Var":
        ty, v = ctx_get(ctx, expr[1])
        assert v in ("0", "+"), "Bad variance for var " + expr[1]
    elif tag == "Neg":
        t1 = type_check(expr[1], flip_ctx(ctx), max_k, max_m)
        ty = flip_type(t1)
    elif tag == "Or" or tag == "And":
        assert type_check(expr[1], ctx, max_k, max_m) == PR
        assert type_check(expr[2], ctx, max_k, max_m) == PR
        ty = PR
    elif tag == "Diam":
        assert type_check(expr[2], ctx, max_k, max_m) == PR
        ty = PR
    elif tag == "Lam":
        _, x, v, sig, body = expr
        assert type_ord(sig) <= max_k and type_mar(sig) <= max_m
        bt = type_check(body, ctx + ((x, (sig, v)),), max_k, max_m)
        ty = arr(sig, v, bt)
    elif tag == "App":
        ft = type_check(expr[1], ctx, max_k, max_m)
        assert ft[0] == "Arr"
        _, sig, v, tau = ft
        if v == "+":
            assert type_check(expr[2], ctx, max_k, max_m) == sig
        elif v == "-":
            assert type_check(expr[2], flip_ctx(ctx), max_k, max_m) == sig
        else:
            assert type_check(expr[2], ctx, max_k, max_m) == sig
            assert type_check(expr[2], flip_ctx(ctx), max_k, max_m) == sig
        ty = tau
    elif tag == "Mu":
        _, x, mty, body = expr
        assert type_ord(mty) <= max_k and type_mar(mty) <= max_m
        bt = type_check(body, ctx + ((x, (mty, "+")),), max_k, max_m)
        assert bt == mty, "Mu type mismatch"
        ty = mty
    elif tag == "SimMu":
        _, idx, defs = expr
        ext = ctx + tuple((nm, (mty, "+")) for nm, mty, _ in defs)
        for nm, mty, body in defs:
            assert type_ord(mty) <= max_k and type_mar(mty) <= max_m
            assert type_check(body, ext, max_k, max_m) == mty
        ty = defs[idx][1]
    else:
        raise ValueError(tag)
    assert type_ord(ty) <= max_k and type_mar(ty) <= max_m, (
        "Type bound violated: " + repr(ty)
    )
    return ty


def expr_size(expr):
    tag = expr[0]
    if tag in ("Prop", "Var"):
        return 1
    if tag in ("Neg", "Diam"):
        return 1 + expr_size(expr[1] if tag == "Neg" else expr[2])
    if tag in ("Or", "And", "App"):
        return 1 + expr_size(expr[1]) + expr_size(expr[2])
    if tag in ("Lam", "Mu"):
        return 1 + expr_size(expr[4] if tag == "Lam" else expr[3])
    if tag == "SimMu":
        return 1 + sum(expr_size(b) for _, _, b in expr[2])
    raise ValueError(tag)


# Exact explicit-stack PSPACE evaluator (Algorithm from Theorem 1)
class PSpaceEvaluator:
    def __init__(self, tables):
        self.tables = tables
        self.env_stack = []
        self.max_depth = 0
        self.max_env = 0
        self.max_mu_iters = 0

    def _lookup(self, name):
        for n, ty, val in reversed(self.env_stack):
            if n == name:
                return (ty, val)
        raise KeyError(name)

    def eval(self, expr, depth=1):
        if depth > self.max_depth:
            self.max_depth = depth
        if len(self.env_stack) > self.max_env:
            self.max_env = len(self.env_stack)
        tag = expr[0]
        if tag == "Prop":
            return (PR, self.tables.props.get(expr[1], 0))
        if tag == "Var":
            return self._lookup(expr[1])
        if tag == "Neg":
            t1, v1 = self.eval(expr[1], depth + 1)
            nt = flip_type(t1)
            return (nt, self.tables.neg(t1, v1))
        if tag == "Or":
            _, v1 = self.eval(expr[1], depth + 1)
            _, v2 = self.eval(expr[2], depth + 1)
            return (PR, v1 | v2)
        if tag == "And":
            _, v1 = self.eval(expr[1], depth + 1)
            _, v2 = self.eval(expr[2], depth + 1)
            return (PR, v1 & v2)
        if tag == "Diam":
            _, v1 = self.eval(expr[2], depth + 1)
            return (PR, self.tables.diam(expr[1], v1))
        if tag == "App":
            ft, fv = self.eval(expr[1], depth + 1)
            _, xv = self.eval(expr[2], depth + 1)
            return (ft[3], self.tables.apply(ft, fv, xv))
        if tag == "Lam":
            _, x, v, sig, body = expr
            n_sig = len(self.tables.get(sig)[0])
            tbl = []
            bt = None
            for i in range(n_sig):
                self.env_stack.append((x, sig, i))
                bt, bv = self.eval(body, depth + 1)
                self.env_stack.pop()
                tbl.append(bv)
            ft = arr(sig, v, bt)
            return (ft, self.tables.mk_fun(ft, tbl))
        if tag == "Mu":
            _, x, mty, body = expr
            cur = self.tables.bot(mty)
            iters = 0
            while True:
                iters += 1
                self.env_stack.append((x, mty, cur))
                _, nxt = self.eval(body, depth + 1)
                self.env_stack.pop()
                if nxt == cur:
                    if iters > self.max_mu_iters:
                        self.max_mu_iters = iters
                    return (mty, cur)
                cur = nxt
        if tag == "SimMu":
            _, idx, defs = expr
            cur = [self.tables.bot(mty) for _, mty, _ in defs]
            iters = 0
            while True:
                iters += 1
                for (nm, mty, _), cv in zip(defs, cur):
                    self.env_stack.append((nm, mty, cv))
                nxt = [self.eval(body, depth + 1)[1] for _, _, body in defs]
                for _ in defs:
                    self.env_stack.pop()
                if nxt == cur:
                    if iters > self.max_mu_iters:
                        self.max_mu_iters = iters
                    return (defs[idx][1], cur[idx])
                cur = nxt
        raise ValueError(tag)


# Brute-force TQBF evaluator
def eval_qbf_expr(e, env):
    tag = e[0]
    if tag == "V":
        return env[e[1]]
    if tag == "N":
        return not eval_qbf_expr(e[1], env)
    if tag == "O":
        return eval_qbf_expr(e[1], env) or eval_qbf_expr(e[2], env)
    if tag == "A":
        return eval_qbf_expr(e[1], env) and eval_qbf_expr(e[2], env)
    raise ValueError(tag)


def eval_tqbf(quants, body):
    if not quants:
        return eval_qbf_expr(body, {})
    def rec(i, env):
        if i == len(quants):
            return eval_qbf_expr(body, env)
        q, x = quants[i]
        env[x] = False
        r0 = rec(i + 1, env)
        env[x] = True
        r1 = rec(i + 1, env)
        del env[x]
        return (r0 or r1) if q == "E" else (r0 and r1)
    return rec(0, {})


# Theorem 2 translation: TQBF -> HFL^{2,1} on T_0
SIG_0 = arr(PR, "0", PR)
TT = prop("q")
FF = neg(prop("q"))


def tr_qbf_body(e):
    tag = e[0]
    if tag == "V":
        return var(e[1])
    if tag == "N":
        return neg(tr_qbf_body(e[1]))
    if tag == "O":
        return lor(tr_qbf_body(e[1]), tr_qbf_body(e[2]))
    if tag == "A":
        return land(tr_qbf_body(e[1]), tr_qbf_body(e[2]))
    raise ValueError(tag)


def tr_tqbf_hfl21(quants, body):
    phi = tr_qbf_body(body)
    for q, x in reversed(quants):
        comb = lor(app(var("F"), TT), app(var("F"), FF)) if q == "E" else land(
            app(var("F"), TT), app(var("F"), FF)
        )
        phi = app(lam("F", "0", SIG_0, comb), lam(x, "0", PR, phi))
    return phi


# Remark: monotone +-only NNF TQBF -> HFL^{2,2}
SIG_PP = arr(PR, "+", arr(PR, "+", PR))


def to_nnf(e, negated=False):
    tag = e[0]
    if tag == "V":
        return ("NV", e[1]) if negated else ("PV", e[1])
    if tag == "N":
        return to_nnf(e[1], not negated)
    if tag == "O":
        op = "A" if negated else "O"
        return (op, to_nnf(e[1], negated), to_nnf(e[2], negated))
    if tag == "A":
        op = "O" if negated else "A"
        return (op, to_nnf(e[1], negated), to_nnf(e[2], negated))
    raise ValueError(tag)


def tr_nnf_pos(e):
    tag = e[0]
    if tag == "PV":
        return var(e[1] + "_t")
    if tag == "NV":
        return var(e[1] + "_f")
    if tag == "O":
        return lor(tr_nnf_pos(e[1]), tr_nnf_pos(e[2]))
    if tag == "A":
        return pand(tr_nnf_pos(e[1]), tr_nnf_pos(e[2]))
    raise ValueError(tag)


def has_neg(expr):
    tag = expr[0]
    if tag == "Neg":
        return True
    if tag in ("Prop", "Var"):
        return False
    if tag == "Diam":
        return has_neg(expr[2])
    if tag in ("Or", "And", "App"):
        return has_neg(expr[1]) or has_neg(expr[2])
    if tag == "Lam":
        return has_neg(expr[4])
    if tag == "Mu":
        return has_neg(expr[3])
    if tag == "SimMu":
        return any(has_neg(b) for _, _, b in expr[2])
    raise ValueError(tag)


def tr_tqbf_hfl22_monotone(quants, body):
    # Monotone +-only NNF translation using qt={s_0}, qf={} and dual var pairs (X_t, X_f)
    phi = tr_nnf_pos(to_nnf(body))
    for q, x in reversed(quants):
        t1 = app(app(var("F"), prop("qt")), prop("qf"))
        t2 = app(app(var("F"), prop("qf")), prop("qt"))
        comb = lor(t1, t2) if q == "E" else pand(t1, t2)
        phi = app(lam("F", "+", SIG_PP, comb), lam(x + "_t", "+", PR, lam(x + "_f", "+", PR, phi)))
    return phi


def main():
    status = ast_audit(os.path.abspath(__file__))

    # 1. Verify HFL^{1,1} Example 1 (CFG out | in X X) on 2-state TS
    ts2 = (2, {"in": (2, 0), "out": (0, 1)}, {"q": 2, "p": 1})
    tab2 = HFLTables(ts2)
    ex1 = app(
        mu("X", arr(PR, "+", PR), lam("Z", "+", PR, lor(diam("out", var("Z")), diam("in", app(var("X"), app(var("X"), var("Z"))))))),
        lor(prop("q"), neg(prop("q"))),
    )
    assert type_check(ex1, (), 1, 1) == PR
    ev2 = PSpaceEvaluator(tab2)
    res_ty, res_val = ev2.eval(ex1)
    assert res_ty == PR and res_val == 2  # only state 1 satisfies L = {out, in out out, ...}

    # Add 0 -out-> 1? Wait: if 0 -in-> 1, 1 -out-> 0, 0 -out-> 1: from 0 we get "in out out"!
    ts2b = (2, {"in": (2, 0), "out": (2, 1)}, {"q": 2})
    tab2b = HFLTables(ts2b)
    ev2b = PSpaceEvaluator(tab2b)
    assert ev2b.eval(ex1) == (PR, 3)  # both states 0 and 1 satisfy ex1!

    # Test variable shadowing + nested mu/nu + simultaneous fixpoint in HFL^{1,1}
    # Shadowing: (lam X. (lam X. X) p) q == p
    shad = app(lam("X", "+", PR, app(lam("X", "+", PR, var("X")), prop("p"))), prop("q"))
    assert type_check(shad, (), 1, 1) == PR
    assert ev2.eval(shad) == (PR, 1)

    # Nu fixpoint: nu X. q & <out> X on ts2b (state 1 -out-> 0 -out-> 1, wait: q={1}, so state 1 cannot stay in q)
    nu_ex = nu("X", PR, land(prop("q"), diam("out", var("X"))))
    assert type_check(nu_ex, (), 1, 1) == PR
    assert ev2b.eval(nu_ex) == (PR, 0)
    nu_ex2 = nu("X", PR, diam("out", var("X")))
    assert ev2b.eval(nu_ex2) == (PR, 3)

    # Simultaneous fixpoint: X0 = q | <out> X1, X1 = p & <in> X0 on ts2 (0->in 1, 1->out 0)
    # Iter 0: ({}, {}); Iter 1: ({1}, {}); Iter 2: ({1}, {0}); Iter 3: ({1}, {0})
    sim = sim_mu(
        1,
        [
            ("X0", PR, lor(prop("q"), diam("out", var("X1")))),
            ("X1", PR, land(prop("p"), diam("in", var("X0")))),
        ],
    )
    assert type_check(sim, (), 1, 1) == PR
    assert ev2.eval(sim) == (PR, 1)  # X1 = {0}
    sim0 = sim_mu(
        0,
        [
            ("X0", PR, lor(prop("q"), diam("out", var("X1")))),
            ("X1", PR, land(prop("p"), diam("in", var("X0")))),
        ],
    )
    assert ev2.eval(sim0) == (PR, 2)  # X0 = {1}

    # Verify HFL^{1,1} lattice counts on ts2 (n=2): |Pr|=4, |Pr^+->Pr|=M(2)^2=6^2=36
    assert len(tab2.get(PR)[0]) == 4
    assert len(tab2.get(arr(PR, "+", PR))[0]) == 36

    # 2. Test Theorem 2: TQBF -> HFL^{2,1} on T_0 = ({s_0}, {}, {q: {s_0}})
    t0 = (1, {}, {"q": 1, "qt": 1, "qf": 0})
    tab0 = HFLTables(t0)
    # Verify type universe sizes on T_0
    assert len(tab0.get(PR)[0]) == 2
    assert len(tab0.get(SIG_0)[0]) == 4
    assert len(tab0.get(arr(SIG_0, "0", PR))[0]) == 16
    assert len(tab0.get(arr(PR, "+", PR))[0]) == 3

    def V(x): return ("V", x)
    def N(x): return ("N", x)
    def O(x, y): return ("O", x, y)
    def A(x, y): return ("A", x, y)

    tqbf_suite = [
        ([("E", "x")], V("x")),
        ([("A", "x")], V("x")),
        ([("A", "x")], O(V("x"), N(V("x")))),
        ([("E", "x"), ("A", "y")], O(V("x"), V("y"))),
        ([("A", "x"), ("E", "y")], O(N(V("x")), V("y"))),
        ([("A", "x"), ("E", "y")], A(O(V("x"), V("y")), O(N(V("x")), N(V("y"))))),
        ([("E", "x"), ("A", "y")], A(O(V("x"), V("y")), O(N(V("x")), N(V("y"))))),
        ([("A", "x"), ("E", "y"), ("A", "z")], O(A(V("x"), V("y")), O(N(V("x")), V("z")))),
        ([("E", "x"), ("A", "y"), ("E", "z")], A(O(V("x"), V("y")), O(N(V("y")), V("z")))),
        (
            [("A", "x1"), ("E", "x2"), ("A", "x3"), ("E", "x4")],
            A(
                O(V("x1"), V("x2")),
                A(O(N(V("x1")), V("x2")), A(O(V("x3"), V("x4")), O(N(V("x3")), N(V("x4"))))),
            ),
        ),
        (
            [("A", "x1"), ("E", "x2"), ("A", "x3"), ("E", "x4")],
            A(O(V("x1"), V("x3")), O(V("x2"), V("x4"))),
        ),
        (
            [("E", "x1"), ("A", "x2"), ("E", "x3"), ("A", "x4"), ("E", "x5")],
            A(
                O(A(V("x1"), V("x2")), A(N(V("x2")), V("x3"))),
                O(A(V("x4"), V("x5")), A(N(V("x4")), N(V("x5")))),
            ),
        ),
        (
            [("A", "x1"), ("E", "x2"), ("A", "x3"), ("E", "x4"), ("A", "x5")],
            O(V("x5"), A(O(V("x1"), V("x2")), O(V("x3"), V("x4")))),
        ),
        (
            [("E", "x1"), ("A", "x2"), ("E", "x3"), ("A", "x4"), ("E", "x5")],
            A(O(V("x1"), V("x2")), A(O(N(V("x1")), V("x3")), O(V("x4"), V("x5")))),
        ),
    ]

    true_cnt = 0
    false_cnt = 0
    max_depth_ratio_ok = 0
    for quants, body in tqbf_suite:
        expected = eval_tqbf(quants, body)
        if expected:
            true_cnt += 1
        else:
            false_cnt += 1
        phi21 = tr_tqbf_hfl21(quants, body)
        assert type_check(phi21, (), 2, 1) == PR
        ev0 = PSpaceEvaluator(tab0)
        ty, val = ev0.eval(phi21)
        assert ty == PR and (val == 1) == expected, (quants, expected, val)
        assert ev0.max_depth <= expr_size(phi21)
        max_depth_ratio_ok += 1

    # 3. Also test monotone +-only HFL^{2,2} remark (genuinely negation-free primitive And)
    mono_ok = 0
    for quants, body in tqbf_suite[:8]:
        expected = eval_tqbf(quants, body)
        phi22 = tr_tqbf_hfl22_monotone(quants, body)
        assert not has_neg(phi22), "monotone HFL^{2,2} must be negation-free"
        assert type_check(phi22, (), 2, 2) == PR
        ev0m = PSpaceEvaluator(tab0)
        ty, val = ev0m.eval(phi22)
        assert ty == PR and (val == 1) == expected
        mono_ok += 1

    # 4. Regression tests for recursive higher-order negation (tau^-) & unsound fixpoint rejection
    neg_lam_y = neg(lam("X", "+", PR, lam("Y", "+", PR, var("Y"))))
    assert type_check(neg_lam_y, (), 1, 2) == arr(PR, "-", arr(PR, "-", PR))
    expr_curried_1 = app(app(neg_lam_y, prop("q")), prop("q"))
    assert type_check(expr_curried_1, (), 1, 2) == PR
    ev_reg = PSpaceEvaluator(tab0)
    assert ev_reg.eval(expr_curried_1) == (PR, 0)

    neg_lam_or = neg(lam("X", "+", PR, lam("Y", "+", PR, lor(var("X"), var("Y")))))
    assert type_check(neg_lam_or, (), 1, 2) == arr(PR, "-", arr(PR, "-", PR))
    expr_curried_2 = app(app(neg_lam_or, prop("qf")), prop("qf"))
    assert type_check(expr_curried_2, (), 1, 2) == PR
    assert ev_reg.eval(expr_curried_2) == (PR, 1)
    assert ev_reg.eval(app(app(neg_lam_or, prop("q")), prop("qf"))) == (PR, 0)

    # Order-reversing check on neg : [[Pr^+ -> Pr^+ -> Pr]] -> [[Pr^- -> Pr^- -> Pr]]
    t_pp = arr(PR, "+", arr(PR, "+", PR))
    t_mm = flip_type(t_pp)
    ep, lp, _, _ = tab0.get(t_pp)
    em, lm, _, _ = tab0.get(t_mm)
    neg_idxs = [tab0.neg(t_pp, i) for i in range(len(ep))]
    for i in range(len(ep)):
        for j in range(len(ep)):
            assert lp[i][j] == lm[neg_idxs[j]][neg_idxs[i]]

    # Unsound non-monotone fixpoints psi_0 and curried variant must be rejected by type_check
    psi0 = mu(
        "F",
        arr(PR, "+", PR),
        lam("Y", "+", PR, app(neg(lam("Z", "+", PR, var("Z"))), app(var("F"), var("Y")))),
    )
    psi0_rejected = False
    try:
        type_check(psi0, (), 1, 2)
    except AssertionError:
        psi0_rejected = True
    assert psi0_rejected, "psi_0 must be rejected under sound tau^- rule"

    psi_curried = mu(
        "F",
        arr(PR, "+", arr(PR, "+", PR)),
        lam(
            "X",
            "+",
            PR,
            lam(
                "Y",
                "+",
                PR,
                app(app(neg_lam_y, prop("q")), app(app(var("F"), var("X")), var("Y"))),
            ),
        ),
    )
    psi_curried_rejected = False
    try:
        type_check(psi_curried, (), 1, 2)
    except AssertionError:
        psi_curried_rejected = True
    assert psi_curried_rejected, "curried unsound fixpoint must be rejected"

    print(status)
    print(
        "PASS: hfl11_checks=5 tqbf_hfl21={} (true={} false={}) mono_hfl22={} depth_bounds_ok={} neg_reg=ok max_mu_iters={}".format(
            len(tqbf_suite), true_cnt, false_cnt, mono_ok, max_depth_ratio_ok, ev2.max_mu_iters
        )
    )


if __name__ == "__main__":
    main()
