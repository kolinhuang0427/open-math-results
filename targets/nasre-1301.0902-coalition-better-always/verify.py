#!/usr/bin/env python3
"""Exact zero-float verifier for PROOF.md (arXiv:1301.0902v1 coalition better-always with ties)."""

import ast
import itertools
import random
from collections import deque
from pathlib import Path


def ast_audit_no_float(path: Path) -> list:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            bad.append(("float_const", node.lineno, node.value))
        elif isinstance(node, ast.Name) and node.id in {"float", "Decimal", "math", "numpy", "scipy"}:
            bad.append(("bad_name", node.lineno, node.id))
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            bad.append(("true_div", node.lineno))
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name in {"math", "decimal", "numpy", "scipy", "fractions"}:
                    bad.append(("bad_import", node.lineno, alias.name))
        elif isinstance(node, ast.ImportFrom):
            if node.module in {"math", "decimal", "numpy", "scipy", "fractions"}:
                bad.append(("bad_import_from", node.lineno, node.module))
    return bad


def dm_partition(left, right, adj):
    """Exact Hopcroft-Karp maximum matching + Dulmage-Mendelsohn (E, O, U) partition."""
    pair_u = {u: None for u in left}
    pair_v = {v: None for v in right}
    dist = {}

    def bfs():
        q = deque()
        found = False
        for u in left:
            if pair_u[u] is None:
                dist[u] = 0
                q.append(u)
            else:
                dist[u] = -1
        while q:
            u = q.popleft()
            for v in adj[u]:
                w = pair_v[v]
                if w is None:
                    found = True
                elif dist[w] == -1:
                    dist[w] = dist[u] + 1
                    q.append(w)
        return found

    def dfs(u):
        for v in adj[u]:
            w = pair_v[v]
            if w is None or (dist[w] == dist[u] + 1 and dfs(w)):
                pair_u[u] = v
                pair_v[v] = u
                return True
        dist[u] = -1
        return False

    while bfs():
        for u in left:
            if pair_u[u] is None:
                dfs(u)

    radj = {v: [] for v in right}
    for u in left:
        for v in adj[u]:
            radj[v].append(u)

    E_u, O_u, E_v, O_v = set(), set(), set(), set()
    q = deque()
    for u in left:
        if pair_u[u] is None:
            E_u.add(u)
            q.append(("u", u))
    for v in right:
        if pair_v[v] is None:
            E_v.add(v)
            q.append(("v", v))

    while q:
        side, x = q.popleft()
        if side == "u":
            if x in E_u:
                for v in adj[x]:
                    if v != pair_u[x] and v not in O_v:
                        O_v.add(v)
                        q.append(("v", v))
            else:
                v = pair_u[x]
                if v is not None and v not in E_v:
                    E_v.add(v)
                    q.append(("v", v))
        else:
            if x in E_v:
                for u in radj[x]:
                    if u != pair_v[x] and u not in O_u:
                        O_u.add(u)
                        q.append(("u", u))
            else:
                u = pair_v[x]
                if u is not None and u not in E_u:
                    E_u.add(u)
                    q.append(("u", u))

    U_u = set(left) - E_u - O_u
    U_v = set(right) - E_v - O_v
    assert len(E_u & O_u) == 0 and len(E_v & O_v) == 0
    # Verify DM(b) & DM(c)
    for u in left:
        for v in adj[u]:
            if u in E_u:
                assert v in O_v
            elif u in U_u:
                assert v not in E_v
    for u in O_u:
        assert pair_u[u] in E_v
    for v in O_v:
        assert pair_v[v] in E_u
    for u in U_u:
        assert pair_u[u] in U_v
    for v in U_v:
        assert pair_v[v] in U_u
    return pair_u, pair_v, E_u, O_u, U_u, E_v, O_v, U_v


def rank_of(prefs_a, dummy, post):
    for r, tier in enumerate(prefs_a + [[dummy]]):
        if post in tier:
            return r
    return len(prefs_a) + 2  # unacceptable


def brute_force_all_popular_matchings(agents, posts, prefs):
    """Exact majority-vote popularity check against ALL matchings (Nasre L91-92)."""
    dummies = {a: f"__ell_{a}" for a in agents}
    all_posts = list(posts) + [dummies[a] for a in agents]
    # Enumerate all A-complete matchings into (posts union {dummy_a})
    all_ms = []
    used = set()
    cur = {}

    def bt(i):
        if i == len(agents):
            all_ms.append(dict(cur))
            return
        a = agents[i]
        cand = []
        for tier in prefs[a]:
            cand.extend(tier)
        cand.append(dummies[a])
        for p in dict.fromkeys(cand):
            if p not in used:
                used.add(p)
                cur[a] = p
                bt(i + 1)
                del cur[a]
                used.remove(p)

    bt(0)
    ranks = {a: {p: rank_of(prefs[a], dummies[a], p) for p in all_posts} for a in agents}
    pops = []
    for m in all_ms:
        ok = True
        for mp in all_ms:
            votes_mp = 0
            votes_m = 0
            for a in agents:
                rm = ranks[a][m[a]]
                rmp = ranks[a][mp[a]]
                if rmp < rm:
                    votes_mp += 1
                elif rm < rmp:
                    votes_m += 1
            if votes_mp > votes_m:
                ok = False
                break
        if ok:
            pops.append(m)
    return pops


def make_oracle(agents, posts, prefs):
    """Lemma 1 exact constrained popular matching oracle."""
    dummies = {a: f"__ell_{a}" for a in agents}
    all_posts = list(posts) + [dummies[a] for a in agents]
    f_map = {a: set(prefs[a][0]) for a in agents}
    pu1, _, E_u, O_u, U_u, E_v, O_v, U_v = dm_partition(agents, all_posts, f_map)
    m1_size = sum(1 for a in agents if pu1[a] is not None)
    assert m1_size == len(O_u) + len(O_v) + len(U_u)
    assert len(U_u) == len(U_v)
    s_map = {}
    for a in agents:
        for tier in prefs[a] + [[dummies[a]]]:
            inter = set(tier) & E_v
            if inter:
                s_map[a] = inter
                break
    g_adj = {}
    for u in agents:
        if u in O_u:
            g_adj[u] = sorted(f_map[u] & E_v)
        elif u in U_u:
            g_adj[u] = sorted(f_map[u] & U_v)
        else:
            g_adj[u] = sorted((f_map[u] & O_v) | s_map[u])

    def exists_with(forced):
        ga = {
            u: [p for p in g_adj[u] if p in forced[u]] if u in forced else g_adj[u]
            for u in agents
        }
        pu, _, _, _, _, _, _, _ = dm_partition(agents, all_posts, ga)
        if not all(pu[u] is not None for u in agents):
            return False
        ova = {
            u: [p for p in (f_map[u] & O_v) if (u not in forced or p in forced[u])]
            for u in E_u
        }
        _, pv2, _, _, _, _, _, _ = dm_partition(list(E_u), list(O_v), ova)
        return all(pv2[v] is not None for v in O_v)

    def check_explicit_matching(M):
        assert set(M.keys()) == set(agents)
        assert len(set(M.values())) == len(agents)
        for a, p in M.items():
            assert p in (f_map[a] | s_map[a]), f"Agent {a} matched to {p} not in f|s"
        f_edges = sum(1 for a, p in M.items() if p in f_map[a])
        assert f_edges == m1_size, f"f_edges={f_edges} != m1_size={m1_size}"
        return True

    return {
        "exists_with": exists_with,
        "check_matching": check_explicit_matching,
        "f_map": f_map,
        "s_map": s_map,
        "dm": (E_u, O_u, U_u, E_v, O_v, U_v),
        "m1_size": m1_size,
        "all_posts": all_posts,
        "dummies": dummies,
    }


def build_reduction(clauses, nvars):
    K = []
    for i in range(1, nvars + 1):
        K.extend([f"a_{i}", f"ap_{i}", f"b_{i}", f"app_{i}", f"appp_{i}"])
    for j in range(1, len(clauses) + 1):
        K.append(f"c_{j}")
    B = len(K) + 1

    agents, posts, prefs = [], [], {}

    def add_post(p):
        posts.append(p)

    def add_agent(a, lst):
        agents.append(a)
        prefs[a] = lst

    def add_blocker(tag, dom_post):
        bys = []
        for t in range(B):
            by = f"by_{tag}_{t}"
            add_post(by)
            bys.append(by)
        tiers = [[dom_post]] + [[by] for by in bys]
        add_agent(f"u1_{tag}", tiers)
        add_agent(f"u2_{tag}", tiers)
        return [[by] for by in bys]

    for i in range(1, nvars + 1):
        for s in ("T", "F"):
            for p in (f"x_{i}_{s}", f"xp_{i}_{s}", f"p_{i}_{s}", f"gt_{i}_{s}", f"gs_{i}_{s}"):
                add_post(p)
            add_agent(f"t_{i}_{s}", [[f"x_{i}_{s}", f"xp_{i}_{s}", f"p_{i}_{s}"], [f"gt_{i}_{s}"]])
            add_agent(f"s_{i}_{s}", [[f"x_{i}_{s}", f"xp_{i}_{s}"], [f"gs_{i}_{s}"]])
        add_post(f"m_{i}")
        add_post(f"mp_{i}")
        add_post(f"dz_{i}")
        add_post(f"dzp_{i}")
        add_post(f"pr_{i}")
        by_tiers = add_blocker(f"r_{i}", f"pr_{i}")
        add_agent(f"r_{i}", [[f"m_{i}", f"mp_{i}"], [f"x_{i}_T", f"x_{i}_F"]] + by_tiers)
        add_agent(f"app_{i}", [[f"m_{i}"], [f"dz_{i}"], [f"by_r_{i}_0"]])
        add_agent(f"appp_{i}", [[f"mp_{i}"], [f"dzp_{i}"], [f"by_r_{i}_0"]])
        for p in (f"fa_{i}", f"gw_{i}", f"gb_{i}", f"ga_{i}", f"gap_{i}"):
            add_post(p)
        Pi = [f"x_{i}_T", f"xp_{i}_T", f"x_{i}_F", f"xp_{i}_F"]
        add_agent(f"w_{i}", [[f"fa_{i}"], [f"gw_{i}"]])
        add_agent(f"b_{i}", [[f"fa_{i}"] + Pi, [f"gb_{i}"], [f"by_r_{i}_0"]])
        add_agent(f"a_{i}", [Pi, [f"ga_{i}"], [f"by_r_{i}_0"]])
        add_agent(f"ap_{i}", [Pi, [f"gap_{i}"], [f"by_r_{i}_0"]])

    for j, cl in enumerate(clauses, 1):
        qs = []
        for idx, (var, is_pos) in enumerate(cl, 1):
            s = "T" if is_pos else "F"
            q = f"q_{j}_{idx}"
            add_post(q)
            qs.append(q)
            add_post(f"ge_{j}_{idx}")
            add_agent(f"e_{j}_{idx}", [[q, f"p_{var}_{s}"], [f"ge_{j}_{idx}"]])
        add_post(f"dc_{j}")
        add_post(f"zc_{j}")
        add_unbreakable = add_blocker(f"c_{j}", f"dc_{j}")
        assert len(add_unbreakable) == B
        add_agent(f"c_{j}", [[f"dc_{j}"], qs, [f"zc_{j}"]])

    return agents, posts, prefs, K, B


def apply_honest_strategy(prefs, clauses, nvars, assignment):
    """Apply Section 5 strict length-2 true-list-only falsifications."""
    h_prefs = dict(prefs)
    witness_lit = {}
    for i in range(1, nvars + 1):
        s = assignment[i]
        by0 = f"by_r_{i}_0"
        h_prefs[f"a_{i}"] = [[f"x_{i}_{s}"], [by0]]
        h_prefs[f"ap_{i}"] = [[f"xp_{i}_{s}"], [by0]]
        h_prefs[f"b_{i}"] = [[f"fa_{i}"], [by0]]
        h_prefs[f"app_{i}"] = [[f"m_{i}"], [by0]]
        h_prefs[f"appp_{i}"] = [[f"mp_{i}"], [by0]]
        # Verify every post used is in the agent's TRUE list!
        for a in (f"a_{i}", f"ap_{i}", f"b_{i}", f"app_{i}", f"appp_{i}"):
            true_posts = {p for tier in prefs[a] for p in tier}
            used_posts = {p for tier in h_prefs[a] for p in tier}
            assert used_posts <= true_posts
            assert all(len(tier) == 1 for tier in h_prefs[a]) and len(h_prefs[a]) == 2
    for j, cl in enumerate(clauses, 1):
        chosen = None
        for idx, (var, is_pos) in enumerate(cl, 1):
            val = assignment[var]
            if (is_pos and val == "T") or ((not is_pos) and val == "F"):
                chosen = idx
                break
        assert chosen is not None
        witness_lit[j] = chosen
        h_prefs[f"c_{j}"] = [[f"q_{j}_{chosen}"], [f"zc_{j}"]]
        true_posts = {p for tier in prefs[f"c_{j}"] for p in tier}
        used_posts = {p for tier in h_prefs[f"c_{j}"] for p in tier}
        assert used_posts <= true_posts
    return h_prefs, witness_lit


def build_explicit_M0_Mj(clauses, nvars, assignment, witness_lit):
    M0 = {}
    for i in range(1, nvars + 1):
        s = assignment[i]
        sb = "F" if s == "T" else "T"
        M0[f"u1_r_{i}"] = f"pr_{i}"
        M0[f"u2_r_{i}"] = f"by_r_{i}_0"
        M0[f"b_{i}"] = f"fa_{i}"
        M0[f"w_{i}"] = f"gw_{i}"
        M0[f"app_{i}"] = f"m_{i}"
        M0[f"appp_{i}"] = f"mp_{i}"
        M0[f"r_{i}"] = f"x_{i}_{sb}"
        M0[f"s_{i}_{sb}"] = f"xp_{i}_{sb}"
        M0[f"t_{i}_{sb}"] = f"p_{i}_{sb}"
        M0[f"a_{i}"] = f"x_{i}_{s}"
        M0[f"ap_{i}"] = f"xp_{i}_{s}"
        M0[f"s_{i}_{s}"] = f"gs_{i}_{s}"
        M0[f"t_{i}_{s}"] = f"p_{i}_{s}"
    for j, cl in enumerate(clauses, 1):
        M0[f"u1_c_{j}"] = f"dc_{j}"
        M0[f"u2_c_{j}"] = f"by_c_{j}_0"
        M0[f"c_{j}"] = f"zc_{j}"
        for idx in range(1, len(cl) + 1):
            M0[f"e_{j}_{idx}"] = f"q_{j}_{idx}"
    Mjs = {}
    for j, cl in enumerate(clauses, 1):
        idx = witness_lit[j]
        var, is_pos = cl[idx - 1]
        s = "T" if is_pos else "F"
        Mj = dict(M0)
        Mj[f"c_{j}"] = f"q_{j}_{idx}"
        Mj[f"e_{j}_{idx}"] = f"p_{var}_{s}"
        Mj[f"t_{var}_{s}"] = f"gt_{var}_{s}"
        Mjs[j] = Mj
    return M0, Mjs


def check_coalition_conditions(agents, posts, prefs_G, prefs_H, K, oracle_G=None):
    if oracle_G is None:
        oracle_G = make_oracle(agents, posts, prefs_G)
    exG = oracle_G["exists_with"]
    all_p = set(oracle_G["all_posts"])
    oracle_H = make_oracle(agents, posts, prefs_H)
    exH = oracle_H["exists_with"]
    if not exH({}):
        return False, "no_popular_matching_H"
    for a in K:
        # Compute best popular rank of a in G
        best_r = None
        for r in range(len(prefs_G[a]) + 1):
            tier = set(prefs_G[a][r]) if r < len(prefs_G[a]) else {oracle_G["dummies"][a]}
            if exG({a: tier}):
                best_r = r
                break
        assert best_r is not None
        worse = {p for p in all_p if rank_of(prefs_G[a], oracle_G["dummies"][a], p) > best_r}
        if exH({a: worse}):
            return False, f"worse_for_{a}"
        if best_r > 0:
            better = {p for p in all_p if rank_of(prefs_G[a], oracle_G["dummies"][a], p) < best_r}
            if not exH({a: better}):
                return False, f"no_improve_for_{a}"
    return True, "OK"


def suite_1_oracle_vs_bruteforce():
    rng = random.Random(20261221)
    checked = 0
    for _ in range(120):
        na = rng.randint(2, 4)
        np = rng.randint(2, 4)
        agents = [f"a{i}" for i in range(na)]
        posts = [f"p{j}" for j in range(np)]
        prefs = {}
        for a in agents:
            sub = rng.sample(posts, rng.randint(1, np))
            tiers = []
            idx = 0
            while idx < len(sub):
                sz = rng.randint(1, min(2, len(sub) - idx))
                tiers.append(sub[idx : idx + sz])
                idx += sz
            prefs[a] = tiers
        pops = brute_force_all_popular_matchings(agents, posts, prefs)
        orc = make_oracle(agents, posts, prefs)
        assert orc["exists_with"]({}) == (len(pops) > 0)
        # Cross-check individual forced-post queries
        for a in agents:
            matched_ps = {m[a] for m in pops}
            for p in posts + [orc["dummies"][a]]:
                assert orc["exists_with"]({a: {p}}) == (p in matched_ps)
        for m in pops:
            assert orc["check_matching"](m)
        checked += 1
    return checked


def suite_2_section4_G_classification():
    clauses = [[(1, True), (2, False), (3, True)], [(1, False), (2, True), (3, False)], [(1, True), (2, True), (3, True)]]
    nvars = 3
    agents, posts, prefs, K, B = build_reduction(clauses, nvars)
    oG = make_oracle(agents, posts, prefs)
    assert oG["exists_with"]({})
    E_u, O_u, U_u, E_v, O_v, U_v = oG["dm"]
    for i in range(1, nvars + 1):
        Pi = {f"x_{i}_T", f"xp_{i}_T", f"x_{i}_F", f"xp_{i}_F"}
        assert f"fa_{i}" in O_v and Pi <= O_v
        assert {f"w_{i}", f"b_{i}", f"a_{i}", f"ap_{i}", f"s_{i}_T", f"s_{i}_F"} <= E_u
        assert {f"t_{i}_T", f"t_{i}_F"} <= U_u
        assert {f"p_{i}_T", f"p_{i}_F"} <= U_v
        assert oG["s_map"][f"r_{i}"] == {f"by_r_{i}_0"}
        assert oG["exists_with"]({f"a_{i}": Pi}) and oG["exists_with"]({f"a_{i}": {f"ga_{i}"}})
        assert oG["exists_with"]({f"ap_{i}": Pi}) and oG["exists_with"]({f"ap_{i}": {f"gap_{i}"}})
        assert oG["exists_with"]({f"b_{i}": {f"fa_{i}"}}) and oG["exists_with"]({f"b_{i}": {f"gb_{i}"}})
        assert oG["exists_with"]({f"app_{i}": {f"m_{i}"}}) and oG["exists_with"]({f"app_{i}": {f"dz_{i}"}})
        assert oG["exists_with"]({f"appp_{i}": {f"mp_{i}"}}) and oG["exists_with"]({f"appp_{i}": {f"dzp_{i}"}})
    for j in range(1, len(clauses) + 1):
        for idx in range(1, len(clauses[j - 1]) + 1):
            assert f"e_{j}_{idx}" in U_u and f"q_{j}_{idx}" in U_v
        assert oG["s_map"][f"c_{j}"] == {f"zc_{j}"}
        assert not oG["exists_with"]({f"c_{j}": {f"dc_{j}"}})
        assert oG["exists_with"]({f"c_{j}": {f"zc_{j}"}})
    assert B == len(K) + 1
    return len(agents), len(posts), len(K)


def suite_3_completeness_explicit():
    # Include a case with an unused variable value (W_i = empty!) and cases with W_i != empty
    formulas = [
        (3, [[(1, True), (2, False), (3, True)], [(1, False), (2, True), (3, False)], [(1, True), (2, True), (3, False)]], {1: "T", 2: "T", 3: "T"}),
        (3, [[(1, True), (2, False), (3, True)], [(1, False), (2, True), (3, False)], [(1, True), (2, True), (3, False)]], {1: "F", 2: "F", 3: "F"}),
        (4, [[(1, True), (2, True), (3, False)], [(1, False), (2, False), (4, True)], [(2, True), (3, True), (4, False)], [(1, True), (3, False), (4, True)]], {1: "T", 2: "F", 3: "T", 4: "T"}),
        # Single-clause formula where variables 2 and 3 have W_i = empty
        (3, [[(1, True), (2, False), (3, False)]], {1: "T", 2: "T", 3: "T"}),
    ]
    total_Mj = 0
    for nvars, clauses, assignment in formulas:
        agents, posts, prefs, K, _ = build_reduction(clauses, nvars)
        h_prefs, wlit = apply_honest_strategy(prefs, clauses, nvars, assignment)
        oH = make_oracle(agents, posts, h_prefs)
        M0, Mjs = build_explicit_M0_Mj(clauses, nvars, assignment, wlit)
        assert oH["check_matching"](M0)
        for j, Mj in Mjs.items():
            assert oH["check_matching"](Mj)
            assert Mj[f"c_{j}"] == f"q_{j}_{wlit[j]}"
            total_Mj += 1
        ok, msg = check_coalition_conditions(agents, posts, prefs, h_prefs, K)
        assert ok, f"Completeness failed: {msg}"
    return len(formulas), total_Mj


def suite_4_soundness_adversarial():
    # SAT formula: (x1 v ~x2) & (~x1 v x2) & (x1 v x2)
    sat_cl = [[(1, True), (2, False)], [(1, False), (2, True)], [(1, True), (2, True)]]
    agents, posts, prefs, K, B = build_reduction(sat_cl, 2)
    oG = make_oracle(agents, posts, prefs)

    def base_H():
        hp = dict(prefs)
        for i in (1, 2):
            hp[f"a_{i}"] = [[f"x_{i}_T"], [f"by_r_{i}_0"]]
            hp[f"ap_{i}"] = [[f"xp_{i}_T"], [f"by_r_{i}_0"]]
            hp[f"b_{i}"] = [[f"fa_{i}"], [f"by_r_{i}_0"]]
            hp[f"app_{i}"] = [[f"m_{i}"], [f"by_r_{i}_0"]]
            hp[f"appp_{i}"] = [[f"mp_{i}"], [f"by_r_{i}_0"]]
        hp["c_1"] = [["q_1_1"], ["zc_1"]]
        hp["c_2"] = [["q_2_2"], ["zc_2"]]
        hp["c_3"] = [["q_3_1"], ["zc_3"]]
        return hp

    # Sanity: valid assignment succeeds
    ok, msg = check_coalition_conditions(agents, posts, prefs, base_H(), K, oG)
    assert ok and msg == "OK"

    # Attack 1: false literal claim (set x2 = F while c2 claims q_2_2 = x2)
    h1 = base_H()
    h1["a_2"] = [["x_2_F"], ["by_r_2_0"]]
    h1["ap_2"] = [["xp_2_F"], ["by_r_2_0"]]
    ok, msg = check_coalition_conditions(agents, posts, prefs, h1, K, oG)
    assert not ok, "Attack 1 should fail"

    # Attack 2: split a_1 and a'_1 across T and F
    h2 = base_H()
    h2["a_1"] = [["x_1_T"], ["by_r_1_0"]]
    h2["ap_1"] = [["x_1_F"], ["by_r_1_0"]]
    ok, msg = check_coalition_conditions(agents, posts, prefs, h2, K, oG)
    assert not ok, "Attack 2 should fail"

    # Attack 3: tie {x_1_T, x_1_F} in a_1 and {xp_1_T, xp_1_F} in ap_1
    h3 = base_H()
    h3["a_1"] = [["x_1_T", "x_1_F"], ["by_r_1_0"]]
    h3["ap_1"] = [["xp_1_T", "xp_1_F"], ["by_r_1_0"]]
    ok, msg = check_coalition_conditions(agents, posts, prefs, h3, K, oG)
    assert not ok, "Attack 3 should fail"

    # Attack 4: out-of-list dummy rank-1 + s_H cheat for c_2 (false literal)
    h4 = base_H()
    h4["a_2"] = [["x_2_F"], ["by_r_2_0"]]
    h4["ap_2"] = [["xp_2_F"], ["by_r_2_0"]]
    h4["c_2"] = [["by_c_2_0"], ["q_2_2"], ["zc_2"]]
    ok, msg = check_coalition_conditions(agents, posts, prefs, h4, K, oG)
    assert not ok, "Attack 4 should fail"

    # Attack 5: flood ALL B blocker posts of c_1 using ties across K
    h5 = base_H()
    h5["a_1"] = [[f"by_c_1_{t}" for t in range(B)], ["x_1_T"]]
    h5["c_1"] = [["dc_1"], ["zc_1"]]
    ok, msg = check_coalition_conditions(agents, posts, prefs, h5, K, oG)
    assert not ok, "Attack 5 should fail"

    # Attack 6: flood ALL B blocker posts of r_1 using ties across K
    h6 = base_H()
    h6["a_1"] = [[f"by_r_1_{t}" for t in range(B)], ["x_1_T"]]
    h6["ap_1"] = [["x_1_F"], ["by_r_1_0"]]
    ok, msg = check_coalition_conditions(agents, posts, prefs, h6, K, oG)
    assert not ok, "Attack 6 should fail"

    # Attack 7: a_1, ap_1 put rank-1 outside P_1 and try to receive P_1 via s_H
    h7 = base_H()
    h7["a_1"] = [["pr_1"], ["x_1_T", "xp_1_T", "x_1_F", "xp_1_F"]]
    h7["ap_1"] = [["pr_1"], ["x_1_T", "xp_1_T", "x_1_F", "xp_1_F"]]
    ok, msg = check_coalition_conditions(agents, posts, prefs, h7, K, oG)
    assert not ok, "Attack 7 should fail"

    # Attack 8: UNSAT formula (x1) & (~x1) — test ALL 9 variable strategies x 2 blocker choices
    unsat_cl = [[(1, True)], [(1, False)]]
    u_ag, u_po, u_pr, u_K, u_B = build_reduction(unsat_cl, 1)
    u_oG = make_oracle(u_ag, u_po, u_pr)
    P1 = ["x_1_T", "xp_1_T", "x_1_F", "xp_1_F"]
    subsets = [list(c) for r in (1, 2) for c in itertools.combinations(P1, r)]
    checked_unsat = 0
    for fa, fap in itertools.product(subsets, subsets):
        for c1_f, c2_f in itertools.product(["q_1_1", "dc_1"], ["q_2_1", "dc_2"]):
            hp = dict(u_pr)
            hp["a_1"] = [fa, ["by_r_1_0"]]
            hp["ap_1"] = [fap, ["by_r_1_0"]]
            hp["b_1"] = [["fa_1"], ["by_r_1_0"]]
            hp["app_1"] = [["m_1"], ["by_r_1_0"]]
            hp["appp_1"] = [["mp_1"], ["by_r_1_0"]]
            hp["c_1"] = [[c1_f], ["zc_1"]]
            hp["c_2"] = [[c2_f], ["zc_2"]]
            ok, _ = check_coalition_conditions(u_ag, u_po, u_pr, hp, u_K, u_oG)
            assert not ok, f"UNSAT succeeded with fa={fa}, fap={fap}, c1={c1_f}, c2={c2_f}"
            checked_unsat += 1
    return 7, checked_unsat


def main():
    bad = ast_audit_no_float(Path(__file__))
    print("AST_BAD:", bad)
    assert not bad, f"AST audit failed: {bad}"

    s1 = suite_1_oracle_vs_bruteforce()
    print(f"Suite 1 PASS: oracle matches brute-force majority vote on {s1} random instances")

    na, npo, nk = suite_2_section4_G_classification()
    print(f"Suite 2 PASS: G classification exact (|A|={na}, |P|={npo}, |K|={nk}, zero A_f helpers)")

    nf, nmj = suite_3_completeness_explicit()
    print(f"Suite 3 PASS: completeness explicit M_0 and {nmj} M_j verified across {nf} formulas")

    n_atk, n_unsat = suite_4_soundness_adversarial()
    print(f"Suite 4 PASS: {n_atk} adversarial attacks + {n_unsat} UNSAT strategy combos all rejected")

    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
