# Pure-integer, zero-import verifier for gourves-dmtcs586-planar-2mono-paths.
# Verifies the universal-cover alternating leftmost-path algorithm from PROOF.md
# on explicit planar combinatorial embeddings (rotation systems), checking
# genus-0 Euler characteristic (V_noniso - E + F = 2 * cc_noniso) on every
# input and validating every returned pair of monochromatic s-t paths directly:
# 1. Structured cases: direct edge st (c=2, c=3), disconnected G_{12}, distinct
#    components of G_{12}-{s,t}, Case A both (1,2) and (2,1) orderings with cut
#    vertices/dead ends/length-2 path (u=u'), tiny 1-ring (n=5), 3-color graph
#    requiring pair (1,3), and multi-turn spirals (turns=2,3,4; YES needing
#    winding k=-2,-3,-4 and iterations=3,4,5; and NO).
# 2. Full brute-force agreement on a deterministic LCG sample of 300 planar
#    2-colored annular cylinders (dense and sparse, with diagonals).
# 3. Full brute-force agreement on a deterministic LCG sample of 50 planar
#    3-colored annular cylinders.
# Uses only +, -, *, comparisons, indexing, loops, lists, dicts, sets, tuples,
# and integers (zero imports, zero floats, zero division, zero modulo, zero
# pow/bitwise/shifts).


def lcg_next(state):
    val = 1103515245 * state + 12345
    mod = 2147483647
    pows = [mod]
    while pows[-1] + pows[-1] <= val:
        pows.append(pows[-1] + pows[-1])
    i = len(pows) - 1
    while i >= 0:
        if val >= pows[i]:
            val = val - pows[i]
        i = i - 1
    return val


def lcg_mod(val, m):
    assert m > 0 and val >= 0
    pows = [m]
    while pows[-1] + pows[-1] <= val:
        pows.append(pows[-1] + pows[-1])
    x = val
    i = len(pows) - 1
    while i >= 0:
        if x >= pows[i]:
            x = x - pows[i]
        i = i - 1
    return x


def wrap_inc(i, m):
    j = i + 1
    if j == m:
        return 0
    return j


def wrap_dec(i, m):
    if i == 0:
        return m - 1
    return i - 1


def wrap_idx(i, m):
    x = i
    while x < 0:
        x = x + m
    while x >= m:
        x = x - m
    return x


def set_intersect_nonempty(a, b):
    for x in a:
        if x in b:
            return True
    return False


def check_euler_planar(n, edges, rot):
    seen = set()
    faces = []
    for eid in range(len(edges)):
        u, v = edges[eid]
        for a, b in ((u, v), (v, u)):
            if (eid, a) in seen:
                continue
            f = []
            ce = eid
            ca = a
            cb = b
            while (ce, ca) not in seen:
                seen.add((ce, ca))
                f.append((ce, ca, cb))
                rl = rot[cb]
                idx = -1
                for i in range(len(rl)):
                    if rl[i][1] == ce:
                        idx = i
                        break
                assert idx != -1
                nb, ne = rl[wrap_dec(idx, len(rl))]
                ce = ne
                ca = cb
                cb = nb
            faces.append(f)
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    vis = [False] * n
    cc_noniso = 0
    n_noniso = 0
    for i in range(n):
        if len(adj[i]) > 0:
            n_noniso = n_noniso + 1
            if not vis[i]:
                cc_noniso = cc_noniso + 1
                stack = [i]
                vis[i] = True
                while len(stack) > 0:
                    x = stack.pop()
                    for y in adj[x]:
                        if not vis[y]:
                            vis[y] = True
                            stack.append(y)
    assert n_noniso - len(edges) + len(faces) == cc_noniso + cc_noniso
    return faces


def find_dual_cut(edges, f_s_idx, f_t_idx, faces):
    dart_face = {}
    for fi in range(len(faces)):
        f = faces[fi]
        for ce, ca, cb in f:
            dart_face[(ce, ca)] = fi
    start_faces = {}
    for ce, ca, cb in faces[f_s_idx]:
        opp = dart_face[(ce, cb)]
        if opp != f_s_idx and opp != f_t_idx:
            start_faces[opp] = (ce, ca, cb)
    target_faces = {}
    for ce, ca, cb in faces[f_t_idx]:
        opp = dart_face[(ce, cb)]
        if opp != f_s_idx and opp != f_t_idx:
            target_faces[opp] = (ce, ca, cb)
    queue = []
    qhead = 0
    parent = {}
    for f in start_faces:
        parent[f] = None
        queue.append(f)
    hit = -1
    while qhead < len(queue):
        cf = queue[qhead]
        qhead = qhead + 1
        if cf in target_faces:
            hit = cf
            break
        for ce, ca, cb in faces[cf]:
            opp = dart_face[(ce, cb)]
            if opp != f_s_idx and opp != f_t_idx and opp not in parent:
                parent[opp] = (cf, ce, cb, ca)
                queue.append(opp)
    assert hit != -1
    gamma = {}
    cur = hit
    while parent[cur] is not None:
        pf, ce, a_left, b_right = parent[cur]
        u, v = edges[ce]
        if u == a_left and v == b_right:
            gamma[ce] = 1
        else:
            assert u == b_right and v == a_left
            gamma[ce] = -1
        cur = pf
    return start_faces[cur], target_faces[hit], gamma


def bfs_path(adj_col, src, dst, banned):
    if src in banned or dst in banned:
        return None
    if src == dst:
        return [src]
    parent = {src: -1}
    queue = [src]
    qhead = 0
    found = False
    while qhead < len(queue):
        x = queue[qhead]
        qhead = qhead + 1
        for y in adj_col[x]:
            if y not in banned and y not in parent:
                parent[y] = x
                if y == dst:
                    found = True
                    break
                queue.append(y)
        if found:
            break
    if not found:
        return None
    path = []
    cur = dst
    while cur != -1:
        path.append(cur)
        cur = parent[cur]
    path.reverse()
    return path


def leftmost_path(rot_sub, p, q):
    if p == q:
        return [p]
    if p not in rot_sub or q not in rot_sub:
        return None
    if len(rot_sub[p]) == 0 or len(rot_sub[q]) == 0:
        return None
    vis = {p}
    stack = [p]
    while len(stack) > 0:
        x = stack.pop()
        for y, _ in rot_sub[x]:
            if y not in vis:
                vis.add(y)
                stack.append(y)
    if q not in vis:
        return None
    assert len(rot_sub[p]) == 1 and len(rot_sub[q]) == 1
    walk = [p]
    cur, prev_eid = rot_sub[p][0]
    walk.append(cur)
    steps = 0
    max_steps = 5
    for v in rot_sub:
        max_steps = max_steps + len(rot_sub[v])
    while cur != q:
        steps = steps + 1
        assert steps <= max_steps
        rl = rot_sub[cur]
        idx = -1
        for i in range(len(rl)):
            if rl[i][1] == prev_eid:
                idx = i
                break
        assert idx != -1
        nxt, ne = rl[wrap_dec(idx, len(rl))]
        prev_eid = ne
        cur = nxt
        walk.append(cur)
    last_pos = {}
    for i in range(len(walk)):
        last_pos[walk[i]] = i
    simple = []
    i = 0
    while i < len(walk):
        v = walk[i]
        simple.append(v)
        i = last_pos[v] + 1
    assert simple[0] == p and simple[-1] == q and len(simple) == len(set(simple))
    return simple


def build_subgraph_rot(rot_base, allowed_color, banned_verts):
    sub = {}
    for v in rot_base:
        if v in banned_verts:
            continue
        nl = []
        for nb, eid, col in rot_base[v]:
            if nb not in banned_verts and col == allowed_color:
                nl.append((nb, eid))
        if len(nl) > 0:
            sub[v] = nl
    return sub


def verify_witness(n, edges, edge_colors, s, t, p1, p2):
    assert p1[0] == s and p1[-1] == t
    assert p2[0] == s and p2[-1] == t
    assert len(p1) == len(set(p1))
    assert len(p2) == len(set(p2))
    s1 = set(p1)
    s2 = set(p2)
    for v in s1:
        if v in s2:
            assert v == s or v == t
    ecolor = {}
    for eid in range(len(edges)):
        a, b = edges[eid]
        c = edge_colors[eid]
        ecolor[(a, b)] = c
        ecolor[(b, a)] = c
    c1 = ecolor[(p1[0], p1[1])]
    for i in range(len(p1) - 1):
        assert ecolor[(p1[i], p1[i + 1])] == c1
    c2 = ecolor[(p2[0], p2[1])]
    for i in range(len(p2) - 1):
        assert ecolor[(p2[i], p2[i + 1])] == c2
    assert c1 != c2


def solve_two_colors(n, edges, edge_colors, rot, s, t, col_a, col_b):
    # Filter edges to colors col_a (mapped to 1) and col_b (mapped to 2).
    f_edges = []
    f_colors = []
    eid_map = {}
    for eid in range(len(edges)):
        c = edge_colors[eid]
        if c == col_a or c == col_b:
            ne = len(f_edges)
            eid_map[eid] = ne
            f_edges.append(edges[eid])
            f_colors.append(1 if c == col_a else 2)
    f_rot = [[] for _ in range(n)]
    for v in range(n):
        for nb, eid in rot[v]:
            if eid in eid_map:
                f_rot[v].append((nb, eid_map[eid]))

    adj_all = [[] for _ in range(n)]
    adj_1 = [[] for _ in range(n)]
    adj_2 = [[] for _ in range(n)]
    for eid in range(len(f_edges)):
        u, v = f_edges[eid]
        adj_all[u].append((v, eid))
        adj_all[v].append((u, eid))
        if f_colors[eid] == 1:
            adj_1[u].append(v)
            adj_1[v].append(u)
        else:
            adj_2[u].append(v)
            adj_2[v].append(u)

    # Components of G_{12} - {s, t}
    comp_id = [-1] * n
    comps = []
    for v in range(n):
        if v == s or v == t or comp_id[v] != -1:
            continue
        cid = len(comps)
        cv = []
        stack = [v]
        comp_id[v] = cid
        while len(stack) > 0:
            x = stack.pop()
            cv.append(x)
            for y, _ in adj_all[x]:
                if y != s and y != t and comp_id[y] == -1:
                    comp_id[y] = cid
                    stack.append(y)
        comps.append(cv)

    p1_by_c = {}
    p2_by_c = {}
    for cid in range(len(comps)):
        allow = set(comps[cid])
        allow.add(s)
        allow.add(t)
        ban = set()
        for v in range(n):
            if v not in allow:
                ban.add(v)
        r1 = bfs_path(adj_1, s, t, ban)
        if r1 is not None:
            p1_by_c[cid] = r1
        r2 = bfs_path(adj_2, s, t, ban)
        if r2 is not None:
            p2_by_c[cid] = r2
    for c1 in p1_by_c:
        for c2 in p2_by_c:
            if c1 != c2:
                return True, ("diff_comp", 0, 0, p1_by_c[c1], p2_by_c[c2])

    shared = []
    for cid in p1_by_c:
        if cid in p2_by_c:
            shared.append(cid)
    if len(shared) == 0:
        return False, None

    for cid in shared:
        keep_list = sorted(comps[cid] + [s, t])
        keep_set = set(keep_list)
        vmap = {}
        for i in range(len(keep_list)):
            vmap[keep_list[i]] = i
        ns = vmap[s]
        nt = vmap[t]
        nn = len(keep_list)
        nedges = []
        ncolors = []
        old_to_new_e = {}
        for eid in range(len(f_edges)):
            u, v = f_edges[eid]
            if u in keep_set and v in keep_set:
                ne = len(nedges)
                old_to_new_e[eid] = ne
                nedges.append((vmap[u], vmap[v]))
                ncolors.append(f_colors[eid])
        nrot = [[] for _ in range(nn)]
        for v in keep_list:
            nv = vmap[v]
            for nb, eid in f_rot[v]:
                if nb in keep_set:
                    nrot[nv].append((vmap[nb], old_to_new_e[eid]))
        faces = check_euler_planar(nn, nedges, nrot)

        # Check if ns and nt share a face of H_K
        common_f = -1
        for fi in range(len(faces)):
            has_s = False
            has_t = False
            for _, ca, _ in faces[fi]:
                if ca == ns:
                    has_s = True
                if ca == nt:
                    has_t = True
            if has_s and has_t:
                common_f = fi
                break

        if common_f != -1:
            f = faces[common_f]
            s_idx_in_f = -1
            t_idx_in_f = -1
            for i in range(len(f)):
                if f[i][1] == ns and s_idx_in_f == -1:
                    s_idx_in_f = i
                if f[i][1] == nt and t_idx_in_f == -1:
                    t_idx_in_f = i
            for c_left, c_right in ((1, 2), (2, 1)):
                e_lam = len(nedges)
                te = nedges + [(ns, nt)]
                tc = ncolors + [0]
                trot = [list(r) for r in nrot]
                ce_s = f[s_idx_in_f][0]
                pos_s = -1
                for i in range(len(trot[ns])):
                    if trot[ns][i][1] == ce_s:
                        pos_s = i
                        break
                trot[ns].insert(pos_s + 1, (nt, e_lam))
                ce_t = f[t_idx_in_f][0]
                pos_t = -1
                for i in range(len(trot[nt])):
                    if trot[nt][i][1] == ce_t:
                        pos_t = i
                        break
                trot[nt].insert(pos_t + 1, (ns, e_lam))
                check_euler_planar(nn, te, trot)

                sub_adj = {}
                for v in range(nn):
                    lst = []
                    for nb, e in trot[v]:
                        if tc[e] == c_left or e == e_lam:
                            lst.append((nb, e))
                    sub_adj[v] = lst
                vis = {ns}
                stack = [ns]
                while len(stack) > 0:
                    x = stack.pop()
                    for y, e in sub_adj[x]:
                        if e != e_lam and y not in vis:
                            vis.add(y)
                            stack.append(y)
                if nt not in vis:
                    continue
                srot = {}
                for v in vis:
                    srot[v] = [(nb, e) for nb, e in sub_adj[v] if nb in vis]
                walk = [ns]
                rl = srot[ns]
                idx0 = -1
                for i in range(len(rl)):
                    if rl[i][1] == e_lam:
                        idx0 = i
                        break
                cur, prev_e = rl[wrap_dec(idx0, len(rl))]
                walk.append(cur)
                while cur != nt:
                    rl = srot[cur]
                    idx = -1
                    for i in range(len(rl)):
                        if rl[i][1] == prev_e:
                            idx = i
                            break
                    nxt, ne = rl[wrap_dec(idx, len(rl))]
                    assert ne != e_lam
                    prev_e = ne
                    cur = nxt
                    walk.append(cur)
                lp = {}
                for i in range(len(walk)):
                    lp[walk[i]] = i
                q1 = []
                i = 0
                while i < len(walk):
                    v = walk[i]
                    q1.append(v)
                    i = lp[v] + 1
                ban = set()
                for v in q1:
                    if v != ns and v != nt:
                        ban.add(v)
                radj = [[] for _ in range(nn)]
                for eid in range(len(nedges)):
                    if ncolors[eid] == c_right:
                        ea, eb = nedges[eid]
                        radj[ea].append(eb)
                        radj[eb].append(ea)
                q2 = bfs_path(radj, ns, nt, ban)
                if q2 is not None:
                    rp1 = [keep_list[v] for v in q1]
                    rp2 = [keep_list[v] for v in q2]
                    if c_left == 1:
                        return True, ("caseA", 0, 0, rp1, rp2)
                    return True, ("caseA", 0, 0, rp2, rp1)
            continue

        # Case B: ns and nt do not share a face of H_K.
        deg_s = len(nrot[ns])
        deg_t = len(nrot[nt])
        if deg_s < 2 or deg_t < 2:
            continue
        k_verts = [v for v in range(nn) if v != ns and v != nt]
        kmap = {}
        for i in range(len(k_verts)):
            kmap[k_verts[i]] = i
        nk = len(k_verts)
        p_ids = [nk + i for i in range(deg_s)]
        q_ids = [nk + deg_s + i for i in range(deg_t)]
        mn = nk + deg_s + deg_t
        medges = []
        mcolors = []
        mrot = [[] for _ in range(mn)]
        ke_map = {}
        for eid in range(len(nedges)):
            u, v = nedges[eid]
            if u != ns and u != nt and v != ns and v != nt:
                ne = len(medges)
                ke_map[eid] = ne
                medges.append((kmap[u], kmap[v]))
                mcolors.append(ncolors[eid])
        s_spokes = []
        for i in range(deg_s):
            nb, eid = nrot[ns][i]
            ne = len(medges)
            ke_map[eid] = ne
            medges.append((p_ids[i], kmap[nb]))
            mcolors.append(ncolors[eid])
            s_spokes.append((p_ids[i], kmap[nb], ncolors[eid], ne))
        t_spokes = []
        for i in range(deg_t):
            nb, eid = nrot[nt][i]
            ne = len(medges)
            ke_map[eid] = ne
            medges.append((q_ids[i], kmap[nb]))
            mcolors.append(ncolors[eid])
            t_spokes.append((q_ids[i], kmap[nb], ncolors[eid], ne))
        cs_edges = []
        for i in range(deg_s):
            ne = len(medges)
            cs_edges.append(ne)
            medges.append((p_ids[i], p_ids[wrap_inc(i, deg_s)]))
            mcolors.append(0)
        ct_edges = []
        for i in range(deg_t):
            ne = len(medges)
            ct_edges.append(ne)
            medges.append((q_ids[i], q_ids[wrap_inc(i, deg_t)]))
            mcolors.append(0)
        for v in k_verts:
            kv = kmap[v]
            for nb, eid in nrot[v]:
                if nb == ns:
                    sp_idx = -1
                    for i in range(deg_s):
                        if nrot[ns][i][1] == eid:
                            sp_idx = i
                            break
                    mrot[kv].append((p_ids[sp_idx], ke_map[eid]))
                elif nb == nt:
                    sp_idx = -1
                    for i in range(deg_t):
                        if nrot[nt][i][1] == eid:
                            sp_idx = i
                            break
                    mrot[kv].append((q_ids[sp_idx], ke_map[eid]))
                else:
                    mrot[kv].append((kmap[nb], ke_map[eid]))
        for i in range(deg_s):
            _, knb, _, se = s_spokes[i]
            mrot[p_ids[i]] = [
                (knb, se),
                (p_ids[wrap_inc(i, deg_s)], cs_edges[i]),
                (p_ids[wrap_dec(i, deg_s)], cs_edges[wrap_dec(i, deg_s)]),
            ]
        for i in range(deg_t):
            _, knb, _, se = t_spokes[i]
            mrot[q_ids[i]] = [
                (knb, se),
                (q_ids[wrap_inc(i, deg_t)], ct_edges[i]),
                (q_ids[wrap_dec(i, deg_t)], ct_edges[wrap_dec(i, deg_t)]),
            ]
        mfaces = check_euler_planar(mn, medges, mrot)

        f_s_idx = -1
        f_t_idx = -1
        ps_set = set(p_ids)
        qt_set = set(q_ids)
        for fi in range(len(mfaces)):
            f = mfaces[fi]
            if len(f) == deg_s:
                ok_s = True
                for ce, ca, _ in f:
                    if ca not in ps_set or mcolors[ce] != 0:
                        ok_s = False
                        break
                if ok_s:
                    f_s_idx = fi
            if len(f) == deg_t:
                ok_t = True
                for ce, ca, _ in f:
                    if ca not in qt_set or mcolors[ce] != 0:
                        ok_t = False
                        break
                if ok_t:
                    f_t_idx = fi
        assert f_s_idx != -1 and f_t_idx != -1 and f_s_idx != f_t_idx

        start_edge, end_edge, gamma = find_dual_cut(medges, f_s_idx, f_t_idx, mfaces)
        i0_s = p_ids.index(start_edge[1])
        p_pos = {}
        for rank in range(deg_s):
            p_pos[p_ids[wrap_idx(i0_s - rank, deg_s)]] = rank
        i0_t = q_ids.index(end_edge[2])
        q_pos = {}
        for rank in range(deg_t):
            q_pos[q_ids[wrap_idx(i0_t + rank, deg_t)]] = rank

        W_lo = -nn
        W_hi = nn + 1
        rot_W = {}
        for v in range(mn):
            for j in range(W_lo, W_hi + 1):
                rl = []
                for nb, eid in mrot[v]:
                    col = mcolors[eid]
                    if col == 0:
                        continue
                    dj = 0
                    if eid in gamma:
                        eu, ev = medges[eid]
                        if v == eu and nb == ev:
                            dj = gamma[eid]
                        else:
                            dj = -gamma[eid]
                    nj = j + dj
                    if W_lo <= nj and nj <= W_hi:
                        e_key = (eid, j if dj >= 0 else nj)
                        rl.append(((nb, nj), e_key, col))
                if len(rl) > 0:
                    rot_W[(v, j)] = rl

        p1_list = [(pid, knb) for pid, knb, col, _ in s_spokes if col == 1]
        p2_list = [(pid, knb) for pid, knb, col, _ in s_spokes if col == 2]
        q1_list = [(qid, knb) for qid, knb, col, _ in t_spokes if col == 1]
        q2_list = [(qid, knb) for qid, knb, col, _ in t_spokes if col == 2]
        max_iter_lim = 4 * mn * (W_hi - W_lo + 1) + 10
        max_k = nn - 1
        for pu, u in p1_list:
            for pv, v in p2_list:
                if u == v:
                    continue
                for qu, u2 in q1_list:
                    if u2 == v:
                        continue
                    for qv, v2 in q2_list:
                        if v2 == u or v2 == u2:
                            continue
                        u0 = (pu, 0)
                        v0 = (pv, 0 if p_pos[pv] > p_pos[pu] else 1)
                        qv0_base = 0 if q_pos[qv] > q_pos[qu] else 1
                        for k in range(-max_k, max_k + 1):
                            quk = (qu, k)
                            qvk = (qv, k + qv0_base)
                            if not (W_lo <= k + qv0_base and k + qv0_base <= W_hi):
                                continue
                            sub1 = build_subgraph_rot(rot_W, 1, set())
                            P1 = leftmost_path(sub1, u0, quk)
                            if P1 is None:
                                continue
                            sub2 = build_subgraph_rot(rot_W, 2, set(P1))
                            P2 = leftmost_path(sub2, v0, qvk)
                            if P2 is None:
                                continue
                            iters = 0
                            ok = False
                            while True:
                                iters = iters + 1
                                assert iters <= max_iter_lim
                                p2_m1 = set()
                                for vv, jj in P2:
                                    p2_m1.add((vv, jj - 1))
                                sub1 = build_subgraph_rot(rot_W, 1, p2_m1)
                                nP1 = leftmost_path(sub1, u0, quk)
                                if nP1 is None:
                                    break
                                sub2 = build_subgraph_rot(rot_W, 2, set(nP1))
                                nP2 = leftmost_path(sub2, v0, qvk)
                                if nP2 is None:
                                    break
                                if nP1 == P1 and nP2 == P2:
                                    ok = True
                                    break
                                P1 = nP1
                                P2 = nP2
                            if ok:
                                rp1 = [s]
                                for vv, _ in P1:
                                    if vv < nk:
                                        rp1.append(keep_list[k_verts[vv]])
                                rp1.append(t)
                                rp2 = [s]
                                for vv, _ in P2:
                                    if vv < nk:
                                        rp2.append(keep_list[k_verts[vv]])
                                rp2.append(t)
                                return True, ("caseB", iters, k, rp1, rp2)
    return False, None


def solve_planar_multi(n, edges, edge_colors, rot, s, t):
    # Direct edge st check
    st_color = -1
    for eid in range(len(edges)):
        u, v = edges[eid]
        if (u == s and v == t) or (u == t and v == s):
            st_color = edge_colors[eid]
            break
    # Collect colors incident to s and t
    s_cols = []
    t_cols = []
    for _, eid in rot[s]:
        c = edge_colors[eid]
        if c not in s_cols:
            s_cols.append(c)
    for _, eid in rot[t]:
        c = edge_colors[eid]
        if c not in t_cols:
            t_cols.append(c)
    if st_color != -1:
        for c in s_cols:
            if c != st_color and c in t_cols:
                adj_c = [[] for _ in range(n)]
                for eid in range(len(edges)):
                    if edge_colors[eid] == c:
                        ea, eb = edges[eid]
                        adj_c[ea].append(eb)
                        adj_c[eb].append(ea)
                p = bfs_path(adj_c, s, t, set())
                if p is not None:
                    verify_witness(n, edges, edge_colors, s, t, [s, t], p)
                    return True, ("direct", 0, 0, [s, t], p)
        return False, None
    c_st = []
    for c in s_cols:
        if c in t_cols:
            c_st.append(c)
    c_st.sort()
    for i in range(len(c_st)):
        for j in range(i + 1, len(c_st)):
            ans, info = solve_two_colors(n, edges, edge_colors, rot, s, t, c_st[i], c_st[j])
            if ans:
                verify_witness(n, edges, edge_colors, s, t, info[3], info[4])
                return True, info
    return False, None


def brute_force_multi(n, edges, edge_colors, s, t):
    cols = []
    for c in edge_colors:
        if c not in cols:
            cols.append(c)
    cols.sort()
    adj = {}
    for c in cols:
        adj[c] = [[] for _ in range(n)]
    for eid in range(len(edges)):
        u, v = edges[eid]
        c = edge_colors[eid]
        adj[c][u].append(v)
        adj[c][v].append(u)

    def all_paths(col):
        res = []
        vis = {s}

        def dfs(u, path):
            if u == t:
                res.append(tuple(path))
                return
            for w in adj[col][u]:
                if w not in vis:
                    vis.add(w)
                    path.append(w)
                    dfs(w, path)
                    path.pop()
                    vis.remove(w)

        dfs(s, [s])
        return res

    internals = {}
    for c in cols:
        ps = all_paths(c)
        if len(ps) > 0:
            internals[c] = [[v for v in p if v != s and v != t] for p in ps]
    active = sorted(internals.keys())
    for i in range(len(active)):
        for j in range(i + 1, len(active)):
            ca = active[i]
            cb = active[j]
            for s1 in internals[ca]:
                for s2 in internals[cb]:
                    if not set_intersect_nonempty(s1, s2):
                        return True
    return False


def make_annular_cylinder(R, C, rng_box, del_thresh, num_colors):
    # Pure-integer LCG generator for triangulated cylinder with s inside ring 0, t outside ring R-1.
    n = 2 + R * C
    s = 0
    t = 1
    edges = []
    ecols = []
    edge_id = {}

    def gid(r, c):
        return 2 + r * C + wrap_idx(c, C)

    def add_e(u, v):
        a = u if u < v else v
        b = v if u < v else u
        if (a, b) in edge_id:
            return edge_id[(a, b)]
        eid = len(edges)
        edges.append((a, b))
        rng_box[0] = lcg_next(rng_box[0])
        ecols.append(1 + lcg_mod(rng_box[0], num_colors))
        edge_id[(a, b)] = eid
        return eid

    rot = [[] for _ in range(n)]
    for c in range(C):
        e = add_e(s, gid(0, c))
        rot[s].append((gid(0, c), e))
    c = C - 1
    while c >= 0:
        e = add_e(t, gid(R - 1, c))
        rot[t].append((gid(R - 1, c), e))
        c = c - 1
    for r in range(R):
        for c in range(C):
            u = gid(r, c)
            nbrs = [gid(r + 1, c) if r < R - 1 else t]
            if r < R - 1:
                nbrs.append(gid(r + 1, c + 1))
            nbrs.append(gid(r, c + 1))
            nbrs.append(gid(r - 1, c) if r > 0 else s)
            if r > 0:
                nbrs.append(gid(r - 1, c - 1))
            nbrs.append(gid(r, c - 1))
            for nb in nbrs:
                e = add_e(u, nb)
                rot[u].append((nb, e))
    ne = []
    nc = []
    emap = {}
    for eid in range(len(edges)):
        rng_box[0] = lcg_next(rng_box[0])
        if lcg_mod(rng_box[0], 100) >= del_thresh:
            emap[eid] = len(ne)
            ne.append(edges[eid])
            nc.append(ecols[eid])
    nrot = [[(nb, emap[eid]) for nb, eid in rot[v] if eid in emap] for v in range(n)]
    live = [v for v in range(n) if len(nrot[v]) > 0 or v == s or v == t]
    vm = {}
    for i in range(len(live)):
        vm[live[i]] = i
    fe = [(vm[u], vm[v]) for u, v in ne]
    frot = [[(vm[nb], eid) for nb, eid in nrot[v]] for v in live]
    check_euler_planar(len(live), fe, frot)
    return len(live), fe, nc, frot, vm[s], vm[t]


def make_spiral(turns, C, block_middle):
    R = turns * C + 1
    n = 2 + R * C
    s = 0
    t = 1
    edges = []
    ecols = []
    edge_id = {}

    def gid(r, c):
        return 2 + r * C + wrap_idx(c, C)

    def add_e(u, v, col):
        a = u if u < v else v
        b = v if u < v else u
        if (a, b) in edge_id:
            return edge_id[(a, b)]
        eid = len(edges)
        edges.append((a, b))
        ecols.append(col)
        edge_id[(a, b)] = eid
        return eid

    rot = [[] for _ in range(n)]
    e0 = add_e(s, gid(0, 0), 1)
    rot[s].append((gid(0, 0), e0))
    e1 = add_e(s, gid(0, 1), 2)
    rot[s].append((gid(0, 1), e1))
    tc1 = wrap_idx(R - 1, C)
    tc2 = wrap_idx(R, C)
    c = C - 1
    while c >= 0:
        if c == tc1:
            e = add_e(t, gid(R - 1, c), 1)
            rot[t].append((gid(R - 1, c), e))
        elif c == tc2:
            e = add_e(t, gid(R - 1, c), 2)
            rot[t].append((gid(R - 1, c), e))
        c = c - 1
    # Map node id -> (r, c) without division/modulo!
    coords = {}
    for r in range(R):
        for c in range(C):
            coords[gid(r, c)] = (r, c)
    mid_r = 0
    while mid_r + mid_r + 1 < R:
        mid_r = mid_r + 1
    for r in range(R):
        for c in range(C):
            u = gid(r, c)
            nbrs = []
            if r < R - 1:
                nbrs.append(gid(r + 1, c))
                nbrs.append(gid(r + 1, c + 1))
            elif c == tc1 or c == tc2:
                nbrs.append(t)
            nbrs.append(gid(r, c + 1))
            if r > 0:
                nbrs.append(gid(r - 1, c))
                nbrs.append(gid(r - 1, c - 1))
            elif c == 0 or c == 1:
                nbrs.append(s)
            nbrs.append(gid(r, c - 1))
            for nb in nbrs:
                a = u if u < nb else nb
                b = nb if u < nb else u
                if (a, b) in edge_id:
                    e = edge_id[(a, b)]
                else:
                    if u >= 2 and nb >= 2:
                        r1, c1 = coords[u]
                        r2, c2 = coords[nb]
                        if r1 != r2 and c1 != c2:
                            lo_r = r1 if r1 < r2 else r2
                            lo_c = c1 if r1 < r2 else c2
                            if lo_c == wrap_idx(lo_r, C):
                                col = 1
                            elif lo_c == wrap_idx(lo_r + 1, C):
                                col = 2
                            else:
                                col = 1
                        elif r1 != r2:
                            col = 1
                        else:
                            col = 1 if wrap_idx(r1, 2) == 0 else 2
                        if block_middle and r == mid_r and r1 != r2:
                            col = 2
                    else:
                        col = 1
                    e = add_e(u, nb, col)
                rot[u].append((nb, e))
    check_euler_planar(n, edges, rot)
    return n, edges, ecols, rot, s, t


def run_structured():
    cases = 0

    # 1. Direct edge st (c=2 YES, c=3 YES, c=2 NO)
    e = [(0, 1), (0, 2), (2, 1)]
    r = [[(1, 0), (2, 1)], [(0, 0), (2, 2)], [(0, 1), (1, 2)]]
    check_euler_planar(3, e, r)
    ans, _ = solve_planar_multi(3, e, [1, 2, 2], r, 0, 1)
    assert ans is True
    ans, _ = solve_planar_multi(3, e, [1, 3, 3], r, 0, 1)
    assert ans is True
    ans, _ = solve_planar_multi(3, e, [1, 1, 2], r, 0, 1)
    assert ans is False
    cases = cases + 3

    # 2. Disconnected G_{12} and distinct components of G_{12}-{s,t}
    e = [(0, 2), (2, 1), (0, 3), (3, 1)]
    r = [[(2, 0), (3, 2)], [(2, 1), (3, 3)], [(0, 0), (1, 1)], [(0, 2), (1, 3)]]
    check_euler_planar(4, e, r)
    ans, info = solve_planar_multi(4, e, [1, 1, 2, 2], r, 0, 1)
    assert ans is True and info[0] == "diff_comp"
    cases = cases + 1

    # 3. Case A: both (1,2) and (2,1) orderings with dead-end tree & cut vertex
    # s=0, t=1, inner path 0-2-1 (c=1), outer path 0-3-1 (c=2), dead-end leaf 4 attached to 2 (c=1)
    e = [(0, 2), (2, 1), (0, 3), (3, 1), (2, 4)]
    r = [
        [(2, 0), (3, 2)],
        [(3, 3), (2, 1)],
        [(0, 0), (4, 4), (1, 1)],
        [(0, 2), (1, 3)],
        [(2, 4)],
    ]
    check_euler_planar(5, e, r)
    ans1, i1 = solve_planar_multi(5, e, [1, 1, 2, 2, 1], r, 0, 1)
    ans2, i2 = solve_planar_multi(5, e, [2, 2, 1, 1, 2], r, 0, 1)
    assert ans1 is True and ans2 is True and i1[0] == "diff_comp" and i2[0] == "diff_comp"
    # Add cross-edge (2,3) of color 2 so G-{s,t} is connected (forces Case A!)
    e_ca = e + [(2, 3)]
    r_ca = [
        [(2, 0), (3, 2)],
        [(3, 3), (2, 1)],
        [(0, 0), (4, 4), (1, 1), (3, 5)],
        [(0, 2), (2, 5), (1, 3)],
        [(2, 4)],
    ]
    check_euler_planar(5, e_ca, r_ca)
    ans_a1, ia1 = solve_planar_multi(5, e_ca, [1, 1, 2, 2, 1, 2], r_ca, 0, 1)
    ans_a2, ia2 = solve_planar_multi(5, e_ca, [2, 2, 1, 1, 2, 1], r_ca, 0, 1)
    assert ans_a1 is True and ia1[0] == "caseA"
    assert ans_a2 is True and ia2[0] == "caseA"
    cases = cases + 2

    # 4. Tiny 1-ring (n=5, Case B!)
    e5 = [(0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4), (2, 3), (3, 4), (4, 2)]
    r5 = [
        [(2, 0), (3, 1), (4, 2)],
        [(4, 5), (3, 4), (2, 3)],
        [(1, 3), (3, 6), (0, 0), (4, 8)],
        [(1, 4), (4, 7), (0, 1), (2, 6)],
        [(1, 5), (2, 8), (0, 2), (3, 7)],
    ]
    check_euler_planar(5, e5, r5)
    ans5, i5 = solve_planar_multi(5, e5, [1, 2, 1, 1, 2, 1, 1, 1, 1], r5, 0, 1)
    assert ans5 is True and i5[0] == "caseB"
    # 3-color version where pair (1,3) succeeds while (1,2) and (2,3) fail
    ans5c, _ = solve_planar_multi(5, e5, [1, 3, 2, 1, 3, 1, 1, 1, 1], r5, 0, 1)
    assert ans5c is True and brute_force_multi(5, e5, [1, 3, 2, 1, 3, 1, 1, 1, 1], 0, 1) is True
    cases = cases + 2

    # 5. Multi-turn winding spirals (turns=2,3,4; YES requires k=-2,-3,-4 and iters=3,4,5)
    spiral_summary = []
    for turns in (2, 3, 4):
        n_y, e_y, c_y, r_y, s_y, t_y = make_spiral(turns, 3, False)
        ans_y, info_y = solve_planar_multi(n_y, e_y, c_y, r_y, s_y, t_y)
        assert ans_y is True and info_y[0] == "caseB"
        assert info_y[2] == -turns and info_y[1] == turns + 1
        n_n, e_n, c_n, r_n, s_n, t_n = make_spiral(turns, 3, True)
        ans_n, _ = solve_planar_multi(n_n, e_n, c_n, r_n, s_n, t_n)
        assert ans_n is False
        spiral_summary.append(str(turns) + ":" + str(info_y[2]) + "/" + str(info_y[1]))
        cases = cases + 2

    print("STRUCTURED_OK cases=" + str(cases) + " spirals=" + ",".join(spiral_summary))


def main():
    run_structured()

    # 2-color random planar annular cylinders vs exact brute force (300 trials)
    rng_box = [20261226]
    yes2 = 0
    case_a2 = 0
    case_b2 = 0
    max_it2 = 0
    max_k2 = 0
    for _ in range(300):
        rng_box[0] = lcg_next(rng_box[0])
        R = 2 + lcg_mod(rng_box[0], 2)  # 2 or 3
        rng_box[0] = lcg_next(rng_box[0])
        C = 3 + lcg_mod(rng_box[0], 2)  # 3 or 4
        rng_box[0] = lcg_next(rng_box[0])
        pick = lcg_mod(rng_box[0], 3)
        del_th = 8 if pick == 0 else (15 if pick == 1 else 28)
        n, edges, ecols, rot, s, t = make_annular_cylinder(R, C, rng_box, del_th, 2)
        ans, info = solve_planar_multi(n, edges, ecols, rot, s, t)
        bf = brute_force_multi(n, edges, ecols, s, t)
        assert ans == bf
        if ans:
            yes2 = yes2 + 1
            if info[0] == "caseA":
                case_a2 = case_a2 + 1
            elif info[0] == "caseB":
                case_b2 = case_b2 + 1
                if info[1] > max_it2:
                    max_it2 = info[1]
                ak = info[2] if info[2] >= 0 else -info[2]
                if ak > max_k2:
                    max_k2 = ak
    print(
        "BRUTE_FORCE_2COL_OK trials=300 yes=" + str(yes2)
        + " caseA=" + str(case_a2) + " caseB=" + str(case_b2)
        + " max_iters=" + str(max_it2) + " max_abs_k=" + str(max_k2)
    )

    # 3-color random planar annular cylinders vs exact brute force (50 trials)
    yes3 = 0
    for _ in range(50):
        rng_box[0] = lcg_next(rng_box[0])
        R = 2
        C = 3 + lcg_mod(rng_box[0], 2)  # 3 or 4
        n, edges, ecols, rot, s, t = make_annular_cylinder(R, C, rng_box, 10, 3)
        ans, _ = solve_planar_multi(n, edges, ecols, rot, s, t)
        bf = brute_force_multi(n, edges, ecols, s, t)
        assert ans == bf
        if ans:
            yes3 = yes3 + 1
    print("BRUTE_FORCE_3COL_OK trials=50 yes=" + str(yes3))
    print("ALL_CHECKS_PASSED")


main()
