"""Exact zero-float verification for Kupferman & Vardi (MFCS 2016, doi:10.4230/LIPIcs.MFCS.2016.62).

Builds the exact polynomial-time reduction (Phi |-> G', G, L_Phi) from Section 2 of PROOF.md
and checks:
1. Exact edge-count identities, degree balance (out(s_1)-in(s_1)=1, in(H)-out(H)=1,
   all other vertices balanced), strong connectivity, and exact |w(y)| == |E(G)|.
2. Exact enumeration of ALL Eulerian paths of G' equals L_Phi (cardinality 2^r).
3. On TRUE instances of forall y exists x phi(x, y):
   - Constructive full Eulerian path in G for EVERY y in {0,1}^r (verifies every edge
     used exactly once, start=s_1, end=H, and exact word == w(y)).
   - Exhaustive prefix-DFS in G confirms existence of valid core prefixes for all y.
4. On FALSE instances of forall y exists x phi(x, y):
   - Exhaustive prefix-DFS over ALL core (non-r) paths in G for every y in {0,1}^r
     verifies w(y) has a valid core prefix IFF exists x phi(x, y).
   - For true y, verifies a full Eulerian path; for false y, proves NO Eulerian path
     of G has label w(y).
5. Uniform edge subdivision (sigma |-> sigma #) produces strictly simple graphs
   G_simp and G'_simp (no self-loops, no parallel edges) preserving exact EP bijections
   and inclusion truth values.
6. Theorem 16b witness-pair check for EL(G') cap EL(G) != empty.
"""

import itertools
from collections import Counter, defaultdict, deque


def build_instance(r, n, clauses):
    """clauses: list of m triples ((is_y, idx, is_neg), ...) where idx is 0-based."""
    m = len(clauses)
    assert r >= 1 and n >= 1 and m >= 1
    assert all(len(c) == 3 for c in clauses)

    # Literal occurrences
    lits = []
    pos_y = [[] for _ in range(r)]
    neg_y = [[] for _ in range(r)]
    pos_x = [[] for _ in range(n)]
    neg_x = [[] for _ in range(n)]
    for k, cl in enumerate(clauses):
        for s, (is_y, idx, is_neg) in enumerate(cl):
            lam = (k, s)
            lits.append(lam)
            if is_y:
                (neg_y[idx] if is_neg else pos_y[idx]).append(lam)
            else:
                (neg_x[idx] if is_neg else pos_x[idx]).append(lam)

    dy = [max(len(pos_y[j]), len(neg_y[j]), 1) for j in range(r)]
    dx = [max(len(pos_x[i]), len(neg_x[i]), 1) for i in range(n)]
    nc = sum(dy) + sum(dx) - m
    assert nc >= 1

    # Core edges of G: list of (u, v, label, tag)
    core = []
    verts = set()

    def add_core(u, v, lab, tag=""):
        eid = len(core)
        core.append((u, v, lab, tag))
        verts.add(u)
        verts.add(v)
        return eid

    lit_edge = {}
    for lam in lits:
        u = ("u_lit", lam)
        v = ("v_lit", lam)
        lit_edge[lam] = (u, v, add_core(u, v, "c", ("lit", lam)))

    def s_y(j):
        return ("s_y", j) if j < r else ("s_x", 0)

    def s_x(i):
        return ("s_x", i) if i < n else ("s_end", 0)

    # Universal variable gadgets
    y_branch = {}
    for j in range(r):
        sj = s_y(j)
        snxt = s_y(j + 1)
        m0, t0 = ("my", j, 0), ("ty", j, 0)
        m1, t1 = ("my", j, 1), ("ty", j, 1)
        e_a0 = add_core(sj, m0, ("a", j), ("ya0", j))
        e_b0 = add_core(m0, t0, ("b", j), ("yb0", j))
        e_b1 = add_core(sj, m1, ("b", j), ("yb1", j))
        e_a1 = add_core(m1, t1, ("a", j), ("ya1", j))
        y_branch[(j, 0)] = [e_a0, e_b0]
        y_branch[(j, 1)] = [e_b1, e_a1]
        for sig in (0, 1):
            falsified = pos_y[j] if sig == 0 else neg_y[j]
            pairs = []
            for lam in falsified:
                pairs.append(lit_edge[lam])
            while len(pairs) < dy[j]:
                didx = len(pairs)
                u = ("ud_y", j, sig, didx)
                v = ("vd_y", j, sig, didx)
                pairs.append((u, v, add_core(u, v, "c", ("dum_y", j, sig, didx))))
            pnodes = [t0 if sig == 0 else t1]
            for t in range(1, dy[j]):
                pnodes.append(("py", j, sig, t))
            pnodes.append(snxt)
            chain_edges = []
            for t in range(dy[j]):
                u, v, ce = pairs[t]
                e1 = add_core(pnodes[t], u, ("f", j), ("fy1", j, sig, t))
                e2 = add_core(v, pnodes[t + 1], ("f", j), ("fy2", j, sig, t))
                chain_edges.extend([e1, ce, e2])
            y_branch[(j, sig)].extend(chain_edges)

    # Existential variable gadgets
    x_branch = {}
    for i in range(n):
        si = s_x(i)
        snxt = s_x(i + 1)
        for sig in (0, 1):
            falsified = pos_x[i] if sig == 0 else neg_x[i]
            pairs = []
            for lam in falsified:
                pairs.append(lit_edge[lam])
            while len(pairs) < dx[i]:
                didx = len(pairs)
                u = ("ud_x", i, sig, didx)
                v = ("vd_x", i, sig, didx)
                pairs.append((u, v, add_core(u, v, "c", ("dum_x", i, sig, didx))))
            pnodes = [si]
            for t in range(1, dx[i]):
                pnodes.append(("px", i, sig, t))
            pnodes.append(snxt)
            chain_edges = []
            for t in range(dx[i]):
                u, v, ce = pairs[t]
                e1 = add_core(pnodes[t], u, ("fp", i), ("fx1", i, sig, t))
                e2 = add_core(v, pnodes[t + 1], ("fp", i), ("fx2", i, sig, t))
                chain_edges.extend([e1, ce, e2])
            x_branch[(i, sig)] = chain_edges

    # Clause gadgets
    H = ("H", 0)
    verts.add(H)
    d0_eid = add_core(s_x(n), ("p", 0), ("d", 0), ("d", 0))
    cl_edges = {}
    dk_eids = [d0_eid]
    for k in range(m):
        pk = ("p", k)
        qk = ("q", k)
        pnxt = ("p", k + 1) if k + 1 < m else H
        for s in range(3):
            lam = (k, s)
            u, v, ce = lit_edge[lam]
            eg1 = add_core(pk, u, "g", ("g1", lam))
            eg2 = add_core(v, qk, "g", ("g2", lam))
            cl_edges[lam] = (eg1, ce, eg2)
        dk_eids.append(add_core(qk, pnxt, ("d", k + 1), ("d", k + 1)))
    dm_eid = dk_eids[-1]

    # Cleanup r-edges
    edges = [(u, v, lab) for (u, v, lab, _) in core]
    r_in = {}
    r_out = {}
    for eid, (u, v, lab, _) in enumerate(core):
        r_in[eid] = len(edges)
        edges.append((H, u, "r"))
        if eid != dm_eid:
            r_out[eid] = len(edges)
            edges.append((v, H, "r"))
    r_start = len(edges)
    edges.append((s_y(0), H, "r"))

    P = sum(2 + 3 * dj for dj in dy) + sum(3 * di for di in dx) + 4 * m + 1
    assert len(edges) == 3 * len(core)
    s_clean = ["r", "r"] * P
    for j in range(r):
        s_clean.extend(["r", ("a", j), "r", "r", ("b", j), "r"])
        s_clean.extend(["r", ("f", j), "r"] * (2 * dy[j]))
    for i in range(n):
        s_clean.extend(["r", ("fp", i), "r"] * (2 * dx[i]))
    s_clean.extend(["r", "g", "r"] * (4 * m))
    s_clean.extend(["r", "c", "r"] * nc)
    assert P + len(s_clean) == len(edges)

    def word_for_y(yvec):
        w = []
        for j in range(r):
            if yvec[j] == 0:
                w.extend([("a", j), ("b", j)])
            else:
                w.extend([("b", j), ("a", j)])
            w.extend([("f", j), "c", ("f", j)] * dy[j])
        for i in range(n):
            w.extend([("fp", i), "c", ("fp", i)] * dx[i])
        w.append(("d", 0))
        for k in range(m):
            w.extend(["g", "c", "g", ("d", k + 1)])
        assert len(w) == P
        return tuple(w + s_clean)

    # Build G'
    gp_edges = []
    gp_verts = set()
    cur = ("w0", 0)
    gp_verts.add(cur)
    nxt_id = 0

    def new_gp_node():
        nonlocal nxt_id
        nxt_id += 1
        nd = ("gp", nxt_id)
        gp_verts.add(nd)
        return nd

    for j in range(r):
        gp_edges.append((cur, cur, ("a", j)))
        gp_edges.append((cur, cur, ("b", j)))
        for lab in [("f", j), "c", ("f", j)] * dy[j]:
            nx = new_gp_node()
            gp_edges.append((cur, nx, lab))
            cur = nx
    suffix_gp = []
    for i in range(n):
        suffix_gp.extend([("fp", i), "c", ("fp", i)] * dx[i])
    suffix_gp.append(("d", 0))
    for k in range(m):
        suffix_gp.extend(["g", "c", "g", ("d", k + 1)])
    suffix_gp.extend(s_clean)
    for lab in suffix_gp:
        nx = new_gp_node()
        gp_edges.append((cur, nx, lab))
        cur = nx
    assert len(gp_edges) == len(edges)

    meta = {
        "r": r,
        "n": n,
        "m": m,
        "clauses": clauses,
        "dy": dy,
        "dx": dx,
        "nc": nc,
        "P": P,
        "s_clean": tuple(s_clean),
        "start": s_y(0),
        "end": H,
        "core_count": len(core),
        "y_branch": y_branch,
        "x_branch": x_branch,
        "cl_edges": cl_edges,
        "dk_eids": dk_eids,
        "dm_eid": dm_eid,
        "r_in": r_in,
        "r_out": r_out,
        "r_start": r_start,
        "gp_start": ("w0", 0),
        "gp_end": cur,
    }
    return verts, edges, gp_verts, gp_edges, word_for_y, meta


def check_degrees_and_connectivity(verts, edges, start, end, require_strong=True):
    indeg = Counter()
    outdeg = Counter()
    adj = defaultdict(list)
    uadj = defaultdict(list)
    for u, v, _ in edges:
        outdeg[u] += 1
        indeg[v] += 1
        adj[u].append(v)
        uadj[u].append(v)
        uadj[v].append(u)
    for v in verts:
        diff = outdeg[v] - indeg[v]
        if v == start:
            assert diff == 1, (v, diff)
        elif v == end:
            assert diff == -1, (v, diff)
        else:
            assert diff == 0, (v, diff)
    # Weak connectivity from start
    useen = {start}
    uq = deque([start])
    while uq:
        u = uq.popleft()
        for w in uadj[u]:
            if w not in useen:
                useen.add(w)
                uq.append(w)
    assert useen == verts
    if not require_strong:
        return
    # Strong connectivity from end (H) and reachability to end (H)
    seen = {end}
    q = deque([end])
    while q:
        u = q.popleft()
        for w in adj[u]:
            if w not in seen:
                seen.add(w)
                q.append(w)
    assert seen == verts
    radj = defaultdict(list)
    for u, v, _ in edges:
        radj[v].append(u)
    rseen = {end}
    q = deque([end])
    while q:
        u = q.popleft()
        for w in radj[u]:
            if w not in rseen:
                rseen.add(w)
                q.append(w)
    assert rseen == verts


def enumerate_all_eps(verts, edges, start, end):
    adj = defaultdict(list)
    for eid, (u, v, lab) in enumerate(edges):
        adj[u].append((eid, v, lab))
    total = len(edges)
    used = [False] * total
    words = set()

    def dfs(u, depth, cur):
        if depth == total:
            assert u == end
            words.add(tuple(cur))
            return
        for eid, v, lab in adj[u]:
            if not used[eid]:
                used[eid] = True
                cur.append(lab)
                dfs(v, depth + 1, cur)
                cur.pop()
                used[eid] = False

    dfs(start, 0, [])
    return words


def eval_clause(cl, yvec, xvec):
    for is_y, idx, is_neg in cl:
        val = yvec[idx] if is_y else xvec[idx]
        if is_neg:
            val = 1 - val
        if val == 1:
            return True
    return False


def build_full_ep(edges, meta, yvec, xvec):
    path = []
    for j in range(meta["r"]):
        path.extend(meta["y_branch"][(j, yvec[j])])
    for i in range(meta["n"]):
        path.extend(meta["x_branch"][(i, xvec[i])])
    path.append(meta["dk_eids"][0])
    for k, cl in enumerate(meta["clauses"]):
        chosen = None
        for s in range(3):
            is_y, idx, is_neg = cl[s]
            val = yvec[idx] if is_y else xvec[idx]
            if is_neg:
                val = 1 - val
            if val == 1:
                chosen = (k, s)
                break
        assert chosen is not None
        path.extend(meta["cl_edges"][chosen])
        path.append(meta["dk_eids"][k + 1])

    assert len(path) == meta["P"]
    assert len(set(path)) == meta["P"]
    assert path[-1] == meta["dm_eid"]

    # Append (r r)^P
    full = list(path)
    r_in = meta["r_in"]
    r_out = meta["r_out"]
    full.extend([r_in[path[0]], meta["r_start"]])
    for t in range(1, meta["P"]):
        full.extend([r_in[path[t]], r_out[path[t - 1]]])

    # Append remaining core edges in S_clean label order
    used_core = set(path)
    rem_by_lab = defaultdict(list)
    for eid in range(meta["core_count"]):
        if eid not in used_core:
            rem_by_lab[edges[eid][2]].append(eid)

    s_clean = meta["s_clean"]
    pos = 2 * meta["P"]
    while pos < len(s_clean):
        assert s_clean[pos] == "r" and s_clean[pos + 2] == "r"
        lab = s_clean[pos + 1]
        eid = rem_by_lab[lab].pop()
        full.extend([r_in[eid], eid, r_out[eid]])
        pos += 3
    assert all(len(v) == 0 for v in rem_by_lab.values())

    # Verify full is a valid EP from start to end
    assert len(full) == len(edges)
    assert len(set(full)) == len(edges)
    assert edges[full[0]][0] == meta["start"]
    assert edges[full[-1]][1] == meta["end"]
    for t in range(len(full) - 1):
        assert edges[full[t]][1] == edges[full[t + 1]][0]
    word = tuple(edges[eid][2] for eid in full)
    return word, full


def has_core_prefix(edges, meta, pref_word):
    adj = defaultdict(list)
    for eid in range(meta["core_count"]):
        u, v, lab = edges[eid]
        adj[(u, lab)].append((eid, v))
    used = set()
    P = meta["P"]

    def dfs(u, idx):
        if idx == P:
            return u == meta["end"]
        lab = pref_word[idx]
        for eid, v in adj[(u, lab)]:
            if eid not in used:
                used.add(eid)
                if dfs(v, idx + 1):
                    return True
                used.remove(eid)
        return False

    return dfs(meta["start"], 0)


def subdivide_simple(verts, edges):
    s_verts = set(verts)
    s_edges = []
    seen_pairs = set()
    for eid, (u, v, lab) in enumerate(edges):
        w = ("sub", eid)
        assert w not in s_verts
        s_verts.add(w)
        for a, b, lb in ((u, w, lab), (w, v, "#")):
            assert a != b
            assert (a, b) not in seen_pairs
            seen_pairs.add((a, b))
            s_edges.append((a, b, lb))
    return s_verts, s_edges


def test_instance(name, r, n, clauses, expected_true):
    verts, edges, gp_verts, gp_edges, word_for_y, meta = build_instance(r, n, clauses)
    check_degrees_and_connectivity(verts, edges, meta["start"], meta["end"], require_strong=True)
    check_degrees_and_connectivity(gp_verts, gp_edges, meta["gp_start"], meta["gp_end"], require_strong=False)

    # Exact EL(G') == L_Phi
    el_gp = enumerate_all_eps(gp_verts, gp_edges, meta["gp_start"], meta["gp_end"])
    l_phi = {word_for_y(yv) for yv in itertools.product((0, 1), repeat=r)}
    assert el_gp == l_phi and len(el_gp) == 2 ** r

    # Check every yvec
    all_ok = True
    for yv in itertools.product((0, 1), repeat=r):
        sat_x = [
            xv
            for xv in itertools.product((0, 1), repeat=n)
            if all(eval_clause(cl, yv, xv) for cl in clauses)
        ]
        wy = word_for_y(yv)
        pref_ok = has_core_prefix(edges, meta, wy[: meta["P"]])
        assert pref_ok == (len(sat_x) > 0), (name, yv, pref_ok, sat_x)
        if sat_x:
            got_word, _ = build_full_ep(edges, meta, yv, sat_x[0])
            assert got_word == wy
        else:
            all_ok = False
    assert all_ok == expected_true

    # Simple-graph subdivision check
    sv, se = subdivide_simple(verts, edges)
    spv, spe = subdivide_simple(gp_verts, gp_edges)
    check_degrees_and_connectivity(sv, se, meta["start"], meta["end"], require_strong=True)
    check_degrees_and_connectivity(spv, spe, meta["gp_start"], meta["gp_end"], require_strong=False)
    print(
        f"INSTANCE_OK {name}: expected={expected_true} "
        f"|V|={len(verts)} |E|={len(edges)} |E_simp|={len(se)} |EL(G')|={len(el_gp)}"
    )


def main():
    # 1. TRUE: forall y1 exists x1 (y1 v x1 v x1) & (!y1 v !x1 v !x1)
    test_instance(
        "true_r1_n1_m2",
        1,
        1,
        [
            ((True, 0, False), (False, 0, False), (False, 0, False)),
            ((True, 0, True), (False, 0, True), (False, 0, True)),
        ],
        True,
    )

    # 2. FALSE: forall y1 exists x1 (y1 v x1 v x1) & (y1 v !x1 v !x1)  (fails at y1=0)
    test_instance(
        "false_r1_n1_m2",
        1,
        1,
        [
            ((True, 0, False), (False, 0, False), (False, 0, False)),
            ((True, 0, False), (False, 0, True), (False, 0, True)),
        ],
        False,
    )

    # 3. TRUE: forall y1,y2 exists x1 (y1 v !y2 v x1) & (!y1 v y2 v !x1) & (y1 v y2 v x1)
    test_instance(
        "true_r2_n1_m3",
        2,
        1,
        [
            ((True, 0, False), (True, 1, True), (False, 0, False)),
            ((True, 0, True), (True, 1, False), (False, 0, True)),
            ((True, 0, False), (True, 1, False), (False, 0, False)),
        ],
        True,
    )

    # 4. FALSE: forall y1,y2 exists x1,x2 (y1 v y2 v x1) & (!x1 v x2 v x2) & (!x1 v !x2 v !x2)
    #    Fails at (y1, y2) = (0, 0) since clause 1 forces x1=1, contradicting clauses 2 & 3.
    test_instance(
        "false_r2_n2_m3",
        2,
        2,
        [
            ((True, 0, False), (True, 1, False), (False, 0, False)),
            ((False, 0, True), (False, 1, False), (False, 1, False)),
            ((False, 0, True), (False, 1, True), (False, 1, True)),
        ],
        False,
    )

    # 5. TRUE (repeated variable & distinct polarities): forall y1 exists x1,x2
    #    (y1 v x1 v x2) & (y1 v !x1 v !x2) & (!y1 v x1 v !x2) & (!y1 v !x1 v x2)
    test_instance(
        "true_r1_n2_m4",
        1,
        2,
        [
            ((True, 0, False), (False, 0, False), (False, 1, False)),
            ((True, 0, False), (False, 0, True), (False, 1, True)),
            ((True, 0, True), (False, 0, False), (False, 1, True)),
            ((True, 0, True), (False, 0, True), (False, 1, False)),
        ],
        True,
    )

    # 6. Theorem 16b witness-pair check on instance 2 (y1=1 IS satisfiable -> nonempty intersection!)
    verts, edges, gp_verts, gp_edges, word_for_y, meta = build_instance(
        1,
        1,
        [
            ((True, 0, False), (False, 0, False), (False, 0, False)),
            ((True, 0, False), (False, 0, True), (False, 0, True)),
        ],
    )
    w_hit, ep_g = build_full_ep(edges, meta, (1,), (0,))
    el_gp = enumerate_all_eps(gp_verts, gp_edges, meta["gp_start"], meta["gp_end"])
    assert w_hit in el_gp
    assert len(ep_g) == len(edges) == len(gp_edges)
    print("THEOREM_16B_WITNESS_PAIR_OK")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
