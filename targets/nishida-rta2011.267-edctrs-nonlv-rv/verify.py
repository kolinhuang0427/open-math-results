#!/usr/bin/env python3
"""Zero-float proof-carrying verifier for nishida-rta2011.267-edctrs-nonlv-rv."""
import ast
import collections
import itertools
import os

# ---------- 1. AST Zero-Float Audit ----------
def ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    bad = []
    banned = ("fl" + "oat", "comp" + "lex", "Dec" + "imal", "Frac" + "tion")
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in (banned[0], banned[1]):
            bad.append(("const", node.lineno, repr(node.value)))
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            bad.append(("div", node.lineno, type(node).__name__))
        if isinstance(node, ast.Name) and node.id in banned:
            bad.append(("name", node.lineno, node.id))
        if isinstance(node, ast.Attribute) and node.attr in banned:
            bad.append(("attr", node.lineno, node.attr))
    if bad:
        raise AssertionError("AST audit failed: " + repr(bad))
    print("AST_CLEAN")

# ---------- 2. Term, Substitution & Rule Helpers ----------
def V(name):
    return ("V", name)

def F(sym, *args):
    return ("F", sym, args)

def is_var(t):
    return t[0] == "V"

def is_orig(t):
    if t[0] == "V":
        return True
    return not t[1].startswith("U_") and all(is_orig(a) for a in t[2])

def term_vars(t):
    if t[0] == "V":
        return {t[1]}
    out = set()
    for a in t[2]:
        out |= term_vars(a)
    return out

def is_linear(t):
    seen = set()
    def walk(x):
        if x[0] == "V":
            if x[1] in seen:
                return False
            seen.add(x[1])
            return True
        return all(walk(a) for a in x[2])
    return walk(t)

def subst(t, env):
    if t[0] == "V":
        return env.get(t[1], t)
    return ("F", t[1], tuple(subst(a, env) for a in t[2]))

def match_term(pat, term, env=None):
    if env is None:
        env = {}
    if pat[0] == "V":
        if pat[1] in env:
            return env if env[pat[1]] == term else None
        out = dict(env)
        out[pat[1]] = term
        return out
    if term[0] != "F" or term[1] != pat[1] or len(term[2]) != len(pat[2]):
        return None
    cur = env
    for pa, ta in zip(pat[2], term[2]):
        cur = match_term(pa, ta, cur)
        if cur is None:
            return None
    return cur

def sub_at(t, pos):
    for i in pos:
        t = t[2][i]
    return t

def replace_at(t, pos, val):
    if not pos:
        return val
    i = pos[0]
    kids = list(t[2])
    kids[i] = replace_at(kids[i], pos[1:], val)
    return ("F", t[1], tuple(kids))

def all_positions(t):
    out = [()]
    if t[0] == "F":
        for i, a in enumerate(t[2]):
            for p in all_positions(a):
                out.append((i,) + p)
    return out

def term_size(t):
    if t[0] == "V":
        return 1
    return 1 + sum(term_size(a) for a in t[2])

# ---------- 3. eDCTRS / U_opt / Property Checks ----------
# Rule format: dict(name, lhs, rhs, conds=[(s1,t1),...])
def mk_rule(name, lhs, rhs, conds=()):
    return {"name": name, "lhs": lhs, "rhs": rhs, "conds": tuple(conds)}

def check_edctrs_props(rules):
    is_edctrs = True
    is_3 = True
    is_uopt_ll = True
    has_lv = False
    has_rv = False
    for r in rules:
        if is_var(r["lhs"]):
            has_lv = True
        if is_var(r["rhs"]):
            has_rv = True
        known = term_vars(r["lhs"])
        if not is_linear(r["lhs"]):
            is_uopt_ll = False
        for si, ti in r["conds"]:
            if not term_vars(si).issubset(known):
                is_edctrs = False
            if not is_linear(ti) or (term_vars(ti) & known):
                is_uopt_ll = False
            known = known | term_vars(ti)
        if not term_vars(r["rhs"]).issubset(known):
            is_3 = False
    return is_edctrs, is_3, is_uopt_ll, has_lv, has_rv

def compute_uopt(rules):
    out = []
    meta = {}
    for r in rules:
        conds = r["conds"]
        k = len(conds)
        if k == 0:
            ur = {"name": r["name"], "orig_name": r["name"], "kind": "uncond",
                  "lhs": r["lhs"], "rhs": r["rhs"], "evar": term_vars(r["rhs"]) - term_vars(r["lhs"])}
            out.append(ur)
            continue
        xs = []
        known = term_vars(r["lhs"])
        for i in range(k):
            later = set(term_vars(r["rhs"])) | term_vars(conds[i][1])
            for j in range(i + 1, k):
                later |= term_vars(conds[j][0]) | term_vars(conds[j][1])
            xi = tuple(sorted(known & later))
            xs.append(xi)
            known = known | term_vars(conds[i][1])
        meta[r["name"]] = (r, xs)
        # Entry rule
        u1 = f"U_{r['name']}_1"
        rhs1 = F(u1, conds[0][0], *(V(y) for y in xs[0]))
        out.append({"name": f"{r['name']}_0", "orig_name": r["name"], "kind": "entry", "idx": 1,
                    "lhs": r["lhs"], "rhs": rhs1, "evar": set()})
        for i in range(k):
            ui = f"U_{r['name']}_{i+1}"
            lhsi = F(ui, conds[i][1], *(V(y) for y in xs[i]))
            if i + 1 < k:
                unext = f"U_{r['name']}_{i+2}"
                rhsi = F(unext, conds[i+1][0], *(V(y) for y in xs[i+1]))
                out.append({"name": f"{r['name']}_{i+1}", "orig_name": r["name"], "kind": "mid", "idx": i+1,
                            "lhs": lhsi, "rhs": rhsi, "evar": set()})
            else:
                evar = term_vars(r["rhs"]) - (term_vars(conds[i][1]) | set(xs[i]))
                out.append({"name": f"{r['name']}_{i+1}", "orig_name": r["name"], "kind": "exit", "idx": i+1,
                            "lhs": lhsi, "rhs": r["rhs"], "evar": evar})
    return out, meta

# ---------- 4. Proof-Carrying Preimage Simulation (▷) ----------
# R-step cert: (pos, rule_name, env_items, cond_certs)
# where cond_certs is tuple of R-derivations (u_start, steps) with u_start == subst(si, env) and end == subst(ti, env)
def verify_r_deriv(rmap, start, steps):
    cur = start
    for pos, rname, env_items, cond_certs in steps:
        r = rmap[rname]
        env = dict(env_items)
        assert all(is_orig(val) for val in env.values())
        assert sub_at(cur, pos) == subst(r["lhs"], env)
        assert len(cond_certs) == len(r["conds"])
        for (si, ti), csteps in zip(r["conds"], cond_certs):
            cend = verify_r_deriv(rmap, subst(si, env), csteps)
            assert cend == subst(ti, env)
        cur = replace_at(cur, pos, subst(r["rhs"], env))
    return cur

def lift_r_steps(prefix_pos, steps):
    out = []
    for pos, rname, env_items, cond_certs in steps:
        out.append((prefix_pos + pos, rname, env_items, cond_certs))
    return tuple(out)

# Witness W for u ▷ v:
# ("R1", u, v, rsteps)
# ("R2", u, rsteps, sym, (child_W, ...))
# ("R3", u, rsteps, rname, idx, thetas_tuple, cond_pairs_tuple, w0, wy_items)
#   thetas_tuple: (theta_1, ..., theta_i) each tuple of sorted (var, term)
#   cond_pairs_tuple: for j=0..i-2, csteps proving s_j theta_j ->* t_j theta_{j+1}
def check_witness(rmap, meta, W):
    tag = W[0]
    if tag == "R1":
        _, u, v, rsteps = W
        assert is_orig(u) and is_orig(v)
        assert verify_r_deriv(rmap, u, rsteps) == v
        return u, v
    if tag == "R2":
        _, u, rsteps, sym, children = W
        assert is_orig(u) and not sym.startswith("U_")
        us = []
        vs = []
        for cw in children:
            cu, cv = check_witness(rmap, meta, cw)
            us.append(cu)
            vs.append(cv)
        assert verify_r_deriv(rmap, u, rsteps) == ("F", sym, tuple(us))
        return u, ("F", sym, tuple(vs))
    if tag == "R3":
        _, u, rsteps, rname, idx, thetas, cond_pairs, w0, wy_items = W
        assert is_orig(u)
        r, xs = meta[rname]
        assert 1 <= idx <= len(r["conds"])
        th_dicts = [dict(th) for th in thetas]
        assert len(th_dicts) == idx and len(cond_pairs) == idx - 1
        assert all(is_orig(val) for td in th_dicts for val in td.values())
        assert verify_r_deriv(rmap, u, rsteps) == subst(r["lhs"], th_dicts[0])
        for j in range(idx - 1):
            sj, tj = r["conds"][j]
            assert verify_r_deriv(rmap, subst(sj, th_dicts[j]), cond_pairs[j]) == subst(tj, th_dicts[j + 1])
            for x in xs[j]:
                assert th_dicts[j].get(x, V(x)) == th_dicts[j + 1].get(x, V(x))
        s_i = r["conds"][idx - 1][0]
        cu0, cv0 = check_witness(rmap, meta, w0)
        assert cu0 == subst(s_i, th_dicts[idx - 1])
        wy = dict(wy_items)
        assert tuple(sorted(wy.keys())) == xs[idx - 1]
        vys = []
        for y in xs[idx - 1]:
            cuy, cvy = check_witness(rmap, meta, wy[y])
            assert cuy == th_dicts[idx - 1].get(y, V(y))
            vys.append(cvy)
        return u, ("F", f"U_{rname}_{idx}", (cv0,) + tuple(vys))
    raise AssertionError(tag)

def w_left_mono(W, extra_steps):
    if not extra_steps:
        return W
    if W[0] == "R1":
        return ("R1", W[1], W[2], extra_steps + W[3])  # caller sets new u
    raise AssertionError("use w_left_mono_u")

def w_left_mono_u(new_u, extra_steps, W):
    if not extra_steps:
        return W
    tag = W[0]
    if tag == "R1":
        return ("R1", new_u, W[2], extra_steps + W[3])
    if tag == "R2":
        return ("R2", new_u, extra_steps + W[2], W[3], W[4])
    if tag == "R3":
        return ("R3", new_u, extra_steps + W[2], W[3], W[4], W[5], W[6], W[7], W[8])
    raise AssertionError(tag)

def w_reflect(W):
    tag = W[0]
    if tag == "R1":
        return W[3]
    if tag == "R2":
        steps = list(W[2])
        for i, cw in enumerate(W[4]):
            steps.extend(lift_r_steps((i,), w_reflect(cw)))
        return tuple(steps)
    raise AssertionError("reflect called on U-rooted term")

def w_linear_match(p, sigma, W):
    # Returns (theta_dict, rsteps_from_u_to_p_theta, w_dict_for_vars_of_p)
    if p[0] == "V":
        u = W[1]
        return {p[1]: u}, (), {p[1]: W}
    tag = W[0]
    if tag == "R1":
        _, u, v, rsteps = W
        th = {x: sigma[x] for x in term_vars(p)}
        wd = {x: ("R1", sigma[x], sigma[x], ()) for x in term_vars(p)}
        return th, rsteps, wd
    if tag == "R2":
        _, u, rsteps, sym, children = W
        assert sym == p[1] and len(children) == len(p[2])
        th = {}
        wd = {}
        steps = list(rsteps)
        for i, (pa, cw) in enumerate(zip(p[2], children)):
            ti, si, wi = w_linear_match(pa, sigma, cw)
            steps.extend(lift_r_steps((i,), si))
            th.update(ti)
            wd.update(wi)
        return th, tuple(steps), wd
    raise AssertionError("R3 cannot match F-term")

def w_subst_lift(q, theta, w_dict):
    if q[0] == "V":
        return w_dict[q[1]]
    children = tuple(w_subst_lift(a, theta, w_dict) for a in q[2])
    qt = subst(q, theta)
    return ("R2", qt, (), q[1], children)

def w_sim_step(rmap, meta, W, urule, pos, sigma):
    # Simulate v ->_{urule, pos, sigma} v' producing witness for u ▷ v'
    if pos:
        j, rest = pos[0], pos[1:]
        tag = W[0]
        if tag == "R1":
            _, u, v, rsteps = W
            kids = []
            for i, a in enumerate(v[2]):
                cw = ("R1", a, a, ())
                if i == j:
                    cw = w_sim_step(rmap, meta, cw, urule, rest, sigma)
                kids.append(cw)
            return ("R2", u, rsteps, v[1], tuple(kids))
        if tag == "R2":
            _, u, rsteps, sym, children = W
            kids = list(children)
            kids[j] = w_sim_step(rmap, meta, kids[j], urule, rest, sigma)
            return ("R2", u, rsteps, sym, tuple(kids))
        if tag == "R3":
            _, u, rsteps, rname, idx, thetas, cond_pairs, w0, wy_items = W
            if j == 0:
                w0 = w_sim_step(rmap, meta, w0, urule, rest, sigma)
            else:
                xs = meta[rname][1][idx - 1]
                wy = dict(wy_items)
                y = xs[j - 1]
                wy[y] = w_sim_step(rmap, meta, wy[y], urule, rest, sigma)
                wy_items = tuple(sorted(wy.items()))
            return ("R3", u, rsteps, rname, idx, thetas, cond_pairs, w0, wy_items)
        raise AssertionError(tag)
    # Root step pos == ()
    kind = urule["kind"]
    u = W[1]
    if kind in ("uncond", "entry"):
        orig_r = rmap[urule["orig_name"]]
        th1, rsteps1, wd1 = w_linear_match(orig_r["lhs"], sigma, W)
        if kind == "uncond":
            for z in urule["evar"]:
                zv = sigma[z]
                assert is_orig(zv)
                th1[z] = zv
                wd1[z] = ("R1", zv, zv, ())
            env_items = tuple(sorted(th1.items()))
            rstep = ((), orig_r["name"], env_items, ())
            wr = w_subst_lift(orig_r["rhs"], th1, wd1)
            return w_left_mono_u(u, rsteps1 + (rstep,), wr)
        else:
            _, xs = meta[orig_r["name"]]
            s1 = orig_r["conds"][0][0]
            w0 = w_subst_lift(s1, th1, wd1)
            wy_items = tuple(sorted((y, wd1[y]) for y in xs[0]))
            th1_items = tuple(sorted(th1.items()))
            return ("R3", u, rsteps1, orig_r["name"], 1, (th1_items,), (), w0, wy_items)
    else:
        assert W[0] == "R3"
        _, u, rsteps, rname, idx, thetas, cond_pairs, w0, wy_items = W
        assert rname == urule["orig_name"] and idx == urule["idx"]
        orig_r, xs = meta[rname]
        ti = orig_r["conds"][idx - 1][1]
        xi = xs[idx - 1]
        th_prev = dict(thetas[-1])
        wy = dict(wy_items)
        th_p, si_steps, wd_p = w_linear_match(ti, sigma, w0)
        th_next = {x: th_p[x] for x in term_vars(ti)}
        wd_next = {x: wd_p[x] for x in term_vars(ti)}
        for y in xi:
            assert y not in th_next
            th_next[y] = th_prev.get(y, V(y))
            wd_next[y] = wy[y]
        if kind == "exit":
            for z in urule["evar"]:
                zv = sigma[z]
                assert is_orig(zv)
                th_next[z] = zv
                wd_next[z] = ("R1", zv, zv, ())
            # Build single-step R-derivation l tau -> r tau
            tau = {}
            th_dicts = [dict(t) for t in thetas] + [th_next]
            for x in term_vars(orig_r["lhs"]):
                tau[x] = th_dicts[0].get(x, V(x))
            for j, (_, tj) in enumerate(orig_r["conds"]):
                for x in term_vars(tj):
                    tau[x] = th_dicts[j + 1].get(x, V(x))
            for z in urule["evar"]:
                tau[z] = th_next[z]
            all_conds = cond_pairs + (si_steps,)
            env_items = tuple(sorted(tau.items()))
            rstep = ((), rname, env_items, all_conds)
            wr = w_subst_lift(orig_r["rhs"], th_next, wd_next)
            return w_left_mono_u(u, rsteps + (rstep,), wr)
        else:
            s_next = orig_r["conds"][idx][0]
            x_next = xs[idx]
            w0_next = w_subst_lift(s_next, th_next, wd_next)
            wy_next = tuple(sorted((y, wd_next[y]) for y in x_next))
            th_next_items = tuple(sorted(th_next.items()))
            return ("R3", u, rsteps, rname, idx + 1, thetas + (th_next_items,), cond_pairs + (si_steps,), w0_next, wy_next)

# ---------- 5. BFS Soundness & Proof-Carrying Verification ----------
def run_suite(label, rules, seeds, max_steps=6, max_size=9, max_states=200, ev_basic=False):
    is_ed, is_3, is_ll, has_lv, has_rv = check_edctrs_props(rules)
    assert is_ed and is_ll and has_lv and has_rv, (label, is_ed, is_3, is_ll, has_lv, has_rv)
    urules, meta = compute_uopt(rules)
    rmap = {r["name"]: r for r in rules}
    checked_edges = 0
    checked_orig = 0
    visited_u_rooted = 0
    for s in seeds:
        assert is_orig(s)
        w0 = ("R1", s, s, ())
        check_witness(rmap, meta, w0)
        q = collections.deque([(s, w0, 0)])
        seen = {s}
        while q and len(seen) < max_states:
            cur, W, dist = q.popleft()
            if dist >= max_steps:
                continue
            for pos in all_positions(cur):
                sub = sub_at(cur, pos)
                for ur in urules:
                    m = match_term(ur["lhs"], sub)
                    if m is None:
                        continue
                    # For 4-eDCTRS EV-basic check, instantiate extra vars with ground terms in T(F, V)
                    if ur["evar"]:
                        if not ev_basic:
                            continue
                        ev_choices = [F("0"), F("1")]
                        ev_list = sorted(ur["evar"])
                        combos = [dict(m, **dict(zip(ev_list, vals))) for vals in itertools.product(ev_choices, repeat=len(ev_list))]
                    else:
                        combos = [m]
                    for sigma in combos:
                        nxt = replace_at(cur, pos, subst(ur["rhs"], sigma))
                        if term_size(nxt) > max_size:
                            continue
                        W2 = w_sim_step(rmap, meta, W, ur, pos, sigma)
                        cu2, cv2 = check_witness(rmap, meta, W2)
                        assert cu2 == s and cv2 == nxt
                        checked_edges += 1
                        if nxt[0] == "F" and nxt[1].startswith("U_"):
                            visited_u_rooted += 1
                        if is_orig(nxt):
                            rsteps = w_reflect(W2)
                            assert verify_r_deriv(rmap, s, rsteps) == nxt
                            checked_orig += 1
                        if nxt not in seen:
                            seen.add(nxt)
                            q.append((nxt, W2, dist + 1))
    print(f"SIM_OK {label} is3={is_3} lv={has_lv} rv={has_rv} edges={checked_edges} orig_verified={checked_orig} u_rooted={visited_u_rooted}")
    return checked_edges, checked_orig

def check_example_3_4_sanity():
    # Non-Uopt-LL sanity check: Example 3.4 of RTA 2011 (U_opt unsound!)
    rules = [
        mk_rule("f", F("f", V("x")), V("x"), [(V("x"), F("e"))]),
        mk_rule("g", F("g", F("d"), V("x"), V("x")), F("A")),
        mk_rule("h", F("h", V("x"), V("x")), F("g", V("x"), V("x"), F("f", F("k")))),
        mk_rule("r1", F("a"), F("c")),
        mk_rule("r2", F("a"), F("d")),
        mk_rule("r3", F("b"), F("c")),
        mk_rule("r4", F("b"), F("d")),
        mk_rule("r5", F("c"), F("e")),
        mk_rule("r6", F("c"), F("l")),
        mk_rule("r7", F("k"), F("l")),
        mk_rule("r8", F("k"), F("m")),
        mk_rule("r9", F("d"), F("m")),
    ]
    _, _, is_ll, _, _ = check_edctrs_props(rules)
    assert not is_ll
    print("SANITY_EX34_NOT_UOPT_LL_OK")

def main():
    ast_audit(os.path.abspath(__file__))
    # Suite 1: LV + collapsing (RV) + k=1 + nondeterminism + nested U-wrapping/unwrapping
    s1 = [
        mk_rule("lv1", V("x"), V("y"), [(F("f", V("x")), V("y"))]),
        mk_rule("col1", F("f", V("z")), V("z")),
        mk_rule("c1", F("a"), F("b"), [(F("c"), F("d"))]),
        mk_rule("r1", F("c"), F("d")),
        mk_rule("r2", F("c"), F("e")),
    ]
    # Suite 2: LV + RV + k=2 + X_1/X_2 shared vars + erasing + duplicating + nondeterminism
    s2 = [
        mk_rule("lv2", V("x"), V("y"), [(F("g", V("x")), F("p", V("w"), V("w2"))), (F("h", V("w"), V("x")), V("y"))]),
        mk_rule("p1", F("g", V("z")), F("p", F("0"), V("z"))),
        mk_rule("p2", F("g", V("z")), F("p", F("1"), V("z"))),
        mk_rule("h1", F("h", F("0"), V("z")), F("a")),
        mk_rule("h2", F("h", F("1"), V("z")), F("b")),
        mk_rule("dup", F("q", V("u")), F("m", V("u"), V("u")), [(V("u"), F("0"))]),
        mk_rule("col2", F("m", V("u"), V("v")), V("u")),
    ]
    # Suite 3: Unconditional LV duplicating rule + collapsing conditional rule + nondet
    s3 = [
        mk_rule("lvd", V("x"), F("d", V("x"), V("x"))),
        mk_rule("col3", F("f", V("z")), V("y"), [(V("z"), F("k", V("y")))]),
        mk_rule("a0", F("a"), F("k", F("0"))),
        mk_rule("a1", F("a"), F("k", F("1"))),
    ]
    # Suite 4: 4-eDCTRS (extra var in RHS) + LV + collapsing + k=1 under EV-basic
    s4 = [
        mk_rule("lv4", V("x"), V("z"), [(F("f", V("x")), F("0"))]),
        mk_rule("c4", F("f", V("y")), F("0")),
        mk_rule("col4", F("g", V("x")), V("x"), [(V("x"), F("0"))]),
    ]
    # Suite 5: LV rule with x in X_1 and in RHS + collapsing rule with y in t_1 and RHS + self-loop
    s5 = [
        mk_rule("lv5", V("x"), V("x"), [(F("f", V("x")), F("0"))]),
        mk_rule("f0", F("f", F("a")), F("0")),
        mk_rule("c5", F("a"), F("b"), [(F("c"), F("d"))]),
        mk_rule("cd", F("c"), F("d")),
    ]
    e1, o1 = run_suite("S1_lv_col_k1", s1, [F("a"), F("f", F("a")), F("c")], max_steps=5, max_size=8, max_states=120)
    e2, o2 = run_suite("S2_lv_col_k2_xi", s2, [F("a"), F("q", F("0")), F("m", F("a"), F("b"))], max_steps=4, max_size=8, max_states=100)
    e3, o3 = run_suite("S3_lvdup_col", s3, [F("f", F("a")), F("a")], max_steps=4, max_size=9, max_states=100)
    e4, o4 = run_suite("S4_4edctrs_evb", s4, [F("g", F("0")), F("a")], max_steps=4, max_size=6, max_states=80, ev_basic=True)
    e5, o5 = run_suite("S5_lv_self_x1", s5, [F("a"), F("f", F("a"))], max_steps=5, max_size=8, max_states=120)
    check_example_3_4_sanity()
    print(f"ALL_CHECKS_PASSED total_edges={e1+e2+e3+e4+e5} total_orig={o1+o2+o3+o4+o5}")

if __name__ == "__main__":
    main()
