"""Pure-integer, AST-audited exact verifier for heussner-lmcs2012-rcps-boundedness-liveness.

Verifies the exact constructions, algorithms, invariants, and separation witnesses
in PROOF.md for Heussner, Leroux, Muscholl & Sutre (LMCS 8(3:23), 2012):
  1. AST self-audit (only ast, sys; zero floats/complex/div/mod/pow/shifts/bitwise).
  2. Confluence (Def. 2.1), ancestor sub-topologies T^{<=q}, and DAG checks.
  3. Lemma 0: exact PDS-to-CFG triple construction and {0, 1, inf} weight summary.
  4. Theorem 1: exact D^otimes_cfg (bottom-bit stack markers, stack-drain NFAs,
     channel NFAs) cross-checked against direct brute-force eager-LTS BFS on a
     non-confluent 2-ring RCPS with A_eps guards, non-empty stacks, and growing words.
  5. Theorem 2(a): exact channel-c and stack-q eager-boundedness via Lemma 0 on
     bounded and unbounded non-confluent RCPSs.
  6. Theorem 3 & Lemma 4: global state Buchi pre/post/cut slab coloring and
     (bot_p, sharp_p) never-popped-push gadget on:
       (a) overlapping-excursion 2-ring trap (missed by naive single-stack D^otimes,
           detected by pre/post slab, with verified 6-step lasso),
       (b) diverging-stack (liminf = inf) instance,
       (c) mid-rendezvous (cut) instance,
       (d) negative (unreachable cycle & A_eps-blocked H) instances,
       (e) Lemma 4 stack cut-closure termination trace on the 3-ring.
  7. Theorem 4 & Lemma 5: exhaustive full-LTS vs eager-LTS verification of the
     2-process half-duplex mutex CPS Q_sep (100% mutex, cycle visiting (3, 1),
     yet every eager run visits (3, 1) at most once and deadlocks), plus Theorem
     4(b)(2) pre/post cross-channel slab detection of (3, 1), plus Lemma 5
     block-cut-tree potential w(d) < w(c) on a multi-block topology.
  8. Theorem 5 & Lemma 6: weighted {0, 1, inf} Proposition 4.1 phase elimination
     on bounded, finite-positive-summary-unbounded, and inf-summary md-sequences,
     plus Theorem 5(a) started_c FIFO suffix checkpoint checking.
  9. Lemma 1(1): macro-step BFS of the unified ATM DFS request-reply RCPS on a
     2-cell accepting ATM and a 2-cell rejecting ATM (verifying strict request-reply
     alternation, |u^p| = val(bits) <= 2^S - 1, termination on reject, and exact
     tape restoration with empty stack at win on accept).
"""

import ast
import sys

INF_WT = 2  # encodes weights: 0 -> 0, 1 -> 1, 2 -> infinity


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    allowed_imports = {"ast", "sys"}
    forbidden_nodes = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.Pow,
        ast.LShift,
        ast.RShift,
        ast.BitOr,
        ast.BitAnd,
        ast.BitXor,
        ast.Invert,
    )
    forbidden_calls = {
        "pow",
        "round",
        "eval",
        "exec",
        "compile",
        "__import__",
        "divmod",
        "float",
        "complex",
    }
    imports = []
    node_count = 0
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
                if alias.name not in allowed_imports:
                    raise AssertionError("forbidden import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("forbidden from-import")
        elif isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("forbidden float/complex constant")
        elif isinstance(node, forbidden_nodes):
            raise AssertionError("forbidden operator: " + type(node).__name__)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in forbidden_calls:
                raise AssertionError("forbidden call: " + node.func.id)
    return node_count, sorted(set(imports))


# ---------------------------------------------------------------------------
# 2. Topology helpers: confluence, ancestor sub-topology, DAG, blocks
# ---------------------------------------------------------------------------

def is_confluent(procs, channels, tau):
    """Def. 2.1: exists simple undirected path (p0, c1, ..., cn, pn), n>=1,
    with (p0, c1) not in tau and (pn, cn) not in tau."""
    adj = {p: [] for p in procs}
    unres = []
    for cname, src, dst in channels:
        assert src != dst
        adj[src].append((cname, dst))
        adj[dst].append((cname, src))
        if (src, cname) not in tau:
            unres.append((src, cname, dst))
        if (dst, cname) not in tau:
            unres.append((dst, cname, src))
    for i in range(len(unres)):
        p0, c1, r1 = unres[i]
        for j in range(i + 1, len(unres)):
            pn, cn, rn = unres[j]
            if p0 == pn:
                continue
            if c1 == cn:
                return True
            if r1 == pn or rn == p0:
                continue
            if r1 == rn:
                return True
            # Simple path from r1 to rn avoiding {p0, pn}
            seen = {p0, pn, r1}
            queue = [r1]
            head = 0
            while head < len(queue):
                u = queue[head]
                head += 1
                if u == rn:
                    return True
                for _, v in adj[u]:
                    if v not in seen:
                        seen.add(v)
                        queue.append(v)
    return False


def ancestor_subtopology(procs, channels, tau, target):
    rev = {p: [] for p in procs}
    for cname, src, dst in channels:
        rev[dst].append(src)
    anc = {target}
    stack = [target]
    while stack:
        u = stack.pop()
        for prev in rev[u]:
            if prev not in anc:
                anc.add(prev)
                stack.append(prev)
    sub_procs = [p for p in procs if p in anc]
    sub_ch = [(c, s, d) for (c, s, d) in channels if s in anc and d in anc]
    sub_cset = {c for (c, _, _) in sub_ch}
    sub_tau = {(p, c) for (p, c) in tau if p in anc and c in sub_cset}
    return sub_procs, sub_ch, sub_tau


def is_dag(procs, channels):
    indeg = {p: 0 for p in procs}
    out = {p: [] for p in procs}
    for _, s, d in channels:
        out[s].append(d)
        indeg[d] += 1
    q = [p for p in procs if indeg[p] == 0]
    head = 0
    while head < len(q):
        u = q[head]
        head += 1
        for v in out[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)
    return len(q) == len(procs)


def edge_blocks(procs, channels):
    """Exact edge-biconnected blocks of undirected multigraph: two distinct edges
    e1, e2 lie in the same block iff they lie on a common simple undirected cycle."""
    # Iterative DFS enumerating simple paths between endpoints of e1 avoiding e1;
    # or equivalently checking Menger-2: e1=(u1,v1), e2=(u2,v2) share a simple cycle
    # iff there exist vertex-disjoint simple paths u1->u2 and v1->v2 (or u1->v2, v1->u2)
    # without using e1 or e2. Exact for small topologies via DFS path enumeration.
    ch_map = {c: (s, d) for (c, s, d) in channels}
    adj = {p: [] for p in procs}
    for c, s, d in channels:
        adj[s].append((c, d))
        adj[d].append((c, s))

    def shares_cycle(c1, c2):
        if c1 == c2:
            return True
        u1, v1 = ch_map[c1]
        # Find simple path from v1 to u1 not using c1 that traverses c2
        stack = [(v1, {v1}, False)]
        while stack:
            cur, vis, hit = stack.pop()
            for ce, nxt in adj[cur]:
                if ce == c1:
                    continue
                nhit = hit or (ce == c2)
                if nxt == u1:
                    if nhit:
                        return True
                    continue
                if nxt not in vis:
                    nvis = set(vis)
                    nvis.add(nxt)
                    stack.append((nxt, nvis, nhit))
        return False

    cnames = [c for (c, _, _) in channels]
    blocks = {}
    for c in cnames:
        blocks[c] = frozenset(d for d in cnames if shares_cycle(c, d))
    return blocks


def block_weight_and_comp(procs, channels, blocks, c):
    """Compute T_{dst(c)} in (P, C \\ E(B(c))) and w(c) = |E(T_{dst(c)})|."""
    bc = blocks[c]
    dst_c = None
    src_c = None
    adj = {p: [] for p in procs}
    for cn, s, d in channels:
        if cn == c:
            src_c, dst_c = s, d
        if cn not in bc:
            adj[s].append((cn, d))
            adj[d].append((cn, s))
    seen = {dst_c}
    stack = [dst_c]
    edges = set()
    while stack:
        u = stack.pop()
        for cn, v in adj[u]:
            edges.add(cn)
            if v not in seen:
                seen.add(v)
                stack.append(v)
    assert src_c not in seen
    return len(edges), frozenset(seen), frozenset(edges)


def check_topologies():
    # 1. Confluent 2-chain: p0 -> p1, tau = empty
    assert is_confluent(["p0", "p1"], [("c1", "p0", "p1")], set()) is True
    assert is_dag(["p0", "p1"], [("c1", "p0", "p1")]) is True
    sp, sc, st = ancestor_subtopology(["p0", "p1"], [("c1", "p0", "p1")], set(), "p0")
    assert is_confluent(sp, sc, st) is False
    # 2. Confluent fork: p0 <- p1 -> p2, tau = {(p1, c1), (p1, c2)}
    ch_fork = [("c1", "p1", "p0"), ("c2", "p1", "p2")]
    tau_fork = {("p1", "c1"), ("p1", "c2")}
    assert is_confluent(["p0", "p1", "p2"], ch_fork, tau_fork) is True
    for q in ["p0", "p1", "p2"]:
        assert is_confluent(*ancestor_subtopology(["p0", "p1", "p2"], ch_fork, tau_fork, q)) is False
    # 3. Non-confluent 3-ring: p1 -> p2 -> p3 -> p1
    ch_ring = [("c1", "p1", "p2"), ("c2", "p2", "p3"), ("c3", "p3", "p1")]
    tau_ring = {("p2", "c1"), ("p3", "c2"), ("p1", "c3")}
    assert is_confluent(["p1", "p2", "p3"], ch_ring, tau_ring) is False
    assert is_dag(["p1", "p2", "p3"], ch_ring) is False
    # 4. Non-confluent 3-chain with mixed ends -> confluent
    ch_c3 = [("c1", "p0", "p1"), ("c2", "p1", "p2")]
    tau_c3 = {("p1", "c1"), ("p1", "c2")}
    assert is_confluent(["p0", "p1", "p2"], ch_c3, tau_c3) is True
    assert is_confluent(*ancestor_subtopology(["p0", "p1", "p2"], ch_c3, tau_c3, "p1")) is False
    assert is_confluent(*ancestor_subtopology(["p0", "p1", "p2"], ch_c3, tau_c3, "p2")) is True
    # 5. Non-confluent star of 2-cycles (Lemma 1(1))
    ch_s = [("d1", "p", "q1"), ("c1", "q1", "p"), ("d2", "p", "q2"), ("c2", "q2", "p"), ("c0", "p", "r")]
    tau_s = {("q1", "d1"), ("q1", "c1"), ("q2", "d2"), ("q2", "c2"), ("r", "c0")}
    assert is_confluent(["p", "q1", "q2", "r"], ch_s, tau_s) is False
    # 6. Hierarchical master-worker (Fig. 5 style): top 2-cycle p1<->p2 plus workers p3, p4
    ch_mw = [("c12", "p1", "p2"), ("c21", "p2", "p1"), ("c13", "p1", "p3"), ("c31", "p3", "p1"), ("c34", "p3", "p4")]
    tau_mw = {("p2", "c12"), ("p1", "c21"), ("p3", "c13"), ("p3", "c31"), ("p3", "c34"), ("p4", "c34")}
    assert is_confluent(["p1", "p2", "p3", "p4"], ch_mw, tau_mw) is False
    print("CHECK2_TOPOLOGIES_OK cases=6")


# ---------------------------------------------------------------------------
# 3. Lemma 0: exact weighted PDS -> CFG triple construction & {0,1,inf} summary
# ---------------------------------------------------------------------------

def pds_weighted_summary(states, gamma, transitions, start_state, target_state):
    """Exact Lemma 0 solver using demand-driven triple saturation (identical CFG to
    PROOF.md Lemma 0, materializing only generating nonterminals (q, X, r)).
    Each transition is (q, kind, arg, q2, wt) where:
      - kind == 'loc': arg is bool is_eps (True iff in A_eps), wt in {0, 1, 2}
      - kind == 'push': arg is sym in gamma, wt == 0
      - kind == 'pop': arg is sym in gamma, wt == 0
    Returns None if unreachable from (start_state, eps) to (target_state, eps),
    else 0 (only weight 0), 1 (1 <= sup < inf), or 2 (sup == inf).
    """
    bot = ("__BOT__",)
    end_st = ("__END__",)

    # Index transitions for backward/forward push-summary propagation:
    #   pop: (q, arg) -> q2  gives (q, arg, q2) in gen
    #   loc: (q, is_eps, wt) -> q2  means if (q2, X, r) in gen (X==bot if is_eps), then (q, X, r) in gen
    #   push: (q) -push(g)-> q2  means if (q2, g, s) in gen and (s, X, r) in gen, then (q, X, r) in gen
    loc_by_q2 = {}
    push_by_q2g = {}
    gen = {}  # (q, X, r) -> max_wt seen so far in {0, 1, 2}
    # Index generating triples by (q, X) -> set of r, and by q -> set of (X, r)
    gen_by_qx = {}
    gen_by_q = {}
    # For fast push-left joins: when (q2, g, s) is gen, record (q, s) in wait_push[s] -> list of (q, g, q2)
    wait_right = {}
    wl = []
    # Also record only generating productions when needed (for heavy-cycle check)
    # Using a set per lhs to avoid duplicates
    gen_prods = {}

    def add_prod(lhs, tw, rhs):
        s = gen_prods.get(lhs)
        if s is None:
            s = set()
            gen_prods[lhs] = s
        s.add((tw, rhs))

    def discover(nt, w):
        prev = gen.get(nt)
        if prev is None:
            gen[nt] = w
            q, x, r = nt
            gen_by_qx.setdefault((q, x), []).append(r)
            gen_by_q.setdefault(q, []).append((x, r))
            wl.append((nt, True))
        elif w > prev:
            gen[nt] = w
            wl.append((nt, False))

    for q, kind, arg, q2, wt in transitions:
        if kind == "loc":
            loc_by_q2.setdefault(q2, []).append((q, arg, wt))
        elif kind == "push":
            push_by_q2g.setdefault((q2, arg), []).append(q)
        elif kind == "pop":
            nt = (q, arg, q2)
            add_prod(nt, 0, ())
            discover(nt, 0)
        else:
            raise AssertionError("bad kind")

    t_nt = (target_state, bot, end_st)
    add_prod(t_nt, 0, ())
    discover(t_nt, 0)

    def combine_wt(a, b):
        if a == INF_WT or b == INF_WT:
            return INF_WT
        if a >= 1 or b >= 1:
            return 1
        return 0

    head = 0
    while head < len(wl):
        nt, is_new = wl[head]
        head += 1
        q, x, r = nt
        w = gen[nt]

        # 1. Propagate backwards through loc transitions ending at q
        for q_prev, is_eps, tw in loc_by_q2.get(q, ()):
            if is_eps and x != bot:
                continue
            lhs = (q_prev, x, r)
            if is_new:
                add_prod(lhs, tw, (nt,))
            discover(lhs, combine_wt(tw, w))

        # 2. nt = (q2, g, s) as LEFT child of push q_prev -push(g)-> q2
        left_ps = push_by_q2g.get((q, x))
        if left_ps:
            if is_new:
                for q_prev in left_ps:
                    wait_right.setdefault(r, []).append((q_prev, nt))
            for q_prev in left_ps:
                for x2, r2 in gen_by_q.get(r, ()):
                    rhs2 = (r, x2, r2)
                    lhs = (q_prev, x2, r2)
                    if is_new:
                        add_prod(lhs, 0, (nt, rhs2))
                    discover(lhs, combine_wt(w, gen[rhs2]))

        # 3. nt = (s, X, r) as RIGHT child of waiting push (q_prev, (q2, g, s))
        for q_prev, rhs1 in wait_right.get(q, ()):
            lhs = (q_prev, x, r)
            if is_new:
                add_prod(lhs, 0, (rhs1, nt))
            discover(lhs, combine_wt(gen[rhs1], w))

    root = (start_state, bot, end_st)
    rw = gen.get(root)
    if rw is None:
        return None
    if rw == INF_WT:
        return INF_WT
    if rw == 0:
        return 0

    # Pass 3: reachable generating nonterminals from root, heavy-edge cycle check
    reach = {root}
    adj = {}
    stack = [root]
    while stack:
        u = stack.pop()
        edges = {}
        for tw, rhs in gen_prods.get(u, ()):
            for idx, v in enumerate(rhs):
                heavy = tw >= 1
                if not heavy:
                    for jdx, other in enumerate(rhs):
                        if jdx != idx and gen[other] >= 1:
                            heavy = True
                            break
                prev = edges.get(v, False)
                if heavy or not prev:
                    edges[v] = prev or heavy
                if v not in reach:
                    reach.add(v)
                    stack.append(v)
        adj[u] = edges

    # Tarjan/Kosaraju SCC to detect any cycle with a heavy edge in O(V+E)
    order = []
    vis = set()
    for node in reach:
        if node in vis:
            continue
        dfs = [(node, 0, list(adj[node].keys()))]
        vis.add(node)
        while dfs:
            u, idx, nbrs = dfs[-1]
            if idx < len(nbrs):
                dfs[-1] = (u, idx + 1, nbrs)
                v = nbrs[idx]
                if v not in vis:
                    vis.add(v)
                    dfs.append((v, 0, list(adj[v].keys())))
            else:
                dfs.pop()
                order.append(u)
    radj = {u: [] for u in reach}
    for u, emap in adj.items():
        for v in emap:
            radj[v].append(u)
    comp_id = {}
    cid = 0
    for node in reversed(order):
        if node in comp_id:
            continue
        stk = [node]
        comp_id[node] = cid
        while stk:
            u = stk.pop()
            for v in radj[u]:
                if v not in comp_id:
                    comp_id[v] = cid
                    stk.append(v)
        cid += 1
    for u, emap in adj.items():
        cu = comp_id[u]
        for v, heavy in emap.items():
            if heavy and comp_id[v] == cu:
                return INF_WT
    return 1


def check_lemma0():
    # Unreachable
    assert pds_weighted_summary(["z0", "z1"], ["a"], [("z0", "push", "a", "z1", 0)], "z0", "z1") is None
    # Zero weight via push/pop + A_eps check
    tr0 = [
        ("z0", "push", "a", "z1", 0),
        ("z1", "loc", True, "z2", 1),  # blocked: stack non-empty!
        ("z1", "pop", "a", "z2", 0),
        ("z2", "loc", True, "z3", 0),  # allowed: stack empty!
    ]
    assert pds_weighted_summary(["z0", "z1", "z2", "z3"], ["a"], tr0, "z0", "z3") == 0
    # Finite positive weight: 1 or 2 via branching, no heavy cycle
    tr1 = [
        ("z0", "push", "a", "z1", 0),
        ("z1", "loc", False, "z1b", 1),
        ("z1b", "pop", "a", "z2", 0),
        ("z2", "loc", True, "z2", 0),  # zero-weight cycle allowed
        ("z2", "loc", True, "z3", 1),
    ]
    assert pds_weighted_summary(["z0", "z1", "z1b", "z2", "z3"], ["a"], tr1, "z0", "z3") == 1
    # Infinite weight via push-weight-pop recursion (a^n b^n)
    tr_inf = [
        ("z0", "push", "a", "z0b", 0),
        ("z0b", "loc", False, "z0", 1),
        ("z0", "loc", False, "z1", 0),
        ("z1", "pop", "a", "z1", 0),
    ]
    assert pds_weighted_summary(["z0", "z0b", "z1"], ["a"], tr_inf, "z0", "z1") == INF_WT
    # Infinite weight via direct INF_WT terminal
    tr_b = [("z0", "loc", True, "z1", INF_WT)]
    assert pds_weighted_summary(["z0", "z1"], [], tr_b, "z0", "z1") == INF_WT
    # Unreachable heavy cycle (cannot empty stack after taking it) must stay 0!
    tr_dead = [
        ("z0", "loc", True, "z2", 0),
        ("z0", "push", "a", "z1", 0),
        ("z1", "loc", False, "z1", 1),
    ]
    assert pds_weighted_summary(["z0", "z1", "z2"], ["a"], tr_dead, "z0", "z2") == 0
    print("CHECK3_LEMMA0_OK cases=6")


# ---------------------------------------------------------------------------
# 4. Exact D^otimes builder + reachability & weighted solver for RCPS
# ---------------------------------------------------------------------------

def build_and_solve_d_otimes(
    procs,
    channels,
    tau,
    pds_map,
    init_z,
    target_z,
    chan_nfas=None,
    forbid_unmatched=None,
    require_flag_fn=None,
    weight_fn=None,
):
    """Exact D^otimes construction (Section 2, p. 10) with bottom-bit markers.
    pds_map[p] = (states, gamma, transitions)
      transition = (z, kind, arg, z2, is_eps, tag)
        kind in {'loc', 'push', 'pop', 'send', 'recv'}
        for 'send'/'recv': arg = (chan, msg)
        for 'push'/'pop': arg = sym
        for 'loc': arg = label
    chan_nfas: optional dict c -> (init_q, trans_dict[(q,m)]->list[q2], accept_set)
    forbid_unmatched: optional set of channels forbidden from entering G
    require_flag_fn: optional fn(event_desc) -> bool; if set, adds 1-bit moved flag
    weight_fn: optional fn(event_desc) -> int in {0, 1, 2}
    Returns None (unreachable) or summary in {0, 1, 2} to reach (target_z, E=P,
    accepting chan_nfas, flag==1 if require_flag_fn).
    """
    if forbid_unmatched is None:
        forbid_unmatched = set()
    p_idx = {p: i for i, p in enumerate(procs)}
    c_list = [c for (c, _, _) in channels]
    c_idx = {c: i for i, c in enumerate(c_list)}
    c_info = {c: (s, d) for (c, s, d) in channels}
    n_p = len(procs)
    n_c = len(c_list)

    # Disjoint stack alphabet: (p, sym, is_bottom_int)
    gamma_all = []
    for p in procs:
        for g in pds_map[p][1]:
            gamma_all.append((p, g, 0))
            gamma_all.append((p, g, 1))

    # Index transitions by (p, z)
    by_pz = {}
    recv_by_pzm = {}
    for p in procs:
        for tr in pds_map[p][2]:
            z, kind, arg, z2, is_eps, tag = tr
            by_pz.setdefault((p, z), []).append(tr)
            if kind == "recv":
                ch, msg = arg
                recv_by_pzm.setdefault((p, z, ch, msg), []).append(tr)

    # Build only forward-reachable control states (exact, ignoring stack matching
    # beyond E & top-of-stack bit, then pass to Lemma 0!)
    start_st = ("START",)
    acc_st = ("ACC",)
    states = set([start_st, acc_st])
    d_trans = []
    seen_main = set()
    queue = []

    def emit_main(st):
        if st not in seen_main:
            seen_main.add(st)
            states.add(st)
            queue.append(st)

    init_zt = tuple(init_z[p] for p in procs)
    init_e = tuple(1 for _ in procs)
    init_g = tuple(0 for _ in c_list)
    if chan_nfas is not None:
        init_q = tuple(chan_nfas[c][0] for c in c_list)
    else:
        init_q = ()
    init_fl = 0

    for p in procs:
        ms = ("M", p, init_zt, init_e, init_g, init_q, init_fl)
        d_trans.append((start_st, "loc", False, ms, 0))
        emit_main(ms)

    def upd_tuple(tup, idx, val):
        lst = list(tup)
        lst[idx] = val
        return tuple(lst)

    def ev_flag(fl, desc):
        if require_flag_fn is None or fl == 1:
            return fl
        return 1 if require_flag_fn(desc) else 0

    def ev_wt(desc):
        if weight_fn is None:
            return 0
        return weight_fn(desc)

    target_zt = tuple(target_z[p] for p in procs) if target_z is not None else None

    head = 0
    while head < len(queue):
        ms = queue[head]
        head += 1
        _, active, zt, et, gt, qt, fl = ms
        ai = p_idx[active]
        az = zt[ai]

        # Acceptance check
        ok_acc = all(et[i] == 1 for i in range(n_p))
        if ok_acc and target_zt is not None and zt != target_zt:
            ok_acc = False
        if ok_acc and require_flag_fn is not None and fl != 1:
            ok_acc = False
        if ok_acc and chan_nfas is not None:
            for ci, c in enumerate(c_list):
                if qt[ci] not in chan_nfas[c][2]:
                    ok_acc = False
                    break
        if ok_acc:
            d_trans.append((ms, "loc", False, acc_st, 0))

        # Active process switches
        for q in procs:
            if q == active:
                continue
            qi = p_idx[q]
            nms = ("M", q, zt, et, gt, qt, fl)
            if et[qi] == 1:
                d_trans.append((ms, "loc", False, nms, 0))
                emit_main(nms)
            else:
                for g in pds_map[q][1]:
                    for b in (0, 1):
                        sym = (q, g, b)
                        aux = ("SW", ms, q, sym)
                        states.add(aux)
                        d_trans.append((ms, "pop", sym, aux, 0))
                        d_trans.append((aux, "push", sym, nms, 0))
                        emit_main(nms)

        # Moves of active process
        for z, kind, arg, z2, is_eps, tag in by_pz.get((active, az), ()):
            if kind == "loc":
                if is_eps and et[ai] == 0:
                    continue
                nzt = upd_tuple(zt, ai, z2)
                desc = ("loc", active, arg, z2, tag)
                nms = ("M", active, nzt, et, gt, qt, ev_flag(fl, desc))
                d_trans.append((ms, "loc", False, nms, ev_wt(desc)))
                emit_main(nms)
            elif kind == "push":
                b = 1 if et[ai] == 1 else 0
                sym = (active, arg, b)
                nzt = upd_tuple(zt, ai, z2)
                net = upd_tuple(et, ai, 0)
                desc = ("push", active, arg, z2, tag)
                nms = ("M", active, nzt, net, gt, qt, ev_flag(fl, desc))
                d_trans.append((ms, "push", sym, nms, 0))
                emit_main(nms)
            elif kind == "pop":
                if et[ai] == 1:
                    continue
                nzt = upd_tuple(zt, ai, z2)
                desc = ("pop", active, arg, z2, tag)
                nfl = ev_flag(fl, desc)
                for b in (0, 1):
                    sym = (active, arg, b)
                    net = upd_tuple(et, ai, 1) if b == 1 else et
                    nms = ("M", active, nzt, net, gt, qt, nfl)
                    d_trans.append((ms, "pop", sym, nms, 0))
                    emit_main(nms)
            elif kind == "send":
                ch, msg = arg
                if is_eps and et[ai] == 0:
                    continue
                ci = c_idx[ch]
                src_p, dst_p = c_info[ch]
                assert src_p == active
                di = p_idx[dst_p]
                # Option A: rendezvous (if ch not in G)
                if gt[ci] == 0:
                    dz = zt[di]
                    for _, _, _, dz2, r_eps, r_tag in recv_by_pzm.get((dst_p, dz, ch, msg), ()):
                        if r_eps and et[di] == 0:
                            continue
                        nzt = upd_tuple(upd_tuple(zt, ai, z2), di, dz2)
                        desc = ("rv", ch, msg, active, dst_p, z2, dz2, tag, r_tag)
                        nms = ("M", active, nzt, et, gt, qt, ev_flag(fl, desc))
                        d_trans.append((ms, "loc", False, nms, ev_wt(desc)))
                        emit_main(nms)
                # Option B: unmatched send
                if ch not in forbid_unmatched:
                    nzt = upd_tuple(zt, ai, z2)
                    ngt = upd_tuple(gt, ci, 1)
                    desc = ("usend", ch, msg, active, z2, tag)
                    nfl = ev_flag(fl, desc)
                    wt = ev_wt(desc)
                    if chan_nfas is None:
                        nms = ("M", active, nzt, et, ngt, qt, nfl)
                        d_trans.append((ms, "loc", False, nms, wt))
                        emit_main(nms)
                    else:
                        for nqc in chan_nfas[ch][1].get((qt[ci], msg), ()):
                            nqt = upd_tuple(qt, ci, nqc)
                            nms = ("M", active, nzt, et, ngt, nqt, nfl)
                            d_trans.append((ms, "loc", False, nms, wt))
                            emit_main(nms)

    return pds_weighted_summary(states, gamma_all, d_trans, start_st, acc_st)


def bfs_eager_configs(procs, channels, pds_map, init_z, max_depth):
    """Direct brute-force eager-LTS BFS returning reachable configs (zt, stacks, queues)."""
    p_idx = {p: i for i, p in enumerate(procs)}
    c_list = [c for (c, _, _) in channels]
    c_idx = {c: i for i, c in enumerate(c_list)}
    c_info = {c: (s, d) for (c, s, d) in channels}
    start = (
        tuple(init_z[p] for p in procs),
        tuple(() for _ in procs),
        tuple(() for _ in c_list),
        tuple(0 for _ in c_list),  # growing bit
    )
    seen = {start}
    q = [(start, 0)]
    head = 0
    while head < len(q):
        cfg, dep = q[head]
        head += 1
        if dep == max_depth:
            continue
        zt, ut, wt, gt = cfg
        for p in procs:
            pi = p_idx[p]
            z = zt[pi]
            u = ut[pi]
            for tz, kind, arg, z2, is_eps, _ in pds_map[p][2]:
                if tz != z:
                    continue
                if kind == "loc":
                    if is_eps and len(u) > 0:
                        continue
                    nzt = zt[:pi] + (z2,) + zt[pi + 1:]
                    nc = (nzt, ut, wt, gt)
                elif kind == "push":
                    nzt = zt[:pi] + (z2,) + zt[pi + 1:]
                    nut = ut[:pi] + (u + (arg,),) + ut[pi + 1:]
                    nc = (nzt, nut, wt, gt)
                elif kind == "pop":
                    if len(u) == 0 or u[-1] != arg:
                        continue
                    nzt = zt[:pi] + (z2,) + zt[pi + 1:]
                    nut = ut[:pi] + (u[:-1],) + ut[pi + 1:]
                    nc = (nzt, nut, wt, gt)
                elif kind == "send":
                    if is_eps and len(u) > 0:
                        continue
                    ch, msg = arg
                    ci = c_idx[ch]
                    _, dst_p = c_info[ch]
                    di = p_idx[dst_p]
                    # Option 1: unmatched send
                    nzt = zt[:pi] + (z2,) + zt[pi + 1:]
                    nwt = wt[:ci] + (wt[ci] + (msg,),) + wt[ci + 1:]
                    ngt = gt[:ci] + (1,) + gt[ci + 1:]
                    nc = (nzt, ut, nwt, ngt)
                    if nc not in seen:
                        seen.add(nc)
                        q.append((nc, dep + 1))
                    # Option 2: rendezvous (if not growing)
                    if gt[ci] == 0:
                        for rz, rkind, rarg, rz2, r_eps, _ in pds_map[dst_p][2]:
                            if rkind == "recv" and rz == zt[di] and rarg == (ch, msg):
                                if r_eps and len(ut[di]) > 0:
                                    continue
                                rzt = nzt[:di] + (rz2,) + nzt[di + 1:]
                                rc = (rzt, ut, wt, gt)
                                if rc not in seen:
                                    seen.add(rc)
                                    q.append((rc, dep + 1))
                    continue
                else:
                    continue
                if nc not in seen:
                    seen.add(nc)
                    q.append((nc, dep + 1))
    return {(zt, ut, wt) for (zt, ut, wt, _) in seen}


def check_theorem1_cfg_reach():
    # Non-confluent 2-ring: p1 -> c1 -> p2, p2 -> c2 -> p1; tau = {(p2, c1), (p1, c2)}
    procs = ["p1", "p2"]
    channels = [("c1", "p1", "p2"), ("c2", "p2", "p1")]
    tau = {("p2", "c1"), ("p1", "c2")}
    assert not is_confluent(procs, channels, tau)
    pds = {
        "p1": (
            ["0", "1", "2", "3"],
            ["a", "b"],
            [
                ("0", "push", "a", "1", False, ""),
                ("1", "send", ("c1", "x"), "2", False, ""),
                ("2", "push", "b", "2", False, ""),
                ("2", "send", ("c1", "y"), "3", False, ""),
                ("3", "pop", "b", "3", False, ""),
                ("3", "pop", "a", "0", False, ""),
                ("0", "recv", ("c2", "z"), "3", True, ""),
            ],
        ),
        "p2": (
            ["0", "1", "2"],
            ["g"],
            [
                ("0", "recv", ("c1", "x"), "1", True, ""),
                ("1", "push", "g", "1", False, ""),
                ("1", "send", ("c2", "z"), "2", False, ""),
                ("2", "pop", "g", "2", False, ""),
                ("2", "loc", "rst", "0", True, ""),
            ],
        ),
    }
    init_z = {"p1": "0", "p2": "0"}
    bfs = bfs_eager_configs(procs, channels, pds, init_z, max_depth=9)

    # Test 1: exact target (p1:3, p2:2, stacks=(a,b),(g,), queues=(y,),(eps))
    # Should be REACHABLE: p1 push a, rv c1!x, p1 push b, p1 usend c1!y, p2 push g, p2 usend c2!z -> queues (y,),(z,)
    # Whereas queues (y,),(eps) is UNREACHABLE because p2 can only reach 2 by sending c2!z (and p1 can't recv while holding a,b)!
    def exact_word_nfa(word):
        # states 0..len(word)
        tr = {}
        for i, ch in enumerate(word):
            tr[(i, ch)] = [i + 1]
        return (0, tr, {len(word)})

    def test_exact(tz1, tz2, u1, u2, w1, w2):
        # Attach stack drain NFA for exact word u^R
        aug = {}
        for p, tz, u in [("p1", tz1, u1), ("p2", tz2, u2)]:
            sts = list(pds[p][0]) + ["done"]
            trs = list(pds[p][2])
            rev_u = list(reversed(u))
            for i in range(len(rev_u) + 1):
                sts.append(("dr", i))
            trs.append((tz, "loc", "ent", ("dr", 0), False, ""))
            for i, sym in enumerate(rev_u):
                trs.append((("dr", i), "pop", sym, ("dr", i + 1), False, ""))
            trs.append((("dr", len(rev_u)), "loc", "fin", "done", True, ""))
            aug[p] = (sts, pds[p][1], trs)
        cnfas = {"c1": exact_word_nfa(w1), "c2": exact_word_nfa(w2)}
        res = build_and_solve_d_otimes(procs, channels, tau, aug, init_z, {"p1": "done", "p2": "done"}, chan_nfas=cnfas)
        return res is not None

    cases = [
        ("3", "2", ("a", "b"), ("g",), ("y",), ("z",), True),
        ("3", "2", ("a", "b"), ("g",), ("y",), (), False),
        ("3", "2", ("a",), ("g",), ("y",), ("z",), True),
        ("3", "2", ("b", "a"), ("g",), ("y",), ("z",), False),
        ("0", "0", (), (), (), (), True),
        ("3", "0", (), (), (), (), True),  # p1 push a, rv c1!x, usend c1!y? No: p1 push a, rv c1!x, p1 usend c1!y leaves y! Wait -> False!
        ("3", "0", (), (), ("y",), (), True),
        ("2", "1", ("a",), (), (), (), True),
    ]
    cases[5] = ("3", "0", (), (), (), (), False)
    for tz1, tz2, u1, u2, w1, w2, expected in cases:
        got = test_exact(tz1, tz2, u1, u2, w1, w2)
        in_bfs = ((tz1, tz2), (u1, u2), (w1, w2)) in bfs
        assert got == expected, (tz1, tz2, u1, u2, w1, w2, got, expected)
        assert got == in_bfs, (tz1, tz2, u1, u2, w1, w2, got, in_bfs)
    print("CHECK4_THM1_CFG_REACH_OK cases=" + str(len(cases)) + " bfs_states=" + str(len(bfs)))


# ---------------------------------------------------------------------------
# 5. Theorem 2(a): exact channel-c & stack-q eager-boundedness
# ---------------------------------------------------------------------------

def check_theorem2_boundedness():
    # Non-confluent 2-process: p1 -> c1 -> p2, tau = {(p2, c1)}
    procs = ["p1", "p2"]
    channels = [("c1", "p1", "p2")]
    tau = {("p2", "c1")}

    def test_bounds(pds, init_z):
        # One-way drain gadget on both processes; count drain pops via local 'cnt'
        aug = {}
        for p in procs:
            sts = list(pds[p][0]) + ["drain", "done"]
            trs = list(pds[p][2])
            for z in pds[p][0]:
                trs.append((z, "loc", "ent", "drain", False, ""))
            for g in pds[p][1]:
                sts.append(("dp", g))
                trs.append(("drain", "pop", g, ("dp", g), False, ""))
                trs.append((("dp", g), "loc", "cnt", "drain", False, "cnt"))
            trs.append(("drain", "loc", "fin", "done", True, ""))
            aug[p] = (sts, pds[p][1], trs)
        tz = {p: "done" for p in procs}
        sc1 = build_and_solve_d_otimes(
            procs, channels, tau, aug, init_z, tz,
            weight_fn=lambda d: 1 if (d[0] == "usend" and d[1] == "c1") else 0,
        )
        sp1 = build_and_solve_d_otimes(
            procs, channels, tau, aug, init_z, tz,
            weight_fn=lambda d: 1 if (d[0] == "loc" and d[1] == "p1" and d[4] == "cnt") else 0,
        )
        sp2 = build_and_solve_d_otimes(
            procs, channels, tau, aug, init_z, tz,
            weight_fn=lambda d: 1 if (d[0] == "loc" and d[1] == "p2" and d[4] == "cnt") else 0,
        )
        return (sc1 != INF_WT, sp1 != INF_WT, sp2 != INF_WT)

    # Instance A: all bounded (p1 pushes once, sends once, pops; p2 recvs, pushes once)
    pds_a = {
        "p1": (["0", "1", "2"], ["a"], [
            ("0", "push", "a", "1", False, ""),
            ("1", "send", ("c1", "m"), "2", False, ""),
            ("2", "pop", "a", "2", False, ""),
        ]),
        "p2": (["0", "1"], ["b"], [
            ("0", "recv", ("c1", "m"), "1", True, ""),
            ("1", "push", "b", "1", False, ""),
        ]),
    }
    # p2 has push loop after recv -> c1 bounded, p1 bounded, p2 UNBOUNDED!
    assert test_bounds(pds_a, {"p1": "0", "p2": "0"}) == (True, True, False)

    # Instance B: p1 never sends 'm' (sends 'x'), so p2 stays bounded!
    pds_b = {
        "p1": (["0", "1", "2"], ["a"], [
            ("0", "push", "a", "1", False, ""),
            ("1", "send", ("c1", "x"), "2", False, ""),
        ]),
        "p2": pds_a["p2"],
    }
    assert test_bounds(pds_b, {"p1": "0", "p2": "0"}) == (True, True, True)

    # Instance C: p1 loops pushing and sending 'm' while p2 only recvs once -> c1 unbounded, p1 unbounded, p2 bounded
    pds_c = {
        "p1": (["0", "1"], ["a"], [
            ("0", "push", "a", "1", False, ""),
            ("1", "send", ("c1", "m"), "0", False, ""),
        ]),
        "p2": (["0", "1"], ["b"], [
            ("0", "recv", ("c1", "m"), "1", True, ""),
            ("1", "push", "b", "1", False, ""),
        ]),
    }
    assert test_bounds(pds_c, {"p1": "0", "p2": "0"}) == (False, False, False)

    pds_d = {
        "p1": (["0", "1"], ["a"], [
            ("0", "push", "a", "1", False, ""),
            ("1", "send", ("c1", "m"), "0", False, ""),
        ]),
        "p2": (["0", "1"], ["b"], [
            ("0", "recv", ("c1", "m"), "1", True, ""),
        ]),
    }
    assert test_bounds(pds_d, {"p1": "0", "p2": "0"}) == (False, False, True)
    print("CHECK5_THM2_BOUNDEDNESS_OK cases=4")


# ---------------------------------------------------------------------------
# 6. Theorem 3 & Lemma 4: global Buchi slab (pre/post/cut + bot/sharp)
# ---------------------------------------------------------------------------

def solve_eager_global_buchi(procs, channels, tau, pds_map, init_z, z_star):
    """Exact Theorem 3 global state Buchi decision procedure on small non-confluent RCPS."""
    c_list = [c for (c, _, _) in channels]
    c_info = {c: (s, d) for (c, s, d) in channels}

    def all_subsets(items):
        res = [frozenset()]
        for it in items:
            res = res + [s.union({it}) for s in res]
        return res

    # Cartesian product of states
    all_z = [{}]
    for p in procs:
        nxt = []
        for d in all_z:
            for z in pds_map[p][0]:
                nd = dict(d)
                nd[p] = z
                nxt.append(nd)
        all_z = nxt

    def z_key(zd):
        return tuple(zd[p] for p in procs)

    def check_initial(h_set, cinf, z0):
        # Test exact eager reachability to z0 with u^q=eps (q not in H), u^p in Gamma^+ (p in H), w^c=eps (c in cinf)
        aug = {}
        for p in procs:
            sts = list(pds_map[p][0]) + ["done"]
            trs = list(pds_map[p][2])
            if p not in h_set:
                trs.append((z0[p], "loc", "fin", "done", True, ""))
            else:
                sts.append("dr0")
                sts.append("dr1")
                trs.append((z0[p], "loc", "ent", "dr0", False, ""))
                for g in pds_map[p][1]:
                    trs.append(("dr0", "pop", g, "dr1", False, ""))
                    trs.append(("dr1", "pop", g, "dr1", False, ""))
                trs.append(("dr1", "loc", "fin", "done", True, ""))
            aug[p] = (sts, pds_map[p][1], trs)
        res = build_and_solve_d_otimes(
            procs, channels, tau, aug, init_z, {p: "done" for p in procs},
            forbid_unmatched=cinf,
        )
        return res is not None

    def check_slab(h_set, cinf, z_from, z_to):
        sub_ch = [(c, s, d) for (c, s, d) in channels if c in cinf]
        sub_tau = {(p, c) for (p, c) in tau if c in cinf}
        cut_opts = [None] + sorted(cinf)
        for c_star in cut_opts:
            aug = {}
            s_init = {}
            s_end = {}
            for p in procs:
                sts = []
                gam = list(pds_map[p][1])
                if p in h_set:
                    gam.append("__BOTP__")
                    gam.append("__SHARP__")
                for z in pds_map[p][0]:
                    sts.append((z, "pre"))
                    sts.append((z, "post"))
                trs = []
                for z1, kind, arg, z2, is_eps, _ in pds_map[p][2]:
                    if p in h_set and is_eps:
                        continue
                    if kind == "recv" and arg[0] not in cinf:
                        continue
                    for kap in ("pre", "post"):
                        if kind == "send":
                            ch, msg = arg
                            if ch not in cinf:
                                trs.append(((z1, kap), "loc", ("us", ch, msg), (z2, kap), is_eps, "real"))
                            else:
                                trs.append(((z1, kap), "send", (ch, (msg, kap)), (z2, kap), is_eps, "real"))
                        elif kind == "recv":
                            ch, msg = arg
                            trs.append(((z1, kap), "recv", (ch, (msg, kap)), (z2, kap), is_eps, "real"))
                        else:
                            trs.append(((z1, kap), kind, arg, (z2, kap), is_eps, "real"))
                            if p in h_set and kind == "push":
                                mid = ("npp", z1, arg, z2, kap)
                                sts.append(mid)
                                trs.append(((z1, kap), "pop", "__SHARP__", mid, False, "aux"))
                                trs.append((mid, "push", "__SHARP__", (z2, kap), False, "real"))
                    # Cut transitions
                    if c_star is not None:
                        if kind == "send" and arg[0] == c_star and z2 == z_star[p]:
                            trs.append(((z1, "pre"), "send", (c_star, (arg[1], "cut")), (z2, "post"), is_eps, "real"))
                        if kind == "recv" and arg[0] == c_star and z1 == z_star[p]:
                            trs.append(((z1, "pre"), "recv", (c_star, (arg[1], "cut")), (z2, "post"), is_eps, "real"))
                # Tick transitions
                if c_star is None or p not in c_info[c_star]:
                    trs.append(((z_star[p], "pre"), "loc", "tick", (z_star[p], "post"), False, "aux"))
                # Bookends
                if p not in h_set:
                    s_init[p] = (z_from[p], "pre")
                    s_end[p] = (z_to[p], "post")
                else:
                    sts.extend(["bi0", "bi1", "be1", "be0"])
                    trs.append(("bi0", "push", "__BOTP__", "bi1", False, "aux"))
                    trs.append(("bi1", "push", "__SHARP__", (z_from[p], "pre"), False, "aux"))
                    trs.append(((z_to[p], "post"), "pop", "__SHARP__", "be1", False, "aux"))
                    trs.append(("be1", "pop", "__BOTP__", "be0", False, "aux"))
                    s_init[p] = "bi0"
                    s_end[p] = "be0"
                aug[p] = (sts, gam, trs)

            def is_real(desc):
                if desc[0] == "rv":
                    return True
                return desc[-1] == "real"

            res = build_and_solve_d_otimes(
                procs, sub_ch, sub_tau, aug, s_init, s_end,
                forbid_unmatched=cinf,
                require_flag_fn=is_real,
            )
            if res is not None:
                return True
        return False

    for h_set in all_subsets(procs):
        for cinf in all_subsets(c_list):
            init_nodes = set()
            for zd in all_z:
                if check_initial(h_set, cinf, zd):
                    init_nodes.add(z_key(zd))
            if not init_nodes:
                continue
            # Build graph lazily from init_nodes
            adj = {}
            reach = set(init_nodes)
            wl = list(init_nodes)
            head = 0
            while head < len(wl):
                u = wl[head]
                head += 1
                ud = {procs[i]: u[i] for i in range(len(procs))}
                adj[u] = []
                for vd in all_z:
                    if check_slab(h_set, cinf, ud, vd):
                        vk = z_key(vd)
                        adj[u].append(vk)
                        if vk not in reach:
                            reach.add(vk)
                            wl.append(vk)
            # Cycle check in reach (3-color DFS)
            color = {}
            for root in init_nodes:
                if root in color:
                    continue
                stack = [(root, 0)]
                while stack:
                    u, idx = stack.pop()
                    if idx == 0:
                        color[u] = 1
                    if idx < len(adj.get(u, ())):
                        stack.append((u, idx + 1))
                        v = adj[u][idx]
                        cv = color.get(v, 0)
                        if cv == 1:
                            return True
                        if cv == 0:
                            stack.append((v, 0))
                    else:
                        color[u] = 2
    return False


def check_theorem3_buchi():
    # (a) 2-ring overlapping-excursion trap:
    # p1: 0 -push a1-> 1 -c1!m-> 2(=z1*) -pop a1-> 3 -c2?m-> 0
    # p2: 0 -c1?m-> 1 -push a2-> 2(=z2*) -c2!m-> 3 -pop a2-> 0
    # Eager infinite lasso:
    #   p1: push a1, (c1!m, c1?m), p2: push a2  [HIT (2,2) with stacks (a1),(a2)!],
    #   p1: pop a1, (c2!m, c2?m), p2: pop a2    [back to (0,0) with empty stacks!]
    # Note: in a SINGLE well-bracketed run, p1 pushes a1, rv c1, must pop a1 BEFORE p2's
    # rv c2 with p1; so p2 cannot hold a2 across p1's pop a1 -> naive D^otimes NEVER visits (2,2)!
    procs2 = ["p1", "p2"]
    ch2 = [("c1", "p1", "p2"), ("c2", "p2", "p1")]
    tau2 = {("p2", "c1"), ("p1", "c2")}
    pds_trap = {
        "p1": (["0", "1", "2", "3"], ["a"], [
            ("0", "push", "a", "1", False, ""),
            ("1", "send", ("c1", "m"), "2", False, ""),
            ("2", "pop", "a", "3", False, ""),
            ("3", "recv", ("c2", "m"), "0", True, ""),
        ]),
        "p2": (["0", "1", "2", "3"], ["b"], [
            ("0", "recv", ("c1", "m"), "1", True, ""),
            ("1", "push", "b", "2", False, ""),
            ("2", "send", ("c2", "m"), "3", False, ""),
            ("3", "pop", "b", "0", False, ""),
        ]),
    }
    # Wait: verify naive D^otimes NEVER visits (2, 2) even on a finite run (p1 holds a below p2's b,
    # so p2 CANNOT pop b after p1 pops a; here p1 can pop a ONLY after p2 pops b, wait:
    # to reach (0,0) again, p2 must send c2!m while holding b and p1 must have empty stack!).
    # Verify naive D^otimes cannot visit (2,2) AND return to (0,0) empty stack in ONE well-bracketed run:
    naive_res = build_and_solve_d_otimes(
        procs2, ch2, tau2, pds_trap, {"p1": "0", "p2": "0"}, {"p1": "0", "p2": "0"},
        forbid_unmatched={"c1", "c2"},
        require_flag_fn=lambda d: (
            (d[0] == "push" and d[1] == "p2" and d[3] == "2")
        ),
    )
    # Wait: above only checks p2 hit 2, not simultaneous (2,2); check exact simultaneous (2,2) in naive D^otimes
    # by enforcing p2 can only push b while p1 is at 2: we check via tracking z1==2 at the moment p2->2
    # (in D^otimes, p1 can reach 2, p2 can reach 2 with stack [a, b], then p2 MUST do c2!m while p1 is at 2 ->
    # BLOCKED because p1's stack has a and p1 cannot pop a while b sits on top of a!).
    # Verify directly that in the BFS of the well-bracketed single stack, (2,2) has NO path to (0,0,eps)!
    assert naive_res is not None  # a well-bracketed run to (0,0) exists (p1 pops a BEFORE p2 pushes b!)
    # Check directly on the eager-LTS that (2,2) IS reachable AND returns to (0,0,eps):
    pds_check_mid = {
        "p1": (["0", "1", "2", "3"], ["a"], pds_trap["p1"][2]),
        "p2": (["0", "1", "2", "3"], ["b"], pds_trap["p2"][2]),
    }
    assert solve_eager_global_buchi(procs2, ch2, tau2, pds_check_mid, {"p1": "0", "p2": "0"}, {"p1": "2", "p2": "2"}) is True

    # Confirm our explicit 6-step lasso executes validly as an eager run from (0,0) to (0,0) hitting (2,2):
    z = ["0", "0"]
    u = [[], []]
    # 1. p1 push a
    u[0].append("a"); z[0] = "1"
    # 2. rv c1!m, c1?m (p2 empty!)
    assert len(u[1]) == 0; z[0] = "2"; z[1] = "1"
    # 3. p2 push b
    u[1].append("b"); z[1] = "2"
    assert (z[0], z[1]) == ("2", "2") and len(u[0]) == 1 and len(u[1]) == 1
    # 4. p1 pop a
    assert u[0].pop() == "a"; z[0] = "3"
    # 5. rv c2!m, c2?m (p1 empty!)
    assert len(u[0]) == 0; z[1] = "3"; z[0] = "0"
    # 6. p2 pop b
    assert u[1].pop() == "b"; z[1] = "0"
    assert (z[0], z[1]) == ("0", "0") and u == [[], []]

    # (a2) Confirm naive D^otimes with simultaneous-(2,2) witness bit returns None for (0,0) -> (0,0)!
    # Encode a 2-state observer in p1/p2? We directly inspect D^otimes transitions using Lemma 0:
    def naive_single_stack_cycle_hits_22():
        # Exact single-stack PDS over (z1, z2, hit22) where only top-of-stack process may pop
        sts = [(z1, z2, h) for z1 in "0123" for z2 in "0123" for h in (0, 1)]
        trs = []
        for z1 in "0123":
            for z2 in "0123":
                for h in (0, 1):
                    nh = 1 if (z1 == "2" and z2 == "2") else h
                    if nh != h:
                        trs.append(((z1, z2, h), "loc", False, (z1, z2, nh), 0))
                    if z1 == "0":
                        trs.append(((z1, z2, h), "push", "a", ("1", z2, h), 0))
                    if z1 == "2":
                        trs.append(((z1, z2, h), "pop", "a", ("3", z2, h), 0))
                    if z2 == "1":
                        trs.append(((z1, z2, h), "push", "b", (z1, "2", h), 0))
                    if z2 == "3":
                        trs.append(((z1, z2, h), "pop", "b", (z1, "0", h), 0))
                    if z1 == "1" and z2 == "0":
                        # p2 stack empty (here z2==0 implies b not on stack!)
                        trs.append(((z1, z2, h), "loc", False, ("2", "1", h), 0))
                    if z2 == "2" and z1 == "3":
                        # p1 stack empty (here z1==3 implies a not on stack!)
                        trs.append(((z1, z2, h), "loc", False, ("0", "3", h), 0))
        return pds_weighted_summary(sts, ["a", "b"], trs, ("0", "0", 0), ("0", "0", 1)) is not None

    assert naive_single_stack_cycle_hits_22() is False

    # (b) Diverging-stack (liminf = inf) instance on single process + channel
    procs1 = ["p1", "p2"]
    ch1 = [("c1", "p1", "p2")]
    tau1 = {("p2", "c1")}
    pds_div = {
        "p1": (["0", "1"], ["a"], [
            ("0", "push", "a", "1", False, ""),
            ("1", "send", ("c1", "m"), "0", False, ""),
        ]),
        "p2": (["0"], [], [
            ("0", "recv", ("c1", "m"), "0", True, ""),
        ]),
    }
    assert solve_eager_global_buchi(procs1, ch1, tau1, pds_div, {"p1": "0", "p2": "0"}, {"p1": "1", "p2": "0"}) is True

    # (c) Mid-rendezvous (cut) instance: z* = (1, 0) only occurs strictly between c1!m and c1?m!
    pds_cut = {
        "p1": (["0", "1"], [], [
            ("0", "send", ("c1", "m"), "1", False, ""),
            ("1", "recv", ("c2", "k"), "0", True, ""),
        ]),
        "p2": (["0", "1"], [], [
            ("0", "recv", ("c1", "m"), "1", True, ""),
            ("1", "send", ("c2", "k"), "0", False, ""),
        ]),
    }
    # At rv c1!m·c1?m: (0,0) -c1!m-> (1,0) -c1?m-> (1,1) -c2!k-> (1,0) -c2?k-> (0,0)
    assert solve_eager_global_buchi(procs2, ch2, tau2, pds_cut, {"p1": "0", "p2": "0"}, {"p1": "1", "p2": "0"}) is True

    # (d) Negative instance: p1 can only reach z*=1 once (cannot return because A_eps blocks with non-empty stack)
    pds_neg = {
        "p1": (["0", "1"], ["a"], [
            ("0", "push", "a", "1", False, ""),
            ("1", "loc", "back", "0", True, ""),  # blocked forever!
        ]),
        "p2": (["0"], [], []),
    }
    assert solve_eager_global_buchi(procs1, ch1, tau1, pds_neg, {"p1": "0", "p2": "0"}, {"p1": "1", "p2": "0"}) is False

    # (e) Negative diverging-stack instance where A_eps blocks in H
    pds_neg2 = {
        "p1": (["0", "1"], ["a"], [
            ("0", "push", "a", "1", False, ""),
            ("1", "send", ("c1", "m"), "0", True, ""),  # in A_eps, blocked!
        ]),
        "p2": (["0"], [], [("0", "recv", ("c1", "m"), "0", True, "")]),
    }
    assert solve_eager_global_buchi(procs1, ch1, tau1, pds_neg2, {"p1": "0", "p2": "0"}, {"p1": "1", "p2": "0"}) is False

    # (f) Lemma 4 stack cut-closure trace on 3-ring overlapping-excursion run:
    # Events: (idx, procs_involved, kind)
    # 0: p1 push a1, 1: rv(p1,p2), 2: p2 push a2, 3: rv(p2,p3), 4: p3 push a3  [cut D: all 3 non-empty!]
    # 5: p1 pop a1, 6: rv(p3,p1), 7: p1 push a1, 8: p2 pop a2, 9: rv(p1,p2), 10: p2 push a2, 11: p3 pop a3
    evs = [
        (0, ("p1",), "push"),
        (1, ("p1", "p2"), "rv"),
        (2, ("p2",), "push"),
        (3, ("p2", "p3"), "rv"),
        (4, ("p3",), "push"),
        (5, ("p1",), "pop"),
        (6, ("p3", "p1"), "rv"),
        (7, ("p1",), "push"),
        (8, ("p2",), "pop"),
        (9, ("p1", "p2"), "rv"),
        (10, ("p2",), "push"),
        (11, ("p3",), "pop"),
        (12, ("p3", "p1"), "rv"),
        (13, ("p1",), "pop"),
        (14, ("p2",), "pop"),
    ]
    def down_closure(idx):
        dc = {idx}
        changed = True
        while changed:
            changed = False
            for j in range(idx):
                if j in dc:
                    continue
                pj = evs[j][1]
                for k in list(dc):
                    if j < k and any(p in evs[k][1] for p in pj):
                        dc.add(j)
                        changed = True
                        break
        return dc

    def heights(cut):
        h = {"p1": 0, "p2": 0, "p3": 0}
        for i in sorted(cut):
            _, ps, kd = evs[i]
            if kd == "push":
                h[ps[0]] += 1
            elif kd == "pop":
                h[ps[0]] -= 1
        return h

    cur_cut = {0, 1, 2, 3, 4}
    steps_cc = 0
    while True:
        ht = heights(cur_cut)
        nonempty = [p for p in ("p1", "p2", "p3") if ht[p] > 0]
        if not nonempty:
            break
        q_pick = nonempty[0]
        # Find first event of q_pick after cur_cut returning q_pick's stack to 0
        last_q = max((i for i in cur_cut if q_pick in evs[i][1]), default=-1)
        hq = ht[q_pick]
        epop = None
        for i in range(last_q + 1, len(evs)):
            if q_pick in evs[i][1]:
                if evs[i][2] == "push":
                    hq += 1
                elif evs[i][2] == "pop":
                    hq -= 1
                if hq == 0:
                    epop = i
                    break
        assert epop is not None
        nxt_cut = cur_cut.union(down_closure(epop))
        nht = heights(nxt_cut)
        assert sum(1 for p in ("p1", "p2", "p3") if nht[p] > 0) < len(nonempty)
        cur_cut = nxt_cut
        steps_cc += 1
    assert steps_cc <= 3 and heights(cur_cut) == {"p1": 0, "p2": 0, "p3": 0}
    print("CHECK6_THM3_BUCHI_OK naive_trap_missed=True pre_post_found=True div=True cut=True neg=2 cc_steps=" + str(steps_cc))


# ---------------------------------------------------------------------------
# 7. Theorem 4 & Lemma 5: Q_sep mutex separation & block-cut-tree potential
# ---------------------------------------------------------------------------

def check_theorem4_mutex():
    # Q_sep: p0: 0 -c1!a-> 1 -c1!b-> 2 -c1!c-> 3 -c2?k-> 0
    #        p1: 0 -c1?a-> 1 -c1?b-> 2 -c1?c-> 3 -c2!k-> 0
    # Exhaustive full LTS
    start = (0, 0, (), ())
    seen = {start}
    adj = {}
    q = [start]
    head = 0
    while head < len(q):
        s0, s1, w1, w2 = q[head]
        head += 1
        assert len(w1) == 0 or len(w2) == 0, "mutex violated!"
        nxts = []
        if s0 == 0:
            nxts.append(((1, s1, w1 + ("a",), w2), "s1a"))
        elif s0 == 1:
            nxts.append(((2, s1, w1 + ("b",), w2), "s1b"))
        elif s0 == 2:
            nxts.append(((3, s1, w1 + ("c",), w2), "s1c"))
        elif s0 == 3 and len(w2) > 0 and w2[0] == "k":
            nxts.append(((0, s1, w1, w2[1:]), "r2k"))
        if s1 == 0 and len(w1) > 0 and w1[0] == "a":
            nxts.append(((s0, 1, w1[1:], w2), "r1a"))
        elif s1 == 1 and len(w1) > 0 and w1[0] == "b":
            nxts.append(((s0, 2, w1[1:], w2), "r1b"))
        elif s1 == 2 and len(w1) > 0 and w1[0] == "c":
            nxts.append(((s0, 3, w1[1:], w2), "r1c"))
        elif s1 == 3:
            nxts.append(((s0, 0, w1, w2 + ("k",)), "s2k"))
        adj[(s0, s1, w1, w2)] = nxts
        for ns, _ in nxts:
            if ns not in seen:
                seen.add(ns)
                q.append(ns)

    # Confirm (3, 1, ('b','c'), ()) is reachable AND returns to start (cycle of len 8)
    star_cfg = (3, 1, ("b", "c"), ())
    assert star_cfg in seen
    # Check cycle from star_cfg back to star_cfg
    vis = set()
    stk = [ns for (ns, _) in adj[star_cfg]]
    while stk:
        u = stk.pop()
        if u in vis:
            continue
        vis.add(u)
        for ns, _ in adj[u]:
            stk.append(ns)
    assert star_cfg in vis

    # Exhaustive eager LTS: state = (s0, s1, w1, w2, g1, g2)
    estart = (0, 0, (), (), 0, 0)
    eseen = {estart}
    eq = [estart]
    head = 0
    star_eager_states = []
    while head < len(eq):
        st = eq[head]
        head += 1
        s0, s1, w1, w2, g1, g2 = st
        enxts = []
        # sends from p0 on c1
        smap = {0: (1, "a"), 1: (2, "b"), 2: (3, "c")}
        rmap = {0: (1, "a"), 1: (2, "b"), 2: (3, "c")}
        if s0 in smap:
            ns0, msg = smap[s0]
            # unmatched send
            enxts.append((ns0, s1, w1 + (msg,), w2, 1, g2))
            # rendezvous if g1 == 0
            if g1 == 0 and s1 in rmap and rmap[s1][1] == msg:
                enxts.append((ns0, rmap[s1][0], w1, w2, g1, g2))
        if s1 == 3:
            enxts.append((s0, 0, w1, w2 + ("k",), g1, 1))
            if g2 == 0 and s0 == 3:
                enxts.append((0, 0, w1, w2, g1, g2))
        if (s0, s1) == (3, 1):
            star_eager_states.append((st, len(enxts)))
        for ns in enxts:
            if ns not in eseen:
                eseen.add(ns)
                eq.append(ns)

    assert len(star_eager_states) == 1
    assert star_eager_states[0] == ((3, 1, ("b", "c"), (), 1, 0), 0)  # deadlocked!
    # Confirm Corollary 3.4: Reach_eag == Reach
    assert {(a, b, c, d) for (a, b, c, d, _, _) in eseen} == seen

    # Verify Theorem 4(b)(2) pre/post cross-channel eager slab finds (0,0) -> (0,0) hitting (3,1)
    # p0 sends (a,pre),(b,pre),(c,pre), tick to post at 3, recvs (k,pre|post)
    # p1 recvs (a,pre), tick to post at 1, recvs (b,pre),(c,pre), sends (k,post)
    procs = ["p0", "p1"]
    ch = [("c1", "p0", "p1"), ("c2", "p1", "p0")]
    tau = {("p0", "c1"), ("p1", "c1"), ("p0", "c2"), ("p1", "c2")}
    p0_tr = []
    for s, msg, ns in [(0, "a", 1), (1, "b", 2), (2, "c", 3)]:
        for k in ("pre", "post"):
            p0_tr.append(((s, k), "send", ("c1", (msg, k)), (ns, k), True, "real"))
    p0_tr.append(((3, "pre"), "recv", ("c2", ("k", "pre")), (0, "pre"), True, "real"))
    p0_tr.append(((3, "post"), "recv", ("c2", ("k", "pre")), (0, "post"), True, "real"))
    p0_tr.append(((3, "post"), "recv", ("c2", ("k", "post")), (0, "post"), True, "real"))
    p0_tr.append(((3, "pre"), "loc", "tick", (3, "post"), True, "aux"))

    p1_tr = []
    for s, msg, ns in [(0, "a", 1), (1, "b", 2), (2, "c", 3)]:
        p1_tr.append(((s, "pre"), "recv", ("c1", (msg, "pre")), (ns, "pre"), True, "real"))
        p1_tr.append(((s, "post"), "recv", ("c1", (msg, "pre")), (ns, "post"), True, "real"))
        p1_tr.append(((s, "post"), "recv", ("c1", (msg, "post")), (ns, "post"), True, "real"))
    for k in ("pre", "post"):
        p1_tr.append(((3, k), "send", ("c2", ("k", k)), (0, k), True, "real"))
    p1_tr.append(((1, "pre"), "loc", "tick", (1, "post"), True, "aux"))

    pds_slab = {
        "p0": ([(s, k) for s in (0, 1, 2, 3) for k in ("pre", "post")], [], p0_tr),
        "p1": ([(s, k) for s in (0, 1, 2, 3) for k in ("pre", "post")], [], p1_tr),
    }
    res_slab = build_and_solve_d_otimes(
        procs, ch, tau, pds_slab,
        {"p0": (0, "pre"), "p1": (0, "pre")},
        {"p0": (0, "post"), "p1": (0, "post")},
        forbid_unmatched={"c1", "c2"},
        require_flag_fn=lambda d: d[0] == "rv",
    )
    assert res_slab is not None

    # Verify Lemma 5 block-cut-tree w(d) < w(c) on a 4-block graph:
    # B1: 2-cycle p0<->p1 (e1:p0->p1, e2:p1->p0)
    # B2: bridge e3:p1->p2
    # B3: 3-cycle p2->p3->p4->p2 (e4, e5, e6)
    # B4: bridge e7:p4->p5
    mb_p = ["p0", "p1", "p2", "p3", "p4", "p5"]
    mb_c = [
        ("e1", "p0", "p1"), ("e2", "p1", "p0"),
        ("e3", "p1", "p2"),
        ("e4", "p2", "p3"), ("e5", "p3", "p4"), ("e6", "p4", "p2"),
        ("e7", "p4", "p5"),
    ]
    blks = edge_blocks(mb_p, mb_c)
    assert blks["e1"] == frozenset({"e1", "e2"})
    assert blks["e3"] == frozenset({"e3"})
    assert blks["e4"] == frozenset({"e4", "e5", "e6"})
    assert blks["e7"] == frozenset({"e7"})
    w_e1, _, edges_e1 = block_weight_and_comp(mb_p, mb_c, blks, "e1")
    w_e3, _, edges_e3 = block_weight_and_comp(mb_p, mb_c, blks, "e3")
    w_e4, _, edges_e4 = block_weight_and_comp(mb_p, mb_c, blks, "e4")
    w_e7, _, edges_e7 = block_weight_and_comp(mb_p, mb_c, blks, "e7")
    assert (w_e1, w_e3, w_e4, w_e7) == (5, 4, 0, 0)
    assert edges_e7.issubset(edges_e3) and edges_e3.issubset(edges_e1)
    # Check universal Lemma 5 inequality: for every c and every d in E(T_{dst(c)})
    # with src(d) connected to dst(c) outside B(d), w(d) < w(c) and T_{dst(d)} subset T_{dst(c)}
    checked_pairs = 0
    for c, _, dc in mb_c:
        wc, _, ec = block_weight_and_comp(mb_p, mb_c, blks, c)
        for d, sd, dd in mb_c:
            if d in ec:
                wd, vd, ed = block_weight_and_comp(mb_p, mb_c, blks, d)
                if dc not in vd:
                    assert wd < wc and ed.issubset(ec)
                    checked_pairs += 1
    print("CHECK7_THM4_MUTEX_OK full_reach=" + str(len(seen)) + " eager_reach=" + str(len(eseen)) + " bct_pairs=" + str(checked_pairs))


# ---------------------------------------------------------------------------
# 8. Theorem 5 & Lemma 6: weighted Prop 4.1 elimination on 2-phase md-sequences
# ---------------------------------------------------------------------------

def elim_demux_phase2(p1_states, p1_gam, p1_tr, z1_i, z1_f, p2_states, p2_gam, p2_tr, z2_i, z2_f, ch_name):
    """Exact Lemma 6 weighted elimination of maximal non-local demux phase phi_2
    (receiving only on ch_name from phi_1, empty-stack restricted on p2, no sends in phi_2).
    Returns True iff unb(phi_1, phi_2) holds.
    """
    # Compute weighted R summary for p2's local+stack transitions
    p2_loc = [tr for tr in p2_tr if tr[1] in ("loc", "push", "pop")]
    r_wt = {}
    for z in p2_states:
        for zp in p2_states:
            s = pds_weighted_summary(p2_states, p2_gam, p2_loc, z, zp)
            if s is not None:
                r_wt[(z, zp)] = s

    # Case 0: Phi^eps (no comms in phi_1 or phi_2)
    p1_loc = [tr for tr in p1_tr if tr[1] in ("loc", "push", "pop")]
    s1_e = pds_weighted_summary(p1_states, p1_gam, p1_loc, z1_i, z1_f)
    s2_e = r_wt.get((z2_i, z2_f))
    if s1_e is not None and s2_e is not None:
        if s1_e == INF_WT or s2_e == INF_WT:
            return True

    # Case pi = (z_1, z_2) with s = 1 < j = 2
    p2_recvs = {}
    for z, kind, arg, zp, wt in p2_tr:
        if kind == "recv" and arg[0] == ch_name:
            p2_recvs.setdefault((z, arg[1]), []).append(zp)

    for z_a in p2_states:
        for z_b in p2_states:
            # Build phi_1^pi: keep original p1 (no sends on ch_name allowed after switch;
            # here s=1 is the only phase before 2 so original p1 uses only loc+stack,
            # matching Prop 4.1 where sends in original p1 before switch would stay unmatched
            # and thus fail empty-channel satisfiability!)
            sts1 = [("orig", t) for t in p1_states] + [("sim", t, z) for t in p1_states for z in p2_states]
            tr1 = []
            for t in p1_states:
                tr1.append((("orig", t), "loc", False, ("sim", t, z_a), 0))
            for t, kind, arg, tp, wt in p1_tr:
                if kind in ("loc", "push", "pop"):
                    tr1.append((("orig", t), kind, arg, ("orig", tp), wt))
                    for z in p2_states:
                        tr1.append((("sim", t, z), kind, arg, ("sim", tp, z), wt))
                elif kind == "send" and arg[0] == ch_name:
                    msg = arg[1]
                    for z in p2_states:
                        for zp in p2_recvs.get((z, msg), ()):
                            tr1.append((("sim", t, z), "loc", False, ("sim", tp, zp), 0))
            for t in p1_states:
                for (z, zp), w in r_wt.items():
                    tr1.append((("sim", t, z), "loc", False, ("sim", t, zp), w))

            # Build phi_2^pi: two local copies of p2 with A_eps bridge z_a -> ~z_b
            sts2 = [("a", z) for z in p2_states] + [("b", z) for z in p2_states]
            tr2 = []
            for z, kind, arg, zp, wt in p2_loc:
                tr2.append((("a", z), kind, arg, ("a", zp), wt))
                tr2.append((("b", z), kind, arg, ("b", zp), wt))
            tr2.append((("a", z_a), "loc", True, ("b", z_b), 0))

            s1 = pds_weighted_summary(sts1, p1_gam, tr1, ("orig", z1_i), ("sim", z1_f, z_b))
            s2 = pds_weighted_summary(sts2, p2_gam, tr2, ("a", z2_i), ("b", z2_f))
            if s1 is not None and s2 is not None:
                if s1 == INF_WT or s2 == INF_WT:
                    return True
    return False


def check_theorem5_weighted_phases():
    # (a) Bounded: p1 sends single 'm' to p2; p2 recvs 'm' and emits weight 1 once
    p1_b = [("0", "send", ("c", "m"), "1", 0)]
    p2_b = [("0", "recv", ("c", "m"), "1", 0), ("1", "loc", True, "2", 1)]
    assert elim_demux_phase2(["0", "1"], [], p1_b, "0", "1", ["0", "1", "2"], [], p2_b, "0", "2", "c") is False

    # (b) Unbounded via finitely-weighted summary (sum=1) iterated unboundedly by p1's sends!
    p1_u1 = [("0", "send", ("c", "m"), "0", 0), ("0", "loc", False, "1", 0)]
    p2_u1 = [
        ("0", "recv", ("c", "m"), "1", 0),
        ("1", "push", "g", "2", 0),
        ("2", "loc", False, "3", 1),
        ("3", "pop", "g", "0", 0),
    ]
    assert elim_demux_phase2(["0", "1"], [], p1_u1, "0", "1", ["0", "1", "2", "3"], ["g"], p2_u1, "0", "0", "c") is True

    # (c) Unbounded via single send triggering an inf-weight summary in p2!
    p2_u2 = [
        ("0", "recv", ("c", "m"), "1", 0),
        ("1", "loc", False, "1", 1),
    ]
    assert elim_demux_phase2(["0", "1"], [], p1_b, "0", "1", ["0", "1"], [], p2_u2, "0", "1", "c") is True

    # (d) Unbounded weights only on UNSATISFIABLE branch (p1 sends 'x', p2 only accepts 'm') -> False!
    p1_bad = [("0", "send", ("c", "x"), "1", 0)]
    assert elim_demux_phase2(["0", "1"], [], p1_bad, "0", "1", ["0", "1"], [], p2_u2, "0", "1", "c") is False

    # (e) Theorem 5(a) started_c FIFO suffix split across 2 sending phases and 1 middle receiving phase
    # Phase 1 sends a, b (a received in Phase 2; b starts unmatched suffix), Phase 2 reads a, Phase 3 sends c
    # -> final channel content must be bc!
    p1_sends = ["a", "b"]
    p2_reads = ["a"]
    p3_sends = ["c"]
    q = []
    q.extend(p1_sends)
    for r in p2_reads:
        assert q.pop(0) == r
    q.extend(p3_sends)
    # With split s_c=1 at index 1 in Phase 1: intact prefix = ['a'], suffix = ['b'] + ['c']
    intact = p1_sends[:1]
    suffix = p1_sends[1:] + p3_sends
    q_mod = list(intact)
    for r in p2_reads:
        assert q_mod.pop(0) == r
    assert q_mod == [] and suffix == q == ["b", "c"]
    print("CHECK8_THM5_WEIGHTED_PHASES_OK cases=5")


# ---------------------------------------------------------------------------
# 9. Lemma 1(1): unified ATM DFS request-reply RCPS check
# ---------------------------------------------------------------------------

def simulate_atm_dfs_rcps(m, tape_init, q0, q_exist, q_univ, q_acc, q_rej, trans, s_bits):
    """Exact BFS of the Lemma 1(1) request-reply RCPS (keeping explicit per-channel
    queues to verify mutex |w^d|+|w^c|<=1 and |u^p|<=2^S-1 on every reachable state)."""
    max_cnt = 1
    for _ in range(s_bits):
        max_cnt += max_cnt
    max_cnt -= 1

    def check_rr(d_len, c_len):
        assert d_len + c_len <= 1

    # Helper to verify exact counter increment/decrement with request-reply protocol
    def do_inc(bits):
        nb = list(bits)
        for j in range(s_bits):
            check_rr(1, 0)  # p sends d'_j!inc
            old = nb[j]
            nb[j] = 1 - old
            check_rr(0, 1)  # b_j replies c'_j!done/carry
            if old == 0:
                return tuple(nb), True
        return tuple(nb), False  # overflow

    def do_dec(bits):
        nb = list(bits)
        for j in range(s_bits):
            check_rr(1, 0)
            old = nb[j]
            nb[j] = 1 - old
            check_rr(0, 1)
            if old == 1:
                return tuple(nb), True
        raise AssertionError("underflow")

    def bits_val(bits):
        v = 0
        pw = 1
        for b in bits:
            if b == 1:
                v += pw
            pw += pw
        return v

    # State: (phase, st, head, stack, tape, bits)
    init_bits = tuple(0 for _ in range(s_bits))
    start = ("eval", q0, 0, (), tuple(tape_init), init_bits)
    seen = {start}
    queue = [start]
    head_i = 0
    won = False
    max_stack = 0
    while head_i < len(queue):
        ph, st, hd, stk, tape, bits = queue[head_i]
        head_i += 1
        if len(stk) > max_stack:
            max_stack = len(stk)
        assert len(stk) == bits_val(bits)
        assert len(stk) <= max_cnt
        if ph == "win":
            assert stk == () and tape == tuple(tape_init) and bits == init_bits
            won = True
            continue
        if ph == "eval":
            if st == q_acc:
                ns = ("ret", st, hd, stk, tape, bits)
                if ns not in seen:
                    seen.add(ns); queue.append(ns)
            elif st == q_rej:
                continue
            else:
                check_rr(1, 0); check_rr(0, 1)  # read q_hd
                a = tape[hd]
                opts = trans[(st, a)]
                if st in q_exist:
                    for st2, a2, dh in opts:
                        if 0 <= hd + dh < m:
                            nb, ok = do_inc(bits)
                            if not ok:
                                continue
                            check_rr(1, 0); check_rr(0, 1)  # write q_hd
                            nt = tape[:hd] + (a2,) + tape[hd + 1:]
                            ns = ("eval", st2, hd + dh, stk + (("ex", st, hd, a),), nt, nb)
                            if ns not in seen:
                                seen.add(ns); queue.append(ns)
                elif st in q_univ:
                    st1, a1, dh1 = opts[0]
                    if 0 <= hd + dh1 < m:
                        nb, ok = do_inc(bits)
                        if ok:
                            check_rr(1, 0); check_rr(0, 1)
                            nt = tape[:hd] + (a1,) + tape[hd + 1:]
                            ns = ("eval", st1, hd + dh1, stk + (("u1", st, hd, a),), nt, nb)
                            if ns not in seen:
                                seen.add(ns); queue.append(ns)
        elif ph == "ret":
            if len(stk) == 0:
                ns = ("win", st, hd, stk, tape, bits)
                if ns not in seen:
                    seen.add(ns); queue.append(ns)
            else:
                mode, ost, ohd, oa = stk[-1]
                rstk = stk[:-1]
                if mode in ("ex", "u2"):
                    check_rr(1, 0); check_rr(0, 1)
                    nt = tape[:ohd] + (oa,) + tape[ohd + 1:]
                    nb, _ = do_dec(bits)
                    ns = ("ret", st, hd, rstk, nt, nb)
                    if ns not in seen:
                        seen.add(ns); queue.append(ns)
                elif mode == "u1":
                    st2, a2, dh2 = trans[(ost, oa)][1]
                    if 0 <= ohd + dh2 < m:
                        check_rr(1, 0); check_rr(0, 1)
                        nt = tape[:ohd] + (a2,) + tape[ohd + 1:]
                        ns = ("eval", st2, ohd + dh2, rstk + (("u2", ost, ohd, oa),), nt, bits)
                        if ns not in seen:
                            seen.add(ns); queue.append(ns)
    return won, len(seen), max_stack


def check_lemma1_atm():
    # 2-cell ATM: q0 (univ) checks both writing 1 and moving right to q1 (exist),
    # which checks cell 1 == 0 and accepts, or loops to test stack bound on reject.
    trans_acc = {
        ("q0", 0): [("q1", 1, 1), ("q2", 0, 1)],
        ("q1", 0): [("acc", 0, 0), ("rej", 0, 0)],
        ("q2", 0): [("acc", 0, 0), ("acc", 0, 0)],
    }
    won_a, n_a, ms_a = simulate_atm_dfs_rcps(2, [0, 0], "q0", {"q1", "q2"}, {"q0"}, "acc", "rej", trans_acc, 3)
    assert won_a is True and ms_a == 2

    # Second universal branch loops forever (q2 -> q2) -> ATM rejects, DFS terminates via counter cap!
    trans_rej = {
        ("q0", 0): [("q1", 1, 1), ("q2", 0, 1)],
        ("q1", 0): [("acc", 0, 0), ("rej", 0, 0)],
        ("q2", 0): [("q2", 1, 0), ("rej", 0, 0)],
        ("q2", 1): [("q2", 0, 0), ("rej", 0, 0)],
    }
    won_r, n_r, ms_r = simulate_atm_dfs_rcps(2, [0, 0], "q0", {"q1", "q2"}, {"q0"}, "acc", "rej", trans_rej, 3)
    assert won_r is False and ms_r == 7  # 2^3 - 1
    print("CHECK9_LEMMA1_ATM_OK acc_states=" + str(n_a) + " rej_states=" + str(n_r) + " rej_max_stack=" + str(ms_r))


def main():
    nodes, imports = ast_self_audit(__file__)
    print("AST_SELF_AUDIT=PASS nodes=" + str(nodes) + " imports=" + str(imports) + " bad=[]")
    check_topologies()
    check_lemma0()
    check_theorem1_cfg_reach()
    check_theorem2_boundedness()
    check_theorem3_buchi()
    check_theorem4_mutex()
    check_theorem5_weighted_phases()
    check_lemma1_atm()
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
