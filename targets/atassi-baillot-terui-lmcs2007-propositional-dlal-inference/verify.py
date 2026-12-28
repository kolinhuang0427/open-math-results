import ast
import sys


def self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)
    imports = []
    augops = []
    binops = set()
    unops = set()
    open_calls = 0
    bad_names = {"fl" + "oat", "com" + "plex", "ev" + "al", "ex" + "ec"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom):
            imports.append(str(node.module))
        elif isinstance(node, ast.AugAssign):
            augops.append(type(node.op).__name__)
        elif isinstance(node, ast.BinOp):
            bname = type(node.op).__name__
            if bname not in ("Add", "Sub", "Mult"):
                raise AssertionError("forbidden binop: " + bname)
            binops.add(bname)
        elif isinstance(node, ast.UnaryOp):
            uname = type(node.op).__name__
            if uname not in ("Not", "USub"):
                raise AssertionError("forbidden unop: " + uname)
            unops.add(uname)
        elif isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            if tname == "fl" + "oat" or tname == "com" + "plex":
                raise AssertionError("forbidden constant type: " + tname)
        elif isinstance(node, ast.Name) and node.id in bad_names:
            raise AssertionError("forbidden name: " + node.id)
        elif (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id == "open"
        ):
            open_calls = open_calls + 1
    assert sorted(imports) == ["ast", "sys"], imports
    assert augops == [], augops
    assert open_calls == 1, open_calls
    return sorted(binops), sorted(unops)


# AST constructors
def V(x):
    return ("var", x)


def L(x, b):
    return ("lam", x, b)


def A(a, b):
    return ("app", a, b)


def alpha_rename(term):
    counter = [0]
    free_env = {}

    def fresh(prefix):
        counter[0] = counter[0] + 1
        return prefix + str(counter[0])

    def go(t, env):
        k = t[0]
        if k == "var":
            name = t[1]
            if name in env:
                return ("var", env[name])
            if name not in free_env:
                free_env[name] = fresh("fv_")
            return ("var", free_env[name])
        if k == "lam":
            v = fresh("v_")
            env2 = dict(env)
            env2[t[1]] = v
            return ("lam", v, go(t[2], env2))
        return ("app", go(t[1], env), go(t[2], env))

    return go(term, {}), free_env


class UF:
    def __init__(self):
        self.parent = []
        self.kind = []
        self.ch = []

    def new_var(self):
        i = len(self.parent)
        self.parent.append(i)
        self.kind.append("var")
        self.ch.append(None)
        return i

    def new_arr(self, l, r):
        i = len(self.parent)
        self.parent.append(i)
        self.kind.append("arr")
        self.ch.append((l, r))
        return i

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def has_cycle(self, x, color):
        x = self.find(x)
        c = color.get(x, 0)
        if c == 1:
            return True
        if c == 2:
            return False
        color[x] = 1
        if self.kind[x] == "arr":
            l, r = self.ch[x]
            if self.has_cycle(l, color) or self.has_cycle(r, color):
                return True
        color[x] = 2
        return False

    def unify(self, a, b):
        stack = [(a, b)]
        while len(stack) > 0:
            pair = stack.pop()
            x = self.find(pair[0])
            y = self.find(pair[1])
            if x == y:
                continue
            kx = self.kind[x]
            ky = self.kind[y]
            if kx == "var":
                self.parent[x] = y
            elif ky == "var":
                self.parent[y] = x
            else:
                lx, rx = self.ch[x]
                ly, ry = self.ch[y]
                self.parent[x] = y
                stack.append((lx, ly))
                stack.append((rx, ry))
        color = {}
        for i in range(len(self.parent)):
            if self.has_cycle(i, color):
                return False
        return True


def infer_simple_dag(term):
    t, free_env = alpha_rename(term)
    uf = UF()
    node_ty = {}
    var_ty = {}
    for _, v in sorted(free_env.items()):
        var_ty[v] = uf.new_var()
    nid = [0]

    def idx(s):
        nid[0] = nid[0] + 1
        i = nid[0]
        if s[0] == "var":
            node_ty[i] = var_ty[s[1]]
            return (i, "var", s[1])
        if s[0] == "lam":
            vt = uf.new_var()
            var_ty[s[1]] = vt
            b = idx(s[2])
            node_ty[i] = uf.new_arr(vt, node_ty[b[0]])
            return (i, "lam", s[1], b)
        t1 = idx(s[1])
        t2 = idx(s[2])
        res = uf.new_var()
        arr = uf.new_arr(node_ty[t2[0]], res)
        if not uf.unify(node_ty[t1[0]], arr):
            raise ValueError("untypable")
        node_ty[i] = res
        return (i, "app", t1, t2)

    it = idx(t)
    for x in range(len(uf.parent)):
        uf.find(x)
    return it, uf, node_ty, var_ty, set(free_env.values()), nid[0]


def add_d(items):
    d = {}
    for c, v in items:
        d[v] = d.get(v, 0) + c
    return d


def sub_d(a, b):
    d = dict(a)
    for k, c in b.items():
        d[k] = d.get(k, 0) - c
    return d


def count_occ(t, v):
    if t[1] == "var":
        if t[2] == v:
            return 1
        return 0
    if t[1] == "lam":
        return count_occ(t[3], v)
    return count_occ(t[2], v) + count_occ(t[3], v)


def free_occs(t, bound):
    if t[1] == "var":
        if t[2] not in bound:
            return [(t[0], t[2])]
        return []
    if t[1] == "lam":
        return free_occs(t[3], bound.union((t[2],)))
    return free_occs(t[2], bound) + free_occs(t[3], bound)


def build_const_dag(term):
    it, uf, node_ty, var_ty, free_vars, term_sz = infer_simple_dag(term)
    bvars = []
    ivars = []
    b_eq = []
    b_one = []
    b_zero = []
    b_imp = []
    eqs = []
    geqs = []
    mixed_eq = []
    mixed_ge1 = []

    def nb(n):
        bvars.append(n)
        return n

    def ni(n):
        ivars.append(n)
        return n

    arr_params = {}
    for x in range(len(uf.parent)):
        r = uf.find(x)
        if uf.kind[r] == "arr" and r not in arr_params:
            bd = nb("bd_" + str(r))
            cd = ni("cd_" + str(r))
            cc = ni("cc_" + str(r))
            arr_params[r] = (bd, cd, cc)
            geqs.append(({cd: 1}, 0))
            mixed_ge1.append((bd, {cd: 1}))
            geqs.append(({cc: 1}, 0))

    vparams = {}
    for v in sorted(var_ty):
        bx = nb("bx_" + v)
        cx = ni("cx_" + v)
        vparams[v] = (bx, cx)
        geqs.append(({cx: 1}, 0))
        mixed_ge1.append((bx, {cx: 1}))

    d_of = {}

    def go(t, parent_d):
        i = t[0]
        mu = ni("m_" + str(i))
        du = ni("d_" + str(i))
        d_of[i] = du
        if parent_d is None:
            eqs.append(add_d(((1, du), (-1, mu))))
        else:
            eqs.append(add_d(((1, du), (-1, parent_d), (-1, mu))))
        if t[1] == "var":
            outc = add_d(((1, mu), (1, vparams[t[2]][1])))
            geqs.append((outc, 0))
            return outc
        if t[1] == "lam":
            v = t[2]
            bx, cx = vparams[v]
            out_body = go(t[3], du)
            bd, cd, cc = arr_params[uf.find(node_ty[i])]
            b_eq.append((bx, bd))
            eqs.append(sub_d({cx: 1}, {cd: 1}))
            eqs.append(sub_d(out_body, {cc: 1}))
            if count_occ(t[3], v) >= 2:
                b_one.append(bx)
            outc = {mu: 1}
            geqs.append((outc, 0))
            return outc
        out1 = go(t[2], du)
        out2 = go(t[3], du)
        bd, cd, cc = arr_params[uf.find(node_ty[t[2][0]])]
        eqs.append(out1)
        eqs.append(sub_d({cd: 1}, out2))
        outc = add_d(((1, mu), (1, cc)))
        geqs.append((outc, 0))
        return outc

    go(it, None)
    for fv in sorted(free_vars):
        if count_occ(it, fv) >= 2:
            b_one.append(vparams[fv][0])

    def wbrk(base_d, anc):
        for nid in anc:
            if base_d is None:
                geqs.append(({d_of[nid]: 1}, 0))
            else:
                geqs.append((add_d(((1, d_of[nid]), (-1, base_d))), 0))

    def brk(t, bound, p):
        i = t[0]
        p2 = p + (i,)
        if t[1] == "var":
            if t[2] not in bound:
                wbrk(None, p2)
                eqs.append({d_of[i]: 1})
        elif t[1] == "lam":
            wbrk(None, p2)
            base_d = d_of[i]

            def scan(s, sp):
                sp2 = sp + (s[0],)
                if s[1] == "var":
                    if s[2] == t[2]:
                        wbrk(base_d, sp2)
                        eqs.append(add_d(((1, d_of[s[0]]), (-1, base_d))))
                elif s[1] == "lam":
                    scan(s[3], sp2)
                else:
                    scan(s[2], sp2)
                    scan(s[3], sp2)

            scan(t[3], ())
            brk(t[3], bound.union((t[2],)), p2)
        else:
            brk(t[2], bound, p2)
            brk(t[3], bound, p2)

    brk(it, frozenset(), ())

    def bng(t):
        if t[1] == "lam":
            bng(t[3])
            return
        if t[1] == "var":
            return
        bng(t[2])
        bng(t[3])
        app_id = t[0]
        t_arg = t[3]
        arg_id = t_arg[0]
        base_d = d_of[app_id]
        bc = arr_params[uf.find(node_ty[t[2][0]])][0]
        foccs = free_occs(t_arg, frozenset())
        if len(foccs) >= 2:
            b_zero.append(bc)
        elif len(foccs) == 1:
            fv_id, fv_name = foccs[0]
            b_imp.append((bc, vparams[fv_name][0]))
            mixed_eq.append((bc, add_d(((1, d_of[fv_id]), (-1, base_d)))))
            if t_arg[1] != "var":
                def sc(s, pid):
                    if s[0] != arg_id:
                        mixed_ge1.append((bc, add_d(((1, d_of[pid]), (-1, base_d)))))
                    if s[0] != fv_id:
                        mixed_ge1.append((bc, add_d(((1, d_of[s[0]]), (-1, base_d)))))
                    if s[1] == "lam":
                        sc(s[3], s[0])
                    elif s[1] == "app":
                        sc(s[2], s[0])
                        sc(s[3], s[0])

                sc(t_arg, app_id)
        else:
            if t_arg[1] != "var":
                def sc0(s, pid):
                    if s[0] != arg_id:
                        mixed_ge1.append((bc, add_d(((1, d_of[pid]), (-1, base_d)))))
                    mixed_ge1.append((bc, add_d(((1, d_of[s[0]]), (-1, base_d)))))
                    if s[1] == "lam":
                        sc0(s[3], s[0])
                    elif s[1] == "app":
                        sc0(s[2], s[0])
                        sc0(s[3], s[0])

                sc0(t_arg, app_id)

    bng(it)
    return {
        "it": it,
        "uf": uf,
        "node_ty": node_ty,
        "var_ty": var_ty,
        "free_vars": free_vars,
        "term_sz": term_sz,
        "arr_params": arr_params,
        "vparams": vparams,
        "d_of": d_of,
        "bvars": bvars,
        "ivars": ivars,
        "b_eq": b_eq,
        "b_one": b_one,
        "b_zero": b_zero,
        "b_imp": b_imp,
        "eqs": eqs,
        "geqs": geqs,
        "mixed_eq": mixed_eq,
        "mixed_ge1": mixed_ge1,
    }


def solve_bool(sys_d):
    val = {}
    changed = [True]

    def setv(b, v):
        if b in val:
            return val[b] == v
        val[b] = v
        changed[0] = True
        return True

    for b in sys_d["b_one"]:
        if not setv(b, 1):
            return None
    for b in sys_d["b_zero"]:
        if not setv(b, 0):
            return None
    while changed[0]:
        changed[0] = False
        for a, b in sys_d["b_eq"]:
            if a in val and not setv(b, val[a]):
                return None
            if b in val and not setv(a, val[b]):
                return None
        for a, b in sys_d["b_imp"]:
            if val.get(a) == 1 and not setv(b, 1):
                return None
    return {b: val.get(b, 0) for b in sys_d["bvars"]}


def eval_lin(d, env):
    tot = 0
    for k, c in d.items():
        tot = tot + c * env[k]
    return tot


def fill_d_and_check_dag(sys_d, nz_witness):
    b_sol = solve_bool(sys_d)
    assert b_sol is not None
    env = {}
    for iv in sys_d["ivars"]:
        env[iv] = nz_witness.get(iv, 0)

    def fill_d(t, pval):
        i = t[0]
        cur = pval + env["m_" + str(i)]
        env["d_" + str(i)] = cur
        if t[1] == "lam":
            fill_d(t[3], cur)
        elif t[1] == "app":
            fill_d(t[2], cur)
            fill_d(t[3], cur)

    fill_d(sys_d["it"], 0)
    for d in sys_d["eqs"]:
        assert eval_lin(d, env) == 0, d
    for d, rhs in sys_d["geqs"]:
        assert eval_lin(d, env) >= rhs, (d, rhs)
    for b, d in sys_d["mixed_eq"]:
        if b_sol[b] == 1:
            assert eval_lin(d, env) == 0, (b, d)
    for b, d in sys_d["mixed_ge1"]:
        if b_sol[b] == 1:
            assert eval_lin(d, env) >= 1, (b, d)
    return b_sol, env


# Independent from-scratch Theorem 3.6 checker (does NOT trust Const_DAG!)
def ty_o(d):
    # D = ('bang', k, F) with k >= 1, or ('lin', k, F) with k >= 0
    return ("lin", d[1], d[2])


def ty_is_bang(d):
    return d[0] == "bang"


def verify_thm36_from_dag(sys_d, b_sol, env):
    uf = sys_d["uf"]
    memo = {}

    def build_body(r):
        r = uf.find(r)
        if r in memo:
            return memo[r]
        if uf.kind[r] == "var":
            res = ("atom", r)
        else:
            l, rr = uf.ch[r]
            bd, cd, cc = sys_d["arr_params"][r]
            bk = b_sol[bd]
            ck = env[cd]
            ckc = env[cc]
            assert ck >= 0 and ckc >= 0
            if bk == 1:
                assert ck >= 1
                dom = ("bang", ck, build_body(l))
            else:
                dom = ("lin", ck, build_body(l))
            cod = ("lin", ckc, build_body(rr))
            res = ("arr", dom, cod)
        memo[r] = res
        return res

    vtypes = {}
    for v, (bx, cx) in sys_d["vparams"].items():
        ck = env[cx]
        assert ck >= 0
        body = build_body(sys_d["var_ty"][v])
        if b_sol[bx] == 1:
            assert ck >= 1
            vtypes[v] = ("bang", ck, body)
        else:
            vtypes[v] = ("lin", ck, body)

    def build_pterm(t):
        mu = env["m_" + str(t[0])]
        if t[1] == "var":
            return ("p", mu, ("var", t[2], vtypes[t[2]]))
        if t[1] == "lam":
            return ("p", mu, ("lam", t[2], vtypes[t[2]], build_pterm(t[3])))
        return ("p", mu, ("app", build_pterm(t[2]), build_pterm(t[3])))

    pt = build_pterm(sys_d["it"])
    verify_thm36_pterm(pt)
    return pt


def verify_thm36_pterm(pt):
    # Independently check Regularity, Local typing (i)+(ii), Bracketing, and Bang
    # on a concrete regular pseudo-term pt = ('p', m, body).
    def check_local(p, env_v):
        assert p[0] == "p"
        m = p[1]
        b = p[2]
        if b[0] == "var":
            vname = b[1]
            dt = b[2]
            assert env_v[vname] == dt
            out_k = m + dt[1]
            assert out_k >= 0
            return ("lin", out_k, dt[2])
        if b[0] == "lam":
            vname = b[1]
            dt = b[2]
            env2 = dict(env_v)
            env2[vname] = dt
            ab = check_local(b[3], env2)
            assert m >= 0
            return ("lin", m, ("arr", dt, ab))
        a1 = check_local(b[1], env_v)
        a2 = check_local(b[2], env_v)
        assert a1[1] == 0
        assert a1[2][0] == "arr"
        dom = a1[2][1]
        cod = a1[2][2]
        assert ty_o(dom) == a2
        out_k = m + cod[1]
        assert out_k >= 0
        return ("lin", out_k, cod[2])

    init_env = {}

    def collect_fv(p, bound):
        b = p[2]
        if b[0] == "var":
            if b[1] not in bound:
                init_env[b[1]] = b[2]
        elif b[0] == "lam":
            collect_fv(b[3], bound.union((b[1],)))
        else:
            collect_fv(b[1], bound)
            collect_fv(b[2], bound)

    collect_fv(pt, frozenset())
    check_local(pt, init_env)

    # Local typing (ii): repeated variable has bang type.
    def occ_cnt(p, vname):
        b = p[2]
        if b[0] == "var":
            if b[1] == vname:
                return 1
            return 0
        if b[0] == "lam":
            return occ_cnt(b[3], vname)
        return occ_cnt(b[1], vname) + occ_cnt(b[2], vname)

    def check_dup(p):
        b = p[2]
        if b[0] == "lam":
            if occ_cnt(b[3], b[1]) >= 2:
                assert ty_is_bang(b[2])
            check_dup(b[3])
        elif b[0] == "app":
            check_dup(b[1])
            check_dup(b[2])

    check_dup(pt)
    for fv, fdt in init_env.items():
        if occ_cnt(pt, fv) >= 2:
            assert ty_is_bang(fdt)

    # Helper to expand s = §^m body into door-by-door explicit checks (strictly checking
    # Bracketing (i), (ii.a), (ii.b) and Bang (i), (ii) directly on door sums!).
    def check_brk(p, bound, s_sum):
        cur = s_sum + p[1]
        b = p[2]
        if b[0] == "var":
            if b[1] not in bound:
                assert cur == 0
        elif b[0] == "lam":
            # wbracket on doors(root, lam): every prefix >= 0
            assert s_sum >= 0 and cur >= 0
            # Only check prefixes on paths leading to occurrences of b[1]!
            def scan_occ(q, q_sum, prefs):
                qc = q_sum + q[1]
                qb = q[2]
                if qb[0] == "var":
                    if qb[1] == b[1]:
                        for pf in prefs:
                            assert pf >= 0
                        assert qc == 0
                elif qb[0] == "lam":
                    if qb[1] != b[1]:
                        scan_occ(qb[3], qc, prefs + (qc,))
                else:
                    scan_occ(qb[1], qc, prefs + (qc,))
                    scan_occ(qb[2], qc, prefs + (qc,))

            scan_occ(b[3], 0, (0,))
            check_brk(b[3], bound.union((b[1],)), cur)
        else:
            check_brk(b[1], bound, cur)
            check_brk(b[2], bound, cur)

    # Check wbracket for free vars and lambdas via full path prefixes.
    def check_root_brk(p, bound, s_sum, prefs):
        cur = s_sum + p[1]
        b = p[2]
        if b[0] == "var":
            if b[1] not in bound:
                for pf in prefs:
                    assert pf >= 0
                assert cur == 0
        elif b[0] == "lam":
            for pf in prefs:
                assert pf >= 0
            assert cur >= 0
            check_root_brk(b[3], bound.union((b[1],)), cur, prefs + (cur,))
        else:
            check_root_brk(b[1], bound, cur, prefs + (cur,))
            check_root_brk(b[2], bound, cur, prefs + (cur,))

    check_brk(pt, frozenset(), 0)
    check_root_brk(pt, frozenset(), 0, (0,))

    # Check Bang (i) and (ii) directly!
    def focc_pt(p, bound):
        b = p[2]
        if b[0] == "var":
            if b[1] not in bound:
                return [(b[1], b[2])]
            return []
        if b[0] == "lam":
            return focc_pt(b[3], bound.union((b[1],)))
        return focc_pt(b[1], bound) + focc_pt(b[2], bound)

    def check_bang(p, env_v):
        b = p[2]
        if b[0] == "lam":
            env2 = dict(env_v)
            env2[b[1]] = b[2]
            check_bang(b[3], env2)
        elif b[0] == "app":
            a1 = check_local(b[1], env_v)
            dom = a1[2][1]
            arg = b[2]
            if ty_is_bang(dom):
                fos = focc_pt(arg, frozenset())
                assert len(fos) <= 1
                if len(fos) == 1:
                    fv_name, fv_dt = fos[0]
                    assert ty_is_bang(fv_dt)
                    # Lemma 3.3: s(doors(arg, x)) == 0, and every other door-extreme subterm >= 1.
                    def chk_arg1(q, q_sum, is_top):
                        qc = q_sum + q[1]
                        qb = q[2]
                        if not is_top:
                            assert q_sum >= 1
                        if qb[0] == "var":
                            if qb[1] == fv_name:
                                assert qc == 0
                            else:
                                assert qc >= 1
                        elif qb[0] == "lam":
                            assert qc >= 1
                            chk_arg1(qb[3], qc, False)
                        else:
                            assert qc >= 1
                            chk_arg1(qb[1], qc, False)
                            chk_arg1(qb[2], qc, False)

                    chk_arg1(arg, 0, True)
                else:
                    def chk_arg0(q, q_sum, is_top):
                        qc = q_sum + q[1]
                        qb = q[2]
                        if not is_top:
                            assert q_sum >= 1
                        if qb[0] == "var":
                            assert qc >= 1
                        elif qb[0] == "lam":
                            assert qc >= 1
                            chk_arg0(qb[3], qc, False)
                        else:
                            assert qc >= 1
                            chk_arg0(qb[1], qc, False)
                            chk_arg0(qb[2], qc, False)

                    chk_arg0(arg, 0, True)
            check_bang(b[1], env_v)
            check_bang(arg, env_v)

    check_bang(pt, init_env)


# Unshared Const(M) check (verify DAG witness induces valid unshared solution).
def check_unshared_const(sys_d, b_sol, env):
    uf = sys_d["uf"]
    unfold_memo = {}

    def unfold_lin(r, ck):
        r = uf.find(r)
        if uf.kind[r] == "var":
            return ("lin", ck, ("atom", r))
        l, rr = uf.ch[r]
        bd, cd, cc = sys_d["arr_params"][r]
        return ("lin", ck, ("arr", unfold_bang(l, b_sol[bd], env[cd]), unfold_lin(rr, env[cc])))

    def unfold_bang(r, bk, ck):
        r = uf.find(r)
        if uf.kind[r] == "var":
            return ("bang" if bk == 1 else "lin", ck, ("atom", r))
        l, rr = uf.ch[r]
        bd, cd, cc = sys_d["arr_params"][r]
        return (
            "bang" if bk == 1 else "lin",
            ck,
            ("arr", unfold_bang(l, b_sol[bd], env[cd]), unfold_lin(rr, env[cc])),
        )

    def check_adm(e):
        assert e[1] >= 0
        if e[0] == "bang":
            assert e[1] >= 1
        if e[2][0] == "arr":
            check_adm(e[2][1])
            check_adm(e[2][2])

    vtypes = {}
    for v, (bx, cx) in sys_d["vparams"].items():
        vt = unfold_bang(sys_d["var_ty"][v], b_sol[bx], env[cx])
        check_adm(vt)
        vtypes[v] = vt

    def go(t):
        mu = env["m_" + str(t[0])]
        if t[1] == "var":
            d = vtypes[t[2]]
            outk = mu + d[1]
            assert outk >= 0
            return ("lin", outk, d[2])
        if t[1] == "lam":
            assert mu >= 0
            return ("lin", mu, ("arr", vtypes[t[2]], go(t[3])))
        a1 = go(t[2])
        a2 = go(t[3])
        assert a1[1] == 0
        dom = a1[2][1]
        cod = a1[2][2]
        assert ty_o(dom) == a2
        outk = mu + cod[1]
        assert outk >= 0
        return ("lin", outk, cod[2])

    res = go(sys_d["it"])
    check_adm(res)
    return unfold_memo


def simple_tree_size(uf, r):
    r = uf.find(r)
    if uf.kind[r] == "var":
        return 1
    l, rr = uf.ch[r]
    return 1 + simple_tree_size(uf, l) + simple_tree_size(uf, rr)


def dag_node_count(uf, r, seen):
    r = uf.find(r)
    if r in seen:
        return 0
    seen.add(r)
    if uf.kind[r] == "var":
        return 1
    l, rr = uf.ch[r]
    return 1 + dag_node_count(uf, l, seen) + dag_node_count(uf, rr, seen)


def max_nnz_of_sys(sys_d):
    mx = 0
    for d in sys_d["eqs"]:
        nz = len([c for c in d.values() if c != 0])
        if nz > mx:
            mx = nz
    for d, _ in sys_d["geqs"]:
        nz = len([c for c in d.values() if c != 0])
        if nz > mx:
            mx = nz
    for _, d in sys_d["mixed_eq"]:
        nz = len([c for c in d.values() if c != 0])
        if nz > mx:
            mx = nz
    for _, d in sys_d["mixed_ge1"]:
        nz = len([c for c in d.values() if c != 0])
        if nz > mx:
            mx = nz
    return mx


# Named benchmarks & exact integer witnesses (minimal L1-norm nonzero entries)
I = L("x", V("x"))
K = L("x", L("y", V("x")))
S = L("x", L("y", L("z", A(A(V("x"), V("z")), A(V("y"), V("z"))))))
C0 = L("f", L("x", V("x")))
C1 = L("f", L("x", A(V("f"), V("x"))))
C2 = L("f", L("x", A(V("f"), A(V("f"), V("x")))))
C3 = L("f", L("x", A(V("f"), A(V("f"), A(V("f"), V("x"))))))
SUCC = L("n", L("f", L("x", A(V("f"), A(A(V("n"), V("f")), V("x"))))))
EXP = L("n", A(V("n"), C2))
MULT = L(
    "n",
    L(
        "m",
        A(
            A(V("m"), L("k", L("f", L("x", A(A(V("n"), V("f")), A(A(V("k"), V("f")), V("x"))))))),
            C0,
        ),
    ),
)
DUP = L("p", L("f", A(A(V("f"), V("p")), V("p"))))


def exp_k(k):
    t = I
    for _ in range(k):
        t = A(DUP, t)
    return t


WITNESSES = [
    ("I", I, {}),
    ("K", K, {}),
    ("S", S, {"cd_4": 1, "cd_6": 1, "cd_9": 1, "cx_v_3": 1}),
    ("C0", C0, {}),
    ("C1", C1, {}),
    ("C2", C2, {"cc_7": 1, "cd_7": 1, "cx_v_1": 1, "m_2": 1, "m_4": -1, "m_6": -1}),
    ("C3", C3, {"cc_9": 1, "cd_9": 1, "cx_v_1": 1, "m_2": 1, "m_4": -1, "m_6": -1, "m_8": -1}),
    (
        "SUCC",
        SUCC,
        {"cc_6": 1, "cc_9": 1, "cd_10": 1, "cd_4": 1, "cx_v_2": 1, "m_4": 1, "m_5": -1, "m_6": -1},
    ),
    ("EXP", EXP, {"cc_8": 1, "cd_8": 1, "cx_v_2": 1, "m_5": 1, "m_7": -1, "m_9": -1}),
    ("MULT", MULT, {"cd_14": 1, "cd_6": 1, "cd_8": 1, "cx_v_4": 1}),
    (
        "C2_I",
        A(C2, I),
        {"cc_11": 1, "cd_11": 1, "cx_v_1": 1, "m_3": 1, "m_5": -1, "m_7": -1, "m_9": 1},
    ),
    ("Exp1", exp_k(1), {"cd_11": 1, "cd_3": 1, "cd_5": 1, "cx_v_1": 1, "m_9": 1}),
    (
        "Exp2",
        exp_k(2),
        {
            "cd_11": 1, "cd_13": 1, "cd_19": 1, "cd_21": 1,
            "cd_3": 1, "cd_5": 1, "cx_v_1": 1, "cx_v_3": 1,
            "m_17": 1, "m_9": 1,
        },
    ),
    (
        "Exp3",
        exp_k(3),
        {
            "cd_11": 1, "cd_13": 1, "cd_19": 1, "cd_21": 1,
            "cd_27": 1, "cd_29": 1, "cd_3": 1, "cd_31": 1,
            "cd_5": 1, "cx_v_1": 1, "cx_v_3": 1, "cx_v_5": 1,
            "m_17": 1, "m_25": 1, "m_9": 1,
        },
    ),
    (
        "Exp4",
        exp_k(4),
        {
            "cd_11": 1, "cd_13": 1, "cd_19": 1, "cd_21": 1,
            "cd_27": 1, "cd_29": 1, "cd_3": 1, "cd_35": 1,
            "cd_37": 1, "cd_39": 1, "cd_41": 1, "cd_5": 1,
            "cx_v_1": 1, "cx_v_3": 1, "cx_v_5": 1, "cx_v_7": 1,
            "m_17": 1, "m_25": 1, "m_33": 1, "m_9": 1,
        },
    ),
]


def check_2_and_3():
    unshared_checked = 0
    for name, term, wit in WITNESSES:
        sys_d = build_const_dag(term)
        b_sol, env = fill_d_and_check_dag(sys_d, wit)
        verify_thm36_from_dag(sys_d, b_sol, env)
        if name != "Exp4":
            check_unshared_const(sys_d, b_sol, env)
            unshared_checked = unshared_checked + 1
    return len(WITNESSES), unshared_checked


def make_p_term(k):
    body = V("p" + str(k))
    j = k
    while j >= 1:
        rhs = L("f", A(A(V("f"), V("p" + str(j - 1))), V("p" + str(j - 1))))
        body = A(L("p" + str(j), body), rhs)
        j = j - 1
    return A(L("p0", body), I)


def check_4_infeasible():
    bool_bad = [
        ("C2_C2", A(C2, C2)),
        ("C2_C3", A(C2, C3)),
        ("C2_C2_C2", A(A(C2, C2), C2)),
        ("P_2", make_p_term(2)),
    ]
    for name, term in bool_bad:
        sys_d = build_const_dag(term)
        assert solve_bool(sys_d) is None, name

    # Linear-infeasible term: DUP (DUP (lambda a. F0)).
    # Boolean closure succeeds, yet exact integer Farkas certificate proves no Q/Z solution!
    t_lin = A(DUP, A(DUP, L("a", V("F0"))))
    sys_lin = build_const_dag(t_lin)
    b_sol = solve_bool(sys_lin)
    assert b_sol is not None
    eqs2 = list(sys_lin["eqs"]) + [d for b, d in sys_lin["mixed_eq"] if b_sol[b] == 1]
    geqs2 = list(sys_lin["geqs"]) + [(d, 1) for b, d in sys_lin["mixed_ge1"] if b_sol[b] == 1]
    # Verify exact Farkas certificate:
    # (1)*(d_18 - d_9 == 0) + (-1)*(d_18 == 0) + (1)*(d_9 - d_1 >= 1) + (1)*(d_1 >= 0) => 0 >= 1!
    d1 = sys_lin["d_of"][1]
    d9 = sys_lin["d_of"][9]
    d18 = sys_lin["d_of"][18]
    c_eq_a = {d18: 1, d9: -1}
    c_eq_b = {d18: 1}
    c_ge_a = ({d9: 1, d1: -1}, 1)
    c_ge_b = ({d1: 1}, 0)
    assert c_eq_a in eqs2, "missing Bang(ii) eq d_18 - d_9 = 0"
    assert c_eq_b in eqs2, "missing Bracket eq d_18 = 0"
    assert c_ge_a in geqs2, "missing outer Bang(ii) geq d_9 - d_1 >= 1"
    assert c_ge_b in geqs2, "missing Bracket wbracket geq d_1 >= 0"
    # Verify Farkas linear combination sums identically to 0 on all vars and rhs = 1 > 0.
    comb = {}
    for coef, eq in ((1, c_eq_a), (-1, c_eq_b), (1, c_ge_a[0]), (1, c_ge_b[0])):
        for k, v in eq.items():
            comb[k] = comb.get(k, 0) + coef * v
    for k, v in comb.items():
        assert v == 0, (k, v)
    rhs_sum = 1 * c_ge_a[1] + 1 * c_ge_b[1]
    assert rhs_sum == 1
    return len(bool_bad), rhs_sum


def check_5_exp_scaling():
    pow2 = 1
    for k in range(0, 9):
        t = exp_k(k)
        sys_d = build_const_dag(t)
        root_r = sys_d["node_ty"][sys_d["it"][0]]
        t_sz = simple_tree_size(sys_d["uf"], root_r)
        d_sz = dag_node_count(sys_d["uf"], root_r, set())
        assert t_sz == 8 * pow2 - 5, (k, t_sz, pow2)
        assert d_sz == 4 * k + 2, (k, d_sz)
        assert sys_d["term_sz"] == 8 * k + 2, (k, sys_d["term_sz"])
        assert len(sys_d["bvars"]) + len(sys_d["ivars"]) <= 7 * sys_d["term_sz"]
        assert max_nnz_of_sys(sys_d) <= 3
        pow2 = pow2 * 2
    return 8 * 256 - 5, 4 * 8 + 2


def check_6_strip_lemma():
    # Non-principal N'_DLAL decoration of C2 = lam f. lam x. f (f x):
    # Instantiate alpha := (beta -> beta), decorate f : !((beta -o beta) -o (beta -o beta)),
    # x : §(beta -o beta), body : §((¯§f)((¯§f)(¯§x))) : §(beta -o beta)!
    bb = ("arr", ("lin", 0, ("atom", 0)), ("lin", 0, ("atom", 0)))
    f_dom = ("bang", 1, ("arr", ("lin", 0, bb), ("lin", 0, bb)))
    x_dom = ("lin", 1, bb)
    pt_nonprin = (
        "p", 0, (
            "lam", "f", f_dom, (
                "p", 0, (
                    "lam", "x", x_dom, (
                        "p", 1, (
                            "app",
                            ("p", -1, ("var", "f", f_dom)),
                            (
                                "p", 0, (
                                    "app",
                                    ("p", -1, ("var", "f", f_dom)),
                                    ("p", -1, ("var", "x", x_dom)),
                                )
                            ),
                        )
                    )
                )
            )
        )
    )
    verify_thm36_pterm(pt_nonprin)

    # Apply strip_alpha: replace body bb with ("atom", 99) preserving outer (kind, k).
    def strip_alpha(e):
        return (e[0], e[1], ("atom", 99))

    def strip_f(e):
        return (e[0], e[1], ("arr", strip_alpha(e[2][1]), strip_alpha(e[2][2])))

    f_s = strip_f(f_dom)
    x_s = strip_alpha(x_dom)
    pt_stripped = (
        "p", 0, (
            "lam", "f", f_s, (
                "p", 0, (
                    "lam", "x", x_s, (
                        "p", 1, (
                            "app",
                            ("p", -1, ("var", "f", f_s)),
                            (
                                "p", 0, (
                                    "app",
                                    ("p", -1, ("var", "f", f_s)),
                                    ("p", -1, ("var", "x", x_s)),
                                )
                            ),
                        )
                    )
                )
            )
        )
    )
    verify_thm36_pterm(pt_stripped)
    return 1


def main():
    binops, unops = self_audit()
    print("CHECK_1_PASS ast_audit binops=" + str(binops) + " unops=" + str(unops))
    n_wit, n_uns = check_2_and_3()
    print("CHECK_2_PASS thm36_dag_witnesses=" + str(n_wit))
    print("CHECK_3_PASS unshared_const_equiv=" + str(n_uns))
    n_bool, farkas_rhs = check_4_infeasible()
    print("CHECK_4_PASS infeasible bool=" + str(n_bool) + " lin_farkas_rhs=" + str(farkas_rhs))
    t8, d8 = check_5_exp_scaling()
    print("CHECK_5_PASS exp_scaling T8=" + str(t8) + " D8=" + str(d8) + " max_nnz<=3")
    s_ok = check_6_strip_lemma()
    print("CHECK_6_PASS strip_lemma=" + str(s_ok))
    print("ALL_CHECKS_PASSED")
    print("PASS")


if __name__ == "__main__":
    main()
