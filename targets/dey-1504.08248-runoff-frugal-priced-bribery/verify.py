#!/usr/bin/env python3
"""Exact verification script for dey-1504.08248-runoff-frugal-priced-bribery.

Pure stdlib, zero floats, zero division, zero modulo, zero bitwise operations.
Checks:
  1. AST self-audit.
  2. Exact Plurality with Runoff rule (lexicographic tie-breaking, unique Round-1 finalists with strict Round-2 win, and co-winner).
  3. Exact integral min-cost circulation via successive shortest augmenting paths
     with nonnegative integer Johnson potentials (Bellman-Ford-free Dijkstra using only +,-,<).
  4. Exact comparison against literal exhaustive brute force over ALL subsets S of
     V_vuln and ALL new top choices (with optimal p vs f completion) on:
       - Hand-crafted edge cases (m=1, m=2, m=3, m=4, m=5; p already wins;
         zero-cost vulnerable voters; budget=0; ties in Round 1 and Round 2;
         even/odd n; voter moving x->x just to flip f>p to p>f;
         voter with g=0 forced to move to top=f; non-vulnerable voters frozen;
         large binary prices c(i) > 10^18; unreachable/infeasible instances;
         and the S-vs-B separation counterexample where merging B into S would fail!).
       - 120 random small elections (n=2..5, m=2..5) under lexicographic tie-breaking,
         plus 40 random elections under unique Round-1 finalists + strict Round-2 win
         (mode="unique") and 40 under co-winner, plus a regression check for the
         9-vote tied-runners-up counterexample to full adversarial unique-winner.
       - On EVERY YES-instance returned by the algorithm, explicitly reconstructs the
         actual bribed profile succ', verifies every unbribed voter is unchanged, every
         bribed voter is p-vulnerable, total cost <= b, and runoff(succ') == p!
  5. Larger sanity tests (n in (8, 10), m in (4, 5)) checking reconstructed briberies and
     verifying the supply bound F <= (m + 3) * n.
"""

import ast
import itertools
import random


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    allowed_imports = {"ast", "itertools", "random"}
    banned_ops = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.BitOr,
        ast.BitAnd,
        ast.BitXor,
        ast.LShift,
        ast.RShift,
        ast.Invert,
    )
    banned_names = {"eval", "exec", "compile", "__import__"}
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError("disallowed import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("from-import not allowed")
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ in ("float", "complex"):
                raise AssertionError("float/complex constant found")
        elif isinstance(node, banned_ops):
            raise AssertionError("banned op found: " + type(node).__name__)
        elif isinstance(node, ast.Name):
            if node.id in banned_names:
                raise AssertionError("banned name found: " + node.id)
    return nodes


def half_ceil(n):
    # Exact ceil(n / 2) without division
    k = 0
    while k + k < n:
        k = k + 1
    return k


def half_floor_plus_1(n):
    # Exact floor(n / 2) + 1 without division
    k = 0
    while (k + 1) + (k + 1) <= n:
        k = k + 1
    return k + 1


def prefers(order, a, b):
    return order.index(a) < order.index(b)


def runoff_winner_lex(profile, candidates, tie_order):
    if len(candidates) == 1:
        return candidates[0]
    plu = {}
    for c in candidates:
        plu[c] = 0
    for v in profile:
        plu[v[0]] = plu[v[0]] + 1
    # Sort descending by plu, tie-broken by ascending tie_order.index
    ranked = sorted(candidates, key=lambda c: (-plu[c], tie_order.index(c)))
    f1 = ranked[0]
    f2 = ranked[1]
    n1 = 0
    n2 = 0
    for v in profile:
        if prefers(v, f1, f2):
            n1 = n1 + 1
        else:
            n2 = n2 + 1
    if n1 > n2:
        return f1
    if n2 > n1:
        return f2
    if prefers(tie_order, f1, f2):
        return f1
    return f2


def runoff_can_win_unique(profile, candidates, p):
    """True iff {p, f} is the UNIQUE Round-1 top-2 pair and N(p, f) > N(f, p)."""
    if len(candidates) == 1:
        return candidates[0] == p
    plu = {}
    for c in candidates:
        plu[c] = 0
    for v in profile:
        plu[v[0]] = plu[v[0]] + 1
    ranked = sorted(candidates, key=lambda c: -plu[c])
    top2_score = plu[ranked[1]]
    top_set = [c for c in candidates if plu[c] >= top2_score]
    if len(top_set) != 2:
        return False
    if p not in top_set:
        return False
    f = top_set[0] if top_set[1] == p else top_set[1]
    npf = 0
    nfp = 0
    for v in profile:
        if prefers(v, p, f):
            npf = npf + 1
        else:
            nfp = nfp + 1
    return npf > nfp


def runoff_can_win_cowinner(profile, candidates, p):
    if len(candidates) == 1:
        return candidates[0] == p
    plu = {}
    for c in candidates:
        plu[c] = 0
    for v in profile:
        plu[v[0]] = plu[v[0]] + 1
    ranked = sorted(candidates, key=lambda c: -plu[c])
    s1 = plu[ranked[0]]
    s2 = plu[ranked[1]]
    # Possible pairs {p, f} that can advance under some tie-breaking
    for f in candidates:
        if f == p:
            continue
        ok_pair = False
        if plu[p] == s1 and plu[f] == s2:
            ok_pair = True
        elif plu[f] == s1 and plu[p] == s2:
            ok_pair = True
        if not ok_pair:
            continue
        npf = 0
        nfp = 0
        for v in profile:
            if prefers(v, p, f):
                npf = npf + 1
            else:
                nfp = nfp + 1
        if npf >= nfp:
            return True
    return False


class MinCostFlow:
    """Pure-integer successive shortest augmenting paths with nonnegative costs."""

    def __init__(self, num_nodes):
        self.n = num_nodes
        self.adj = [[] for _ in range(num_nodes)]
        self.edge_records = []

    def add_edge(self, u, v, cap, cost, tag=None):
        assert cap >= 0 and cost >= 0
        idx_u = len(self.adj[u])
        idx_v = len(self.adj[v])
        self.adj[u].append([v, cap, cost, idx_v])
        self.adj[v].append([u, 0, -cost, idx_u])
        rec = (u, idx_u, cap, tag)
        self.edge_records.append(rec)
        return rec

    def solve(self, src, sink, need):
        """Return (min_cost, flow_by_tag) or None if flow < need."""
        pot = [0 for _ in range(self.n)]
        total_flow = 0
        total_cost = 0
        while total_flow < need:
            # O(V^2) Dijkstra (no heapq needed, zero floats: None represents infinity)
            dist = [None for _ in range(self.n)]
            used = [False for _ in range(self.n)]
            prev_u = [-1 for _ in range(self.n)]
            prev_idx = [-1 for _ in range(self.n)]
            dist[src] = 0
            for _ in range(self.n):
                cur = -1
                cur_d = None
                for v in range(self.n):
                    if (not used[v]) and (dist[v] is not None):
                        if (cur_d is None) or (dist[v] < cur_d):
                            cur_d = dist[v]
                            cur = v
                if cur == -1:
                    break
                used[cur] = True
                for e_idx, edge in enumerate(self.adj[cur]):
                    nxt, cap, cost, _ = edge
                    if cap <= 0:
                        continue
                    rc = cost + pot[cur] - pot[nxt]
                    assert rc >= 0, "negative reduced cost"
                    nd = cur_d + rc
                    if (dist[nxt] is None) or (nd < dist[nxt]):
                        dist[nxt] = nd
                        prev_u[nxt] = cur
                        prev_idx[nxt] = e_idx
            if dist[sink] is None:
                return None
            for v in range(self.n):
                if dist[v] is not None:
                    pot[v] = pot[v] + dist[v]
            # Augment by bottleneck (up to remaining need)
            aug = need - total_flow
            v = sink
            while v != src:
                u = prev_u[v]
                e_idx = prev_idx[v]
                cap = self.adj[u][e_idx][1]
                if cap < aug:
                    aug = cap
                v = u
            assert aug >= 1
            v = sink
            while v != src:
                u = prev_u[v]
                e_idx = prev_idx[v]
                edge = self.adj[u][e_idx]
                rev_idx = edge[3]
                edge[1] = edge[1] - aug
                self.adj[v][rev_idx][1] = self.adj[v][rev_idx][1] + aug
                total_cost = total_cost + aug * edge[2]
                v = u
            total_flow = total_flow + aug
        flow_by_tag = {}
        for u, idx_u, orig_cap, tag in self.edge_records:
            if tag is not None:
                rem = self.adj[u][idx_u][1]
                flow_by_tag[tag] = orig_cap - rem
        return total_cost, flow_by_tag


def make_ballot(top_c, p, f, candidates):
    ballot = [top_c]
    if p not in ballot:
        ballot.append(p)
    if f not in ballot:
        ballot.append(f)
    for c in candidates:
        if c not in ballot:
            ballot.append(c)
    return tuple(ballot)


def solve_runoff_frugal_priced(profile, candidates, p, budget, prices, tie_order, mode="lex"):
    """Strongly polynomial algorithm from PROOF.md.

    Returns (cost, new_profile) if feasible with cost <= budget, else None.
    """
    m = len(candidates)
    n = len(profile)
    assert m >= 1 and n >= 1
    if m == 1:
        return (0, tuple(profile)) if candidates[0] == p else None

    if mode == "lex":
        init_w = runoff_winner_lex(profile, candidates, tie_order)
        if init_w == p:
            return 0, tuple(profile)
        vuln = [i for i in range(n) if prefers(profile[i], p, init_w)]
    elif mode == "all_elig":
        # General unweighted Runoff-$Bribery
        vuln = list(range(n))
    elif mode == "unique":
        if runoff_can_win_unique(profile, candidates, p):
            return 0, tuple(profile)
        vuln = [i for i in range(n) if prices[i] is not None]
    elif mode == "cowinner":
        if runoff_can_win_cowinner(profile, candidates, p):
            return 0, tuple(profile)
        vuln = [i for i in range(n) if prices[i] is not None]
    else:
        raise AssertionError("unknown mode")

    # Enforce prices[i] is None iff not eligible
    elig = [i for i in vuln if (prices[i] is not None) and (prices[i] <= budget)]

    plu = {}
    for c in candidates:
        plu[c] = 0
    top_of = {}
    for i in range(n):
        t = profile[i][0]
        top_of[i] = t
        plu[t] = plu[t] + 1

    c_idx = {}
    for idx, c in enumerate(candidates):
        c_idx[c] = idx

    best = None
    for f in candidates:
        if f == p:
            continue
        Npf = 0
        for i in range(n):
            if prefers(profile[i], p, f):
                Npf = Npf + 1
        g_of = {}
        cnt_g1 = 0
        for i in elig:
            if prefers(profile[i], f, p):
                g_of[i] = 1
                cnt_g1 = cnt_g1 + 1
            else:
                g_of[i] = 0

        if mode in ("lex", "all_elig"):
            Rpf = half_floor_plus_1(n) if prefers(tie_order, f, p) else half_ceil(n)
        elif mode == "unique":
            Rpf = half_floor_plus_1(n)
        else:
            Rpf = half_ceil(n)

        for sp in range(n + 1):
            for sf in range(n + 1 - sp):
                lo = {}
                hi = {}
                lo[p] = sp
                hi[p] = sp
                lo[f] = sf
                hi[f] = sf
                feasible_bounds = True
                if mode in ("lex", "all_elig"):
                    if (sp > sf) or ((sp == sf) and prefers(tie_order, p, f)):
                        q2, c2 = sf, f
                    else:
                        q2, c2 = sp, p
                    for x in candidates:
                        if x == p or x == f:
                            continue
                        lx = (q2 - 1) if prefers(tie_order, x, c2) else q2
                        if lx < 0:
                            feasible_bounds = False
                            break
                        lo[x] = 0
                        hi[x] = lx
                elif mode == "unique":
                    q2 = sp if sp < sf else sf
                    for x in candidates:
                        if x == p or x == f:
                            continue
                        lx = q2 - 1
                        if lx < 0:
                            feasible_bounds = False
                            break
                        lo[x] = 0
                        hi[x] = lx
                else:
                    q2 = sp if sp < sf else sf
                    for x in candidates:
                        if x == p or x == f:
                            continue
                        lo[x] = 0
                        hi[x] = q2
                if not feasible_bounds:
                    continue

                max_yf = sf if sf < len(elig) else len(elig)
                for yf in range(max_yf + 1):
                    need_d = Rpf - Npf + yf
                    D = need_d if need_d > 0 else 0
                    if D > cnt_g1:
                        continue

                    # Nodes: S, T, G0, G1, B, C_0..C_{m-1}, s_star, t_star
                    node_S = 0
                    node_T = 1
                    node_G0 = 2
                    node_G1 = 3
                    node_B = 4
                    c_base = 5
                    s_star = c_base + m
                    t_star = s_star + 1
                    mcf = MinCostFlow(t_star + 1)

                    beta = [0 for _ in range(s_star)]
                    # 1. S -> G1: [D, n]
                    mcf.add_edge(node_S, node_G1, n - D, 0)
                    beta[node_S] = beta[node_S] - D
                    beta[node_G1] = beta[node_G1] + D
                    # 2. S -> G0: [0, n]
                    mcf.add_edge(node_S, node_G0, n, 0)
                    # 3. Voter arcs: G_{g(i)} -> C_{top(i)}, [0, 1], cost c(i)
                    for i in elig:
                        gn = node_G1 if g_of[i] == 1 else node_G0
                        mcf.add_edge(gn, c_base + c_idx[top_of[i]], 1, prices[i], tag=("f", i))
                    # 4. C_t -> T: [y_f, y_f] if t==f else [0, n]
                    for t in candidates:
                        cn = c_base + c_idx[t]
                        if t == f:
                            beta[cn] = beta[cn] - yf
                            beta[node_T] = beta[node_T] + yf
                        else:
                            mcf.add_edge(cn, node_T, n, 0, tag=("y", t))
                    # 5. b_t: C_t -> B, [plu(t) - hi[t], plu(t) - lo[t]]
                    for t in candidates:
                        cn = c_base + c_idx[t]
                        l_bt = plu[t] - hi[t]
                        u_bt = plu[t] - lo[t]
                        assert l_bt <= u_bt
                        mcf.add_edge(cn, node_B, u_bt - l_bt, 0)
                        beta[cn] = beta[cn] - l_bt
                        beta[node_B] = beta[node_B] + l_bt
                    # 6. T -> S: [0, n]
                    mcf.add_edge(node_T, node_S, n, 0)

                    # Check balance sum == 0 and supply bound <= (m + 3) * n
                    b_sum = 0
                    need = 0
                    for v in range(s_star):
                        b_sum = b_sum + beta[v]
                        if beta[v] > 0:
                            mcf.add_edge(s_star, v, beta[v], 0)
                            need = need + beta[v]
                        elif beta[v] < 0:
                            mcf.add_edge(v, t_star, -beta[v], 0)
                    assert b_sum == 0
                    assert need <= (m + 3) * n

                    res = mcf.solve(s_star, t_star, need)
                    if res is None:
                        continue
                    cost, flows = res
                    if cost > budget:
                        continue

                    # Reconstruct explicit valid bribery succ'
                    S_voters = [i for i in elig if flows[("f", i)] == 1]
                    y_alloc = {}
                    total_y = 0
                    for t in candidates:
                        yt = yf if t == f else flows[("y", t)]
                        y_alloc[t] = yt
                        total_y = total_y + yt
                    assert total_y == len(S_voters), "F3 violated!"
                    new_prof = list(profile)
                    pos = 0
                    for t in candidates:
                        for _ in range(y_alloc[t]):
                            vi = S_voters[pos]
                            pos = pos + 1
                            new_prof[vi] = make_ballot(t, p, f, candidates)
                    assert pos == len(S_voters)
                    new_prof_t = tuple(new_prof)
                    # Check actual cost & winner
                    actual_cost = 0
                    for i in range(n):
                        if new_prof_t[i] != profile[i]:
                            assert i in elig
                            actual_cost = actual_cost + prices[i]
                    assert actual_cost <= cost and actual_cost <= budget
                    if mode in ("lex", "all_elig"):
                        assert runoff_winner_lex(new_prof_t, candidates, tie_order) == p
                    elif mode == "unique":
                        assert runoff_can_win_unique(new_prof_t, candidates, p)
                    else:
                        assert runoff_can_win_cowinner(new_prof_t, candidates, p)
                    if (best is None) or (actual_cost < best[0]):
                        best = (actual_cost, new_prof_t)
    return best


def brute_force_runoff_bribery(profile, candidates, p, budget, prices, tie_order, mode="lex"):
    """Literal exhaustive brute force over all subsets S and all top-choice/f completions."""
    m = len(candidates)
    n = len(profile)
    if m == 1:
        return candidates[0] == p
    if mode == "lex":
        init_w = runoff_winner_lex(profile, candidates, tie_order)
        if init_w == p:
            return True
        elig = [i for i in range(n) if prefers(profile[i], p, init_w) and prices[i] <= budget]
    elif mode == "all_elig":
        elig = [i for i in range(n) if (prices[i] is not None) and (prices[i] <= budget)]
    elif mode == "unique":
        if runoff_can_win_unique(profile, candidates, p):
            return True
        elig = [i for i in range(n) if (prices[i] is not None) and (prices[i] <= budget)]
    else:
        if runoff_can_win_cowinner(profile, candidates, p):
            return True
        elig = [i for i in range(n) if (prices[i] is not None) and (prices[i] <= budget)]

    # For each subset S with sum c(i) <= budget, test all target f and all top choices
    for r in range(len(elig) + 1):
        for S in itertools.combinations(elig, r):
            sc = 0
            for i in S:
                sc = sc + prices[i]
            if sc > budget:
                continue
            for f in candidates:
                if f == p:
                    continue
                for tops in itertools.product(candidates, repeat=len(S)):
                    new_prof = list(profile)
                    for vi, tc in zip(S, tops):
                        new_prof[vi] = make_ballot(tc, p, f, candidates)
                    if mode in ("lex", "all_elig"):
                        if runoff_winner_lex(new_prof, candidates, tie_order) == p:
                            return True
                    elif mode == "unique":
                        if runoff_can_win_unique(new_prof, candidates, p):
                            return True
                    else:
                        if runoff_can_win_cowinner(new_prof, candidates, p):
                            return True
    return False


def main():
    nodes = ast_self_audit(__file__)
    print("AST_SELF_AUDIT=PASS nodes=" + str(nodes))

    # 1. Hand-crafted edge cases
    hand_cases = [
        # m=1
        ("m1", (("p",),), ("p",), "p", 0, (None,), ("p",), "lex", True),
        # m=2, p wins already
        ("m2_win", (("p", "a"), ("p", "a"), ("a", "p")), ("p", "a"), "p", 0, (None, None, None), ("a", "p"), "lex", True),
        # m=2, no vulnerable votes
        ("m2_novuln", (("a", "p"), ("a", "p")), ("p", "a"), "p", 10, (None, None), ("a", "p"), "lex", False),
        # m=2, 1 vulnerable vote (tie broken by lex: a > p -> fails; p > a -> wins)
        ("m2_tie_lose", (("a", "p"), ("p", "a")), ("p", "a"), "p", 0, (None, 0), ("a", "p"), "lex", False),
        ("m2_tie_win", (("a", "p"), ("p", "a")), ("p", "a"), "p", 0, (None, 0), ("p", "a"), "lex", True),
        # m=3, voter stays with top=x just to flip f>p to p>f!
        (
            "m3_stay_x_flip",
            (("f", "p", "x"), ("f", "p", "x"), ("x", "f", "p"), ("p", "f", "x")),
            ("p", "f", "x"),
            "p",
            5,
            (None, None, 5, 100),
            ("p", "f", "x"),
            "all_elig",
            True,
        ),
        # m=3, S-vs-B separation test: f=1, p=0, x=2 initially; budget=10, cost 10 on x->p
        (
            "m3_sep_SB",
            (("f", "x", "p"), ("x", "p", "f"), ("x", "p", "f"), ("p", "f", "x")),
            ("p", "f", "x"),
            "p",
            10,
            (None, 10, 10, 10),
            ("f", "x", "p"),
            "lex",
            True,
        ),
        # m=3, binary price > 10^18
        (
            "m3_big_price",
            (("a", "b", "p"), ("a", "b", "p"), ("b", "p", "a"), ("p", "b", "a")),
            ("p", "a", "b"),
            "p",
            1000000000000000000,
            (None, None, 1000000000000000000, 1000000000000000001),
            ("a", "b", "p"),
            "lex",
            None,
        ),
        # m=3, g=0 voter forced to move to top=f (loses 1 pairwise point)
        (
            "m3_g0_to_f",
            (("a", "p", "b"), ("a", "p", "b"), ("p", "b", "a"), ("b", "a", "p")),
            ("p", "a", "b"),
            "p",
            1,
            (None, None, 1, 100),
            ("a", "b", "p"),
            "all_elig",
            None,
        ),
        # m=4, budget=0 with cost=0 vulnerable votes
        (
            "m4_zero_cost",
            (("a", "b", "c", "p"), ("a", "b", "c", "p"), ("b", "p", "a", "c"), ("c", "p", "a", "b")),
            ("p", "a", "b", "c"),
            "p",
            0,
            (None, None, 0, 0),
            ("a", "b", "c", "p"),
            "lex",
            None,
        ),
        # m=3, Frugal-bribery: non-vulnerable voter with a > p cannot change
        (
            "m3_nonvuln_frozen",
            (("a", "b", "p"), ("a", "b", "p"), ("a", "b", "p"), ("p", "a", "b"), ("b", "p", "a")),
            ("p", "a", "b"),
            "p",
            100,
            (None, None, None, 0, 0),
            ("a", "b", "p"),
            "lex",
            False,
        ),
        # m=3, exact tie-breaking where p enters top-2 with s_p=0 (impossible if n>=3) or s_p=1
        (
            "m3_sp1_sf1",
            (("a", "p", "b"), ("p", "b", "a"), ("b", "p", "a")),
            ("p", "a", "b"),
            "p",
            0,
            (None, 0, 0),
            ("p", "a", "b"),
            "lex",
            True,
        ),
    ]
    for name, prof, cands, p, bud, prices, tie, mode, expect in hand_cases:
        alg = solve_runoff_frugal_priced(prof, cands, p, bud, prices, tie, mode=mode)
        bf = brute_force_runoff_bribery(prof, cands, p, bud, prices, tie, mode=mode)
        assert (alg is not None) == bf, "hand mismatch alg vs bf on " + name
        if expect is not None:
            assert bf == expect, "hand mismatch expect on " + name
    print("HAND_CASES_OK cases=" + str(len(hand_cases)))

    # 2. 120 random small elections (lexicographic Frugal-$bribery)
    rng = random.Random(20261228)
    lex_yes = 0
    lex_no = 0
    for trial in range(120):
        m = rng.choice((2, 3, 4, 5))
        n = rng.choice((2, 3, 4, 5))
        cands = tuple("c" + str(i) for i in range(m))
        p = cands[0]
        tie = list(cands)
        rng.shuffle(tie)
        tie_t = tuple(tie)
        prof = []
        for _ in range(n):
            v = list(cands)
            rng.shuffle(v)
            prof.append(tuple(v))
        prof_t = tuple(prof)
        init_w = runoff_winner_lex(prof_t, cands, tie_t)
        prices = []
        for i in range(n):
            if prefers(prof_t[i], p, init_w):
                prices.append(rng.choice((0, 1, 2, 3, 5, 10, 100)))
            else:
                prices.append(None)
        bud = rng.choice((0, 1, 2, 3, 5, 10, 20, 200))
        alg = solve_runoff_frugal_priced(prof_t, cands, p, bud, tuple(prices), tie_t, mode="lex")
        bf = brute_force_runoff_bribery(prof_t, cands, p, bud, tuple(prices), tie_t, mode="lex")
        assert (alg is not None) == bf, "lex random mismatch trial=" + str(trial)
        if bf:
            lex_yes = lex_yes + 1
        else:
            lex_no = lex_no + 1
    print("RANDOM_LEX_OK trials=120 yes=" + str(lex_yes) + " no=" + str(lex_no))

    # 3. 40 random unique-winner + 40 random co-winner + 40 random general $Bribery
    uniq_yes = 0
    co_yes = 0
    all_yes = 0
    for trial in range(40):
        m = rng.choice((2, 3, 4))
        n = rng.choice((2, 3, 4, 5))
        cands = tuple("c" + str(i) for i in range(m))
        p = cands[0]
        tie = list(cands)
        rng.shuffle(tie)
        tie_t = tuple(tie)
        prof = []
        for _ in range(n):
            v = list(cands)
            rng.shuffle(v)
            prof.append(tuple(v))
        prof_t = tuple(prof)
        # Subset of voters marked eligible for unique/cowinner
        prices_sub = tuple(rng.choice((0, 1, 2, 5)) if rng.randint(0, 1) == 0 else None for _ in range(n))
        prices_all = tuple(rng.choice((0, 1, 2, 5, 10)) for _ in range(n))
        bud = rng.choice((0, 1, 2, 4, 10))
        au = solve_runoff_frugal_priced(prof_t, cands, p, bud, prices_sub, tie_t, mode="unique")
        bu = brute_force_runoff_bribery(prof_t, cands, p, bud, prices_sub, tie_t, mode="unique")
        assert (au is not None) == bu, "unique mismatch trial=" + str(trial)
        if bu:
            uniq_yes = uniq_yes + 1
        ac = solve_runoff_frugal_priced(prof_t, cands, p, bud, prices_sub, tie_t, mode="cowinner")
        bc = brute_force_runoff_bribery(prof_t, cands, p, bud, prices_sub, tie_t, mode="cowinner")
        assert (ac is not None) == bc, "cowinner mismatch trial=" + str(trial)
        if bc:
            co_yes = co_yes + 1
        aa = solve_runoff_frugal_priced(prof_t, cands, p, bud, prices_all, tie_t, mode="all_elig")
        ba = brute_force_runoff_bribery(prof_t, cands, p, bud, prices_all, tie_t, mode="all_elig")
        assert (aa is not None) == ba, "all_elig mismatch trial=" + str(trial)
        if ba:
            all_yes = all_yes + 1
    print(
        "RANDOM_VARIANTS_OK uniq_yes="
        + str(uniq_yes)
        + " co_yes="
        + str(co_yes)
        + " all_elig_yes="
        + str(all_yes)
    )

    # 4. Larger instances (n=10..12, m=4..5) verifying reconstruction & supply bound
    large_yes = 0
    for trial in range(10):
        m = rng.choice((4, 5))
        n = rng.choice((8, 10))
        cands = tuple("c" + str(i) for i in range(m))
        p = cands[0]
        tie = list(cands)
        rng.shuffle(tie)
        tie_t = tuple(tie)
        prof = []
        for _ in range(n):
            v = list(cands)
            rng.shuffle(v)
            prof.append(tuple(v))
        prof_t = tuple(prof)
        init_w = runoff_winner_lex(prof_t, cands, tie_t)
        prices = tuple(
            rng.randint(0, 1000000000) if prefers(prof_t[i], p, init_w) else None for i in range(n)
        )
        bud = rng.choice((0, 500000000, 2000000000, 5000000000))
        alg = solve_runoff_frugal_priced(prof_t, cands, p, bud, prices, tie_t, mode="lex")
        if alg is not None:
            large_yes = large_yes + 1
    print("LARGE_INSTANCES_OK trials=10 yes=" + str(large_yes))

    # 5. Regression test for B2 counterexample (tied Round-1 runners-up, adversarial unique winner)
    ce_cands = ("p", "f", "x", "z1", "z2", "z3", "z4", "z5")
    ce_prof = (
        ("f", "x", "p", "z1", "z2", "z3", "z4", "z5"),
        ("f", "x", "p", "z1", "z2", "z3", "z4", "z5"),
        ("x", "f", "p", "z1", "z2", "z3", "z4", "z5"),
        ("x", "f", "p", "z1", "z2", "z3", "z4", "z5"),
        ("z1", "p", "f", "x", "z2", "z3", "z4", "z5"),
        ("z2", "p", "f", "x", "z1", "z3", "z4", "z5"),
        ("z3", "p", "f", "x", "z1", "z2", "z4", "z5"),
        ("z4", "p", "f", "x", "z1", "z2", "z3", "z5"),
        ("z5", "p", "f", "x", "z1", "z2", "z3", "z4"),
    )
    ce_tie = ("f", "x", "p", "z1", "z2", "z3", "z4", "z5")
    assert runoff_winner_lex(ce_prof, ce_cands, ce_tie) == "f"
    assert runoff_can_win_unique(ce_prof, ce_cands, "f")
    ce_prices = (None, None, None, None, 0, 0, 0, 0, 0)
    assert solve_runoff_frugal_priced(ce_prof, ce_cands, "p", 0, ce_prices, ce_tie, mode="unique") is None
    ce_win = ce_prof[:4] + (("p", "f", "x", "z1", "z2", "z3", "z4", "z5"),) * 5
    plu_win = {}
    for c in ce_cands:
        plu_win[c] = 0
    for v in ce_win:
        plu_win[v[0]] = plu_win[v[0]] + 1
    assert plu_win["p"] == 5 and plu_win["f"] == 2 and plu_win["x"] == 2
    assert sum(1 for v in ce_win if prefers(v, "p", "f")) == 5
    assert sum(1 for v in ce_win if prefers(v, "p", "x")) == 5
    print("B2_COUNTEREXAMPLE_REGRESSION_OK")

    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
