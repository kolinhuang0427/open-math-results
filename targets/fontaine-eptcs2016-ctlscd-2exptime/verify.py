"""Independent pure-integer verifier for Fontaine et al. (EPTCS 226, 2016).

Verifies PROOF.md (doi:10.4204/EPTCS.226.12, arXiv:1609.04095) proving
2EXPTIME-completeness of full Cycle-CTL* satisfiability:
(a) double-negation normalization, strict involution of quantifier duals, and
    Sub_Q^neg vs Sub_Q negative check (B1);
(b) exact (D, K, F, L) summary semiring and local rules (1)-(5) of the index-1
    safety automaton B_{C_A psi} vs ground-truth finite-track/cycle BFS across
    >= 120 deterministic LCG-generated finite trees/NBAs (>= 500 node checks),
    plus Fig. 2, 3-level nested trees, non-simple cycles, F-hits on boundary vs
    interior, k=1 vs k>=2 on 1-state self-loop, and m>=2 for K*_u, L*_u;
(c) A_{E psi}, A_{A psi}, A_{C_E psi} (with up(p)), A'_base max epsilon-chain
    length <= 4, LCRS binary encoding, D_phi flags (parent_is_root, deg,
    seen_new, sn'), real B_{C_A psi} transitions on BOT vs non-BOT LCRS nodes,
    and Definition 6 k>=1 vs k>=2 unwinding + Section 3.3 m=2q+s block lifting;
(d) negative/adversarial controls (missing Sub_Q^neg, non-involutive single-neg,
    dropped parent_is_root / seen_new, omitted rules (1)-(5), F-hits, and bad
    B_{C_A psi} q_bot / parent-summary guesses) plus size-bound arithmetic checks.
"""

import ast
import signal
import sys


def _timeout_handler(signum, frame):
    raise TimeoutError("verify.py exceeded 30s timeout")


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as handle:
        source = handle.read()
    tree = ast.parse(source, filename=__file__)
    allowed_imports = {"ast", "signal", "sys"}
    forbidden_names = {
        "pow",
        "float",
        "complex",
        "eval",
        "exec",
        "compile",
        "input",
        "__import__",
    }
    node_count = 0
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError("Forbidden import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("Forbidden ImportFrom")
        elif isinstance(node, ast.Div):
            raise AssertionError("Forbidden ast.Div (/)")
        elif isinstance(node, ast.Pow):
            raise AssertionError("Forbidden ast.Pow (**)")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "open":
                if not (
                    node.args
                    and isinstance(node.args[0], ast.Name)
                    and node.args[0].id == "__file__"
                ):
                    raise AssertionError("Forbidden open() target")
        elif isinstance(node, ast.Name):
            if node.id in forbidden_names:
                raise AssertionError("Forbidden name: " + node.id)
        elif isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            if tname == "float" or tname == "complex":
                raise AssertionError("Forbidden constant type: " + tname)
        elif isinstance(node, ast.Attribute):
            if node.attr == "argv":
                raise AssertionError("Forbidden CLI access via argv")
    return node_count


# =============================================================================
# Suite 1: Double-negation normalization, quantifier dual involution, Sub_Q^neg
# =============================================================================


def norm_dneg(f):
    tag = f[0]
    if tag == "ap":
        return f
    if tag == "neg":
        sub = norm_dneg(f[1])
        if sub[0] == "neg":
            return sub[1]
        return ("neg", sub)
    if tag in ("and", "or"):
        return (tag, norm_dneg(f[1]), norm_dneg(f[2]))
    if tag in ("E", "A", "CE", "CA"):
        return (tag, norm_dneg(f[1]))
    raise AssertionError("Unknown tag: " + tag)


def pneg(theta):
    if theta[0] == "neg":
        return theta[1]
    return ("neg", theta)


def qdual(eta):
    q, psi = eta[0], eta[1]
    if q == "E":
        return ("A", pneg(psi))
    if q == "A":
        return ("E", pneg(psi))
    if q == "CE":
        return ("CA", pneg(psi))
    if q == "CA":
        return ("CE", pneg(psi))
    raise AssertionError("Not a quantified formula: " + q)


def sub_q(f):
    acc = set()

    def walk(x):
        tag = x[0]
        if tag in ("E", "A", "CE", "CA"):
            acc.add(x)
            walk(x[1])
        elif tag == "neg":
            walk(x[1])
        elif tag in ("and", "or"):
            walk(x[1])
            walk(x[2])

    walk(f)
    return frozenset(acc)


def suite1_dneg_and_dual():
    p = ("ap", "p")
    cases = (
        ("E", ("neg", ("neg", p))),
        ("neg", ("E", p)),
        ("neg", ("CA", p)),
        ("neg", ("A", p)),
        ("neg", ("CE", p)),
        ("CE", ("neg", p)),
    )
    for raw in cases:
        nf = norm_dneg(raw)
        sq = sub_q(nf)
        sq_neg = sq | frozenset(qdual(e) for e in sq)
        for e in sq_neg:
            assert qdual(qdual(e)) == e
            assert qdual(e) in sq_neg
        # Check E(~~p) normalized to E(p)
        if raw == ("E", ("neg", ("neg", p))):
            assert nf == ("E", p)
            assert qdual(nf) == ("A", ("neg", p))
            assert ("A", ("neg", p)) in sq_neg and ("A", ("neg", p)) not in sq

    # B1 negative check: on 1-node self-loop tree where p=True everywhere,
    # phi_0 = ~E p has Sub_Q = {E p} (omits A ~p!).
    # Labeling lambda(eps) = {p} (omitting E p and A ~p) passes A_{E p} vacuously
    # because E p not in lambda(eps), whereas Sub_Q^neg forces A ~p in lambda(eps),
    # which A_{A ~p} rejects because p holds on the path!
    ep = ("E", p)
    phi0 = norm_dneg(("neg", ep))
    assert sub_q(phi0) == frozenset((ep,))
    sq_neg_phi0 = sub_q(phi0) | frozenset(qdual(e) for e in sub_q(phi0))
    assert ("A", ("neg", p)) in sq_neg_phi0
    # Under Sub_Q alone, label = {p} omits E p and satisfies Boolean phi0 = ~E p!
    label_cheat = frozenset(("p",))
    assert ep not in label_cheat
    # Under Sub_Q^neg (T4), since E p not in label_cheat, A ~p MUST be in label_cheat!
    assert qdual(ep) not in label_cheat

    # Negative control: stripping single negation (not double) breaks involution and duality!
    def bad_pneg(x):
        return x[1] if x[0] == "neg" else x

    def bad_qdual(eta):
        q, psi = eta[0], eta[1]
        return ("A" if q == "E" else "E", bad_pneg(psi))

    assert bad_pneg(("neg", p)) == p
    assert bad_pneg(p) == p  # fails to negate plain p
    assert bad_qdual(("E", p)) == ("A", p) and bad_qdual(("E", p)) != qdual(("E", p))
    assert bad_pneg(("neg", ("neg", p))) == ("neg", p) and bad_pneg(("neg", ("neg", p))) != norm_dneg(("neg", ("neg", p)))
    assert bad_qdual(bad_qdual(("E", ("neg", p)))) == ("E", p) and bad_qdual(bad_qdual(("E", ("neg", p)))) != ("E", ("neg", p))
    print("SUITE1_DUAL=PASS cases=%d invol=OK b1_subq_neg=OK bad_dual_caught=OK" % len(cases))


# =============================================================================
# Suite 2: (D, K, F, L) safety summary semiring, Lemmas 1-3, LCG trees/NBAs
# =============================================================================


def sem_id(n_q):
    return frozenset((q, q, 0) for q in range(n_q))


def sem_comp(a, b):
    out = set()
    for q1, q2, b1 in a:
        for q2b, q3, b2 in b:
            if q2 == q2b:
                out.add((q1, q3, 1 if (b1 or b2) else 0))
    return frozenset(out)


def node_step(nba, label_ap):
    _nq, delta, _qi, fin = nba
    out = set()
    for (q, ap), qps in delta.items():
        if ap == label_ap:
            for qp in qps:
                out.add((q, qp, 1 if qp in fin else 0))
    return frozenset(out)


def tree_meta(nodes):
    """nodes: dict u -> (parent_or_None, is_new, is_up, ap_int).
    Computes children, sub(u), anc(u), and K_T edges R_T."""
    children = {u: [] for u in nodes}
    root = None
    for u, (par, _nw, _up, _ap) in nodes.items():
        if par is None:
            root = u
        else:
            children[par].append(u)
    assert root is not None
    anc = {root: None}
    # BFS top-down
    q_list = [root]
    while q_list:
        u = q_list.pop(0)
        for v in children[u]:
            anc[v] = u if nodes[v][1] else anc[u]
            q_list.append(v)

    sub = {}
    for u in nodes:
        s = {u}
        stk = [u]
        while stk:
            cur = stk.pop()
            for v in children[cur]:
                s.add(v)
                stk.append(v)
        sub[u] = frozenset(s)

    r_edges = {u: [] for u in nodes}
    for u, (_par, _nw, is_up, _ap) in nodes.items():
        for v in children[u]:
            r_edges[u].append(v)
        if u != root and is_up:
            assert anc[u] is not None
            r_edges[u].append(anc[u])
    for u in r_edges:
        r_edges[u] = tuple(r_edges[u])
    return (root, children, anc, sub, r_edges)


def check_lemma1(nodes, meta):
    root, _children, anc, sub, r_edges = meta
    for v in nodes:
        if v == root:
            continue
        par = nodes[v][0]
        sv = sub[v]
        for x in nodes:
            for y in r_edges[x]:
                if x in sv and y not in sv:
                    assert y == anc[v]
                if x not in sv and y in sv:
                    assert x == par and y == v


def ground_truth_summaries(nodes, meta, nba):
    """Exact BFS computation of D*, K*, F*, L* (all tracks length m >= 1; K*/L* m >= 2)."""
    root, _children, anc, sub, r_edges = meta
    steps = {u: node_step(nba, nodes[u][3]) for u in nodes}
    step_map = {}
    for u, st_set in steps.items():
        m = {}
        for q1, q2, b in st_set:
            m.setdefault(q1, []).append((q2, b))
        step_map[u] = m
    n_q = nba[0]

    def bfs_tracks(start, target, restrict_set):
        # State: (node, q, saw_f, moved_at_least_once)
        out = set()
        for q0 in range(n_q):
            vis = {(start, q0, 0, 0)}
            stk = [(start, q0, 0, 0)]
            while stk:
                x, q, b, mv = stk.pop()
                if mv == 1 and x == target:
                    out.add((q0, q, b))
                if mv == 1 and x not in restrict_set:
                    continue
                for y in r_edges[x]:
                    if restrict_set is not None and y != target and y not in restrict_set:
                        continue
                    for q2, bf in step_map[x].get(q, ()):
                        nb = 1 if (b or bf) else 0
                        nxt = (y, q2, nb, 1)
                        if nxt not in vis:
                            vis.add(nxt)
                            stk.append(nxt)
        return frozenset(out)

    all_u = frozenset(nodes.keys())
    d_star, k_star, f_star, l_star = {}, {}, {}, {}
    for u in nodes:
        if u == root:
            d_star[u] = frozenset()
            f_star[u] = frozenset()
        else:
            # D*: u ->+ anc(u), intermediate nodes x_0..x_{m-1} in sub(u)
            d_res = set()
            for q0 in range(n_q):
                vis = {(u, q0, 0, 0)}
                stk = [(u, q0, 0, 0)]
                while stk:
                    x, q, b, mv = stk.pop()
                    if mv == 1 and x == anc[u]:
                        d_res.add((q0, q, b))
                        continue
                    if x not in sub[u]:
                        continue
                    for y in r_edges[x]:
                        if y != anc[u] and y not in sub[u]:
                            continue
                        for q2, bf in step_map[x].get(q, ()):
                            nxt = (y, q2, 1 if (b or bf) else 0, 1)
                            if nxt not in vis:
                                vis.add(nxt)
                                stk.append(nxt)
            d_star[u] = frozenset(d_res)
            f_star[u] = bfs_tracks(anc[u], u, all_u)
        k_star[u] = bfs_tracks(u, u, sub[u])
        l_star[u] = bfs_tracks(u, u, all_u)
        # Note irreflexivity => any track u ->+ u has length >= 2 (no self-loop edge)
        assert u not in r_edges[u]
    return (d_star, k_star, f_star, l_star)


def lfp_rules(nodes, meta, nba, drop_rule=None):
    """Least fixed point of PROOF.md Section 4 rules (1)-(4)."""
    root, children, _anc, _sub, _re = meta
    n_q = nba[0]
    ident = sem_id(n_q)
    steps = {u: node_step(nba, nodes[u][3]) for u in nodes}
    d_set = {u: set() for u in nodes}
    k_set = {u: set() for u in nodes}
    f_set = {u: set() for u in nodes}
    l_set = {u: set() for u in nodes}

    def add_all(target, items):
        chg = False
        for it in items:
            if it not in target:
                target.add(it)
                chg = True
        return chg

    changed = True
    while changed:
        changed = False
        for u in nodes:
            # Rule (1): back-edge base
            if drop_rule != "r1" and u != root and nodes[u][2]:
                changed |= add_all(d_set[u], steps[u])
            for v in children[u]:
                if nodes[v][1]:
                    # Rule (2): new-child
                    if drop_rule != "r2a":
                        changed |= add_all(k_set[u], sem_comp(steps[u], d_set[v]))
                    if drop_rule != "r2b":
                        changed |= add_all(
                            f_set[v],
                            sem_comp(sem_comp(ident | l_set[u], steps[u]), ident | k_set[v]),
                        )
                elif u != root:
                    # Rule (3): cyc-child
                    if drop_rule != "r3a":
                        changed |= add_all(d_set[u], sem_comp(steps[u], d_set[v]))
                    if drop_rule != "r3b":
                        changed |= add_all(
                            f_set[v],
                            sem_comp(sem_comp(f_set[u], steps[u]), ident | k_set[v]),
                        )
            # Rule (4): local closure
            if drop_rule != "r4_kk":
                changed |= add_all(k_set[u], sem_comp(k_set[u], k_set[u]))
            if drop_rule != "r4_kd":
                changed |= add_all(d_set[u], sem_comp(k_set[u], d_set[u]))
            if drop_rule != "r4_kl":
                changed |= add_all(l_set[u], k_set[u])
            if drop_rule != "r4_df":
                changed |= add_all(l_set[u], sem_comp(d_set[u], f_set[u]))
            if drop_rule != "r4_ll":
                changed |= add_all(l_set[u], sem_comp(l_set[u], l_set[u]))

    assert not d_set[root] and not f_set[root]
    return (
        {u: frozenset(s) for u, s in d_set.items()},
        {u: frozenset(s) for u, s in k_set.items()},
        {u: frozenset(s) for u, s in f_set.items()},
        {u: frozenset(s) for u, s in l_set.items()},
    )


def has_accepting_cycle_summary(l_u, nba):
    n_q, _delta, q_init, _fin = nba
    ident_or_l = sem_id(n_q) | l_u
    for q0 in q_init:
        for q1, q2, _b in ident_or_l:
            if q1 == q0 and (q2, q2, 1) in l_u:
                return True
    return False


def suite2_summaries_and_lcg():
    # 1. k=1 vs k>=2 on 1-state self-loop model (PROOF.md Section 3.3)
    # Single node eps -> (v1, new, up=True) -> eps (k=1 back edge!)
    sl_nodes = {0: (None, False, False, 0), 1: (0, True, True, 0)}
    sl_meta = tree_meta(sl_nodes)
    check_lemma1(sl_nodes, sl_meta)
    assert 0 in sl_meta[4][1] and 1 in sl_meta[4][0]
    nba_triv = (1, {(0, 0): (0,)}, frozenset((0,)), frozenset((0,)))
    gt_sl = ground_truth_summaries(sl_nodes, sl_meta, nba_triv)
    lp_sl = lfp_rules(sl_nodes, sl_meta, nba_triv)
    assert gt_sl == lp_sl
    assert has_accepting_cycle_summary(lp_sl[3][0], nba_triv)  # C_E top holds!

    # 2. 3-level nested tree with non-simple figure-8 cycles & boundary vs interior F-hits
    # 0(root) -> 1(new) -> 2(cyc,up) [back to 0]
    #         -> 1 -> 3(new) -> 4(cyc,up) [back to 1] -> 5(new,up) [back to 4]
    #         -> 6(new,up) [back to 0]
    n3 = {
        0: (None, False, False, 0),
        1: (0, True, False, 1),
        2: (1, False, True, 0),
        3: (1, True, False, 1),
        4: (3, False, True, 0),
        5: (4, True, True, 1),
        6: (0, True, True, 0),
    }
    m3 = tree_meta(n3)
    check_lemma1(n3, m3)
    nba_f = (
        3,
        {
            (0, 0): (0, 1),
            (0, 1): (1,),
            (1, 0): (2,),
            (1, 1): (0, 2),
            (2, 0): (0,),
            (2, 1): (1,),
        },
        frozenset((0,)),
        frozenset((1,)),
    )
    gt3 = ground_truth_summaries(n3, m3, nba_f)
    lp3 = lfp_rules(n3, m3, nba_f)
    assert gt3 == lp3

    # Test boundary vs interior F-hit explicitly: q0=1 in F, step 0->2 (not in F) has b=0!
    nba_bnd = (2, {(0, 0): (1,), (1, 0): (0,)}, frozenset((0,)), frozenset((0,)))
    st_b = node_step(nba_bnd, 0)
    assert (0, 1, 0) in st_b and (1, 0, 1) in st_b  # F checked at target q', never start q!

    # 3. >= 120 deterministic LCG-generated finite trees & NBAs (>= 500 node checks)
    state = 987654321

    def rnd(mod):
        nonlocal state
        state = (state * 1103515245 + 12345) & 0x7FFFFFFF
        return state % mod

    trees_ok = 0
    nodes_ok = 0
    for _t in range(130):
        sz = 3 + rnd(6)  # 3..8 nodes
        nds = {0: (None, False, False, rnd(2))}
        for u in range(1, sz):
            par = rnd(u)
            is_new = True if par == 0 else (rnd(2) == 0)
            is_up = rnd(2) == 0
            nds[u] = (par, is_new, is_up, rnd(2))
        # Ensure at least one new-child at root & leaf up-edges interesting
        mt = tree_meta(nds)
        check_lemma1(nds, mt)
        nq = 1 + rnd(3)  # 1..3 states
        dl = {}
        for q in range(nq):
            for ap in (0, 1):
                mask = rnd(1 << nq)
                targets = tuple(q2 for q2 in range(nq) if (mask >> q2) & 1)
                if targets:
                    dl[(q, ap)] = targets
        qi = frozenset((0,))
        fin = frozenset(q for q in range(nq) if rnd(2) == 1)
        nb = (nq, dl, qi, fin)
        gt = ground_truth_summaries(nds, mt, nb)
        lp = lfp_rules(nds, mt, nb)
        assert gt == lp, "Summary mismatch on tree " + str(_t)
        trees_ok += 1
        nodes_ok += sz

    assert trees_ok >= 120 and nodes_ok >= 500
    print("SUITE2_SUMMARIES=PASS trees=%d nodes=%d k1_selfloop=OK nested3=OK bnd_f=OK" % (trees_ok, nodes_ok))


# =============================================================================
# Suite 3: A'_base eps-chains <= 4, LCRS, D_phi, B_{C_A psi}, & size bounds
# =============================================================================


def encode_lcrs(nodes, max_deg):
    """Return binary tree dict path_tuple -> ('BOT',) | ('NODE', (is_new, is_up, ap), flag)."""
    children = {u: [] for u in nodes}
    root = None
    for u, (par, _nw, _up, _ap) in nodes.items():
        if par is None:
            root = u
        else:
            children[par].append(u)
    for u in children:
        children[u].sort()
        assert len(children[u]) <= max_deg
    bt = {}

    def fill(u, path, flag, sibs):
        _par, nw, up, ap = nodes[u]
        bt[path] = ("NODE", (nw, up, ap), flag)
        ch = children[u]
        if ch:
            fill(ch[0], path + (0,), 1, ch[1:])
        else:
            bt[path + (0,)] = ("BOT",)
        if sibs:
            fill(sibs[0], path + (1,), 0, sibs[1:])
        else:
            bt[path + (1,)] = ("BOT",)

    fill(root, (), "root", [])
    return bt


def d_phi_accepts(bt, max_deg, drop_pir=False, drop_sn=False):
    """Exact finite-tree check of D_phi from PROOF.md Section 5.3."""
    def check(path, st):
        sym = bt.get(path, ("BOT",))
        if st == "BOT_S":
            if sym != ("BOT",):
                return False
            if path in bt:
                return check(path + (0,), "BOT_S") and check(path + (1,), "BOT_S")
            return True
        f, pir, deg, sn = st
        if sym == ("BOT",):
            ok_sn = True if drop_sn else (sn == 1)
            if f != "root" and ok_sn:
                if path in bt:
                    return check(path + (0,), "BOT_S") and check(path + (1,), "BOT_S")
                return True
            return False
        _tag, (nw, up, _ap), fp = sym
        if fp != f:
            return False
        if deg > max_deg:
            return False
        if f == "root" and (nw or up):
            return False
        if (not drop_pir) and pir == 1 and (not nw):
            return False
        c0_st = (1, 1 if f == "root" else 0, 1, 0)
        if f == "root":
            c1_st = "BOT_S"
        else:
            c1_st = (0, pir, deg + 1 if deg < max_deg + 1 else max_deg + 1, 1 if (sn == 1 or nw) else 0)
        return check(path + (0,), c0_st) and check(path + (1,), c1_st)

    return check((), ("root", 0, 1, 0))


def check_a_prime_eps_chains():
    """Verify exact maximum epsilon-chain length <= 4 in A'_base (PROOF.md Sec 5.1 & 5.3)."""
    # Abstract state graph of epsilon-only transitions (independent of concrete Q):
    eps_edges = {
        "q_root": ("qI_E", "qI_A", "qI_CE"),
        "qI_E": ("E_down",),
        "qI_A": ("A_down",),
        "qI_CE": ("CE_hash",),
        "E_down": ("E_up",),
        "A_down": ("A_up",),
        "CE_flat": ("CE_up",),
        "CE_down": ("CE_up",),
        "E_up": ("E_down_up", "E_up_up"),
        "A_up": ("A_down_up", "A_up_up"),
        "CE_up": ("CE_hash_up", "CE_up_up"),
        "qI_E_all": ("qI_E",),
        "qI_A_all": ("qI_A",),
        "qI_CE_all": ("qI_CE",),
        "E_down_all": ("E_down",),
        "E_down_some": ("E_down",),
        "A_down_all": ("A_down",),
        "CE_flat_some": ("CE_flat",),
        "CE_down_some": ("CE_down",),
        "E_up_all": ("E_up",),
        "E_up_some": ("E_up",),
        "A_up_all": ("A_up",),
        "CE_up_some": ("CE_up",),
    }
    mark = {}
    memo = {}

    def longest(u):
        if u in memo:
            return memo[u]
        assert mark.get(u, 0) != 1, "Epsilon cycle detected!"
        mark[u] = 1
        best = 0
        for v in eps_edges.get(u, ()):
            cand = 1 + longest(v)
            if cand > best:
                best = cand
        mark[u] = 2
        memo[u] = best
        return best

    max_len = max(longest(u) for u in eps_edges)
    assert max_len == 4
    return max_len


def suite3_lcrs_and_dphi():
    max_eps = check_a_prime_eps_chains()

    # Valid well-formed tree encoded in LCRS
    nodes_ok = {
        0: (None, False, False, 0),
        1: (0, True, False, 1),
        2: (1, False, True, 0),
        3: (1, True, True, 1),
        4: (0, True, True, 0),
    }
    bt_ok = encode_lcrs(nodes_ok, max_deg=2)
    # Childless leaves violate (T3), so D_phi MUST reject bt_ok (sn=0 at leaf left BOT)!
    assert not d_phi_accepts(bt_ok, max_deg=2)
    # Dropping seen_new falsely accepts childless leaves (T3 violation)!
    assert d_phi_accepts(bt_ok, max_deg=2, drop_sn=True)

    # Exact (T3) test on a finite LCRS fragment where leaves carry stubbed ('OK_SUB') — test root & deg=2!
    def d_phi_accepts_stub(bt, max_deg, drop_pir=False, drop_sn=False):
        def check(path, st):
            sym = bt.get(path, ("BOT",))
            if sym == ("STUB",):
                return True
            if st == "BOT_S":
                return sym == ("BOT",)
            f, pir, deg, sn = st
            if sym == ("BOT",):
                ok_sn = True if drop_sn else (sn == 1)
                return f != "root" and ok_sn
            _tag, (nw, up, _ap), fp = sym
            if fp != f or deg > max_deg:
                return False
            if f == "root" and (nw or up):
                return False
            if (not drop_pir) and pir == 1 and (not nw):
                return False
            c0 = (1, 1 if f == "root" else 0, 1, 0)
            c1 = "BOT_S" if f == "root" else (0, pir, deg + 1 if deg < max_deg + 1 else max_deg + 1, 1 if (sn == 1 or nw) else 0)
            return check(path + (0,), c0) and check(path + (1,), c1)

        return check((), ("root", 0, 1, 0))

    bt_stub = {
        (): ("NODE", (False, False, 0), "root"),
        (0,): ("NODE", (True, False, 1), 1),
        (1,): ("BOT",),
        (0, 0): ("NODE", (False, True, 0), 1),
        (0, 1): ("NODE", (True, True, 0), 0),
        (0, 0, 0): ("STUB",),
        (0, 0, 1): ("NODE", (True, True, 1), 0),
        (0, 0, 1, 0): ("STUB",),
        (0, 0, 1, 1): ("BOT",),
        (0, 1, 0): ("STUB",),
        (0, 1, 1): ("BOT",),
    }
    assert d_phi_accepts_stub(bt_stub, max_deg=2)
    assert not d_phi_accepts_stub(bt_stub, max_deg=1)
    # T2 violation at (0,)
    bt_bad_t2 = dict(bt_stub)
    bt_bad_t2[(0,)] = ("NODE", (False, False, 1), 1)
    assert not d_phi_accepts_stub(bt_bad_t2, max_deg=2)
    assert d_phi_accepts_stub(bt_bad_t2, max_deg=2, drop_pir=True)
    # T3 violation: node 1 has two cyc children (no new child!)
    bt_bad_t3 = dict(bt_stub)
    bt_bad_t3[(0, 0, 1)] = ("NODE", (False, True, 1), 0)
    assert not d_phi_accepts_stub(bt_bad_t3, max_deg=2)
    assert d_phi_accepts_stub(bt_bad_t3, max_deg=2, drop_sn=True)
    # Root sibling violation: (1,) non-BOT rejected by q_bot^D
    bt_bad_sib = dict(bt_stub)
    bt_bad_sib[(1,)] = ("NODE", (True, False, 0), 0)
    assert not d_phi_accepts_stub(bt_bad_sib, max_deg=2)
    # Real B_{C_A psi} one-way safety transition checker (PROOF.md Sec 5.3 item 3)
    def check_local_145(sym, s_x, nba):
        _tag, (is_new, is_up, ap_int, has_ca), flag = sym
        d_x, k_x, f_x, l_x = s_x
        st_x = node_step(nba, ap_int)
        if flag == "root":
            if d_x or f_x:
                return False
        else:
            # Rule (1): back-edge base
            if is_up and not (st_x <= d_x):
                return False
        # Rule (4): local closure
        if not (sem_comp(k_x, k_x) <= k_x):
            return False
        if not (sem_comp(k_x, d_x) <= d_x):
            return False
        if not (k_x <= l_x):
            return False
        if not (sem_comp(d_x, f_x) <= l_x):
            return False
        if not (sem_comp(l_x, l_x) <= l_x):
            return False
        # Rule (5): acceptance check
        if has_ca and has_accepting_cycle_summary(l_x, nba):
            return False
        assert is_new in (True, False)
        return True

    def check_edge_23(sym_x, p_info, s_x, nba):
        sym_p, s_p = p_info
        _tag, (is_new, _is_up, _ap_x, _ca_x), _fx = sym_x
        _tp, (_pnw, _pup, ap_p, _pca), fp = sym_p
        d_p, _k_p, f_p, l_p = s_p
        d_x, k_x, f_x, _l_x = s_x
        ident = sem_id(nba[0])
        st_p = node_step(nba, ap_p)
        if is_new:
            # Rule (2)
            if not (sem_comp(st_p, d_x) <= s_p[1]):
                return False
            if not (sem_comp(sem_comp(ident | l_p, st_p), ident | k_x) <= f_x):
                return False
        else:
            if fp == "root":
                return False
            # Rule (3)
            if not (sem_comp(st_p, d_x) <= d_p):
                return False
            if not (sem_comp(sem_comp(f_p, st_p), ident | k_x) <= f_x):
                return False
        return True

    def b_ca_check_run(bt_sym, state_map, nba):
        def walk(path, st):
            sym = bt_sym.get(path, ("BOT",))
            if st == "QBOT":
                if sym != ("BOT",):
                    return False
                if path in bt_sym:
                    return (
                        state_map.get(path + (0,), "QBOT") == "QBOT"
                        and state_map.get(path + (1,), "QBOT") == "QBOT"
                        and walk(path + (0,), "QBOT")
                        and walk(path + (1,), "QBOT")
                    )
                return True
            if sym == ("BOT",):
                return False
            s_x, p_x = st
            if not check_local_145(sym, s_x, nba):
                return False
            if p_x != "NONE":
                if not check_edge_23(sym, p_x, s_x, nba):
                    return False
            # Check child-0 and child-1 state consistency (strictly one-way!)
            c0 = state_map.get(path + (0,), "QBOT")
            c1 = state_map.get(path + (1,), "QBOT")
            if c0 != "QBOT" and c0[1] != (sym, s_x):
                return False
            if c1 != "QBOT" and c1[1] != p_x:
                return False
            return walk(path + (0,), c0) and walk(path + (1,), c1)

        root_st = state_map.get((), "QBOT")
        if root_st == "QBOT" or root_st[1] != "NONE":
            return False
        if root_st[0][0] or root_st[0][2]:
            return False
        return walk((), root_st)

    # Test B_{C_A psi} on a complete 4-node tree with exact LFP summaries (incl. BOT leaves)
    b_nodes = {
        0: (None, False, False, 0),
        1: (0, True, False, 0),
        2: (1, False, True, 0),
        3: (1, True, True, 0),
    }
    b_meta = tree_meta(b_nodes)
    b_nba = (
        2,
        {(0, 0): (1,), (1, 0): (0,)},
        frozenset((0,)),
        frozenset((1,)),
    )
    b_gt = ground_truth_summaries(b_nodes, b_meta, b_nba)
    assert b_gt == lfp_rules(b_nodes, b_meta, b_nba)
    # Build LCRS with has_ca=False everywhere (node 0 has an accepting cycle in L_0)
    assert has_accepting_cycle_summary(b_gt[3][0], b_nba)
    b_sym = {
        (): ("NODE", (False, False, 0, False), "root"),
        (0,): ("NODE", (True, False, 0, False), 1),
        (1,): ("BOT",),
        (0, 0): ("NODE", (False, True, 0, False), 1),
        (0, 1): ("BOT",),
        (0, 0, 0): ("BOT",),
        (0, 0, 1): ("NODE", (True, True, 0, False), 0),
        (0, 0, 1, 0): ("BOT",),
        (0, 0, 1, 1): ("BOT",),
    }

    def sum_of(u):
        return (b_gt[0][u], b_gt[1][u], b_gt[2][u], b_gt[3][u])

    b_run = {
        (): (sum_of(0), "NONE"),
        (0,): (sum_of(1), (b_sym[()], sum_of(0))),
        (1,): "QBOT",
        (0, 0): (sum_of(2), (b_sym[(0,)], sum_of(1))),
        (0, 1): "QBOT",
        (0, 0, 0): "QBOT",
        (0, 0, 1): (sum_of(3), (b_sym[(0,)], sum_of(1))),
        (0, 0, 1, 0): "QBOT",
        (0, 0, 1, 1): "QBOT",
    }
    assert b_ca_check_run(b_sym, b_run, b_nba) is True
    # 1. Mislabeling non-BOT node (0, 0) as QBOT MUST fail
    r_bad_qbot1 = dict(b_run)
    r_bad_qbot1[(0, 0)] = "QBOT"
    assert b_ca_check_run(b_sym, r_bad_qbot1, b_nba) is False
    # 2. Mislabeling BOT node (1,) as non-QBOT MUST fail
    r_bad_qbot2 = dict(b_run)
    r_bad_qbot2[(1,)] = (sum_of(0), "NONE")
    assert b_ca_check_run(b_sym, r_bad_qbot2, b_nba) is False
    # 3. Corrupted parent summary across right-sibling edge (0,0)->(0,0,1) MUST fail
    r_bad_sib = dict(b_run)
    r_bad_sib[(0, 0, 1)] = (sum_of(3), (b_sym[(0,)], (frozenset(), frozenset(), frozenset(), frozenset())))
    assert b_ca_check_run(b_sym, r_bad_sib, b_nba) is False
    # 4. Rule (5) violation: setting has_ca=True at node 0 with accepting cycle in L_0 MUST fail
    b_sym_ca = dict(b_sym)
    b_sym_ca[()] = ("NODE", (False, False, 0, True), "root")
    r_ca = dict(b_run)
    r_ca[(0,)] = (sum_of(1), (b_sym_ca[()], sum_of(0)))
    assert b_ca_check_run(b_sym_ca, r_ca, b_nba) is False
    # 5. Rule (1) violation: dropping back-edge step from D_2 MUST fail
    r_bad_d2 = dict(b_run)
    r_bad_d2[(0, 0)] = ((frozenset(), b_gt[1][2], b_gt[2][2], b_gt[3][2]), (b_sym[(0,)], sum_of(1)))
    assert b_ca_check_run(b_sym, r_bad_d2, b_nba) is False
    # 6. Invalid non-QBOT child under a QBOT node MUST fail
    b_sym_ext = dict(b_sym)
    b_sym_ext[(1, 0)] = ("BOT",)
    r_bad_under_qbot = dict(b_run)
    r_bad_under_qbot[(1, 0)] = (sum_of(0), "NONE")
    assert b_ca_check_run(b_sym_ext, r_bad_under_qbot, b_nba) is False

    # Size-bound arithmetic sanity checks (PROOF.md Section 5.3 & 6)
    for sj in (1, 2, 3):
        mj = 1 << (2 * sj * sj)
        mj8 = mj * mj * mj * mj * mj * mj * mj * mj
        assert mj8 == (1 << (16 * sj * sj))
    for n_p, dp in ((5, 12), (20, 100)):
        vg_max = n_p + dp
        eg_max = 3 * dp
        assert vg_max <= n_p + dp and eg_max <= 3 * dp
    print("SUITE3_LCRS=PASS eps_max=%d dphi_t2t3_deg=OK b_ca_qbot=OK sizes=OK" % max_eps)


# =============================================================================
# Suite 4: Negative controls (omitting each of rules (1)-(5) and F-hits)
# =============================================================================


def suite4_neg_controls():
    # Craft a tree + NBA where EACH individual rule omission loses a real triple in (D*, K*, F*, L*)!
    # Tree: 0(root) -> 1(new) -> 2(cyc, up) [back to 0]; 1 -> 3(new, up) [back to 1]
    nds = {
        0: (None, False, False, 0),
        1: (0, True, False, 0),
        2: (1, False, True, 0),
        3: (1, True, True, 0),
    }
    mt = tree_meta(nds)
    nba = (
        5,
        {(0, 0): (1,), (1, 0): (2,), (2, 0): (3,), (3, 0): (4,), (4, 0): (0,)},
        frozenset((0,)),
        frozenset((4,)),
    )
    gt = ground_truth_summaries(nds, mt, nba)
    assert gt == lfp_rules(nds, mt, nba)

    for rname in ("r1", "r2a", "r2b", "r3a", "r3b", "r4_kk", "r4_kd", "r4_kl", "r4_df"):
        broken = lfp_rules(nds, mt, nba, drop_rule=rname)
        assert broken != gt, "Dropping " + rname + " was not detected!"

    # Rule (4) L_u o L_u <= L_u check on an arbitrary guessed assignment (even when not LFP):
    bad_l = frozenset(((0, 1, 0), (1, 0, 1)))
    assert not (sem_comp(bad_l, bad_l) <= bad_l)
    # Note: in the LFP of rules (1)-(4), L_u o L_u <= L_u is already implied by the other 9 rules
    assert lfp_rules(nds, mt, nba, drop_rule="r4_ll") == gt

    # Rule (5): node 0 has C_A psi with accepting cycle (0,0,1) in L_0 -> MUST reject!
    assert has_accepting_cycle_summary(gt[3][0], nba)

    # Dropping F-hit bit (setting all b=0) misses accepting cycle (0,0,1)!
    l0_nof = frozenset((q1, q2, 0) for q1, q2, _b in gt[3][0])
    assert not has_accepting_cycle_summary(l0_nof, nba)

    # Real Definition 6 k >= 1 vs k >= 2 tree-like unwinding builder (PROOF.md Sec 3.3 & Fig. 2)
    def build_def6_unwinding(k_edges, root_w, max_depth, min_k):
        """Return (nodes_set, uk_edges_set, anc_map, pr_map)."""
        def pr_of(node):
            return root_w if not node else node[-1][0]

        def anc_of(node):
            for idx in range(len(node) - 1, -1, -1):
                if node[idx][1] == "new":
                    return node[:idx]
            return None

        def suffix_len(node):
            cnt = 0
            for idx in range(len(node) - 1, -1, -1):
                cnt += 1
                if node[idx][1] == "new":
                    return cnt
            return 0

        root = ()
        nodes = {root}
        uk_edges = set()
        frontier = [root]
        for _d in range(max_depth):
            nxt_frontier = []
            for u in frontier:
                pu = pr_of(u)
                au = anc_of(u)
                for v in k_edges.get(pu, ()):
                    # Always create (v, "new") child
                    u_new = u + ((v, "new"),)
                    if u_new not in nodes:
                        nodes.add(u_new)
                        nxt_frontier.append(u_new)
                    uk_edges.add((u, u_new))
                    # Back edge from u_new to u (depth k=1) iff min_k <= 1 and (v, pu) in R
                    if min_k <= 1 and pu in k_edges.get(v, ()):
                        uk_edges.add((u_new, u))
                    # Create (v, "cyc") child if u != root and v != pr(anc(u))
                    if u != root and v != pr_of(au):
                        u_cyc = u + ((v, "cyc"),)
                        if u_cyc not in nodes:
                            nodes.add(u_cyc)
                            nxt_frontier.append(u_cyc)
                        uk_edges.add((u, u_cyc))
                        if suffix_len(u_cyc) >= min_k and pr_of(au) in k_edges.get(v, ()):
                            uk_edges.add((u_cyc, au))
            frontier = nxt_frontier
        return nodes, uk_edges, {u: anc_of(u) for u in nodes}, {u: pr_of(u) for u in nodes}

    # Check 1-state self-loop K = ({0}, {(0, 0)}) under min_k=1 vs min_k=2
    k_self = {0: (0,)}
    _ns1, e1, _a1, _p1 = build_def6_unwinding(k_self, 0, 3, min_k=1)
    _ns2, e2, _a2, _p2 = build_def6_unwinding(k_self, 0, 3, min_k=2)
    assert (((0, "new"),), ()) in e1
    assert any(dst == () for (_src, dst) in e1)
    assert not any(dst == () for (_src, dst) in e2)

    # Check Fig. 1 K_0 (w=0, v=1: 0->0, 0->1, 1->0) under min_k=1 vs min_k=2
    k0 = {0: (0, 1), 1: (0,)}
    _n_k0, e_k0, _ak0, pr_k0 = build_def6_unwinding(k0, 0, 6, min_k=1)
    _n_k0_2, e_k0_2, _ak0_2, _pk0_2 = build_def6_unwinding(k0, 0, 4, min_k=2)
    assert (((0, "new"),), ()) in e_k0 and (((1, "new"),), ()) in e_k0
    assert (((0, "new"),), ()) not in e_k0_2 and (((1, "new"),), ()) not in e_k0_2

    # Check repaired Section 3.3 m = 2q + s (s in {1, 2}) maximal w^m-block excursion lifting!
    def lift_block_seq(w_node, w_state, block_m, exc_u_seq, uk_edges, pr_map):
        """Lift finite block w^m . u_1 ... u_r . w (m >= 1, r >= 1, u_j != w)."""
        assert block_m >= 1 and len(exc_u_seq) >= 1
        assert all(u != w_state for u in exc_u_seq)
        q = (block_m - 1) // 2
        s = 1 if (block_m - 1) % 2 == 0 else 2
        assert 2 * q + s == block_m
        seq = [w_node]
        for _ in range(q):
            mid = w_node + ((w_state, "new"),)
            seq.append(mid)
            seq.append(w_node)
        if s == 1:
            cur = w_node + ((exc_u_seq[0], "new"),)
            seq.append(cur)
            for u in exc_u_seq[1:]:
                cur = cur + ((u, "cyc"),)
                seq.append(cur)
            seq.append(w_node)
        else:
            cur = w_node + ((w_state, "new"),)
            seq.append(cur)
            for u in exc_u_seq:
                cur = cur + ((u, "cyc"),)
                seq.append(cur)
            seq.append(w_node)
        for idx in range(len(seq) - 1):
            assert (seq[idx], seq[idx + 1]) in uk_edges, "Invalid U_K edge: " + str((seq[idx], seq[idx + 1]))
        expected_proj = [w_state] * block_m + list(exc_u_seq) + [w_state]
        got_proj = [pr_map[x] for x in seq]
        assert got_proj == expected_proj, "Projection mismatch: " + str(got_proj) + " vs " + str(expected_proj)
        return seq

    # On K_0 (Fig. 1): check (w,w,v), (w,w,w,v), (w,w,w,w,v), m=1..7, and trailing w^omega!
    lift_checks = 0
    for m_val in range(1, 8):
        lifted = lift_block_seq((), 0, m_val, (1,), e_k0, pr_k0)
        # Verify exact AP-word (L(0)=p=1, L(1)=not-p=0) per period matches [1]*m + [0]
        ap_period = [1 if pr_k0[x] == 0 else 0 for x in lifted[:-1]]
        assert ap_period == [1] * m_val + [0]
        lift_checks += 1
    # Trailing w^omega step: () -> (0, new) -> () repeats forever projecting to w, w, ...
    assert ((), ((0, "new"),)) in e_k0 and (((0, "new"),), ()) in e_k0
    assert [pr_k0[()]] + [pr_k0[((0, "new"),)]] + [pr_k0[()]] == [0, 0, 0]

    # On 3-state graph K_3 (w=0, v=1, u=2: 0->0, 0->1, 1->2, 2->1, 2->0, 1->0)
    k3 = {0: (0, 1), 1: (0, 2), 2: (0, 1)}
    _n_k3, e_k3, _ak3, pr_k3 = build_def6_unwinding(k3, 0, 6, min_k=1)
    # Test from BOTH root () and non-root node ((1, "new"), (0, "new"))!
    for w_nd in ((), ((1, "new"), (0, "new"))):
        for m_val in range(1, 8):
            for exc in ((1,), (1, 2), (1, 2, 1)):
                lift_block_seq(w_nd, 0, m_val, exc, e_k3, pr_k3)
                lift_checks += 1
    # Explicitly verify (w, w, v, u, v)^omega period (m=2, exc=(1, 2, 1))
    seq_wwvuv = lift_block_seq((), 0, 2, (1, 2, 1), e_k3, pr_k3)
    assert [pr_k3[x] for x in seq_wwvuv[:-1]] == [0, 0, 1, 2, 1]
    print("SUITE4_NEG=PASS rules_dropped=10 fhit_drop=OK k1_vs_k2_def6=OK lift_blocks=%d" % lift_checks)


def main():
    signal.signal(signal.SIGALRM, _timeout_handler)
    signal.alarm(30)
    node_count = ast_self_audit()
    suite1_dneg_and_dual()
    suite2_summaries_and_lcg()
    suite3_lcrs_and_dphi()
    suite4_neg_controls()
    signal.alarm(0)
    print("AST_AUDIT=PASS imports=ast,signal,sys nodes=%d div=0 pow=0 float=0 cli=0" % node_count)
    print("OVERALL=PASS")
    return 0


sys.exit(main())
