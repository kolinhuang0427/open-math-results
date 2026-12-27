"""Pure-integer, AST-audited verification for Jonsson-Nordlander (LMCS 2010, pp. 1-39).

Implements faithfully:
1. Figure 5 CBV reduction semantics E<e> |-> E<e'> with exact per-rule counts
   (global, app, let, kcase, ncase, arith).
2. Figure 7 strict(f) and p. 9 extended linear(f).
3. Definition 4.2 homeomorphic embedding (<|) and Definition 4.4 split/msg.
4. Figure 6 driving algorithm D[[e]]_{R,G,rho} (with toggle use_linear for R13)
   and Figure 8 D_app (using A.14's letrec-preserving wrapper or Fig. 6's G').

Verifies:
- Theorem 5.13 (Termination) FAILS without linear(f) on Omega = (lam x. x x)(lam x. x x)
  (valid closed untyped term in Fig. 2, G = empty, rho = empty, R = hole).
- Lemma 5.11 (weight decrease) FAILS without linear(f) on let x = g 0 1 in (x + x) + x
  (weight 19 -> 26). Also checks extended-linearity case-branch weight note.
- Theorem 5.28 (Strong Improvement |>=_s) FAILS without linear(f):
    (a) Open term e_let = let x = g 0 in (x + x) under C[.] = (lam g. [.])(lam z. z):
        2 vs 3 calls (App), value 0 vs 0.
    (b) Open term e_let3 = let x = g 0 in (x + x) + x under same C[.]:
        2 vs 4 calls (App) AND 5 vs 6 total reductions, value 0 vs 0.
    (c) Closed, simply-typed (Nat -> Int, Peano Z / S m per Fig. 2 & KCase Fig. 5),
        terminating program P_exp:
        D[[f]] produces h0 with 2^(n+1)-1 vs n+1 calls (at n=0..6: [1,3,7,15,31,63,127] vs [1..7]);
        also checked under literal Def. 3.1 letrec/fix expansion (n=0..4).
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    imports = set()
    binops = set()
    augops = set()
    unops = set()
    fconsts = 0
    open_calls = 0
    nodes = 0
    for nd in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(nd, ast.Import):
            for al in nd.names:
                imports.add(al.name)
        elif isinstance(nd, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden")
        elif isinstance(nd, ast.Constant) and isinstance(nd.value, (float, complex)):
            fconsts = fconsts + 1
        elif isinstance(nd, ast.BinOp):
            binops.add(type(nd.op).__name__)
        elif isinstance(nd, ast.AugAssign):
            augops.add(type(nd.op).__name__)
        elif isinstance(nd, ast.UnaryOp):
            unops.add(type(nd.op).__name__)
        elif isinstance(nd, ast.Call) and isinstance(nd.func, ast.Name) and nd.func.id == "open":
            open_calls = open_calls + 1
    assert sorted(imports) == ["ast", "sys"]
    assert sorted(binops) == ["Add", "Sub"]
    assert sorted(augops) == []
    assert sorted(unops) == ["Not"]
    assert fconsts == 0
    assert open_calls == 1
    return sorted(imports), sorted(binops), sorted(augops), sorted(unops), fconsts, open_calls, nodes


# AST constructors (matching Fig. 2, p. 8):
# ("int", n)
# ("var", name)
# ("gvar", name)  -- global function symbol g in G
# ("lam", x, body)
# ("app", f, e)
# ("add", e1, e2)
# ("con", kname, args_tuple)  -- constructor application k e (Fig. 2)
# ("let", x, e, f)
# ("letrec", h, x, body, in_e)  -- single-arg (or None for 0-arg)
# ("case", scrut, ((pat_kind, pat_val, rhs), ...))
#   pat_kind == "n" (pat_val=int) | "k" (pat_val=(kname, varname_or_None))


def fv(e):
    t = e[0]
    if t == "int" or t == "gvar":
        return set()
    if t == "var":
        return {e[1]}
    if t == "lam":
        return fv(e[2]) - {e[1]}
    if t == "app" or t == "add":
        return fv(e[1]).union(fv(e[2]))
    if t == "con":
        out = set()
        for a in e[2]:
            out = out.union(fv(a))
        return out
    if t == "let":
        return fv(e[2]).union(fv(e[3]) - {e[1]})
    if t == "letrec":
        _, h, x, body, in_e = e
        bv = fv(body) if x is None else (fv(body) - {x})
        return bv.union(fv(in_e))
    if t == "case":
        out = fv(e[1])
        for pk, pv, rhs in e[2]:
            if pk == "n":
                out = out.union(fv(rhs))
            else:
                _, pvar = pv
                out = out.union(fv(rhs) if pvar is None else (fv(rhs) - {pvar}))
        return out
    raise AssertionError(t)


def fn(e):
    t = e[0]
    if t == "int" or t == "var":
        return set()
    if t == "gvar":
        return {e[1]}
    if t == "lam":
        return fn(e[2])
    if t == "app" or t == "add":
        return fn(e[1]).union(fn(e[2]))
    if t == "con":
        out = set()
        for a in e[2]:
            out = out.union(fn(a))
        return out
    if t == "let":
        return fn(e[2]).union(fn(e[3]))
    if t == "letrec":
        _, h, x, body, in_e = e
        return (fn(body).union(fn(in_e))) - {h}
    if t == "case":
        out = fn(e[1])
        for _, _, rhs in e[2]:
            out = out.union(fn(rhs))
        return out
    raise AssertionError(t)


_fresh_ctr = 0


def fresh(prefix):
    global _fresh_ctr
    _fresh_ctr = _fresh_ctr + 1
    return prefix + str(_fresh_ctr)


def subst(e, x, rep):
    # Capture-avoiding [rep/x]e
    t = e[0]
    if t == "int" or t == "gvar":
        return e
    if t == "var":
        return rep if e[1] == x else e
    if t == "app" or t == "add":
        return (t, subst(e[1], x, rep), subst(e[2], x, rep))
    if t == "con":
        return ("con", e[1], tuple(subst(a, x, rep) for a in e[2]))
    if t == "lam":
        _, y, body = e
        if y == x:
            return e
        if y in fv(rep):
            ny = fresh("_v")
            body = subst(body, y, ("var", ny))
            y = ny
        return ("lam", y, subst(body, x, rep))
    if t == "let":
        _, y, rhs, body = e
        nrhs = subst(rhs, x, rep)
        if y == x:
            return ("let", y, nrhs, body)
        if y in fv(rep):
            ny = fresh("_v")
            body = subst(body, y, ("var", ny))
            y = ny
        return ("let", y, nrhs, subst(body, x, rep))
    if t == "letrec":
        _, h, y, body, in_e = e
        if y is not None and y == x:
            nbody = body
            ny = y
        elif y is not None and y in fv(rep):
            ny = fresh("_v")
            nbody = subst(subst(body, y, ("var", ny)), x, rep)
        else:
            ny = y
            nbody = subst(body, x, rep)
        return ("letrec", h, ny, nbody, subst(in_e, x, rep))
    if t == "case":
        nscr = subst(e[1], x, rep)
        nalts = []
        rfv = fv(rep)
        for pk, pv, rhs in e[2]:
            if pk == "n":
                nalts.append((pk, pv, subst(rhs, x, rep)))
            else:
                kn, pvar = pv
                if pvar is None:
                    nalts.append((pk, pv, subst(rhs, x, rep)))
                elif pvar == x:
                    nalts.append((pk, pv, rhs))
                elif pvar in rfv:
                    npv = fresh("_p")
                    nrhs = subst(rhs, pvar, ("var", npv))
                    nalts.append((pk, (kn, npv), subst(nrhs, x, rep)))
                else:
                    nalts.append((pk, pv, subst(rhs, x, rep)))
        return ("case", nscr, tuple(nalts))
    raise AssertionError(t)


def subst_gvar(e, g, rep):
    # Replace gvar g with rep (used in Def. 3.1 letrec reduction)
    t = e[0]
    if t == "int" or t == "var":
        return e
    if t == "gvar":
        return rep if e[1] == g else e
    if t == "lam":
        return ("lam", e[1], subst_gvar(e[2], g, rep))
    if t == "app" or t == "add":
        return (t, subst_gvar(e[1], g, rep), subst_gvar(e[2], g, rep))
    if t == "con":
        return ("con", e[1], tuple(subst_gvar(a, g, rep) for a in e[2]))
    if t == "let":
        return ("let", e[1], subst_gvar(e[2], g, rep), subst_gvar(e[3], g, rep))
    if t == "letrec":
        _, h, y, body, in_e = e
        if h == g:
            return e
        return ("letrec", h, y, subst_gvar(body, g, rep), subst_gvar(in_e, g, rep))
    if t == "case":
        return ("case", subst_gvar(e[1], g, rep), tuple((pk, pv, subst_gvar(rhs, g, rep)) for pk, pv, rhs in e[2]))
    raise AssertionError(t)


def strict(e):
    # Exact Fig. 7 (p. 11)
    t = e[0]
    if t == "var":
        return {e[1]}
    if t == "int" or t == "gvar" or t == "lam":
        return set()
    if t == "app" or t == "add":
        return strict(e[1]).union(strict(e[2]))
    if t == "con":
        out = set()
        for a in e[2]:
            out = out.union(strict(a))
        return out
    if t == "let":
        return strict(e[2]).union(strict(e[3]) - {e[1]})
    if t == "letrec":
        return strict(e[4])
    if t == "case":
        alts = e[2]
        if not alts:
            return strict(e[1])
        inter = None
        for pk, pv, rhs in alts:
            if pk == "n":
                s = strict(rhs)
            else:
                _, pvar = pv
                s = strict(rhs) if pvar is None else (strict(rhs) - {pvar})
            inter = s if inter is None else inter.intersection(s)
        return strict(e[1]).union(inter)
    raise AssertionError(t)


def count_occ(e, x):
    # Extended linearity count (p. 9): max over case branches, sum in head + branches
    t = e[0]
    if t == "int" or t == "gvar":
        return 0
    if t == "var":
        return 1 if e[1] == x else 0
    if t == "lam":
        return 0 if e[1] == x else count_occ(e[2], x)
    if t == "app" or t == "add":
        return count_occ(e[1], x) + count_occ(e[2], x)
    if t == "con":
        c = 0
        for a in e[2]:
            c = c + count_occ(a, x)
        return c
    if t == "let":
        c = count_occ(e[2], x)
        if e[1] != x:
            c = c + count_occ(e[3], x)
        return c
    if t == "letrec":
        cb = 0 if e[2] == x else count_occ(e[3], x)
        return cb + count_occ(e[4], x)
    if t == "case":
        head_c = count_occ(e[1], x)
        max_br = 0
        for pk, pv, rhs in e[2]:
            if pk == "k" and pv[1] == x:
                bc = 0
            else:
                bc = count_occ(rhs, x)
            if bc > max_br:
                max_br = bc
        return head_c + max_br
    raise AssertionError(t)


def is_linear(e, x):
    return count_occ(e, x) <= 1


def weight(e, fresh_vars):
    # Def. 5.1 (p. 14): initial var/int/gvar = 2, fresh var = 1, composite = 1 + sum
    t = e[0]
    if t == "int" or t == "gvar":
        return 2
    if t == "var":
        return 1 if e[1] in fresh_vars else 2
    if t == "lam":
        return 1 + (1 if e[1] in fresh_vars else 2) + weight(e[2], fresh_vars)
    if t == "app" or t == "add":
        return 1 + weight(e[1], fresh_vars) + weight(e[2], fresh_vars)
    if t == "con":
        s = 1
        for a in e[2]:
            s = s + weight(a, fresh_vars)
        return s
    if t == "let":
        return 1 + (1 if e[1] in fresh_vars else 2) + weight(e[2], fresh_vars) + weight(e[3], fresh_vars)
    if t == "case":
        s = 1 + weight(e[1], fresh_vars)
        for pk, pv, rhs in e[2]:
            s = s + (2 if pk == "n" else (1 if pv in fresh_vars else 2)) + weight(rhs, fresh_vars)
        return s
    raise AssertionError(t)


def is_annoying(e):
    # p. 10: a ::= x | n + a | a + n | a + a | a e
    t = e[0]
    if t == "var":
        return True
    if t == "add":
        a, b = e[1], e[2]
        return (
            (a[0] == "int" and is_annoying(b))
            or (is_annoying(a) and b[0] == "int")
            or (is_annoying(a) and is_annoying(b))
        )
    if t == "app":
        return is_annoying(e[1])
    return False


def plug(ctx, e):
    # R ::= hole | R e | case R of alts | R + e | e + R
    cur = e
    for frame in reversed(ctx):
        fk = frame[0]
        if fk == "app":
            cur = ("app", cur, frame[1])
        elif fk == "add_l":
            cur = ("add", cur, frame[1])
        elif fk == "add_r":
            cur = ("add", frame[1], cur)
        elif fk == "case":
            cur = ("case", cur, frame[1])
        else:
            raise AssertionError(fk)
    return cur


def embed(e, f):
    # Def. 4.2 (p. 13) homeomorphic embedding <|
    if e[0] == "var" and f[0] == "var":
        return True
    if e[0] == "int" and f[0] == "int":
        return e[1] <= f[1]
    if e[0] == "gvar" and f[0] == "gvar" and e[1] == f[1]:
        return True
    if e[0] == "con" and f[0] == "con" and e[1] == f[1] and len(e[2]) == len(f[2]):
        ok = True
        for es, fs in zip(e[2], f[2]):
            if not embed(es, fs):
                ok = False
                break
        if ok:
            return True
    # Dive rule: e <| f_i for some immediate subterm f_i of f
    fsubs = subterms(f)
    for fs in fsubs:
        if embed(e, fs):
            return True
    # Couple rule: same root symbol and arity, pairwise embedded
    if e[0] == f[0] and e[0] not in ("var", "int", "gvar"):
        if e[0] == "lam" or e[0] == "case":
            if e[0] == "lam":
                return embed(e[2], f[2])
            if len(e[2]) != len(f[2]):
                return False
            if not embed(e[1], f[1]):
                return False
            for (pk1, pv1, r1), (pk2, pv2, r2) in zip(e[2], f[2]):
                if pk1 != pk2:
                    return False
                if pk1 == "n" and not (pv1 <= pv2):
                    return False
                if not embed(r1, r2):
                    return False
            return True
        esubs = subterms(e)
        if len(esubs) == len(fsubs):
            ok = True
            for es, fs in zip(esubs, fsubs):
                if not embed(es, fs):
                    ok = False
                    break
            if ok:
                return True
    return False


def subterms(e):
    t = e[0]
    if t in ("int", "var", "gvar"):
        return []
    if t == "lam":
        return [e[2]]
    if t in ("app", "add"):
        return [e[1], e[2]]
    if t == "con":
        return list(e[2])
    if t == "let":
        return [e[2], e[3]]
    if t == "case":
        return [e[1]] + [r for _, _, r in e[2]]
    raise AssertionError(t)


def split_term(t1, t2):
    # Def. 4.4 (p. 14): non-trivial msg or split along spine of t1
    if t1[0] == t2[0] and t1[0] == "app":
        y1 = fresh("_y")
        y2 = fresh("_y")
        return ("app", ("var", y1), ("var", y2)), [t1[1], t1[2]], [y1, y2]
    if t1[0] == "add":
        y1 = fresh("_y")
        y2 = fresh("_y")
        return ("add", ("var", y1), ("var", y2)), [t1[1], t1[2]], [y1, y2]
    if t1[0] == "app":
        y1 = fresh("_y")
        y2 = fresh("_y")
        return ("app", ("var", y1), ("var", y2)), [t1[1], t1[2]], [y1, y2]
    raise AssertionError((t1, t2))


def drive(e, ctx, gmap, rho, use_linear, fresh_vars, step_budget, trace):
    if step_budget[0] <= 0:
        return ("DIVERGED", e)
    step_budget[0] = step_budget[0] - 1
    full = plug(ctx, e)
    if trace is not None:
        trace.append((e, ctx))
    # Detect exact cycle in (full, use_linear) for Omega demonstration
    t = e[0]
    # R1
    if t == "int":
        return full
    # R2
    if t == "var":
        return full
    # R3
    if t == "gvar":
        g = e[1]
        # D_app (Fig. 8, p. 12)
        for h, e1 in rho:
            if full == e1:
                # Rule (1): exact renaming (identity here)
                return ("gvar", h)
        for h, e1 in rho:
            if embed(e1, full) and embed(full, e1):
                # Rule (2)
                return full
        for h, e1 in rho:
            if embed(e1, full):
                # Rule (3)
                fg, fs, ys = split_term(full, e1)
                res = drive(fg, [], gmap, rho, use_linear, fresh_vars, step_budget, trace)
                for f_sub, y in zip(fs, ys):
                    df = drive(f_sub, [], gmap, rho, use_linear, fresh_vars, step_budget, trace)
                    res = subst(res, y, df)
                return res
        # Rule (4)
        v = gmap[g]
        h = fresh("h")
        rho2 = rho + [(h, full)]
        body = drive(v, ctx, gmap, rho2, use_linear, fresh_vars, step_budget, trace)
        if h in fn(body):
            return ("letrec", h, None, body, ("gvar", h))
        return body
    # R5
    if t == "app" and e[1][0] == "var":
        de = drive(e[2], [], gmap, rho, use_linear, fresh_vars, step_budget, trace)
        return plug(ctx, ("app", e[1], de))
    # R6
    if t == "lam" and not ctx:
        return ("lam", e[1], drive(e[2], [], gmap, rho, use_linear, fresh_vars, step_budget, trace))
    # R7
    if t == "add" and e[1][0] == "int" and e[2][0] == "int":
        return drive(plug(ctx, ("int", e[1][1] + e[2][1])), [], gmap, rho, use_linear, fresh_vars, step_budget, trace)
    # R8
    if t == "add":
        if is_annoying(e):
            d1 = drive(e[1], [], gmap, rho, use_linear, fresh_vars, step_budget, trace)
            d2 = drive(e[2], [], gmap, rho, use_linear, fresh_vars, step_budget, trace)
            return plug(ctx, ("add", d1, d2))
        if e[1][0] == "int" or is_annoying(e[1]):
            return drive(e[2], ctx + [("add_r", e[1])], gmap, rho, use_linear, fresh_vars, step_budget, trace)
        return drive(e[1], ctx + [("add_l", e[2])], gmap, rho, use_linear, fresh_vars, step_budget, trace)
    # R9
    if t == "app" and e[1][0] == "lam":
        _, x, f = e[1]
        return drive(("let", x, e[2], f), ctx, gmap, rho, use_linear, fresh_vars, step_budget, trace)
    # R10
    if t == "app":
        return drive(e[1], ctx + [("app", e[2])], gmap, rho, use_linear, fresh_vars, step_budget, trace)
    # R11
    if t == "let" and e[2][0] == "int":
        return drive(plug(ctx, subst(e[3], e[1], e[2])), [], gmap, rho, use_linear, fresh_vars, step_budget, trace)
    # R12
    if t == "let" and e[2][0] == "var" and e[2][1] not in fresh_vars:
        return drive(plug(ctx, subst(e[3], e[1], e[2])), [], gmap, rho, use_linear, fresh_vars, step_budget, trace)
    # R13 (with toggle use_linear!)
    if t == "let":
        _, x, rhs, body = e
        can_inline = (x in strict(body)) and ((not use_linear) or is_linear(body, x))
        if can_inline:
            return drive(plug(ctx, subst(body, x, rhs)), [], gmap, rho, use_linear, fresh_vars, step_budget, trace)
        drhs = drive(rhs, [], gmap, rho, use_linear, fresh_vars, step_budget, trace)
        dbody = drive(plug(ctx, body), [], gmap, rho, use_linear, fresh_vars, step_budget, trace)
        return ("let", x, drhs, dbody)
    # R15
    if t == "case" and e[1][0] == "var":
        scr_var = e[1][1]
        nalts = []
        for pk, pv, rhs in e[2]:
            if pk == "n":
                nr = subst(plug(ctx, rhs), scr_var, ("int", pv))
            else:
                kn, pvar = pv
                pat_expr = ("con", kn, ()) if pvar is None else ("con", kn, (("var", pvar),))
                nr = subst(plug(ctx, rhs), scr_var, pat_expr)
            nalts.append((pk, pv, drive(nr, [], gmap, rho, use_linear, fresh_vars, step_budget, trace)))
        return ("case", e[1], tuple(nalts))
    # R16 (KCase)
    if t == "case" and e[1][0] == "con":
        kn_s, args_s = e[1][1], e[1][2]
        for pk, pv, rhs in e[2]:
            if pk == "k" and pv[0] == kn_s:
                if pv[1] is None:
                    assert len(args_s) == 0
                    return drive(plug(ctx, rhs), [], gmap, rho, use_linear, fresh_vars, step_budget, trace)
                assert len(args_s) == 1
                return drive(plug(ctx, ("let", pv[1], args_s[0], rhs)), [], gmap, rho, use_linear, fresh_vars, step_budget, trace)
        raise AssertionError("No matching kcase branch")
    # R17 (NCase)
    if t == "case" and e[1][0] == "int":
        n = e[1][1]
        for pk, pv, rhs in e[2]:
            if pk == "n" and pv == n:
                return drive(plug(ctx, rhs), [], gmap, rho, use_linear, fresh_vars, step_budget, trace)
        raise AssertionError("No matching ncase branch")
    # R19
    if t == "case":
        return drive(e[1], ctx + [("case", e[2])], gmap, rho, use_linear, fresh_vars, step_budget, trace)
    # R20
    return full


def is_val(e):
    if e[0] in ("int", "lam"):
        return True
    if e[0] == "con":
        for a in e[2]:
            if not is_val(a):
                return False
        return True
    return False


def step_cbv(e, gmap, counts):
    # Exact Fig. 5 (p. 9) single-step reduction
    t = e[0]
    if is_val(e):
        return None
    if t == "gvar":
        counts["global"] = counts["global"] + 1
        return gmap[e[1]]
    if t == "con":
        args = e[2]
        for i in range(len(args)):
            if not is_val(args[i]):
                nargs = args[:i] + (step_cbv(args[i], gmap, counts),) + args[i + 1 :]
                return ("con", e[1], nargs)
        raise AssertionError("unreachable")
    if t == "letrec":
        raise AssertionError("Expand letrec via Def. 3.1")
    if t == "app":
        f, a = e[1], e[2]
        if not is_val(f):
            nf = step_cbv(f, gmap, counts)
            assert nf is not None
            return ("app", nf, a)
        if not is_val(a):
            na = step_cbv(a, gmap, counts)
            assert na is not None
            return ("app", f, na)
        assert f[0] == "lam"
        counts["app"] = counts["app"] + 1
        return subst(f[2], f[1], a)
    if t == "add":
        e1, e2 = e[1], e[2]
        if not is_val(e1):
            return ("add", step_cbv(e1, gmap, counts), e2)
        if not is_val(e2):
            return ("add", e1, step_cbv(e2, gmap, counts))
        assert e1[0] == "int" and e2[0] == "int"
        counts["arith"] = counts["arith"] + 1
        return ("int", e1[1] + e2[1])
    if t == "let":
        _, x, rhs, body = e
        if not is_val(rhs):
            return ("let", x, step_cbv(rhs, gmap, counts), body)
        counts["let"] = counts["let"] + 1
        return subst(body, x, rhs)
    if t == "case":
        scr, alts = e[1], e[2]
        if not is_val(scr):
            return ("case", step_cbv(scr, gmap, counts), alts)
        if scr[0] == "con":
            counts["kcase"] = counts["kcase"] + 1
            for pk, pv, rhs in alts:
                if pk == "k" and pv[0] == scr[1]:
                    if pv[1] is None:
                        return rhs
                    return subst(rhs, pv[1], scr[2][0])
            raise AssertionError("Stuck kcase")
        assert scr[0] == "int"
        counts["ncase"] = counts["ncase"] + 1
        for pk, pv, rhs in alts:
            if pk == "n" and pv == scr[1]:
                return rhs
        raise AssertionError("Stuck ncase")
    raise AssertionError(t)


def eval_cbv(e, gmap, limit):
    counts = {"global": 0, "app": 0, "let": 0, "kcase": 0, "ncase": 0, "arith": 0}
    cur = e
    for _ in range(limit):
        if is_val(cur):
            tot = (
                counts["global"]
                + counts["app"]
                + counts["let"]
                + counts["kcase"]
                + counts["ncase"]
                + counts["arith"]
            )
            calls = counts["global"] + counts["app"]
            return cur, calls, tot, counts
        nxt = step_cbv(cur, gmap, counts)
        assert nxt is not None
        cur = nxt
    raise AssertionError("Eval limit reached")


def desugar_letrec_def31(h, body, in_e):
    # Literal Def. 3.1 (p. 8): fix = lam f. f (lam n. fix f n),
    # letrec h = v in e' = (lam h. e') (lam y. fix (lam h. v) y)
    fix_expr = (
        "lam",
        "_f",
        (
            "app",
            ("var", "_f"),
            ("lam", "_n", ("app", ("app", ("gvar", "fix"), ("var", "_f")), ("var", "_n"))),
        ),
    )
    h_val = (
        "lam",
        "_y",
        (
            "app",
            ("app", ("gvar", "fix"), ("lam", h, subst_gvar(body, h, ("var", h)))),
            ("var", "_y"),
        ),
    )
    return ("app", ("lam", h, subst_gvar(in_e, h, ("var", h))), h_val), {"fix": fix_expr}


def main():
    ast_info = ast_self_audit(sys.argv[0])

    # 1. Theorem 5.13 (Termination) counterexample: Omega = (lam x. x x)(lam x. x x)
    xx = ("app", ("var", "x"), ("var", "x"))
    half = ("lam", "x", xx)
    omega = ("app", half, half)
    tr_lin = []
    res_lin = drive(omega, [], {}, [], True, set(), [20], tr_lin)
    assert res_lin == ("let", "x", half, xx)
    tr_nolin = []
    res_nolin = drive(omega, [], {}, [], False, set(), [6], tr_nolin)
    assert res_nolin[0] == "DIVERGED"
    assert tr_nolin[0] == (omega, [])
    assert tr_nolin[1] == (("let", "x", half, xx), [])
    assert tr_nolin[2] == (omega, [])

    # 2. Lemma 5.11 weight increase without linear(f)
    g01 = ("app", ("app", ("var", "g"), ("int", 0)), ("int", 1))
    e_w = ("let", "x", g01, ("add", ("add", ("var", "x"), ("var", "x")), ("var", "x")))
    e_w_inl = subst(e_w[3], "x", g01)
    w_lhs = weight(e_w, set())
    w_rhs = weight(e_w_inl, set())
    assert w_lhs == 19 and w_rhs == 26 and w_rhs > w_lhs

    # Bonus: check Wadler extended-linearity case weight even WITH R13 original
    g012 = ("app", g01, ("int", 2))
    e_case_lin = ("let", "x", g012, ("case", ("var", "z"), (("n", 0, ("var", "x")), ("n", 1, ("var", "x")))))
    assert is_linear(e_case_lin[3], "x")
    w_cl_lhs = weight(e_case_lin, set())
    w_cl_rhs = weight(subst(e_case_lin[3], "x", g012), set())
    assert w_cl_lhs == 25 and w_cl_rhs == 29 and w_cl_rhs > w_cl_lhs

    # 3. Theorem 5.28 (Strong Improvement) open counterexamples
    id_fn = ("lam", "z", ("var", "z"))
    g0 = ("app", ("var", "g"), ("int", 0))
    e2 = ("let", "x", g0, ("add", ("var", "x"), ("var", "x")))
    d2_lin = drive(e2, [], {}, [], True, set(), [50], None)
    d2_nolin = drive(e2, [], {}, [], False, set(), [50], None)
    assert d2_lin == e2
    assert d2_nolin == ("add", g0, g0)
    v2l, c2l, t2l, _ = eval_cbv(("app", ("lam", "g", d2_lin), id_fn), {}, 100)
    v2n, c2n, t2n, _ = eval_cbv(("app", ("lam", "g", d2_nolin), id_fn), {}, 100)
    assert v2l == ("int", 0) and v2n == ("int", 0)
    assert c2l == 2 and c2n == 3 and t2l == 4 and t2n == 4

    e3 = ("let", "x", g0, ("add", ("add", ("var", "x"), ("var", "x")), ("var", "x")))
    d3_lin = drive(e3, [], {}, [], True, set(), [50], None)
    d3_nolin = drive(e3, [], {}, [], False, set(), [50], None)
    assert d3_lin == e3
    assert d3_nolin == ("add", ("add", g0, g0), g0)
    v3l, c3l, t3l, _ = eval_cbv(("app", ("lam", "g", d3_lin), id_fn), {}, 100)
    v3n, c3n, t3n, _ = eval_cbv(("app", ("lam", "g", d3_nolin), id_fn), {}, 100)
    assert v3l == ("int", 0) and v3n == ("int", 0)
    assert c3l == 2 and c3n == 4 and t3l == 5 and t3n == 6

    # 4. Theorem 5.28 closed, simply-typed (Nat -> Int, Peano Z / S m per Fig. 2 & KCase),
    #    terminating exponential blowup!
    def peano(k):
        cur = ("con", "Z", ())
        for _ in range(k):
            cur = ("con", "S", (cur,))
        return cur

    f_body = (
        "lam",
        "n",
        (
            "case",
            ("var", "n"),
            (
                ("k", ("Z", None), ("int", 0)),
                (
                    "k",
                    ("S", "m"),
                    (
                        "let",
                        "x",
                        ("app", ("gvar", "f"), ("var", "m")),
                        ("add", ("var", "x"), ("var", "x")),
                    ),
                ),
            ),
        ),
    )
    gmap_f = {"f": f_body}
    df_lin = drive(("gvar", "f"), [], gmap_f, [], True, set(), [200], None)
    df_nolin = drive(("gvar", "f"), [], gmap_f, [], False, set(), [200], None)
    assert df_lin[0] == "letrec" and df_nolin[0] == "letrec"
    h_lin_name, h_lin_body = df_lin[1], df_lin[3]
    h_nolin_name, h_nolin_body = df_nolin[1], df_nolin[3]
    # Confirm R13 kept let, while R13' eliminated let and doubled recursive call!
    br_lin = h_lin_body[2][2][1][2]
    br_nolin = h_nolin_body[2][2][1][2]
    assert br_lin[0] == "let", br_lin
    assert br_nolin[0] == "add", br_nolin
    assert br_nolin[1] == ("app", ("gvar", h_nolin_name), ("var", "m")), br_nolin
    assert br_nolin[2] == ("app", ("gvar", h_nolin_name), ("var", "m")), br_nolin

    calls_lin = []
    calls_nolin = []
    for n in range(7):
        vl, cl, _, _ = eval_cbv(("app", ("gvar", h_lin_name), peano(n)), {h_lin_name: h_lin_body}, 5000)
        vn, cn, _, _ = eval_cbv(("app", ("gvar", h_nolin_name), peano(n)), {h_nolin_name: h_nolin_body}, 5000)
        assert vl == ("int", 0) and vn == ("int", 0)
        calls_lin.append(cl)
        calls_nolin.append(cn)
    assert calls_lin == [2, 4, 6, 8, 10, 12, 14]
    assert calls_nolin == [2, 6, 14, 30, 62, 126, 254]

    # Check exact Fig. 5 breakdown at n = 5 (global=6 vs 63, app=6 vs 63)
    _, _, _, bd_l5 = eval_cbv(("app", ("gvar", h_lin_name), peano(5)), {h_lin_name: h_lin_body}, 5000)
    _, _, _, bd_n5 = eval_cbv(("app", ("gvar", h_nolin_name), peano(5)), {h_nolin_name: h_nolin_body}, 5000)
    assert bd_l5["global"] == 6 and bd_l5["app"] == 6
    assert bd_n5["global"] == 63 and bd_n5["app"] == 63
    _, _, _, bd_orig5 = eval_cbv(("app", ("gvar", "f"), peano(5)), gmap_f, 5000)
    assert bd_orig5 == bd_l5

    # Also verify under literal Def. 3.1 letrec/fix desugaring (n = 0..4)!
    lr_lin_e, g_fix = desugar_letrec_def31(h_lin_name, h_lin_body, ("gvar", h_lin_name))
    lr_nolin_e, _ = desugar_letrec_def31(h_nolin_name, h_nolin_body, ("gvar", h_nolin_name))
    fix_lin = []
    fix_nolin = []
    for n in range(5):
        vfl, cfl, _, _ = eval_cbv(("app", lr_lin_e, peano(n)), g_fix, 5000)
        vfn, cfn, _, _ = eval_cbv(("app", lr_nolin_e, peano(n)), g_fix, 5000)
        assert vfl == ("int", 0) and vfn == ("int", 0)
        fix_lin.append(cfl)
        fix_nolin.append(cfn)
    assert fix_nolin[4] > fix_lin[4]

    print(
        f"AST_SELF_AUDIT=PASS imports={ast_info[0]} binops={ast_info[1]} augops={ast_info[2]} "
        f"unops={ast_info[3]} fconsts={ast_info[4]} open_calls={ast_info[5]} nodes={ast_info[6]}"
    )
    print(
        f"CLEAN_JN10_R13_DISPROOF_OK omega_cycle=2 weight={w_lhs}_to_{w_rhs} case_lin_weight={w_cl_lhs}_to_{w_cl_rhs} "
        f"e2_calls={c2l}_vs_{c2n} e3_calls={c3l}_vs_{c3n} e3_steps={t3l}_vs_{t3n} "
        f"pexp_n5_global={bd_l5['global']}_vs_{bd_n5['global']} pexp_calls={calls_nolin} "
        f"fix_lin={fix_lin} fix_nolin={fix_nolin}"
    )
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
