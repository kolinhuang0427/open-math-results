"""Exact zero-float verification suite for PROOF.md (Arbitrary Boolean combinations of WISL are EXPTIME-complete).

Uses only stdlib exact integer/boolean/set operations.
"""

import ast
import collections
import pathlib
import random


def eval_formula(node, assign):
    """Evaluate a propositional formula AST over variable indices."""
    kind = node[0]
    if kind == "const":
        return node[1]
    if kind == "var":
        return assign[node[1]]
    if kind == "not":
        return not eval_formula(node[1], assign)
    if kind == "and":
        return eval_formula(node[1], assign) and eval_formula(node[2], assign)
    if kind == "or":
        return eval_formula(node[1], assign) or eval_formula(node[2], assign)
    if kind == "xor":
        return eval_formula(node[1], assign) != eval_formula(node[2], assign)
    if kind == "iff":
        return eval_formula(node[1], assign) == eval_formula(node[2], assign)
    raise ValueError(kind)


def tracker_wmp_step(state, weight, lam, a_num, b_den, rel):
    """Deterministic WMP tracker for WMP(lam, rel a_num/b_den) across all 4 rels >=, >, <=, <."""
    if state == "BETA":
        return "BETA"
    s, l = state
    flip = rel in ("<=", "<")
    theta = 1 if rel in (">", "<") else 0
    w_p = (a_num - b_den * weight) if flip else (b_den * weight - a_num)
    ns = s + w_p
    if ns >= theta:
        return (0, 0)
    if l < lam - 1:
        return (ns, l + 1)
    return "BETA"


def tracker_isl_kind(func_name, rel):
    """Map (Inf|Sup|LimInf|LimSup, rel) to exact quantifier tracker kind ('all'|'some'|'ev_all'|'io')."""
    if rel in (">=", ">"):
        return {"Inf": "all", "Sup": "some", "LimInf": "ev_all", "LimSup": "io"}[func_name]
    if rel in ("<=", "<"):
        return {"Inf": "some", "Sup": "all", "LimInf": "io", "LimSup": "ev_all"}[func_name]
    raise ValueError(rel)


def tracker_isl_step(kind, state, weight, a_num, b_den, rel):
    lhs = b_den * weight
    if rel == ">=":
        pi = lhs >= a_num
    elif rel == ">":
        pi = lhs > a_num
    elif rel == "<=":
        pi = lhs <= a_num
    elif rel == "<":
        pi = lhs < a_num
    else:
        raise ValueError(rel)
    if kind == "all":
        return 1 if (state == 1 or not pi) else 0
    if kind == "some":
        return 1 if (state == 1 or pi) else 0
    if kind == "ev_all":
        return 0 if pi else 1
    if kind == "io":
        return 1 if pi else 0
    raise ValueError(kind)


def direct_wmp_holds(weights, lam, a_num, b_den, rel):
    """Direct definition check on a finite prefix (or periodic lasso): every window k with k+lam <= len closes."""
    n = len(weights)
    for k in range(n - lam + 1):
        closed = False
        tp = 0
        for l in range(1, lam + 1):
            tp += weights[k + l - 1]
            lhs = b_den * tp
            rhs = a_num * l
            if rel == ">=" and lhs >= rhs:
                closed = True; break
            if rel == "<" and lhs < rhs:
                closed = True; break
            if rel == "<=" and lhs <= rhs:
                closed = True; break
            if rel == ">" and lhs > rhs:
                closed = True; break
        if not closed:
            return False
    return True


def suite1_wmp_tracker_exact():
    rng = random.Random(20261221)
    # 1. Explicit check-2 counterexamples for strict < and >:
    # DFWMP(1, <0) on [1, -1, -1, -1] is FALSE (while NOT DFWMP(1, >=0) is TRUE!).
    st = (0, 0)
    hit = False
    for w in (1, -1, -1, -1):
        st = tracker_wmp_step(st, w, 1, 0, 1, "<")
        if st == "BETA":
            hit = True
    assert (not hit) is False
    assert direct_wmp_holds([1, -1, -1, -1], 1, 0, 1, "<") is False
    assert (not direct_wmp_holds([1, -1, -1, -1], 1, 0, 1, ">=")) is True
    # DFWMP(1, >0) on [0, 0, 0] is FALSE; DFWMP(2, >0) on [0, 1, 0, 1] is TRUE.
    st = (0, 0)
    hit = False
    for w in (0, 0, 0):
        st = tracker_wmp_step(st, w, 1, 0, 1, ">")
        if st == "BETA":
            hit = True
    assert (not hit) is False and direct_wmp_holds([0, 0, 0], 1, 0, 1, ">") is False
    st = (0, 0)
    hit = False
    for w in (0, 1, 0, 1, 0, 1):
        st = tracker_wmp_step(st, w, 2, 0, 1, ">")
        if st == "BETA":
            hit = True
    assert (not hit) is True and direct_wmp_holds([0, 1, 0, 1, 0, 1], 2, 0, 1, ">") is True

    # 2. Test non-zero rational thresholds and ALL 4 relations DIRECTLY on periodic words (w^omega).
    for rel in (">=", "<", "<=", ">"):
        for _ in range(40):
            lam = rng.randrange(1, 5)
            b_den = rng.randrange(1, 4)
            a_num = rng.randrange(-5, 6)
            plen = rng.randrange(1, 6)
            pat = [rng.randrange(-4, 5) for _ in range(plen)]
            repeats = lam + 3
            seq = pat * repeats
            st = (0, 0)
            hit_beta = False
            for w in seq:
                st = tracker_wmp_step(st, w, lam, a_num, b_den, rel)
                if st == "BETA":
                    hit_beta = True
            tracker_pos = not hit_beta
            direct_pos = direct_wmp_holds(seq, lam, a_num, b_den, rel)
            assert tracker_pos == direct_pos, (
                f"Tracker mismatch: rel={rel} lam={lam} thr={a_num}/{b_den} pat={pat} "
                f"tracker={tracker_pos} direct={direct_pos}"
            )

    # 3. Verify ALL 8 Inf/Sup/LimInf/LimSup cases across >=, >, <=, < (incl. [-1, 1^w] and (-1, 1)^w).
    def cmp_rel(w, a, b, rel):
        lhs = b * w
        if rel == ">=":
            return lhs >= a
        if rel == ">":
            return lhs > a
        if rel == "<=":
            return lhs <= a
        return lhs < a

    test_lassos = [([-1], [1]), ([1], [-1]), ([], [-1, 1]), ([0, 2], [-1, 0, 1]), ([3], [2, 2])]
    for pref, cyc in test_lassos:
        for fn in ("Inf", "Sup", "LimInf", "LimSup"):
            for rel in (">=", ">", "<=", "<"):
                for a_num, b_den in ((0, 1), (1, 2), (-1, 1), (3, 2)):
                    kind = tracker_isl_kind(fn, rel)
                    all_vals = pref + cyc
                    if fn == "Inf":
                        direct = cmp_rel(min(all_vals), a_num, b_den, rel)
                    elif fn == "Sup":
                        direct = cmp_rel(max(all_vals), a_num, b_den, rel)
                    elif fn == "LimInf":
                        direct = cmp_rel(min(cyc), a_num, b_den, rel)
                    else:
                        direct = cmp_rel(max(cyc), a_num, b_den, rel)
                    # Run tracker over pref + cyc * 3; record states visited on the final cycle copy.
                    st = 0
                    for w in pref + cyc * 2:
                        st = tracker_isl_step(kind, st, w, a_num, b_den, rel)
                    cyc_states = []
                    for w in cyc:
                        st = tracker_isl_step(kind, st, w, a_num, b_den, rel)
                        cyc_states.append(st)
                    inf_one = 1 in cyc_states
                    res = (not inf_one) if kind in ("all", "ev_all") else inf_one
                    assert res == direct, f"ISL fail {fn} {rel} {a_num}/{b_den} pref={pref} cyc={cyc}: {res} vs {direct}"

    # 4. Per-coordinate absorption does not freeze other coordinates:
    st1 = (0, 0)
    st2 = 0
    for w1, w2 in ((-1, 0), (-1, 0), (5, 10), (5, 0)):
        st1 = tracker_wmp_step(st1, w1, 2, 0, 1, ">=")
        st2 = tracker_isl_step(tracker_isl_kind("Sup", ">="), st2, w2, 5, 1, ">=")
    assert st1 == "BETA" and st2 == 1
    print("PASS Suite 1: WMP (160 periodic + strict CEs) & ISL (320 lasso tests, all 4 rels) exactness")


def compute_attr(verts, owner, adj, radj, p, target):
    """Compute p-attractor and memoryless strategy in verts (subgame)."""
    vset = set(verts)
    attr = set(target) & vset
    strat = {}
    out_left = {}
    for v in vset:
        if owner[v] != p:
            out_left[v] = len([u for u in adj[v] if u in vset])
    q = collections.deque(attr)
    while q:
        u = q.popleft()
        for prev in radj[u]:
            if prev not in vset or prev in attr:
                continue
            if owner[prev] == p:
                attr.add(prev)
                strat[prev] = u
                q.append(prev)
            else:
                out_left[prev] -= 1
                if out_left[prev] == 0:
                    attr.add(prev)
                    q.append(prev)
    return attr, strat


def solve_emerson_lei(verts, owner, adj, color_sets, active_colors, psi, fixed_assign):
    """Exact McNaughton-Zielonka algorithm per PROOF.md, returning (W1, W2, moore1, moore2).

    Each moore_p is a dict representing a deterministic Moore machine:
      {'init': s0, 'next_act': func(mem, v)->u, 'upd': func(mem, v)->mem', 'num_states': int}
    """
    vset = set(verts)
    if not vset:
        empty_m = {"init": 0, "next_act": lambda m, v: None, "upd": lambda m, v: 0, "num_states": 0}
        return set(), set(), empty_m, empty_m

    radj = {v: [u for u in verts if v in adj[u]] for v in vset}
    sub_adj = {v: [u for u in adj[v] if u in vset] for v in vset}

    if not active_colors:
        val = eval_formula(psi, fixed_assign)
        any_edge = {v: sub_adj[v][0] for v in vset}
        m_triv = {"init": 0, "next_act": lambda m, v, ae=any_edge: ae[v], "upd": lambda m, v: 0, "num_states": 1}
        m_empty = {"init": 0, "next_act": lambda m, v: None, "upd": lambda m, v: 0, "num_states": 0}
        if val:
            return set(vset), set(), m_triv, m_empty
        return set(), set(vset), m_empty, m_triv

    all_true = dict(fixed_assign)
    for c in active_colors:
        all_true[c] = True
    b = eval_formula(psi, all_true)
    p = 1 if b else 2
    pbar = 3 - p
    psi_p = psi if p == 1 else ("not", psi)

    H = set(vset)
    W_pbar = set()
    peeled = []  # list of (A, R_pbar, tau_A, sigma_pbar_sub)

    while H:
        h_adj = {v: [u for u in sub_adj[v] if u in H] for v in H}
        h_radj = {v: [u for u in radj[v] if u in H] for v in H}
        changed = False
        saved_T_res = {}
        for c in active_colors:
            Uc = color_sets[c] & H
            Xc, tau_Xc = compute_attr(H, owner, h_adj, h_radj, p, Uc)
            Tc = H - Xc
            # Solve recursively on H[Tc] with p playing role 1!
            t_owner = {v: (1 if owner[v] == p else 2) for v in Tc}
            t_adj = {v: [u for u in h_adj[v] if u in Tc] for v in Tc}
            t_colors = {cc: color_sets[cc] & Tc for cc in active_colors if cc != c}
            f_next = dict(fixed_assign)
            f_next[c] = False
            Rp, Rpb, sp, spb = solve_emerson_lei(
                Tc, t_owner, t_adj, t_colors, [cc for cc in active_colors if cc != c], psi_p, f_next
            )
            if Rpb:
                A, tau_A = compute_attr(H, owner, h_adj, h_radj, pbar, Rpb)
                peeled.append((A, Rpb, tau_A, spb))
                W_pbar |= A
                H -= A
                changed = True
                break
            saved_T_res[c] = (Xc, tau_Xc, Tc, sp)
        if not changed:
            break

    W_p = set(H)
    final_adj = {v: [u for u in sub_adj[v] if u in W_p] for v in W_p}

    # Build Moore machine for pbar on W_pbar.
    def make_pbar_machine(peeled_list):
        if not peeled_list:
            return {"init": 0, "next_act": lambda m, v: None, "upd": lambda m, v: 0, "num_states": 0}
        n_states = 1 + sum(1 + rec[3]["num_states"] for rec in peeled_list)
        # Dispatch state is ("disp",), attractor state is ("att", j), sub-machine state is ("sub", j, sm).
        def locate(v):
            for j, rec in enumerate(peeled_list):
                if v in rec[0]:
                    return j
            return None

        def nxt_act(mem, v):
            tag = mem[0]
            j_cur = locate(v)
            assert j_cur is not None
            if tag == "disp":
                j = j_cur
            else:
                j = mem[1]
                assert j_cur <= j, f"Non-monotone stratum jump {j} -> {j_cur}"
                if tag == "att" and j_cur < j:
                    j = j_cur
                elif tag == "sub" and v not in peeled_list[j][1]:
                    assert j_cur < j, f"Left R_pbar_{j} into non-earlier stratum {j_cur}"
                    j = j_cur
            A, Rpb, tau_A, spb = peeled_list[j]
            if tag == "sub" and j == mem[1]:
                return spb["next_act"](mem[2], v)
            if v in Rpb:
                return spb["next_act"](spb["init"], v)
            return tau_A[v]

        def upd(mem, v):
            tag = mem[0]
            j_cur = locate(v)
            assert j_cur is not None
            if tag == "disp":
                j = j_cur
            else:
                j = mem[1]
                assert j_cur <= j, f"Non-monotone stratum jump {j} -> {j_cur}"
                if tag == "att" and j_cur < j:
                    j = j_cur
                elif tag == "sub" and v not in peeled_list[j][1]:
                    assert j_cur < j, f"Left R_pbar_{j} into non-earlier stratum {j_cur}"
                    j = j_cur
            A, Rpb, tau_A, spb = peeled_list[j]
            if tag == "sub" and j == mem[1]:
                return ("sub", j, spb["upd"](mem[2], v))
            if v in Rpb:
                return ("sub", j, spb["upd"](spb["init"], v))
            return ("att", j)

        return {"init": ("disp",), "next_act": nxt_act, "upd": upd, "num_states": n_states}

    # Build Moore machine for p on W_p.
    def make_p_machine(colors_list, saved_res, wp_adj):
        if not W_p:
            return {"init": 0, "next_act": lambda m, v: None, "upd": lambda m, v: 0, "num_states": 0}
        k = len(colors_list)
        n_states = sum(2 + saved_res[c][3]["num_states"] for c in colors_list)
        # States: ("disp", r), ("att", r), ("sub", r, sm)
        def nxt_act(mem, v):
            tag, r = mem[0], mem[1]
            c = colors_list[r]
            Xc, tau_Xc, Tc, sp = saved_res[c]
            Uc = color_sets[c] & W_p
            if tag == "disp":
                if v in Uc:
                    return wp_adj[v][0]
                if v in Xc:
                    return tau_Xc[v]
                return sp["next_act"](sp["init"], v)
            if tag == "att":
                if v in Uc:
                    return wp_adj[v][0]
                return tau_Xc[v]
            # tag == "sub"
            sm = mem[2]
            if v in Uc:
                return wp_adj[v][0]
            if v in Xc:
                return tau_Xc[v]
            return sp["next_act"](sm, v)

        def upd(mem, v):
            tag, r = mem[0], mem[1]
            c = colors_list[r]
            Xc, tau_Xc, Tc, sp = saved_res[c]
            Uc = color_sets[c] & W_p
            nxt_r = r + 1 if r + 1 < k else 0
            if v in Uc:
                return ("disp", nxt_r)
            if tag == "disp":
                if v in Xc:
                    return ("att", r)
                return ("sub", r, sp["upd"](sp["init"], v))
            if tag == "att":
                return ("att", r)
            # tag == "sub"
            if v in Xc:
                return ("att", r)
            return ("sub", r, sp["upd"](mem[2], v))

        return {"init": ("disp", 0), "next_act": nxt_act, "upd": upd, "num_states": n_states}

    m_pbar = make_pbar_machine(peeled)
    m_p = make_p_machine(list(active_colors), saved_T_res if W_p else {}, final_adj)
    if p == 1:
        return W_p, W_pbar, m_p, m_pbar
    return W_pbar, W_p, m_pbar, m_p


def verify_strategy_vs_all_memoryless_opponents(verts, owner, adj, color_sets, colors, psi, v0, winner, moore):
    """Exhaustively verify moore defeats ALL opponent strategies (exact sub-SCC lasso check).

    Note: for finite-state Emerson-Lei games, if a Moore strategy loses to any opponent strategy,
    it loses to a finite-memory (memoryless-in-product) strategy: find ANY reachable cycle
    in the product graph (v, m) against arbitrary opponent edges whose visited colors violate winner's formula!
    """
    opp = 3 - winner
    # DFS/Tarjan SCC on product (v, mem) where winner follows moore and opp takes ALL outgoing edges!
    start = (v0, moore["init"])
    prod_adj = {}
    vis = {start}
    q = collections.deque([start])
    while q:
        v, m = q.popleft()
        nm = moore["upd"](m, v)
        if owner[v] == winner:
            u = moore["next_act"](m, v)
            assert u in adj[v], f"Illegal move {v}->{u}"
            nxts = [(u, nm)]
        else:
            nxts = [(u, nm) for u in adj[v]]
        prod_adj[(v, m)] = nxts
        for ns in nxts:
            if ns not in vis:
                vis.add(ns)
                q.append(ns)

    # Compute SCCs via Kosaraju.
    nodes = list(vis)
    rpadj = {n: [] for n in nodes}
    for n, nxts in prod_adj.items():
        for u in nxts:
            rpadj[u].append(n)
    order = []
    seen = set()
    for n in nodes:
        if n in seen:
            continue
        stk = [(n, 0)]
        seen.add(n)
        while stk:
            cur, idx = stk[-1]
            if idx < len(prod_adj[cur]):
                stk[-1] = (cur, idx + 1)
                nxt = prod_adj[cur][idx]
                if nxt not in seen:
                    seen.add(nxt)
                    stk.append((nxt, 0))
            else:
                stk.pop()
                order.append(cur)
    comp_seen = set()
    for n in reversed(order):
        if n in comp_seen:
            continue
        scc = []
        stk = [n]
        comp_seen.add(n)
        while stk:
            cur = stk.pop()
            scc.append(cur)
            for prv in rpadj[cur]:
                if prv not in comp_seen:
                    comp_seen.add(prv)
                    stk.append(prv)
        # Non-trivial SCC? Check if any subset of SCC (forming a strongly connected subgraph) violates winner.
        has_edge = len(scc) > 1 or (scc[0] in prod_adj[scc[0]])
        if not has_edge:
            continue
        # Exhaustively test all subsets of active colors present in SCC (if any sub-SCC achieves exact subset S, it's a losing lasso!).
        scc_set = set(scc)
        present = [c for c in colors if any(v in color_sets[c] for v, _ in scc)]
        # Enumerate subsets S of present that make winner LOSE!
        for mask in range(1 << len(present)):
            assign = {c: False for c in colors}
            for bi, c in enumerate(present):
                if (mask >> bi) & 1:
                    assign[c] = True
            p1_wins = eval_formula(psi, assign)
            if (winner == 1 and not p1_wins) or (winner == 2 and p1_wins):
                # Check if some non-trivial cycle inside scc_set avoids all forbidden colors and hits every color in S!
                forb = {c for c in present if not assign[c]}
                allowed = {x for x in scc_set if not any(x[0] in color_sets[c] for c in forb)}
                if not allowed:
                    continue
                # Find SCCs of allowed; a cycle hitting all colors in S exists iff some non-trivial SCC of allowed hits every color in S!
                a_adj = {x: [y for y in prod_adj[x] if y in allowed] for x in allowed}
                a_radj = {x: [] for x in allowed}
                for x, ys in a_adj.items():
                    for y in ys:
                        a_radj[y].append(x)
                aseen = set()
                aord = []
                for x in allowed:
                    if x in aseen:
                        continue
                    stk = [(x, 0)]
                    aseen.add(x)
                    while stk:
                        cur, idx = stk[-1]
                        if idx < len(a_adj[cur]):
                            stk[-1] = (cur, idx + 1)
                            nxt = a_adj[cur][idx]
                            if nxt not in aseen:
                                aseen.add(nxt)
                                stk.append((nxt, 0))
                        else:
                            stk.pop()
                            aord.append(cur)
                acomp = set()
                for x in reversed(aord):
                    if x in acomp:
                        continue
                    ascc = []
                    stk = [x]
                    acomp.add(x)
                    while stk:
                        cur = stk.pop()
                        ascc.append(cur)
                        for prv in a_radj[cur]:
                            if prv not in acomp:
                                acomp.add(prv)
                                stk.append(prv)
                    if len(ascc) == 1 and ascc[0] not in a_adj[ascc[0]]:
                        continue
                    if all(any(v in color_sets[c] for v, _ in ascc) for c in present if assign[c]):
                        raise AssertionError(
                            f"Counter-lasso found! winner={winner}, v0={v0}, bad_assign={assign}, scc_size={len(ascc)}"
                        )


def suite2_emerson_lei_and_end_to_end():
    rng = random.Random(151108334)
    # 1. Test non-DNF/non-CNF nested formulas on 24 random 3-color games (every vertex verified against ALL opponent cycles!).
    formulas = [
        ("and", ("xor", ("var", 0), ("var", 1)), ("or", ("not", ("var", 2)), ("and", ("var", 0), ("var", 1)))),
        ("and", ("iff", ("var", 0), ("var", 1)), ("not", ("var", 2))),
        ("xor", ("var", 0), ("xor", ("var", 1), ("var", 2))),
        ("or", ("and", ("var", 0), ("not", ("var", 1))), ("iff", ("var", 1), ("var", 2))),
    ]
    total_verts_checked = 0
    for ti in range(24):
        nv = rng.randrange(3, 6)
        verts = list(range(nv))
        owner = {v: rng.randrange(1, 3) for v in verts}
        adj = {}
        for v in verts:
            deg = rng.randrange(1, 3)
            adj[v] = sorted(rng.sample(verts, min(deg, nv)))
        csets = {c: {v for v in verts if rng.randrange(3) == 0} for c in (0, 1, 2)}
        psi = formulas[rng.randrange(len(formulas))]
        W1, W2, m1, m2 = solve_emerson_lei(verts, owner, adj, csets, [0, 1, 2], psi, {})
        assert W1 | W2 == set(verts) and not (W1 & W2)
        for v in verts:
            if v in W1:
                verify_strategy_vs_all_memoryless_opponents(verts, owner, adj, csets, [0, 1, 2], psi, v, 1, m1)
            else:
                verify_strategy_vs_all_memoryless_opponents(verts, owner, adj, csets, [0, 1, 2], psi, v, 2, m2)
            total_verts_checked += 1

    # 1b. Explicit regression game for sigma_pbar j' < j reset (P1 can jump from R_pbar_2 into A_1!):
    # Color 0 on v0 (P1 wins iff NOT c0 AND NOT c1? Use psi = (c0 AND c1) so p=1, pbar=2;
    # P2 peels v0 (no c0) into A_1={0} and v1 (no c1, P1 has edge 1->0 AND 1->1!) into A_2={1}).
    reg_verts = [0, 1]
    reg_owner = {0: 1, 1: 1}
    reg_adj = {0: [0], 1: [0, 1]}
    reg_csets = {0: {1}, 1: {0}}
    reg_psi = ("and", ("var", 0), ("var", 1))
    rW1, rW2, rm1, rm2 = solve_emerson_lei(reg_verts, reg_owner, reg_adj, reg_csets, [0, 1], reg_psi, {})
    assert rW2 == {0, 1} and not rW1
    verify_strategy_vs_all_memoryless_opponents(reg_verts, reg_owner, reg_adj, reg_csets, [0, 1], reg_psi, 1, 2, rm2)
    # Also test a 3-vertex variant where A_1 contains a non-R_pbar vertex entered from R_pbar_2!
    reg3_verts = [0, 1, 2]
    reg3_owner = {0: 2, 1: 1, 2: 1}
    reg3_adj = {0: [0], 1: [0], 2: [1, 2]}
    reg3_csets = {0: {2}, 1: {0, 1}}
    r3W1, r3W2, r3m1, r3m2 = solve_emerson_lei(reg3_verts, reg3_owner, reg3_adj, reg3_csets, [0, 1], reg_psi, {})
    assert r3W2 == {0, 1, 2} and not r3W1
    verify_strategy_vs_all_memoryless_opponents(reg3_verts, reg3_owner, reg3_adj, reg3_csets, [0, 1], reg_psi, 2, 2, r3m2)

    # 2. End-to-end heterogeneous game combining WMP(2, < 1/2), Inf(<= 0), Sup(>= 1), LimInf(< 0), LimSup(>= 1)
    # under non-DNF/CNF formula: (WMP XOR Sup) AND (LimSup IFF NOT LimInf) AND Inf!
    g_verts = [0, 1, 2]
    g_owner = {0: 1, 1: 2, 2: 1}
    g_edges = {
        0: [(1, (-1, 0, 0, -1, 0)), (2, (1, 0, 1, 0, 1))],
        1: [(0, (1, 0, 0, -1, 0)), (2, (-1, 1, 0, 0, 0))],
        2: [(0, (0, 0, 0, -1, 1)), (1, (1, 0, 0, 0, 0))],
    }
    # Trackers: 0=WMP(2,<1/2) [neg], 1=Inf(<=0) [some!], 2=Sup(>=1) [some], 3=LimInf(<0) [io!], 4=LimSup(>=1) [io]
    k1 = tracker_isl_kind("Inf", "<=")
    k2 = tracker_isl_kind("Sup", ">=")
    k3 = tracker_isl_kind("LimInf", "<")
    k4 = tracker_isl_kind("LimSup", ">=")
    assert (k1, k2, k3, k4) == ("some", "some", "io", "io")
    start = (0, (0, 0), 0, 0, 0, 0)
    p_verts = []
    p_owner = {}
    p_adj = {}
    seen = {start}
    q = collections.deque([start])
    while q:
        st = q.popleft()
        p_verts.append(st)
        v, t0, t1, t2, t3, t4 = st
        p_owner[st] = g_owner[v]
        nxts = []
        for u, ws in g_edges[v]:
            nt0 = tracker_wmp_step(t0, ws[0], 2, 1, 2, "<")
            nt1 = tracker_isl_step(k1, t1, ws[1], 0, 1, "<=")
            nt2 = tracker_isl_step(k2, t2, ws[2], 1, 1, ">=")
            nt3 = tracker_isl_step(k3, t3, ws[3], 0, 1, "<")
            nt4 = tracker_isl_step(k4, t4, ws[4], 1, 1, ">=")
            nst = (u, nt0, nt1, nt2, nt3, nt4)
            nxts.append(nst)
            if nst not in seen:
                seen.add(nst)
                q.append(nst)
        p_adj[st] = nxts
    csets = {
        0: {st for st in p_verts if st[1] == "BETA"},
        1: {st for st in p_verts if st[2] == 1},
        2: {st for st in p_verts if st[3] == 1},
        3: {st for st in p_verts if st[4] == 1},
        4: {st for st in p_verts if st[5] == 1},
    }
    # Atom truth values: 0 -> not c0, 1 -> c1 (some), 2 -> c2 (some), 3 -> c3 (io), 4 -> c4 (io).
    psi_e2e = (
        "and",
        ("and", ("xor", ("not", ("var", 0)), ("var", 2)), ("iff", ("var", 4), ("not", ("var", 3)))),
        ("var", 1),
    )
    W1, W2, m1, m2 = solve_emerson_lei(p_verts, p_owner, p_adj, csets, [0, 1, 2, 3, 4], psi_e2e, {})
    assert W1 | W2 == set(p_verts) and not (W1 & W2)
    if start in W1:
        verify_strategy_vs_all_memoryless_opponents(p_verts, p_owner, p_adj, csets, [0, 1, 2, 3, 4], psi_e2e, start, 1, m1)
        win_tag = "P1"
    else:
        verify_strategy_vs_all_memoryless_opponents(p_verts, p_owner, p_adj, csets, [0, 1, 2, 3, 4], psi_e2e, start, 2, m2)
        win_tag = "P2"
    print(f"PASS Suite 2: 24 random nested-Boolean 3-color games ({total_verts_checked} verts) + 2 peel-reset regressions + 5-dim WISL e2e ({len(p_verts)} prod states, winner={win_tag})")


def suite3_recurrence_bounds():
    # Exact check of T(N, k) <= (3*k*N)^k * B and mu(N, k) <= (3*max(N,k))^k.
    for N in (1, 2, 5, 10, 50):
        T_prev = 1  # B = 1
        mu_prev = 1
        for k in range(1, 9):
            T_cur = N * k * (T_prev + 1) + 1
            # Direct power (3*k*N)^k without ** operator:
            pow_T = 1
            for _ in range(k):
                pow_T *= 3 * k * N
            assert T_cur <= pow_T, f"T fail N={N} k={k}"
            D = N if N >= k else k
            mu_cur = D * (2 + mu_prev)
            pow_mu = 1
            for _ in range(k):
                pow_mu *= 3 * D
            assert mu_cur <= pow_mu, f"mu fail N={N} k={k}"
            T_prev = T_cur
            mu_prev = mu_cur
    print("PASS Suite 3: Exact time T(N,k) and memory mu(N,k) recurrence bounds (N<=50, k<=8)")


def suite4_ast_audit():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("f" + "loat", "com" + "plex"):
            bad.append(("bad_const", node.lineno))
        elif isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Div, ast.FloorDiv, ast.Pow, ast.Mod)):
            bad.append(("bad_op", node.lineno, type(node.op).__name__))
        elif isinstance(node, ast.Name) and node.id in ("f" + "loat", "com" + "plex", "Deci" + "mal", "ev" + "al", "ex" + "ec"):
            bad.append(("bad_name", node.lineno))
    assert not bad, f"AST_BAD: {bad}"
    print("PASS Suite 4: AST_BAD: []")


def main():
    suite1_wmp_tracker_exact()
    suite2_emerson_lei_and_end_to_end()
    suite3_recurrence_bounds()
    suite4_ast_audit()
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
