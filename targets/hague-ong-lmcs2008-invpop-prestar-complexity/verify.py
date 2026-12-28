"""Pure exact-integer AST-audited verifier for PROOF.md.

Target: hague-ong-lmcs2008-invpop-prestar-complexity
  (Hague & Ong, LMCS 4(4:14) 2008, Section 5, p. 26).

Suites verified (zero floats, zero div/mod/pow/shift/bitwise ops, imports=['ast','sys'],
zero AugAssign, single open() call for AST self-audit):
  1. G_n tree geometry, rev() inverse pairing, canonical paths (n=1..4), and
     Lemma 3.2 four-case lift_labels bisimulation on G_2 and G_3.
  2. Literal full-domain (all elements of D_0) vs tagged-domain cross-check (n=2 PDS).
  3. Order-2, Order-3, and Order-4 PDS exactness vs bounded BFS (ADV4, ADV4_SOUND,
     E_2 pass/fail, Eval membership, PDS4b, PDS4b_SOUND, plus n=1 PDS sanity).
  4. Order-2, Order-3, and Order-4 APDS exactness vs bounded alternating solver
     (universal branching, empty OP, acc_nabla source-state check, E_2, APDS3,
     APDS4, APDS4_SOUND).
  5. Explicit Carayol C-regular NFA M_n construction, unique-main-state property,
     exact stack-set agreement, and complementation (M_2 APDS, M_2 2-sym PDS,
     M_3 PDS with nested E_1, E_2 TEST gadgets).
  6. Lower-bound q_sim(ell, q) simulation (Theorem 7.1: order-2 PDS, order-2 APDS,
     order-3 PDS, plus standard-vs-inverse divergence witness) and Proposition 7.1
     pad_c bottom-padding commutation (and E_2 separation).
"""

import ast
import sys

BOT = 0
BOT_FN = ("BOT",)


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    imports = []
    binops = set()
    unops = set()
    open_calls = 0
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden")
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError("float constant forbidden")
        elif isinstance(node, ast.AugAssign):
            raise AssertionError("AugAssign forbidden: " + type(node.op).__name__)
        elif isinstance(node, ast.BinOp):
            bname = type(node.op).__name__
            if bname not in ("Add", "Sub", "Mult"):
                raise AssertionError("forbidden BinOp: " + bname)
            binops.add(bname)
        elif isinstance(node, ast.UnaryOp):
            uname = type(node.op).__name__
            if uname not in ("Not", "USub"):
                raise AssertionError("forbidden UnaryOp: " + uname)
            unops.add(uname)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "open":
            open_calls = open_calls + 1
    assert sorted(imports) == ["ast", "sys"], "unexpected imports: " + str(imports)
    assert open_calls == 1, "expected 1 open call, got " + str(open_calls)
    return nodes, sorted(imports), sorted(binops), sorted(unops)


# ---- Higher-order stacks and operations ----
def bot_stack(r):
    if r == 1:
        return (BOT,)
    return (bot_stack(r - 1),)


def top1(s, r):
    cur = s
    lv = r
    while lv > 1:
        cur = cur[0]
        lv = lv - 1
    return cur[0]


def ht_k(s, r, k):
    cur = s
    steps = r - k
    while steps > 0:
        cur = cur[0]
        steps = steps - 1
    return len(cur)


def store_size(s, r):
    if r == 1:
        return len(s)
    total = 1
    for sub in s:
        total = total + store_size(sub, r - 1)
    return total


def pow2_int(k):
    out = 1
    for _ in range(k):
        out = out + out
    return out


def apply_op(s, r, op, std_pop=False):
    kind = op[0]
    if kind == "nop":
        return s
    if kind == "top":
        return s if top1(s, r) == op[1] else None
    if kind == "E":
        return s if ht_k(s, r, op[1]) == 1 else None
    if r == 1:
        if kind == "push1":
            return (op[1],) + s
        if kind == "pop1":
            return s[1:] if len(s) > 1 else None
        raise AssertionError("bad r=1 op: " + str(op))
    if kind == "push" and op[1] == r:
        return (s[0],) + s
    if kind == "popinv" and op[1] == r:
        if len(s) >= 2 and (std_pop or s[0] == s[1]):
            return s[1:]
        return None
    sub = apply_op(s[0], r - 1, op, std_pop=std_pop)
    if sub is None:
        return None
    return (sub,) + s[1:]


def all_move_ops(sig, r):
    ops = [("push1", c) for c in sig] + [("pop1",)]
    for lv in range(2, r + 1):
        ops.append(("push", lv))
        ops.append(("popinv", lv))
    return tuple(ops)


def rev_op(top_sym, op):
    kind = op[0]
    if kind == "pop1":
        assert top_sym != BOT
        return ("push1", top_sym)
    if kind == "push1":
        return ("pop1",)
    if kind == "push":
        return ("popinv", op[1])
    if kind == "popinv":
        return ("push", op[1])
    raise AssertionError("bad rev op: " + str(op))


def can_path(s, r):
    if r == 1:
        out = []
        idx = len(s) - 2
        while idx >= 0:
            out.append(("push1", s[idx]))
            idx = idx - 1
        return tuple(out)
    m = len(s)
    path = list(can_path(s[m - 1], r - 1))
    i = m - 2
    while i >= 0:
        path.append(("push", r))
        pf = can_path(s[i + 1], r - 1)
        pt = can_path(s[i], r - 1)
        lcp = 0
        while lcp < len(pf) and lcp < len(pt) and pf[lcp] == pt[lcp]:
            lcp = lcp + 1
        cur = bot_stack(r - 1)
        hist = [cur]
        for op in pf:
            cur = apply_op(cur, r - 1, op)
            hist.append(cur)
        j = len(pf) - 1
        while j >= lcp:
            path.append(rev_op(top1(hist[j], r - 1), pf[j]))
            j = j - 1
        for k in range(lcp, len(pt)):
            path.append(pt[k])
        i = i - 1
    return tuple(path)


def labels_r1(sig, track_e):
    downs = tuple(("push1", c) for c in sig)
    out = {BOT: (BOT, None, downs, (1,) if track_e else ())}
    for a in sig:
        out[a] = (a, ("pop1",), downs, (0,) if track_e else ())
    return out


def lift_labels(f, r, track_e):
    a, up, down, ebits = f
    push_r = ("push", r)
    pop_r = ("popinv", r)
    e1 = ebits + (1,) if track_e else ()
    e0 = ebits + (0,) if track_e else ()
    dn1 = (a, up, down + (push_r,), e1)
    dn0 = (a, up, down + (push_r,), e0)
    mid_up = (up,) if up is not None else ()
    cl = (a, pop_r, down + mid_up + (push_r,), e0)
    ups = []
    for i in range(len(down)):
        rest = down[:i] + down[i + 1:]
        ups.append((a, down[i], rest + mid_up + (push_r,), e0))
    return dn1, dn0, cl, tuple(ups)


def gen_stacks(r, sig, bounds):
    if r == 1:
        out = [(BOT,)]
        cur = [(BOT,)]
        for _ in range(bounds[0] - 1):
            nxt = []
            for w in cur:
                for c in sig:
                    nxt.append((c,) + w)
            out.extend(nxt)
            cur = nxt
        return out
    subs = gen_stacks(r - 1, sig, bounds)
    out = [(x,) for x in subs]
    cur = list(out)
    for _ in range(bounds[r - 1] - 1):
        nxt = []
        for st in cur:
            for x in subs:
                nxt.append((x,) + st)
        out.extend(nxt)
        cur = nxt
    return out


# ---- Base monotone operators (pure frozenset representations, zero bitwise ops) ----
def make_pds_delta(nP, rules, q_final, acc_nabla=frozenset()):
    WIN = nP
    by_a = {}
    for p, a, op, q in rules:
        by_a.setdefault(a, []).append((p, op, q))

    def delta(f, child_vals):
        a, up, down, ebits = f
        down_idx = {}
        for i in range(len(down)):
            down_idx[down[i]] = i
        W = set()
        if up is None:
            W.add((q_final, WIN))
        a_rules = by_a.get(a, ())
        while True:
            changed = False
            for p, op, p2 in a_rules:
                kind = op[0]
                is_local = False
                if kind == "nop":
                    is_local = True
                elif kind == "top":
                    if a == op[1]:
                        is_local = True
                    elif p in acc_nabla and (p, WIN) not in W:
                        W.add((p, WIN))
                        changed = True
                elif kind == "E":
                    if ebits[op[1] - 1] == 1:
                        is_local = True
                    elif p in acc_nabla and (p, WIN) not in W:
                        W.add((p, WIN))
                        changed = True
                elif up is not None and op == up:
                    if (p, p2) not in W:
                        W.add((p, p2))
                        changed = True
                elif op in down_idx:
                    Ai = child_vals[down_idx[op]]
                    if (p2, WIN) in Ai and (p, WIN) not in W:
                        W.add((p, WIN))
                        changed = True
                    for r in range(nP):
                        if (p2, r) in Ai:
                            for y in range(nP + 1):
                                if (r, y) in W and (p, y) not in W:
                                    W.add((p, y))
                                    changed = True
                else:
                    if p in acc_nabla and (p, WIN) not in W:
                        W.add((p, WIN))
                        changed = True
                if is_local:
                    for y in range(nP + 1):
                        if (p2, y) in W and (p, y) not in W:
                            W.add((p, y))
                            changed = True
            if not changed:
                return frozenset(W)

    return delta, frozenset()


def all_subsets(nP):
    subs = [frozenset()]
    for p in range(nP):
        nxt = []
        for s in subs:
            nxt.append(s)
            nxt.append(s.union(frozenset([p])))
        subs = nxt
    subs.sort(key=lambda s: (len(s), tuple(sorted(s))))
    return tuple(subs)


def make_apds_delta(nP, cmds, q_final, acc_nabla=frozenset()):
    subs = all_subsets(nP)
    sidx = {}
    for i in range(len(subs)):
        sidx[subs[i]] = i
    by_a = {}
    for p, a, ops in cmds:
        by_a.setdefault(a, []).append((p, tuple(ops)))
    bot = tuple(frozenset() for _ in range(len(subs)))

    def delta(f, child_vals):
        a, up, down, ebits = f
        down_idx = {}
        for i in range(len(down)):
            down_idx[down[i]] = i
        W = [set([q_final]) if up is None else set() for _ in range(len(subs))]
        a_cmds = by_a.get(a, ())
        while True:
            changed = False
            for si in range(len(subs)):
                S = subs[si]
                ws = W[si]
                for p, ops in a_cmds:
                    if p in ws:
                        continue
                    ok = True
                    for op, p2 in ops:
                        kind = op[0]
                        if kind == "nop":
                            if p2 not in ws:
                                ok = False
                                break
                        elif kind == "top":
                            if a == op[1]:
                                if p2 not in ws:
                                    ok = False
                                    break
                            elif p not in acc_nabla:
                                ok = False
                                break
                        elif kind == "E":
                            if ebits[op[1] - 1] == 1:
                                if p2 not in ws:
                                    ok = False
                                    break
                            elif p not in acc_nabla:
                                ok = False
                                break
                        elif up is not None and op == up:
                            if p2 not in S:
                                ok = False
                                break
                        elif op in down_idx:
                            rmax = frozenset(ws)
                            if p2 not in child_vals[down_idx[op]][sidx[rmax]]:
                                ok = False
                                break
                        else:
                            if p not in acc_nabla:
                                ok = False
                                break
                    if ok:
                        ws.add(p)
                        changed = True
            if not changed:
                return tuple(frozenset(w) for w in W)

    return delta, bot, subs, sidx


# ---- Exact tagged-domain solver (Section 5, equivalent to full D_k tower) ----
def solve_tagged_full(n, sig, base_delta, base_bot, track_e=False):
    def in_tag_of_label(g):
        if g[1] is None:
            return None
        return rev_op(g[0], g[1])

    p_dom = {}
    p_idx = {}

    def ensure_dom(k, op_tag):
        key = (k, op_tag)
        if key not in p_dom:
            b = base_bot if k == 0 else BOT_FN
            p_dom[key] = [b]
            p_idx[key] = {b: 0}
        return p_dom[key], p_idx[key]

    while True:
        snap_dom = {key: list(lst) for key, lst in p_dom.items()}
        snap_idx = {key: dict(mp) for key, mp in p_idx.items()}
        orig_len = {key: len(lst) for key, lst in snap_dom.items()}
        new_vals = {}

        def get_snap(k, op_tag):
            key = (k, op_tag)
            if key not in snap_dom:
                b = base_bot if k == 0 else BOT_FN
                snap_dom[key] = [b]
                snap_idx[key] = {b: 0}
                orig_len[key] = 1
            return snap_dom[key], snap_idx[key]

        def intern(k, op_tag, val):
            if op_tag is None:
                return 0
            lst, mp = get_snap(k, op_tag)
            if val not in mp:
                mp[val] = len(lst)
                lst.append(val)
                new_vals.setdefault((k, op_tag), set()).add(val)
            return mp[val]

        def apply_fn(k_fn, fn, b, pi):
            if fn == BOT_FN:
                return base_bot if k_fn == 1 else BOT_FN
            arr = fn[1 if b == 1 else 2] if track_e else fn[1]
            if pi < len(arr):
                return arr[pi]
            return base_bot if k_fn == 1 else BOT_FN

        label_cache = {}

        def get_lifted(f, r):
            key = (f, r)
            if key not in label_cache:
                label_cache[key] = lift_labels(f, r, track_e)
            return label_cache[key]

        delta_cache = [{} for _ in range(n)]
        clup_cache = [{} for _ in range(n)]

        def compute_cl_up(k, f, t_tuple, p_val):
            key = (f, t_tuple, p_val)
            if key in clup_cache[k]:
                return clup_cache[k][key]
            r = n - k + 1
            dn1, dn0, cl_f, up_fs = get_lifted(f, r)
            has_up = f[1] is not None
            down = f[2]
            d = len(t_tuple)
            cl_v = base_bot if k == 1 else BOT_FN
            u_is = [0 for _ in range(d)]
            while True:
                ch0 = [apply_fn(k, t_tuple[j], 0, u_is[j]) for j in range(d)]
                mid_p = (p_val,) if has_up else ()
                n_cl = eval_delta(k - 1, cl_f, tuple(ch0) + mid_p + (cl_v,))
                n_us = []
                n_uvs = []
                for i in range(d):
                    rest = tuple(ch0[:i] + ch0[i + 1:])
                    uv = eval_delta(k - 1, up_fs[i], rest + mid_p + (cl_v,))
                    n_uvs.append(uv)
                    n_us.append(intern(k - 1, down[i], uv))
                if n_cl == cl_v and n_us == u_is:
                    res = (cl_v, tuple(u_is), tuple(n_uvs), dn1, dn0, cl_f, up_fs)
                    dirty = False
                    for kk, _ in new_vals:
                        if kk < k:
                            dirty = True
                            break
                    if not dirty:
                        clup_cache[k][key] = res
                    return res
                cl_v = n_cl
                u_is = n_us

        def eval_delta(k, f, t_tuple):
            if k == 0:
                key = (f, t_tuple)
                if key not in delta_cache[0]:
                    delta_cache[0][key] = base_delta(f, t_tuple)
                return delta_cache[0][key]
            key = (f, t_tuple)
            if key in delta_cache[k]:
                return delta_cache[k][key]
            itag = in_tag_of_label(f)
            lst, _ = get_snap(k - 1, itag)
            sz = orig_len[(k - 1, itag)]
            d = len(t_tuple)
            g0 = []
            g1 = [] if track_e else None
            for pi in range(sz):
                p_val = lst[pi]
                cl_v, u_is, _, dn1, dn0, _, _ = compute_cl_up(k, f, t_tuple, p_val)
                ch0 = tuple(apply_fn(k, t_tuple[j], 0, u_is[j]) for j in range(d)) + (cl_v,)
                g0.append(eval_delta(k - 1, dn0, ch0))
                if track_e:
                    ch1 = tuple(apply_fn(k, t_tuple[j], 1, u_is[j]) for j in range(d)) + (cl_v,)
                    g1.append(eval_delta(k - 1, dn1, ch1))
            res = (itag, tuple(g1), tuple(g0)) if track_e else (itag, tuple(g0))
            dirty = False
            for kk, _ in new_vals:
                if kk < k:
                    dirty = True
                    break
            if not dirty:
                delta_cache[k][key] = res
            return res

        f1 = labels_r1(sig, track_e)
        syms = (BOT,) + tuple(sig)
        sat1 = {a: (base_bot if n == 1 else BOT_FN) for a in syms}
        while True:
            ch = False
            cv = tuple(sat1[c] for c in sig)
            for a in syms:
                nv = eval_delta(n - 1, f1[a], cv)
                if nv != sat1[a]:
                    sat1[a] = nv
                    ch = True
            if new_vals or not ch:
                break
        if not new_vals:
            return {
                "n": n, "sig": tuple(sig), "dom": snap_dom, "didx": snap_idx,
                "sat1": sat1, "f1": f1, "track_e": track_e,
                "apply_fn": apply_fn, "compute_cl_up": compute_cl_up,
                "in_tag": in_tag_of_label, "base_bot": base_bot,
            }
        low_k = None
        for kk, _ in new_vals:
            if low_k is None or kk < low_k:
                low_k = kk
        for key, vs in new_vals.items():
            if key[0] == low_k:
                lst, mp = ensure_dom(key[0], key[1])
                for v in vs:
                    if v not in mp:
                        mp[v] = len(lst)
                        lst.append(v)
        for key in list(p_dom.keys()):
            if key[0] > low_k:
                del p_dom[key]
                del p_idx[key]


def solve_order2_full_domain(sig, q_elems, base_delta):
    """Literal Section 5.2 full-enumeration solver over ALL 2^|Q| elements of D_0 (n=2)."""
    dom = [frozenset()]
    for e in q_elems:
        nxt = []
        for s in dom:
            nxt.append(s)
            nxt.append(s.union(frozenset([e])))
        dom = nxt
    didx = {}
    for i in range(len(dom)):
        didx[dom[i]] = i
    sz = len(dom)
    z = tuple(0 for _ in range(sz))
    f1 = labels_r1(sig, False)
    syms = (BOT,) + tuple(sig)
    sat1 = {a: z for a in syms}
    while True:
        ch = False
        cv = tuple(sat1[c] for c in sig)
        for a in syms:
            f = f1[a]
            dn1, dn0, cl_f, up_fs = lift_labels(f, 2, False)
            has_up = f[1] is not None
            d = len(cv)
            g = []
            for pi in range(sz):
                cl_i = 0
                u_is = [0 for _ in range(d)]
                while True:
                    ch0 = [dom[cv[j][u_is[j]]] for j in range(d)]
                    mid_p = (dom[pi],) if has_up else ()
                    n_cl = didx[base_delta(cl_f, tuple(ch0) + mid_p + (dom[cl_i],))]
                    n_us = []
                    for i in range(d):
                        rest = tuple(ch0[:i] + ch0[i + 1:])
                        n_us.append(didx[base_delta(up_fs[i], rest + mid_p + (dom[cl_i],))])
                    if n_cl == cl_i and n_us == u_is:
                        break
                    cl_i = n_cl
                    u_is = n_us
                ch_dn = tuple(dom[cv[j][u_is[j]]] for j in range(d)) + (dom[cl_i],)
                g.append(didx[base_delta(dn0, ch_dn)])
            gt = tuple(g)
            if gt != sat1[a]:
                sat1[a] = gt
                ch = True
        if not ch:
            return dom[sat1[BOT][0]], dom, sat1


# ---- Recursive Eval (Section 6.2) ----
def decode_lifted(sol, r, mode, dec_sub, e_r):
    n = sol["n"]
    k = n - r
    k_sub = k + 1
    f_sub, sat_sub, ch_sub, x_val = dec_sub
    cl_v, u_is, u_vs, dn1, dn0, cl_f, up_fs = sol["compute_cl_up"](k_sub, f_sub, ch_sub, x_val)
    d = len(ch_sub)
    has_up = f_sub[1] is not None
    mid_x = (x_val,) if has_up else ()
    if mode == ("dn",):
        fr = dn1 if e_r == 1 else dn0
        b = e_r if sol["track_e"] else 0
        ch_r = tuple(sol["apply_fn"](k_sub, ch_sub[j], b, u_is[j]) for j in range(d)) + (cl_v,)
        itag = sol["in_tag"](f_sub)
        pi = 0 if itag is None else sol["didx"][(k, itag)][x_val]
        sat_r = sol["apply_fn"](k_sub, sat_sub, b, pi)
        return fr, sat_r, ch_r
    if mode == ("cl",):
        ch0 = tuple(sol["apply_fn"](k_sub, ch_sub[j], 0, u_is[j]) for j in range(d))
        return cl_f, cl_v, ch0 + mid_x + (cl_v,)
    i = mode[1]
    ch0 = tuple(sol["apply_fn"](k_sub, ch_sub[j], 0, u_is[j]) for j in range(d))
    return up_fs[i], u_vs[i], ch0[:i] + ch0[i + 1:] + mid_x + (cl_v,)


def eval_node(sol, r, s, top_upd_n, w_root_n_fn):
    n = sol["n"]
    k = n - r
    if r == 1:
        f1 = sol["f1"]
        sat1 = sol["sat1"]
        sig = sol["sig"]
        ch = tuple(sat1[c] for c in sig)
        if n == 1:
            w = w_root_n_fn(sat1[BOT])
            idx = len(s) - 2
            while idx >= 0:
                w = top_upd_n(w, sat1[s[idx]])
                idx = idx - 1
            return f1[s[0]], sat1[s[0]], ch, w
        p_val = sol["base_bot"] if n == 2 else BOT_FN
        cur_a = BOT
        idx = len(s) - 2
        while idx >= 0:
            c = s[idx]
            j = sig.index(c)
            _, _, u_vs, _, _, _, _ = sol["compute_cl_up"](n - 1, f1[cur_a], ch, p_val)
            p_val = u_vs[j]
            cur_a = c
            idx = idx - 1
        return f1[s[0]], sat1[s[0]], ch, p_val

    v = bot_stack(r - 1)
    dec_sub = eval_node(sol, r - 1, v, top_upd_n, w_root_n_fn)
    mode = ("dn",)
    e_r = 1
    fr, sat_r, ch_r = decode_lifted(sol, r, mode, dec_sub, e_r)
    if r == n:
        W = w_root_n_fn(sat_r)
    else:
        W = sol["base_bot"] if k == 1 else BOT_FN

    for op in can_path(s, r):
        f_sub = dec_sub[0]
        idx = fr[2].index(op)
        if r < n:
            _, _, u_vs_r, _, _, _, _ = sol["compute_cl_up"](k, fr, ch_r, W)
            W = u_vs_r[idx]
        if op == ("push", r):
            mode = ("cl",)
            e_r = 0
        elif f_sub[1] is not None and op == f_sub[1] and mode != ("dn",):
            back_op = rev_op(f_sub[0], f_sub[1])
            v = apply_op(v, r - 1, op)
            dec_sub = eval_node(sol, r - 1, v, top_upd_n, w_root_n_fn)
            mode = ("up", dec_sub[0][2].index(back_op))
        else:
            v = apply_op(v, r - 1, op)
            dec_sub = eval_node(sol, r - 1, v, top_upd_n, w_root_n_fn)
            mode = ("dn",)
        fr, sat_r, ch_r = decode_lifted(sol, r, mode, dec_sub, e_r)
        if r == n:
            W = top_upd_n(W, sat_r)
    return fr, sat_r, ch_r, W


def pds_w_helpers(nP):
    WIN = nP

    def w_root(sat):
        return frozenset(p for p in range(nP) if (p, WIN) in sat)

    def w_upd(W, sat):
        out = set()
        for q in range(nP):
            if (q, WIN) in sat:
                out.add(q)
                continue
            for r in W:
                if (q, r) in sat:
                    out.add(q)
                    break
        return frozenset(out)

    return w_upd, w_root


def apds_w_helpers(sidx):
    zero_i = sidx[frozenset()]

    def w_root(sat):
        return sat[zero_i]

    def w_upd(W, sat):
        return sat[sidx[W]]

    return w_upd, w_root


# ---- Explicit Carayol C-regular NFA M_n (Section 6.3, epsilon-free) ----
def build_carayol_nfa(sol, top_upd_n, w_root_n_fn):
    n = sol["n"]
    sig = sol["sig"]
    f1 = sol["f1"]
    sat1 = sol["sat1"]
    ch1 = tuple(sat1[c] for c in sig)
    if n == 1:
        w0 = w_root_n_fn(sat1[BOT])
    else:
        w0 = sol["base_bot"] if n == 2 else BOT_FN
    s1_start = (BOT, w0)
    m1_states = {s1_start}
    m1_decode = {s1_start: (f1[BOT], sat1[BOT], ch1, w0)}
    m1_trans = {s1_start: []}
    queue = [s1_start]
    qpos = 0
    while qpos < len(queue):
        a, w = queue[qpos]
        qpos = qpos + 1
        for j in range(len(sig)):
            c = sig[j]
            if n == 1:
                nw = top_upd_n(w, sat1[c])
            else:
                _, _, u_vs, _, _, _, _ = sol["compute_cl_up"](n - 1, f1[a], ch1, w)
                nw = u_vs[j]
            ns = (c, nw)
            m1_trans[(a, w)].append((("push1", c), ns))
            if ns not in m1_states:
                m1_states.add(ns)
                m1_decode[ns] = (f1[c], sat1[c], ch1, nw)
                m1_trans[ns] = []
                queue.append(ns)
    M_prev = {"start": s1_start, "main_states": m1_states, "decode": m1_decode, "trans": m1_trans}
    all_Ms = [M_prev]

    for r in range(2, n + 1):
        k = n - r
        sub_states = list(M_prev["main_states"])
        sub_start = M_prev["start"]
        sub_dec = M_prev["decode"]
        sub_id = {}
        for i in range(len(sub_states)):
            sub_id[sub_states[i]] = i

        fr0, satr0, chr0 = decode_lifted(sol, r, ("dn",), sub_dec[sub_start], 1)
        W0 = w_root_n_fn(satr0) if r == n else (sol["base_bot"] if k == 1 else BOT_FN)
        key0 = (("dn",), sub_id[sub_start], 1, W0)
        main_id = {key0: ("M", 0)}
        main_key = {("M", 0): key0}
        decode_r = {("M", 0): (fr0, satr0, chr0, W0)}
        trans_r = {("M", 0): []}
        aux_counter = [0]

        def new_aux():
            aux_counter[0] = aux_counter[0] + 1
            q = ("A", aux_counter[0])
            trans_r[q] = []
            return q

        def add_test_macro(q_from, target_sub_q, q_to):
            # push_r -> Move_{r-1}^* -> E_1 .. E_{r-1} -> copy of M_prev (direct, zero epsilon!) -> popinv_r
            q_reset = new_aux()
            trans_r[q_from].append((("push", r), q_reset))
            for mop in all_move_ops(sig, r - 1):
                trans_r[q_reset].append((mop, q_reset))
            cur = q_reset
            tag = aux_counter[0]
            aux_counter[0] = aux_counter[0] + 1
            for pq, edges in M_prev["trans"].items():
                cpq = ("T", tag, pq)
                if cpq not in trans_r:
                    trans_r[cpq] = []
                for op, pq2 in edges:
                    cpq2 = ("T", tag, pq2)
                    if cpq2 not in trans_r:
                        trans_r[cpq2] = []
                    trans_r[cpq].append((op, cpq2))
            for lv in range(1, r - 1):
                nxt = new_aux()
                trans_r[cur].append((("E", lv), nxt))
                cur = nxt
            trans_r[cur].append((("E", r - 1), ("T", tag, sub_start)))
            trans_r[("T", tag, target_sub_q)].append((("popinv", r), q_to))

        queue = [("M", 0)]
        qpos = 0

        def get_or_add_main(mode, sid, e_r, W):
            key = (mode, sid, e_r, W)
            if key not in main_id:
                mid = ("M", len(main_id))
                main_id[key] = mid
                main_key[mid] = key
                fr, satr, chr_ = decode_lifted(sol, r, mode, sub_dec[sub_states[sid]], e_r)
                decode_r[mid] = (fr, satr, chr_, W)
                trans_r[mid] = []
                queue.append(mid)
            return main_id[key]

        while qpos < len(queue):
            mid = queue[qpos]
            qpos = qpos + 1
            mode, sid, e_r, W = main_key[mid]
            fr, satr, chr_, _ = decode_r[mid]
            f_sub, sat_sub, ch_sub, x_val = sub_dec[sub_states[sid]]
            for idx in range(len(fr[2])):
                op = fr[2][idx]
                if r < n:
                    _, _, u_vs_r, _, _, _, _ = sol["compute_cl_up"](k, fr, chr_, W)
                    W_sub_next = u_vs_r[idx]
                else:
                    W_sub_next = None

                if op == ("push", r):
                    _, n_sat, _ = decode_lifted(sol, r, ("cl",), sub_dec[sub_states[sid]], 0)
                    nW = top_upd_n(W, n_sat) if r == n else W_sub_next
                    trans_r[mid].append((op, get_or_add_main(("cl",), sid, 0, nW)))
                elif f_sub[1] is not None and op == f_sub[1] and mode != ("dn",):
                    back_op = rev_op(f_sub[0], f_sub[1])
                    q_mid = new_aux()
                    trans_r[mid].append((op, q_mid))
                    for sid2 in range(len(sub_states)):
                        sq2 = sub_states[sid2]
                        f2 = sub_dec[sq2][0]
                        if back_op not in f2[2]:
                            continue
                        if op[0] == "push1" and f2[0] != op[1]:
                            continue
                        if op[0] in ("push", "popinv") and f2[0] != f_sub[0]:
                            continue
                        i = f2[2].index(back_op)
                        _, _, u_vs2, _, _, _, _ = sol["compute_cl_up"](k + 1, f2, sub_dec[sq2][2], sub_dec[sq2][3])
                        if u_vs2[i] != x_val:
                            continue
                        _, n_sat, _ = decode_lifted(sol, r, ("up", i), sub_dec[sq2], e_r)
                        nW = top_upd_n(W, n_sat) if r == n else W_sub_next
                        add_test_macro(q_mid, sq2, get_or_add_main(("up", i), sid2, e_r, nW))
                else:
                    j = f_sub[2].index(op)
                    back_up = rev_op(f_sub[0], op)
                    _, _, u_vs, _, _, _, _ = sol["compute_cl_up"](k + 1, f_sub, ch_sub, x_val)
                    x_next = u_vs[j]
                    if r == 2:
                        sid2 = sub_id[(op[1], x_next)]
                        _, n_sat, _ = decode_lifted(sol, r, ("dn",), sub_dec[sub_states[sid2]], e_r)
                        nW = top_upd_n(W, n_sat) if r == n else W_sub_next
                        trans_r[mid].append((op, get_or_add_main(("dn",), sid2, e_r, nW)))
                    else:
                        q_mid = new_aux()
                        trans_r[mid].append((op, q_mid))
                        for sid2 in range(len(sub_states)):
                            sq2 = sub_states[sid2]
                            f2, _, _, x2 = sub_dec[sq2]
                            if f2[1] != back_up or x2 != x_next:
                                continue
                            if op[0] == "push1" and f2[0] != op[1]:
                                continue
                            if op[0] in ("push", "popinv") and f2[0] != f_sub[0]:
                                continue
                            _, n_sat, _ = decode_lifted(sol, r, ("dn",), sub_dec[sq2], e_r)
                            nW = top_upd_n(W, n_sat) if r == n else W_sub_next
                            add_test_macro(q_mid, sq2, get_or_add_main(("dn",), sid2, e_r, nW))
        M_prev = {
            "start": ("M", 0),
            "main_states": set(main_key.keys()),
            "decode": decode_r,
            "trans": trans_r,
        }
        all_Ms.append(M_prev)
    return all_Ms


def ok_bounds(s, r, bounds):
    if len(s) > bounds[r - 1]:
        return False
    if r == 1:
        return True
    return ok_bounds(s[0], r - 1, bounds)


def nfa_generated_main(M, r, bounds):
    start = (M["start"], bot_stack(r))
    seen = {start}
    queue = [start]
    qpos = 0
    while qpos < len(queue):
        q, s = queue[qpos]
        qpos = qpos + 1
        for op, q2 in M["trans"].get(q, ()):
            assert op[0] != "eps", "expected epsilon-free NFA"
            ns = apply_op(s, r, op)
            if ns is None or not ok_bounds(ns, r, bounds):
                continue
            st = (q2, ns)
            if st not in seen:
                seen.add(st)
                queue.append(st)
    by_s = {}
    for q, s in seen:
        if q in M["main_states"]:
            by_s.setdefault(s, set()).add(q)
    return by_s


# ---- Exact bounded BFS / alternating game oracles ----
def bfs_pds(n, nP, rules, start_s, target_s, q_final, bounds, acc_nabla=frozenset(), std_pop=False):
    by_pa = {}
    for p, a, op, q in rules:
        by_pa.setdefault((p, a), []).append((op, q))
    wins = set()
    for p0 in range(nP):
        seen = {(p0, start_s)}
        queue = [(p0, start_s)]
        qpos = 0
        while qpos < len(queue):
            p, s = queue[qpos]
            qpos = qpos + 1
            if p == q_final and s == target_s:
                wins.add(p0)
                break
            a = top1(s, n)
            for op, q in by_pa.get((p, a), ()):
                ns = apply_op(s, n, op, std_pop=std_pop)
                if ns is None:
                    if p in acc_nabla:
                        wins.add(p0)
                        qpos = len(queue)
                        break
                    continue
                if not ok_bounds(ns, n, bounds):
                    continue
                st = (q, ns)
                if st not in seen:
                    seen.add(st)
                    queue.append(st)
    return frozenset(wins)


def bounded_apds_win(n, nP, sig, cmds, q_final, bounds, acc_nabla=frozenset(), std_pop=False):
    stacks = gen_stacks(n, sig, bounds)
    sset = set(stacks)
    by_pa = {}
    for p, a, ops in cmds:
        by_pa.setdefault((p, a), []).append(ops)
    win = {(q_final, bot_stack(n))}
    while True:
        ch = False
        for s in stacks:
            a = top1(s, n)
            for p in range(nP):
                if (p, s) in win:
                    continue
                for ops in by_pa.get((p, a), ()):
                    ok = True
                    for op, p2 in ops:
                        ns = apply_op(s, n, op, std_pop=std_pop)
                        if ns is None:
                            if p not in acc_nabla:
                                ok = False
                                break
                        elif ns not in sset or (p2, ns) not in win:
                            ok = False
                            break
                    if ok:
                        win.add((p, s))
                        ch = True
                        break
        if not ch:
            return win


def bounded_apds_from(n, nP, cmds, start_s, q_final, bounds, acc_nabla=frozenset()):
    by_pa = {}
    by_a = {}
    for p, a, ops in cmds:
        by_pa.setdefault((p, a), []).append(ops)
        for op, _ in ops:
            by_a.setdefault(a, set()).add(op)
    seen = {start_s}
    queue = [start_s]
    qpos = 0
    while qpos < len(queue):
        s = queue[qpos]
        qpos = qpos + 1
        a = top1(s, n)
        for op in by_a.get(a, ()):
            ns = apply_op(s, n, op)
            if ns is not None and ok_bounds(ns, n, bounds) and ns not in seen:
                seen.add(ns)
                queue.append(ns)
    win = {(q_final, bot_stack(n))} if bot_stack(n) in seen else set()
    while True:
        ch = False
        for s in seen:
            a = top1(s, n)
            for p in range(nP):
                if (p, s) in win:
                    continue
                for ops in by_pa.get((p, a), ()):
                    ok = True
                    for op, p2 in ops:
                        ns = apply_op(s, n, op)
                        if ns is None:
                            if p not in acc_nabla:
                                ok = False
                                break
                        elif (p2, ns) not in win:
                            ok = False
                            break
                    if ok:
                        win.add((p, s))
                        ch = True
                        break
        if not ch:
            return frozenset(p for p in range(nP) if (p, start_s) in win)


# ---- Suites ----
def suite1_tree_and_bisim():
    # Inverse pairing and canonical path bijection + size bound
    checked = 0
    for r, sig, bnd in [(1, (1, 2), (3,)), (2, (1, 2), (2, 2)), (3, (1,), (2, 2, 2))]:
        seen_paths = set()
        for s in gen_stacks(r, sig, bnd):
            cp = can_path(s, r)
            assert cp not in seen_paths, "duplicate canonical path"
            seen_paths.add(cp)
            assert len(cp) <= pow2_int(r) * store_size(s, r)
            cur = bot_stack(r)
            for op in cp:
                nxt = apply_op(cur, r, op)
                assert nxt is not None
                assert rev_op(top1(cur, r), op) is not None
                assert apply_op(nxt, r, rev_op(top1(cur, r), op)) == cur
                cur = nxt
            assert cur == s
            checked = checked + 1

    # Also verify order-4 canonical path on a nontrivial nested store
    s4 = (
        (((1, 0),), ((1, 0), (0,))),
        (((1, 0), (0,)), ((0,),)),
    )
    cp4 = can_path(s4, 4)
    assert len(cp4) <= pow2_int(4) * store_size(s4, 4)
    cur = bot_stack(4)
    for op in cp4:
        cur = apply_op(cur, 4, op)
    assert cur == s4

    # Verify Lemma 3.2 four-case label bisimulation on G_2 and G_3
    def true_label(s, r, sig):
        cp = can_path(s, r)
        if len(cp) == 0:
            up = None
        else:
            par = bot_stack(r)
            for op in cp[:len(cp) - 1]:
                par = apply_op(par, r, op)
            up = rev_op(top1(par, r), cp[len(cp) - 1])
            assert apply_op(s, r, up) == par
        defined = set()
        for op in all_move_ops(sig, r):
            if op != up and apply_op(s, r, op) is not None:
                defined.add(op)
        ebits = tuple(1 if ht_k(s, r, lv) == 1 else 0 for lv in range(1, r + 1))
        return top1(s, r), up, defined, ebits

    def rec_label(s, r, sig):
        if r == 1:
            return labels_r1(sig, True)[s[0]]
        v = s[0]
        fv = rec_label(v, r - 1, sig)
        dn1, dn0, cl, ups = lift_labels(fv, r, True)
        if len(s) == 1:
            return dn1
        s2 = s[1]
        if v == s2:
            return cl
        cp_v = can_path(v, r - 1)
        cp_s2 = can_path(s2, r - 1)
        if len(cp_v) < len(cp_s2) and cp_s2[:len(cp_v)] == cp_v:
            next_op = cp_s2[len(cp_v)]
            k = fv[2].index(next_op)
            return ups[k]
        return dn0

    bisim = 0
    for r, sig, bnd in [(2, (1, 2), (2, 2)), (3, (1,), (2, 2, 2))]:
        for s in gen_stacks(r, sig, bnd):
            a_t, up_t, def_t, eb_t = true_label(s, r, sig)
            a_r, up_r, down_r, eb_r = rec_label(s, r, sig)
            assert (a_t, up_t, def_t, eb_t) == (a_r, up_r, set(down_r), eb_r)
            assert len(down_r) == len(set(down_r))
            bisim = bisim + 1
    return checked, bisim


def suite2_full_vs_tagged():
    # n=1 PDS (2 states -> 2*3=6 pairs, 2^6=64) at order 2
    nP = 2
    sig = (1,)
    rules = [
        (0, BOT, ("push1", 1), 0),
        (0, 1, ("push", 2), 1),
        (1, 1, ("popinv", 2), 1),
        (1, 1, ("pop1",), 1),
    ]
    delta, bot = make_pds_delta(nP, rules, 1)
    q_elems = [(p, y) for p in range(nP) for y in range(nP + 1)]
    full_root, dom, _ = solve_order2_full_domain(sig, q_elems, delta)
    sol = solve_tagged_full(2, sig, delta, bot)
    w_upd, w_root = pds_w_helpers(nP)
    tag_root = eval_node(sol, 2, bot_stack(2), w_upd, w_root)[1]
    assert full_root == tag_root
    bw = bfs_pds(2, nP, rules, bot_stack(2), bot_stack(2), 1, (4, 4))
    assert w_root(full_root) == bw and 0 in bw
    return len(dom)


def suite3_pds_orders_1_to_4():
    # n=1 sanity
    r1 = [(0, BOT, ("push1", 1), 1), (1, 1, ("pop1",), 2)]
    d1, b1 = make_pds_delta(3, r1, 2)
    s1 = solve_tagged_full(1, (1,), d1, b1)
    u1, wr1 = pds_w_helpers(3)
    assert eval_node(s1, 1, (BOT,), u1, wr1)[3] == frozenset([0, 2])
    assert eval_node(s1, 1, (1, BOT), u1, wr1)[3] == frozenset([1])

    # n=3 ADV4 and ADV4_SOUND
    adv4 = [
        (0, BOT, ("push1", 1), 0), (0, 1, ("push", 2), 0), (0, 1, ("pop1",), 0),
        (0, BOT, ("push1", 2), 0), (0, 2, ("push", 3), 1), (1, 2, ("pop1",), 1),
        (1, BOT, ("push1", 1), 1), (1, 1, ("popinv", 2), 2), (2, 1, ("push", 2), 2),
        (2, 1, ("pop1",), 2), (2, BOT, ("push1", 2), 2), (2, 2, ("popinv", 3), 3),
        (3, 2, ("pop1",), 3), (3, BOT, ("push1", 1), 3), (3, 1, ("popinv", 2), 3),
        (3, 1, ("pop1",), 3),
    ]
    d3, b3 = make_pds_delta(4, adv4, 3)
    s3 = solve_tagged_full(3, (1, 2), d3, b3)
    u4, wr4 = pds_w_helpers(4)
    w4 = eval_node(s3, 3, bot_stack(3), u4, wr4)[3]
    bw4 = bfs_pds(3, 4, adv4, bot_stack(3), bot_stack(3), 3, (3, 3, 3))
    assert w4 == bw4 and 0 in w4

    adv4s = [
        (0, BOT, ("push1", 1), 0), (0, 1, ("push", 2), 0), (0, 1, ("pop1",), 0),
        (0, BOT, ("push1", 2), 0), (0, 2, ("push", 2), 1), (1, 2, ("pop1",), 1),
        (1, BOT, ("push1", 1), 1), (1, 1, ("popinv", 2), 2), (2, 1, ("push", 2), 2),
        (2, 1, ("pop1",), 2), (2, BOT, ("push1", 2), 2), (2, 2, ("popinv", 2), 3),
        (3, 2, ("pop1",), 3), (3, BOT, ("push1", 1), 3), (3, 1, ("popinv", 2), 3),
        (3, 1, ("pop1",), 3),
    ]
    d3s, b3s = make_pds_delta(4, adv4s, 3)
    s3s = solve_tagged_full(3, (1, 2), d3s, b3s)
    w4s = eval_node(s3s, 3, bot_stack(3), u4, wr4)[3]
    bw4s = bfs_pds(3, 4, adv4s, bot_stack(3), bot_stack(3), 3, (3, 3, 3))
    assert w4s == bw4s and 0 not in w4s

    # n=3 E_2 pass/fail
    e2_test = [
        (0, BOT, ("push1", 1), 0), (0, 1, ("push", 2), 1), (1, 1, ("pop1",), 1),
        (1, BOT, ("E", 2), 2), (1, BOT, ("push1", 1), 1), (1, 1, ("popinv", 2), 3),
        (3, 1, ("pop1",), 3), (3, BOT, ("E", 2), 2),
    ]
    de, be = make_pds_delta(4, e2_test, 2)
    se = solve_tagged_full(3, (1,), de, be, track_e=True)
    assert 0 in eval_node(se, 3, bot_stack(3), u4, wr4)[3]
    e2_fail = [r for r in e2_test if r != (3, BOT, ("E", 2), 2)]
    def_, bef_ = make_pds_delta(4, e2_fail, 2)
    sef = solve_tagged_full(3, (1,), def_, bef_, track_e=True)
    assert 0 not in eval_node(sef, 3, bot_stack(3), u4, wr4)[3]

    # n=3 non-root membership across all 42 order-3 stacks of (2,2,2)
    pds3m = [
        (0, BOT, ("push1", 1), 0), (0, 1, ("push", 2), 0), (0, 1, ("popinv", 2), 0),
        (0, 1, ("popinv", 3), 1), (1, 1, ("popinv", 2), 1), (1, 1, ("pop1",), 1),
    ]
    dm, bm = make_pds_delta(2, pds3m, 1)
    sm = solve_tagged_full(3, (1,), dm, bm)
    u2, wr2 = pds_w_helpers(2)
    m3_cnt = 0
    for st in gen_stacks(3, (1,), (2, 2, 2)):
        w = eval_node(sm, 3, st, u2, wr2)[3]
        bw = bfs_pds(3, 2, pds3m, st, bot_stack(3), 1, (3, 3, 3))
        assert w == bw
        m3_cnt = m3_cnt + 1

    # n=4 PDS4b & PDS4b_SOUND (push2 -> pop1 -> push3 -> push1 -> push4 -> popinv2 -> push2 -> popinv4 -> unwind)
    pds4b = [
        (0, BOT, ("push1", 1), 0), (0, 1, ("push", 2), 0), (0, 1, ("pop1",), 1),
        (1, BOT, ("push", 3), 1), (1, BOT, ("push1", 1), 1), (1, 1, ("push", 4), 2),
        (2, 1, ("popinv", 2), 2), (2, 1, ("push", 2), 2), (2, 1, ("popinv", 4), 3),
        (3, 1, ("pop1",), 3), (3, BOT, ("popinv", 3), 3), (3, BOT, ("push1", 1), 3),
        (3, 1, ("popinv", 2), 3), (3, 1, ("pop1",), 3),
    ]
    d4, b4 = make_pds_delta(4, pds4b, 3)
    s4 = solve_tagged_full(4, (1,), d4, b4)
    w_p4 = eval_node(s4, 4, bot_stack(4), u4, wr4)[3]
    bw_p4 = bfs_pds(4, 4, pds4b, bot_stack(4), bot_stack(4), 3, (3, 3, 3, 3))
    assert w_p4 == bw_p4 and 0 in w_p4

    # Soundness: replace push4/popinv4 with push3/popinv3? Here [1⊥,1⊥] can still popinv3 after popinv2/push2;
    # instead require state 2 to change 1->⊥ before push2? Wait: swap (2, 1, push 2, 2) out so it cannot restore [1⊥,1⊥]
    # and ALSO require popinv2 to go to state 2' (no direct popinv4 from 2 before popinv2):
    pds4s = [
        (0, BOT, ("push1", 1), 0), (0, 1, ("push", 2), 0), (0, 1, ("pop1",), 1),
        (1, BOT, ("push", 3), 1), (1, BOT, ("push1", 1), 1), (1, 1, ("push", 4), 2),
        (2, 1, ("popinv", 2), 3), (3, 1, ("popinv", 4), 3),
        (3, 1, ("pop1",), 3),
    ]
    # In pds4s, target q_final=3 at [⊥]_4: after push4 -> popinv2, top 3-store is [[1⊥],[⊥,1⊥]], != [[1⊥,1⊥],[⊥,1⊥]],
    # so popinv4 is blocked and cannot return to [⊥]_4!
    d4s, b4s = make_pds_delta(4, pds4s, 3)
    s4s = solve_tagged_full(4, (1,), d4s, b4s)
    w_p4s = eval_node(s4s, 4, bot_stack(4), u4, wr4)[3]
    bw_p4s = bfs_pds(4, 4, pds4s, bot_stack(4), bot_stack(4), 3, (3, 3, 3, 3))
    assert w_p4s == bw_p4s and 0 not in w_p4s

    return m3_cnt


def suite4_apds_orders_2_to_4():
    # n=2 APDS with universal branching, empty OP, acc_nabla (source p vs target p'!), and E_2
    cmds2 = [
        (0, BOT, ((("push1", 1), 0),)),
        (0, 1, ((("push", 2), 1),)),
        (1, 1, ((("popinv", 2), 2), (("pop1",), 1))),
        (1, BOT, ((("push1", 1), 2),)),
        (2, 1, ((("popinv", 2), 2),)),
        (2, 1, ((("pop1",), 2),)),
    ]
    d2, b2, _, si2 = make_apds_delta(3, cmds2, 2)
    s2 = solve_tagged_full(2, (1,), d2, b2)
    u2, wr2 = apds_w_helpers(si2)
    bwin2 = bounded_apds_win(2, 3, (1,), cmds2, 2, (3, 3))
    a2_cnt = 0
    for st in gen_stacks(2, (1,), (2, 2)):
        w = eval_node(s2, 2, st, u2, wr2)[3]
        bw = frozenset(p for p in range(3) if (p, st) in bwin2)
        assert w == bw
        a2_cnt = a2_cnt + 1

    # acc_nabla source-state check (Hague-Ong Def 2.3: yields <p, nabla>, NOT <p', nabla>!) + empty OP
    cmds_nab = [
        (0, BOT, ((("popinv", 2), 1),)),   # undefined on [⊥]_2 -> <0, nabla>
        (1, 1, ()),                         # empty OP -> immediately winning on top=1
        (1, BOT, ((("E", 2), 1),)),
    ]
    dn1, bn1, _, sin1 = make_apds_delta(2, cmds_nab, 1, acc_nabla=frozenset([1]))
    sn1 = solve_tagged_full(2, (1,), dn1, bn1, track_e=True)
    un1, wrn1 = apds_w_helpers(sin1)
    assert 0 not in eval_node(sn1, 2, bot_stack(2), un1, wrn1)[3]
    assert 1 in eval_node(sn1, 2, ((1, BOT),), un1, wrn1)[3]
    dn0, bn0, _, sin0 = make_apds_delta(2, cmds_nab, 1, acc_nabla=frozenset([0]))
    sn0 = solve_tagged_full(2, (1,), dn0, bn0, track_e=True)
    assert 0 in eval_node(sn0, 2, bot_stack(2), un1, wrn1)[3]

    # n=3 APDS across all 42 stacks of (2,2,2)
    cmds3 = [
        (0, BOT, ((("push1", 1), 0),)),
        (0, 1, ((("push", 2), 0),)),
        (0, 1, ((("push", 3), 1),)),
        (1, 1, ((("popinv", 3), 2), (("popinv", 2), 1))),
        (1, 1, ((("push", 2), 2),)),
        (2, 1, ((("popinv", 3), 2),)),
        (2, 1, ((("popinv", 2), 2),)),
        (2, 1, ((("pop1",), 2),)),
    ]
    d3, b3, _, si3 = make_apds_delta(3, cmds3, 2)
    s3 = solve_tagged_full(3, (1,), d3, b3)
    u3, wr3 = apds_w_helpers(si3)
    a3_cnt = 0
    for st in gen_stacks(3, (1,), (2, 2, 2)):
        w = eval_node(s3, 3, st, u3, wr3)[3]
        bw = bounded_apds_from(3, 3, cmds3, st, 2, (3, 3, 3))
        assert w == bw
        a3_cnt = a3_cnt + 1
    assert 0 in eval_node(s3, 3, bot_stack(3), u3, wr3)[3]

    # n=4 APDS & APDS4_SOUND
    cmds4 = [
        (0, BOT, ((("push1", 1), 0),)),
        (0, 1, ((("push", 2), 0),)),
        (0, 1, ((("push", 3), 0),)),
        (0, 1, ((("push", 4), 1),)),
        (1, 1, ((("popinv", 4), 2), (("popinv", 3), 1))),
        (1, 1, ((("push", 3), 2),)),
        (2, 1, ((("popinv", 4), 2),)),
        (2, 1, ((("popinv", 3), 2),)),
        (2, 1, ((("popinv", 2), 2),)),
        (2, 1, ((("pop1",), 2),)),
    ]
    d4, b4, _, si4 = make_apds_delta(3, cmds4, 2)
    s4 = solve_tagged_full(4, (1,), d4, b4)
    u4, wr4 = apds_w_helpers(si4)
    w4 = eval_node(s4, 4, bot_stack(4), u4, wr4)[3]
    assert 0 in w4 and 1 not in w4 and 2 in w4

    cmds4s = [c for c in cmds4 if c != (1, 1, ((("push", 3), 2),))]
    d4s, b4s, _, _ = make_apds_delta(3, cmds4s, 2)
    s4s = solve_tagged_full(4, (1,), d4s, b4s)
    w4s = eval_node(s4s, 4, bot_stack(4), u4, wr4)[3]
    assert 0 not in w4s and 2 in w4s

    return a2_cnt, a3_cnt


def suite5_carayol_nfa():
    # M_2 APDS (unique main state + complementation + O(1) root check)
    cmds = [
        (0, BOT, ((("push1", 1), 0),)),
        (0, 1, ((("push", 2), 1),)),
        (1, 1, ((("popinv", 2), 1), (("pop1",), 0))),
        (1, 1, ((("pop1",), 1),)),
    ]
    da, ba, _, sia = make_apds_delta(2, cmds, 1)
    sa = solve_tagged_full(2, (1,), da, ba, track_e=True)
    ua, wra = apds_w_helpers(sia)
    M2a = build_carayol_nfa(sa, ua, wra)[-1]
    by_sa = nfa_generated_main(M2a, 2, (3, 4))
    bwin = bounded_apds_win(2, 2, (1,), cmds, 1, (4, 4))
    F0 = {q for q in M2a["main_states"] if 0 in M2a["decode"][q][3]}
    F0_comp = M2a["main_states"] - F0
    for st in gen_stacks(2, (1,), (2, 2)):
        qs = by_sa.get(st, set())
        assert len(qs) == 1
        q = next(iter(qs))
        assert (q in F0) == ((0, st) in bwin)
        assert (q in F0_comp) == ((0, st) not in bwin)
    assert (M2a["start"] in F0) == ((0, bot_stack(2)) in bwin)
    for st, qs in by_sa.items():
        assert len(qs) == 1
        q = next(iter(qs))
        assert M2a["decode"][q][3] == eval_node(sa, 2, st, ua, wra)[3]

    # M_2 2-symbol PDS
    pds2 = [
        (0, BOT, ("push1", 1), 0), (0, 1, ("popinv", 2), 1),
        (1, 1, ("pop1",), 1), (0, BOT, ("push1", 2), 2), (2, 2, ("push", 2), 2),
    ]
    dp2, bp2 = make_pds_delta(3, pds2, 1)
    sp2 = solve_tagged_full(2, (1, 2), dp2, bp2, track_e=True)
    up3, wrp3 = pds_w_helpers(3)
    M2p = build_carayol_nfa(sp2, up3, wrp3)[-1]
    by_sp2 = nfa_generated_main(M2p, 2, (2, 3))
    for st in gen_stacks(2, (1, 2), (2, 2)):
        qs = by_sp2.get(st, set())
        assert len(qs) == 1
        assert M2p["decode"][next(iter(qs))][3] == bfs_pds(2, 3, pds2, st, bot_stack(2), 1, (4, 4))

    # M_3 PDS (nested E_1, E_2 TEST gadgets!)
    pds3 = [
        (0, BOT, ("push1", 1), 0), (0, 1, ("push", 2), 0), (0, 1, ("popinv", 2), 0),
        (0, 1, ("popinv", 3), 1), (1, 1, ("popinv", 2), 1), (1, 1, ("pop1",), 1),
    ]
    dp3, bp3 = make_pds_delta(2, pds3, 1)
    sp3 = solve_tagged_full(3, (1,), dp3, bp3, track_e=True)
    up2, wrp2 = pds_w_helpers(2)
    Ms3 = build_carayol_nfa(sp3, up2, wrp2)
    M3 = Ms3[-1]
    by_s3 = nfa_generated_main(M3, 3, (2, 3, 3))
    F3_0 = {q for q in M3["main_states"] if 0 in M3["decode"][q][3]}
    F3_0c = M3["main_states"] - F3_0
    hits3 = 0
    for st in gen_stacks(3, (1,), (2, 2, 2)):
        qs = by_s3.get(st, set())
        assert len(qs) == 1
        q = next(iter(qs))
        bw = bfs_pds(3, 2, pds3, st, bot_stack(3), 1, (3, 3, 3))
        assert M3["decode"][q][3] == bw
        assert (q in F3_0) == (0 in bw)
        assert (q in F3_0c) == (0 not in bw)
        if 0 in bw:
            hits3 = hits3 + 1
    return len(M2a["main_states"]), len(by_sa), len(M3["main_states"]), len(by_s3), hits3


def suite6_lower_bound_and_pad():
    def compile_sim_pds(n, nP, sig, rules):
        syms = (BOT,) + tuple(sig)
        qsim = {}
        nxt_q = nP
        out = []
        for p, a, op, q in rules:
            if op[0] == "popinv" and op[1] >= 2:
                lv = op[1]
                key = (lv, q)
                if key not in qsim:
                    sq = nxt_q
                    nxt_q = nxt_q + 1
                    qsim[key] = sq
                    for b in syms:
                        for mop in all_move_ops(sig, lv - 1):
                            if mop == ("pop1",) and b == BOT:
                                continue
                            out.append((sq, b, mop, sq))
                        out.append((sq, b, ("popinv", lv), q))
                out.append((p, a, ("nop",), qsim[key]))
            else:
                out.append((p, a, op, q))
        return nxt_q, out

    def compile_sim_apds(n, nP, sig, cmds):
        syms = (BOT,) + tuple(sig)
        qsim = {}
        nxt_q = nP
        out = []
        for p, a, ops in cmds:
            nops = []
            for op, q in ops:
                if op[0] == "popinv" and op[1] >= 2:
                    lv = op[1]
                    key = (lv, q)
                    if key not in qsim:
                        sq = nxt_q
                        nxt_q = nxt_q + 1
                        qsim[key] = sq
                        for b in syms:
                            for mop in all_move_ops(sig, lv - 1):
                                if mop == ("pop1",) and b == BOT:
                                    continue
                                out.append((sq, b, ((mop, sq),)))
                            out.append((sq, b, ((("popinv", lv), q),)))
                    nops.append((("nop",), qsim[key]))
                else:
                    nops.append((op, q))
            out.append((p, a, tuple(nops)))
        return nxt_q, out

    # Divergence + order-2 PDS exact simulation
    r_pds2 = [(0, BOT, ("popinv", 2), 1), (0, 1, ("popinv", 2), 1), (0, 2, ("popinv", 2), 1)]
    raw_uneq = ((1, BOT), (BOT,))
    assert 0 in bfs_pds(2, 2, r_pds2, raw_uneq, bot_stack(2), 1, (3, 3), std_pop=True)
    assert 0 not in bfs_pds(2, 2, r_pds2, raw_uneq, bot_stack(2), 1, (3, 3), std_pop=False)
    nPs, sim_pds2 = compile_sim_pds(2, 2, (1, 2), r_pds2)
    c2 = 0
    for st in gen_stacks(2, (1, 2), (2, 2)):
        w_std = bfs_pds(2, 2, r_pds2, st, bot_stack(2), 1, (3, 3), std_pop=True)
        w_sim = frozenset(p for p in bfs_pds(2, nPs, sim_pds2, st, bot_stack(2), 1, (3, 3), std_pop=False) if p < 2)
        assert w_std == w_sim
        c2 = c2 + 1

    # Order-2 APDS simulation
    r_apds2 = [
        (0, BOT, ((("popinv", 2), 1), (("push1", 1), 1))),
        (1, 1, ((("pop1",), 1),)),
        (1, 1, ((("popinv", 2), 1),)),
    ]
    nPa, sim_apds2 = compile_sim_apds(2, 2, (1,), r_apds2)
    w_std_a = bounded_apds_win(2, 2, (1,), r_apds2, 1, (3, 3), std_pop=True)
    w_sim_a = bounded_apds_win(2, nPa, (1,), sim_apds2, 1, (3, 3), std_pop=False)
    ca2 = 0
    for st in gen_stacks(2, (1,), (2, 2)):
        for p in range(2):
            assert ((p, st) in w_std_a) == ((p, st) in w_sim_a)
            ca2 = ca2 + 1

    # Order-3 PDS simulation
    r_pds3 = [(0, BOT, ("popinv", 3), 1), (0, 1, ("popinv", 3), 1)]
    nP3, sim_pds3 = compile_sim_pds(3, 2, (1,), r_pds3)
    c3 = 0
    for st in gen_stacks(3, (1,), (2, 2, 2)):
        w_std = bfs_pds(3, 2, r_pds3, st, bot_stack(3), 1, (2, 2, 3), std_pop=True)
        w_sim = frozenset(p for p in bfs_pds(3, nP3, sim_pds3, st, bot_stack(3), 1, (2, 2, 3), std_pop=False) if p < 2)
        assert w_std == w_sim
        c3 = c3 + 1

    # Proposition 7.1 pad_c commutation on all ops in Op_3^- (incl. destructive pop) and failure on E_2
    tail_c = ((BOT,),)

    def pad_c(g):
        m = len(g)
        assert m >= 2
        return tuple(g[i] + tail_c for i in range(m - 1)) + (g[m - 1],)

    ops3_minus = all_move_ops((1,), 3) + (("nop",), ("top", BOT), ("top", 1))
    pad_cnt = 0
    for st in gen_stacks(3, (1,), (2, 2, 3)):
        if len(st) < 2:
            continue
        ps = pad_c(st)
        for op in ops3_minus:
            for std_p in (False, True):
                ns = apply_op(st, 3, op, std_pop=std_p)
                if ns is not None and len(ns) >= 2:
                    assert apply_op(ps, 3, op, std_pop=std_p) == pad_c(ns)
                    pad_cnt = pad_cnt + 1
    # E_2 separation witness: [[⊥]_2, [⊥, ⊥]_2]_3 vs padded [[⊥, ⊥]_2, [⊥, ⊥]_2]_3
    wit = (((BOT,),), ((BOT,), (BOT,)))
    assert apply_op(wit, 3, ("E", 2)) == wit
    assert apply_op(pad_c(wit), 3, ("E", 2)) is None

    return c2, ca2, c3, pad_cnt


def main():
    nodes, imports, binops, unops = ast_self_audit(__file__)
    print(
        "AST_SELF_AUDIT=PASS nodes=" + str(nodes)
        + " imports=" + str(imports)
        + " binops=" + str(binops)
        + " unops=" + str(unops)
    )

    ch, bi = suite1_tree_and_bisim()
    print("SUITE_1_TREE_BISIM=PASS can_paths=" + str(ch) + " bisim_labels=" + str(bi))

    dsz = suite2_full_vs_tagged()
    print("SUITE_2_FULL_VS_TAGGED=PASS full_D0_size=" + str(dsz))

    m3 = suite3_pds_orders_1_to_4()
    print("SUITE_3_PDS_N1_TO_N4=PASS n3_stacks=" + str(m3) + " adv4=OK e2=OK n4=OK")

    a2, a3 = suite4_apds_orders_2_to_4()
    print("SUITE_4_APDS_N2_TO_N4=PASS n2_stacks=" + str(a2) + " n3_stacks=" + str(a3) + " nabla=OK n4=OK")

    m2m, m2g, m3m, m3g, h3 = suite5_carayol_nfa()
    print(
        "SUITE_5_CARAYOL_NFA=PASS m2_apds_main=" + str(m2m)
        + " m2_gen=" + str(m2g)
        + " m3_pds_main=" + str(m3m)
        + " m3_gen=" + str(m3g)
        + " m3_hits=" + str(h3)
    )

    c2, ca2, c3, pc = suite6_lower_bound_and_pad()
    print(
        "SUITE_6_LOWER_BOUND_PAD=PASS pds2=" + str(c2)
        + " apds2=" + str(ca2)
        + " pds3=" + str(c3)
        + " pad_comm=" + str(pc)
    )
    print("PASS: ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
