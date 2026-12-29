#!/usr/bin/env python3
"""Pure-integer self-audited verifier for momigliano-cs0109072-strict-inhabitation.

Implements Momigliano & Pfenning (ACM TOCL 2003 / arXiv:cs/0109072) canonical
strict lambda-calculus rules (Fig. fig:canon):
1. Exact canonical type checkers check_canon_at and check_canon_up (all 10 rules).
2. Size-preserving structural operations: C^u, C^0, C^{1u}, C^{11}, L^0, L^1, W^u, W^0.
3. Exact verification of all 4 contraction lemmas, 2 loosening lemmas, and 2
   weakening lemmas on concrete multi-branch derivations (including ->^1 E
   cross-branch contraction, ->^0 E irrelevant-zone release, ->^u E
   strict-to-unrestricted move, and Lemma 3's h in Delta raw-vs-loosened case).
4. Complete Dickson-pruned backward proof search (strict_inhabit) producing
   reconstructed canonical terms verified by check_canon_up on every inhabited case.
5. Cross-check against bounded-depth unpruned search on small sequents and
   verification that Dickson pruning genuinely fires (pruned > 0) on looping
   higher-order signatures.
"""

import ast
import sys


# ---- AST self-audit (pure integer, only ast + sys) ----

def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    nodes = 0
    imports = []
    banned_ops = (ast.Div, ast.Pow)
    banned_calls = {"eval", "exec", "compile", "round", "pow", "divmod"}
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom):
            imports.append(node.module or "")
        elif isinstance(node, ast.Constant):
            if node.value.__class__.__name__ in ("float", "complex"):
                raise AssertionError("banned numeric constant")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, banned_ops):
            raise AssertionError("banned binary op: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, banned_ops):
            raise AssertionError("banned augassign op: " + type(node.op).__name__)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in banned_calls:
                raise AssertionError("banned call: " + node.func.id)
    for mod in imports:
        if mod not in ("ast", "sys"):
            raise AssertionError("banned import: " + mod)
    return nodes, sorted(set(imports))


# ---- Types ----

def ATOM(name):
    return ("atom", name)

def ARR(k, a, b):
    assert k in ("1", "0", "u")
    return ("arr", k, a, b)

def decompose_type(t):
    """Return ([(k_1, A_1), ..., (k_r, A_r)], base_atom)."""
    args = []
    cur = t
    while cur[0] == "arr":
        args.append((cur[1], cur[2]))
        cur = cur[3]
    return args, cur

def subformula_types(types_iter):
    seen = set()
    def visit(t):
        if t in seen:
            return
        seen.add(t)
        if t[0] == "arr":
            visit(t[2])
            visit(t[3])
    for t in types_iter:
        visit(t)
    return sorted(seen, key=lambda x: str(x))


# ---- Canonical Terms ----
# ("con", c)
# ("var", x)
# ("lam", k, x, ty, body)
# ("app", k, fun, arg)

def subst_var(term, old_x, new_x):
    tag = term[0]
    if tag == "con":
        return term
    if tag == "var":
        return ("var", new_x) if term[1] == old_x else term
    if tag == "lam":
        k, x, ty, body = term[1], term[2], term[3], term[4]
        if x == old_x:
            return term
        assert x != new_x, "capture in subst_var (use fresh bound names)"
        return ("lam", k, x, ty, subst_var(body, old_x, new_x))
    if tag == "app":
        return ("app", term[1], subst_var(term[2], old_x, new_x), subst_var(term[3], old_x, new_x))
    raise AssertionError("unknown term tag: " + tag)


def check_canon_at(sigma, g, o, d, term, ty):
    """Verify G; O; D |- term ↓ ty (atomic canonical judgment, Fig. fig:canon).
    Returns derivation size (number of rule nodes) if valid, else None.
    g, o, d are dicts mapping var_name -> type (pairwise disjoint domains).
    """
    assert not (set(g) & set(o)) and not (set(g) & set(d)) and not (set(o) & set(d))
    tag = term[0]
    if tag == "con":
        c = term[1]
        if c in sigma and sigma[c] == ty and len(d) == 0:
            return 1
        return None
    if tag == "var":
        x = term[1]
        if len(d) == 0 and x in g and g[x] == ty:
            return 1
        if len(d) == 1 and x in d and d[x] == ty:
            return 1
        return None
    if tag == "app":
        k, fun, arg = term[1], term[2], term[3]
        if k == "u":
            # Need some A such that G; O; D |- fun ↓ A ->^u ty and (G, D); O; . |- arg ↑ A
            # First infer fun type uniquely (via head lookup since fun is atomic!).
            fun_ty = infer_atomic_type(sigma, g, o, d, fun)
            if fun_ty is None or fun_ty[0] != "arr" or fun_ty[1] != "u" or fun_ty[3] != ty:
                return None
            a_ty = fun_ty[2]
            s1 = check_canon_at(sigma, g, o, d, fun, fun_ty)
            if s1 is None:
                return None
            gd = dict(g)
            gd.update(d)
            s2 = check_canon_up(sigma, gd, o, {}, arg, a_ty)
            if s2 is None:
                return None
            return 1 + s1 + s2
        if k == "0":
            fun_ty = infer_atomic_type(sigma, g, o, d, fun)
            if fun_ty is None or fun_ty[0] != "arr" or fun_ty[1] != "0" or fun_ty[3] != ty:
                return None
            a_ty = fun_ty[2]
            s1 = check_canon_at(sigma, g, o, d, fun, fun_ty)
            if s1 is None:
                return None
            god = dict(g)
            god.update(o)
            god.update(d)
            s2 = check_canon_up(sigma, god, {}, {}, arg, a_ty)
            if s2 is None:
                return None
            return 1 + s1 + s2
        if k == "1":
            d_keys = sorted(d.keys())
            nd = len(d_keys)
            # Infer fun type uniquely from union G | D!
            gd = dict(g)
            gd.update(d)
            fun_ty = infer_atomic_type(sigma, gd, o, {}, fun)
            if fun_ty is None or fun_ty[0] != "arr" or fun_ty[1] != "1" or fun_ty[3] != ty:
                return None
            a_ty = fun_ty[2]
            # Try all splits D = D_M uplus D_N (exact check of rule c->^1 E)
            for mask in range(1 << nd):
                dm = {}
                dn = {}
                for i in range(nd):
                    if (mask >> i) & 1:
                        dm[d_keys[i]] = d[d_keys[i]]
                    else:
                        dn[d_keys[i]] = d[d_keys[i]]
                g_dn = dict(g)
                g_dn.update(dn)
                s1 = check_canon_at(sigma, g_dn, o, dm, fun, fun_ty)
                if s1 is None:
                    continue
                g_dm = dict(g)
                g_dm.update(dm)
                s2 = check_canon_up(sigma, g_dm, o, dn, arg, a_ty)
                if s2 is not None:
                    return 1 + s1 + s2
            return None
    return None


def infer_atomic_type(sigma, g, o, d, term):
    tag = term[0]
    if tag == "con":
        return sigma.get(term[1])
    if tag == "var":
        x = term[1]
        if x in g:
            return g[x]
        if x in d:
            return d[x]
        return None
    if tag == "app":
        k, fun = term[1], term[2]
        ft = infer_atomic_type(sigma, g, o, d, fun)
        if ft is not None and ft[0] == "arr" and ft[1] == k:
            return ft[3]
    return None


def check_canon_up(sigma, g, o, d, term, ty):
    """Verify G; O; D |- term ↑ ty (canonical judgment, Fig. fig:canon)."""
    assert not (set(g) & set(o)) and not (set(g) & set(d)) and not (set(o) & set(d))
    if ty[0] == "atom":
        s = check_canon_at(sigma, g, o, d, term, ty)
        return (1 + s) if s is not None else None
    k, a_ty, b_ty = ty[1], ty[2], ty[3]
    if term[0] != "lam" or term[1] != k or term[3] != a_ty:
        return None
    x, body = term[2], term[4]
    assert x not in g and x not in o and x not in d
    if k == "u":
        g2 = dict(g)
        g2[x] = a_ty
        s = check_canon_up(sigma, g2, o, d, body, b_ty)
        return (1 + s) if s is not None else None
    if k == "0":
        o2 = dict(o)
        o2[x] = a_ty
        s = check_canon_up(sigma, g, o2, d, body, b_ty)
        return (1 + s) if s is not None else None
    if k == "1":
        d2 = dict(d)
        d2[x] = a_ty
        s = check_canon_up(sigma, g, o, d2, body, b_ty)
        return (1 + s) if s is not None else None
    return None


# ---- Dickson-pruned backward proof search ----

def dominates(s1, s2):
    """Return True iff s1 <= s2 in the Dickson order:
    equal (G_set, O_set, goal_ty, supp(D_mset)) and D1[t] <= D2[t] for all t.
    """
    g1, o1, d1, a1 = s1
    g2, o2, d2, a2 = s2
    if g1 != g2 or o1 != o2 or a1 != a2:
        return False
    if len(d1) != len(d2):
        return False
    for idx in range(len(d1)):
        v1 = d1[idx]
        v2 = d2[idx]
        if (v1 == 0) != (v2 == 0):
            return False
        if v1 > v2:
            return False
    return True


def gen_multiset_splits(rem_vec, k_parts):
    """Return list of all tuples of k_parts nonneg int vectors summing to rem_vec."""
    if k_parts == 0:
        return [()] if all(x == 0 for x in rem_vec) else []
    if k_parts == 1:
        return [(rem_vec,)]
    dim = len(rem_vec)
    nz = [i for i in range(dim) if rem_vec[i] > 0]
    firsts = []
    def rec(pos, chosen, leftover):
        if pos == len(nz):
            firsts.append((tuple(chosen), tuple(leftover)))
            return
        idx = nz[pos]
        for c in range(rem_vec[idx] + 1):
            chosen[idx] = c
            leftover[idx] = rem_vec[idx] - c
            rec(pos + 1, chosen, leftover)
        chosen[idx] = 0
        leftover[idx] = rem_vec[idx]
    rec(0, [0] * dim, list(rem_vec))
    out = []
    for first, rest in firsts:
        for tail in gen_multiset_splits(rest, k_parts - 1):
            out.append((first,) + tail)
    return out


def strict_inhabit(sigma, g_list, o_list, d_list, goal_ty, max_nodes=20000):
    """Decide whether G; O; D |- ? ↑ goal_ty is inhabited in Momigliano-Pfenning
    strict lambda-calculus via Dickson-pruned backward proof search.

    Returns (inhabited_bool, witness_term_or_None, stats_dict).
    """
    all_t = subformula_types(
        list(sigma.values()) + list(g_list) + list(o_list) + list(d_list) + [goal_ty]
    )
    t_idx = {t: i for i, t in enumerate(all_t)}
    dim = len(all_t)

    # Initial abstract state
    g0 = frozenset(t_idx[t] for t in g_list)
    o0 = frozenset(t_idx[t] for t in o_list)
    d0 = [0] * dim
    for t in d_list:
        d0[t_idx[t]] += 1
    d0 = tuple(d0)
    a0 = t_idx[goal_ty]

    stats = {"nodes": 0, "pruned": 0, "max_depth": 0}
    counter = [0]

    # Map sigma constants by result atom
    sigma_by_res = {}
    for c_name, c_ty in sorted(sigma.items()):
        args, base = decompose_type(c_ty)
        sigma_by_res.setdefault(t_idx[base], []).append((c_name, c_ty, args))

    def fresh_var(prefix):
        counter[0] += 1
        return f"{prefix}_{counter[0]}"

    def solve(state, ancestors, g_vars, o_vars, d_vars, depth):
        """ancestors: tuple of ancestor abstract states.
        g_vars: dict ty_idx -> var_name (one canonical representative per type in G).
        o_vars: dict ty_idx -> var_name.
        d_vars: dict ty_idx -> tuple of var_names (matching multiplicity vector d).
        Returns concrete canonical term if inhabited, else None.
        """
        stats["nodes"] += 1
        assert stats["nodes"] <= max_nodes, "search budget exceeded"
        if depth > stats["max_depth"]:
            stats["max_depth"] = depth
        for anc in ancestors:
            if dominates(anc, state):
                stats["pruned"] += 1
                return None

        g_set, o_set, d_vec, a_id = state
        ty = all_t[a_id]
        next_anc = ancestors + (state,)

        if ty[0] == "arr":
            k, dom_ty, cod_ty = ty[1], ty[2], ty[3]
            dom_id = t_idx[dom_ty]
            cod_id = t_idx[cod_ty]
            x = fresh_var("x")
            if k == "u":
                if dom_id in g_set:
                    # Deduplicate into existing representative (C^u / W^u equivalence)
                    sub = solve((g_set, o_set, d_vec, cod_id), next_anc, g_vars, o_vars, d_vars, depth + 1)
                    if sub is None:
                        return None
                    return ("lam", "u", x, dom_ty, sub)
                g2_vars = dict(g_vars)
                g2_vars[dom_id] = x
                sub = solve((g_set | {dom_id}, o_set, d_vec, cod_id), next_anc, g2_vars, o_vars, d_vars, depth + 1)
                if sub is None:
                    return None
                return ("lam", "u", x, dom_ty, sub)
            if k == "0":
                if dom_id in o_set:
                    sub = solve((g_set, o_set, d_vec, cod_id), next_anc, g_vars, o_vars, d_vars, depth + 1)
                    if sub is None:
                        return None
                    return ("lam", "0", x, dom_ty, sub)
                o2_vars = dict(o_vars)
                o2_vars[dom_id] = x
                sub = solve((g_set, o_set | {dom_id}, d_vec, cod_id), next_anc, g_vars, o2_vars, d_vars, depth + 1)
                if sub is None:
                    return None
                return ("lam", "0", x, dom_ty, sub)
            # k == "1"
            d2 = list(d_vec)
            d2[dom_id] += 1
            d2_vars = dict(d_vars)
            d2_vars[dom_id] = d2_vars.get(dom_id, ()) + (x,)
            sub = solve((g_set, o_set, tuple(d2), cod_id), next_anc, g_vars, o_vars, d2_vars, depth + 1)
            if sub is None:
                return None
            return ("lam", "1", x, dom_ty, sub)

        # Atomic goal: Spine Rule!
        # Collect candidate heads: (kind, head_term, head_ty_id, rem_d_vec, rem_d_vars)
        candidates = []
        # 1. Constants in Sigma
        for c_name, c_ty, args in sigma_by_res.get(a_id, []):
            candidates.append(("con", ("con", c_name), args, d_vec, d_vars))
        # 2. Unrestricted variables in G
        for gid in sorted(g_set):
            g_ty = all_t[gid]
            args, base = decompose_type(g_ty)
            if t_idx[base] == a_id:
                candidates.append(("g", ("var", g_vars[gid]), args, d_vec, d_vars))
        # 3. Strict variables in D
        for did in range(dim):
            if d_vec[did] > 0:
                d_ty = all_t[did]
                args, base = decompose_type(d_ty)
                if t_idx[base] == a_id:
                    hv = d_vars[did][0]
                    rem_d = list(d_vec)
                    rem_d[did] -= 1
                    rem_dv = dict(d_vars)
                    rem_dv[did] = d_vars[did][1:]
                    candidates.append(("d", ("var", hv), args, tuple(rem_d), rem_dv))

        d_supp_set = frozenset(i for i in range(dim) if d_vec[i] > 0)
        gd_set = g_set | d_supp_set
        god_set = gd_set | o_set

        # Build representative maps for G U D and G U O U D
        def build_rep(base_vars, extra_d_vars):
            rep = dict(base_vars)
            for did, vtup in extra_d_vars.items():
                if vtup and did not in rep:
                    rep[did] = vtup[0]
            return rep

        for hkind, hterm, args, rem_d, rem_dv in candidates:
            strict_pos = [i for i, (k, _) in enumerate(args) if k == "1"]
            if not strict_pos:
                if any(x > 0 for x in rem_d):
                    continue
                # Try all u and 0 arguments
                cur_term = hterm
                ok = True
                for k, arg_ty in args:
                    arg_id = t_idx[arg_ty]
                    if k == "u":
                        rep_gd = build_rep(g_vars, d_vars)
                        arg_t = solve((gd_set, o_set, (0,) * dim, arg_id), next_anc, rep_gd, o_vars, {}, depth + 1)
                    else:  # k == "0"
                        rep_god = build_rep(dict(list(g_vars.items()) + [(tid, vn) for tid, vn in o_vars.items() if tid not in g_vars]), d_vars)
                        arg_t = solve((god_set, frozenset(), (0,) * dim, arg_id), next_anc, rep_god, {}, {}, depth + 1)
                    if arg_t is None:
                        ok = False
                        break
                    cur_term = ("app", k, cur_term, arg_t)
                if ok:
                    return cur_term
                continue

            # Partition rem_d across strict_pos
            for split in gen_multiset_splits(rem_d, len(strict_pos)):
                # Slice rem_dv according to split
                arg_dv_list = []
                offsets = [0] * dim
                for svec in split:
                    adv = {}
                    for i in range(dim):
                        cnt = svec[i]
                        if cnt > 0:
                            adv[i] = rem_dv[i][offsets[i]:offsets[i] + cnt]
                            offsets[i] += cnt
                    arg_dv_list.append(adv)
                # Solve each argument
                s_idx_map = {pos: j for j, pos in enumerate(strict_pos)}
                cur_term = hterm
                ok = True
                for i, (k, arg_ty) in enumerate(args):
                    arg_id = t_idx[arg_ty]
                    if k == "u":
                        rep_gd = build_rep(g_vars, d_vars)
                        arg_t = solve((gd_set, o_set, (0,) * dim, arg_id), next_anc, rep_gd, o_vars, {}, depth + 1)
                    elif k == "0":
                        rep_god = build_rep(dict(list(g_vars.items()) + [(tid, vn) for tid, vn in o_vars.items() if tid not in g_vars]), d_vars)
                        arg_t = solve((god_set, frozenset(), (0,) * dim, arg_id), next_anc, rep_god, {}, {}, depth + 1)
                    else:
                        j = s_idx_map[i]
                        d_j = split[j]
                        dv_j = arg_dv_list[j]
                        # Compute D \ D_j (including head if hkind == "d")
                        other_dv = {}
                        for tid in range(dim):
                            parts = []
                            if hkind == "d" and hterm[1] in d_vars.get(tid, ()):
                                parts.append(hterm[1])
                            used = set(dv_j.get(tid, ()))
                            for vname in rem_dv.get(tid, ()):
                                if vname not in used:
                                    parts.append(vname)
                            if parts:
                                other_dv[tid] = tuple(parts)
                        other_set = g_set | frozenset(other_dv.keys())
                        rep_other = build_rep(g_vars, other_dv)
                        arg_t = solve((other_set, o_set, d_j, arg_id), next_anc, rep_other, o_vars, dv_j, depth + 1)
                    if arg_t is None:
                        ok = False
                        break
                    cur_term = ("app", k, cur_term, arg_t)
                if ok:
                    return cur_term
        return None

    g_init = {t_idx[t]: fresh_var("g") for t in sorted(set(g_list), key=str)}
    o_init = {t_idx[t]: fresh_var("o") for t in sorted(set(o_list), key=str)}
    d_init = {}
    for t in d_list:
        tid = t_idx[t]
        d_init[tid] = d_init.get(tid, ()) + (fresh_var("d"),)

    term = solve((g0, o0, d0, a0), (), g_init, o_init, d_init, 0)
    # Reconstruct full initial concrete dicts for check_canon_up!
    g_check = {v: all_t[tid] for tid, v in g_init.items()}
    o_check = {v: all_t[tid] for tid, v in o_init.items()}
    d_check = {}
    for tid, vtup in d_init.items():
        for v in vtup:
            d_check[v] = all_t[tid]
    if term is not None:
        sz = check_canon_up(sigma, g_check, o_check, d_check, term, goal_ty)
        assert sz is not None, f"Witness failed check_canon_up: {term}"
    return (term is not None), term, stats


def unpruned_inhabit(sigma, g_list, o_list, d_list, goal_ty, max_depth=6, max_nodes=4000):
    """Bounded-depth, unpruned concrete Spine-Rule search (no Dickson pruning or abstraction).
    Returns ("SAT", term), ("UNSAT", None), or ("CUTOFF", None).
    """
    counter = [0]
    nodes = [0]
    cutoff_hit = [False]

    def fresh(prefix):
        counter[0] += 1
        return f"{prefix}_{counter[0]}"

    def search_up(g, o, d, ty, depth):
        nodes[0] += 1
        if depth > max_depth or nodes[0] > max_nodes:
            cutoff_hit[0] = True
            return None
        if ty[0] == "arr":
            k, dom_ty, cod_ty = ty[1], ty[2], ty[3]
            x = fresh("u")
            g2, o2, d2 = dict(g), dict(o), dict(d)
            if k == "u":
                g2[x] = dom_ty
            elif k == "0":
                o2[x] = dom_ty
            else:
                d2[x] = dom_ty
            body = search_up(g2, o2, d2, cod_ty, depth + 1)
            return ("lam", k, x, dom_ty, body) if body is not None else None
        # Atomic goal: try every head in sigma, g, d (concrete Spine Rule, no pruning)
        d_keys = sorted(d.keys())
        heads = []
        for c_name, c_ty in sorted(sigma.items()):
            heads.append((("con", c_name), c_ty, None))
        for x in sorted(g.keys()):
            heads.append((("var", x), g[x], None))
        for x in d_keys:
            heads.append((("var", x), d[x], x))
        for hterm, hty, strict_h in heads:
            args, base = decompose_type(hty)
            if base != ty:
                continue
            rem_keys = [k_ for k_ in d_keys if k_ != strict_h]
            strict_pos = [i for i, (k_, _) in enumerate(args) if k_ == "1"]
            if not strict_pos:
                if rem_keys:
                    continue
                splits = [[]]
            else:
                splits = []
                def gen_part(idx, buckets):
                    if idx == len(rem_keys):
                        splits.append([list(bk) for bk in buckets])
                        return
                    for b_i in range(len(strict_pos)):
                        buckets[b_i].append(rem_keys[idx])
                        gen_part(idx + 1, buckets)
                        buckets[b_i].pop()
                gen_part(0, [[] for _ in strict_pos])
            s_map = {pos: j for j, pos in enumerate(strict_pos)}
            for sp in splits:
                cur = hterm
                ok = True
                for i, (k_, arg_ty) in enumerate(args):
                    if k_ == "u":
                        gd = dict(g)
                        gd.update(d)
                        at = search_up(gd, o, {}, arg_ty, depth + 1)
                    elif k_ == "0":
                        god = dict(g)
                        god.update(o)
                        god.update(d)
                        at = search_up(god, {}, {}, arg_ty, depth + 1)
                    else:
                        dj_keys = set(sp[s_map[i]])
                        dj = {xk: d[xk] for xk in sp[s_map[i]]}
                        g_rest = dict(g)
                        for xk in d_keys:
                            if xk not in dj_keys:
                                g_rest[xk] = d[xk]
                        at = search_up(g_rest, o, dj, arg_ty, depth + 1)
                    if at is None:
                        ok = False
                        break
                    cur = ("app", k_, cur, at)
                if ok:
                    return cur
        return None

    g0 = {fresh("ug"): t for t in g_list}
    o0 = {fresh("uo"): t for t in o_list}
    d0 = {fresh("ud"): t for t in d_list}
    res = search_up(g0, o0, d0, goal_ty, 0)
    if res is not None:
        assert check_canon_up(sigma, g0, o0, d0, res, goal_ty) is not None
        return "SAT", res
    if cutoff_hit[0]:
        return "CUTOFF", None
    return "UNSAT", None


def main():
    nodes, imports = ast_self_audit(__file__)
    a = ATOM("a")
    b = ATOM("b")
    c = ATOM("c")

    # ---- 1. Verify C^{11}, C^{1u}, C^u, C^0, L^0, L^1, W^u, W^0 & Lemma 3 raw-vs-loosened ----
    struct_checks = 0
    # Example A: cross-branch c->^1 E contraction (x1 in M, x2 in N)!
    # . ; . ; {f : a->^1 a->^1 b, x1 : a, x2 : a} |- (f x1^1) x2^1 ↑ b
    t_ab = ARR("1", a, ARR("1", a, b))
    term_cross = ("app", "1", ("app", "1", ("var", "f"), ("var", "x1")), ("var", "x2"))
    s_orig = check_canon_up({}, {}, {}, {"f": t_ab, "x1": a, "x2": a}, term_cross, b)
    assert s_orig is not None
    term_cont = subst_var(term_cross, "x2", "x1")
    s_cont = check_canon_up({}, {}, {}, {"f": t_ab, "x1": a}, term_cont, b)
    assert s_cont == s_orig, f"C^11 size mismatch: {s_cont} vs {s_orig}"
    struct_checks += 1

    # Example B: ->^0 E with irrelevant zone release + C^0 + C^{11} + L^1 + C^{1u} + C^u + L^0 + W^u + W^0
    # h : (a->^0 a)->^1 a->^1 a->^1 b rejects term_b because z1 stays in O inside arg 1!
    h_ty = ARR("1", ARR("0", a, a), ARR("1", a, ARR("1", a, b)))
    term_b = (
        "app", "1",
        ("app", "1",
         ("app", "1", ("var", "h"), ("lam", "0", "w", a, ("var", "z1"))),
         ("var", "x1")),
        ("var", "x2"),
    )
    assert check_canon_up({}, {}, {"z1": a, "z2": a}, {"h": h_ty, "x1": a, "x2": a}, term_b, b) is None
    struct_checks += 1
    # Pass h2 : a ->^0 (a ->^1 (a ->^1 b)), so arg 1 is z1 (released from O to G!).
    h2_ty = ARR("0", a, ARR("1", a, ARR("1", a, b)))
    term_b2 = ("app", "1", ("app", "1", ("app", "0", ("var", "h2"), ("var", "z1")), ("var", "x1")), ("var", "x2"))
    sb2_orig = check_canon_up({}, {}, {"z1": a, "z2": a}, {"h2": h2_ty, "x1": a, "x2": a}, term_b2, b)
    assert sb2_orig is not None
    struct_checks += 1
    # C^0: contract z2 into z1
    sb2_c0 = check_canon_up({}, {}, {"z1": a}, {"h2": h2_ty, "x1": a, "x2": a}, subst_var(term_b2, "z2", "z1"), b)
    assert sb2_c0 == sb2_orig
    struct_checks += 1
    # C^{11}: contract x2 into x1
    sb2_c11 = check_canon_up({}, {}, {"z1": a}, {"h2": h2_ty, "x1": a}, subst_var(term_b2, "x2", "x1"), b)
    assert sb2_c11 == sb2_orig
    struct_checks += 1
    # L^1: loosen x2 from D to G (forming exact premise of C^{1u})
    sb2_l1 = check_canon_up({}, {"x2": a}, {"z1": a, "z2": a}, {"h2": h2_ty, "x1": a}, term_b2, b)
    assert sb2_l1 == sb2_orig
    struct_checks += 1
    # C^{1u}: strict x1 absorbs unrestricted x2 (with x2 removed from G -> G = {})
    sb2_c1u = check_canon_up({}, {}, {"z1": a, "z2": a}, {"h2": h2_ty, "x1": a}, subst_var(term_b2, "x2", "x1"), b)
    assert sb2_c1u == sb2_l1
    struct_checks += 1
    # C^u: loosen both x1, x2 into G, then contract x2 into x1 (with x2 removed from G)
    sb2_both_u = check_canon_up({}, {"x1": a, "x2": a}, {"z1": a, "z2": a}, {"h2": h2_ty}, term_b2, b)
    assert sb2_both_u == sb2_orig
    sb2_cu = check_canon_up({}, {"x1": a}, {"z1": a, "z2": a}, {"h2": h2_ty}, subst_var(term_b2, "x2", "x1"), b)
    assert sb2_cu == sb2_both_u
    struct_checks += 1
    # L^0: loosen z1 from O to G
    sb2_l0 = check_canon_up({}, {"z1": a}, {"z2": a}, {"h2": h2_ty, "x1": a, "x2": a}, term_b2, b)
    assert sb2_l0 == sb2_orig
    struct_checks += 1
    # W^u and W^0: weaken with fresh variable
    sb2_wu = check_canon_up({}, {"w_u": c}, {"z1": a, "z2": a}, {"h2": h2_ty, "x1": a, "x2": a}, term_b2, b)
    assert sb2_wu == sb2_orig
    sb2_w0 = check_canon_up({}, {}, {"z1": a, "z2": a, "w_0": c}, {"h2": h2_ty, "x1": a, "x2": a}, term_b2, b)
    assert sb2_w0 == sb2_orig
    struct_checks += 2

    # Example C: C^{11} inside ->^u E where x2 is used in the u-arg and second 1-arg, x1 in the first 1-arg
    hu_ty = ARR("u", a, ARR("1", a, ARR("1", a, b)))
    term_c = ("app", "1", ("app", "1", ("app", "u", ("var", "hu"), ("var", "x2")), ("var", "x1")), ("var", "x2"))
    sc_orig = check_canon_up({}, {}, {}, {"hu": hu_ty, "x1": a, "x2": a}, term_c, b)
    assert sc_orig is not None
    sc_c11 = check_canon_up({}, {}, {}, {"hu": hu_ty, "x1": a}, subst_var(term_c, "x2", "x1"), b)
    assert sc_c11 == sc_orig
    struct_checks += 1
    # Negative check: term_b2 is rejected when its head has type h_ty
    assert check_canon_up({}, {}, {"z1": a, "z2": a}, {"h2": h_ty, "x1": a, "x2": a}, term_b2, b) is None
    struct_checks += 1

    # Example D: Lemma 3 (=>) raw h in Delta_N case -> Loosening^1 preserves exact size
    t_a1b = ARR("1", a, b)
    t_a1b_a = ARR("1", t_a1b, a)
    arg_l3 = ("app", "1", ("var", "f"), ("lam", "1", "x", a, ("app", "1", ("var", "h"), ("var", "x"))))
    term_l3 = ("app", "1", ("var", "h"), arg_l3)
    s_l3_raw_head = check_canon_at({}, {"h": t_a1b, "f": t_a1b_a}, {}, {}, ("var", "h"), t_a1b)
    s_l3_raw_arg = check_canon_up({}, {}, {}, {"h": t_a1b, "f": t_a1b_a}, arg_l3, a)
    s_l3_loosened_arg = check_canon_up({}, {"h": t_a1b}, {}, {"f": t_a1b_a}, arg_l3, a)
    s_l3_total = check_canon_at({}, {}, {}, {"h": t_a1b, "f": t_a1b_a}, term_l3, b)
    assert s_l3_raw_head == 1 and s_l3_raw_arg == s_l3_loosened_arg == 9 and s_l3_total == 11
    struct_checks += 1

    # ---- 2. Full Dickson-pruned inhabitation test suite ----
    cases = [
        # (name, sigma, G, O, D, goal, expected_inhabited)
        ("I-strict", {}, [], [], [], ARR("1", a, a), True),
        ("B-strict", {}, [], [], [], ARR("1", ARR("1", b, c), ARR("1", ARR("1", a, b), ARR("1", a, c))), True),
        ("C-strict", {}, [], [], [], ARR("1", ARR("1", a, ARR("1", b, c)), ARR("1", b, ARR("1", a, c))), True),
        ("W-strict", {}, [], [], [], ARR("1", ARR("1", a, ARR("1", a, b)), ARR("1", a, b)), True),
        ("K-strict-UNINHAB", {}, [], [], [], ARR("1", a, ARR("1", b, a)), False),
        ("K-inv-INHAB", {}, [], [], [], ARR("1", a, ARR("0", b, a)), True),
        ("K-und-INHAB", {}, [], [], [], ARR("1", a, ARR("u", b, a)), True),
        ("Peirce-strict-UNINHAB", {}, [], [], [], ARR("1", ARR("1", ARR("1", a, b), a), a), False),
        ("Peirce-und-UNINHAB", {}, [], [], [], ARR("u", ARR("u", ARR("u", a, b), a), a), False),
        ("S-strict-INHAB", {}, [], [], [],
         ARR("1", ARR("1", a, ARR("1", b, c)), ARR("1", ARR("1", a, b), ARR("1", a, c))), True),
        ("multiplicity-block-1", {}, [], [], [a], ARR("1", a, a), False),
        ("multiplicity-block-2", {}, [], [], [a, a], ARR("1", a, a), False),
        ("multiplicity-ok-W", {}, [], [], [t_ab, a], b, True),
        ("multiplicity-ok-3", {}, [], [], [t_ab, a, a], b, True),
        ("irrel-isolated-from-strict", {}, [], [a], [ARR("1", a, b)], b, False),
        ("irrel-released-by-0", {}, [], [a], [ARR("0", a, b)], b, True),
        ("irrel-never-self-id", {}, [], [a], [], a, False),
        ("irrel-released-deep", {}, [], [a], [ARR("0", a, ARR("1", b, c)), b], c, True),
        ("und-ignores-strict-in-arg", {}, [a], [], [b], ARR("u", a, b), True),
        ("und-strict-in-head", {}, [], [], [ARR("u", a, b)], ARR("u", a, b), True),
        ("id-higher-strict", {}, [], [], [], ARR("1", ARR("1", ARR("1", a, a), a), a), True),
        ("id-higher-bad", {}, [], [], [], ARR("1", ARR("1", ARR("1", a, b), a), b), False),
        ("unused-strict-in-u-arg", {}, [], [], [a], ARR("1", ARR("u", a, b), b), False),
        ("used-strict-in-1-and-u", {}, [], [], [a], ARR("1", ARR("u", a, ARR("1", a, b)), b), True),
        ("sigma-loop-unsat-1", {"c": ARR("1", a, a)}, [], [], [], a, False),
        ("sigma-loop-unsat-2", {"c": ARR("1", ARR("1", a, a), a)}, [], [], [], b, False),
        ("sigma-loop-sat-1", {"c": ARR("1", ARR("1", a, a), a)}, [], [], [], a, True),
        # Trigger real Dickson pruning (pumping strict copies of `a`!)
        ("dickson-pump-sat", {"f": ARR("1", ARR("1", a, a), b), "g": ARR("1", a, ARR("1", a, a))}, [], [], [a], b, True),
        ("dickson-pump-unsat-2", {"f": ARR("1", ARR("1", a, b), a), "g": ARR("1", a, ARR("1", b, a))}, [], [], [a], c, False),
        ("unused-strict-in-u-arg-2", {}, [ARR("u", a, b)], [], [a], b, False),
        ("dickson-pump-strict-cycle",
         {"f": ARR("1", ARR("1", a, a), b), "k": ARR("1", b, b)}, [], [], [a], c, False),
        ("dickson-pump-real",
         {"h": ARR("1", ARR("1", a, b), b)}, [], [], [a], c, False),
        ("dickson-pump-real-2",
         {"h": ARR("1", ARR("1", a, ARR("1", a, b)), b)}, [], [], [a], c, False),
        ("dickson-pump-real-3",
         {"p": ARR("1", ARR("1", a, b), a)}, [], [], [a], b, False),
    ]

    total_nodes = 0
    total_pruned = 0
    inhabited_cnt = 0
    for name, sig, g_l, o_l, d_l, goal, exp in cases:
        got, term, st = strict_inhabit(sig, g_l, o_l, d_l, goal, max_nodes=50000)
        total_nodes += st["nodes"]
        total_pruned += st["pruned"]
        if got:
            inhabited_cnt += 1
        assert got == exp, f"Case {name}: got {got}, exp {exp}, term={term}, stats={st}"

    # Verify that Dickson pruning genuinely fired on pumping instances!
    assert total_pruned > 0, f"Expected Dickson pruning to fire, got {total_pruned}"

    # Verify a pure pumping case where |D| actually strictly grows along a path and gets pruned!
    pump_got, _, pump_st = strict_inhabit(
        {"p": ARR("1", ARR("1", a, ARR("1", a, b)), b)}, [], [], [a], b, max_nodes=50000
    )
    assert pump_got is False and pump_st["pruned"] > 0
    # Also an uninhabited pumping case where |D| grows from 1 -> 2 -> ... and Dickson prunes!
    pump2_got, _, pump2_st = strict_inhabit(
        {"p": ARR("1", ARR("1", a, ARR("1", a, b)), b), "r": ARR("1", b, b)}, [], [], [a, a], b, max_nodes=50000
    )
    assert pump2_got is False and pump2_st["pruned"] > 0
    # And an inhabited case where p takes a ->^1 a ->^1 a (with base q : a ->^1 b)!
    pump3_got, _, pump3_st = strict_inhabit(
        {"p": ARR("1", ARR("1", a, ARR("1", a, a)), a), "q": ARR("1", a, b)}, [], [], [a], b, max_nodes=50000
    )
    assert pump3_got is True

    # ---- 3. Cross-check against bounded-depth unpruned search on small suite cases ----
    xc_sat = 0
    xc_unsat = 0
    xc_cutoff = 0
    for name, sig, g_l, o_l, d_l, goal, exp in cases:
        if len(sig) + len(g_l) + len(o_l) + len(d_l) <= 4:
            status, _ = unpruned_inhabit(sig, g_l, o_l, d_l, goal, max_depth=6, max_nodes=4000)
            if status == "SAT":
                assert exp is True, f"Unpruned SAT disagreed with {name}"
                xc_sat += 1
            elif status == "UNSAT":
                assert exp is False, f"Unpruned UNSAT disagreed with {name}"
                xc_unsat += 1
            else:
                xc_cutoff += 1
    assert xc_sat > 0 and xc_unsat > 0

    print(
        f"AST_SELF_AUDIT=PASS nodes={nodes} imports={imports} | "
        f"STRUCT_CHECKS={struct_checks} | CASES={len(cases)} INHAB={inhabited_cnt} "
        f"SEARCH_NODES={total_nodes} PRUNED={total_pruned} "
        f"PUMP=(p1_pruned:{pump_st['pruned']},p2_pruned:{pump2_st['pruned']},p3_nodes:{pump3_st['nodes']}) | "
        f"UNPRUNED_XCHECK=(sat:{xc_sat},unsat:{xc_unsat},cutoff:{xc_cutoff}) | "
        f"ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
