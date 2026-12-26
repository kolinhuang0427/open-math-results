r"""Pure exact-integer verifier for bouyer-lmcs2015-conj-buchi-ne.

Verifies:
  1. Complete deterministic Buchi automaton B_A(u) for lexicographic thresholds
     across all u in {0,1}^r \ {0^r} (r = 1..3) and all nonempty Inf subsets.
  2. SSG_safe / W_{S_P} algorithm (Theorem 1) across 8 concurrent deterministic
     game instances (conjunction, lexicographic, mixed, and trivial players),
     including a 3-state single-target regression test for unfiltered CPre_A,
     Case A vs Case B DBA cross-checks, and an independent zero-W_SP memoryless
     Nash-equilibrium oracle (plus exhaustive Lemma A subset checks).
  3. Theorem 2 reduction 3SAT -> k-CLIQUE -> G_phi on 6 formulas (SAT & UNSAT,
     including padded empty-V_j and last-coordinate u_j = N_j boundary cases).
Imports only ast and sys; uses only +, -, * (no /, //, %, **, floats, bitops).
"""

import ast
import sys


def lex_ge(a, b):
    for i in range(len(a)):
        if a[i] != b[i]:
            return a[i] > b[i]
    return True


def lex_gt(a, b):
    for i in range(len(a)):
        if a[i] != b[i]:
            return a[i] > b[i]
    return False


def lex_succ(v):
    # Immediate lexicographic successor in {0, 1}^r (assumes v != 1^r).
    out = list(v)
    i = len(out) - 1
    while i >= 0:
        if out[i] == 0:
            out[i] = 1
            return tuple(out)
        out[i] = 0
        i = i - 1
    raise AssertionError("v was all ones")


def build_lex_dba(u, targets):
    # B_A(u) recognizing {pi : payoff_A(pi) >=_lex u}.
    r = len(u)
    I = [0]
    for i in range(1, r + 1):
        if u[i - 1] == 1:
            I.append(i)

    def succ_i(i):
        for j in I:
            if j > i:
                return j
        return 0

    def step(q, s):
        if q == 0:
            return succ_i(0)
        # Rule (1): check k < q with u[k-1] == 0 and s in targets[k-1]
        for k in range(1, q):
            if u[k - 1] == 0 and s in targets[k - 1]:
                return 0
        # Rule (2): check s in targets[q-1]
        if s in targets[q - 1]:
            return succ_i(q)
        # Rule (3): stay
        return q

    return I, step


def check_lex_dba():
    # Test all r in {1, 2, 3}, all u in {0,1}^r \ {0^r}, and on a universe of size r
    # where targets[i] = {i}, test ALL nonempty subsets K of {0, ..., r-1}
    # (plus a subset with overlapping membership!).
    def all_bin(n):
        layer = [()]
        for _ in range(n):
            nxt = []
            for x in layer:
                nxt.append(x + (0,))
                nxt.append(x + (1,))
            layer = nxt
        return layer

    states_checked = 0
    inf_checks = 0
    for r in (1, 2, 3):
        # Universe = 0..r-1; check disjoint singletons plus overlapping target family
        target_fams = [
            tuple(frozenset([i]) for i in range(r)),
            tuple(frozenset([0, i]) if i > 0 else frozenset([0]) for i in range(r)),
        ]
        vecs = all_bin(r)
        nonempty_Ks = []
        for mask in all_bin(r):
            K = tuple(i for i in range(r) if mask[i] == 1)
            if K:
                nonempty_Ks.append(K)
        for targets in target_fams:
            for u in vecs:
                if u == (0,) * r:
                    continue
                I, step = build_lex_dba(u, targets)
                states_checked = states_checked + len(I)
                for K in nonempty_Ks:
                    payoff = tuple(
                        1 if any(s in targets[i] for s in K) else 0 for i in range(r)
                    )
                    want = lex_ge(payoff, u)
                    # Simulate cyclic traversal of K starting from q = 0 until periodic!
                    q = 0
                    seen = {}
                    hist = []
                    while q not in seen:
                        seen[q] = len(hist)
                        hist.append(q)
                        for s in K:
                            q = step(q, s)
                    start = seen[q]
                    # Check if q = 0 is visited inside the periodic cycle
                    hit_zero = False
                    cur = q
                    for _ in range(len(hist) - start):
                        for s in K:
                            if cur == 0:
                                hit_zero = True
                            cur = step(cur, s)
                    if cur == 0:
                        hit_zero = True
                    assert hit_zero == want, (r, u, targets, K, payoff, want, hit_zero)
                    inf_checks = inf_checks + 1
    print(
        "LEX_DBA_OK r_max=3 states_checked="
        + str(states_checked)
        + " inf_checks="
        + str(inf_checks)
    )


def payoff_of_K(game, K):
    kind = game["kind"]
    out = []
    for a in range(game["num_a"]):
        tlist = game["targets"][a]
        vec = tuple(1 if any(s in T for s in K) else 0 for T in tlist)
        if kind[a] == "conj":
            out.append(1 if all(x == 1 for x in vec) else 0)
        else:
            out.append(vec)
    return tuple(out)


def is_maximal(game, a, val):
    if game["kind"][a] == "conj":
        return val == 1
    return all(x == 1 for x in val)


def pref_le(game, a, u, v):
    if game["kind"][a] == "conj":
        return (u == 0) or (v == 1)
    return lex_ge(v, u)


def all_legal_moves(game, s):
    moves = [()]
    for a in range(game["num_a"]):
        nxt = []
        avail = game["mov"][(s, a)]
        for m in moves:
            for act in avail:
                nxt.append(m + (act,))
        moves = nxt
    return moves


def susp_set(game, s, s_next, m):
    out = []
    for a in range(game["num_a"]):
        ok = False
        for act in game["mov"][(s, a)]:
            m2 = list(m)
            m2[a] = act
            if game["tab"][(s, tuple(m2))] == s_next:
                ok = True
                break
        if ok:
            out.append(a)
    return frozenset(out)


def compute_SP(game):
    sp = {frozenset()}
    for s in game["states"]:
        active = [a for a in range(game["num_a"]) if len(game["mov"][(s, a)]) >= 2]
        subs = [frozenset()]
        for a in active:
            nxt = []
            for fs in subs:
                nxt.append(fs)
                nxt.append(fs.union([a]))
            subs = nxt
        for fs in subs:
            sp.add(fs)
    return sp


def solve_buchi_adam_wins(verts, eve_verts, succs, adam_accept):
    # Standard attractor fixed point: Adam wants GF(adam_accept).
    # Returns set of vertices winning for Adam.
    def attr(alive, target, player_is_adam):
        res = set(target).intersection(alive)
        changed = True
        while changed:
            changed = False
            for v in alive:
                if v in res:
                    continue
                outs = [w for w in succs[v] if w in alive]
                if not outs:
                    continue
                is_adam_v = v not in eve_verts
                if is_adam_v == player_is_adam:
                    if any(w in res for w in outs):
                        res.add(v)
                        changed = True
                else:
                    if all(w in res for w in outs):
                        res.add(v)
                        changed = True
        return res

    alive = set(verts)
    while True:
        a_set = attr(alive, adam_accept, True)
        trap = alive - a_set
        if not trap:
            return alive
        eve_trap = attr(alive, trap, False)
        alive = alive - eve_trap
        if not alive:
            return set()


def solve_gen_buchi_adam_wins(verts, eve_verts, succs, target_list):
    # Exact nested fixed point:
    #   nu X. /\_{U in target_list} mu Y. ((U & CPre_A(X)) | CPre_A(Y))
    # Crucial: CPre_A MUST inspect the UNFILTERED succs[v] so Eve's escape edges
    # leaving X (or Y) are never erroneously dropped!
    def cpre_adam(target):
        res = set()
        for v in verts:
            outs = succs[v]
            assert outs, "deadlock vertex: " + str(v)
            if v not in eve_verts:
                if any(w in target for w in outs):
                    res.add(v)
            else:
                if all(w in target for w in outs):
                    res.add(v)
        return res

    def attr_adam_in_X(X, target):
        res = set(target).intersection(X)
        changed = True
        while changed:
            changed = False
            for v in X:
                if v in res:
                    continue
                outs = succs[v]
                if v not in eve_verts:
                    if any(w in res for w in outs):
                        res.add(v)
                        changed = True
                else:
                    if all(w in res for w in outs):
                        res.add(v)
                        changed = True
        return res

    X = set(verts)
    while True:
        step_x = cpre_adam(X)
        nxt_X = set(X)
        for U in target_list:
            good = attr_adam_in_X(X, U.intersection(step_x))
            nxt_X = nxt_X.intersection(good)
        if nxt_X == X:
            return X
        X = nxt_X


def compute_W_SP(game, v, force_dba=False):
    sp = compute_SP(game)
    W = set()
    by_size = sorted(sp, key=lambda fs: len(fs))
    for P in by_size:
        if not P:
            for s in game["states"]:
                W.add((s, P))
            continue
        LP = sorted(a for a in P if not is_maximal(game, a, v[a]))
        if not LP:
            for s in game["states"]:
                W.add((s, P))
            continue
        # Check if all players in LP are conj (use Case A unless force_dba=True)
        all_conj = (not force_dba) and all(game["kind"][a] == "conj" for a in LP)
        if all_conj:
            TOP = ("TOP",)
            BOT = ("BOT",)
            verts = {TOP, BOT}
            eve_verts = {TOP, BOT}
            succs = {TOP: [TOP], BOT: [BOT]}
            for s in game["states"]:
                ev = ("E", s)
                verts.add(ev)
                eve_verts.add(ev)
                succs[ev] = []
                for m in all_legal_moves(game, s):
                    av = ("A", s, m)
                    verts.add(av)
                    succs[ev].append(av)
                    succs[av] = []
                    for s2 in game["states"]:
                        P2 = P.intersection(susp_set(game, s, s2, m))
                        if P2 == P:
                            succs[av].append(("E", s2))
                        else:
                            succs[av].append(BOT if (s2, P2) in W else TOP)
            # Build F_P = product of range(len(targets[a])) for a in LP
            funcs = [()]
            for a in LP:
                nxt = []
                ra = len(game["targets"][a])
                for fn in funcs:
                    for i in range(ra):
                        nxt.append(fn + (i,))
                funcs = nxt
            tlist = []
            for fn in funcs:
                U = {TOP}
                for s in game["states"]:
                    hit = False
                    for idx in range(len(LP)):
                        a = LP[idx]
                        if s in game["targets"][a][fn[idx]]:
                            hit = True
                            break
                    if hit:
                        U.add(("E", s))
                tlist.append(U)
            adam_win = solve_gen_buchi_adam_wins(verts, eve_verts, succs, tlist)
            for s in game["states"]:
                if ("E", s) not in adam_win:
                    W.add((s, P))
        else:
            # Product of DBAs for LP (lex or conj)
            dbas = []
            for a in LP:
                t_a = game["targets"][a]
                if game["kind"][a] == "conj":
                    u_a = (1,) * len(t_a)
                else:
                    u_a = lex_succ(v[a])
                dbas.append(build_lex_dba(u_a, t_a))

            def adv_q(qt, s):
                return tuple(dbas[idx][1](qt[idx], s) for idx in range(len(LP)))

            q0 = tuple(0 for _ in LP)
            TOP = ("TOP",)
            BOT = ("BOT",)
            verts = {TOP, BOT}
            eve_verts = {TOP, BOT}
            succs = {TOP: [TOP], BOT: [BOT]}
            adam_acc = {TOP}
            queue = []
            seen_ev = set()
            for s in game["states"]:
                st = ("E", s, q0)
                if st not in seen_ev:
                    seen_ev.add(st)
                    queue.append(st)
            head = 0
            while head < len(queue):
                ev = queue[head]
                head = head + 1
                _, s, qt = ev
                verts.add(ev)
                eve_verts.add(ev)
                if any(q == 0 for q in qt):
                    adam_acc.add(ev)
                succs[ev] = []
                for m in all_legal_moves(game, s):
                    av = ("A", s, m, qt)
                    verts.add(av)
                    succs[ev].append(av)
                    succs[av] = []
                    for s2 in game["states"]:
                        P2 = P.intersection(susp_set(game, s, s2, m))
                        if P2 == P:
                            qt2 = adv_q(qt, s2)
                            nxt = ("E", s2, qt2)
                            succs[av].append(nxt)
                            if nxt not in seen_ev:
                                seen_ev.add(nxt)
                                queue.append(nxt)
                        else:
                            succs[av].append(BOT if (s2, P2) in W else TOP)
            adam_win = solve_buchi_adam_wins(verts, eve_verts, succs, adam_acc)
            for s in game["states"]:
                if ("E", s, q0) not in adam_win:
                    W.add((s, P))
    return W


def safe_edges(game, K, force_dba=False):
    v = payoff_of_K(game, K)
    W = compute_W_SP(game, v, force_dba=force_dba)
    edges = set()
    for s in game["states"]:
        for m in all_legal_moves(game, s):
            s_nxt = game["tab"][(s, m)]
            ok = True
            for s2 in game["states"]:
                if s2 == s_nxt:
                    continue
                P1 = susp_set(game, s, s2, m)
                if (s2, P1) not in W:
                    ok = False
                    break
            if ok:
                edges.add((s, s_nxt))
    return edges


def nontrivial_sccs(nodes, edges):
    # Tarjan-free simple mutual-reachability SCCs on small graphs.
    reach = {}
    for u in nodes:
        seen = set()
        stack = [u]
        while stack:
            cur = stack.pop()
            for a, b in edges:
                if a == cur and b in nodes and b not in seen:
                    seen.add(b)
                    stack.append(b)
        reach[u] = seen
    used = set()
    out = []
    for u in nodes:
        if u in used:
            continue
        if u not in reach[u]:
            used.add(u)
            continue
        comp = {w for w in nodes if w in reach[u] and u in reach[w]}
        for w in comp:
            used.add(w)
        comp_edges = {(a, b) for (a, b) in edges if a in comp and b in comp}
        if comp_edges:
            out.append((frozenset(comp), frozenset(comp_edges)))
    return out


def ssg_safe_has_ne(game, force_dba=False):
    base_edges = set()
    for s in game["states"]:
        for m in all_legal_moves(game, s):
            base_edges.add((s, game["tab"][(s, m)]))

    def rec(U, F):
        if not U or not F:
            return []
        se = safe_edges(game, U, force_dba=force_dba)
        sccs = nontrivial_sccs(U, F)
        if len(sccs) == 1 and sccs[0][0] == U and F.issubset(se):
            return [(U, F)]
        res = []
        F2 = F.intersection(se)
        for U_c, F_c in nontrivial_sccs(U, F2):
            res.extend(rec(U_c, F_c))
        return res

    leaves = rec(frozenset(game["states"]), frozenset(base_edges))
    for K, _ in leaves:
        se = safe_edges(game, K, force_dba=force_dba)
        # Check reachability from init to K in (states, se)
        seen = {game["init"]}
        stack = [game["init"]]
        while stack:
            cur = stack.pop()
            if cur in K:
                return True
            for a, b in se:
                if a == cur and b not in seen:
                    seen.add(b)
                    stack.append(b)
    return False


def brute_has_ne_via_lemma_a(game):
    # Enumerate ALL nonempty subsets K of states directly and check Lemma A.
    states = list(game["states"])
    n = len(states)
    layers = [()]
    for _ in range(n):
        nxt = []
        for x in layers:
            nxt.append(x + (0,))
            nxt.append(x + (1,))
        layers = nxt
    for mask in layers:
        K = frozenset(states[i] for i in range(n) if mask[i] == 1)
        if not K:
            continue
        se = safe_edges(game, K)
        E = {(a, b) for (a, b) in se if a in K and b in K}
        sccs = nontrivial_sccs(K, E)
        if len(sccs) == 1 and sccs[0][0] == K:
            seen = {game["init"]}
            stack = [game["init"]]
            while stack:
                cur = stack.pop()
                if cur in K:
                    return True
                for a, b in se:
                    if a == cur and b not in seen:
                        seen.add(b)
                        stack.append(b)
    return False


def make_game(states, init, num_a, mov, tab, targets, kind):
    return {
        "states": states,
        "init": init,
        "num_a": num_a,
        "mov": mov,
        "tab": tab,
        "targets": targets,
        "kind": kind,
    }


def independent_player_can_improve(game, player, punish_map, outcome_inf, start_state):
    # Given a memoryless strategy profile punish_map[s] = legal move at s,
    # check if `player` alone can force a play from start_state whose Inf
    # strictly beats payoff_of_K(game, outcome_inf)[player], via exact 1-player
    # graph cycle reachability (independent of compute_W_SP!).
    base_pay = payoff_of_K(game, outcome_inf)[player]
    if is_maximal(game, player, base_pay):
        return False
    # Build 1-player directed graph where only `player` varies action from punish_map[s]
    adj = {}
    for s in game["states"]:
        m0 = punish_map[s]
        nxt_set = set()
        for act in game["mov"][(s, player)]:
            m2 = list(m0)
            m2[player] = act
            nxt_set.add(game["tab"][(s, tuple(m2))])
        adj[s] = sorted(nxt_set)
    # Find all states reachable from start_state
    reach = {start_state}
    stack = [start_state]
    while stack:
        cur = stack.pop()
        for w in adj[cur]:
            if w not in reach:
                reach.add(w)
                stack.append(w)
    # Enumerate all nonempty subsets C of reach that are strongly connected in adj
    # (every reachable cycle's Inf is a strongly connected subgraph with >=1 edge)
    rlist = sorted(reach)
    layers = [()]
    for _ in range(len(rlist)):
        nxt = []
        for x in layers:
            nxt.append(x + (0,))
            nxt.append(x + (1,))
        layers = nxt
    r_edges = {(u, w) for u in reach for w in adj[u] if w in reach}
    for mask in layers:
        C = frozenset(rlist[i] for i in range(len(rlist)) if mask[i] == 1)
        if not C:
            continue
        ce = {(u, w) for (u, w) in r_edges if u in C and w in C}
        sccs = nontrivial_sccs(C, ce)
        if len(sccs) == 1 and sccs[0][0] == C:
            c_pay = payoff_of_K(game, C)[player]
            if not pref_le(game, player, c_pay, base_pay):
                return True
    return False


def independent_oracle_memless_ne_exists(game):
    # Independent zero-W_SP oracle checking whether ANY pure memoryless profile
    # is a Nash equilibrium from game["init"].
    states = game["states"]
    profs = [{}]
    for s in states:
        moves = all_legal_moves(game, s)
        nxt = []
        for pr in profs:
            for m in moves:
                np = dict(pr)
                np[s] = m
                nxt.append(np)
        profs = nxt
    for pr in profs:
        # Compute outcome lasso from init
        cur = game["init"]
        seen = {}
        path = []
        while cur not in seen:
            seen[cur] = len(path)
            path.append(cur)
            cur = game["tab"][(cur, pr[cur])]
        inf_k = frozenset(path[seen[cur]:])
        if all(
            not independent_player_can_improve(game, a, pr, inf_k, game["init"])
            for a in range(game["num_a"])
        ):
            return True
    return False


def check_ssg_vs_brute():
    # Game 1: matching pennies into exclusive sinks (NO pure NE)
    s1 = ["s0", "w0", "w1"]
    mov1 = {("s0", 0): [0, 1], ("s0", 1): [0, 1]}
    tab1 = {}
    for w in ("w0", "w1"):
        for a in (0, 1):
            mov1[(w, a)] = [0]
        tab1[(w, (0, 0))] = w
    for p0 in (0, 1):
        for p1 in (0, 1):
            tab1[("s0", (p0, p1))] = "w0" if p0 == p1 else "w1"
    g1_c = make_game(
        s1, "s0", 2, mov1, tab1, [[frozenset(["w0"])], [frozenset(["w1"])]], ["conj", "conj"]
    )
    g1_l = make_game(
        s1, "s0", 2, mov1, tab1, [[frozenset(["w0"])], [frozenset(["w1"])]], ["lex", "lex"]
    )
    oracle_checked = 0
    assert ssg_safe_has_ne(g1_c, force_dba=False) is False
    assert ssg_safe_has_ne(g1_c, force_dba=True) is False
    assert brute_has_ne_via_lemma_a(g1_c) is False
    assert independent_oracle_memless_ne_exists(g1_c) is False
    oracle_checked += 1
    assert ssg_safe_has_ne(g1_l) is False
    assert brute_has_ne_via_lemma_a(g1_l) is False
    assert independent_oracle_memless_ne_exists(g1_l) is False
    oracle_checked += 1

    # Game 2: concurrent 2-player game with 2 targets each (conjunction & lex), HAS pure NE
    s2 = ["s0", "a", "b"]
    mov2 = {("s0", 0): [0, 1], ("s0", 1): [0, 1]}
    tab2 = {}
    for x in ("a", "b"):
        for p in (0, 1):
            mov2[(x, p)] = [0]
        tab2[(x, (0, 0))] = "s0"
    tab2[("s0", (0, 0))] = "a"
    tab2[("s0", (0, 1))] = "b"
    tab2[("s0", (1, 0))] = "b"
    tab2[("s0", (1, 1))] = "a"
    t2 = [
        [frozenset(["a"]), frozenset(["b"])],
        [frozenset(["a"]), frozenset(["b"])],
    ]
    g2_c = make_game(s2, "s0", 2, mov2, tab2, t2, ["conj", "conj"])
    g2_l = make_game(s2, "s0", 2, mov2, tab2, t2, ["lex", "lex"])
    assert ssg_safe_has_ne(g2_c, force_dba=False) is True
    assert ssg_safe_has_ne(g2_c, force_dba=True) is True
    assert brute_has_ne_via_lemma_a(g2_c) is True
    assert ssg_safe_has_ne(g2_l) is True
    assert brute_has_ne_via_lemma_a(g2_l) is True

    # Game 3 (regression test for unfiltered CPre_A in solve_gen_buchi_adam_wins):
    # 3-state single-target game where conj and lex are identical and pure NE exists
    # (init^omega, punishing deviations to s0 via s0 -> sink^omega).
    s3 = ["init", "s0", "sink"]
    mov3 = {
        ("init", 0): [0, 1], ("init", 1): [0, 1],
        ("s0", 0): [0, 1], ("s0", 1): [0],
        ("sink", 0): [0], ("sink", 1): [0],
    }
    tab3 = {
        ("init", (0, 0)): "init", ("init", (1, 1)): "init",
        ("init", (0, 1)): "s0", ("init", (1, 0)): "s0",
        ("s0", (0, 0)): "s0", ("s0", (1, 0)): "sink",
        ("sink", (0, 0)): "sink",
    }
    t3 = [[frozenset(["init"])], [frozenset(["s0"])]]
    g3_c = make_game(s3, "init", 2, mov3, tab3, t3, ["conj", "conj"])
    g3_l = make_game(s3, "init", 2, mov3, tab3, t3, ["lex", "lex"])
    assert ssg_safe_has_ne(g3_c, force_dba=False) is True
    assert ssg_safe_has_ne(g3_c, force_dba=True) is True
    assert brute_has_ne_via_lemma_a(g3_c) is True
    assert independent_oracle_memless_ne_exists(g3_c) is True
    oracle_checked += 1
    assert ssg_safe_has_ne(g3_l) is True
    assert independent_oracle_memless_ne_exists(g3_l) is True
    oracle_checked += 1

    # Game 4: 4-player mixed conj/lex game with 2 trivial (|Mov|=1) players
    # (same transition dynamics as Game 3, adding dummy players 2 [conj] & 3 [lex]).
    mov4 = {}
    tab4 = {}
    for st in s3:
        mov4[(st, 0)] = mov3[(st, 0)]
        mov4[(st, 1)] = mov3[(st, 1)]
        mov4[(st, 2)] = [0]
        mov4[(st, 3)] = [0]
    for (st, (a0, a1)), dst in tab3.items():
        tab4[(st, (a0, a1, 0, 0))] = dst
    t4 = [
        [frozenset(["init"])],
        [frozenset(["s0"])],
        [frozenset(["init"]), frozenset(["sink"])],
        [frozenset(["s0"]), frozenset(["init"])],
    ]
    g4_m = make_game(s3, "init", 4, mov4, tab4, t4, ["conj", "lex", "conj", "lex"])
    assert ssg_safe_has_ne(g4_m) is True
    assert independent_oracle_memless_ne_exists(g4_m) is True
    oracle_checked += 1
    # Also verify pure-conj Game 4 agrees across Case A and Case B
    g4_c = make_game(s3, "init", 4, mov4, tab4, t4, ["conj", "conj", "conj", "conj"])
    assert ssg_safe_has_ne(g4_c, force_dba=False) is True
    assert ssg_safe_has_ne(g4_c, force_dba=True) is True
    assert independent_oracle_memless_ne_exists(g4_c) is True
    oracle_checked += 1
    print(f"SAFE_SCC_VS_BRUTE_OK games=8 oracle_checked={oracle_checked} dba_cross_checked=4")


def build_3sat_game(clauses, num_vars, variant):
    # Partition clauses into k groups (use small k <= 2 here so explicit Tab stays tiny)
    m = len(clauses)
    k = 2 if m >= 2 else 1
    groups = [[] for _ in range(k)]
    for idx in range(m):
        gi = 0 if idx < (m - 1) else (k - 1)
        if k == 2 and idx < 1:
            gi = 0
        elif k == 2:
            gi = 1
        groups[gi].append(clauses[idx])

    X = []
    V = []
    for gi in range(k):
        vs = set()
        for cl in groups[gi]:
            for var, _ in cl:
                vs.add(var)
        vlist = sorted(vs)
        X.append(vlist)
        # enumerate all assignments to vlist satisfying groups[gi]
        assigns = [{}]
        for var in vlist:
            nxt = []
            for a in assigns:
                for val in (0, 1):
                    na = dict(a)
                    na[var] = val
                    nxt.append(na)
            assigns = nxt
        good = []
        for a in assigns:
            sat_all = True
            for cl in groups[gi]:
                if not any((a[var] == 1) if pos else (a[var] == 0) for var, pos in cl):
                    sat_all = False
                    break
            if sat_all:
                good.append(tuple(a[var] for var in vlist))
        if not good:
            # Output 3-state matching pennies NO-instance padded with k dummy {0,1}-players
            # at s0 so |Tab(s0)| = 2^{k+2} * ceil(log_2 3) matches 2^{Theta(sqrt(m))}.
            s1 = ["s0", "w0", "w1"]
            num_d = 2 + k
            mov1 = {}
            tab1 = {}
            for a in range(num_d):
                mov1[("s0", a)] = [0, 1]
            for w in ("w0", "w1"):
                for a in range(num_d):
                    mov1[(w, a)] = [0]
                tab1[(w, (0,) * num_d)] = w
            for m_act in all_legal_moves({"num_a": num_d, "mov": mov1}, "s0"):
                tab1[("s0", m_act)] = "w0" if m_act[0] == m_act[1] else "w1"
            t_d = [[frozenset(["w0"])], [frozenset(["w1"])]] + [
                [frozenset(["w0"])] for _ in range(k)
            ]
            return make_game(s1, "s0", num_d, mov1, tab1, t_d, [variant] * num_d)
        V.append(good)

    def compat(j1, u1, j2, u2):
        m1 = {X[j1][i]: u1[i] for i in range(len(X[j1]))}
        for i in range(len(X[j2])):
            var = X[j2][i]
            if var in m1 and m1[var] != u2[i]:
                return False
        return True

    # Players: 0=Eve, 1=R, 2=Q, 3..3+k-1 = C_0..C_{k-1}
    num_a = 3 + k
    states = ["s0", "w0"]
    for b in (0, 1):
        for j in range(k):
            states.append(("t", b, j))
            for ell in range(len(V[j])):
                states.append(("u", b, j, ell))
    mov = {}
    tab = {}
    # s0
    mov[("s0", 0)] = [0]
    for a in range(1, num_a):
        mov[("s0", a)] = [0, 1]
    for m_act in all_legal_moves({"num_a": num_a, "mov": mov}, "s0"):
        r_act = m_act[1]
        q_act = m_act[2]
        any_c = any(m_act[3 + j] == 1 for j in range(k))
        if not any_c:
            tab[("s0", m_act)] = "w0"
        elif r_act == q_act:
            tab[("s0", m_act)] = ("t", 0, 0)
        else:
            tab[("s0", m_act)] = ("t", 1, 0)
    # w0
    for a in range(num_a):
        mov[("w0", a)] = [0]
    tab[("w0", (0,) * num_a)] = "w0"
    # t and u states
    for b in (0, 1):
        for j in range(k):
            ts = ("t", b, j)
            mov[(ts, 0)] = list(range(len(V[j])))
            for a in range(1, num_a):
                mov[(ts, a)] = [0]
            for ell in range(len(V[j])):
                mt = [0] * num_a
                mt[0] = ell
                tab[(ts, tuple(mt))] = ("u", b, j, ell)
                us = ("u", b, j, ell)
                for a in range(num_a):
                    mov[(us, a)] = [0]
                nxt_j = (j + 1) if (j + 1 < k) else 0
                tab[(us, (0,) * num_a)] = ("t", b, nxt_j)

    targets = [
        [frozenset(["w0", ("t", 0, 0), ("t", 1, 0)])],
        [frozenset(["w0", ("t", 0, 0)])],
        [frozenset(["w0", ("t", 1, 0)])],
    ]
    for j in range(k):
        c_t = []
        nj = len(V[j])
        for ell in range(nj):
            T = set()
            for b in (0, 1):
                for ell2 in range(nj):
                    if ell2 != ell:
                        T.add(("u", b, j, ell2))
                for j2 in range(k):
                    if j2 != j:
                        for ell2 in range(len(V[j2])):
                            if not compat(j, V[j][ell], j2, V[j2][ell2]):
                                T.add(("u", b, j2, ell2))
            if variant == "lex" and ell < nj - 1:
                T.add("w0")
            c_t.append(frozenset(T))
        targets.append(c_t)
    return make_game(states, "s0", num_a, mov, tab, targets, [variant] * num_a)


def brute_3sat_sat(clauses, num_vars):
    assigns = [()]
    for _ in range(num_vars):
        nxt = []
        for a in assigns:
            nxt.append(a + (0,))
            nxt.append(a + (1,))
        assigns = nxt
    for a in assigns:
        if all(
            any((a[var] == 1) if pos else (a[var] == 0) for var, pos in cl)
            for cl in clauses
        ):
            return True
    return False


def check_3sat_reduction():
    formulas = [
        # (num_vars, clauses)
        (1, [[(0, True)], [(0, True)]]),  # SAT, singleton V_j (tests u_j = N_j!)
        (1, [[(0, True)], [(0, False)]]),  # UNSAT
        (2, [[(0, True), (1, True)], [(0, False), (1, False)]]),  # SAT
        (2, [[(0, True)], [(0, False), (1, True)], [(1, False)]]),  # UNSAT
        (2, [[(0, True), (1, True)], [(0, False), (1, True)]]),  # SAT
        (1, [[(0, True), (0, False)]]),  # SAT, k=1 tautology
    ]
    # Add an empty-V_j case (contradictory clause) — wait, check empty clause!
    # Replace formula 6 with an actual empty clause inside a group:
    formulas[5] = (1, [[(0, True)], []])
    c_ok = 0
    l_ok = 0
    for nv, cls in formulas:
        want = brute_3sat_sat(cls, nv)
        gc = build_3sat_game(cls, nv, "conj")
        gl = build_3sat_game(cls, nv, "lex")
        got_c = ssg_safe_has_ne(gc, force_dba=False)
        got_c_dba = ssg_safe_has_ne(gc, force_dba=True)
        got_l = ssg_safe_has_ne(gl)
        assert got_c == want and got_c_dba == want, (nv, cls, "conj", got_c, got_c_dba, want)
        assert got_l == want, (nv, cls, "lex", got_l, want)
        c_ok = c_ok + 1
        l_ok = l_ok + 1
    print(
        "REDUCTION_3SAT_OK formulas="
        + str(len(formulas))
        + " conj_matches="
        + str(c_ok)
        + " lex_matches="
        + str(l_ok)
    )


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    allowed_imports = {"ast", "sys"}
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    allowed_unaryops = (ast.Not, ast.USub)
    banned_calls = {"eval", "exec", "__import__", "float", "complex", "round", "divmod", "pow"}
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, "bad import: " + alias.name
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden")
        elif isinstance(node, ast.BinOp):
            assert isinstance(node.op, allowed_binops), "bad binop: " + type(node.op).__name__
        elif isinstance(node, ast.AugAssign):
            assert isinstance(node.op, allowed_binops), "bad augop: " + type(node.op).__name__
        elif isinstance(node, ast.UnaryOp):
            assert isinstance(node.op, allowed_unaryops), "bad unaryop: " + type(node.op).__name__
        elif isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("float/complex constant forbidden")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id not in banned_calls, "banned call: " + node.func.id
    print("AST_SELF_AUDIT=PASS nodes=" + str(nodes))


def main():
    check_lex_dba()
    check_ssg_vs_brute()
    check_3sat_reduction()
    ast_self_audit()
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
