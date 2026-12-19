#!/usr/bin/env python3
"""
Exact zero-float verifier for Greco-Malizia-Palopoli-Scarcello (AIJ 2011, Table 3):
Polynomial-time exact DP (arbitrary binary-encoded rational weights, no small-values
assumption) for In-Core, Core-NonEmptiness separation oracle, and In-Kernel on
MC-nets of bounded incidence-graph treewidth (and hence agent-graph MC-nets and
graph games).

Uses fractions.Fraction exclusively (zero floats).
"""

import ast
import itertools
import random
from fractions import Fraction

# Rule states in the 3-state nice-TD DP
MUST_SAT = 0      # M: all seen vars match, commit all future vars match; +w_r already counted
NEED_VIOL = 1     # N: all seen vars match, commit >=1 future var violates; +0 counted
ALREADY_VIOL = 2  # A: >=1 seen var violates; +0 counted


def eval_mcnet(rules, S_set, n_players):
    """Exact TU characteristic function v(S) with v(empty) = 0 convention."""
    if not S_set:
        return Fraction(0)
    total = Fraction(0)
    for pos, neg, w in rules:
        if pos & neg:
            continue
        if pos.issubset(S_set) and neg.isdisjoint(S_set):
            total += w
    return total


def is_imputation(rules, x, n_players):
    vN = eval_mcnet(rules, set(range(n_players)), n_players)
    if sum(x, Fraction(0)) != vN:
        return False
    for u in range(n_players):
        if x[u] < eval_mcnet(rules, {u}, n_players):
            return False
    return True


def rule_matches_assign(pos, neg, assign):
    """Check whether partial assignment {u: 0/1} satisfies all literals of (pos, neg) in assign."""
    for u, b in assign.items():
        if u in pos and b == 0:
            return False
        if u in neg and b == 1:
            return False
    return True


def nice_td_max_excess(rules, x, td_nodes, root, pin_in=None, pin_out=None):
    """
    Exact 3-state nice-TD DP computing:
        max { v(S) - x(S) : S subseteq N, pin_in in S (if not None), pin_out not in S (if not None) }
    along with an attaining coalition S* (using exact Fraction arithmetic).

    td_nodes[t] is one of:
      ("leaf", bag_players, bag_rules)                 # empty bag expected: (), ()
      ("intro_p", bag_players, bag_rules, child, u)    # u in N added
      ("intro_r", bag_players, bag_rules, child, r)    # r in M added
      ("forget_p", bag_players, bag_rules, child, u)   # u in N removed
      ("forget_r", bag_players, bag_rules, child, r)   # r in M removed
      ("join", bag_players, bag_rules, c1, c2)         # identical bags

    Note: assumes pin_in is not None (so S is automatically nonempty; if pin_in is None,
    handles empty rules via C0 and excludes S=empty only by caller pinning i in S).
    Pre-filters unsatisfiable rules (pos & neg) and collects empty-pattern rules into C0.
    """
    n_players = len(x)
    clean_rules = {}
    C0 = Fraction(0)
    for idx, (pos, neg, w) in enumerate(rules):
        if pos & neg:
            continue
        if not pos and not neg:
            C0 += w
            continue
        clean_rules[idx] = (pos, neg, w)

    # DP tables: dp[t][(p_tuple, r_tuple)] = (best_val, witness_set_on_V_t)
    dp = {}

    def solve(t):
        node = td_nodes[t]
        kind = node[0]
        bp, br = node[1], node[2]  # sorted tuples
        table = {}

        if kind == "leaf":
            assert bp == () and br == ()
            table[((), ())] = (Fraction(0), frozenset())

        elif kind == "intro_p":
            _, _, _, c, u = node
            solve(c)
            ct = dp[c]
            u_idx = bp.index(u)
            allowed_b = (0, 1)
            if u == pin_in:
                allowed_b = (1,)
            elif u == pin_out:
                allowed_b = (0,)
            for b in allowed_b:
                for (cp, cr), (cval, cset) in ct.items():
                    # Build new player tuple
                    np_list = list(cp)
                    np_list.insert(u_idx, b)
                    np_t = tuple(np_list)
                    # Rules in br (== cr) adjacent to u: check match/violation
                    options = [[]]
                    ok = True
                    for r_pos, r_id in enumerate(br):
                        pos, neg, _ = clean_rules[r_id]
                        old_st = cr[r_pos]
                        viol = (u in pos and b == 0) or (u in neg and b == 1)
                        if viol:
                            if old_st == MUST_SAT:
                                ok = False
                                break
                            # Both NEED_VIOL and ALREADY_VIOL map to ALREADY_VIOL (both paid 0!)
                            new_st = ALREADY_VIOL
                        else:
                            new_st = old_st
                        options[0].append(new_st)
                    if not ok:
                        continue
                    nr_t = tuple(options[0])
                    nval = cval - (x[u] if b == 1 else Fraction(0))
                    nset = cset | ({u} if b == 1 else frozenset())
                    key = (np_t, nr_t)
                    if key not in table or nval > table[key][0]:
                        table[key] = (nval, nset)

        elif kind == "intro_r":
            _, _, _, c, r_id = node
            solve(c)
            ct = dp[c]
            r_idx = br.index(r_id)
            pos, neg, w = clean_rules[r_id]
            for (cp, cr), (cval, cset) in ct.items():
                assign = {bp[k]: cp[k] for k in range(len(bp))}
                matched = rule_matches_assign(pos, neg, assign)
                if matched:
                    candidates = ((MUST_SAT, w), (NEED_VIOL, Fraction(0)))
                else:
                    candidates = ((ALREADY_VIOL, Fraction(0)),)
                for st, delta in candidates:
                    nr_list = list(cr)
                    nr_list.insert(r_idx, st)
                    key = (cp, tuple(nr_list))
                    nval = cval + delta
                    if key not in table or nval > table[key][0]:
                        table[key] = (nval, cset)

        elif kind == "forget_p":
            _, _, _, c, u = node
            solve(c)
            ct = dp[c]
            cbp = td_nodes[c][1]
            u_idx = cbp.index(u)
            for (cp, cr), (cval, cset) in ct.items():
                np_t = cp[:u_idx] + cp[u_idx + 1:]
                key = (np_t, cr)
                if key not in table or cval > table[key][0]:
                    table[key] = (cval, cset)

        elif kind == "forget_r":
            _, _, _, c, r_id = node
            solve(c)
            ct = dp[c]
            cbr = td_nodes[c][2]
            r_idx = cbr.index(r_id)
            for (cp, cr), (cval, cset) in ct.items():
                st = cr[r_idx]
                if st == NEED_VIOL:
                    continue  # forbidden: promised violation never happened!
                nr_t = cr[:r_idx] + cr[r_idx + 1:]
                key = (cp, nr_t)
                if key not in table or cval > table[key][0]:
                    table[key] = (cval, cset)

        elif kind == "join":
            _, _, _, c1, c2 = node
            solve(c1)
            solve(c2)
            t1, t2 = dp[c1], dp[c2]
            # Index t2 by cp for fast join
            by_cp2 = {}
            for (cp2, cr2), v2 in t2.items():
                by_cp2.setdefault(cp2, []).append((cr2, v2))
            for (cp, cr1), (v1, s1) in t1.items():
                if cp not in by_cp2:
                    continue
                p_corr = sum((x[bp[k]] for k in range(len(bp)) if cp[k] == 1), Fraction(0))
                for cr2, (v2, s2) in by_cp2[cp]:
                    nr_list = []
                    r_corr = Fraction(0)
                    ok = True
                    for r_pos, r_id in enumerate(br):
                        a, b = cr1[r_pos], cr2[r_pos]
                        if a == MUST_SAT and b == MUST_SAT:
                            nr_list.append(MUST_SAT)
                            r_corr -= clean_rules[r_id][2]
                        elif a == NEED_VIOL and b == NEED_VIOL:
                            nr_list.append(NEED_VIOL)
                        elif (a, b) in (
                            (ALREADY_VIOL, ALREADY_VIOL),
                            (ALREADY_VIOL, NEED_VIOL),
                            (NEED_VIOL, ALREADY_VIOL),
                        ):
                            nr_list.append(ALREADY_VIOL)
                        else:
                            ok = False
                            break
                    if not ok:
                        continue
                    key = (cp, tuple(nr_list))
                    nval = v1 + v2 + p_corr + r_corr
                    if key not in table or nval > table[key][0]:
                        table[key] = (nval, s1 | s2)
        else:
            raise ValueError(kind)

        dp[t] = table

    solve(root)
    best_val, best_set = dp[root][((), ())]
    return best_val + C0, best_set


def verify_nice_td(rules, td_nodes, root, n_players):
    """Verify td_nodes is a valid nice tree decomposition of the incidence graph IG(M)."""
    active_rules = {idx: (pos | neg) for idx, (pos, neg, _) in enumerate(rules) if not (pos & neg) and (pos or neg)}
    seen_p_bags = {u: [] for u in range(n_players)}
    seen_r_bags = {r: [] for r in active_rules}
    edges_covered = set()
    adj = {}

    for t, node in td_nodes.items():
        bp, br = set(node[1]), set(node[2])
        for u in bp:
            seen_p_bags[u].append(t)
        for r in br:
            seen_r_bags[r].append(t)
        for u in bp:
            for r in br:
                if u in active_rules[r]:
                    edges_covered.add((u, r))
        adj.setdefault(t, set())
        if node[0] in ("intro_p", "intro_r", "forget_p", "forget_r"):
            c = node[3]
            adj[t].add(c)
            adj.setdefault(c, set()).add(t)
        elif node[0] == "join":
            c1, c2 = node[3], node[4]
            for c in (c1, c2):
                adj[t].add(c)
                adj.setdefault(c, set()).add(t)

    # Check every player & active rule appears in >= 1 bag and induces a connected subtree
    def is_connected(subset):
        if not subset:
            return False
        ss = set(subset)
        start = subset[0]
        vis = {start}
        stack = [start]
        while stack:
            cur = stack.pop()
            for nb in adj.get(cur, ()):
                if nb in ss and nb not in vis:
                    vis.add(nb)
                    stack.append(nb)
        return len(vis) == len(ss)

    for u, bags in seen_p_bags.items():
        assert is_connected(bags), f"Player {u} disconnected in TD"
    for r, bags in seen_r_bags.items():
        assert is_connected(bags), f"Rule {r} disconnected in TD"
    for r, vs in active_rules.items():
        for u in vs:
            assert (u, r) in edges_covered, f"Edge ({u}, {r}) not covered in TD"


def make_nice_path_td(player_order, rules):
    """Build a valid nice path/tree decomposition given an ordering of vertices of IG(M)
    or directly from a raw tree decomposition (list of (bag_p, bag_r), tree_edges)."""
    raise NotImplementedError


def raw_td_to_nice(raw_bags, raw_edges, root_id=0):
    """Convert any rooted tree decomposition (raw_bags[id] = (set_p, set_r)) into a nice TD
    with empty root bag and empty leaf bags, preserving exact treewidth!"""
    adj = {i: [] for i in raw_bags}
    for a, b in raw_edges:
        adj[a].append(b)
        adj[b].append(a)

    # Orient tree away from root_id
    children = {}
    def dfs(u, par):
        children[u] = [v for v in adj[u] if v != par]
        for v in children[u]:
            dfs(v, u)
    dfs(root_id, None)

    td = {}
    nxt = [0]
    def fresh(node):
        tid = nxt[0]
        nxt[0] += 1
        td[tid] = node
        return tid

    def transition(child_tid, cur_p, cur_r, tgt_p, tgt_r):
        # First forget extras, then introduce missing
        cp, cr = set(cur_p), set(cur_r)
        tp, tr = set(tgt_p), set(tgt_r)
        cur = child_tid
        for u in sorted(cp - tp):
            cp.remove(u)
            cur = fresh(("forget_p", tuple(sorted(cp)), tuple(sorted(cr)), cur, u))
        for r in sorted(cr - tr):
            cr.remove(r)
            cur = fresh(("forget_r", tuple(sorted(cp)), tuple(sorted(cr)), cur, r))
        for u in sorted(tp - cp):
            cp.add(u)
            cur = fresh(("intro_p", tuple(sorted(cp)), tuple(sorted(cr)), cur, u))
        for r in sorted(tr - cr):
            cr.add(r)
            cur = fresh(("intro_r", tuple(sorted(cp)), tuple(sorted(cr)), cur, r))
        return cur

    def build(u):
        bp, br = raw_bags[u]
        if not children[u]:
            leaf = fresh(("leaf", (), ()))
            return transition(leaf, set(), set(), bp, br)
        c_tids = []
        for v in children[u]:
            vt = build(v)
            vp, vr = raw_bags[v]
            c_tids.append(transition(vt, vp, vr, bp, br))
        cur = c_tids[0]
        for nxt_c in c_tids[1:]:
            cur = fresh(("join", tuple(sorted(bp)), tuple(sorted(br)), cur, nxt_c))
        return cur

    top = build(root_id)
    rp, rr = raw_bags[root_id]
    root = transition(top, rp, rr, set(), set())
    return td, root


def brute_max_excess(rules, x, n_players, pin_in=None, pin_out=None):
    best = None
    best_s = None
    for mask in range(1, 1 << n_players):
        S = {u for u in range(n_players) if (mask >> u) & 1}
        if pin_in is not None and pin_in not in S:
            continue
        if pin_out is not None and pin_out in S:
            continue
        val = eval_mcnet(rules, S, n_players) - sum((x[u] for u in S), Fraction(0))
        if best is None or val > best:
            best = val
            best_s = frozenset(S)
    return best, best_s


def build_tree_td_for_rules(rules, n_players, raw_player_bags, raw_edges):
    """Given a tree decomposition of the interaction graph or custom bags containing each rule
    (here for testing: build a TD of IG(M) directly from a clique-tree of players by attaching
    each rule vertex r as a leaf adjacent to a bag containing its players, OR passing raw IG bags)."""
    raise NotImplementedError


def main():
    with open(__file__) as fh:
        src = fh.read()
    tree = ast.parse(src)
    floats = [n for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, (float, complex))]
    assert not floats, f"Floats found: {floats}"

    # -----------------------------------------------------------------------
    # Test 1: Large-arity rule (6 players -> AG(M) = K_6 has tw = 5),
    #         yet IG(M) is a STAR (tw = 1!!), with HUGE binary rational weights!
    # -----------------------------------------------------------------------
    BIG = 10**25
    n1 = 6
    rules1 = [
        (frozenset({0, 1, 2, 3, 4, 5}), frozenset(), Fraction(BIG + 1, 7)),
        (frozenset({0, 1, 2}), frozenset({3, 4, 5}), Fraction(-BIG, 3)),
        (frozenset({0}), frozenset({1}), Fraction(5, 11)),
        (frozenset({2, 2}), frozenset({2}), Fraction(999, 1)),  # unsatisfiable!
        (frozenset(), frozenset(), Fraction(13, 5)),            # empty-pattern rule!
    ]
    # IG(M) has rules 0,1 connected to {0..5}, rule 2 connected to {0,1} -> wait: star of r0, r1
    # Actually 2 rules on 6 players gives K_{2,6} (tw=2)!
    # Build a treewidth-2 TD of IG(M): center bag = ({}, {0, 1}), leaves = ({u}, {0, 1}) for u=0..5,
    # plus leaf ({0, 1}, {2}) attached to ({0}, {0, 1})? Wait: put ({0,1}, {0,1}) -> leaf ({0,1}, {2})!
    raw_bags1 = {
        0: ({0, 1}, {0, 1}),
        1: ({0, 1}, {2}),
        2: ({2}, {0, 1}),
        3: ({3}, {0, 1}),
        4: ({4}, {0, 1}),
        5: ({5}, {0, 1}),
    }
    raw_edges1 = [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5)]
    td1, root1 = raw_td_to_nice(raw_bags1, raw_edges1, 0)
    verify_nice_td(rules1, td1, root1, n1)
    # Check width of raw_bags1 is 3 (max bag size 4) < tw(AG) = 5!
    assert max(len(p) + len(r) - 1 for p, r in raw_bags1.values()) == 3
    x1 = [Fraction(BIG, 42) + Fraction(k, 13) for k in range(n1)]
    for i in range(n1):
        for j in range(n1):
            if i == j:
                continue
            dv, ds = nice_td_max_excess(rules1, x1, td1, root1, pin_in=i, pin_out=j)
            bv, bs = brute_max_excess(rules1, x1, n1, pin_in=i, pin_out=j)
            assert dv == bv, f"Test1 mismatch ({i},{j}): dp={dv} vs brute={bv}"
            assert eval_mcnet(rules1, set(ds), n1) - sum((x1[u] for u in ds), Fraction(0)) == dv
            assert i in ds and j not in ds
    print("PASS Test 1: Large-arity 6-player rules (tw(IG)<tw(AG)), 10^25 rational weights, neg literals, unsat & empty rules (30/30 pairs exact)!")

    # -----------------------------------------------------------------------
    # Test 2: Genuine JOIN nodes with rule r spanning BOTH child subtrees!
    #   Rule 0: {0, 1, 2, 3} -> +101/7  (bag 0 = ({0}, {0}), left={1}, mid={2}, right={3}!)
    #   Rule 1: {1, 2}       -> -53/5   (wait: attach r1 to left & mid -> tw=2!)
    #   Tests ALL 5 join pairs (M,M), (N,N), (A,A), (A,N), (N,A) with positive AND negative weights!
    # -----------------------------------------------------------------------
    n2 = 5
    for w_sign in (1, -1):
        rules2 = [
            (frozenset({0, 1, 2, 3}), frozenset({4}), Fraction(w_sign * 101, 7)),
            (frozenset({1}), frozenset({0}), Fraction(w_sign * 37, 5)),
            (frozenset({2}), frozenset({0}), Fraction(-w_sign * 41, 3)),
            (frozenset({3}), frozenset({0}), Fraction(w_sign * 19, 11)),
            (frozenset({4}), frozenset(), Fraction(-w_sign * 29, 13)),
        ]
        # IG(M) is a tree (tw=2 here with {0} carried to leaves for rules 1,2,3; rule 0 spans ALL 4 branches!)
        raw_bags2 = {
            0: ({0}, {0}),
            1: ({0, 1}, {0, 1}),
            2: ({0, 2}, {0, 2}),
            3: ({0, 3}, {0, 3}),
            4: ({4}, {0, 4}),
        }
        raw_edges2 = [(0, 1), (0, 2), (0, 3), (0, 4)]
        td2, root2 = raw_td_to_nice(raw_bags2, raw_edges2, 0)
        verify_nice_td(rules2, td2, root2, n2)
        x2 = [Fraction(3, 2), Fraction(-7, 4), Fraction(5, 3), Fraction(11, 7), Fraction(-1, 5)]
        for i in range(n2):
            for j in range(n2):
                if i == j:
                    continue
                dv, ds = nice_td_max_excess(rules2, x2, td2, root2, pin_in=i, pin_out=j)
                bv, bs = brute_max_excess(rules2, x2, n2, pin_in=i, pin_out=j)
                assert dv == bv, f"Test2 (sign={w_sign}) mismatch ({i},{j}): {dv} vs {bv}"
                assert eval_mcnet(rules2, set(ds), n2) - sum((x2[u] for u in ds), Fraction(0)) == dv
    print("PASS Test 2: 4-way join nodes with rule spanning ALL branches, positive & negative weights (40/40 pairs exact)!")

    # -----------------------------------------------------------------------
    # Test 3: 100 random MC-net instances on tw <= 2 incidence graphs
    #   (paths/trees of players & rules, random +/- literals, huge +/- weights,
    #    disconnected components, isolated players), checking BOTH In-Kernel AND
    #    In-Core separation oracle against brute force!
    # -----------------------------------------------------------------------
    rng = random.Random(20261212)
    kernel_yes = 0
    core_yes = 0
    for trial in range(100):
        n = rng.randint(3, 6)
        # Random tree decomposition of shape: 4-node tree over player-rule bags of size <= 3 (tw <= 2)
        m = rng.randint(2, 6)
        raw_bags = {}
        # Start with player-set tree on 4 bags (each of size <= 2)
        p_lists = [set(rng.sample(range(n), k=rng.randint(1, 2))) for _ in range(4)]
        # Make sure every player appears and is connected (add player u to a random single bag if missing)
        for u in range(n):
            if not any(u in s for s in p_lists):
                p_lists[rng.randrange(4)].add(u)
        # Build random tree on 4 nodes and enforce RIP by filling paths between occurrences of u
        edges = [(0, 1), (0, 2), (1, 3)]
        adj = {0: [1, 2], 1: [0, 3], 2: [0], 3: [1]}
        def find_path(src, dst):
            par = {src: None}
            stack = [src]
            while stack:
                c = stack.pop()
                if c == dst:
                    break
                for nb in adj[c]:
                    if nb not in par:
                        par[nb] = c
                        stack.append(nb)
            path = []
            cur = dst
            while cur is not None:
                path.append(cur)
                cur = par[cur]
            return path
        for u in range(n):
            occs = [b for b in range(4) if u in p_lists[b]]
            for o in occs[1:]:
                for mid in find_path(occs[0], o):
                    p_lists[mid].add(u)
        # Assign each rule r to a random CONNECTED subtree of bags!
        r_lists = [set() for _ in range(4)]
        rules = []
        for r_id in range(m):
            start_b = rng.randrange(4)
            sub_bags = {start_b}
            for _ in range(rng.randint(0, 2)):
                cand_nbs = [nb for sb in sub_bags for nb in adj[sb] if nb not in sub_bags]
                if cand_nbs:
                    sub_bags.add(rng.choice(cand_nbs))
            var_pool = sorted(set().union(*(p_lists[b] for b in sub_bags)))
            k_vars = rng.randint(0, min(len(var_pool), 4))
            chosen = rng.sample(var_pool, k_vars)
            pos = frozenset(u for u in chosen if rng.randrange(10) < 6)
            neg = frozenset(u for u in chosen if u not in pos)
            w = Fraction(rng.randint(-10**12, 10**12), rng.randint(1, 13))
            rules.append((pos, neg, w))
            if pos or neg:
                for b in sub_bags:
                    r_lists[b].add(r_id)
        for b in range(4):
            raw_bags[b] = (p_lists[b], r_lists[b])
        td, root = raw_td_to_nice(raw_bags, edges, 0)
        verify_nice_td(rules, td, root, n)

        # Build an imputation x (adjust x[0] to achieve efficiency)
        vN = eval_mcnet(rules, set(range(n)), n)
        x = [eval_mcnet(rules, {u}, n) + Fraction(rng.randint(0, 10**6), rng.randint(1, 7)) for u in range(n)]
        slack = vN - sum(x, Fraction(0))
        x[0] += slack
        # Compute all surpluses via DP vs brute force
        s_dp = {}
        for i in range(n):
            for j in range(n):
                if i == j:
                    continue
                dv, ds = nice_td_max_excess(rules, x, td, root, pin_in=i, pin_out=j)
                bv, _ = brute_max_excess(rules, x, n, pin_in=i, pin_out=j)
                assert dv == bv, f"Trial {trial} ({i},{j}): {dv} vs {bv}"
                s_dp[(i, j)] = dv

        # Check In-Kernel and In-Core agreement
        if is_imputation(rules, x, n):
            in_k_dp = all(
                s_dp[(i, j)] <= s_dp[(j, i)] or x[j] == eval_mcnet(rules, {j}, n)
                for i in range(n) for j in range(n) if i != j
            )
            in_c_dp = all(s_dp[(i, j)] <= 0 for i in range(n) for j in range(n) if i != j)
            if in_k_dp:
                kernel_yes += 1
            if in_c_dp:
                core_yes += 1

    print(f"PASS Test 3: 100 random bounded-tw IG(M) MC-nets (binary weights +-10^12/d): 100% exact DP == brute-force! (imputation hits: K={kernel_yes}, C={core_yes})")

    # -----------------------------------------------------------------------
    # Test 4: Verify classic AIJ 2011 Example 1.2 (v({a})=3, v({b})=2, v({a,b})=7)
    #   Imputation x = (4, 3): v({a})-x_a = -1, v({b})-x_b = -1 -> in Core AND Kernel!
    # -----------------------------------------------------------------------
    rules_ex = [
        (frozenset({0, 1}), frozenset(), Fraction(5)),
        (frozenset({1}), frozenset(), Fraction(2)),
        (frozenset({0}), frozenset({1}), Fraction(3)),
    ]
    rb_ex = {0: ({0, 1}, {0, 1, 2})}
    td_ex, rt_ex = raw_td_to_nice(rb_ex, [], 0)
    verify_nice_td(rules_ex, td_ex, rt_ex, 2)
    x_ex = [Fraction(4), Fraction(3)]
    assert is_imputation(rules_ex, x_ex, 2)
    s01, _ = nice_td_max_excess(rules_ex, x_ex, td_ex, rt_ex, pin_in=0, pin_out=1)
    s10, _ = nice_td_max_excess(rules_ex, x_ex, td_ex, rt_ex, pin_in=1, pin_out=0)
    assert s01 == Fraction(-1) and s10 == Fraction(-1)
    # -----------------------------------------------------------------------
    # Test 5: Positive & negative In-Core / In-Kernel checks on a 4-player
    #   path-like MC-net (tw(IG(M)) <= 2), incl. boundary x_j == v({j}) immunity!
    #   Rules: {0,1}->10, {1,2}->10, {2,3}->10, {0,2,neg 3}->2
    #   v(N) = 30, v({u}) = 0 for all u.
    # -----------------------------------------------------------------------
    rules5 = [
        (frozenset({0, 1}), frozenset(), Fraction(10)),
        (frozenset({1, 2}), frozenset(), Fraction(10)),
        (frozenset({2, 3}), frozenset(), Fraction(10)),
        (frozenset({0, 2}), frozenset({3}), Fraction(2)),
    ]
    # Tree decomposition of IG(M): r0={0,1}, r1={1,2}, r2={2,3}, r3={0,2}
    # Bag 0: ({0, 1, 2}, {0, 1, 3})? Keep width 2 by carrying {0,2} into r3:
    rb5 = {
        0: ({0, 1}, {0}),
        1: ({0, 1, 2, 3}, set()),
        2: ({0, 2, 3}, {3}),
        3: ({1, 2, 3}, {1}),
        4: ({2, 3}, {2}),
    }
    td5, rt5 = raw_td_to_nice(rb5, [(0, 1), (1, 2), (1, 3), (3, 4)], 1)
    verify_nice_td(rules5, td5, rt5, 4)
    # Test symmetric core+kernel point x=(5,10,10,5), non-core kernel-test point (0,15,15,0), bad (2,10,10,8)
    for label, x5 in [
        ("core_and_kernel", [Fraction(5), Fraction(10), Fraction(10), Fraction(5)]),
        ("boundary_zero", [Fraction(0), Fraction(15), Fraction(15), Fraction(0)]),
        ("asymmetric", [Fraction(2), Fraction(10), Fraction(10), Fraction(8)]),
        ("core_not_kernel", [Fraction(1), Fraction(11), Fraction(11), Fraction(7)]),
    ]:
        assert is_imputation(rules5, x5, 4)
        s_d = {(i, j): nice_td_max_excess(rules5, x5, td5, rt5, pin_in=i, pin_out=j)[0]
               for i in range(4) for j in range(4) if i != j}
        s_b = {(i, j): brute_max_excess(rules5, x5, 4, pin_in=i, pin_out=j)[0]
               for i in range(4) for j in range(4) if i != j}
        assert s_d == s_b
        kc_d = all(s_d[(i, j)] <= s_d[(j, i)] or x5[j] == 0 for i in range(4) for j in range(4) if i != j)
        cc_d = all(s_d[(i, j)] <= 0 for i in range(4) for j in range(4) if i != j)
        print(f"  Test 5 [{label}]: In-Core={cc_d}, In-Kernel={kc_d} (exact match w/ brute force)")

    print("PASS Test 4: AIJ 2011 Example 1.2 exact (s_{a,b}=s_{b,a}=-1; in Core & Kernel)!")
    print("ALL CHECKS PASSED!")


if __name__ == "__main__":
    main()
