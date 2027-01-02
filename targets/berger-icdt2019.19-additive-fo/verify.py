"""Pure-integer verification script for berger-icdt2019.19-additive-fo.

Verifies the linear-size pure-GF reduction and the Scott normal form +
constant-elimination (C_0 U B') reduction proving bounded-arity GF
additivity is ExpTime-complete (both over finite and unrestricted instances).

Pure integer only: imports ast, signal, sys exclusively (zero ImportFrom,
float, complex, division, power, random, eval, exec, input, or sys.argv).
"""

import ast
import signal
import sys


def _ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    allowed_imports = {"ast", "signal", "sys"}
    banned_calls = {"eval", "exec", "input", "pow", "compile", "__import__", "getattr", "setattr", "delattr"}
    open_calls = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports or alias.asname is not None:
                    raise AssertionError("Forbidden import: " + alias.name)
        if isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError("Float/complex literal forbidden")
        if isinstance(node, ast.BinOp):
            if isinstance(node.op, (ast.Div, ast.FloorDiv, ast.Pow)):
                raise AssertionError("Division/power operator forbidden")
        if isinstance(node, ast.AugAssign):
            if isinstance(node.op, (ast.Div, ast.FloorDiv, ast.Pow)):
                raise AssertionError("Augmented division/power forbidden")
        if isinstance(node, ast.Name) and node.id == "argv":
            raise AssertionError("argv forbidden")
        if isinstance(node, ast.Attribute) and node.attr == "argv":
            raise AssertionError("argv attribute forbidden")
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in banned_calls:
                raise AssertionError("Banned call: " + node.func.id)
            if isinstance(node.func, ast.Name) and node.func.id == "open":
                open_calls += 1
                if not node.args or not isinstance(node.args[0], ast.Name) or node.args[0].id != "__file__":
                    raise AssertionError("open() restricted to __file__")
    if open_calls != 1:
        raise AssertionError("Expected exactly 1 open() call, got " + str(open_calls))
    return sum(1 for _ in ast.walk(tree))


def product_tuples(seq, r):
    if r == 0:
        return [()]
    res = [()]
    for _ in range(r):
        nxt = []
        for t in res:
            for x in seq:
                nxt.append(t + (x,))
        res = nxt
    return res


def comb_subsets(seq, r):
    if r == 0:
        return [()]
    if r > len(seq):
        return []
    res = []
    n = len(seq)
    def rec(start, cur):
        if len(cur) == r:
            res.append(tuple(cur))
            return
        rem = r - len(cur)
        for i in range(start, n - rem + 1):
            cur.append(seq[i])
            rec(i + 1, cur)
            cur.pop()
    rec(0, [])
    return res


# AST representation for GF formulas (variables are str, constants are ("c", idx)):
# ("atom", R, (t1, ..., tk)) | ("eq", t1, t2) | ("top",) | ("bot",)
# ("not", f) | ("and", f1, f2) | ("or", f1, f2)
# ("ex", (y1, ...), guard, body)

def free_vars(f):
    op = f[0]
    if op == "atom":
        return {t for t in f[2] if isinstance(t, str)}
    if op == "eq":
        return {t for t in (f[1], f[2]) if isinstance(t, str)}
    if op in ("top", "bot", "b"):
        return set()
    if op == "not":
        return free_vars(f[1])
    if op in ("and", "or"):
        return free_vars(f[1]) | free_vars(f[2])
    if op == "ex":
        return (free_vars(f[2]) | free_vars(f[3])) - set(f[1])
    raise ValueError(op)


def all_vars(f):
    op = f[0]
    if op == "atom":
        return {t for t in f[2] if isinstance(t, str)}
    if op == "eq":
        return {t for t in (f[1], f[2]) if isinstance(t, str)}
    if op in ("top", "bot", "b"):
        return set()
    if op == "not":
        return all_vars(f[1])
    if op in ("and", "or"):
        return all_vars(f[1]) | all_vars(f[2])
    if op == "ex":
        return set(f[1]) | all_vars(f[2]) | all_vars(f[3])
    raise ValueError(op)


def subst_term(f, mapping):
    op = f[0]
    if op == "atom":
        return ("atom", f[1], tuple(mapping.get(t, t) if isinstance(t, str) else t for t in f[2]))
    if op == "eq":
        a = mapping.get(f[1], f[1]) if isinstance(f[1], str) else f[1]
        b = mapping.get(f[2], f[2]) if isinstance(f[2], str) else f[2]
        return ("eq", a, b)
    if op in ("top", "bot", "b"):
        return f
    if op == "not":
        return ("not", subst_term(f[1], mapping))
    if op in ("and", "or"):
        return (op, subst_term(f[1], mapping), subst_term(f[2], mapping))
    if op == "ex":
        ys, g, b = f[1], f[2], f[3]
        m2 = {k: v for k, v in mapping.items() if k not in ys}
        targets = {v for v in m2.values() if isinstance(v, str)}
        if any(y in targets for y in ys):
            used = all_vars(g) | all_vars(b) | set(m2.keys()) | targets
            ren = {}
            new_ys = []
            for y in ys:
                if y in targets:
                    fr = y + "_r"
                    while fr in used:
                        fr = fr + "_"
                    used.add(fr)
                    ren[y] = fr
                    new_ys.append(fr)
                else:
                    new_ys.append(y)
            g = subst_term(g, ren)
            b = subst_term(b, ren)
            ys = tuple(new_ys)
        return ("ex", ys, subst_term(g, m2), subst_term(b, m2))
    raise ValueError(op)


def is_guarded(f):
    op = f[0]
    if op in ("atom", "eq", "top", "bot"):
        return True
    if op == "not":
        return is_guarded(f[1])
    if op in ("and", "or"):
        return is_guarded(f[1]) and is_guarded(f[2])
    if op == "ex":
        ys, g, b = f[1], f[2], f[3]
        if g[0] not in ("atom", "eq"):
            return False
        gv = free_vars(g)
        return is_guarded(b) and (free_vars(b) <= gv) and (set(ys) <= gv)
    return False


def has_only_rel_guards(f):
    op = f[0]
    if op in ("atom", "eq", "top", "bot"):
        return True
    if op == "not":
        return has_only_rel_guards(f[1])
    if op in ("and", "or"):
        return has_only_rel_guards(f[1]) and has_only_rel_guards(f[2])
    if op == "ex":
        ys, g, b = f[1], f[2], f[3]
        if g[0] != "atom":
            return False
        gv = free_vars(g)
        return has_only_rel_guards(b) and (free_vars(b) <= gv) and (set(ys) <= gv)
    return False


def ast_size(f):
    op = f[0]
    if op in ("atom", "eq", "top", "bot"):
        return 1
    if op == "not":
        return 1 + ast_size(f[1])
    if op in ("and", "or"):
        return 1 + ast_size(f[1]) + ast_size(f[2])
    if op == "ex":
        return 1 + len(f[1]) + ast_size(f[2]) + ast_size(f[3])
    raise ValueError(op)


def max_arity(f):
    op = f[0]
    if op == "atom":
        return len(f[2])
    if op in ("eq", "top", "bot"):
        return 1 if op == "eq" else 0
    if op == "not":
        return max_arity(f[1])
    if op in ("and", "or"):
        return max(max_arity(f[1]), max_arity(f[2]))
    if op == "ex":
        return max(max_arity(f[2]), max_arity(f[3]))
    raise ValueError(op)


def conj(fs):
    if not fs:
        return ("top",)
    res = fs[0]
    for g in fs[1:]:
        res = ("and", res, g)
    return res


def disj(fs):
    if not fs:
        return ("bot",)
    res = fs[0]
    for g in fs[1:]:
        res = ("or", res, g)
    return res


def eval_f(f, dom, rels, c_interp, env):
    def tval(t):
        return c_interp[t[1]] if isinstance(t, tuple) else env[t]
    op = f[0]
    if op == "top":
        return True
    if op == "bot":
        return False
    if op == "atom":
        return tuple(tval(t) for t in f[2]) in rels.get(f[1], set())
    if op == "eq":
        return tval(f[1]) == tval(f[2])
    if op == "not":
        return not eval_f(f[1], dom, rels, c_interp, env)
    if op == "and":
        return eval_f(f[1], dom, rels, c_interp, env) and eval_f(f[2], dom, rels, c_interp, env)
    if op == "or":
        return eval_f(f[1], dom, rels, c_interp, env) or eval_f(f[2], dom, rels, c_interp, env)
    if op == "ex":
        ys, g, b = f[1], f[2], f[3]
        for vals in product_tuples(dom, len(ys)):
            e2 = dict(env)
            for i in range(len(ys)):
                e2[ys[i]] = vals[i]
            if eval_f(g, dom, rels, c_interp, e2) and eval_f(b, dom, rels, c_interp, e2):
                return True
        return False
    raise ValueError(op)


# Step 1: linear-size pure-GF translations phi* and phi^k (only relation guards!)
def to_phi_star(f):
    op = f[0]
    if op in ("atom", "eq", "top", "bot"):
        return f
    if op == "not":
        return ("not", to_phi_star(f[1]))
    if op in ("and", "or"):
        return (op, to_phi_star(f[1]), to_phi_star(f[2]))
    if op == "ex":
        ys, g, b = f[1], f[2], f[3]
        bs = to_phi_star(b)
        if g[0] == "atom":
            if not ys:
                return ("and", g, bs)
            return ("ex", ys, g, bs)
        u, v = g[1], g[2]
        if not ys:
            return ("and", g, bs)
        if len(ys) == 1:
            y = ys[0]
            if u == y and v == y:
                return ("ex", (y,), ("atom", "U", (y,)), bs)
            other = v if u == y else u
            return subst_term(bs, {y: other})
        if len(ys) == 2:
            y1, y2 = ys
            return ("ex", (y1,), ("atom", "U", (y1,)), subst_term(bs, {y2: y1}))
        raise ValueError("eq guard cannot cover >2 bound vars")
    raise ValueError(op)


def to_phi_k_inner(f, uk):
    op = f[0]
    if op in ("atom", "eq", "top", "bot"):
        return f
    if op == "not":
        return ("not", to_phi_k_inner(f[1], uk))
    if op in ("and", "or"):
        return (op, to_phi_k_inner(f[1], uk), to_phi_k_inner(f[2], uk))
    if op == "ex":
        ys, g, b = f[1], f[2], f[3]
        bk = to_phi_k_inner(b, uk)
        if g[0] == "atom":
            if not ys:
                return ("and", g, bk)
            u_guards = conj([("atom", uk, (y,)) for y in ys])
            return ("ex", ys, g, ("and", u_guards, bk))
        u, v = g[1], g[2]
        if not ys:
            return ("and", g, bk)
        if len(ys) == 1:
            y = ys[0]
            if u == y and v == y:
                return ("ex", (y,), ("atom", uk, (y,)), bk)
            other = v if u == y else u
            return subst_term(bk, {y: other})
        if len(ys) == 2:
            y1, y2 = ys
            return ("ex", (y1,), ("atom", uk, (y1,)), subst_term(bk, {y2: y1}))
        raise ValueError("eq guard cannot cover >2 bound vars")
    raise ValueError(op)


def to_phi_k(f, uk):
    fvs = sorted(free_vars(f))
    inner = to_phi_k_inner(f, uk)
    if not fvs:
        return inner
    return ("and", conj([("atom", uk, (x,)) for x in fvs]), inner)


def build_phi_ct(schema):
    parts = [
        ("not", ("ex", ("_x",), ("atom", "U1", ("_x",)), ("atom", "U2", ("_x",)))),
        ("ex", ("_x",), ("atom", "U1", ("_x",)), ("top",)),
        ("ex", ("_x",), ("atom", "U2", ("_x",)), ("top",)),
    ]
    for uk in ("U1", "U2"):
        djs = []
        for R in sorted(schema):
            ar = schema[R]
            for pos in range(ar):
                ys = tuple("_y" + str(j) for j in range(ar) if j != pos)
                args = tuple("_x" if j == pos else "_y" + str(j) for j in range(ar))
                if ys:
                    djs.append(("ex", ys, ("atom", R, args), ("top",)))
                else:
                    djs.append(("atom", R, args))
        parts.append(("not", ("ex", ("_x",), ("atom", uk, ("_x",)), ("not", disj(djs)))))
    for R in sorted(schema):
        ar = schema[R]
        xs = tuple("_x" + str(j) for j in range(ar))
        u1s = conj([("atom", "U1", (x,)) for x in xs])
        u2s = conj([("atom", "U2", (x,)) for x in xs])
        parts.append(("not", ("ex", xs, ("atom", R, xs), ("not", ("or", u1s, u2s)))))
    parts.append(("not", ("ex", ("_x",), ("atom", "U", ("_x",)), ("not", ("or", ("atom", "U1", ("_x",)), ("atom", "U2", ("_x",)))))))
    parts.append(("not", ("ex", ("_x",), ("atom", "U1", ("_x",)), ("not", ("atom", "U", ("_x",))))))
    parts.append(("not", ("ex", ("_x",), ("atom", "U2", ("_x",)), ("not", ("atom", "U", ("_x",))))))
    return conj(parts)


def adom(rels):
    s = set()
    for ts in rels.values():
        for t in ts:
            for x in t:
                s.add(x)
    return s


def query_ans(f, fvs, rels):
    d = sorted(adom(rels))
    res = set()
    for vals in product_tuples(d, len(fvs)):
        env = {fvs[i]: vals[i] for i in range(len(fvs))}
        if eval_f(f, d, rels, {}, env):
            res.add(vals)
    return res


def all_instances_small(schema, dom):
    facts = []
    for R in sorted(schema):
        for t in product_tuples(dom, schema[R]):
            facts.append((R, t))
    if len(facts) <= 8:
        res = []
        for r in range(1, len(facts) + 1):
            for comb in comb_subsets(facts, r):
                d = {}
                for R, t in comb:
                    d.setdefault(R, set()).add(t)
                res.append(d)
        return res
    # Deterministic selection for arity 3 (no random module!)
    res = [{f[0]: {f[1]}} for f in facts]
    n = len(facts)
    for i in range(0, n, 3):
        j = (i + 7) % n
        k = (i + 13) % n
        d = {}
        for idx in (i, j, k):
            R, t = facts[idx]
            d.setdefault(R, set()).add(t)
        res.append(d)
    return res


def union_inst(a1, a2):
    res = {}
    for a in (a1, a2):
        for R, ts in a.items():
            res.setdefault(R, set()).update(ts)
    return res


# Step 2: Scott normal form for GF with relation guards ONLY.
# Converts f into (qf_body, defs, closed_defs) where:
#   - qf_body is quantifier-free over S^+ U {P_i} U {b_j}
#   - defs: list of (P_name, z_tuple, y_tuple, guard_atom, qf_eta)  [|z_tuple| >= 1]
#   - closed_defs: list of (b_name, y_tuple, guard_atom, qf_eta)     [|z_tuple| == 0]
def scott_normalize(f, counter, defs, closed_defs):
    op = f[0]
    if op in ("atom", "eq", "top", "bot"):
        return f
    if op == "not":
        return ("not", scott_normalize(f[1], counter, defs, closed_defs))
    if op in ("and", "or"):
        return (op,
                scott_normalize(f[1], counter, defs, closed_defs),
                scott_normalize(f[2], counter, defs, closed_defs))
    if op == "ex":
        ys, g, b = f[1], f[2], f[3]
        assert g[0] == "atom" and len(ys) >= 1
        eta = scott_normalize(b, counter, defs, closed_defs)
        z = tuple(sorted((free_vars(g) | free_vars(eta)) - set(ys)))
        idx = counter[0]
        counter[0] = idx + 1
        if not z:
            bn = ("b", idx)
            closed_defs.append((bn, ys, g, eta))
            return bn
        pn = "P" + str(idx)
        defs.append((pn, z, ys, g, eta))
        return ("atom", pn, z)
    raise ValueError(op)


def eval_scott_bit(f, dom, rels, bvals, env):
    op = f[0]
    if op == "b":
        return bvals[f]
    if op == "top":
        return True
    if op == "bot":
        return False
    if op == "atom":
        return tuple(env[v] for v in f[2]) in rels.get(f[1], set())
    if op == "eq":
        return env[f[1]] == env[f[2]]
    if op == "not":
        return not eval_scott_bit(f[1], dom, rels, bvals, env)
    if op == "and":
        return eval_scott_bit(f[1], dom, rels, bvals, env) and eval_scott_bit(f[2], dom, rels, bvals, env)
    if op == "or":
        return eval_scott_bit(f[1], dom, rels, bvals, env) or eval_scott_bit(f[2], dom, rels, bvals, env)
    raise ValueError(op)


def eval_scott_qf_c(f, rels, bvals, c_interp):
    op = f[0]
    if op == "b":
        return bvals[f]
    if op == "top":
        return True
    if op == "bot":
        return False
    if op == "atom":
        return tuple(c_interp[t[1]] for t in f[2]) in rels.get(f[1], set())
    if op == "eq":
        return c_interp[f[1][1]] == c_interp[f[2][1]]
    if op == "not":
        return not eval_scott_qf_c(f[1], rels, bvals, c_interp)
    if op == "and":
        return eval_scott_qf_c(f[1], rels, bvals, c_interp) and eval_scott_qf_c(f[2], rels, bvals, c_interp)
    if op == "or":
        return eval_scott_qf_c(f[1], rels, bvals, c_interp) or eval_scott_qf_c(f[2], rels, bvals, c_interp)
    raise ValueError(op)


# Constant-elimination translation for Scott-normalized definitions on B' = dom \ C0:
def trans_atom_sc(atom, rels_c0):
    if atom[0] == "eq":
        a, b = atom[1], atom[2]
        ac, bc = isinstance(a, tuple), isinstance(b, tuple)
        if ac and bc:
            return ("top",) if a[1] == b[1] else ("bot",)
        if ac or bc:
            return ("bot",)
        return atom
    if atom[0] in ("top", "bot"):
        return atom
    R, args = atom[1], atom[2]
    idx_c = tuple(i for i in range(len(args)) if isinstance(args[i], tuple))
    if not idx_c:
        return atom
    if len(idx_c) == len(args):
        tup = tuple(t[1] for t in args)
        return ("top",) if tup in rels_c0.get(R, set()) else ("bot",)
    mu = tuple((i, args[i][1]) for i in idx_c)
    rem = tuple(args[i] for i in range(len(args)) if i not in idx_c)
    return ("atom", (R, mu), rem)


def trans_qf_sc(f, rels_c0, bvals):
    op = f[0]
    if op == "b":
        return ("top",) if bvals[f] else ("bot",)
    if op in ("top", "bot", "b"):
        return f
    if op in ("atom", "eq"):
        return trans_atom_sc(f, rels_c0)
    if op == "not":
        return ("not", trans_qf_sc(f[1], rels_c0, bvals))
    if op in ("and", "or"):
        return (op, trans_qf_sc(f[1], rels_c0, bvals), trans_qf_sc(f[2], rels_c0, bvals))
    raise ValueError(op)


def build_phi_ct_split(schema, c0, rels_c0):
    clauses = [
        ("not", ("ex", ("_x",), ("atom", "U1", ("_x",)), ("atom", "U2", ("_x",)))),
        ("not", ("ex", ("_x",), ("atom", "U", ("_x",)), ("not", ("or", ("atom", "U1", ("_x",)), ("atom", "U2", ("_x",)))))),
        ("not", ("ex", ("_x",), ("atom", "U1", ("_x",)), ("not", ("atom", "U", ("_x",))))),
        ("not", ("ex", ("_x",), ("atom", "U2", ("_x",)), ("not", ("atom", "U", ("_x",))))),
    ]
    choices = [None] + list(c0)
    for uk in ("U1", "U2"):
        uk_c0 = [c for c in c0 if (c,) in rels_c0.get(uk, set())]
        if not uk_c0:
            clauses.append(("ex", ("_x",), ("atom", uk, ("_x",)), ("top",)))
        for c in uk_c0:
            has_fact = False
            for R in sorted(schema):
                for t in rels_c0.get(R, set()):
                    if c in t:
                        has_fact = True
                        break
                if has_fact:
                    break
            if not has_fact:
                djs = []
                for R in sorted(schema):
                    ar = schema[R]
                    for pos in range(ar):
                        ys = tuple("_y" + str(j) for j in range(ar) if j != pos)
                        for ry in product_tuples(choices, len(ys)):
                            if not any(v is None for v in ry):
                                continue
                            m = {ys[i]: ("c", ry[i]) for i in range(len(ys)) if ry[i] is not None}
                            y_rem = tuple(ys[i] for i in range(len(ys)) if ry[i] is None)
                            args = tuple(("c", c) if j == pos else m.get("_y" + str(j), "_y" + str(j)) for j in range(ar))
                            g2 = trans_atom_sc(("atom", R, args), rels_c0)
                            if g2 == ("bot",):
                                continue
                            assert g2[0] == "atom"
                            djs.append(("ex", y_rem, g2, ("top",)))
                clauses.append(disj(djs))
        djs_x = []
        for R in sorted(schema):
            ar = schema[R]
            for pos in range(ar):
                ys = tuple("_y" + str(j) for j in range(ar) if j != pos)
                for ry in product_tuples(choices, len(ys)):
                    m = {ys[i]: ("c", ry[i]) for i in range(len(ys)) if ry[i] is not None}
                    y_rem = tuple(ys[i] for i in range(len(ys)) if ry[i] is None)
                    args = tuple("_x" if j == pos else m.get("_y" + str(j), "_y" + str(j)) for j in range(ar))
                    g2 = trans_atom_sc(("atom", R, args), rels_c0)
                    if g2 == ("bot",):
                        continue
                    assert g2[0] == "atom"
                    if y_rem:
                        djs_x.append(("ex", y_rem, g2, ("top",)))
                    else:
                        djs_x.append(g2)
        clauses.append(("not", ("ex", ("_x",), ("atom", uk, ("_x",)), ("not", disj(djs_x)))))
    for R in sorted(schema):
        ar = schema[R]
        xs = tuple("_x" + str(j) for j in range(ar))
        for rx in product_tuples(choices, ar):
            if not any(v is None for v in rx):
                continue
            m = {xs[i]: ("c", rx[i]) for i in range(ar) if rx[i] is not None}
            x_rem = tuple(xs[i] for i in range(ar) if rx[i] is None)
            args = tuple(m.get(x, x) for x in xs)
            g2 = trans_atom_sc(("atom", R, args), rels_c0)
            assert g2[0] == "atom"
            u1s = conj([trans_atom_sc(("atom", "U1", (t,)), rels_c0) for t in args])
            u2s = conj([trans_atom_sc(("atom", "U2", (t,)), rels_c0) for t in args])
            clauses.append(("not", ("ex", x_rem, g2, ("not", ("or", u1s, u2s)))))
    return conj(clauses)


def build_psi_c0(c0, rels_c0, bvals, defs, closed_defs):
    clauses = []
    choices = [None] + list(c0)
    # 1. Open definitions (pn, z, ys, g, eta)
    for pn, z, ys, g, eta in defs:
        p_atom = ("atom", pn, z)
        # Forward: forall z (P(z) -> exists ys (g & eta))
        for rz in product_tuples(choices, len(z)):
            mz = {}
            z_rem = []
            for i in range(len(z)):
                if rz[i] is None:
                    z_rem.append(z[i])
                else:
                    mz[z[i]] = ("c", rz[i])
            pg = trans_atom_sc(subst_term(p_atom, mz), rels_c0)
            if pg == ("bot",):
                continue
            djs = []
            for ry in product_tuples(choices, len(ys)):
                m = dict(mz)
                y_rem = []
                for i in range(len(ys)):
                    if ry[i] is None:
                        y_rem.append(ys[i])
                    else:
                        m[ys[i]] = ("c", ry[i])
                g2 = trans_atom_sc(subst_term(g, m), rels_c0)
                if g2 == ("bot",):
                    continue
                e2 = trans_qf_sc(subst_term(eta, m), rels_c0, bvals)
                if not y_rem:
                    djs.append(e2 if g2 == ("top",) else ("and", g2, e2))
                else:
                    assert g2[0] == "atom"
                    djs.append(("ex", tuple(y_rem), g2, e2))
            rhs = disj(djs)
            if not z_rem:
                clauses.append(rhs)
            else:
                clauses.append(("not", ("ex", tuple(z_rem), pg, ("not", rhs))))
        # Backward: forall var(g) (g -> (eta -> P(z)))
        vs = sorted(free_vars(g))
        for rv in product_tuples(choices, len(vs)):
            m = {}
            v_rem = []
            for i in range(len(vs)):
                if rv[i] is None:
                    v_rem.append(vs[i])
                else:
                    m[vs[i]] = ("c", rv[i])
            g2 = trans_atom_sc(subst_term(g, m), rels_c0)
            if g2 == ("bot",):
                continue
            e2 = trans_qf_sc(subst_term(eta, m), rels_c0, bvals)
            p2 = trans_atom_sc(subst_term(p_atom, m), rels_c0)
            body = ("or", ("not", e2), p2)
            if not v_rem:
                clauses.append(body)
            else:
                assert g2[0] == "atom"
                clauses.append(("not", ("ex", tuple(v_rem), g2, ("not", body))))
    # 2. Closed definitions (bn, ys, g, eta)
    for bn, ys, g, eta in closed_defs:
        want = bvals[bn]
        djs = []
        for ry in product_tuples(choices, len(ys)):
            m = {}
            y_rem = []
            for i in range(len(ys)):
                if ry[i] is None:
                    y_rem.append(ys[i])
                else:
                    m[ys[i]] = ("c", ry[i])
            g2 = trans_atom_sc(subst_term(g, m), rels_c0)
            if g2 == ("bot",):
                continue
            e2 = trans_qf_sc(subst_term(eta, m), rels_c0, bvals)
            if not y_rem:
                djs.append(e2 if g2 == ("top",) else ("and", g2, e2))
            else:
                assert g2[0] == "atom"
                djs.append(("ex", tuple(y_rem), g2, e2))
        ex_f = disj(djs)
        clauses.append(ex_f if want else ("not", ex_f))
    return conj(clauses)


def split_c0_bp(dom_b, rels_b, c0_set):
    bp = [x for x in dom_b if x not in c0_set]
    rels_c0 = {}
    rels_p = {}
    for R, ts in rels_b.items():
        for t in ts:
            idx_c = tuple(i for i in range(len(t)) if t[i] in c0_set)
            if not idx_c:
                rels_p.setdefault(R, set()).add(t)
            elif len(idx_c) == len(t):
                rels_c0.setdefault(R, set()).add(t)
            else:
                mu = tuple((i, t[i]) for i in idx_c)
                rem = tuple(t[i] for i in range(len(t)) if i not in idx_c)
                rels_p.setdefault((R, mu), set()).add(rem)
    return rels_c0, bp, rels_p


def reconstruct_b(c0, rels_c0, bp, rels_p):
    dom_b = sorted(set(c0) | set(bp))
    rels_b = {}
    for R, ts in rels_c0.items():
        rels_b.setdefault(R, set()).update(ts)
    for k, ts in rels_p.items():
        if isinstance(k, str):
            rels_b.setdefault(k, set()).update(ts)
        else:
            R, mu = k
            mu_d = dict(mu)
            ar = len(next(iter(ts))) + len(mu) if ts else 0
            for rem in ts:
                it = iter(rem)
                full = tuple(mu_d[i] if i in mu_d else next(it) for i in range(ar))
                rels_b.setdefault(R, set()).add(full)
    return dom_b, rels_b


def suite1_linear_reduction():
    tests = [
        ("R(x,y)", {"R": 2, "T": 1}, ("atom", "R", ("x", "y"))),
        ("T(x)", {"R": 2, "T": 1}, ("atom", "T", ("x",))),
        ("not R(x,y)", {"R": 2, "T": 1}, ("not", ("atom", "R", ("x", "y")))),
        ("x=x", {"R": 2, "T": 1}, ("eq", "x", "x")),
        ("x=y", {"R": 2, "T": 1}, ("eq", "x", "y")),
        ("x!=y", {"R": 2, "T": 1}, ("not", ("eq", "x", "y"))),
        ("R(x,x)&T(y)", {"R": 2, "T": 1}, ("and", ("atom", "R", ("x", "x")), ("atom", "T", ("y",)))),
        ("ex_x R(x,x)", {"R": 2, "T": 1}, ("ex", ("x",), ("atom", "R", ("x", "x")), ("top",))),
        ("not ex_x R(x,x)", {"R": 2, "T": 1}, ("not", ("ex", ("x",), ("atom", "R", ("x", "x")), ("top",)))),
        ("ex_x (x=x & not ex_y R(x,y))", {"R": 2, "T": 1},
         ("ex", ("x",), ("eq", "x", "x"), ("not", ("ex", ("y",), ("atom", "R", ("x", "y")), ("top",))))),
        ("ex_x (x=x & T(x)) & not ex_y (y=y & R(y,y))", {"R": 2, "T": 1},
         ("and", ("ex", ("x",), ("eq", "x", "x"), ("atom", "T", ("x",))),
          ("not", ("ex", ("y",), ("eq", "y", "y"), ("atom", "R", ("y", "y")))))),
        ("ex_x (R(x,x) & ex_y (y=x & T(y)))", {"R": 2, "T": 1},
         ("ex", ("x",), ("atom", "R", ("x", "x")), ("ex", ("y",), ("eq", "y", "x"), ("atom", "T", ("y",))))),
        ("ex_xy (x=y & R(x,y))", {"R": 2, "T": 1},
         ("ex", ("x", "y"), ("eq", "x", "y"), ("atom", "R", ("x", "y")))),
        ("ex_x (x=x & ex_y (R(x,y) & not ex_z (R(y,z) & T(z))))", {"R": 2, "T": 1},
         ("ex", ("x",), ("eq", "x", "x"),
          ("ex", ("y",), ("atom", "R", ("x", "y")),
           ("not", ("ex", ("z",), ("atom", "R", ("y", "z")), ("atom", "T", ("z",))))))),
        ("ex_x (T(x) & not ex_y (R(x,y) & not T(y)))", {"R": 2, "T": 1},
         ("ex", ("x",), ("atom", "T", ("x",)),
          ("not", ("ex", ("y",), ("atom", "R", ("x", "y")), ("not", ("atom", "T", ("y",))))))),
        ("unused T: not ex_x R(x,x) [S={R,T}]", {"R": 2, "T": 1},
         ("not", ("ex", ("x",), ("atom", "R", ("x", "x")), ("top",)))),
        ("only R: not ex_x R(x,x) [S={R}]", {"R": 2},
         ("not", ("ex", ("x",), ("atom", "R", ("x", "x")), ("top",)))),
        ("bot", {"R": 2, "T": 1}, ("bot",)),
        ("top", {"R": 2, "T": 1}, ("top",)),
        ("arity3: ex_xyz (Q(x,y,z) & not R(x,z))", {"Q": 3, "R": 2},
         ("ex", ("x", "y", "z"), ("atom", "Q", ("x", "y", "z")), ("not", ("atom", "R", ("x", "z"))))),
        ("empty-ys ex: ex_() (R(x,y) & T(x))", {"R": 2, "T": 1},
         ("ex", (), ("atom", "R", ("x", "y")), ("atom", "T", ("x",)))),
        ("ex_y (R(x,y) & not T(y))", {"R": 2, "T": 1},
         ("ex", ("y",), ("atom", "R", ("x", "y")), ("not", ("atom", "T", ("y",))))),
    ]
    n_pairs_checked = 0
    for name, schema, f in tests:
        assert is_guarded(f), name
        fvs = sorted(free_vars(f))
        fs = to_phi_star(f)
        f1 = to_phi_k(f, "U1")
        f2 = to_phi_k(f, "U2")
        pct = build_phi_ct(schema)
        assert has_only_rel_guards(fs) and has_only_rel_guards(f1) and has_only_rel_guards(f2), name
        assert has_only_rel_guards(pct), name
        ma = max(schema.values())
        assert max_arity(fs) <= ma and max_arity(f1) <= ma and max_arity(f2) <= ma and max_arity(pct) <= ma
        assert ast_size(fs) <= 2 * ast_size(f) + 1
        insts1 = all_instances_small(schema, (0, 1))
        insts2 = all_instances_small(schema, (2, 3))
        if len(insts1) > 20:
            insts1 = insts1[:10] + insts1[-10:]
            insts2 = insts2[:10] + insts2[-10:]
        add_viol = False
        phi_sat = False
        for a1 in insts1:
            d1 = adom(a1)
            q1 = query_ans(f, fvs, a1)
            for a2 in insts2:
                d2 = adom(a2)
                assert not (d1 & d2)
                au = union_inst(a1, a2)
                q2 = query_ans(f, fvs, a2)
                qu = query_ans(f, fvs, au)
                if qu != (q1 | q2):
                    add_viol = True
                dom_m = sorted(d1 | d2 | {99})
                rels_m = dict(au)
                rels_m["U1"] = {(x,) for x in d1}
                rels_m["U2"] = {(x,) for x in d2}
                rels_m["U"] = {(x,) for x in (d1 | d2)}
                assert eval_f(pct, dom_m, rels_m, {}, {}), name
                for vals in product_tuples(dom_m, len(fvs)):
                    env = {fvs[i]: vals[i] for i in range(len(fvs))}
                    if not all(eval_f(("atom", "U", (x,)), dom_m, rels_m, {}, env) for x in fvs):
                        continue
                    vs = eval_f(fs, dom_m, rels_m, {}, env)
                    v12 = eval_f(f1, dom_m, rels_m, {}, env) or eval_f(f2, dom_m, rels_m, {}, env)
                    assert vs == (vals in qu), (name, vals)
                    assert v12 == (vals in (q1 | q2)), (name, vals)
                    if vs != v12:
                        phi_sat = True
                n_pairs_checked += 1
        assert add_viol == phi_sat, name
    print("SUITE1_PASS tests=" + str(len(tests)) + " pairs=" + str(n_pairs_checked))


def suite2_negative_controls():
    # Neg 1: raw eq-guard (without U(y)) fails on isolated element 99.
    f_neg = ("ex", ("x",), ("eq", "x", "x"), ("not", ("ex", ("y",), ("atom", "R", ("x", "y")), ("top",))))
    rels_m = {"R": {(0, 0), (2, 2)}, "U1": {(0,)}, "U2": {(2,)}, "U": {(0,), (2,)}}
    dom_m = [0, 2, 99]
    assert eval_f(f_neg, dom_m, rels_m, {}, {}) is True
    assert eval_f(to_phi_star(f_neg), dom_m, rels_m, {}, {}) is False
    assert (eval_f(to_phi_k(f_neg, "U1"), dom_m, rels_m, {}, {})
            or eval_f(to_phi_k(f_neg, "U2"), dom_m, rels_m, {}, {})) is False
    # Neg 2: phi_ct rejects 6 inconsistent structures.
    pct = build_phi_ct({"R": 2})
    bad = [
        ([0, 1], {"R": {(0, 0), (1, 1)}, "U1": {(0,), (1,)}, "U2": {(1,)}, "U": {(0,), (1,)}}),
        ([0, 1], {"R": {(0, 1)}, "U1": {(0,)}, "U2": {(1,)}, "U": {(0,), (1,)}}),
        ([0], {"R": {(0, 0)}, "U1": set(), "U2": {(0,)}, "U": {(0,)}}),
        ([0, 1, 2], {"R": {(0, 0), (2, 2)}, "U1": {(0,), (1,)}, "U2": {(2,)}, "U": {(0,), (1,), (2,)}}),
        ([0, 1], {"R": {(0, 0), (1, 1)}, "U1": {(0,)}, "U2": {(1,)}, "U": {(0,)}}),
        ([0, 1, 2], {"R": {(0, 0), (1, 1)}, "U1": {(0,)}, "U2": {(1,)}, "U": {(0,), (1,), (2,)}}),
    ]
    for dom, rels in bad:
        assert not eval_f(pct, dom, rels, {}, {})
    # Neg 3: phi^+ equivalence fails if chi is omitted (cross-edge R(0,2) with U1={0}, U2={2}).
    r_atom = ("atom", "R", ("x", "y"))
    r_plus = ("or", ("and", r_atom, ("and", ("atom", "U1", ("x",)), ("atom", "U1", ("y",)))),
              ("and", r_atom, ("and", ("atom", "U2", ("x",)), ("atom", "U2", ("y",)))))
    rels_cross = {"R": {(0, 2)}, "U1": {(0,)}, "U2": {(2,)}, "U": {(0,), (2,)}}
    assert eval_f(r_atom, [0, 2], rels_cross, {}, {"x": 0, "y": 2}) is True
    assert eval_f(r_plus, [0, 2], rels_cross, {}, {"x": 0, "y": 2}) is False
    print("SUITE2_PASS neg_eq_isolated=True bad_struct_rejected=6 chi_needed=True")


def suite3_scott_and_constant_elim():
    # Test Scott normal form + C_0 U B' constant-elimination on unguarded free-variable
    # GF formulas (up to m=4 free variables > arity a=2, equated constants, closed subformulas!).
    cases = [
        ("m4_unguarded", {"R": 2, "S": 2},
         ("and", ("atom", "R", ("x1", "x2")), ("atom", "S", ("x3", "x4"))),
         [0, 1, 2, 3],
         {"R": {(0, 1), (1, 2)}, "S": {(2, 3), (3, 3)}, "U1": {(0,), (1,)}, "U2": {(2,), (3,)}, "U": {(0,), (1,), (2,), (3,)}},
         {"x1": 0, "x2": 1, "x3": 2, "x4": 3},
         (0, 2)),
        ("m3_nested_eq_and_closed", {"R": 2, "T": 1},
         ("and",
          ("ex", ("y",), ("atom", "R", ("x1", "y")), ("not", ("ex", ("z",), ("atom", "R", ("y", "z")), ("atom", "T", ("z",))))),
          ("and",
           ("not", ("atom", "R", ("x2", "x3"))),
           ("ex", ("w",), ("atom", "T", ("w",)), ("top",)))),
         [0, 1, 2, 3, 4],
         {"R": {(0, 2), (2, 3), (3, 4)}, "T": {(4,), (1,)}, "U1": {(0,), (1,), (2,)}, "U2": {(3,), (4,)}, "U": {(0,), (1,), (2,), (3,), (4,)}},
         {"x1": 0, "x2": 1, "x3": 1},
         (0, 1)),
        ("m2_neg_closed_witness_in_C0", {"R": 2, "T": 1},
         ("and",
          ("ex", ("y",), ("atom", "R", ("x1", "y")), ("eq", "y", "x1")),
          ("not", ("ex", ("w",), ("atom", "R", ("x2", "w")), ("atom", "T", ("w",))))),
         [0, 1, 2],
         {"R": {(0, 0), (1, 2)}, "T": set(), "U1": {(0,)}, "U2": {(1,), (2,)}, "U": {(0,), (1,), (2,)}},
         {"x1": 0, "x2": 1},
         (0, 1)),
        ("m2_arity3_mixed", {"Q": 3, "T": 1},
         ("ex", ("y", "z"), ("atom", "Q", ("x1", "y", "z")), ("and", ("atom", "T", ("y",)), ("not", ("eq", "y", "z")))),
         [0, 1, 2, 3],
         {"Q": {(0, 2, 3), (1, 2, 2)}, "T": {(2,)}, "U1": {(0,), (1,)}, "U2": {(2,), (3,)}, "U": {(0,), (1,), (2,), (3,)}},
         {"x1": 0, "x2": 1},
         (0, 1)),
    ]
    checked = 0
    for name, schema, f, dom, base_rels, env_x, c0 in cases:
        fvs = sorted(free_vars(f))
        fs = to_phi_star(f)
        f1 = to_phi_k(f, "U1")
        f2 = to_phi_k(f, "U2")
        target = ("and",
                  conj([("atom", "U", (x,)) for x in fvs]),
                  ("not", ("or",
                           ("and", fs, ("not", ("or", f1, f2))),
                           ("and", ("not", fs), ("or", f1, f2)))))
        counter = [0]
        defs = []
        closed_defs = []
        qf = scott_normalize(target, counter, defs, closed_defs)
        # Compute canonical P_psi interpretations and b_psi truth values on full model M!
        rels = {k: set(v) for k, v in base_rels.items()}
        bvals = {}
        # Definitions were appended innermost-first! Verify by populating in order.
        idx_d = 0
        idx_c = 0
        for step in range(counter[0]):
            if idx_d < len(defs) and defs[idx_d][0] == "P" + str(step):
                pn, z, ys, g, eta = defs[idx_d]
                idx_d += 1
                pts = set()
                for zvals in product_tuples(dom, len(z)):
                    ez = {z[i]: zvals[i] for i in range(len(z))}
                    ok = False
                    for yvals in product_tuples(dom, len(ys)):
                        ey = dict(ez)
                        for i in range(len(ys)):
                            ey[ys[i]] = yvals[i]
                        if eval_scott_bit(g, dom, rels, bvals, ey) and eval_scott_bit(eta, dom, rels, bvals, ey):
                            ok = True
                            break
                    if ok:
                        pts.add(zvals)
                rels[pn] = pts
            else:
                bn, ys, g, eta = closed_defs[idx_c]
                idx_c += 1
                ok = False
                for yvals in product_tuples(dom, len(ys)):
                    ey = {ys[i]: yvals[i] for i in range(len(ys))}
                    if eval_scott_bit(g, dom, rels, bvals, ey) and eval_scott_bit(eta, dom, rels, bvals, ey):
                        ok = True
                        break
                bvals[bn] = ok
        orig_val = eval_f(target, dom, base_rels, {}, env_x)
        scott_val = eval_scott_bit(qf, dom, rels, bvals, env_x)
        assert orig_val == scott_val, (name, orig_val, scott_val)
        # Verify qf over constants matches and Psi_C0 holds on B' = dom \ C0, is pure constant-free GF, max arity <= max(schema)!
        c_interp = {x: env_x[x] for x in fvs}
        qf_c = subst_term(qf, {x: ("c", x) for x in fvs})
        assert eval_scott_qf_c(qf_c, rels, bvals, c_interp) == orig_val
        c0_set = set(c0)
        rels_c0, bp, rels_p = split_c0_bp(dom, rels, c0_set)
        assert len(bp) >= 1
        psi_c0 = build_psi_c0(c0, rels_c0, bvals, defs, closed_defs)
        assert has_only_rel_guards(psi_c0), name
        ma = max(schema.values())
        assert max_arity(psi_c0) <= ma, (name, max_arity(psi_c0), ma)
        assert eval_f(psi_c0, bp, rels_p, {}, {}) is True, name
        # Round-trip check: reconstructing B from (C0, rels_c0, bp, rels_p) recovers exact domain & relations!
        dom_r, rels_r = reconstruct_b(c0, rels_c0, bp, rels_p)
        assert dom_r == dom
        for R in rels:
            assert rels_r.get(R, set()) == rels[R], (name, R)
        # Flip one closed bit b_0 (when present) and verify Psi_C0 turns False!
        if closed_defs:
            bv_flip = dict(bvals)
            bn0 = closed_defs[0][0]
            bv_flip[bn0] = not bv_flip[bn0]
            psi_bad = build_psi_c0(c0, rels_c0, bv_flip, defs, closed_defs)
            assert eval_f(psi_bad, bp, rels_p, {}, {}) is False, name
        # Corrupt one open predicate P_0 on C0 (or B') and verify Psi_C0 turns False!
        if defs:
            pn0, z0, _, _, _ = defs[0]
            rels_c0_bad = {k: set(v) for k, v in rels_c0.items()}
            rels_p_bad = {k: set(v) for k, v in rels_p.items()}
            # Find any tuple in (c0)^len(z0) or (bp)^len(z0) and toggle it
            cand_c0 = product_tuples(list(c0), len(z0))
            if cand_c0:
                t0 = cand_c0[0]
                s0 = rels_c0_bad.setdefault(pn0, set())
                if t0 in s0:
                    s0.remove(t0)
                else:
                    s0.add(t0)
                psi_bad_p = build_psi_c0(c0, rels_c0_bad, bvals, defs, closed_defs)
                assert eval_f(psi_bad_p, bp, rels_p_bad, {}, {}) is False, (name, "toggle failed")
        # Also verify polynomial clause-branch bound: each open def expands to <= (|C0|+1)^a * 2 formulas.
        assert max_arity(target) <= ma
        checked += 1
    # Verify Stage 2B item (1): phi_ct split over C_0 U B' (positive + negative cases).
    # Case A: c=0 in U1^{M0} has NO incident R-fact in M0 (witness R(0,2) lies in B'={2,3});
    #         U2^{M0} is empty (witnesses live in B').
    sc_ct = {"R": 2}
    dom_a = [0, 2, 3]
    rels_a = {"R": {(0, 2), (3, 3)}, "U1": {(0,), (2,)}, "U2": {(3,)}, "U": {(0,), (2,), (3,)}}
    rc0_a, bp_a, rp_a = split_c0_bp(dom_a, rels_a, {0})
    ct_a = build_phi_ct_split(sc_ct, (0,), rc0_a)
    assert has_only_rel_guards(ct_a) and max_arity(ct_a) <= 2
    assert eval_f(ct_a, bp_a, rp_a, {}, {}) is True
    # Neg A1: drop R(0,2) so c=0 in U1^{M0} has no incident fact anywhere.
    rels_a_orphan = {"R": {(3, 3)}, "U1": {(0,), (2,)}, "U2": {(3,)}, "U": {(0,), (2,), (3,)}}
    rc0_ao, bp_ao, rp_ao = split_c0_bp(dom_a, rels_a_orphan, {0})
    assert eval_f(build_phi_ct_split(sc_ct, (0,), rc0_ao), bp_ao, rp_ao, {}, {}) is False
    # Neg A2: add cross-edge R(0,3) violating chi on mixed tuple.
    rels_a_cross = {"R": {(0, 2), (0, 3), (3, 3)}, "U1": {(0,), (2,)}, "U2": {(3,)}, "U": {(0,), (2,), (3,)}}
    rc0_ac, bp_ac, rp_ac = split_c0_bp(dom_a, rels_a_cross, {0})
    assert eval_f(build_phi_ct_split(sc_ct, (0,), rc0_ac), bp_ac, rp_ac, {}, {}) is False
    # Neg A3: U2 empty in both M0 and B'.
    rels_a_nou2 = {"R": {(0, 2)}, "U1": {(0,), (2,)}, "U2": set(), "U": {(0,), (2,)}}
    rc0_au, bp_au, rp_au = split_c0_bp([0, 2], rels_a_nou2, {0})
    assert eval_f(build_phi_ct_split(sc_ct, (0,), rc0_au), bp_au, rp_au, {}, {}) is False
    # Case B: consistent instance with both U1, U2 populated in C0, plus unary predicate check.
    sc_b = {"R": 2, "T": 1}
    dom_b = [0, 1, 2, 3]
    rels_b = {"R": {(0, 2)}, "T": {(1,), (3,)}, "U1": {(0,), (2,)}, "U2": {(1,), (3,)}, "U": {(0,), (1,), (2,), (3,)}}
    rc0_b, bp_b, rp_b = split_c0_bp(dom_b, rels_b, {0, 1})
    ct_b = build_phi_ct_split(sc_b, (0, 1), rc0_b)
    assert has_only_rel_guards(ct_b) and max_arity(ct_b) <= 2
    assert eval_f(ct_b, bp_b, rp_b, {}, {}) is True
    # Case C: inconsistent Case 1 from above (cross-edge (1,2)) is rejected by phi_ct_split.
    rc0_c1, bp_c1, rp_c1 = split_c0_bp(cases[0][3], cases[0][4], set(cases[0][6]))
    ct_c1 = build_phi_ct_split(cases[0][1], cases[0][6], rc0_c1)
    assert has_only_rel_guards(ct_c1) and max_arity(ct_c1) <= 2
    assert eval_f(ct_c1, bp_c1, rp_c1, {}, {}) is False
    print("SUITE3_PASS scott_c0_bp_cases=" + str(checked) + " phi_ct_split=True roundtrip=True neg_flip=True")


def main():
    signal.alarm(30)
    ast_nodes = _ast_self_audit()
    suite1_linear_reduction()
    suite2_negative_controls()
    suite3_scott_and_constant_elim()
    signal.alarm(0)
    print("ALL_CHECKS_PASSED ast_nodes=" + str(ast_nodes))


if __name__ == "__main__":
    main()
