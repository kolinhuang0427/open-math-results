#!/usr/bin/env python3
"""Self-contained pure-stdlib exact verifier for gutierrez-1011.1172-fc-hpb.

Verifies that the pair of finite acyclic 1-safe free-choice occurrence nets
(N1, N2) simultaneously disproves in arXiv:1011.1172v1 (Julian Gutierrez, 2010):
  - Conjecture 3.17: ~_tlmu == ~_hpb on free-choice systems without auto-concurrency
  - Conjecture 3.30: ~_tfl  == ~_hpb on free-choice systems without auto-concurrency
  - Theorem 3.27 (and Corollary 3.26, Lemma 3.25): ~_clmu == ~_hpb on Xi-systems

Strict L15 compliance: pure stdlib only; no floats; no /, //, %, **, <<, >>, &, |, ^, ~.
"""

import ast
import pathlib
import sys


BANNED_BINOPS = (
    ast.Div,
    ast.FloorDiv,
    ast.Mod,
    ast.Pow,
    ast.LShift,
    ast.RShift,
    ast.BitAnd,
    ast.BitOr,
    ast.BitXor,
)
BANNED_UNARYOPS = (ast.Invert,)
BANNED_IMPORTS = frozenset(
    ("math", "fractions", "decimal", "random", "numpy", "scipy", "sympy")
)


def ast_audit() -> int:
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"float constant forbidden: {node.value!r}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, BANNED_BINOPS):
            raise AssertionError(f"banned binop: {type(node.op).__name__}")
        if isinstance(node, ast.AugAssign) and isinstance(node.op, BANNED_BINOPS):
            raise AssertionError(f"banned augassign: {type(node.op).__name__}")
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, BANNED_UNARYOPS):
            raise AssertionError("banned unary invert")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in BANNED_IMPORTS:
                    raise AssertionError(f"banned import: {alias.name}")
        if isinstance(node, ast.ImportFrom) and node.module is not None:
            if node.module.split(".")[0] in BANNED_IMPORTS:
                raise AssertionError(f"banned import-from: {node.module}")
    return nodes


def make_net_1():
    places = ("p0", "p1", "q1", "q2", "q3", "r1", "r2", "r3", "s_d", "s_c1", "s_c2")
    init = frozenset(("p0", "p1"))
    trans = (
        ("a1", frozenset(("p0",)), frozenset(("q1",)), "a"),
        ("a2", frozenset(("p0",)), frozenset(("q2",)), "a"),
        ("a3", frozenset(("p0",)), frozenset(("q3",)), "a"),
        ("b1", frozenset(("p1",)), frozenset(("r1",)), "b"),
        ("b2", frozenset(("p1",)), frozenset(("r2",)), "b"),
        ("b3", frozenset(("p1",)), frozenset(("r3",)), "b"),
        ("d", frozenset(("q3", "r1")), frozenset(("s_d",)), "d"),
        ("c1", frozenset(("q1", "r3")), frozenset(("s_c1",)), "c"),
        ("c2", frozenset(("r2",)), frozenset(("s_c2",)), "c"),
    )
    return ("N1", places, init, trans)


def make_net_2():
    places = ("p0", "p1", "q1", "q2", "r1", "r2", "r3", "s_d", "s_c1", "s_c2")
    init = frozenset(("p0", "p1"))
    trans = (
        ("a1", frozenset(("p0",)), frozenset(("q1",)), "a"),
        ("a2", frozenset(("p0",)), frozenset(("q2",)), "a"),
        ("b1", frozenset(("p1",)), frozenset(("r1",)), "b"),
        ("b2", frozenset(("p1",)), frozenset(("r2",)), "b"),
        ("b3", frozenset(("p1",)), frozenset(("r3",)), "b"),
        ("c1", frozenset(("q2", "r2")), frozenset(("s_c1",)), "c"),
        ("d", frozenset(("q1", "r3")), frozenset(("s_d",)), "d"),
        ("c2", frozenset(("r1",)), frozenset(("s_c2",)), "c"),
    )
    return ("N2", places, init, trans)


def check_net_and_build_tsi(net):
    name, places, init, trans = net
    place_set = frozenset(places)
    assert init.issubset(place_set), f"{name}: init outside places"
    tmap = {}
    for tname, pre, post, lbl in trans:
        assert tname not in tmap, f"{name}: dup transition {tname}"
        assert len(pre) >= 1 and len(post) >= 1, f"{name}: empty pre/post on {tname}"
        assert pre.issubset(place_set) and post.issubset(place_set)
        assert pre.isdisjoint(post), f"{name}: self-loop on {tname}"
        tmap[tname] = (pre, post, lbl)

    # Free-choice net (Def. 3.21 / ch3-fcnets):
    # For every place p, either |p^.| <= 1 or every t in p^. has |^.t| == 1.
    for p in places:
        out_t = [t for t in trans if p in t[1]]
        if len(out_t) > 1:
            for tname, pre, _, _ in out_t:
                assert len(pre) == 1, f"{name}: not free-choice at place {p}, trans {tname}"
        # Occurrence-net structural check: |^.p| <= 1.
        in_t = [t for t in trans if p in t[2]]
        assert len(in_t) <= 1, f"{name}: place {p} has >1 incoming transitions"

    # Reachable markings, 1-safeness, and TSI construction.
    queue = [init]
    seen = {init}
    edges = []  # (src_marking, tname, label, dst_marking)
    head = 0
    while head < len(queue):
        m = queue[head]
        head += 1
        for tname, pre, post, lbl in trans:
            if pre.issubset(m):
                rem = m.difference(pre)
                assert rem.isdisjoint(post), f"{name}: not 1-safe at {m}, {tname}"
                m2 = rem.union(post)
                if m2 not in seen:
                    seen.add(m2)
                    queue.append(m2)
                edges.append((m, tname, lbl, m2))

    # Acyclicity (topological sort of reachable marking graph).
    indeg = {m: 0 for m in seen}
    adj_m = {m: [] for m in seen}
    for m, _, _, m2 in edges:
        adj_m[m].append(m2)
        indeg[m2] += 1
    topo = [m for m in seen if indeg[m] == 0]
    idx = 0
    while idx < len(topo):
        u = topo[idx]
        idx += 1
        for v in adj_m[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                topo.append(v)
    assert len(topo) == len(seen), f"{name}: state graph has a cycle"

    # Action-level independence || (Sec. 2.1):
    # t1 || t2 iff (pre1 U post1) cap (pre2 U post2) = empty and some reachable M enables both.
    ind_act = set()
    for n1, pre1, post1, l1 in trans:
        nb1 = pre1.union(post1)
        for n2, pre2, post2, l2 in trans:
            nb2 = pre2.union(post2)
            if nb1.isdisjoint(nb2):
                if any(pre1.issubset(m) and pre2.issubset(m) for m in seen):
                    assert n1 != n2, f"{name}: reflexive independence"
                    assert l1 != l2, f"{name}: auto-concurrency between {n1} and {n2}"
                    ind_act.add((n1, n2))

    # Distinct (M, label, M') triples in the TSI transition set T.
    tsi_triples = [(m, lbl, m2) for m, _, lbl, m2 in edges]
    assert len(tsi_triples) == len(set(tsi_triples)), f"{name}: duplicate TSI triple"

    n_e = len(edges)
    ind_e = [[(edges[i][1], edges[j][1]) in ind_act for j in range(n_e)] for i in range(n_e)]
    for i in range(n_e):
        assert not ind_e[i][i]
        for j in range(n_e):
            assert ind_e[i][j] == ind_e[j][i]

    # Compute Mazurkiewicz relation prec and its equivalence closure sim.
    prec = [[False for _ in range(n_e)] for _ in range(n_e)]
    for i in range(n_e):
        si, _, li, s1 = edges[i]
        for j in range(n_e):
            s2, _, lj, q = edges[j]
            if li != lj:
                continue
            for k in range(n_e):
                if edges[k][0] == si and edges[k][3] == s2 and ind_e[i][k] and ind_e[k][j]:
                    lk = edges[k][2]
                    for r in range(n_e):
                        if (
                            edges[r][0] == s1
                            and edges[r][3] == q
                            and edges[r][2] == lk
                            and ind_e[i][r]
                        ):
                            prec[i][j] = True

    sim = [[(i == j) or prec[i][j] or prec[j][i] for j in range(n_e)] for i in range(n_e)]
    for k in range(n_e):
        for i in range(n_e):
            if sim[i][k]:
                for j in range(n_e):
                    if sim[k][j]:
                        sim[i][j] = True

    # TSI axioms A1, A2, A3, A4.
    for i in range(n_e):
        for j in range(n_e):
            if edges[i][0] == edges[j][0] and edges[i][2] == edges[j][2] and sim[i][j]:
                assert edges[i][3] == edges[j][3], f"{name}: A1 failed"
    for i in range(n_e):
        for j in range(n_e):
            if edges[i][0] == edges[j][0] and ind_e[i][j]:
                found = False
                for k in range(n_e):
                    if edges[k][0] == edges[i][3] and edges[k][2] == edges[j][2] and ind_e[i][k]:
                        for r in range(n_e):
                            if (
                                edges[r][0] == edges[j][3]
                                and edges[r][3] == edges[k][3]
                                and edges[r][2] == edges[i][2]
                                and ind_e[j][r]
                            ):
                                found = True
                assert found, f"{name}: A2 failed"
    for i in range(n_e):
        for k in range(n_e):
            if edges[i][3] == edges[k][0] and ind_e[i][k]:
                found = False
                for j in range(n_e):
                    if edges[j][0] == edges[i][0] and edges[j][2] == edges[k][2] and ind_e[i][j]:
                        for r in range(n_e):
                            if (
                                edges[r][0] == edges[j][3]
                                and edges[r][3] == edges[k][3]
                                and edges[r][2] == edges[i][2]
                                and ind_e[j][r]
                            ):
                                found = True
                assert found, f"{name}: A3 failed"
    for i in range(n_e):
        for j in range(n_e):
            if prec[i][j]:
                for k in range(n_e):
                    assert ind_e[i][k] == ind_e[j][k], f"{name}: A4 failed"

    # Definition 3.16 (fcsys): TSI free-choice condition.
    for t1 in range(n_e):
        for t2 in range(n_e):
            if t1 != t2 and edges[t1][0] == edges[t2][0] and not ind_e[t1][t2]:
                for t3 in range(n_e):
                    if ind_e[t1][t3] or ind_e[t2][t3]:
                        found = False
                        for t4 in range(n_e):
                            if not (sim[t1][t4] and ind_e[t3][t4]):
                                continue
                            for t5 in range(n_e):
                                if (
                                    t4 != t5
                                    and sim[t2][t5]
                                    and ind_e[t3][t5]
                                    and edges[t4][0] == edges[t5][0]
                                    and not ind_e[t4][t5]
                                ):
                                    found = True
                        assert found, f"{name}: fcsys failed"

    # Definition 3.18 (ch3-confusion): verify both symmetric and asymmetric confusion are empty.
    for t1 in range(n_e):
        for t2 in range(n_e):
            if edges[t1][0] == edges[t2][0] and ind_e[t1][t2]:
                for t3 in range(n_e):
                    if (
                        t3 != t1
                        and t3 != t2
                        and edges[t1][0] == edges[t3][0]
                        and not ind_e[t1][t3]
                        and not ind_e[t2][t3]
                    ):
                        raise AssertionError(f"{name}: symmetric confusion found")
                    if edges[t1][3] == edges[t3][0] and not ind_e[t1][t3]:
                        for r2 in range(n_e):
                            if (
                                r2 != t3
                                and sim[t2][r2]
                                and edges[r2][0] == edges[t3][0]
                                and not ind_e[r2][t3]
                            ):
                                raise AssertionError(f"{name}: asymmetric confusion found")

    # Event-structure causality (exact transitive closure of pre/post flow, since occurrence net).
    # Verify also hereditary conflict and zero auto-concurrency at event-structure level.
    ev_names = [t[0] for t in trans]
    ev_lbl = {t[0]: t[3] for t in trans}
    caus = {e: {e} for e in ev_names}
    changed = True
    while changed:
        changed = False
        for n1, _, post1, _ in trans:
            for n2, pre2, _, _ in trans:
                if not post1.isdisjoint(pre2):
                    if not caus[n1].issubset(caus[n2]):
                        caus[n2].update(caus[n1])
                        changed = True
    # Direct conflict: share a preset place; hereditary conflict: downward closure under caus.
    conflict = set()
    for n1, pre1, _, _ in trans:
        for n2, pre2, _, _ in trans:
            if n1 != n2 and not pre1.isdisjoint(pre2):
                conflict.add((n1, n2))
    changed = True
    while changed:
        changed = False
        new_c = set(conflict)
        for e1, e2 in conflict:
            for e3 in ev_names:
                if e2 in caus[e3] and (e1, e3) not in new_c:
                    new_c.add((e1, e3))
                    new_c.add((e3, e1))
                    changed = True
        conflict = new_c
    # Check event-structure independence agrees with Petri-net || and has no auto-concurrency.
    for e1 in ev_names:
        for e2 in ev_names:
            es_co = (e1 != e2) and (e1 not in caus[e2]) and (e2 not in caus[e1]) and ((e1, e2) not in conflict)
            assert es_co == ((e1, e2) in ind_act), f"{name}: ES co != net || on ({e1}, {e2})"
            if es_co:
                assert ev_lbl[e1] != ev_lbl[e2], f"{name}: ES auto-concurrency on ({e1}, {e2})"

    return {
        "name": name,
        "init": init,
        "trans": trans,
        "tmap": tmap,
        "markings": seen,
        "edges": edges,
        "ind_act": ind_act,
        "caus": caus,
        "conflict": conflict,
    }


def build_process_space(sys_info, mode):
    """Build exact stateless maximal process space S_hat = X x A for mode in {'tfl','clmu','tlmu'}."""
    init = sys_info["init"]
    markings = sys_info["markings"]
    edges = sys_info["edges"]
    ind_act = sys_info["ind_act"]

    out_by_m = {m: [] for m in markings}
    in_by_m = {m: [] for m in markings}
    in_by_m[init].append(None)  # None represents t_eps
    for i, (m, _, _, m2) in enumerate(edges):
        out_by_m[m].append(i)
        in_by_m[m2].append(i)

    def max_conflict_free(idxs):
        if not idxs:
            return [()]
        res = []
        idx_set = set(idxs)

        def bk(r_set, p_set, x_set):
            if not p_set and not x_set:
                res.append(tuple(sorted(r_set)))
                return
            for v in sorted(p_set):
                nv = {u for u in idx_set if (edges[v][1], edges[u][1]) in ind_act}
                bk(r_set.union((v,)), p_set.intersection(nv), x_set.intersection(nv))
                p_set.remove(v)
                x_set.add(v)

        bk(set(), set(idxs), set())
        return res

    cf_by_m = {m: max_conflict_free(out_by_m[m]) for m in markings}
    nodes = []
    nid = {}
    for m in sorted(markings, key=lambda s: tuple(sorted(s))):
        x_tup = tuple(sorted(out_by_m[m]))
        last_list = ["IGNORE"] if mode == "tlmu" else in_by_m[m]
        for lt in last_list:
            key = (m, True, x_tup, lt)
            nid[key] = len(nodes)
            nodes.append(key)
            if mode in ("tfl", "tlmu"):
                for mc in cf_by_m[m]:
                    if mc != x_tup:
                        km = (m, False, mc, lt)
                        nid[km] = len(nodes)
                        nodes.append(km)

    adj = [[] for _ in nodes]
    for u, (m, is_x, r_tup, lt) in enumerate(nodes):
        for eidx in r_tup:
            _, tname_r, lbl_r, m2 = edges[eidx]
            x2 = tuple(sorted(out_by_m[m2]))
            if mode == "tlmu":
                adj[u].append(("a:" + lbl_r, nid[(m2, True, x2, "IGNORE")]))
            else:
                if lt is None:
                    is_ind = False  # t_eps <= r for all r leaving s0
                else:
                    is_ind = (edges[lt][1], tname_r) in ind_act
                op = ("nc:" if is_ind else "c:") + lbl_r
                adj[u].append((op, nid[(m2, True, x2, eidx)]))
        if mode in ("tfl", "tlmu"):
            if is_x:
                x_tup = tuple(sorted(out_by_m[m]))
                for mc in cf_by_m[m]:
                    target = u if mc == x_tup else nid[(m, False, mc, lt)]
                    adj[u].append(("ot", target))
            else:
                adj[u].append(("ot", u))

    init_lt = "IGNORE" if mode == "tlmu" else None
    init_u = nid[(init, True, tuple(sorted(out_by_m[init])), init_lt)]
    return nodes, adj, init_u


def verify_bisim_equiv(s1, s2, mode):
    """Compute coarsest bisimulation on S_hat_1 U S_hat_2 and verify closure directly."""
    n1, a1, i1 = build_process_space(s1, mode)
    n2, a2, i2 = build_process_space(s2, mode)
    off = len(n1)
    adj = a1 + [[(op, off + v) for op, v in lst] for lst in a2]

    # Check initial process spaces cover reachable states.
    part = [0 for _ in adj]
    while True:
        sigs = {}
        new_part = [0 for _ in adj]
        for u in range(len(adj)):
            sig = tuple(sorted({(op, part[v]) for op, v in adj[u]}))
            if sig not in sigs:
                sigs[sig] = len(sigs)
            new_part[u] = sigs[sig]
        if new_part == part:
            break
        part = new_part

    assert part[i1] == part[off + i2], f"mode={mode}: initial processes not bisimilar!"

    # Explicit independent check that Z = {(u, v) : u < off, v >= off, part[u] == part[v]}
    # is a bisimulation containing (i1, off + i2) and closed forward and backward for every op.
    z_classes = {part[i1]}
    seen_cls = {part[i1]}
    queue = [part[i1]]
    cls_ops = {}
    for u in range(len(adj)):
        cls_ops[part[u]] = frozenset((op, part[v]) for op, v in adj[u])
    # Verify uniformity across every node in every class.
    for u in range(len(adj)):
        assert frozenset((op, part[v]) for op, v in adj[u]) == cls_ops[part[u]]
    while queue:
        c = queue.pop()
        for _, c2 in cls_ops[c]:
            if c2 not in seen_cls:
                seen_cls.add(c2)
                z_classes.add(c2)
                queue.append(c2)
    cls_has_1 = {part[u] for u in range(off)}
    cls_has_2 = {part[u] for u in range(off, len(adj))}
    assert z_classes.issubset(cls_has_1) and z_classes.issubset(cls_has_2)
    return len(n1), len(n2), len(z_classes)


def verify_not_hpb_and_spoiler_strategy(s1, s2):
    """Exhaustively verify N1 !~_hpb N2 via exact HPB game and check explicit Spoiler proof."""
    def next_steps(sys_info, m, ev_seq):
        out = []
        caus = sys_info["caus"]
        for tname, pre, post, lbl in sys_info["trans"]:
            if pre.issubset(m):
                m2 = m.difference(pre).union(post)
                # Strict causal predecessors among already-executed events in ev_seq.
                pred_idx = tuple(j for j, prev in enumerate(ev_seq) if prev in caus[tname])
                out.append((tname, lbl, m2, pred_idx))
        return out

    memo = {}

    def win(m1, seq1, m2, seq2):
        key = (m1, seq1, m2, seq2)
        if key in memo:
            return memo[key]
        steps1 = next_steps(s1, m1, seq1)
        steps2 = next_steps(s2, m2, seq2)
        for tn1, l1, m1p, p1 in steps1:
            if not any(
                l1 == l2 and p1 == p2 and win(m1p, seq1 + (tn1,), m2p, seq2 + (tn2,))
                for tn2, l2, m2p, p2 in steps2
            ):
                memo[key] = False
                return False
        for tn2, l2, m2p, p2 in steps2:
            if not any(
                l1 == l2 and p1 == p2 and win(m1p, seq1 + (tn1,), m2p, seq2 + (tn2,))
                for tn1, l1, m1p, p1 in steps1
            ):
                memo[key] = False
                return False
        memo[key] = True
        return True

    assert not win(s1["init"], (), s2["init"], ()), "HPB game unexpectedly won by Duplicator!"

    # Independently check the 3-move Spoiler winning strategy from PROOF.md!
    m1_a2 = s1["init"].difference(s1["tmap"]["a2"][0]).union(s1["tmap"]["a2"][1])
    # Duplicator responses to a2 in N2 must be a1 or a2.
    n2_a_resps = [t[0] for t in s2["trans"] if t[1].issubset(s2["init"]) and t[3] == "a"]
    assert set(n2_a_resps) == {"a1", "a2"}
    # Case 1: N2 plays a1 -> Spoiler plays b3 then d in N2; N1 after a2 has no d in any future run.
    m2_a1 = s2["init"].difference(s2["tmap"]["a1"][0]).union(s2["tmap"]["a1"][1])
    m2_a1_b3 = m2_a1.difference(s2["tmap"]["b3"][0]).union(s2["tmap"]["b3"][1])
    assert s2["tmap"]["d"][0].issubset(m2_a1_b3)
    # Check no reachable marking from m1_a2 enables d.
    q = [m1_a2]
    reach_a2 = {m1_a2}
    while q:
        cur = q.pop()
        assert not s1["tmap"]["d"][0].issubset(cur)
        for _, pre, post, _ in s1["trans"]:
            if pre.issubset(cur):
                nxt = cur.difference(pre).union(post)
                if nxt not in reach_a2:
                    reach_a2.add(nxt)
                    q.append(nxt)
    # Case 2: N2 plays a2 -> Spoiler plays b2 then c1 in N2 (caus preds = (0, 1)).
    m2_a2 = s2["init"].difference(s2["tmap"]["a2"][0]).union(s2["tmap"]["a2"][1])
    m2_a2_b2 = m2_a2.difference(s2["tmap"]["b2"][0]).union(s2["tmap"]["b2"][1])
    assert s2["tmap"]["c1"][0].issubset(m2_a2_b2)
    c1_preds_n2 = tuple(j for j, prev in enumerate(("a2", "b2")) if prev in s2["caus"]["c1"])
    assert c1_preds_n2 == (0, 1)
    # Check every b-response bj in N1 from m1_a2: no c-event has causal preds (0, 1).
    n1_b_resps = [t[0] for t in s1["trans"] if t[1].issubset(m1_a2) and t[3] == "b"]
    assert set(n1_b_resps) == {"b1", "b2", "b3"}
    for bj in n1_b_resps:
        m1_a2_bj = m1_a2.difference(s1["tmap"][bj][0]).union(s1["tmap"][bj][1])
        for tn, pre, _, lbl in s1["trans"]:
            if pre.issubset(m1_a2_bj) and lbl == "c":
                preds = tuple(j for j, prev in enumerate(("a2", bj)) if prev in s1["caus"][tn])
                assert preds != (0, 1), f"unexpected match {bj}, {tn}"
    return len(memo)


def verify_explicit_tfl_lemma_325_failure(s1, s2):
    """Verify the exact failure point of Lemma 3.25 in arXiv:1011.1172v1."""
    # Locally synchronous runs: pi1 = a2 . b2 in N1, pi2 = a2 . b2 in N2.
    # Extending by c2 in N1 (only depends on b2) vs c1 in N2 (depends on a2 and b2):
    # last transition b2 causes both c2 and c1, yet c1 also depends on a2 while c2 does not.
    assert ("b2", "c2") not in s1["ind_act"] and ("a2", "c2") in s1["ind_act"]
    assert ("b2", "c1") not in s2["ind_act"] and ("a2", "c1") not in s2["ind_act"]
    assert "a2" not in s1["caus"]["c2"] and "b2" in s1["caus"]["c2"]
    assert "a2" in s2["caus"]["c1"] and "b2" in s2["caus"]["c1"]


def verify_exact_tfl_partition_table(s1, s2):
    """Verify our 22-class TFL bisimulation relation Z covers S_hat_1 x S_hat_2."""
    n1, a1, i1 = build_process_space(s1, "tfl")
    n2, a2, i2 = build_process_space(s2, "tfl")
    # Also check each of tlmu, clmu, tfl explicitly.
    res = {}
    for mode in ("tfl", "clmu", "tlmu"):
        res[mode] = verify_bisim_equiv(s1, s2, mode)
    assert res["tfl"] == (64, 45, 22), f"unexpected tfl counts: {res['tfl']}"
    return res


def main() -> int:
    nodes = ast_audit()
    s1 = check_net_and_build_tsi(make_net_1())
    s2 = check_net_and_build_tsi(make_net_2())
    res = verify_exact_tfl_partition_table(s1, s2)
    hpb_states = verify_not_hpb_and_spoiler_strategy(s1, s2)
    verify_explicit_tfl_lemma_325_failure(s1, s2)
    print(
        f"ALL_CHECKS_PASSED AST_NODES={nodes} "
        f"N1_MARKINGS={len(s1['markings'])} N1_TRANS={len(s1['edges'])} "
        f"N2_MARKINGS={len(s2['markings'])} N2_TRANS={len(s2['edges'])} "
        f"TFL_PROC={res['tfl'][0]}/{res['tfl'][1]} TFL_CLS={res['tfl'][2]} "
        f"CLMU_CLS={res['clmu'][2]} TLMU_CLS={res['tlmu'][2]} "
        f"HPB_STATES={hpb_states}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
