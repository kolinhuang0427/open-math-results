#!/usr/bin/env python3
"""Zero-float pure-integer verifier for the Eulerian tour proof-complexity lower bound
(disproving Open Problem 3 of Goos & Suomela, ToC 12(19), 2016, p. 29, both in the
Korman-Kutten-Peleg strong PLS model of Section 3.1, p. 8, AND in the LCP model of
Sections 2.1-2.2, pp. 5-6, Def. 2.2, for every constant local horizon r >= 0 and
every r = o(sqrt(n / log n))).

Checks:
1. AST purity (only imports ast, sys; no floats; only Add, Sub, Mult arithmetic; zero bit/div/mod/pow).
2. Undirected simple bipartite connected even-degree graph family G_m (n = 8m, 10m^2 edges, Delta = 4m):
   - Structural checks (simple, bipartite, all degrees even, connected) for m = 1, 2, 3, 4.
   - Exhaustive check over ALL 2^{m^2} x 2^{m^2} input pairs (x, y) for m = 1 (4 pairs) and m = 2 (256 pairs):
     exact component count = 1 + |{(i,j) : x_ij = y_ij = 1}|.
   - Fooling-set check for S = {(x, 1-x)} (size 2^{m^2}).
   - Cycle-attachment extension G_{m,t} (attaching C_t at w0_0) for (m, t) = (1, 3), (2, 4).
3. Directed simple bipartite graph family G_m^{dir} (fixed edge orientations, no antiparallel edges;
   n = 12m, 16m^2 edges, Delta = 6m):
   - Structural checks (simple even ignoring directions, balanced in-degree = out-degree, connected) for m = 1, 2, 3.
   - Exhaustive check over ALL 4 pairs (m = 1) and ALL 256 pairs (m = 2):
     exact component count = 1 + 2 * |{(i,j) : x_ij = y_ij = 1}|.
4. Layered relay-subdivision family G_m^{(r)} (defeating LCP with local horizon r for ALL r >= 1, m >= 1):
   - Replaces each of the 10 bipartite K_{m,m} edge families between L and R by 2r relay layers of size m
     routed via m_{tau, k, (i_enc + k * j_enc) mod m}, keeping n = (20r + 8)m, |M| = 20rm, Delta = 4m,
     exact bipartiteness, simplicity, even degrees, connectedness, and dist(L, R) = 2r + 1
     (with every node in L U V_1..V_r at distance >= r+1 from R and V_{r+1}..V_{2r} U R at distance >= r+1 from L).
   - Exhaustive checks over ALL pairs for (m=1, r=1), (m=2, r=1), (m=1, r=2); structural + all-0/all-1 checks
     for (m=3, r=1), (m=2, r=2), and cycle-attached (m=2, r=1, t=4).
5. Layered directed relay-subdivision family G_m^{dir,(r)} (defeating directed LCP with horizon r):
   - n = (32r + 12)m, |M| = 32rm, 16*(2r+1)*m^2 arcs, Delta = 6m, dist(L, R) = 2r + 1, zero antiparallel edges.
   - Exhaustive checks for (m=1, r=1), (m=2, r=1); structural + all-0/all-1 checks for (m=3, r=1), (m=2, r=2).
6. Exact integer proof-size bound checks:
   - KKP: 8m*(s+1) <= m^2 => (2^{s+1}-1)^{8m} < 2^{m^2};
   - LCP horizon r (undir): 20*r*m*(s+1) <= m^2 => (2^{s+1}-1)^{20*r*m} < 2^{m^2};
   - LCP horizon r (dir):   32*r*m*(s+1) <= m^2 => (2^{s+1}-1)^{32*r*m} < 2^{m^2}.
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    allowed_imports = {"ast", "sys"}
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    imports = []
    bad_bin = []
    bad_const = []
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
                if alias.name not in allowed_imports:
                    bad_bin.append(("import", alias.name))
        elif isinstance(node, ast.ImportFrom):
            imports.append(node.module)
            bad_bin.append(("importfrom", node.module))
        elif isinstance(node, ast.BinOp):
            if not isinstance(node.op, allowed_binops):
                bad_bin.append((node.lineno, type(node.op).__name__))
        elif isinstance(node, ast.AugAssign):
            if not isinstance(node.op, allowed_binops):
                bad_bin.append((node.lineno, "aug_" + type(node.op).__name__))
        elif isinstance(node, ast.UnaryOp):
            if not isinstance(node.op, (ast.Not, ast.USub)):
                bad_bin.append((node.lineno, "unary_" + type(node.op).__name__))
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                bad_const.append((node.lineno, node.value))
    assert not bad_bin, "bad_bin=" + str(bad_bin)
    assert not bad_const, "bad_const=" + str(bad_const)
    print("AST_SELF_AUDIT=PASS nodes=" + str(nodes) + " imports=" + str(sorted(imports)) + " bad=[]")


def next_pair(i, j, m):
    if j + 1 < m:
        return i, j + 1
    if i + 1 < m:
        return i + 1, 0
    return 0, 0


def mod_m(val, m):
    cur = val
    while cur >= m:
        cur = cur - m
    while cur < 0:
        cur = cur + m
    return cur


def pow2(k):
    val = 1
    for _ in range(k):
        val = val * 2
    return val


def int_pow(base, exp):
    val = 1
    for _ in range(exp):
        val = val * base
    return val


def is_even(n):
    cur = n
    while cur >= 2:
        cur = cur - 2
    return cur == 0


def canon_edge(u, v):
    if u < v:
        return (u, v)
    return (v, u)


def all_bit_vectors(k):
    vecs = [()]
    for _ in range(k):
        nxt = []
        for v in vecs:
            nxt.append(v + (0,))
            nxt.append(v + (1,))
        vecs = nxt
    return vecs


def bfs_min_dist(v_adj, src_set):
    dist = {}
    queue = []
    for s in src_set:
        dist[s] = 0
        queue.append(s)
    head = 0
    while head < len(queue):
        cur = queue[head]
        head = head + 1
        d = dist[cur]
        for nb in v_adj[cur]:
            if nb not in dist:
                dist[nb] = d + 1
                queue.append(nb)
    return dist


def count_collisions(xv, yv):
    c = 0
    for idx in range(len(xv)):
        if xv[idx] == 1 and yv[idx] == 1:
            c = c + 1
    return c


def build_undir_instance(m, x_vec, y_vec, cycle_t=0):
    edges = []
    pairs = []
    left = set()
    right = set()
    x = {}
    y = {}
    idx = 0
    for i in range(m):
        for j in range(m):
            x[(i, j)] = x_vec[idx]
            y[(i, j)] = y_vec[idx]
            idx = idx + 1

    for i in range(m):
        left.add(("u0", i))
        left.add(("u1", i))
        left.add(("w0", i))
        left.add(("w1", i))
    for j in range(m):
        right.add(("v0", j))
        right.add(("v1", j))
        right.add(("z0", j))
        right.add(("z1", j))

    for i in range(m):
        for j in range(m):
            u0, u1, w0, w1 = ("u0", i), ("u1", i), ("w0", i), ("w1", i)
            v0, v1, z0, z1 = ("v0", j), ("v1", j), ("z0", j), ("z1", j)
            ni, nj = next_pair(i, j, m)
            e1 = canon_edge(u0, v0)
            e2 = canon_edge(u0, v1)
            e3 = canon_edge(u1, v0)
            e4 = canon_edge(u1, v1)
            w2 = canon_edge(u1, z0)
            w3 = canon_edge(u1, z1)
            w6 = canon_edge(v1, w0)
            w7 = canon_edge(v1, w1)
            b36 = canon_edge(w0, z1)
            b72 = canon_edge(w1, ("z0", nj))
            w2_next = canon_edge(("u1", ni), ("z0", nj))

            for e in (e1, e2, e3, e4, w2, w3, w6, w7, b36, b72):
                edges.append(e)
                assert e[0] != e[1]
                in_lr = (e[0] in left and e[1] in right) or (e[0] in right and e[1] in left)
                assert in_lr

            pairs.append((u0, e1, e2))
            pairs.append((v0, e1, e3))
            pairs.append((w0, w6, b36))
            pairs.append((z1, w3, b36))
            pairs.append((w1, w7, b72))
            pairs.append((("z0", nj), b72, w2_next))

            if x[(i, j)] == 1:
                pairs.append((u1, w2, w3))
                pairs.append((u1, e3, e4))
            else:
                pairs.append((u1, w2, e3))
                pairs.append((u1, w3, e4))

            if y[(i, j)] == 1:
                pairs.append((v1, w6, w7))
                pairs.append((v1, e2, e4))
            else:
                pairs.append((v1, w6, e2))
                pairs.append((v1, w7, e4))

    if cycle_t > 0:
        assert cycle_t >= 3
        anchor = ("w0", 0)
        c_nodes = [anchor]
        for rr in range(1, cycle_t):
            c_nodes.append(("c", rr))
        c_edges = []
        for rr in range(cycle_t):
            nxt_r = rr + 1 if rr + 1 < cycle_t else 0
            ce = canon_edge(c_nodes[rr], c_nodes[nxt_r])
            c_edges.append(ce)
            edges.append(ce)
        old_p = (anchor, canon_edge(("v1", 0), anchor), canon_edge(anchor, ("z1", 0)))
        old_p2 = (anchor, canon_edge(anchor, ("z1", 0)), canon_edge(("v1", 0), anchor))
        new_pairs = []
        replaced = 0
        for p in pairs:
            if p == old_p or p == old_p2:
                replaced = replaced + 1
                new_pairs.append((anchor, canon_edge(("v1", 0), anchor), c_edges[0]))
                new_pairs.append((anchor, c_edges[cycle_t - 1], canon_edge(anchor, ("z1", 0))))
            else:
                new_pairs.append(p)
        assert replaced == 1
        pairs = new_pairs
        for rr in range(1, cycle_t):
            pairs.append((c_nodes[rr], c_edges[rr - 1], c_edges[rr]))

    return verify_undir_graph(edges, pairs)


def verify_undir_graph(edges, pairs):
    assert len(edges) == len(set(edges)), "duplicate edge"
    v_adj = {}
    for u, v in edges:
        if u not in v_adj:
            v_adj[u] = []
        if v not in v_adj:
            v_adj[v] = []
        v_adj[u].append(v)
        v_adj[v].append(u)
    max_deg = 0
    for v in v_adj:
        d = len(v_adj[v])
        assert is_even(d)
        if d > max_deg:
            max_deg = d
    start_v = edges[0][0]
    seen_v = set()
    st_v = [start_v]
    while st_v:
        cur = st_v.pop()
        if cur in seen_v:
            continue
        seen_v.add(cur)
        for nb in v_adj[cur]:
            if nb not in seen_v:
                st_v.append(nb)
    assert len(seen_v) == len(v_adj), "graph disconnected"

    used_at = {}
    e_adj = {}
    for e in edges:
        e_adj[e] = []
    for v, ea, eb in pairs:
        assert v in ea and v in eb and ea != eb
        key_a = (v, ea)
        key_b = (v, eb)
        assert key_a not in used_at and key_b not in used_at
        used_at[key_a] = 1
        used_at[key_b] = 1
        e_adj[ea].append(eb)
        e_adj[eb].append(ea)
    assert len(used_at) == 2 * len(edges)

    seen_e = set()
    comps = 0
    for e in edges:
        if e in seen_e:
            continue
        assert len(e_adj[e]) == 2
        comps = comps + 1
        st = [e]
        while st:
            cur = st.pop()
            if cur in seen_e:
                continue
            seen_e.add(cur)
            for nb in e_adj[cur]:
                if nb not in seen_e:
                    st.append(nb)
    return len(v_adj), len(edges), max_deg, comps, v_adj


def check_undirected():
    for m in (1, 2, 3, 4):
        k = m * m
        z = tuple(0 for _ in range(k))
        nv, ne, md, comps, _ = build_undir_instance(m, z, z)
        assert nv == 8 * m
        assert ne == 10 * m * m
        assert md == 4 * m
        assert comps == 1
    stats = []
    for m, ct in ((1, 0), (2, 0), (1, 3), (2, 4)):
        k = m * m
        vecs = all_bit_vectors(k)
        yes = 0
        no = 0
        for xv in vecs:
            for yv in vecs:
                _, _, _, comps, _ = build_undir_instance(m, xv, yv, cycle_t=ct)
                coll = count_collisions(xv, yv)
                assert comps == 1 + coll
                if coll == 0:
                    yes = yes + 1
                else:
                    no = no + 1
        for a in range(len(vecs)):
            xa = vecs[a]
            ya = tuple(1 - b for b in xa)
            _, _, _, ca, _ = build_undir_instance(m, xa, ya, cycle_t=ct)
            assert ca == 1
            for b in range(a + 1, len(vecs)):
                xb = vecs[b]
                yb = tuple(1 - bit for bit in xb)
                _, _, _, c1, _ = build_undir_instance(m, xa, yb, cycle_t=ct)
                _, _, _, c2, _ = build_undir_instance(m, xb, ya, cycle_t=ct)
                assert c1 >= 2 or c2 >= 2
        tag = "m" + str(m) + ("c" + str(ct) if ct > 0 else "")
        stats.append(tag + ":" + str(yes) + "/" + str(no))
    print("UNDIR_OK struct=m1..4 " + " ".join(stats))


def build_layered_undir_instance(m, r, x_vec, y_vec, cycle_t=0):
    assert m >= 1 and r >= 1
    edges = []
    pairs = []
    left = set()
    right = set()
    mid_lo = set()
    mid_hi = set()
    x = {}
    y = {}
    idx = 0
    for i in range(m):
        for j in range(m):
            x[(i, j)] = x_vec[idx]
            y[(i, j)] = y_vec[idx]
            idx = idx + 1

    for i in range(m):
        left.add(("u0", i))
        left.add(("u1", i))
        left.add(("w0", i))
        left.add(("w1", i))
    for j in range(m):
        right.add(("v0", j))
        right.add(("v1", j))
        right.add(("z0", j))
        right.add(("z1", j))

    def add_relay(fam, u_l, i_enc, v_r, j_enc):
        path_nodes = [u_l]
        for k in range(1, 2 * r + 1):
            node = ("m", fam, k, mod_m(i_enc + k * j_enc, m))
            path_nodes.append(node)
            if k <= r:
                mid_lo.add(node)
            else:
                mid_hi.add(node)
        path_nodes.append(v_r)
        p_edges = []
        for s in range(len(path_nodes) - 1):
            e = canon_edge(path_nodes[s], path_nodes[s + 1])
            p_edges.append(e)
            edges.append(e)
        for s in range(1, len(path_nodes) - 1):
            pairs.append((path_nodes[s], p_edges[s - 1], p_edges[s]))
        return p_edges[0], p_edges[len(p_edges) - 1]

    a_left_edge = {}
    a_right_edge = {}
    q_right_edge = {}
    first_c00 = None
    first_p00 = None
    for i in range(m):
        for j in range(m):
            u0, u1, w0, w1 = ("u0", i), ("u1", i), ("w0", i), ("w1", i)
            v0, v1, z0, z1 = ("v0", j), ("v1", j), ("z0", j), ("z1", j)
            ni, nj = next_pair(i, j, m)
            e1_l, e1_r = add_relay("e1", u0, i, v0, j)
            e2_l, e2_r = add_relay("e2", u0, i, v1, j)
            e3_l, e3_r = add_relay("e3", u1, i, v0, j)
            e4_l, e4_r = add_relay("e4", u1, i, v1, j)
            a_l, a_r = add_relay("a", u1, i, z0, j)
            b_l, b_r = add_relay("b", u1, i, z1, j)
            c_l, c_r = add_relay("c", w0, i, v1, j)
            d_l, d_r = add_relay("d", w1, i, v1, j)
            p_l, p_r = add_relay("p", w0, i, z1, j)
            q_l, q_r = add_relay("q", w1, i, ("z0", nj), nj)

            if i == 0 and j == 0:
                first_c00 = c_l
                first_p00 = p_l

            a_left_edge[(i, j)] = a_l
            a_right_edge[(i, j)] = a_r
            q_right_edge[(i, j)] = q_r

            pairs.append((u0, e1_l, e2_l))
            pairs.append((v0, e1_r, e3_r))
            pairs.append((w0, c_l, p_l))
            pairs.append((z1, b_r, p_r))
            pairs.append((w1, d_l, q_l))

            if x[(i, j)] == 1:
                pairs.append((u1, a_l, b_l))
                pairs.append((u1, e3_l, e4_l))
            else:
                pairs.append((u1, a_l, e3_l))
                pairs.append((u1, b_l, e4_l))

            if y[(i, j)] == 1:
                pairs.append((v1, c_r, d_r))
                pairs.append((v1, e2_r, e4_r))
            else:
                pairs.append((v1, c_r, e2_r))
                pairs.append((v1, d_r, e4_r))

    for i in range(m):
        for j in range(m):
            ni, nj = next_pair(i, j, m)
            pairs.append((("z0", nj), q_right_edge[(i, j)], a_right_edge[(ni, nj)]))

    if cycle_t > 0:
        assert cycle_t >= 3
        anchor = ("w0", 0)
        c_nodes = [anchor]
        for rr in range(1, cycle_t):
            c_nodes.append(("c", rr))
        c_edges = []
        for rr in range(cycle_t):
            nxt_r = rr + 1 if rr + 1 < cycle_t else 0
            ce = canon_edge(c_nodes[rr], c_nodes[nxt_r])
            c_edges.append(ce)
            edges.append(ce)
        old_p = (anchor, first_c00, first_p00)
        old_p2 = (anchor, first_p00, first_c00)
        new_pairs = []
        replaced = 0
        for p in pairs:
            if p == old_p or p == old_p2:
                replaced = replaced + 1
                new_pairs.append((anchor, first_c00, c_edges[0]))
                new_pairs.append((anchor, c_edges[cycle_t - 1], first_p00))
            else:
                new_pairs.append(p)
        assert replaced == 1
        pairs = new_pairs
        for rr in range(1, cycle_t):
            pairs.append((c_nodes[rr], c_edges[rr - 1], c_edges[rr]))

    nv, ne, md, comps, v_adj = verify_undir_graph(edges, pairs)
    # Check exact bipartiteness by layer parity
    layer_idx = {}
    for w in left:
        layer_idx[w] = 0
    for w in right:
        layer_idx[w] = 2 * r + 1
    for w in mid_lo:
        layer_idx[w] = w[2]
    for w in mid_hi:
        layer_idx[w] = w[2]
    for u, v in edges:
        if u in layer_idx and v in layer_idx:
            assert (layer_idx[u] - layer_idx[v] == 1) or (layer_idx[v] - layer_idx[u] == 1)
            assert not is_even(layer_idx[u] - layer_idx[v])
    # Exact distance separation between L and R (and both halves of relay layers)
    dist_r = bfs_min_dist(v_adj, right)
    dist_l = bfs_min_dist(v_adj, left)
    for w in left:
        assert dist_r[w] >= 2 * r + 1
    for w in mid_lo:
        assert dist_r[w] >= r + 1
    for w in mid_hi:
        assert dist_l[w] >= r + 1
    for w in right:
        assert dist_l[w] >= 2 * r + 1
    exp_min_lr = min(dist_r[w] for w in left)
    assert exp_min_lr == 2 * r + 1
    return nv, ne, md, comps, len(mid_lo) + len(mid_hi)


def check_layered_undirected():
    for m, r, ct in ((3, 1, 0), (2, 2, 0), (2, 1, 4)):
        k = m * m
        z = tuple(0 for _ in range(k))
        o = tuple(1 for _ in range(k))
        nv, ne, md, c0, nm = build_layered_undir_instance(m, r, z, z, cycle_t=ct)
        _, _, _, c1, _ = build_layered_undir_instance(m, r, o, o, cycle_t=ct)
        exp_nv = (20 * r + 8) * m + (ct - 1 if ct > 0 else 0)
        exp_ne = 10 * (2 * r + 1) * m * m + (ct if ct > 0 else 0)
        assert nv == exp_nv and ne == exp_ne and md == 4 * m and nm == 20 * r * m
        assert c0 == 1 and c1 == 1 + k
    stats = []
    for m, r in ((1, 1), (2, 1), (1, 2)):
        k = m * m
        vecs = all_bit_vectors(k)
        yes = 0
        no = 0
        for xv in vecs:
            for yv in vecs:
                nv, ne, md, comps, nm = build_layered_undir_instance(m, r, xv, yv)
                assert nv == (20 * r + 8) * m and ne == 10 * (2 * r + 1) * m * m
                assert md == 4 * m and nm == 20 * r * m
                coll = count_collisions(xv, yv)
                assert comps == 1 + coll
                if coll == 0:
                    yes = yes + 1
                else:
                    no = no + 1
        stats.append("m" + str(m) + "r" + str(r) + ":" + str(yes) + "/" + str(no))
    print("LAYERED_UNDIR_OK struct=m3r1,m2r2,m2r1c4 " + " ".join(stats))


def build_dir_instance(m, x_vec, y_vec):
    edges = []
    nxt = {}
    x = {}
    y = {}
    idx = 0
    for i in range(m):
        for j in range(m):
            x[(i, j)] = x_vec[idx]
            y[(i, j)] = y_vec[idx]
            idx = idx + 1

    a_in_of = {}
    for i in range(m):
        for j in range(m):
            u1, u0, u2, u3, w0, w1 = ("u1", i), ("u0", i), ("u2", i), ("u3", i), ("w0", i), ("w1", i)
            v1, v0, v2, v3, z0, z1 = ("v1", j), ("v0", j), ("v2", j), ("v3", j), ("z0", j), ("z1", j)
            ni, nj = next_pair(i, j, m)
            o1 = (u1, v1)
            o2a, o2b, o2c = (u1, v0), (v0, u0), (u0, v1)
            p1a, p1b, p1c = (v1, u2), (u2, v2), (v2, u1)
            p2a, p2b, p2c = (v1, u3), (u3, v3), (v3, u1)
            a_out, mid_a, b_in = (u1, z0), (z0, w0), (w0, v1)
            b_out, mid_b, a_in_next = (v1, w1), (w1, z1), (z1, ("u1", ni))
            for e in (o1, o2a, o2b, o2c, p1a, p1b, p1c, p2a, p2b, p2c, a_out, mid_a, b_in, b_out, mid_b, a_in_next):
                edges.append(e)
            nxt[o2a] = o2b
            nxt[o2b] = o2c
            nxt[p1a] = p1b
            nxt[p1b] = p1c
            nxt[p2a] = p2b
            nxt[p2b] = p2c
            nxt[a_out] = mid_a
            nxt[mid_a] = b_in
            nxt[b_out] = mid_b
            nxt[mid_b] = a_in_next
            a_in_of[(ni, nj)] = a_in_next

    for i in range(m):
        for j in range(m):
            u1, u0, u2, u3 = ("u1", i), ("u0", i), ("u2", i), ("u3", i)
            v1, v0, v2, v3 = ("v1", j), ("v0", j), ("v2", j), ("v3", j)
            o1 = (u1, v1)
            o2a, o2c = (u1, v0), (u0, v1)
            p1a, p1c = (v1, u2), (v2, u1)
            p2a, p2c = (v1, u3), (v3, u1)
            a_out, b_in, b_out = (u1, ("z0", j)), (("w0", i), v1), (v1, ("w1", i))
            a_in = a_in_of[(i, j)]
            if x[(i, j)] == 1:
                nxt[a_in] = a_out
                nxt[p1c] = o1
                nxt[p2c] = o2a
            else:
                nxt[a_in] = o1
                nxt[p1c] = o2a
                nxt[p2c] = a_out
            if y[(i, j)] == 1:
                nxt[b_in] = b_out
                nxt[o1] = p1a
                nxt[o2c] = p2a
            else:
                nxt[b_in] = p1a
                nxt[o1] = p2a
                nxt[o2c] = b_out

    nv, ne, md, comps, _ = verify_dir_graph(edges, nxt)
    return nv, ne, md, comps


def verify_dir_graph(edges, nxt):
    undir = set()
    indeg = {}
    outdeg = {}
    v_adj = {}
    for u, v in edges:
        assert u != v
        ce = canon_edge(u, v)
        assert ce not in undir
        undir.add(ce)
        outdeg[u] = outdeg.get(u, 0) + 1
        indeg[v] = indeg.get(v, 0) + 1
        if u not in v_adj:
            v_adj[u] = []
        if v not in v_adj:
            v_adj[v] = []
        v_adj[u].append(v)
        v_adj[v].append(u)
    verts = set(indeg.keys()).union(outdeg.keys())
    max_deg = 0
    for v in verts:
        idg = indeg.get(v, 0)
        odg = outdeg.get(v, 0)
        assert idg == odg
        if idg + odg > max_deg:
            max_deg = idg + odg

    assert len(nxt) == len(edges)
    vals = set(nxt.values())
    assert len(vals) == len(edges)
    for e_in in edges:
        e_out = nxt[e_in]
        assert e_in[1] == e_out[0]
    seen = set()
    comps = 0
    for e in edges:
        if e in seen:
            continue
        comps = comps + 1
        cur = e
        while cur not in seen:
            seen.add(cur)
            cur = nxt[cur]
    # Check underlying undirected connectedness
    start_v = edges[0][0]
    seen_v = set()
    st_v = [start_v]
    while st_v:
        cur = st_v.pop()
        if cur in seen_v:
            continue
        seen_v.add(cur)
        for nb in v_adj[cur]:
            if nb not in seen_v:
                st_v.append(nb)
    assert len(seen_v) == len(verts)
    return len(verts), len(edges), max_deg, comps, v_adj


def check_directed():
    for m in (1, 2, 3):
        z = tuple(0 for _ in range(m * m))
        nv, ne, md, comps = build_dir_instance(m, z, z)
        assert nv == 12 * m and ne == 16 * m * m and md == 6 * m and comps == 1
    stats = []
    for m in (1, 2):
        k = m * m
        vecs = all_bit_vectors(k)
        yes = 0
        no = 0
        for xv in vecs:
            for yv in vecs:
                _, _, _, comps = build_dir_instance(m, xv, yv)
                coll = count_collisions(xv, yv)
                assert comps == 1 + 2 * coll
                if coll == 0:
                    yes = yes + 1
                else:
                    no = no + 1
        stats.append("m" + str(m) + ":" + str(yes) + "/" + str(no))
    print("DIR_OK struct=m1..3 " + " ".join(stats))


def build_layered_dir_instance(m, r, x_vec, y_vec):
    assert m >= 1 and r >= 1
    edges = []
    nxt = {}
    left = set()
    right = set()
    mid_lo = set()
    mid_hi = set()
    x = {}
    y = {}
    idx = 0
    for i in range(m):
        for j in range(m):
            x[(i, j)] = x_vec[idx]
            y[(i, j)] = y_vec[idx]
            idx = idx + 1

    for i in range(m):
        for t in ("u1", "u0", "u2", "u3", "w0", "w1"):
            left.add((t, i))
    for j in range(m):
        for t in ("v1", "v0", "v2", "v3", "z0", "z1"):
            right.add((t, j))

    def add_dir_relay(fam, u_l, i_enc, v_r, j_enc, l_to_r):
        # Nodes indexed from L (pos 0) to R (pos 2r+1)
        nodes = [u_l]
        for k in range(1, 2 * r + 1):
            node = ("dm", fam, k, mod_m(i_enc + k * j_enc, m))
            nodes.append(node)
            if k <= r:
                mid_lo.add(node)
            else:
                mid_hi.add(node)
        nodes.append(v_r)
        if not l_to_r:
            nodes.reverse()
        arcs = []
        for s in range(len(nodes) - 1):
            a = (nodes[s], nodes[s + 1])
            arcs.append(a)
            edges.append(a)
        for s in range(len(arcs) - 1):
            nxt[arcs[s]] = arcs[s + 1]
        return arcs[0], arcs[len(arcs) - 1]

    in_edge = {}
    out_edge = {}
    a_in_of = {}
    for i in range(m):
        for j in range(m):
            u1, u0, u2, u3, w0, w1 = ("u1", i), ("u0", i), ("u2", i), ("u3", i), ("w0", i), ("w1", i)
            v1, v0, v2, v3, z0, z1 = ("v1", j), ("v0", j), ("v2", j), ("v3", j), ("z0", j), ("z1", j)
            ni, nj = next_pair(i, j, m)
            o1_f, o1_l = add_dir_relay("o1", u1, i, v1, j, True)
            o2a_f, o2a_l = add_dir_relay("o2a", u1, i, v0, j, True)
            o2b_f, o2b_l = add_dir_relay("o2b", u0, i, v0, j, False)
            o2c_f, o2c_l = add_dir_relay("o2c", u0, i, v1, j, True)
            p1a_f, p1a_l = add_dir_relay("p1a", u2, i, v1, j, False)
            p1b_f, p1b_l = add_dir_relay("p1b", u2, i, v2, j, True)
            p1c_f, p1c_l = add_dir_relay("p1c", u1, i, v2, j, False)
            p2a_f, p2a_l = add_dir_relay("p2a", u3, i, v1, j, False)
            p2b_f, p2b_l = add_dir_relay("p2b", u3, i, v3, j, True)
            p2c_f, p2c_l = add_dir_relay("p2c", u1, i, v3, j, False)
            ao_f, ao_l = add_dir_relay("ao", u1, i, z0, j, True)
            ma_f, ma_l = add_dir_relay("ma", w0, i, z0, j, False)
            bi_f, bi_l = add_dir_relay("bi", w0, i, v1, j, True)
            bo_f, bo_l = add_dir_relay("bo", w1, i, v1, j, False)
            mb_f, mb_l = add_dir_relay("mb", w1, i, z1, j, True)
            an_f, an_l = add_dir_relay("an", ("u1", ni), ni, z1, j, False)

            nxt[o2a_l] = o2b_f
            nxt[o2b_l] = o2c_f
            nxt[p1a_l] = p1b_f
            nxt[p1b_l] = p1c_f
            nxt[p2a_l] = p2b_f
            nxt[p2b_l] = p2c_f
            nxt[ao_l] = ma_f
            nxt[ma_l] = bi_f
            nxt[bo_l] = mb_f
            nxt[mb_l] = an_f

            out_edge[(i, j)] = (o1_f, o2a_f, ao_f, p1a_f, p2a_f, bo_f)
            in_edge[(i, j)] = (o1_l, o2c_l, bi_l, p1c_l, p2c_l)
            a_in_of[(ni, nj)] = an_l

    for i in range(m):
        for j in range(m):
            o1_f, o2a_f, ao_f, p1a_f, p2a_f, bo_f = out_edge[(i, j)]
            o1_l, o2c_l, bi_l, p1c_l, p2c_l = in_edge[(i, j)]
            a_in = a_in_of[(i, j)]
            if x[(i, j)] == 1:
                nxt[a_in] = ao_f
                nxt[p1c_l] = o1_f
                nxt[p2c_l] = o2a_f
            else:
                nxt[a_in] = o1_f
                nxt[p1c_l] = o2a_f
                nxt[p2c_l] = ao_f
            if y[(i, j)] == 1:
                nxt[bi_l] = bo_f
                nxt[o1_l] = p1a_f
                nxt[o2c_l] = p2a_f
            else:
                nxt[bi_l] = p1a_f
                nxt[o1_l] = p2a_f
                nxt[o2c_l] = bo_f

    nv, ne, md, comps, v_adj = verify_dir_graph(edges, nxt)
    dist_r = bfs_min_dist(v_adj, right)
    dist_l = bfs_min_dist(v_adj, left)
    for w in left:
        assert dist_r[w] >= 2 * r + 1
    for w in mid_lo:
        assert dist_r[w] >= r + 1
    for w in mid_hi:
        assert dist_l[w] >= r + 1
    for w in right:
        assert dist_l[w] >= 2 * r + 1
    assert min(dist_r[w] for w in left) == 2 * r + 1
    return nv, ne, md, comps, len(mid_lo) + len(mid_hi)


def check_layered_directed():
    for m, r in ((3, 1), (2, 2)):
        k = m * m
        z = tuple(0 for _ in range(k))
        o = tuple(1 for _ in range(k))
        nv, ne, md, c0, nm = build_layered_dir_instance(m, r, z, z)
        _, _, _, c1, _ = build_layered_dir_instance(m, r, o, o)
        assert nv == (32 * r + 12) * m and ne == 16 * (2 * r + 1) * m * m
        assert md == 6 * m and nm == 32 * r * m
        assert c0 == 1 and c1 == 1 + 2 * k
    stats = []
    for m, r in ((1, 1), (2, 1)):
        k = m * m
        vecs = all_bit_vectors(k)
        yes = 0
        no = 0
        for xv in vecs:
            for yv in vecs:
                nv, ne, md, comps, nm = build_layered_dir_instance(m, r, xv, yv)
                assert nv == (32 * r + 12) * m and ne == 16 * (2 * r + 1) * m * m
                assert md == 6 * m and nm == 32 * r * m
                coll = count_collisions(xv, yv)
                assert comps == 1 + 2 * coll
                if coll == 0:
                    yes = yes + 1
                else:
                    no = no + 1
        stats.append("m" + str(m) + "r" + str(r) + ":" + str(yes) + "/" + str(no))
    print("LAYERED_DIR_OK struct=m3r1,m2r2 " + " ".join(stats))


def check_counting_bounds():
    checked = 0
    for m in (8, 16, 24, 32):
        for s in range(0, 6):
            if 8 * m * (s + 1) <= m * m:
                assert int_pow(pow2(s + 1) - 1, 8 * m) < pow2(m * m)
                checked = checked + 1
    for m, r in ((20, 1), (40, 1), (40, 2), (60, 2)):
        for s in range(0, 4):
            if 20 * r * m * (s + 1) <= m * m:
                assert int_pow(pow2(s + 1) - 1, 20 * r * m) < pow2(m * m)
                checked = checked + 1
    for m, r in ((32, 1), (64, 1), (64, 2)):
        for s in range(0, 3):
            if 32 * r * m * (s + 1) <= m * m:
                assert int_pow(pow2(s + 1) - 1, 32 * r * m) < pow2(m * m)
                checked = checked + 1
    print("BOUND_CHECK_OK instances=" + str(checked))


def main():
    ast_self_audit(sys.argv[0])
    check_undirected()
    check_directed()
    check_layered_undirected()
    check_layered_directed()
    check_counting_bounds()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
