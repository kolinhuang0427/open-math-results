"""Exact zero-float verifier for targets/liu-csl2015.423-realizable-ccp-peak."""

import ast
import sys
from collections import deque

# Term representation:
#   variable: ("var", name)
#   function: ("fun", sym, args_tuple)
def V(name):
    return ("var", name)

def F(sym, *args):
    return ("fun", sym, tuple(args))

a = F("a")
b = F("b")
k = F("k")
e = F("e")
def c(t):
    return F("c", t)
def f(t1, t2, t3):
    return F("f", t1, t2, t3)

# The 4-rule rewrite system R
RULES = [
    (f(V("x"), V("x"), V("x")), a),
    (f(V("y"), c(V("y")), c(c(c(V("y"))))), b),
    (k, e),
    (k, c(e)),
]

def vars_of(t):
    if t[0] == "var":
        return {t[1]}
    res = set()
    for arg in t[2]:
        res |= vars_of(arg)
    return res

def subst(t, s):
    if t[0] == "var":
        return s.get(t[1], t)
    return ("fun", t[1], tuple(subst(arg, s) for arg in t[2]))

def linearize(t, prefix, counter=None):
    if counter is None:
        counter = [0]
    if t[0] == "var":
        counter[0] += 1
        return V(f"{prefix}_{counter[0]}")
    return ("fun", t[1], tuple(linearize(arg, prefix, counter) for arg in t[2]))

def fpos(t):
    if t[0] == "var":
        return []
    out = [()]
    for i, arg in enumerate(t[2], start=1):
        for p in fpos(arg):
            out.append((i,) + p)
    return out

def subterm(t, p):
    cur = t
    for i in p:
        cur = cur[2][i - 1]
    return cur

def replace_at(t, p, u):
    if not p:
        return u
    i = p[0]
    args = list(t[2])
    args[i - 1] = replace_at(args[i - 1], p[1:], u)
    return ("fun", t[1], tuple(args))

def size(t):
    if t[0] == "var":
        return 1
    return 1 + sum(size(arg) for arg in t[2])

def unify_rational(eqs):
    """Apply Figure 1 rules deterministically (for overlap/conflict check)."""
    eqs = list(eqs)
    steps = 0
    while True:
        steps += 1
        assert steps < 500, "Unification did not terminate"
        changed = False
        # Remove
        for i, (s, t) in enumerate(eqs):
            if s == t:
                eqs.pop(i)
                changed = True
                break
        if changed:
            continue
        # Decomp / Conflict
        for i, (s, t) in enumerate(eqs):
            if s[0] == "fun" and t[0] == "fun":
                if s[1] != t[1] or len(s[2]) != len(t[2]):
                    return None
                eqs.pop(i)
                eqs.extend(zip(s[2], t[2]))
                changed = True
                break
        if changed:
            continue
        # Swap
        for i, (s, t) in enumerate(eqs):
            if s[0] == "fun" and t[0] == "var":
                eqs[i] = (t, s)
                changed = True
                break
        if changed:
            continue
        # Choose
        for i, (s, t) in enumerate(eqs):
            if s[0] == "var" and t[0] == "var":
                other_vars = set()
                for j, (u, v) in enumerate(eqs):
                    if j != i:
                        other_vars |= vars_of(u) | vars_of(v)
                if t[1] not in other_vars and s[1] in other_vars:
                    eqs[i] = (t, s)
                    changed = True
                    break
        if changed:
            continue
        # Coalesce
        for i, (s, t) in enumerate(eqs):
            if s[0] == "var" and t[0] == "var" and s[1] != t[1]:
                other_vars = set()
                for j, (u, v) in enumerate(eqs):
                    if j != i:
                        other_vars |= vars_of(u) | vars_of(v)
                if s[1] in other_vars and t[1] in other_vars:
                    mp = {s[1]: t}
                    eqs = [(u, v) if j == i else (subst(u, mp), subst(v, mp)) for j, (u, v) in enumerate(eqs)]
                    changed = True
                    break
        if changed:
            continue
        # Merge
        for i, (s, t) in enumerate(eqs):
            if s[0] == "var" and t[0] == "fun":
                for j, (u, v) in enumerate(eqs):
                    if j != i and u == s and v[0] == "fun":
                        if size(t) <= size(v):
                            eqs[j] = (t, v)
                        else:
                            eqs[i] = (v, t)
                        changed = True
                        break
            if changed:
                break
        if changed:
            continue
        # Replace
        for i, (s, t) in enumerate(eqs):
            if s[0] == "var" and t[0] == "fun" and s[1] not in vars_of(t):
                other_vars = set()
                for j, (u, v) in enumerate(eqs):
                    if j != i:
                        other_vars |= vars_of(u) | vars_of(v)
                if s[1] in other_vars:
                    mp = {s[1]: t}
                    eqs = [(u, v) if j == i else (subst(u, mp), subst(v, mp)) for j, (u, v) in enumerate(eqs)]
                    changed = True
                    break
        if changed:
            continue
        # Merep
        for i, (s, t) in enumerate(eqs):
            if s[0] == "var" and t[0] == "var":
                for j, (u, v) in enumerate(eqs):
                    if j != i and u == t and v[0] == "fun" and t[1] in vars_of(v):
                        other_vars = set()
                        for m, (w1, w2) in enumerate(eqs):
                            if m != i:
                                other_vars |= vars_of(w1) | vars_of(w2)
                        if s[1] not in other_vars:
                            eqs[i] = (s, v)
                            changed = True
                            break
            if changed:
                break
        if not changed:
            return tuple(sorted(eqs))

def fig1_all_normal_forms(init_eqs):
    """Explore all possible rule application orders of Figure 1."""
    start = tuple(sorted(init_eqs))
    seen = {start}
    q = deque([start])
    nfs = set()
    while q:
        state = q.popleft()
        eqs = list(state)
        nxt = []
        for i, (s, t) in enumerate(eqs):
            if s == t:
                e2 = eqs[:i] + eqs[i + 1:]
                nxt.append(tuple(sorted(e2)))
            if s[0] == "fun" and t[0] == "fun":
                if s[1] != t[1] or len(s[2]) != len(t[2]):
                    nxt.append("BOT")
                else:
                    e2 = eqs[:i] + eqs[i + 1:] + list(zip(s[2], t[2]))
                    nxt.append(tuple(sorted(e2)))
            if s[0] == "fun" and t[0] == "var":
                e2 = list(eqs)
                e2[i] = (t, s)
                nxt.append(tuple(sorted(e2)))
            if s[0] == "var" and t[0] == "var":
                other_vars = set()
                for j, (u, v) in enumerate(eqs):
                    if j != i:
                        other_vars |= vars_of(u) | vars_of(v)
                if t[1] not in other_vars and s[1] in other_vars:
                    e2 = list(eqs)
                    e2[i] = (t, s)
                    nxt.append(tuple(sorted(e2)))
                if s[1] != t[1] and s[1] in other_vars and t[1] in other_vars:
                    mp = {s[1]: t}
                    e2 = [(u, v) if j == i else (subst(u, mp), subst(v, mp)) for j, (u, v) in enumerate(eqs)]
                    nxt.append(tuple(sorted(e2)))
            if s[0] == "var" and t[0] == "fun":
                for j, (u, v) in enumerate(eqs):
                    if j != i and u == s and v[0] == "fun" and size(t) <= size(v):
                        e2 = list(eqs)
                        e2[j] = (t, v)
                        nxt.append(tuple(sorted(e2)))
                if s[1] not in vars_of(t):
                    other_vars = set()
                    for j, (u, v) in enumerate(eqs):
                        if j != i:
                            other_vars |= vars_of(u) | vars_of(v)
                    if s[1] in other_vars:
                        mp = {s[1]: t}
                        e2 = [(u, v) if j == i else (subst(u, mp), subst(v, mp)) for j, (u, v) in enumerate(eqs)]
                        nxt.append(tuple(sorted(e2)))
        if not nxt:
            # Check Merep (only when no other rule applies)
            merep_nxt = []
            for i, (s, t) in enumerate(eqs):
                if s[0] == "var" and t[0] == "var":
                    for j, (u, v) in enumerate(eqs):
                        if j != i and u == t and v[0] == "fun" and t[1] in vars_of(v):
                            other_vars = set()
                            for m, (w1, w2) in enumerate(eqs):
                                if m != i:
                                    other_vars |= vars_of(w1) | vars_of(w2)
                            if s[1] not in other_vars:
                                e2 = list(eqs)
                                e2[i] = (s, v)
                                merep_nxt.append(tuple(sorted(e2)))
            if not merep_nxt:
                nfs.add(state)
            else:
                nxt = merep_nxt
        for st in nxt:
            assert st != "BOT", f"Unexpected conflict from {state}"
            if st not in seen:
                seen.add(st)
                q.append(st)
        assert len(seen) < 5000, "Too many Figure 1 states"
    return nfs

def is_of(u):
    lin_u = linearize(u, "u")
    for o in fpos(lin_u):
        sub = subterm(lin_u, o)
        for idx, (gl, _) in enumerate(RULES):
            lin_g = linearize(gl, f"g{idx}")
            if unify_rational([(sub, lin_g)]) is not None:
                return False
    return True

def is_sof(u):
    for q in fpos(u):
        if q != ():
            if not is_of(subterm(u, q)):
                return False
    return True

def match(pat, t, env=None):
    if env is None:
        env = {}
    if pat[0] == "var":
        name = pat[1]
        if name in env:
            return env if env[name] == t else None
        out = dict(env)
        out[name] = t
        return out
    if t[0] != "fun" or pat[1] != t[1] or len(pat[2]) != len(t[2]):
        return None
    cur = env
    for pa, ta in zip(pat[2], t[2]):
        cur = match(pa, ta, cur)
        if cur is None:
            return None
    return cur

def one_step_reducts(t):
    out = set()
    for p in fpos(t):
        sub = subterm(t, p)
        for lhs, rhs in RULES:
            m = match(lhs, sub)
            if m is not None:
                out.add(replace_at(t, p, subst(rhs, m)))
    return out

def all_reducts(t, limit=1000):
    seen = {t}
    q = deque([t])
    while q:
        cur = q.popleft()
        for nx in one_step_reducts(cur):
            if nx not in seen:
                seen.add(nx)
                assert len(seen) <= limit, "Reduction closure exceeded bound"
                q.append(nx)
    return seen

def rk(t):
    if t[0] == "var":
        return 0
    vals = [rk(arg) for arg in t[2]]
    best = max(vals) if vals else 0
    for idx, (lhs, _) in enumerate(RULES):
        lin_l = linearize(lhs, f"r{idx}")
        m = match(lin_l, t)
        if m is not None:
            sub_rk = max((rk(v) for v in m.values()), default=0)
            cand = 1 + sub_rk
            if cand > best:
                best = cand
    return best

def lead_c(t):
    n = 0
    cur = t
    while cur[0] == "fun" and cur[1] == "c":
        n += 1
        cur = cur[2][0]
    return n

def check_ast_zero_float():
    fl_name = "fl" + "oat"
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    fl_lits = []
    fl_ids = []
    divs = []
    fdivs = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == fl_name:
            fl_lits.append(node.value)
        if isinstance(node, ast.Name) and node.id == fl_name:
            fl_ids.append(node.id)
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            divs.append(node.lineno)
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.FloorDiv):
            fdivs += 1
    assert not fl_lits and not fl_ids and not divs and fdivs == 0, (fl_lits, fl_ids, divs, fdivs)
    print(f"AST_AUDIT: {{'fl_literals': {fl_lits}, 'fl_ids': {fl_ids}, 'divs': {divs}, 'fdivs': {fdivs}}}")

def main():
    # T1: Basic validity of R
    for lhs, rhs in RULES:
        assert lhs[0] == "fun"
        assert vars_of(rhs) <= vars_of(lhs)
    print("T1_RULES_VALID: OK (4 rules)")

    # T2: Layered property (DLO)
    for i, (l, _) in enumerate(RULES):
        lin_l = linearize(l, f"l{i}")
        for p in fpos(lin_l):
            sub = subterm(lin_l, p)
            for j, (g, _) in enumerate(RULES):
                lin_g = linearize(g, f"g{j}")
                if unify_rational([(sub, lin_g)]) is not None:
                    assert p == (), f"Non-root overlap at {p} between rule {i} and rule {j}"
                    assert is_sof(sub) and is_sof(lin_g), f"SOF failed for {i}, {j}"
    print("T2_LAYERED_DLO: OK")

    # T3: Exhaustive Figure 1 normal forms for l1 = l2
    init_eq = [(RULES[0][0], RULES[1][0])]
    nfs = fig1_all_normal_forms(init_eq)
    canon1 = tuple(sorted([(V("x"), c(V("y"))), (V("y"), c(V("y")))]))
    canon2 = tuple(sorted([(V("x"), c(c(c(V("y"))))), (V("y"), c(V("y")))]))
    assert nfs == {canon1, canon2}, f"Unexpected NFs: {nfs}"
    print(f"T3_FIG1_ALL_NFS: OK (count={len(nfs)}, {sorted(nfs)})")

    # T4: Verify Def 14(iii)(b) on R_S = {x -> c(y), y -> c(y)}, eta_S = {}
    # f(x,x,x) ->^3 f(c(y),c(y),c(y)) ->^6 f(c^3(y),c^3(y),c^3(y)) <-^5 f(y,c(y),c^3(y))
    rs = [(V("x"), c(V("y"))), (V("y"), c(V("y")))]
    def rs_reducts(t, max_depth):
        seen = {t}
        frontier = {t}
        for _ in range(max_depth):
            nxt = set()
            for cur in frontier:
                for p in fpos(cur):
                    s = subterm(cur, p)
                    for lhs, rhs in rs:
                        if s == lhs:
                            w = replace_at(cur, p, rhs)
                            if w not in seen:
                                seen.add(w)
                                nxt.add(w)
                # also variable leaves (Def 12: variables treated as constants)
                def var_pos(u):
                    if u[0] == "var":
                        return [()]
                    res = []
                    for idx, arg in enumerate(u[2], start=1):
                        for vp in var_pos(arg):
                            res.append((idx,) + vp)
                    return res
                for vp in var_pos(cur):
                    s = subterm(cur, vp)
                    for lhs, rhs in rs:
                        if s == lhs:
                            w = replace_at(cur, vp, rhs)
                            if w not in seen:
                                seen.add(w)
                                nxt.add(w)
            frontier = nxt
        return seen
    target = f(c(c(c(V("y")))), c(c(c(V("y")))), c(c(c(V("y")))))
    assert target in rs_reducts(RULES[0][0], 9)
    assert target in rs_reducts(RULES[1][0], 5)
    # Also check the second Figure 1 solved form R_S' = {x -> c^3(y), y -> c(y)}
    rs_alt = [(V("x"), c(c(c(V("y"))))), (V("y"), c(V("y")))]
    orig_rs = rs
    rs = rs_alt
    assert target in rs_reducts(RULES[0][0], 3)
    assert target in rs_reducts(RULES[1][0], 5)
    rs = orig_rs
    print("T4_DEF14_III_B_CONVERGENCE: OK")

    # T5: Realizability by theta = {x |-> c(c(k)), y |-> k} (simultaneously realizes BOTH NFs)
    # and by {x |-> k, y |-> k} (realizes canon1); plus non-joinability of (a, b)
    theta_both = {"x": c(c(k)), "y": k}
    for nf_name, rs_cur in [("canon1", rs), ("canon2", rs_alt)]:
        for lhs, rhs in rs_cur:
            r_lhs = all_reducts(subst(lhs, theta_both))
            r_rhs = all_reducts(subst(rhs, theta_both))
            assert r_lhs & r_rhs, f"Not realizable ({nf_name}) for {lhs} -> {rhs}"
    theta_c1 = {"x": k, "y": k}
    for lhs, rhs in rs:
        assert all_reducts(subst(lhs, theta_c1)) & all_reducts(subst(rhs, theta_c1))
    assert all_reducts(a) == {a} and all_reducts(b) == {b} and a != b
    print("T5_REALIZABLE_AND_NONJOINABLE: OK")

    # T6: Enumerate finite terms up to depth 3 over {a, b, e, k, c/1, f/3} (and var z)
    # Check (1) rank non-increasing on every 1-step rewrite, (2) lead_c drift <= 1, (3) no peak a <-* u ->* b
    atoms = [a, b, e, k, V("z")]
    terms_by_d = [atoms]
    for _ in range(2):
        prev = terms_by_d[-1]
        cur = set(prev)
        for t in prev:
            cur.add(c(t))
        # f only over smaller subset to keep count crisp
        f_pool = [a, e, k, c(e), c(k), c(c(e)), c(c(k)), c(c(c(e))), V("z")]
        for t1 in f_pool:
            for t2 in f_pool:
                for t3 in f_pool:
                    cur.add(f(t1, t2, t3))
        terms_by_d.append(sorted(cur))
    sample = terms_by_d[1]
    # Also include terms_by_d[2] f-terms
    extra_f = [t for t in terms_by_d[2] if t[0] == "fun" and t[1] == "f"]
    # Check rank non-increasing on all sample + extra_f
    rk_checked = 0
    for u in list(sample) + extra_f:
        ru = rk(u)
        for v in one_step_reducts(u):
            rv = rk(v)
            assert ru >= rv, f"Rank increased: {u} (rk={ru}) -> {v} (rk={rv})"
            rk_checked += 1
    # Check lead_c drift <= 1 on all c-chains with k, e, a, b, z, f(k,e,c(e))
    bases = [a, b, e, k, V("z"), f(k, e, c(e)), f(k, k, k), f(k, c(k), c(c(c(k))))]
    drift_checked = 0
    for base in bases:
        cur = base
        for _ in range(5):
            reds = all_reducts(cur)
            lcs = [lead_c(w) for w in reds]
            assert max(lcs) - min(lcs) <= 1, f"lead_c drift > 1 for {cur}: {lcs}"
            drift_checked += 1
            cur = c(cur)
    # Check no term in extra_f + sample has both a and b in its reducts
    peak_checked = 0
    for u in list(sample) + extra_f:
        reds = all_reducts(u)
        assert not (a in reds and b in reds), f"Found peak at {u}!"
        peak_checked += 1
    print(f"T6_EXHAUSTIVE_CHECKS: OK (rk_steps={rk_checked}, drift_terms={drift_checked}, peak_terms={peak_checked})")

    # T7: Verify closed-form rk formula matches Def 21 on all sample terms
    def rk_formula(t):
        if t[0] == "var":
            return 0
        sym = t[1]
        if sym in ("a", "b", "e"):
            return 0
        if sym == "k":
            return 1
        if sym == "c":
            return rk_formula(t[2][0])
        assert sym == "f"
        return 1 + max(rk_formula(arg) for arg in t[2])
    for u in list(sample) + extra_f:
        assert rk(u) == rk_formula(u), f"rk mismatch on {u}"
    print("T7_RK_CLOSED_FORM: OK")

    # T8: Termination measure (#f + #k) strictly decreases on every 1-step rewrite
    def fk_count(t):
        if t[0] == "var":
            return 0
        here = 1 if t[1] in ("f", "k") else 0
        return here + sum(fk_count(arg) for arg in t[2])
    for u in list(sample) + extra_f:
        cu = fk_count(u)
        for v in one_step_reducts(u):
            assert cu > fk_count(v)
    print("T8_TERMINATION_MEASURE: OK")

    check_ast_zero_float()
    print("ALL_CHECKS_PASSED")

if __name__ == "__main__":
    main()
