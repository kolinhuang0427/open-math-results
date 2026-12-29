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
    cconsts = 0
    open_calls = 0
    bad_attr = 0
    bad_names = 0
    nodes = 0
    banned_names = {
        "__import__",
        "eval",
        "exec",
        "compile",
        "getattr",
        "setattr",
        "delattr",
        "float",
        "complex",
    }
    for n in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(n, ast.Import):
            for a in n.names:
                imports.add(a.name)
        elif isinstance(n, ast.ImportFrom):
            imports.add(str(n.module))
        elif isinstance(n, ast.BinOp):
            binops.add(type(n.op).__name__)
        elif isinstance(n, ast.AugAssign):
            augops.add(type(n.op).__name__)
        elif isinstance(n, ast.UnaryOp):
            unops.add(type(n.op).__name__)
        elif isinstance(n, ast.Constant):
            tname = type(n.value).__name__
            if tname == "float":
                fconsts = fconsts + 1
            elif tname == "complex":
                cconsts = cconsts + 1
        elif isinstance(n, ast.Name):
            if n.id == "open":
                open_calls = open_calls + 1
            if n.id in banned_names:
                bad_names = bad_names + 1
        elif isinstance(n, ast.Attribute):
            if n.attr == "open":
                bad_attr = bad_attr + 1
    assert sorted(imports) == ["ast", "sys"], imports
    assert set(binops).issubset({"Add", "Mult", "Sub"}), binops
    assert sorted(augops) == [], augops
    assert set(unops).issubset({"Not", "USub"}), unops
    assert fconsts == 0, fconsts
    assert cconsts == 0, cconsts
    assert open_calls == 1, open_calls
    assert bad_attr == 0, bad_attr
    assert bad_names == 0, bad_names
    return (
        "AST_SELF_AUDIT=PASS"
        + " imports=" + str(sorted(imports))
        + " binops=" + str(sorted(binops))
        + " augops=" + str(sorted(augops))
        + " unops=" + str(sorted(unops))
        + " fconsts=" + str(fconsts)
        + " cconsts=" + str(cconsts)
        + " open_calls=" + str(open_calls)
        + " bad_attr=" + str(bad_attr)
        + " bad_names=" + str(bad_names)
        + " nodes=" + str(nodes)
    )


def V(x):
    return ("v", x)


def F(f, *args):
    return ("f", f, args)


def tuples_of(seq, k):
    res = [()]
    for _ in range(k):
        nxt = []
        for r in res:
            for x in seq:
                nxt.append(r + (x,))
        res = nxt
    return res


def vars_of(t):
    if t[0] == "v":
        return {t[1]}
    s = set()
    for a in t[2]:
        s = s.union(vars_of(a))
    return s


def is_linear(t):
    seen = set()

    def go(u):
        if u[0] == "v":
            if u[1] in seen:
                return False
            seen.add(u[1])
            return True
        for a in u[2]:
            if not go(a):
                return False
        return True

    return go(t)


def match(pat, t, sub=None):
    if sub is None:
        sub = {}
    if pat[0] == "v":
        x = pat[1]
        if x in sub:
            return sub if sub[x] == t else None
        ns = dict(sub)
        ns[x] = t
        return ns
    if t[0] != "f" or t[1] != pat[1] or len(t[2]) != len(pat[2]):
        return None
    cur = sub
    for i in range(len(pat[2])):
        cur = match(pat[2][i], t[2][i], cur)
        if cur is None:
            return None
    return cur


def subst(t, sub):
    if t[0] == "v":
        return sub[t[1]] if t[1] in sub else t
    return ("f", t[1], tuple(subst(a, sub) for a in t[2]))


def eval_term(t, alpha, alg):
    if t[0] == "v":
        return alpha[t[1]]
    vals = tuple(eval_term(a, alpha, alg) for a in t[2])
    return alg[(t[1], vals)]


def lab_term(t, alpha, alg, pi):
    if t[0] == "v":
        return ("v", t[1])
    vals = tuple(eval_term(a, alpha, alg) for a in t[2])
    return ("f", (t[1], pi(t[1], vals)), tuple(lab_term(a, alpha, alg, pi) for a in t[2]))


def subterms_proper(t):
    res = set()
    if t[0] == "f":
        for a in t[2]:
            if a[0] == "f":
                res.add(a)
                res = res.union(subterms_proper(a))
    return res


def build_min_ll_algebra(arity, rules):
    ll_lhss = [l for (l, r) in rules if is_linear(l)]
    pats = set()
    for l in ll_lhss:
        pats = pats.union(subterms_proper(l))

    def state_of(f, cs):
        out = []
        for p in pats:
            if p[1] == f:
                ok = True
                for i in range(len(p[2])):
                    lp = p[2][i]
                    if lp[0] == "f" and lp not in cs[i]:
                        ok = False
                        break
                if ok:
                    out.append(p)
        return frozenset(out)

    def is_red(f, cs):
        for l in ll_lhss:
            if l[1] == f:
                ok = True
                for i in range(len(l[2])):
                    lp = l[2][i]
                    if lp[0] == "f" and lp not in cs[i]:
                        ok = False
                        break
                if ok:
                    return True
        return False

    states = []
    st_idx = {}
    for f in sorted(arity):
        if arity[f] == 0:
            s = state_of(f, ())
            if s not in st_idx:
                st_idx[s] = len(states)
                states.append(s)
    changed = True
    while changed:
        changed = False
        cur = list(states)
        for f in sorted(arity):
            ar = arity[f]
            if ar == 0:
                continue
            for tup in tuples_of(cur, ar):
                s = state_of(f, tup)
                if s not in st_idx:
                    st_idx[s] = len(states)
                    states.append(s)
                    changed = True

    A = list(range(len(states)))
    alg = {}
    red = {}
    for f in sorted(arity):
        ar = arity[f]
        for tup in tuples_of(A, ar):
            st_tup = tuple(states[i] for i in tup)
            alg[(f, tup)] = st_idx[state_of(f, st_tup)]
            red[(f, tup)] = is_red(f, st_tup)

    # Minimization (LMCS 2010 Def. 8.3)
    part = {}
    keys = {}
    sym_order = sorted(arity)
    for a in A:
        k = []
        for f in sym_order:
            ar = arity[f]
            for j in range(ar):
                for pre in tuples_of(A, j):
                    for post in tuples_of(A, ar - j - 1):
                        k.append(red[(f, pre + (a,) + post)])
        kt = tuple(k)
        if kt not in keys:
            keys[kt] = len(keys)
        part[a] = keys[kt]
    while True:
        nk = {}
        np = {}
        for a in A:
            k = [part[a]]
            for f in sym_order:
                ar = arity[f]
                for j in range(ar):
                    for pre in tuples_of(A, j):
                        for post in tuples_of(A, ar - j - 1):
                            k.append(part[alg[(f, pre + (a,) + post)]])
            kt = tuple(k)
            if kt not in nk:
                nk[kt] = len(nk)
            np[a] = nk[kt]
        if len(nk) == len(keys):
            break
        part = np
        keys = nk
    nA = len(keys)
    reps = {}
    for a in A:
        if part[a] not in reps:
            reps[part[a]] = a
    m_alg = {}
    m_red = {}
    for f in sym_order:
        ar = arity[f]
        for tup in tuples_of(list(range(nA)), ar):
            rt = tuple(reps[i] for i in tup)
            m_alg[(f, tup)] = part[alg[(f, rt)]]
            m_red[(f, tup)] = red[(f, rt)]
    return list(range(nA)), m_alg, m_red


def make_pi(rel):
    def pi(f, vals):
        return tuple(vals[j] for j in sorted(rel[f]))

    return pi


def count_lab_syms(arity, A, rel):
    pi = make_pi(rel)
    total = 0
    for f in arity:
        seen = set()
        for tup in tuples_of(A, arity[f]):
            seen.add(pi(f, tup))
        total = total + len(seen)
    return total


def build_delta(arity, rules, A, alg, red, rel, cap=5000):
    ar_top = dict(arity)
    ar_top["top"] = 1
    alg_top = dict(alg)
    red_top = dict(red)
    for a in A:
        alg_top[("top", (a,))] = 0
        red_top[("top", (a,))] = False
    pi = make_pi(rel)
    sred = set()
    for f in ar_top:
        for tup in tuples_of(A, ar_top[f]):
            if red_top[(f, tup)]:
                sred.add((f, pi(f, tup)))
    q = []
    for idx in range(len(rules)):
        l, r = rules[idx]
        vs = tuple(sorted(vars_of(l)))
        for vals in tuples_of(A, len(vs)):
            alpha_t = tuple((vs[i], vals[i]) for i in range(len(vs)))
            q.append((idx, l, r, alpha_t))
    head = 0
    final = set()
    seen = set()
    while head < len(q):
        item = q[head]
        head = head + 1
        if item in seen:
            continue
        seen.add(item)
        idx, l, r, alpha_t = item
        alpha = dict(alpha_t)
        if eval_term(l, alpha, alg_top) == eval_term(r, alpha, alg_top) and r[0] != "v":
            final.add(item)
            continue
        used = vars_of(l).union(vars_of(r))
        for f in sorted(ar_top):
            ar = ar_top[f]
            if ar == 0:
                continue
            for hole in range(ar):
                fvars = []
                k = 0
                while len(fvars) < ar - 1:
                    vn = "_z" + str(k)
                    k = k + 1
                    if vn not in used:
                        fvars.append(vn)
                for bvals in tuples_of(A, ar - 1):
                    na = dict(alpha)
                    for i in range(len(fvars)):
                        na[fvars[i]] = bvals[i]
                    al = fvars[:hole] + [l] + fvars[hole:]
                    ar_ = fvars[:hole] + [r] + fvars[hole:]
                    nl = ("f", f, tuple(("v", a) if isinstance(a, str) else a for a in al))
                    nr = ("f", f, tuple(("v", a) if isinstance(a, str) else a for a in ar_))
                    rv = tuple(eval_term(a, na, alg_top) for a in nl[2])
                    if (f, pi(f, rv)) in sred:
                        continue
                    ni = (idx, nl, nr, tuple(sorted(na.items())))
                    if ni not in seen:
                        q.append(ni)
        assert len(seen) <= cap, "P overflow"
    dr = set()
    for item in final:
        idx, l, r, alpha_t = item
        alpha = dict(alpha_t)
        dr.add((lab_term(l, alpha, alg_top, pi), lab_term(r, alpha, alg_top, pi)))
    return dr, sred


def vars_rel_root(t, rel):
    if t[0] == "v":
        return {t[1]}
    res = set()
    for j in range(len(t[2])):
        if j in rel[t[1]]:
            res = res.union(vars_rel_root(t[2][j], rel))
    return res


def vars_rel_all(t, rel):
    # Condition (R3'): {r} if r is a variable, else every variable sitting directly
    # at a position p*j of r with j in rel(root(r|p)), regardless of ancestors above p.
    if t[0] == "v":
        return {t[1]}
    res = set()

    def walk(u):
        if u[0] == "v":
            return
        for j in range(len(u[2])):
            ch = u[2][j]
            if j in rel[u[1]] and ch[0] == "v":
                res.add(ch[1])
            walk(ch)

    walk(t)
    return res


def compute_rel_lfp(
    arity,
    rules,
    A,
    alg,
    red,
    use_r1=True,
    use_r2=True,
    use_r3=True,
    use_r3_all=True,
    use_r4=True,
    use_r5=True,
):
    # Purely syntactic monotone LFP directly over R and A (no P^pi needed).
    rel = {f: set() for f in arity}
    rel["top"] = set()
    for f in arity:
        ar = arity[f]
        for j in range(ar):
            for tup in tuples_of(A, ar):
                for b in A:
                    if b == tup[j]:
                        continue
                    tup2 = tup[:j] + (b,) + tup[j + 1:]
                    if use_r1 and red[(f, tup)] != red[(f, tup2)]:
                        rel[f].add(j)
                    if use_r2 and alg[(f, tup)] != alg[(f, tup2)]:
                        rel[f].add(j)

    def add_paths(t, target):
        if t[0] == "v":
            return t[1] == target
        hit = False
        for j in range(len(t[2])):
            if add_paths(t[2][j], target):
                rel[t[1]].add(j)
                hit = True
        return hit

    def count_vars(t, cnt):
        if t[0] == "v":
            cnt[t[1]] = (cnt[t[1]] if t[1] in cnt else 0) + 1
        else:
            for ch in t[2]:
                count_vars(ch, cnt)

    def add_nonvar(t):
        if t[0] == "v":
            return
        for j in range(len(t[2])):
            if t[2][j][0] == "f":
                rel[t[1]].add(j)
                add_nonvar(t[2][j])

    for (l, r) in rules:
        if use_r4:
            cnt = {}
            count_vars(l, cnt)
            for x in cnt:
                if cnt[x] >= 2:
                    add_paths(l, x)
        if use_r5:
            add_nonvar(l)

    if use_r3:
        changed = True
        while changed:
            changed = False
            for (l, r) in rules:
                rv = vars_rel_all(r, rel) if use_r3_all else vars_rel_root(r, rel)
                old = {f: set(rel[f]) for f in rel}
                for x in rv:
                    add_paths(l, x)
                if rel != old:
                    changed = True
    return rel


def build_out_map(arity, A, alg, rel):
    # Verify (R2) makes out(f_lambda) uniquely determined and return out map.
    pi = make_pi(rel)
    out = {}
    for f in arity:
        for tup in tuples_of(A, arity[f]):
            key = (f, pi(f, tup))
            val = alg[(f, tup)]
            if key in out:
                assert out[key] == val, (key, out[key], val)
            else:
                out[key] = val
    return out


def bad_edge_rank(t, rel, out_map):
    if t[0] == "v":
        return 0
    sym, lbl = t[1]
    rel_cols = sorted(rel[sym])
    best = 0
    for j in range(len(t[2])):
        ch = t[2][j]
        e = 0
        if ch[0] == "f":
            csym, clbl = ch[1]
            if csym == "top":
                e = 1
            elif j in rel[sym]:
                idx = rel_cols.index(j)
                if out_map[(csym, clbl)] != lbl[idx]:
                    e = 1
        cand = e + bad_edge_rank(ch, rel, out_map)
        if cand > best:
            best = cand
    return best


def check_mu_step(src, dst, dr, sred, pos):
    def check_replacing(t, p):
        if not p:
            return True
        if t[0] != "f" or t[1] in sred:
            return False
        return check_replacing(t[2][p[0]], p[1:])

    def get_at(t, p):
        if not p:
            return t
        return get_at(t[2][p[0]], p[1:])

    def set_at(t, p, val):
        if not p:
            return val
        i = p[0]
        return ("f", t[1], t[2][:i] + (set_at(t[2][i], p[1:], val),) + t[2][i + 1:])

    if not check_replacing(src, pos):
        return False
    sub_t = get_at(src, pos)
    for (l, r) in dr:
        m = match(l, sub_t)
        if m is not None and set_at(src, pos, subst(r, m)) == dst:
            return True
    return False


def main():
    audit = ast_self_audit(sys.argv[0])

    # 1. Benchmarks under (R1)-(R5) with upgraded (R3')
    benchmarks = [
        (
            "Ex9.9",
            {"inf": 1, "cons": 2, "s": 1, "nil": 0},
            [
                (F("inf", V("x")), F("cons", V("x"), F("inf", F("s", V("x"))))),
                (F("cons", F("s", V("x")), V("y")), F("nil")),
            ],
        ),
        (
            "R1",
            {"f": 1, "g": 1, "a": 0},
            [
                (F("f", F("g", V("x"))), F("f", F("f", F("g", V("x"))))),
                (F("f", F("f", F("f", V("x")))), V("x")),
            ],
        ),
        (
            "R3",
            {"f": 2, "h": 1, "i": 1, "s": 1, "c": 0},
            [
                (F("f", F("h", V("x")), F("c")), F("f", F("i", V("x")), F("s", V("x")))),
                (F("i", V("x")), F("h", V("x"))),
                (F("f", F("i", V("x")), V("y")), V("x")),
                (F("h", V("x")), F("f", F("h", V("x")), F("c"))),
            ],
        ),
        (
            "R4_nll",
            {"f": 2, "g": 2, "a": 0},
            [
                (F("g", V("x"), V("x")), F("f", F("f", V("x"), V("x")), V("x"))),
                (F("f", V("x"), V("x")), F("g", V("x"), V("x"))),
                (F("f", V("x"), V("y")), V("y")),
            ],
        ),
    ]
    b_res = {}
    for name, ar, rs in benchmarks:
        A, alg, red = build_min_ll_algebra(ar, rs)
        rel_max = {f: set(range(ar[f])) for f in ar}
        rel_max["top"] = {0}
        dr_max, _ = build_delta(ar, rs, A, alg, red, rel_max)
        rel = compute_rel_lfp(ar, rs, A, alg, red)
        rel_old_r3 = compute_rel_lfp(ar, rs, A, alg, red, use_r3_all=False)
        assert rel == rel_old_r3, (name, rel, rel_old_r3)
        dr_rel, sred_rel = build_delta(ar, rs, A, alg, red, rel)
        out_map = build_out_map(ar, A, alg, rel)
        # Verify (R1)-(R5) with (R3') on every benchmark rule
        for (l, r) in rs:
            assert vars_rel_all(r, rel).issubset(vars_rel_root(l, rel))
        # Verify rank stays 0 on every rule RHS whenever LHS has rank 0
        for (ll, lr) in dr_rel:
            assert bad_edge_rank(ll, rel, out_map) == 0
            assert bad_edge_rank(lr, rel, out_map) == 0
        b_res[name] = (
            len(A),
            count_lab_syms(ar, A, rel),
            count_lab_syms(ar, A, rel_max),
            len(dr_rel),
            len(dr_max),
        )
        # Check exact integer polynomial interpretation from LMCS 2010 Ex. 9.9
        if name == "Ex9.9":
            def poly(t):
                if t[0] == "v":
                    return (0, 1, 0) if t[1] == "x" else (0, 0, 1)
                sym, lbl = t[1]
                ch = [poly(c) for c in t[2]]
                if sym == "nil":
                    return (0, 0, 0)
                if sym == "s":
                    return ch[0]
                if sym == "inf":
                    return (ch[0][0] + 3, ch[0][1], ch[0][2]) if lbl[0] == 0 else (2, 0, 0)
                if sym == "cons":
                    return (ch[0][0] + ch[1][0], ch[0][1] + ch[1][1], ch[0][2] + ch[1][2]) if lbl[0] == 0 else (1, 0, 0)
                assert False, sym
            for (l, r) in dr_rel:
                pl = poly(l)
                pr = poly(r)
                assert pl[0] > pr[0] and pl[1] >= pr[1] and pl[2] >= pr[2]

    assert b_res["Ex9.9"] == (2, 6, 9, 3, 6), b_res["Ex9.9"]
    assert b_res["R1"] == (4, 6, 9, 11, 20), b_res["R1"]
    assert b_res["R3"] == (4, 26, 29, 200, 200), b_res["R3"]
    assert b_res["R4_nll"] == (1, 3, 3, 5, 5), b_res["R4_nll"]

    # Also verify exact LMCS 2010 Ex. 9.9 hint (drop cons arg 2 only): 7 symbols, 4 rules
    ar_ex, rs_ex = benchmarks[0][1], benchmarks[0][2]
    A_ex, alg_ex, red_ex = build_min_ll_algebra(ar_ex, rs_ex)
    rel_hint = {"inf": {0}, "cons": {0}, "s": {0}, "nil": set(), "top": set()}
    dr_hint, _ = build_delta(ar_ex, rs_ex, A_ex, alg_ex, red_ex, rel_hint)
    assert count_lab_syms(ar_ex, A_ex, rel_hint) == 7 and len(dr_hint) == 4

    # 2. Regression check for (R3') vs weaker root-only (R3): R_killer!
    # k(x) -> h(inf(x)), inf(x) -> cons(x, inf(s(x))), cons(s(x), y) -> nil
    ar_k = {"k": 1, "h": 1, "inf": 1, "cons": 2, "s": 1, "nil": 0}
    rs_k = [
        (F("k", V("x")), F("h", F("inf", V("x")))),
        (F("inf", V("x")), F("cons", V("x"), F("inf", F("s", V("x"))))),
        (F("cons", F("s", V("x")), V("y")), F("nil")),
    ]
    Ak, algk, redk = build_min_ll_algebra(ar_k, rs_k)
    rel_k_old = compute_rel_lfp(ar_k, rs_k, Ak, algk, redk, use_r3_all=False)
    rel_k_new = compute_rel_lfp(ar_k, rs_k, Ak, algk, redk, use_r3_all=True)
    assert rel_k_old["h"] == set() and rel_k_old["k"] == set()
    assert rel_k_new["h"] == set() and rel_k_new["k"] == {0}
    dr_k_old, sred_k_old = build_delta(ar_k, rs_k, Ak, algk, redk, rel_k_old)
    dr_k_new, sred_k_new = build_delta(ar_k, rs_k, Ak, algk, redk, rel_k_new)
    out_k_old = build_out_map(ar_k, Ak, algk, rel_k_old)
    out_k_new = build_out_map(ar_k, Ak, algk, rel_k_new)
    nil_k = algk[("nil", ())]
    s_k = algk[("s", (nil_k,))]
    assert nil_k != s_k
    # Under weaker (R3), rk=0 ground term top(k(s(nil))) steps to rk=1 term top(h(inf_0(s(nil))))!
    tk_src_old = F(("top", ()), F(("k", ()), F(("s", ()), F(("nil", ())))))
    tk_dst_old = F(("top", ()), F(("h", ()), F(("inf", (nil_k,)), F(("s", ()), F(("nil", ()))))))
    assert bad_edge_rank(tk_src_old, rel_k_old, out_k_old) == 0
    assert check_mu_step(tk_src_old, tk_dst_old, dr_k_old, sred_k_old, (0,))
    assert bad_edge_rank(tk_dst_old, rel_k_old, out_k_old) == 1
    # Under (R3'), top(k_s(s(nil))) steps cleanly to rk=0 term top(h(inf_s(s(nil))))!
    tk_src_new = F(("top", ()), F(("k", (s_k,)), F(("s", ()), F(("nil", ())))))
    tk_dst_new = F(("top", ()), F(("h", ()), F(("inf", (s_k,)), F(("s", ()), F(("nil", ()))))))
    tk_bad_new = F(("top", ()), F(("h", ()), F(("inf", (nil_k,)), F(("s", ()), F(("nil", ()))))))
    assert bad_edge_rank(tk_src_new, rel_k_new, out_k_new) == 0
    assert check_mu_step(tk_src_new, tk_dst_new, dr_k_new, sred_k_new, (0,))
    assert not check_mu_step(tk_src_new, tk_bad_new, dr_k_new, sred_k_new, (0,))
    assert bad_edge_rank(tk_dst_new, rel_k_new, out_k_new) == 0

    # Verify collapsing clause of (R3'): vars_rel_all(V("x")) == {"x"}
    assert vars_rel_all(V("x"), rel_k_new) == {"x"}

    # 3. Sharpness of (R1), (R2), (R3'), (R4), (R5)
    # (R1) standalone (without (R5)): f(a)->c
    ar1 = {"f": 1, "a": 0, "c": 0}
    rs1 = [(F("f", F("a")), F("c"))]
    A1, alg1, red1 = build_min_ll_algebra(ar1, rs1)
    rel_no1 = compute_rel_lfp(ar1, rs1, A1, alg1, red1, use_r1=False, use_r5=False)
    rel_r1 = compute_rel_lfp(ar1, rs1, A1, alg1, red1, use_r1=True, use_r5=False)
    assert rel_no1["f"] == set() and rel_r1["f"] == {0}
    assert red1[("f", (0,))] != red1[("f", (1,))]

    # (R2) standalone (without (R1), (R5)): k(h(x, a))->c
    ar2 = {"k": 1, "h": 2, "a": 0, "c": 0}
    rs2 = [(F("k", F("h", V("x"), F("a"))), F("c"))]
    A2, alg2, red2 = build_min_ll_algebra(ar2, rs2)
    rel_no2 = compute_rel_lfp(ar2, rs2, A2, alg2, red2, use_r2=False, use_r5=False)
    rel_r2 = compute_rel_lfp(ar2, rs2, A2, alg2, red2, use_r2=True, use_r5=False)
    assert 1 not in rel_no2["h"] and 1 in rel_r2["h"]
    vals_h = [alg2[("h", (0, i))] for i in A2]
    assert len(set(vals_h)) == 2

    # (R3') drop on Ex. 9.9 -> non-deterministic inf rule (Ex. 9.4)
    rel_no3 = compute_rel_lfp(ar_ex, rs_ex, A_ex, alg_ex, red_ex, use_r3=False)
    assert rel_no3["inf"] == set()
    dr_no3, sred_no3 = build_delta(ar_ex, rs_ex, A_ex, alg_ex, red_ex, rel_no3)
    assert len(dr_no3) == 3
    t_inf0 = F(("inf", ()), F(("nil", ())))
    t_inf1 = F(("cons", (0,)), F(("nil", ())), F(("inf", ()), F(("s", ()), F(("nil", ())))))
    assert check_mu_step(t_inf0, t_inf1, dr_no3, sred_no3, ())

    # (R4) drop (4-rule quasi-left-linear TRS R4_sharp): 2-step exact mu-loop!
    ar4 = {"p": 1, "f": 1, "g": 2, "b": 0, "d": 0}
    rs4 = [
        (F("p", F("f", V("x"))), F("p", F("g", V("x"), F("b")))),
        (F("g", V("x"), V("x")), F("f", V("x"))),
        (F("g", V("x"), V("y")), F("d")),
        (F("p", F("g", F("b"), V("y"))), F("d")),
    ]
    A4, alg4, red4 = build_min_ll_algebra(ar4, rs4)
    rel4_ok = compute_rel_lfp(ar4, rs4, A4, alg4, red4)
    rel4_no = {"p": {0}, "f": {0}, "g": {0}, "b": set(), "d": set(), "top": set()}
    assert rel4_ok["g"] == {0, 1}
    # Explicitly verify rel4_no satisfies (R1), (R2), (R3'-exists), (R5), failing only (R4)
    for f in ar4:
        for j in range(ar4[f]):
            if j in rel4_no[f]:
                continue
            for tup in tuples_of(A4, ar4[f]):
                for alt in A4:
                    tup2 = tup[:j] + (alt,) + tup[j + 1:]
                    assert red4[(f, tup)] == red4[(f, tup2)]
                    assert alg4[(f, tup)] == alg4[(f, tup2)]

    def check_r5(t, rm):
        if t[0] == "v":
            return
        for j in range(len(t[2])):
            if t[2][j][0] == "f":
                assert j in rm[t[1]]
                check_r5(t[2][j], rm)

    for (l, r) in rs4:
        assert vars_rel_all(r, rel4_no).issubset(vars_rel_root(l, rel4_no))
        check_r5(l, rel4_no)
    dr4_no, sred4_no = build_delta(ar4, rs4, A4, alg4, red4, rel4_no)
    bot4 = alg4[("d", ())]
    b4 = alg4[("b", ())]
    f4 = alg4[("f", (bot4,))]
    assert len({bot4, b4, f4}) == 3
    u0 = F(("p", (f4,)), F(("f", (bot4,)), F(("b", ()))))
    u1 = F(("p", (bot4,)), F(("g", (bot4,)), F(("b", ())), F(("b", ()))))
    assert check_mu_step(u0, u1, dr4_no, sred4_no, ())
    assert check_mu_step(u1, u0, dr4_no, sred4_no, ())
    dr4_ok, sred4_ok = build_delta(ar4, rs4, A4, alg4, red4, rel4_ok)
    w0 = F(("p", (f4,)), F(("f", (bot4,)), F(("b", ()))))
    w1 = F(("p", (bot4,)), F(("g", (bot4, b4)), F(("b", ())), F(("b", ()))))
    assert check_mu_step(w0, w1, dr4_ok, sred4_ok, ())
    assert not check_mu_step(w1, w0, dr4_ok, sred4_ok, ())

    # (R5) drop (5-rule left-linear TRS R5_sharp): 3-step exact mu-loop!
    ar5 = {"p": 1, "f": 1, "g": 2, "s": 1, "b": 0, "c": 0, "d": 0}
    rs5 = [
        (F("p", F("f", V("x"))), F("p", F("g", V("x"), F("s", V("x"))))),
        (F("g", V("x"), F("d")), F("f", V("x"))),
        (F("s", V("x")), F("c")),
        (F("s", F("b")), F("d")),
        (F("p", F("g", F("b"), V("y"))), F("c")),
    ]
    A5, alg5, red5 = build_min_ll_algebra(ar5, rs5)
    rel5_ok = compute_rel_lfp(ar5, rs5, A5, alg5, red5)
    rel5_no = compute_rel_lfp(ar5, rs5, A5, alg5, red5, use_r5=False)
    assert rel5_ok["s"] == {0} and rel5_no["s"] == set()
    for (l, r) in rs5:
        assert vars_rel_all(r, rel5_no).issubset(vars_rel_root(l, rel5_no))
    dr5_no, sred5_no = build_delta(ar5, rs5, A5, alg5, red5, rel5_no)
    c5 = alg5[("c", ())]
    d5 = alg5[("d", ())]
    f5 = alg5[("f", (c5,))]
    v0 = F(("p", (f5,)), F(("f", (c5,)), F(("b", ()))))
    v1 = F(("p", (c5,)), F(("g", (c5, c5)), F(("b", ())), F(("s", ()), F(("b", ())))))
    v2 = F(("p", (c5,)), F(("g", (c5, d5)), F(("b", ())), F(("d", ()))))
    assert check_mu_step(v0, v1, dr5_no, sred5_no, ())
    assert check_mu_step(v1, v2, dr5_no, sred5_no, (0,))
    assert check_mu_step(v2, v0, dr5_no, sred5_no, ())
    dr5_ok, sred5_ok = build_delta(ar5, rs5, A5, alg5, red5, rel5_ok)
    q0 = F(("p", (f5,)), F(("f", (c5,)), F(("b", ()))))
    q1 = F(("p", (c5,)), F(("g", (c5, c5)), F(("b", ())), F(("s", (c5,)), F(("b", ())))))
    q2 = F(("p", (c5,)), F(("g", (c5, d5)), F(("b", ())), F(("d", ()))))
    assert check_mu_step(q0, q1, dr5_ok, sred5_ok, ())
    assert not check_mu_step(q1, q2, dr5_ok, sred5_ok, (0,))

    # 4. Exponential saving family R_n (n = 1..4), non-erasing & left-linear
    exp_rows = []
    for n in (1, 2, 3, 4):
        arn = {"f": n, "c": n, "g": 1, "a": 0, "b": 0}
        xs = tuple(V("x" + str(i)) for i in range(n))
        rsn = [
            (("f", "f", xs), ("f", "c", xs)),
            (F("g", F("a")), F("b")),
        ]
        An, algn, redn = build_min_ll_algebra(arn, rsn)
        reln_max = {f: set(range(arn[f])) for f in arn}
        reln_max["top"] = {0}
        reln = compute_rel_lfp(arn, rsn, An, algn, redn)
        drn_max, _ = build_delta(arn, rsn, An, algn, redn, reln_max)
        drn_rel, _ = build_delta(arn, rsn, An, algn, redn, reln)
        pow2 = 1
        for _ in range(n):
            pow2 = pow2 * 2
        lm = count_lab_syms(arn, An, reln_max)
        lr = count_lab_syms(arn, An, reln)
        assert len(An) == 2
        assert lm == 2 * pow2 + 4 and lr == 6
        assert len(drn_max) == pow2 + 1 and len(drn_rel) == 2
        exp_rows.append((n, lr, lm, len(drn_rel), len(drn_max)))

    print(
        audit
        + " | EH10_VERIFY_OK"
        + " Ex9.9=" + str(b_res["Ex9.9"])
        + " hint=(7,4)"
        + " R1=" + str(b_res["R1"])
        + " R3=" + str(b_res["R3"])
        + " R4_nll=" + str(b_res["R4_nll"])
        + " R_killer=(old_rk=1,new_rk=0)"
        + " sharp=(R1:OK,R2:OK,R3p:OK,R4:2step_loop,R5:3step_loop)"
        + " exp=" + str(exp_rows)
        + " ALL_CHECKS_PASSED"
    )


main()
