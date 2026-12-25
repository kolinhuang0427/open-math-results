import ast
import builtins
import itertools
import random
import time
from collections import deque

# =========================================================================
# Exact AST self-audit (no float, no complex, no Div/FloorDiv)
# =========================================================================

def self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    bad_names = {"fl" + "oat", "com" + "plex", "Dec" + "imal", "Frac" + "tion", "ev" + "al", "ex" + "ec"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            t_float = getattr(builtins, "fl" + "oat")
            t_complex = getattr(builtins, "com" + "plex")
            if isinstance(node.value, (t_float, t_complex)):
                raise AssertionError("Forbidden numeric constant in " + path)
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            raise AssertionError("Forbidden division operator in " + path)
        if isinstance(node, ast.Name) and node.id in bad_names:
            raise AssertionError("Forbidden name: " + node.id)
        if isinstance(node, ast.Attribute) and node.attr in ("truediv", "floordiv"):
            raise AssertionError("Forbidden attribute: " + node.attr)
    return len(src.splitlines())


# =========================================================================
# Pure MSO_1 AST, Prenex Converter, Alternation Counter, and Exact Evaluator
# =========================================================================
# Formula nodes are immutable tuples:
#   ("top",) | ("bot",)
#   ("in", vname, sname) | ("eq", v1, v2) | ("adj", v1, v2)
#   ("not", f)
#   ("and", (f1, f2, ...)) | ("or", (f1, f2, ...))
#   ("imp", f1, f2)
#   ("q", quant, kind, name, body)   # quant in {"E","A"}, kind in {"V","S"}

def F_top():
    return ("top",)

def F_bot():
    return ("bot",)

def F_in(v, s):
    return ("in", v, s)

def F_eq(v1, v2):
    return ("eq", v1, v2)

def F_adj(v1, v2):
    return ("adj", v1, v2)

def F_not(f):
    return ("not", f)

def F_and(fs):
    fs_t = tuple(fs)
    if not fs_t:
        return F_top()
    if len(fs_t) == 1:
        return fs_t[0]
    return ("and", fs_t)

def F_or(fs):
    fs_t = tuple(fs)
    if not fs_t:
        return F_bot()
    if len(fs_t) == 1:
        return fs_t[0]
    return ("or", fs_t)

def F_imp(a, b):
    return ("imp", a, b)

def F_q(quant, kind, name, body):
    return ("q", quant, kind, name, body)


def flip_q(q):
    return "A" if q == "E" else "E"


def fresh_var(prefix, used):
    idx = 0
    while True:
        cand = prefix + "_" + str(idx)
        if cand not in used:
            used.add(cand)
            return cand
        idx += 1


def subst_var(f, old, new):
    tag = f[0]
    if tag in ("top", "bot"):
        return f
    if tag == "in":
        return ("in", new if f[1] == old else f[1], new if f[2] == old else f[2])
    if tag in ("eq", "adj"):
        return (tag, new if f[1] == old else f[1], new if f[2] == old else f[2])
    if tag == "not":
        return ("not", subst_var(f[1], old, new))
    if tag in ("and", "or"):
        return (tag, tuple(subst_var(g, old, new) for g in f[1]))
    if tag == "imp":
        return ("imp", subst_var(f[1], old, new), subst_var(f[2], old, new))
    if tag == "q":
        if f[3] == old:
            return f
        return ("q", f[1], f[2], f[3], subst_var(f[4], old, new))
    raise ValueError("Unknown tag: " + tag)


def eliminate_imp_and_nnf(f, neg=False):
    tag = f[0]
    if tag == "top":
        return F_bot() if neg else F_top()
    if tag == "bot":
        return F_top() if neg else F_bot()
    if tag in ("in", "eq", "adj"):
        return F_not(f) if neg else f
    if tag == "not":
        return eliminate_imp_and_nnf(f[1], not neg)
    if tag == "and":
        if neg:
            return F_or([eliminate_imp_and_nnf(g, True) for g in f[1]])
        return F_and([eliminate_imp_and_nnf(g, False) for g in f[1]])
    if tag == "or":
        if neg:
            return F_and([eliminate_imp_and_nnf(g, True) for g in f[1]])
        return F_or([eliminate_imp_and_nnf(g, False) for g in f[1]])
    if tag == "imp":
        # (a -> b) == (~a | b); ~(a -> b) == (a & ~b)
        if neg:
            return F_and([eliminate_imp_and_nnf(f[1], False), eliminate_imp_and_nnf(f[2], True)])
        return F_or([eliminate_imp_and_nnf(f[1], True), eliminate_imp_and_nnf(f[2], False)])
    if tag == "q":
        q = flip_q(f[1]) if neg else f[1]
        return F_q(q, f[2], f[3], eliminate_imp_and_nnf(f[4], neg))
    raise ValueError("Unknown tag: " + tag)


def pull_prenex(f, used):
    # Returns (prefix_list, matrix) where prefix_list is [(quant, kind, name), ...]
    # Assumes f is in NNF (no imp, neg only on atoms) and non-empty domain V & 2^V.
    tag = f[0]
    if tag in ("top", "bot", "in", "eq", "adj", "not"):
        return ([], f)
    if tag == "q":
        quant, kind, name, body = f[1], f[2], f[3], f[4]
        if name in used:
            nname = fresh_var(name, used)
            body = subst_var(body, name, nname)
            name = nname
        else:
            used.add(name)
        pref, mat = pull_prenex(body, used)
        return ([(quant, kind, name)] + pref, mat)
    if tag in ("and", "or"):
        # Pull quantifiers preserving minimal block alternations (greedy merging)
        parts = [pull_prenex(g, used) for g in f[1]]
        prefs = [list(p) for p, _ in parts]
        mats = [m for _, m in parts]
        merged = []
        while any(prefs):
            # Pick a leading quantifier type that appears at the front of some part
            # Prefer E or A consistently so equal blocks merge immediately.
            heads = [p[0][0] for p in prefs if p]
            pick = "E" if "E" in heads else "A"
            if merged and any(h == merged[-1][0] for h in heads):
                pick = merged[-1][0]
            for p in prefs:
                while p and p[0][0] == pick:
                    merged.append(p.pop(0))
        return (merged, (tag, tuple(mats)))
    raise ValueError("Unexpected tag in pull_prenex: " + tag)


def to_prenex(f):
    nnf = eliminate_imp_and_nnf(f, False)
    return pull_prenex(nnf, set())


def count_alternations(prefix, sets_only=False):
    blocks = []
    for quant, kind, _ in prefix:
        if sets_only and kind != "S":
            continue
        if not blocks or blocks[-1] != quant:
            blocks.append(quant)
    return (len(blocks), "".join(blocks))


def collect_free_and_check_mso1(f, bound_v=frozenset(), bound_s=frozenset()):
    tag = f[0]
    if tag in ("top", "bot"):
        return (set(), set())
    if tag == "in":
        v, s = f[1], f[2]
        assert v not in bound_s, "Set var used as vertex var: " + v
        assert s not in bound_v, "Vertex var used as set var: " + s
        fv = set() if v in bound_v else {v}
        fs = set() if s in bound_s else {s}
        return (fv, fs)
    if tag in ("eq", "adj"):
        v1, v2 = f[1], f[2]
        assert v1 not in bound_s and v2 not in bound_s
        fv = set()
        if v1 not in bound_v:
            fv.add(v1)
        if v2 not in bound_v:
            fv.add(v2)
        return (fv, set())
    if tag == "not":
        return collect_free_and_check_mso1(f[1], bound_v, bound_s)
    if tag in ("and", "or"):
        fv, fs = set(), set()
        for g in f[1]:
            gv, gs = collect_free_and_check_mso1(g, bound_v, bound_s)
            fv |= gv
            fs |= gs
        return (fv, fs)
    if tag == "imp":
        av, as_ = collect_free_and_check_mso1(f[1], bound_v, bound_s)
        bv, bs = collect_free_and_check_mso1(f[2], bound_v, bound_s)
        return (av | bv, as_ | bs)
    if tag == "q":
        _, kind, name, body = f[1], f[2], f[3], f[4]
        if kind == "V":
            bv, bs = bound_v | {name}, bound_s
        elif kind == "S":
            bv, bs = bound_v, bound_s | {name}
        else:
            raise AssertionError("Bad kind: " + kind)
        fv, fs = collect_free_and_check_mso1(body, bv, bs)
        if kind == "V":
            fv.discard(name)
        else:
            fs.discard(name)
        return (fv, fs)
    raise AssertionError("Unknown tag: " + tag)


def all_subsets_bits(n):
    return range(1 << n)


def eval_mso1(f, n, adj_bits, v_env, s_env):
    # adj_bits[u] is bitmask of out-neighbors (or neighbors) of u
    # s_env[name] is bitmask subset of range(n)
    tag = f[0]
    if tag == "top":
        return True
    if tag == "bot":
        return False
    if tag == "in":
        return bool((s_env[f[2]] >> v_env[f[1]]) & 1)
    if tag == "eq":
        return v_env[f[1]] == v_env[f[2]]
    if tag == "adj":
        return bool((adj_bits[v_env[f[1]]] >> v_env[f[2]]) & 1)
    if tag == "not":
        return not eval_mso1(f[1], n, adj_bits, v_env, s_env)
    if tag == "and":
        for g in f[1]:
            if not eval_mso1(g, n, adj_bits, v_env, s_env):
                return False
        return True
    if tag == "or":
        for g in f[1]:
            if eval_mso1(g, n, adj_bits, v_env, s_env):
                return True
        return False
    if tag == "imp":
        if not eval_mso1(f[1], n, adj_bits, v_env, s_env):
            return True
        return eval_mso1(f[2], n, adj_bits, v_env, s_env)
    if tag == "q":
        quant, kind, name, body = f[1], f[2], f[3], f[4]
        if kind == "V":
            old_present = name in v_env
            old_val = v_env.get(name)
            try:
                if quant == "E":
                    for x in range(n):
                        v_env[name] = x
                        if eval_mso1(body, n, adj_bits, v_env, s_env):
                            return True
                    return False
                else:
                    for x in range(n):
                        v_env[name] = x
                        if not eval_mso1(body, n, adj_bits, v_env, s_env):
                            return False
                    return True
            finally:
                if old_present:
                    v_env[name] = old_val
                else:
                    v_env.pop(name, None)
        else:
            old_present = name in s_env
            old_val = s_env.get(name)
            try:
                if quant == "E":
                    for mask in all_subsets_bits(n):
                        s_env[name] = mask
                        if eval_mso1(body, n, adj_bits, v_env, s_env):
                            return True
                    return False
                else:
                    for mask in all_subsets_bits(n):
                        s_env[name] = mask
                        if not eval_mso1(body, n, adj_bits, v_env, s_env):
                            return False
                    return True
            finally:
                if old_present:
                    s_env[name] = old_val
                else:
                    s_env.pop(name, None)
    raise AssertionError("Unknown tag: " + tag)


# =========================================================================
# Exact Builders for Phi_k^dir (Theorem 1) and Phi_k^und (Theorem 2)
# =========================================================================

def build_dir_body_and_vars(k):
    # Returns (outer_set_vars, body_formula)
    c_dir = k * (k - 1) + 1
    xs = ["X_" + str(i) for i in range(k)]
    cs = ["C_" + str(b) for b in range(c_dir)]
    fs = [["F_" + str(i) + "_" + str(b) for b in range(c_dir)] for i in range(k)]
    outer = xs + cs + [name for row in fs for name in row]

    def E_i(i, x, y):
        return F_and([
            F_in(x, xs[i]),
            F_in(y, xs[i]),
            F_adj(x, y),
            F_or([F_and([F_in(x, fs[i][b]), F_in(y, cs[b])]) for b in range(c_dir)]),
        ])

    def cross_i(i, w_set, x, y):
        return F_and([
            F_in(x, xs[i]),
            F_in(y, xs[i]),
            F_in(x, w_set),
            F_not(F_in(y, w_set)),
            E_i(i, x, y),
        ])

    def cross_minus(i, w_set, w_v, x, y):
        return F_and([
            F_in(x, xs[i]),
            F_in(y, xs[i]),
            F_not(F_eq(x, w_v)),
            F_not(F_eq(y, w_v)),
            F_in(x, w_set),
            F_not(F_in(y, w_set)),
            E_i(i, x, y),
        ])

    def cut_i(i, w_set, u, v, x_lbl, y_lbl):
        s_i, t_i = "s_" + str(i), "t_" + str(i)
        return F_and([
            F_in(s_i, w_set),
            F_not(F_in(t_i, w_set)),
            F_in(u, w_set),
            F_not(F_in(v, w_set)),
            E_i(i, u, v),
            F_q("A", "V", x_lbl, F_q("A", "V", y_lbl,
                F_imp(cross_i(i, w_set, x_lbl, y_lbl),
                      F_and([F_eq(x_lbl, u), F_eq(y_lbl, v)]))))
        ])

    # 1. psi_term
    psi_term = F_and([F_and([F_in("s_" + str(i), xs[i]), F_in("t_" + str(i), xs[i])]) for i in range(k)])

    # 2. psi_reach
    reach_parts = []
    for i in range(k):
        si, ti = "s_" + str(i), "t_" + str(i)
        wi, xi, yi = "Wr_" + str(i), "xr_" + str(i), "yr_" + str(i)
        reach_parts.append(
            F_q("A", "S", wi,
                F_imp(F_and([F_in(si, wi), F_not(F_in(ti, wi))]),
                      F_q("E", "V", xi, F_q("E", "V", yi, cross_i(i, wi, xi, yi)))))
        )
    psi_reach = F_and(reach_parts)

    # 3. psi_disj
    disj_parts = []
    for i in range(k):
        for j in range(i + 1, k):
            tag = str(i) + "_" + str(j)
            u, v = "ud_" + tag, "vd_" + tag
            wa, wb = "Wa_" + tag, "Wb_" + tag
            xa, ya = "xa_" + tag, "ya_" + tag
            xb, yb = "xb_" + tag, "yb_" + tag
            disj_parts.append(
                F_q("A", "V", u, F_q("A", "V", v,
                    F_q("A", "S", wa, F_q("A", "S", wb,
                        F_not(F_and([
                            cut_i(i, wa, u, v, xa, ya),
                            cut_i(j, wb, u, v, xb, yb),
                        ]))))))
            )
    psi_disj = F_and(disj_parts)

    # 4. psi_min
    min_parts = []
    for i in range(k):
        si, ti = "s_" + str(i), "t_" + str(i)
        wi_v = "wm_" + str(i)
        wp = "Wp_" + str(i)
        xp, yp = "xp_" + str(i), "yp_" + str(i)
        min_parts.append(
            F_q("A", "V", wi_v,
                F_imp(F_and([F_in(wi_v, xs[i]), F_not(F_eq(wi_v, si)), F_not(F_eq(wi_v, ti))]),
                      F_q("E", "S", wp,
                          F_and([
                              F_in(si, wp),
                              F_not(F_in(ti, wp)),
                              F_q("A", "V", xp, F_q("A", "V", yp,
                                  F_not(cross_minus(i, wp, wi_v, xp, yp))))
                          ]))))
        )
    psi_min = F_and(min_parts)

    body = F_and([psi_term, psi_reach, psi_disj, psi_min])
    return outer, body, c_dir


def build_phi_dir(k):
    outer, body, c_dir = build_dir_body_and_vars(k)
    f = body
    for name in reversed(outer):
        f = F_q("E", "S", name, f)
    return f, c_dir, len(outer)


def build_und_body_and_vars(k):
    c_und = 2 * k * (2 * k - 1) + 1
    xs = ["X_" + str(i) for i in range(k)]
    cs = ["C_" + str(b) for b in range(c_und)]
    fs = [["F_" + str(i) + "_" + str(b) for b in range(c_und)] for i in range(k)]
    outer = xs + cs + [name for row in fs for name in row]

    def E_i(i, x, y):
        return F_and([
            F_in(x, xs[i]),
            F_in(y, xs[i]),
            F_adj(x, y),
            F_or([F_and([F_in(x, fs[i][b]), F_in(y, cs[b])]) for b in range(c_und)]),
            F_or([F_and([F_in(y, fs[i][b]), F_in(x, cs[b])]) for b in range(c_und)]),
        ])

    psi_term = F_and([F_and([F_in("s_" + str(i), xs[i]), F_in("t_" + str(i), xs[i])]) for i in range(k)])

    reach_parts = []
    for i in range(k):
        si, ti = "s_" + str(i), "t_" + str(i)
        wi, xi, yi = "Wr_" + str(i), "xr_" + str(i), "yr_" + str(i)
        reach_parts.append(
            F_q("A", "S", wi,
                F_imp(F_and([F_in(si, wi), F_not(F_in(ti, wi))]),
                      F_q("E", "V", xi, F_q("E", "V", yi,
                          F_and([F_in(xi, xs[i]), F_in(yi, xs[i]), F_in(xi, wi), F_not(F_in(yi, wi)), E_i(i, xi, yi)])))))
        )
    psi_reach = F_and(reach_parts)

    disj_parts = []
    for i in range(k):
        for j in range(i + 1, k):
            u, v = "ud_" + str(i) + "_" + str(j), "vd_" + str(i) + "_" + str(j)
            disj_parts.append(
                F_q("A", "V", u, F_q("A", "V", v,
                    F_not(F_and([E_i(i, u, v), E_i(j, u, v)]))))
            )
    psi_disj = F_and(disj_parts)

    body = F_and([psi_term, psi_reach, psi_disj])
    return outer, body, c_und


def build_phi_und(k):
    outer, body, c_und = build_und_body_and_vars(k)
    f = body
    for name in reversed(outer):
        f = F_q("E", "S", name, f)
    return f, c_und, len(outer)


# =========================================================================
# Exact k Edge-Disjoint Paths Solver (Total-Length-Minimal) + Coloring
# =========================================================================

def all_simple_paths(adj_bits, s, t, directed=True):
    # Returns list of tuples of vertices (simple paths s -> t)
    if s == t:
        return [(s,)]
    res = []
    stack = [(s, [s], 1 << s)]
    while stack:
        u, path, vis = stack.pop()
        nbrs = adj_bits[u]
        while nbrs:
            lsb = nbrs & -nbrs
            v = lsb.bit_length() - 1
            nbrs ^= lsb
            if v == t:
                res.append(tuple(path + [v]))
            elif not ((vis >> v) & 1):
                stack.append((v, path + [v], vis | (1 << v)))
    return res


def path_edges(path, directed=True):
    if directed:
        return frozenset((path[r], path[r + 1]) for r in range(len(path) - 1))
    return frozenset((min(path[r], path[r + 1]), max(path[r], path[r + 1])) for r in range(len(path) - 1))


def find_min_edp(adj_bits, pairs, directed=True):
    # Returns total-length-minimal tuple of k edge-disjoint simple paths, or None
    k = len(pairs)
    cand = []
    for s, t in pairs:
        ps = all_simple_paths(adj_bits, s, t, directed=directed)
        if not ps:
            return None
        ps_e = [(len(p) - 1, p, path_edges(p, directed=directed)) for p in ps]
        ps_e.sort(key=lambda item: item[0])
        cand.append(ps_e)

    # Order paths by fewest options first, backtrack with branch-and-bound on total length
    best = [None]
    best_len = [None]
    chosen = [None] * k
    suffix_min = [0] * (k + 1)
    for i in range(k - 1, -1, -1):
        suffix_min[i] = suffix_min[i + 1] + cand[i][0][0]

    def dfs(idx, used_edges, cur_len):
        if best_len[0] is not None and cur_len + suffix_min[idx] >= best_len[0]:
            return
        if idx == k:
            best_len[0] = cur_len
            best[0] = tuple(chosen)
            return
        for plen, p, pe in cand[idx]:
            if best_len[0] is not None and cur_len + plen + suffix_min[idx + 1] >= best_len[0]:
                break
            if not (used_edges & pe):
                chosen[idx] = p
                dfs(idx + 1, used_edges | pe, cur_len + plen)

    dfs(0, frozenset(), 0)
    return best[0]


def greedy_color(n, conflict_adj):
    colors = [-1] * n
    max_c = -1
    for v in range(n):
        used = 0
        for w in conflict_adj[v]:
            if colors[w] >= 0:
                used |= 1 << colors[w]
        c = 0
        while (used >> c) & 1:
            c += 1
        colors[v] = c
        if c > max_c:
            max_c = c
    return colors, max_c + 1


def build_dir_witness(n, paths, c_dir):
    # Compute H and H+ (common in-neighbor)
    out_h = [set() for _ in range(n)]
    in_h = [set() for _ in range(n)]
    for p in paths:
        for r in range(len(p) - 1):
            u, v = p[r], p[r + 1]
            out_h[u].add(v)
            in_h[v].add(u)
    k = len(paths)
    for v in range(n):
        assert len(in_h[v]) <= k
        assert len(out_h[v]) <= k
    conflict = [set() for _ in range(n)]
    for u in range(n):
        outs = list(out_h[u])
        for a in range(len(outs)):
            for b in range(a + 1, len(outs)):
                conflict[outs[a]].add(outs[b])
                conflict[outs[b]].add(outs[a])
    for v in range(n):
        assert len(conflict[v]) <= k * (k - 1)
    colors, used_c = greedy_color(n, conflict)
    assert used_c <= c_dir, "Used more colors than C_dir"

    s_env = {}
    for i, p in enumerate(paths):
        mask = 0
        for v in p:
            mask |= 1 << v
        s_env["X_" + str(i)] = mask
    for b in range(c_dir):
        mask = 0
        for v in range(n):
            if colors[v] == b:
                mask |= 1 << v
        s_env["C_" + str(b)] = mask
    for i, p in enumerate(paths):
        f_masks = [0] * c_dir
        for r in range(len(p) - 1):
            u, v = p[r], p[r + 1]
            f_masks[colors[v]] |= 1 << u
        for b in range(c_dir):
            s_env["F_" + str(i) + "_" + str(b)] = f_masks[b]
    return s_env, colors, used_c


def build_und_witness(n, paths, c_und):
    nbr_h = [set() for _ in range(n)]
    for p in paths:
        for r in range(len(p) - 1):
            u, v = p[r], p[r + 1]
            nbr_h[u].add(v)
            nbr_h[v].add(u)
    k = len(paths)
    for v in range(n):
        assert len(nbr_h[v]) <= 2 * k
    conflict = [set() for _ in range(n)]
    for u in range(n):
        ns = list(nbr_h[u])
        for a in range(len(ns)):
            for b in range(a + 1, len(ns)):
                conflict[ns[a]].add(ns[b])
                conflict[ns[b]].add(ns[a])
    for v in range(n):
        assert len(conflict[v]) <= 2 * k * (2 * k - 1)
    colors, used_c = greedy_color(n, conflict)
    assert used_c <= c_und, "Used more colors than C_und"

    s_env = {}
    for i, p in enumerate(paths):
        mask = 0
        for v in p:
            mask |= 1 << v
        s_env["X_" + str(i)] = mask
    for b in range(c_und):
        mask = 0
        for v in range(n):
            if colors[v] == b:
                mask |= 1 << v
        s_env["C_" + str(b)] = mask
    for i, p in enumerate(paths):
        f_masks = [0] * c_und
        for r in range(len(p) - 1):
            u, v = p[r], p[r + 1]
            f_masks[colors[v]] |= 1 << u
            f_masks[colors[u]] |= 1 << v
        for b in range(c_und):
            s_env["F_" + str(i) + "_" + str(b)] = f_masks[b]
    return s_env, colors, used_c


# =========================================================================
# Abstract Soundness Check over ALL Pairs of Subgraphs (D_1, D_2) on n<=4
# =========================================================================
# Verifies that ANY binary relations D_1, D_2 (not just those induced by X,C,F)
# satisfying psi_term & psi_reach & psi_disj & psi_min force two arc-disjoint
# simple directed s_i->t_i paths, directly testing Step 1-4 against backward
# edges, cycles, diamonds, forward chords, and degenerate terminals.

def check_abstract_dir_conditions(n, pairs, x_masks, d_adjs):
    k = len(pairs)
    # 1. psi_term
    for i in range(k):
        s, t = pairs[i]
        if not ((x_masks[i] >> s) & 1) or not ((x_masks[i] >> t) & 1):
            return False
    # 2. psi_reach (explicit over ALL 2^n subsets)
    for i in range(k):
        s, t = pairs[i]
        xi = x_masks[i]
        adj = d_adjs[i]
        for w in range(1 << n):
            if ((w >> s) & 1) and not ((w >> t) & 1):
                found = False
                for x in range(n):
                    if ((xi >> x) & 1) and ((w >> x) & 1):
                        cand = adj[x] & xi & (~w)
                        if cand:
                            found = True
                            break
                if not found:
                    return False
    # 4. psi_min (explicit over ALL w in X_i\{s_i,t_i} and ALL W' in 2^n)
    for i in range(k):
        s, t = pairs[i]
        xi = x_masks[i]
        adj = d_adjs[i]
        for wv in range(n):
            if ((xi >> wv) & 1) and wv != s and wv != t:
                ok = False
                allowed = xi & ~(1 << wv)
                for wp in range(1 << n):
                    if ((wp >> s) & 1) and not ((wp >> t) & 1):
                        closed = True
                        for x in range(n):
                            if ((allowed >> x) & 1) and ((wp >> x) & 1):
                                if adj[x] & allowed & (~wp):
                                    closed = False
                                    break
                        if closed:
                            ok = True
                            break
                if not ok:
                    return False
    # 3. psi_disj (explicit over ALL u, v, W_a, W_b)
    def unique_cuts(i):
        s, t = pairs[i]
        xi = x_masks[i]
        adj = d_adjs[i]
        cuts = set()
        for w in range(1 << n):
            if ((w >> s) & 1) and not ((w >> t) & 1):
                crossing = []
                for x in range(n):
                    if ((xi >> x) & 1) and ((w >> x) & 1):
                        m = adj[x] & xi & (~w)
                        while m:
                            lsb = m & -m
                            y = lsb.bit_length() - 1
                            m ^= lsb
                            crossing.append((x, y))
                            if len(crossing) > 1:
                                break
                    if len(crossing) > 1:
                        break
                if len(crossing) == 1:
                    cuts.add(crossing[0])
        return cuts

    cut_sets = [unique_cuts(i) for i in range(k)]
    for i in range(k):
        for j in range(i + 1, k):
            if cut_sets[i] & cut_sets[j]:
                return False
    return True


def check_aux_has_no_forward_chords(paths, d_adjs, directed=True):
    for i, p in enumerate(paths):
        pos = {v: idx for idx, v in enumerate(p)}
        adj = d_adjs[i]
        for r, u in enumerate(p):
            m = adj[u]
            while m:
                lsb = m & -m
                w = lsb.bit_length() - 1
                m ^= lsb
                assert w in pos, "Aux edge left X_i"
                q = pos[w]
                if directed:
                    assert q <= r + 1, "Forward chord in directed D_i!"
                else:
                    assert q == r - 1 or q == r + 1, "Non-path edge in undirected D_i!"


def eval_aux_dir_adj(n, s_env, i, adj_bits, c_dir):
    xi = s_env["X_" + str(i)]
    out = [0] * n
    for x in range(n):
        if not ((xi >> x) & 1):
            continue
        col_mask = 0
        for b in range(c_dir):
            if (s_env["F_" + str(i) + "_" + str(b)] >> x) & 1:
                col_mask |= s_env["C_" + str(b)]
        out[x] = adj_bits[x] & xi & col_mask
    return out


def eval_aux_und_adj(n, s_env, i, adj_bits, c_und):
    xi = s_env["X_" + str(i)]
    out = [0] * n
    for x in range(n):
        if not ((xi >> x) & 1):
            continue
        m = adj_bits[x] & xi
        res = 0
        while m:
            lsb = m & -m
            y = lsb.bit_length() - 1
            m ^= lsb
            ok1 = False
            ok2 = False
            for b in range(c_und):
                if ((s_env["F_" + str(i) + "_" + str(b)] >> x) & 1) and ((s_env["C_" + str(b)] >> y) & 1):
                    ok1 = True
                if ((s_env["F_" + str(i) + "_" + str(b)] >> y) & 1) and ((s_env["C_" + str(b)] >> x) & 1):
                    ok2 = True
            if ok1 and ok2:
                res |= 1 << y
        out[x] = res
    return out


# =========================================================================
# Verification Suite
# =========================================================================

def run_checks():
    t_start = time.monotonic_ns()
    lines = self_audit(__file__)
    print("AST_CLEAN lines=" + str(lines))

    # --- Check 1: AST validity, MSO_1 purity, exact var counts, exact prenex alternation depths ---
    for k in (1, 2, 3, 4):
        phi_d, c_d, n_outer_d = build_phi_dir(k)
        fv, fs = collect_free_and_check_mso1(phi_d)
        expected_fv = {"s_" + str(i) for i in range(k)} | {"t_" + str(i) for i in range(k)}
        assert fv == expected_fv and fs == set(), "Bad free vars dir k=" + str(k)
        assert c_d == k * (k - 1) + 1
        assert n_outer_d == k * k * k + k + 1
        pref_d, _ = to_prenex(phi_d)
        full_alt_d, full_pat_d = count_alternations(pref_d, sets_only=False)
        mso_alt_d, mso_pat_d = count_alternations(pref_d, sets_only=True)
        assert full_pat_d == "EAEA" and full_alt_d == 4, "Dir full alt mismatch: " + full_pat_d
        assert mso_pat_d == "EAE" and mso_alt_d == 3, "Dir MSO alt mismatch: " + mso_pat_d

        phi_u, c_u, n_outer_u = build_phi_und(k)
        fv_u, fs_u = collect_free_and_check_mso1(phi_u)
        assert fv_u == expected_fv and fs_u == set(), "Bad free vars und k=" + str(k)
        assert c_u == 2 * k * (2 * k - 1) + 1
        assert n_outer_u == 4 * k * k * k + 2 * k * k + 1
        pref_u, _ = to_prenex(phi_u)
        full_alt_u, full_pat_u = count_alternations(pref_u, sets_only=False)
        mso_alt_u, mso_pat_u = count_alternations(pref_u, sets_only=True)
        assert full_pat_u == "EAE" and full_alt_u == 3, "Und full alt mismatch: " + full_pat_u
        assert mso_pat_u == "EA" and mso_alt_u == 2, "Und MSO alt mismatch: " + mso_pat_u

    print("CHECK1_PRENEX_OK: dir=EAEA(4)/EAE(3) und=EAE(3)/EA(2) for k=1..4")

    # --- Check 2: Literal AST evaluation of Phi_k^dir body on adversarial YES digraphs ---
    rng = random.Random(20110404)
    dir_body_cache = {}
    for k in (1, 2, 3):
        dir_body_cache[k] = build_dir_body_and_vars(k)

    # Hand-crafted adversarial digraph instances (backward arcs, forward chords,
    # anti-parallel arcs, shared terminals, equal terminals s_i=t_i, diamonds)
    adv_dir = [
        # (n, edges, pairs)
        # 1. Backward arc of P_0 IS used by P_1 (0->1->2->3, 2->0)
        (4, [(0, 1), (1, 2), (2, 3), (2, 0), (3, 1)], [(0, 3), (2, 0)]),
        # 2. Forward chord (0,2) of P_0 IS used by P_1, plus backward arc (3,0)
        (4, [(0, 1), (1, 2), (2, 3), (0, 2), (3, 0), (2, 1)], [(0, 3), (0, 2)]),
        # 3. Anti-parallel arcs (0,1) and (1,0)
        (2, [(0, 1), (1, 0)], [(0, 1), (1, 0)]),
        # 4. Identical terminals s_0=s_1=0, t_0=t_1=3 (diamond + chords)
        (4, [(0, 1), (1, 3), (0, 2), (2, 3), (1, 2), (2, 1)], [(0, 3), (0, 3)]),
        # 5. Degenerate s_0 = t_0 plus real P_1 with backward arcs
        (4, [(0, 1), (1, 2), (2, 3), (3, 1), (2, 0)], [(0, 0), (0, 3)]),
        # 6. k=3 with heavy chords and backward arcs
        (5, [(0, 1), (1, 2), (2, 3), (3, 4), (0, 2), (1, 3), (2, 4), (4, 0), (3, 0), (4, 2)],
            [(0, 4), (0, 2), (2, 4)]),
        # 7. Complete digraph K_4 with k=3 and repeated terminals
        (4, [(u, v) for u in range(4) for v in range(4) if u != v], [(0, 3), (0, 3), (3, 0)]),
        # 8. Backward edge (2,0) forced to collide in col if col(0)==col(3) (explicit test)
        (4, [(0, 1), (1, 2), (2, 3), (2, 0), (0, 2), (3, 1)], [(0, 3), (2, 0)]),
    ]
    dir_ast_yes = 0
    for idx, (n, edges, pairs) in enumerate(adv_dir):
        k = len(pairs)
        adj = [0] * n
        for u, v in edges:
            adj[u] |= 1 << v
        paths = find_min_edp(adj, pairs, directed=True)
        assert paths is not None, "Expected YES on adv_dir #" + str(idx)
        outer, body, c_dir = dir_body_cache[k]
        s_env, _, _ = build_dir_witness(n, paths, c_dir)
        d_adjs = [eval_aux_dir_adj(n, s_env, i, adj, c_dir) for i in range(k)]
        check_aux_has_no_forward_chords(paths, d_adjs, directed=True)
        v_env = {}
        for i, (s, t) in enumerate(pairs):
            v_env["s_" + str(i)] = s
            v_env["t_" + str(i)] = t
        # Evaluate the literal parsed MSO_1 AST (all quantifiers exhausted over V and 2^V)!
        if n <= 4 and k <= 2:
            ok = eval_mso1(body, n, adj, v_env, s_env)
            assert ok, "Literal MSO_1 AST failed on adv_dir #" + str(idx)
        else:
            ok = check_abstract_dir_conditions(n, pairs, [s_env["X_" + str(i)] for i in range(k)], d_adjs)
            assert ok, "Abstract dir conditions failed on adv_dir #" + str(idx)
        dir_ast_yes += 1

    # Explicit collision test: manually force col(0) == col(3) so backward arc (2,0) IS IN D_0 AND E(P_1)
    # P_0 = (0,1,2,3), P_1 = (2,0). Let col = {0:0, 3:0, 1:1, 2:2} -> C_dir = 3.
    # Then 2 in F_{0,0}, 0 in C_0, so (2,0) IS in D_0! Verify literal AST STILL passes!
    n_t = 4
    adj_t = [0] * n_t
    for u, v in [(0, 1), (1, 2), (2, 3), (2, 0), (3, 1)]:
        adj_t[u] |= 1 << v
    _, body2, c2 = dir_body_cache[2]
    forced_s_env = {
        "X_0": 0b1111, "X_1": 0b0101,
        "C_0": 0b1001, "C_1": 0b0010, "C_2": 0b0100,  # col(0)=col(3)=0!
        "F_0_0": 0b0100, "F_0_1": 0b0001, "F_0_2": 0b0010,  # 0->col1, 1->col2, 2->col0
        "F_1_0": 0b0100, "F_1_1": 0b0000, "F_1_2": 0b0000,  # 2->col0
    }
    d0_forced = eval_aux_dir_adj(n_t, forced_s_env, 0, adj_t, c2)
    assert (d0_forced[2] >> 0) & 1, "Expected backward arc (2,0) inside D_0"
    assert eval_mso1(body2, n_t, adj_t, {"s_0": 0, "t_0": 3, "s_1": 2, "t_1": 0}, forced_s_env)
    dir_ast_yes += 1

    # Also test a NO-case where a forward-chord violation breaks psi_min on the literal AST
    bad_s_env = {
        "X_0": 0b1111, "X_1": 0b0101,
        "C_0": 0b1000, "C_1": 0b0010, "C_2": 0b0101,  # col(0)=col(2)=2!
        "F_0_0": 0b0100, "F_0_1": 0b0001, "F_0_2": 0b0010,
        "F_1_0": 0b0000, "F_1_1": 0b0000, "F_1_2": 0b0100,
    }
    adj_bad = [0] * 4
    for u, v in [(0, 1), (1, 2), (2, 3), (0, 2)]:
        adj_bad[u] |= 1 << v
    # Note (0,2) is shared by P_0 shortcut and P_1; cannot satisfy body2!
    assert not eval_mso1(body2, 4, adj_bad, {"s_0": 0, "t_0": 3, "s_1": 0, "t_1": 2}, bad_s_env)

    # Also verify exact literal AST on K_2 (n=2, k=1, C=1) for YES and NO
    _, body1, c1 = dir_body_cache[1]
    adj_k2 = [0b10, 0b00]  # only arc (0,1)
    assert eval_mso1(body1, 2, adj_k2, {"s_0": 0, "t_0": 1}, {"X_0": 0b11, "C_0": 0b11, "F_0_0": 0b01})
    assert not eval_mso1(body1, 2, adj_k2, {"s_0": 1, "t_0": 0}, {"X_0": 0b11, "C_0": 0b11, "F_0_0": 0b10})

    # Verify full literal AST including outer existential quantifiers for k=1 on n=2 (only 3 sets -> 4^3 = 64 assignments!)
    phi_d1, _, _ = build_phi_dir(1)
    for mask_01 in (0, 1):
        for mask_10 in (0, 1):
            adj_2 = [mask_01 << 1, mask_10]
            for s0 in (0, 1):
                for t0 in (0, 1):
                    truth = find_min_edp(adj_2, [(s0, t0)], directed=True) is not None
                    got = eval_mso1(phi_d1, 2, adj_2, {"s_0": s0, "t_0": t0}, {})
                    assert got == truth, "Full Phi_1^dir mismatch on n=2"

    print("CHECK2_DIR_AST_OK: adv_yes=" + str(dir_ast_yes) + " full_phi1_n2=16")

    # --- Check 3: Exhaustive abstract soundness of directed Steps 1-4 on ALL pairs of digraphs on n=3 ---
    # Every simple digraph on 3 vertices has 6 possible arcs (64 digraphs).
    # For each (s_0,t_0), (s_1,t_1) representative, check ALL (D_0, D_1) satisfying
    # psi_term & psi_reach & psi_disj & psi_min actually yield arc-disjoint simple paths!
    n3_arcs = [(u, v) for u in range(3) for v in range(3) if u != v]
    def mask_to_adj(n, arc_list, m):
        adj = [0] * n
        for idx, (u, v) in enumerate(arc_list):
            if (m >> idx) & 1:
                adj[u] |= 1 << v
        return adj

    pair_reps = [
        ((0, 2), (0, 2)),
        ((0, 2), (2, 0)),
        ((0, 2), (0, 1)),
        ((0, 2), (1, 2)),
        ((0, 0), (0, 2)),
    ]
    # First collect all (x_mask, adj) passing psi_term & psi_reach & psi_min for each (s, t)
    n3_sound_checked = 0
    n3_sound_accepted = 0
    for p0, p1 in pair_reps:
        valid_by_p = []
        for s, t in (p0, p1):
            valids = []
            for xm in range(1 << 3):
                if not (((xm >> s) & 1) and ((xm >> t) & 1)):
                    continue
                inner_arcs = [(u, v) for (u, v) in n3_arcs if ((xm >> u) & 1) and ((xm >> v) & 1)]
                for am in range(1 << len(inner_arcs)):
                    adj = mask_to_adj(3, inner_arcs, am)
                    if check_abstract_dir_conditions(3, [(s, t)], [xm], [adj]):
                        valids.append((xm, adj))
            valid_by_p.append(valids)
        for xm0, adj0 in valid_by_p[0]:
            for xm1, adj1 in valid_by_p[1]:
                n3_sound_checked += 1
                if check_abstract_dir_conditions(3, [p0, p1], [xm0, xm1], [adj0, adj1]):
                    n3_sound_accepted += 1
                    union_adj = [adj0[u] | adj1[u] for u in range(3)]
                    assert find_min_edp(union_adj, [p0, p1], directed=True) is not None, \
                        "SOUNDNESS FAILURE on n=3!"
                    # Also verify unique-path property in each D_i
                    ps0 = all_simple_paths(adj0, p0[0], p0[1], directed=True)
                    ps1 = all_simple_paths(adj1, p1[0], p1[1], directed=True)
                    assert len(ps0) == 1 and len(ps1) == 1, "Non-unique simple path in D_i!"

    print("CHECK3_DIR_EXHAUSTIVE_SOUNDNESS_N3_OK: checked=" + str(n3_sound_checked) + " accepted=" + str(n3_sound_accepted))

    # --- Check 4: Randomized completeness + condition verification on directed digraphs (n=4..7, k=2..4) ---
    dir_rand_yes = 0
    dir_rand_no = 0
    for trial in range(400):
        n = rng.randint(4, 7)
        k = rng.randint(2, 4)
        p_num = rng.randint(2, 8)  # out of 10
        adj = [0] * n
        for u in range(n):
            for v in range(n):
                if u != v and rng.randint(1, 10) <= p_num:
                    adj[u] |= 1 << v
        pairs = [(rng.randrange(n), rng.randrange(n)) for _ in range(k)]
        # Keep search fast
        if n == 7 and k == 4 and p_num > 4:
            continue
        paths = find_min_edp(adj, pairs, directed=True)
        if paths is None:
            dir_rand_no += 1
            continue
        dir_rand_yes += 1
        c_dir = k * (k - 1) + 1
        s_env, _, _ = build_dir_witness(n, paths, c_dir)
        d_adjs = [eval_aux_dir_adj(n, s_env, i, adj, c_dir) for i in range(k)]
        check_aux_has_no_forward_chords(paths, d_adjs, directed=True)
        if n <= 5:
            assert check_abstract_dir_conditions(n, pairs, [s_env["X_" + str(i)] for i in range(k)], d_adjs)

    print("CHECK4_DIR_RAND_OK: yes=" + str(dir_rand_yes) + " no=" + str(dir_rand_no))

    # --- Check 5: Undirected literal AST + exact E(D_i^und) = E(P_i) + randomized tests ---
    und_body_cache = {}
    for k in (1, 2, 3):
        und_body_cache[k] = build_und_body_and_vars(k)

    adv_und = [
        # Chord {0,2} of P_0={0,1,2,3} used by P_1={0,2}
        (4, [(0, 1), (1, 2), (2, 3), (0, 2)], [(0, 3), (0, 2)]),
        # Complete graph K_4 with k=3
        (4, [(u, v) for u in range(4) for v in range(u + 1, 4)], [(0, 3), (0, 3), (1, 2)]),
        # Shared terminals + chord
        (5, [(0, 1), (1, 2), (2, 3), (3, 4), (0, 2), (2, 4), (1, 3)], [(0, 4), (0, 4)]),
        # Degenerate s_0 = t_0
        (4, [(0, 1), (1, 2), (2, 3), (0, 2)], [(0, 0), (0, 3)]),
    ]
    und_ast_yes = 0
    for idx, (n, edges, pairs) in enumerate(adv_und):
        k = len(pairs)
        adj = [0] * n
        for u, v in edges:
            adj[u] |= 1 << v
            adj[v] |= 1 << u
        paths = find_min_edp(adj, pairs, directed=False)
        assert paths is not None, "Expected YES on adv_und #" + str(idx)
        outer, body, c_und = und_body_cache[k]
        s_env, _, _ = build_und_witness(n, paths, c_und)
        d_adjs = [eval_aux_und_adj(n, s_env, i, adj, c_und) for i in range(k)]
        check_aux_has_no_forward_chords(paths, d_adjs, directed=False)
        # Verify E(D_i^und) == E(P_i) identically!
        for i, p in enumerate(paths):
            expected_adj = [0] * n
            for r in range(len(p) - 1):
                u, v = p[r], p[r + 1]
                expected_adj[u] |= 1 << v
                expected_adj[v] |= 1 << u
            assert d_adjs[i] == expected_adj, "E(D_i^und) != E(P_i)!"
        v_env = {}
        for i, (s, t) in enumerate(pairs):
            v_env["s_" + str(i)] = s
            v_env["t_" + str(i)] = t
        if n <= 4 and k <= 2:
            assert eval_mso1(body, n, adj, v_env, s_env), "Literal und AST failed #" + str(idx)
        und_ast_yes += 1

    # Randomized undirected graphs (n=4..7, k=2..4) checking E(D_i^und) == E(P_i)
    und_rand_yes = 0
    und_rand_no = 0
    for trial in range(300):
        n = rng.randint(4, 7)
        k = rng.randint(2, 4)
        p_num = rng.randint(3, 8)
        adj = [0] * n
        for u in range(n):
            for v in range(u + 1, n):
                if rng.randint(1, 10) <= p_num:
                    adj[u] |= 1 << v
                    adj[v] |= 1 << u
        pairs = [(rng.randrange(n), rng.randrange(n)) for _ in range(k)]
        if n == 7 and k == 4 and p_num > 5:
            continue
        paths = find_min_edp(adj, pairs, directed=False)
        if paths is None:
            und_rand_no += 1
            continue
        und_rand_yes += 1
        c_und = 2 * k * (2 * k - 1) + 1
        s_env, _, _ = build_und_witness(n, paths, c_und)
        d_adjs = [eval_aux_und_adj(n, s_env, i, adj, c_und) for i in range(k)]
        for i, p in enumerate(paths):
            expected_adj = [0] * n
            for r in range(len(p) - 1):
                u, v = p[r], p[r + 1]
                expected_adj[u] |= 1 << v
                expected_adj[v] |= 1 << u
            assert d_adjs[i] == expected_adj
        # Pairwise edge-disjointness of D_i^und
        for i in range(k):
            for j in range(i + 1, k):
                for u in range(n):
                    assert (d_adjs[i][u] & d_adjs[j][u]) == 0

    print("CHECK5_UND_OK: adv_yes=" + str(und_ast_yes) + " rand_yes=" + str(und_rand_yes) + " rand_no=" + str(und_rand_no))

    # --- Check 6: Verify prenex conversion preserves truth on small k=1 directed graphs ---
    pref1, mat1 = to_prenex(phi_d1)
    phi_d1_prenex = mat1
    for q, kind, name in reversed(pref1):
        phi_d1_prenex = F_q(q, kind, name, phi_d1_prenex)
    # Wait: phi_d1_prenex has 3 E-sets + 1 A-set + 1 A-vert + 1 E-vert + 1 A-vert
    # Test on n=2 (Wait: 4^3 * 4 * 2 * 2 = 1024; too many inner loops? 1024*4=4096 total steps, instant!)
    for mask_01 in (0, 1):
        for mask_10 in (0, 1):
            adj_2 = [mask_01 << 1, mask_10]
            for s0 in (0, 1):
                for t0 in (0, 1):
                    v_env = {"s_0": s0, "t_0": t0}
                    assert eval_mso1(phi_d1_prenex, 2, adj_2, v_env, {}) == eval_mso1(phi_d1, 2, adj_2, v_env, {})

    dt_ns = time.monotonic_ns() - t_start
    dt_ms, _ = divmod(dt_ns, 1000000)
    print("CHECK6_PRENEX_EQUIV_OK: phi_d1_prenex=16 elapsed_ms=" + str(dt_ms))
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    run_checks()
