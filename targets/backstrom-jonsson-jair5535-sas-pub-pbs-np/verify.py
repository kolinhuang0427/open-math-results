r"""Exact pure-integer, zero-float verification of the PSPACE-completeness reduction
for Psat(SAS+-PUB) and Psat(SAS+-PBS) (resolving Backstrom & Jonsson, JAIR 60,
2017, Section 4.3, Corollary 25, pp. 615-616).

Verifies:
1. Strict AST self-audit (imports only ast and sys; zero floats, complex,
   division, modulo, exponentiation, shifts, or bitwise operations).
2. Clock non-adjacency for all 15 allowed-clock subsets R in C_12 (L = 3).
3. Exhaustive BFS of the cyclic OR_t gadget for t = 2, 3, 4 across all 2^t
   truth assignments, including arbitrary initial i-vectors on the all-false
   assignment and explicit (2t + 1)-step completeness plans for every true index.
4. Exhaustive truth-table equivalence of the match, stay, disj_R (R=1..4), and
   copy clause encodings, plus exhaustive BFS of a single match (OR_4 + OR_2)
   verifier inside VERIFY_0 across all 16 combinations of (st, head, tape, m).
5. Full exhaustive BFS of 9 complete L = 3 cyclic SAS+-PUB instances (COPY,
   NOT^3, NNC, NCC, FORCED_ZERO), checking PUB/PBS restrictions, exact clock
   invariant on every reachable state, and exact BFS isomorphism between PUB
   and its dual-rail PBS image on COPY_0, NOT3_1, and FORCED_ZERO.
6. End-to-end DTM -> SAS+-PUB -> SAS+-PBS reduction and verbatim plan execution
   on: (a) 1-, 2-, and 3-bit binary counter DTMs (5, 12, 27 TM steps),
   (b) immediately-accepting DTM (q_0 == q_acc, 1 TM step),
   (c) odd-palindrome LBA on accepting input '101' and rejecting input '100'
       (verifying absorbing q_rej loop across consecutive cycles and exact
       (I1)-(I3) clean-phase invariants).
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    imports = []
    banned_bin = (
        ast.Div, ast.FloorDiv, ast.Mod, ast.Pow,
        ast.LShift, ast.RShift, ast.BitOr, ast.BitXor, ast.BitAnd,
    )
    node_count = 0
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
                if alias.name not in ("ast", "sys"):
                    raise AssertionError("banned import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("banned import-from")
        elif isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("banned float/complex constant")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, banned_bin):
            raise AssertionError("banned binop: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, banned_bin):
            raise AssertionError("banned augassign: " + type(node.op).__name__)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "complex", "eval", "exec", "pow"):
                raise AssertionError("banned call: " + node.func.id)
    return node_count, sorted(set(imports))


def inc_mod(i, m):
    j = i + 1
    return j if j < m else 0


def dec_mod(i, m):
    return i - 1 if i > 0 else m - 1


def all_bit_tuples(k):
    res = [()]
    for _ in range(k):
        nxt = []
        for tup in res:
            nxt.append(tup + (0,))
            nxt.append(tup + (1,))
        res = nxt
    return res


def check_pubs(num_vars, actions, init, goal, run_quadratic_s=False):
    """Exact check of P, U, B, S per Backstrom & Jonsson (2017, p. 601),
    plus strict state-change and no-contradiction checks."""
    if len(init) != num_vars:
        raise AssertionError("init length mismatch")
    for x in init:
        if x not in (0, 1):
            raise AssertionError("non-binary init value")
    for v, x in goal.items():
        if not (0 <= v < num_vars) or x not in (0, 1):
            raise AssertionError("invalid goal literal")
    is_p = True
    seen_eff = set()
    is_u = True
    strict_flip = True
    no_same_pre_eff = True
    prevail_val = {}
    is_s = True
    for name, pre, eff in actions:
        if len(eff) < 1:
            raise AssertionError("empty effect: " + name)
        if len(eff) != 1:
            is_u = False
        for v, x in pre.items():
            if not (0 <= v < num_vars) or x not in (0, 1):
                raise AssertionError("invalid pre literal: " + name)
            if v not in eff:
                if v in prevail_val:
                    if prevail_val[v] != x:
                        is_s = False
                else:
                    prevail_val[v] = x
        flipped_any = False
        for v, x in eff.items():
            if not (0 <= v < num_vars) or x not in (0, 1):
                raise AssertionError("invalid eff literal: " + name)
            if (v, x) in seen_eff:
                is_p = False
            seen_eff.add((v, x))
            if v in pre:
                if pre[v] == x:
                    no_same_pre_eff = False
                else:
                    flipped_any = True
        if not flipped_any:
            strict_flip = False
    if run_quadratic_s:
        is_s_quad = True
        for i in range(len(actions)):
            _, pi, ei = actions[i]
            for j in range(i + 1, len(actions)):
                _, pj, ej = actions[j]
                for v in pi:
                    if v in pj and v not in ei and v not in ej:
                        if pi[v] != pj[v]:
                            is_s_quad = False
        if is_s != is_s_quad:
            raise AssertionError("S-check mismatch")
    if not no_same_pre_eff:
        raise AssertionError("action has pre[v] == eff[v]")
    return is_p, is_u, is_s, strict_flip


def pub_to_pbs(num_vars, actions, init, goal):
    """Exact dual-rail reduction SAS+-PUB -> SAS+-PBS (Backstrom & Nebel 1995 Thm 9)."""
    new_vars = 2 * num_vars
    new_init = []
    for x in init:
        new_init.append(1 - x)
        new_init.append(x)
    new_goal = {}
    for v, x in goal.items():
        new_goal[2 * v + x] = 1
    new_actions = []
    for name, pre, eff in actions:
        npre = {}
        for v, x in pre.items():
            npre[2 * v + x] = 1
        neff = {}
        for v, x in eff.items():
            neff[2 * v + x] = 1
            neff[2 * v + (1 - x)] = 0
        new_actions.append((name, npre, neff))
    return new_vars, new_actions, tuple(new_init), new_goal


def build_cyclic_clause_pub(layer_sizes, clauses_by_layer, forced_zero_by_layer, init_x0, goal_x0_idx):
    """Exact L = 3 (K = 12 clock bits) rotating-layer SAS+-PUB construction."""
    L = 3
    K = 12
    var_names = []

    def add_var(key):
        idx = len(var_names)
        var_names.append(key)
        return idx

    WRITE = [4 * l for l in range(L)]
    VERIFY = [4 * l + 1 for l in range(L)]
    LOCK = [4 * l + 2 for l in range(L)]
    UNDO = [4 * l + 3 for l in range(L)]
    c = [add_var(("c", r)) for r in range(K)]

    def in_clock(allowed):
        return {c[r]: 0 for r in range(K) if r not in allowed}

    x = [[add_var(("x", l, k)) for k in range(layer_sizes[l])] for l in range(L)]

    ivar = {}
    ovar = {}
    for l in range(L):
        lp = inc_mod(l, L)
        for g, cl in enumerate(clauses_by_layer[l]):
            if len(cl) < 2:
                raise AssertionError("clause arity < 2")
            for s, (lam, conj) in enumerate(cl):
                if lam not in (l, lp):
                    raise AssertionError("conjunct layer mismatch")
                for k, val in conj.items():
                    if not (0 <= k < layer_sizes[lam]) or val not in (0, 1):
                        raise AssertionError("invalid conjunct literal")
                ivar[(l, g, s)] = add_var(("i", l, g, s))
                ovar[(l, g, s)] = add_var(("o", l, g, s))

    actions = []
    act_map = {}

    def add_act(name, pre, eff):
        if name in act_map:
            raise AssertionError("duplicate action name: " + name)
        act_map[name] = len(actions)
        actions.append((name, pre, eff))

    # Clock actions
    for l in range(L):
        lp = inc_mod(l, L)
        lm = dec_mod(l, L)

        pre = in_clock((WRITE[l],))
        pre[c[WRITE[l]]] = 1
        add_act(f"set_c_VERIFY_{l}", pre, {c[VERIFY[l]]: 1})

        pre = in_clock((VERIFY[l],))
        pre[c[VERIFY[l]]] = 1
        for g, cl in enumerate(clauses_by_layer[l]):
            for s in range(len(cl)):
                pre[ovar[(l, g, s)]] = 1
        for k in forced_zero_by_layer[l]:
            pre[x[lp][k]] = 0
        add_act(f"set_c_LOCK_{l}", pre, {c[LOCK[l]]: 1})

        pre = in_clock((LOCK[l],))
        pre[c[LOCK[l]]] = 1
        add_act(f"set_c_UNDO_{l}", pre, {c[UNDO[l]]: 1})

        pre = in_clock((UNDO[l],))
        pre[c[UNDO[l]]] = 1
        for k in range(layer_sizes[l]):
            pre[x[l][k]] = 0
        for g, cl in enumerate(clauses_by_layer[l]):
            for s in range(len(cl)):
                pre[ovar[(l, g, s)]] = 0
        for lg in (l, lm):
            for g, cl in enumerate(clauses_by_layer[lg]):
                for s, (lam, _) in enumerate(cl):
                    if lam == l:
                        pre[ivar[(lg, g, s)]] = 0
        add_act(f"set_c_WRITE_{lp}", pre, {c[WRITE[lp]]: 1})

    for r in range(K):
        rp = inc_mod(r, K)
        add_act(f"clr_c_{r}", {c[r]: 1, c[rp]: 1}, {c[r]: 0})

    # Layer data actions
    for l in range(L):
        lm = dec_mod(l, L)
        for k in range(layer_sizes[l]):
            p_set = in_clock((WRITE[lm], UNDO[l]))
            p_set[x[l][k]] = 0
            add_act(f"set_x_{l}_{k}", p_set, {x[l][k]: 1})
            p_clr = in_clock((WRITE[lm], UNDO[l]))
            p_clr[x[l][k]] = 1
            add_act(f"clr_x_{l}_{k}", p_clr, {x[l][k]: 0})

    # Clause OR_t actions
    for l in range(L):
        for g, cl in enumerate(clauses_by_layer[l]):
            t = len(cl)
            for s, (lam, conj) in enumerate(cl):
                sp = inc_mod(s, t)
                pi = in_clock((VERIFY[l],))
                pi[ivar[(l, g, s)]] = 0
                add_act(f"ai_{l}_{g}_{s}", pi, {ivar[(l, g, s)]: 1})

                po = in_clock((VERIFY[l],))
                po[ovar[(l, g, s)]] = 0
                po[ivar[(l, g, s)]] = 1
                po[ivar[(l, g, sp)]] = 0
                add_act(f"ao_{l}_{g}_{s}", po, {ovar[(l, g, s)]: 1})

                pv = in_clock((VERIFY[l], UNDO[lam]))
                pv[ivar[(l, g, s)]] = 1
                for k, val in conj.items():
                    pv[x[lam][k]] = val
                add_act(f"av_{l}_{g}_{s}", pv, {ivar[(l, g, s)]: 0})

                pr = in_clock((UNDO[l],))
                pr[ovar[(l, g, s)]] = 1
                add_act(f"ro_{l}_{g}_{s}", pr, {ovar[(l, g, s)]: 0})

    init = [0] * len(var_names)
    init[c[WRITE[0]]] = 1
    if len(init_x0) != layer_sizes[0]:
        raise AssertionError("init_x0 length mismatch")
    for k, val in enumerate(init_x0):
        init[x[0][k]] = val
    goal = {c[LOCK[2]]: 1, x[0][goal_x0_idx]: 1}
    meta = {
        "var_names": var_names, "act_map": act_map,
        "c": c, "x": x, "ivar": ivar, "ovar": ovar,
        "WRITE": WRITE, "VERIFY": VERIFY, "LOCK": LOCK, "UNDO": UNDO,
    }
    return len(var_names), actions, tuple(init), goal, meta


def bfs_full(actions, init, goal, max_states=100000):
    seen = {init: 0}
    queue = [init]
    qi = 0
    goal_d = None
    act_tuples = [(tuple(pre.items()), tuple(eff.items())) for _, pre, eff in actions]
    goal_items = tuple(goal.items())
    while qi < len(queue):
        s = queue[qi]
        qi += 1
        d = seen[s]
        if goal_d is None and all(s[v] == val for v, val in goal_items):
            goal_d = d
        for pre_items, eff_items in act_tuples:
            ok = True
            for v, val in pre_items:
                if s[v] != val:
                    ok = False
                    break
            if ok:
                ns = list(s)
                for v, val in eff_items:
                    ns[v] = val
                nt = tuple(ns)
                if nt not in seen:
                    seen[nt] = d + 1
                    if len(seen) > max_states:
                        raise RuntimeError("exceeded max_states")
                    queue.append(nt)
    return len(seen), goal_d, seen


def check_clock_non_adjacency():
    allowed_sets = [
        (1,), (5,), (9,), (3,), (7,), (11,),
        (8, 3), (0, 7), (4, 11),
        (1, 3), (5, 7), (9, 11),
        (1, 7), (5, 11), (9, 3),
    ]
    if len(set(allowed_sets)) != 15:
        raise AssertionError("expected 15 distinct allowed clock sets")
    adj = set()
    for r in range(12):
        rp = inc_mod(r, 12)
        adj.add((r, rp))
        adj.add((rp, r))
    for R in allowed_sets:
        for a in R:
            for b in R:
                if (a, b) in adj:
                    raise AssertionError(f"adjacent pair in {R}: {(a, b)}")
    return 15


def check_or_gadgets():
    checked_pairs = 0
    checked_all_false_inits = 0
    checked_plans = 0
    for t in (2, 3, 4):
        for truth in all_bit_tuples(t):
            acts = []
            amap = {}
            for s in range(t):
                sp = inc_mod(s, t)
                amap[("ai", s)] = len(acts)
                acts.append((f"ai{s}", {s: 0}, {s: 1}))
                amap[("ao", s)] = len(acts)
                acts.append((f"ao{s}", {t + s: 0, s: 1, sp: 0}, {t + s: 1}))
                if truth[s] == 1:
                    amap[("av", s)] = len(acts)
                    acts.append((f"av{s}", {s: 1}, {s: 0}))
            init = (0,) * (2 * t)
            goal = {t + s: 1 for s in range(t)}
            _, gd, _ = bfs_full(acts, init, goal)
            any_true = 1 in truth
            if (gd is not None) != any_true:
                raise AssertionError(f"OR_{t} mismatch on {truth}: gd={gd}")
            checked_pairs += 1
            # On all-false, also verify soundness from EVERY initial i-vector (with o = 0^t)
            if not any_true:
                for iv in all_bit_tuples(t):
                    _, gd2, _ = bfs_full(acts, iv + (0,) * t, goal)
                    if gd2 is not None:
                        raise AssertionError(f"OR_{t} soundness failed from i={iv}")
                    checked_all_false_inits += 1
            # For every true index s_star, verify the explicit (2t+1)-step plan
            for s_star in range(t):
                if truth[s_star] == 1:
                    st = list(init)
                    seq = [("ai", s_star), ("ao", s_star), ("av", s_star)]
                    cur = s_star
                    for _ in range(t - 1):
                        cur = inc_mod(cur, t)
                        seq.append(("ai", cur))
                        seq.append(("ao", cur))
                    if len(seq) != 2 * t + 1:
                        raise AssertionError("wrong completeness plan length")
                    for key in seq:
                        _, pre, eff = acts[amap[key]]
                        for v, val in pre.items():
                            if st[v] != val:
                                raise AssertionError("OR completeness plan invalid")
                        for v, val in eff.items():
                            st[v] = val
                    for v, val in goal.items():
                        if st[v] != val:
                            raise AssertionError("OR completeness plan missed goal")
                    checked_plans += 1
    return checked_pairs, checked_all_false_inits, checked_plans


def check_clause_truth_tables_and_match_bfs():
    # match = st & hd & tp
    for st, hd, tp, m in all_bit_tuples(4):
        c1 = (m == 1) or (st == 0) or (hd == 0) or (tp == 0)
        c2 = (m == 0) or (st == 1 and hd == 1 and tp == 1)
        rhs = 1 if (st == 1 and hd == 1 and tp == 1) else 0
        if (c1 and c2) != (m == rhs):
            raise AssertionError("match truth table mismatch")
        # Exhaustive BFS of OR_4 (vars 0..7) + OR_2 (vars 8..11) inside VERIFY_0
        acts = []
        or4_sat = (m == 1, st == 0, hd == 0, tp == 0)
        for s in range(4):
            sp = inc_mod(s, 4)
            acts.append((f"a{s}", {s: 0}, {s: 1}))
            acts.append((f"o{s}", {4 + s: 0, s: 1, sp: 0}, {4 + s: 1}))
            if or4_sat[s]:
                acts.append((f"v{s}", {s: 1}, {s: 0}))
        or2_sat = (m == 0, st == 1 and hd == 1 and tp == 1)
        for s in range(2):
            sp = inc_mod(s, 2)
            acts.append((f"b{s}", {8 + s: 0}, {8 + s: 1}))
            acts.append((f"q{s}", {10 + s: 0, 8 + s: 1, 8 + sp: 0}, {10 + s: 1}))
            if or2_sat[s]:
                acts.append((f"w{s}", {8 + s: 1}, {8 + s: 0}))
        goal = {4: 1, 5: 1, 6: 1, 7: 1, 10: 1, 11: 1}
        _, gd, _ = bfs_full(acts, (0,) * 12, goal)
        if (gd is not None) != (m == rhs):
            raise AssertionError("match BFS mismatch")
    # stay = (not hd) & tp
    for hd, tp, y in all_bit_tuples(3):
        c1 = (y == 1) or (hd == 1) or (tp == 0)
        c2 = (y == 0) or (hd == 0 and tp == 1)
        rhs = 1 if (hd == 0 and tp == 1) else 0
        if (c1 and c2) != (y == rhs):
            raise AssertionError("stay truth table mismatch")
    # disj_R for R = 1..4
    for R in (1, 2, 3, 4):
        for tup in all_bit_tuples(R + 1):
            ys = tup[:R]
            z = tup[R]
            c1 = (z == 1) or all(u == 0 for u in ys)
            c2 = (z == 0) or any(u == 1 for u in ys)
            rhs = 1 if any(u == 1 for u in ys) else 0
            if (c1 and c2) != (z == rhs):
                raise AssertionError("disj truth table mismatch")
    # copy
    for u, z in all_bit_tuples(2):
        c1 = (z == 0) or (u == 1)
        c2 = (z == 1) or (u == 0)
        if (c1 and c2) != (z == u):
            raise AssertionError("copy truth table mismatch")
    return 16


def check_small_cyclic_bfs():
    def eq_cl(l):
        lp = inc_mod(l, 3)
        return [[(lp, {0: 0}), (l, {0: 1})], [(lp, {0: 1}), (l, {0: 0})]]

    def not_cl(l):
        lp = inc_mod(l, 3)
        return [[(lp, {0: 0}), (l, {0: 0})], [(lp, {0: 1}), (l, {0: 1})]]

    cases = [
        ("COPY_0", [eq_cl(0), eq_cl(1), eq_cl(2)], [[], [], []], (0,), False, True),
        ("COPY_1", [eq_cl(0), eq_cl(1), eq_cl(2)], [[], [], []], (1,), True, False),
        ("NOT3_0", [not_cl(0), not_cl(1), not_cl(2)], [[], [], []], (0,), True, False),
        ("NOT3_1", [not_cl(0), not_cl(1), not_cl(2)], [[], [], []], (1,), True, True),
        ("NNC_0", [not_cl(0), not_cl(1), eq_cl(2)], [[], [], []], (0,), False, False),
        ("NNC_1", [not_cl(0), not_cl(1), eq_cl(2)], [[], [], []], (1,), True, False),
        ("NCC_0", [not_cl(0), eq_cl(1), eq_cl(2)], [[], [], []], (0,), True, False),
        ("NCC_1", [not_cl(0), eq_cl(1), eq_cl(2)], [[], [], []], (1,), True, False),
        ("FORCED_ZERO", [[], eq_cl(1), eq_cl(2)], [[0], [], []], (1,), False, True),
    ]
    total_states = 0
    dists = {}
    pbs_iso_checked = 0
    for label, cls, fz, x0, exp, do_pbs_bfs in cases:
        nv, acts, init, goal, meta = build_cyclic_clause_pub((1, 1, 1), cls, fz, x0, 0)
        if check_pubs(nv, acts, init, goal, run_quadratic_s=True) != (True, True, False, True):
            raise AssertionError("PUB check failed: " + label)
        pv, pacts, pinit, pgoal = pub_to_pbs(nv, acts, init, goal)
        if check_pubs(pv, pacts, pinit, pgoal, run_quadratic_s=True) != (True, False, True, True):
            raise AssertionError("PBS check failed: " + label)
        nstates, gd, seen = bfs_full(acts, init, goal)
        if (gd is not None) != exp:
            raise AssertionError(f"BFS {label}: got {gd}, expected {exp}")
        c = meta["c"]
        for s in seen:
            ones = [r for r in range(12) if s[c[r]] == 1]
            if len(ones) == 1:
                pass
            elif len(ones) == 2:
                diff = ones[1] - ones[0]
                if diff not in (1, 11):
                    raise AssertionError("clock invariant violated: " + str(ones))
            else:
                raise AssertionError("clock count violated: " + str(ones))
        total_states += nstates
        dists[label] = gd
        if do_pbs_bfs:
            pn, pgd, pseen = bfs_full(pacts, pinit, pgoal)
            if pn != nstates or pgd != gd:
                raise AssertionError(f"PBS isomorphism mismatch on {label}")
            for ps in pseen:
                for v in range(nv):
                    if ps[2 * v] + ps[2 * v + 1] != 1:
                        raise AssertionError("dual-rail invariant violated")
            pbs_iso_checked += 1
    return total_states, dists, pbs_iso_checked


def dtm_to_cyclic(Q, Gamma, delta, S, q0, q_acc, init_tape):
    q_idx = {q: i for i, q in enumerate(Q)}
    g_idx = {a: i for i, a in enumerate(Gamma)}
    nQ = len(Q)
    nG = len(Gamma)
    if len(init_tape) != S:
        raise AssertionError("init_tape length mismatch")

    def st(q):
        return q_idx[q]

    def hd(i):
        return nQ + i

    def tp(i, a):
        return nQ + S + i * nG + g_idx[a]

    sz0 = nQ + S + S * nG

    def mt(q, i, a):
        return (q_idx[q] * S + i) * nG + g_idx[a]

    def sy(i, a):
        return nQ * S * nG + i * nG + g_idx[a]

    sz1 = nQ * S * nG + S * nG

    cl0 = []
    for q in Q:
        for i in range(S):
            for a in Gamma:
                m = mt(q, i, a)
                cl0.append([(1, {m: 1}), (0, {st(q): 0}), (0, {hd(i): 0}), (0, {tp(i, a): 0})])
                cl0.append([(1, {m: 0}), (0, {st(q): 1, hd(i): 1, tp(i, a): 1})])
    for i in range(S):
        for a in Gamma:
            y = sy(i, a)
            cl0.append([(1, {y: 1}), (0, {hd(i): 1}), (0, {tp(i, a): 0})])
            cl0.append([(1, {y: 0}), (0, {hd(i): 0, tp(i, a): 1})])

    cl1 = []
    fz1 = []

    def add_disj(out_idx, sources):
        if not sources:
            fz1.append(out_idx)
        else:
            cl1.append([(2, {out_idx: 1}), (1, {u: 0 for u in sources})])
            cl1.append([(2, {out_idx: 0})] + [(1, {u: 1}) for u in sources])

    for qp in Q:
        srcs = [mt(q, i, a) for q in Q for i in range(S) for a in Gamma if delta[(q, a)][0] == qp]
        add_disj(st(qp), srcs)
    for ip in range(S):
        srcs = [mt(q, i, a) for q in Q for i in range(S) for a in Gamma if i + delta[(q, a)][2] == ip]
        add_disj(hd(ip), srcs)
    for i in range(S):
        for b in Gamma:
            srcs = [sy(i, b)] + [mt(q, i, a) for q in Q for a in Gamma if delta[(q, a)][1] == b]
            add_disj(tp(i, b), srcs)

    cl2 = []
    for k in range(sz0):
        cl2.append([(0, {k: 0}), (2, {k: 1})])
        cl2.append([(0, {k: 1}), (2, {k: 0})])

    init_x0 = [0] * sz0
    init_x0[st(q0)] = 1
    init_x0[hd(0)] = 1
    for i, a in enumerate(init_tape):
        init_x0[tp(i, a)] = 1

    return (sz0, sz1, sz0), [cl0, cl1, cl2], [[], fz1, []], tuple(init_x0), st(q_acc), {
        "st": st, "hd": hd, "tp": tp, "mt": mt, "sy": sy
    }


def simulate_dtm_plan(Q, Gamma, delta, S, q0, q_target, init_tape, extra_cycles_after_target=0):
    lsz, cls, fz, ix0, _, dm = dtm_to_cyclic(Q, Gamma, delta, S, q0, q_target, init_tape)
    nv, acts, init, goal, meta = build_cyclic_clause_pub(lsz, cls, fz, ix0, dm["st"](q_target))
    # Verify exact upper bound on |V|
    nQ = len(Q)
    nG = len(Gamma)
    bound_v = 12 + 16 * nQ + 16 * S + (19 * nQ + 29) * S * nG
    if nv > bound_v or len(acts) != 2 * nv:
        raise AssertionError("size bound mismatch")
    if check_pubs(nv, acts, init, goal) != (True, True, False, True):
        raise AssertionError("DTM PUB check failed")
    pv, pacts, pinit, pgoal = pub_to_pbs(nv, acts, init, goal)
    if pv != 2 * nv or len(pacts) != len(acts):
        raise AssertionError("PBS size mismatch")
    if check_pubs(pv, pacts, pinit, pgoal) != (True, False, True, True):
        raise AssertionError("DTM PBS check failed")

    # Execute live in BOTH PUB and PBS simultaneously
    s_pub = list(init)
    s_pbs = list(pinit)
    amap = meta["act_map"]
    WRITE, VERIFY, LOCK, UNDO = meta["WRITE"], meta["VERIFY"], meta["LOCK"], meta["UNDO"]
    c_vars = meta["c"]
    x_vars = meta["x"]
    ivar = meta["ivar"]
    ovar = meta["ovar"]
    steps_executed = 0

    def apply_act(name):
        nonlocal steps_executed
        idx = amap[name]
        _, pre, eff = acts[idx]
        for v, val in pre.items():
            if s_pub[v] != val:
                raise AssertionError(f"PUB precondition failed at {name}: v={v}")
        for v, val in eff.items():
            s_pub[v] = val
        _, ppre, peff = pacts[idx]
        for v, val in ppre.items():
            if s_pbs[v] != val:
                raise AssertionError(f"PBS precondition failed at {name}: v={v}")
        for v, val in peff.items():
            s_pbs[v] = val
        steps_executed += 1

    def check_clean_invariant(l, expected_xl):
        lm = dec_mod(l, 3)
        for r in range(12):
            exp_c = 1 if r == WRITE[l] else 0
            if s_pub[c_vars[r]] != exp_c:
                raise AssertionError("I1 violated")
        for m in range(3):
            for k in range(lsz[m]):
                exp_x = expected_xl[k] if m == l else 0
                if s_pub[x_vars[m][k]] != exp_x:
                    raise AssertionError("I2 violated")
        for m in range(3):
            for g, cl in enumerate(cls[m]):
                for s, (lam, _) in enumerate(cl):
                    if s_pub[ovar[(m, g, s)]] != 0:
                        raise AssertionError("I3 o-var violated")
                    if not (m == lm and lam == l):
                        if s_pub[ivar[(m, g, s)]] != 0:
                            raise AssertionError("I3 i-var violated")

    def run_epoch(l, vals_l, vals_lp):
        lp = inc_mod(l, 3)
        lm = dec_mod(l, 3)
        check_clean_invariant(l, vals_l)
        for k, val in enumerate(vals_lp):
            if val == 1:
                apply_act(f"set_x_{lp}_{k}")
        apply_act(f"set_c_VERIFY_{l}")
        apply_act(f"clr_c_{WRITE[l]}")
        val_by_layer = {l: vals_l, lp: vals_lp}
        for g, cl in enumerate(cls[l]):
            t = len(cl)
            sat_s = None
            for s, (lam, conj) in enumerate(cl):
                if all(val_by_layer[lam][k] == val for k, val in conj.items()):
                    sat_s = s
                    break
            if sat_s is None:
                raise AssertionError(f"no true conjunct at l={l} g={g}")
            apply_act(f"ai_{l}_{g}_{sat_s}")
            apply_act(f"ao_{l}_{g}_{sat_s}")
            apply_act(f"av_{l}_{g}_{sat_s}")
            cur = sat_s
            for _ in range(t - 1):
                cur = inc_mod(cur, t)
                apply_act(f"ai_{l}_{g}_{cur}")
                apply_act(f"ao_{l}_{g}_{cur}")
        apply_act(f"set_c_LOCK_{l}")
        apply_act(f"clr_c_{VERIFY[l]}")
        return lm, lp

    def run_undo(l):
        lp = inc_mod(l, 3)
        lm = dec_mod(l, 3)
        apply_act(f"set_c_UNDO_{l}")
        apply_act(f"clr_c_{LOCK[l]}")
        for lg in (l, lm):
            for g, cl in enumerate(cls[lg]):
                for s, (lam, conj) in enumerate(cl):
                    if lam == l and s_pub[ivar[(lg, g, s)]] == 1:
                        for k, val in conj.items():
                            if s_pub[x_vars[l][k]] != val:
                                apply_act(f"set_x_{l}_{k}" if val == 1 else f"clr_x_{l}_{k}")
                        apply_act(f"av_{lg}_{g}_{s}")
        for k in range(lsz[l]):
            if s_pub[x_vars[l][k]] == 1:
                apply_act(f"clr_x_{l}_{k}")
        for g, cl in enumerate(cls[l]):
            for s in range(len(cl)):
                apply_act(f"ro_{l}_{g}_{s}")
        apply_act(f"set_c_WRITE_{lp}")
        apply_act(f"clr_c_{UNDO[l]}")

    st, hd, tp, mt, sy = dm["st"], dm["hd"], dm["tp"], dm["mt"], dm["sy"]

    def cfg_vec(q, pos, tape):
        v = [0] * lsz[0]
        v[st(q)] = 1
        v[hd(pos)] = 1
        for i, a in enumerate(tape):
            v[tp(i, a)] = 1
        return v

    q = q0
    pos = 0
    tape = list(init_tape)
    hit_step = None
    for tm_step in range(1, 200):
        x0 = cfg_vec(q, pos, tape)
        x1 = [0] * lsz[1]
        x1[mt(q, pos, tape[pos])] = 1
        for i in range(S):
            if i != pos:
                x1[sy(i, tape[i])] = 1
        qn, b, d = delta[(q, tape[pos])]
        tape[pos] = b
        pos += d
        q = qn
        if not (0 <= pos < S):
            raise AssertionError("DTM left tape bounds")
        x2 = cfg_vec(q, pos, tape)

        run_epoch(0, x0, x1)
        run_undo(0)
        run_epoch(1, x1, x2)
        run_undo(1)
        run_epoch(2, x2, x2)
        if q == q_target:
            for v, val in goal.items():
                if s_pub[v] != val:
                    raise AssertionError("PUB goal not satisfied")
            for v, val in pgoal.items():
                if s_pbs[v] != val:
                    raise AssertionError("PBS goal not satisfied")
            if hit_step is None:
                hit_step = tm_step
            if tm_step >= hit_step + extra_cycles_after_target:
                # Confirm exact dual-rail match s_pbs == phi(s_pub)
                for v in range(nv):
                    if s_pbs[2 * v] != 1 - s_pub[v] or s_pbs[2 * v + 1] != s_pub[v]:
                        raise AssertionError("final dual-rail mismatch")
                return nv, pv, len(acts), hit_step, steps_executed
        run_undo(2)
    raise RuntimeError("DTM did not reach target state")


def main():
    nodes, imports = ast_self_audit(sys.argv[0])
    n_clock_sets = check_clock_non_adjacency()
    or_pairs, or_false_inits, or_plans = check_or_gadgets()
    match_cases = check_clause_truth_tables_and_match_bfs()
    bfs_states, dists, pbs_iso = check_small_cyclic_bfs()

    # 1. Binary counter DTM (1, 2, 3 bits)
    Q = ["goR", "inc", "ret", "acc", "rej"]
    Gamma = [0, 1, "L", "R"]
    delta = {(q, a): ("rej", a, 0) for q in Q for a in Gamma}
    delta[("goR", "L")] = ("inc", "L", 1)
    delta[("inc", 0)] = ("ret", 1, -1)
    delta[("inc", 1)] = ("inc", 0, 1)
    delta[("inc", "R")] = ("acc", "R", 0)
    delta[("ret", 0)] = ("ret", 0, -1)
    delta[("ret", 1)] = ("ret", 1, -1)
    delta[("ret", "L")] = ("inc", "L", 1)
    for a in Gamma:
        delta[("acc", a)] = ("acc", a, 0)
        delta[("rej", a)] = ("rej", a, 0)

    ctr_summary = []
    for bits in (1, 2, 3):
        S = bits + 2
        nv, pv, na, tm_steps, plen = simulate_dtm_plan(
            Q, Gamma, delta, S, "goR", "acc", ["L"] + [0] * bits + ["R"]
        )
        ctr_summary.append((bits, nv, pv, na, tm_steps, plen))

    # 2. Immediately-accepting DTM (q_0 == q_acc)
    _, _, _, imm_steps, imm_plen = simulate_dtm_plan(
        Q, Gamma, delta, 2, "acc", "acc", ["L", "R"]
    )
    if imm_steps != 1:
        raise AssertionError("expected 1 TM step for q_0 == q_acc")

    # 3. Palindrome LBA on '101' (accept) and '100' (reject, plus 1 extra cycle)
    Qp = ["start", "pick", "r0", "r1", "c0", "c1", "back", "acc", "rej"]
    Gp = [0, 1, "X", "L", "R"]
    dp = {(q, a): ("rej", a, 0) for q in Qp for a in Gp}
    dp[("start", "L")] = ("pick", "L", 1)
    dp[("pick", "X")] = ("pick", "X", 1)
    dp[("pick", "R")] = ("acc", "R", 0)
    dp[("pick", 0)] = ("r0", "X", 1)
    dp[("pick", 1)] = ("r1", "X", 1)
    for sym, rs, cs in ((0, "r0", "c0"), (1, "r1", "c1")):
        dp[(rs, 0)] = (rs, 0, 1)
        dp[(rs, 1)] = (rs, 1, 1)
        dp[(rs, "X")] = (cs, "X", -1)
        dp[(rs, "R")] = (cs, "R", -1)
        dp[(cs, "X")] = ("acc", "X", 0)
        dp[(cs, sym)] = ("back", "X", -1)
    dp[("back", 0)] = ("back", 0, -1)
    dp[("back", 1)] = ("back", 1, -1)
    dp[("back", "X")] = ("pick", "X", 1)
    for a in Gp:
        dp[("acc", a)] = ("acc", a, 0)
        dp[("rej", a)] = ("rej", a, 0)

    _, _, _, pal_acc_steps, pal_acc_plen = simulate_dtm_plan(
        Qp, Gp, dp, 5, "start", "acc", ["L", 1, 0, 1, "R"]
    )
    _, _, _, pal_rej_steps, pal_rej_plen = simulate_dtm_plan(
        Qp, Gp, dp, 5, "start", "rej", ["L", 1, 0, 0, "R"], extra_cycles_after_target=1
    )

    print(
        f"AST_SELF_AUDIT=PASS nodes={nodes} imports={imports} | "
        f"CLOCK_SETS={n_clock_sets} | "
        f"OR_EXH=(pairs={or_pairs},false_inits={or_false_inits},plans={or_plans}) | "
        f"MATCH_BFS={match_cases}/16 | "
        f"CYCLIC_BFS=(cases=9,states={bfs_states},pbs_iso={pbs_iso},"
        f"COPY0={dists['COPY_0']},COPY1={dists['COPY_1']},"
        f"NOT3_0={dists['NOT3_0']},NOT3_1={dists['NOT3_1']},FZ={dists['FORCED_ZERO']}) | "
        f"CTR={ctr_summary} | IMM_ACC=(steps={imm_steps},plen={imm_plen}) | "
        f"PAL=(acc=({pal_acc_steps},{pal_acc_plen}),rej=({pal_rej_steps},{pal_rej_plen})) | "
        f"ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
