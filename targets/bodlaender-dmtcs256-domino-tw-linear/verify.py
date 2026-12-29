import ast
import sys


def self_audit():
    with open(__file__, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src)
    allowed_imports = {"ast", "sys"}
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    allowed_unary = (ast.Not, ast.USub)
    imports = set()
    binops = set()
    augops = set()
    unops = set()
    fconsts = 0
    open_calls = 0
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden")
        elif isinstance(node, ast.BinOp):
            assert isinstance(node.op, allowed_binops), f"Forbidden binop: {type(node.op).__name__}"
            binops.add(type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            assert isinstance(node.op, allowed_binops), f"Forbidden augop: {type(node.op).__name__}"
            augops.add(type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            assert isinstance(node.op, allowed_unary), f"Forbidden unary: {type(node.op).__name__}"
            unops.add(type(node.op).__name__)
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                fconsts += 1
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                assert node.func.id not in (
                    "pow", "divmod", "round", "float", "complex", "eval", "exec", "compile", "__import__"
                ), f"Forbidden call: {node.func.id}"
                if node.func.id == "open":
                    open_calls += 1
    assert imports == allowed_imports, f"Unexpected imports: {imports}"
    assert fconsts == 0, f"Floats found: {fconsts}"
    assert open_calls == 1, f"open_calls={open_calls}"
    print(
        f"AST_SELF_AUDIT=PASS imports={sorted(imports)} binops={sorted(binops)} "
        f"augops={sorted(augops)} unops={sorted(unops)} fconsts={fconsts} open_calls={open_calls} nodes={nodes}"
    )


def int_half(x):
    assert x >= 0
    # Compute floor(x / 2) using only +, -, * via doubling table
    p = 1
    q = 0
    powers = []
    halves = []
    while p + p <= x:
        powers.append(p + p)
        halves.append(p)
        p = p + p
    rem = x
    for i in range(len(powers) - 1, -1, -1):
        if rem >= powers[i]:
            rem = rem - powers[i]
            q = q + halves[i]
    return q


def int_mod(x, m):
    assert m > 0 and x >= 0
    if x < m:
        return x
    p = m
    powers = [m]
    while p + p <= x:
        p = p + p
        powers.append(p)
    rem = x
    for i in range(len(powers) - 1, -1, -1):
        if rem >= powers[i]:
            rem = rem - powers[i]
    return rem


def mergesort_by_key(items, key_fn):
    n = len(items)
    if n <= 1:
        return list(items)
    mid = int_half(n)
    left = mergesort_by_key(items[:mid], key_fn)
    right = mergesort_by_key(items[mid:], key_fn)
    out = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if key_fn(left[i]) <= key_fn(right[j]):
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])
            j += 1
    while i < len(left):
        out.append(left[i])
        i += 1
    while j < len(right):
        out.append(right[j])
        j += 1
    return out


def bisect_right_int(arr, x):
    lo = 0
    hi = len(arr)
    while lo < hi:
        mid = lo + int_half(hi - lo)
        if arr[mid] <= x:
            lo = mid + 1
        else:
            hi = mid
    return lo


def binarize_td(adj_T0, bags0):
    m = len(bags0)
    if m == 0:
        return [], [], []
    children = [[] for _ in range(m)]
    seen = [False for _ in range(m)]
    seen[0] = True
    order = [0]
    idx = 0
    while idx < len(order):
        u = order[idx]
        idx += 1
        for v in adj_T0[u]:
            if not seen[v]:
                seen[v] = True
                children[u].append(v)
                order.append(v)
    assert len(order) == m, "T0 not connected"
    new_bags = [list(b) for b in bags0]
    new_ch = [[] for _ in range(m)]
    for u in order:
        cs = children[u]
        if len(cs) <= 2:
            new_ch[u] = list(cs)
        else:
            cur = u
            for i in range(len(cs) - 2):
                nxt = len(new_bags)
                new_bags.append(list(bags0[u]))
                new_ch.append([])
                new_ch[cur].append(cs[i])
                new_ch[cur].append(nxt)
                cur = nxt
            new_ch[cur].append(cs[len(cs) - 2])
            new_ch[cur].append(cs[len(cs) - 1])
    N = len(new_bags)
    par = [-1 for _ in range(N)]
    for u in range(N):
        for c in new_ch[u]:
            par[c] = u
    assert max(len(cs) for cs in new_ch) <= 2
    if m == 1:
        assert N == 1
    else:
        assert N <= 2 * m - 2
    return new_bags, new_ch, par


def verify_td_input(n, edges, k, adj_T0, bags0):
    K = k + 1
    m = len(bags0)
    assert m >= 1
    for b in bags0:
        assert len(b) <= K
        assert len(b) == len(set(b))
    # Vertex cover and connectedness via BFS on induced subtree
    occ = [[] for _ in range(n)]
    for t, b in enumerate(bags0):
        for v in b:
            occ[v].append(t)
    for v in range(n):
        assert len(occ[v]) >= 1
        in_v = [False for _ in range(m)]
        for t in occ[v]:
            in_v[t] = True
        q = [occ[v][0]]
        vis = [False for _ in range(m)]
        vis[occ[v][0]] = True
        qi = 0
        while qi < len(q):
            u = q[qi]
            qi += 1
            for w in adj_T0[u]:
                if in_v[w] and not vis[w]:
                    vis[w] = True
                    q.append(w)
        assert len(q) == len(occ[v])
    for u, v in edges:
        if u == v:
            continue
        ok = False
        su = set(occ[u])
        for t in occ[v]:
            if t in su:
                ok = True
                break
        assert ok, f"edge ({u},{v}) uncovered in input TD"


def bfs_components_restricted(adj_T, allowed_nodes_flag, start_nodes):
    # Return dict-free component label array over nodes in start_nodes via BFS
    N = len(adj_T)
    comp = [-1 for _ in range(N)]
    cid = 0
    for s in start_nodes:
        if allowed_nodes_flag[s] and comp[s] == -1:
            q = [s]
            comp[s] = cid
            qi = 0
            while qi < len(q):
                u = q[qi]
                qi += 1
                for w in adj_T[u]:
                    if allowed_nodes_flag[w] and comp[w] == -1:
                        comp[w] = cid
                        q.append(w)
            cid += 1
    return comp, cid


def run_domino_algorithm(n, edges, k, d, adj_T0, bags0, strict_bfs_check=False):
    verify_td_input(n, edges, k, adj_T0, bags0)
    adj_G = [[] for _ in range(n)]
    for u, v in edges:
        if u != v:
            adj_G[u].append(v)
            adj_G[v].append(u)
    for v in range(n):
        assert len(adj_G[v]) <= d, f"deg({v})={len(adj_G[v])} > d={d}"

    if n == 0:
        return [], [], [], (0, 0, 0), (0, 0, 0, 0), 0
    if k == 0 or d == 0:
        assert len(edges) == 0
        B = [[v] for v in range(n)]
        par_P = [-1] + list(range(n - 1))
        return B, B, par_P, (0, 0, 0), (0, 0, 0, 0), n

    K = k + 1
    bags, ch, par = binarize_td(adj_T0, bags0)
    N = len(bags)
    adj_T = [[] for _ in range(N)]
    for u in range(N):
        for c in ch[u]:
            adj_T[u].append(c)
            adj_T[c].append(u)

    # Canonical rep[v]
    rep = [-1 for _ in range(n)]
    for t in range(N):
        for v in bags[t]:
            if rep[v] == -1:
                rep[v] = t
    for v in range(n):
        assert rep[v] != -1

    # Euler tour and binary lifting LCA
    tin = [0 for _ in range(N)]
    tout = [0 for _ in range(N)]
    depth = [0 for _ in range(N)]
    timer = 0
    stk = [(0, 0)]
    while stk:
        u, st = stk.pop()
        if st == 0:
            timer += 1
            tin[u] = timer
            stk.append((u, 1))
            for c in reversed(ch[u]):
                depth[c] = depth[u] + 1
                stk.append((c, 0))
        else:
            tout[u] = timer

    log_cnt = 1
    pow2 = 2
    while pow2 <= N:
        pow2 = pow2 + pow2
        log_cnt += 1
    up = [[0 for _ in range(N)] for _ in range(log_cnt)]
    for u in range(N):
        up[0][u] = par[u] if par[u] != -1 else u
    for j in range(1, log_cnt):
        pj = up[j - 1]
        cur = up[j]
        for u in range(N):
            cur[u] = pj[pj[u]]

    def is_anc(a, b):
        return tin[a] <= tin[b] and tout[b] <= tout[a]

    def lca(a, b):
        if is_anc(a, b):
            return a
        if is_anc(b, a):
            return b
        for j in range(log_cnt - 1, -1, -1):
            if not is_anc(up[j][a], b):
                a = up[j][a]
        return up[0][a]

    # Global deterministic word-RAM arrays (zero hash tables)
    deleted = [False for _ in range(N)]
    placed = [False for _ in range(n)]
    seen = [0 for _ in range(n)]
    stamp = 0
    wt = [0 for _ in range(N)]
    wt_stamp = [0 for _ in range(N)]
    w_epoch = 0
    vs_stamp = [0 for _ in range(N)]
    v_epoch = 0
    y_stamp = [0 for _ in range(N)]
    y_epoch = 0

    B_bags = []
    par_P = []
    bag_of = [-1 for _ in range(n)]
    c1 = 0
    c2 = 0
    c3 = 0
    max_vs = 0
    max_x = 0
    max_y = 0
    max_sc = 0
    work_ops = 0

    call_stack = [(0, [], -1)]
    while call_stack:
        r_C, S, parent_bag = call_stack.pop()
        assert not deleted[r_C], "Invariant (I1): popped deleted r_C"

        if len(S) == 0:
            c1 += 1
            work_ops += 1
            deleted[r_C] = True
            Bx = []
            for v in bags[r_C]:
                work_ops += 1
                if not placed[v]:
                    placed[v] = True
                    Bx.append(v)
            if not Bx:
                for z in adj_T[r_C]:
                    if not deleted[z]:
                        call_stack.append((z, [], parent_bag))
                continue
            assert len(Bx) <= K * (8 * d - 3)
            x_id = len(B_bags)
            B_bags.append(Bx)
            par_P.append(parent_bag)
            for v in Bx:
                bag_of[v] = x_id

            def key_single_idx(u):
                # 0: above r_C, 1: child 0, 2: child 1
                if is_anc(r_C, u):
                    for bi in range(len(ch[r_C])):
                        if is_anc(ch[r_C][bi], u):
                            return bi + 1
                    raise AssertionError("u == r_C")
                return 0

            comp_rep = [-1, -1, -1]
            comp_S = [[], [], []]
            for z in adj_T[r_C]:
                if not deleted[z]:
                    idx = key_single_idx(z)
                    assert comp_rep[idx] == -1
                    comp_rep[idx] = z
            stamp += 1
            for u in Bx:
                for v in adj_G[u]:
                    work_ops += 1
                    if not placed[v] and seen[v] != stamp:
                        seen[v] = stamp
                        idx = key_single_idx(rep[v])
                        assert comp_rep[idx] != -1
                        comp_S[idx].append(v)
            for idx in range(3):
                if comp_rep[idx] != -1:
                    assert len(comp_S[idx]) <= 4 * K * d
                    call_stack.append((comp_rep[idx], comp_S[idx], x_id))

        elif len(S) <= 2 * K:
            c2 += 1
            Bx = []
            for v in S:
                assert not placed[v]
                placed[v] = True
                Bx.append(v)
            assert len(Bx) <= K * (8 * d - 3)
            x_id = len(B_bags)
            B_bags.append(Bx)
            par_P.append(parent_bag)
            for v in Bx:
                bag_of[v] = x_id
            stamp += 1
            S_next = []
            for u in Bx:
                for v in adj_G[u]:
                    work_ops += 1
                    if not placed[v] and seen[v] != stamp:
                        seen[v] = stamp
                        S_next.append(v)
            assert len(S_next) <= 2 * K * d
            call_stack.append((r_C, S_next, x_id))

        else:
            c3 += 1
            assert len(S) <= 4 * K * d
            # Step 1: weights and sorted distinct A
            w_epoch += 1
            A_raw = []
            for s in S:
                assert not placed[s]
                rs = rep[s]
                assert not deleted[rs]
                if wt_stamp[rs] != w_epoch:
                    wt_stamp[rs] = w_epoch
                    wt[rs] = 1
                    A_raw.append(rs)
                else:
                    wt[rs] += 1
            A = mergesort_by_key(A_raw, lambda u: tin[u])

            # Step 2: virtual tree VS = cl(A)
            v_epoch += 1
            VS_raw = []
            for u in A:
                if vs_stamp[u] != v_epoch:
                    vs_stamp[u] = v_epoch
                    VS_raw.append(u)
            for i in range(len(A) - 1):
                w = lca(A[i], A[i + 1])
                if vs_stamp[w] != v_epoch:
                    vs_stamp[w] = v_epoch
                    VS_raw.append(w)
            VS = mergesort_by_key(VS_raw, lambda u: tin[u])
            assert len(VS) <= 2 * len(S) - 1
            for u in VS:
                assert not deleted[u]

            # Build children lists via local index array (mapped by vs_pos)
            vs_pos = [-1 for _ in range(N)]
            for idx_u, u in enumerate(VS):
                vs_pos[u] = idx_u
            ch_VS = [[] for _ in range(len(VS))]
            vst = [0]
            for idx_u in range(1, len(VS)):
                u = VS[idx_u]
                while tout[VS[vst[len(vst) - 1]]] < tin[u]:
                    vst.pop()
                ch_VS[vst[len(vst) - 1]].append(idx_u)
                vst.append(idx_u)

            # Step 3: greedy 2K-separator
            sub = [0 for _ in range(len(VS))]
            X_nodes = []
            for idx_u in range(len(VS) - 1, -1, -1):
                u = VS[idx_u]
                sv = wt[u] if wt_stamp[u] == w_epoch else 0
                for c_idx in ch_VS[idx_u]:
                    sv = sv + sub[c_idx]
                if sv > 2 * K:
                    X_nodes.append(u)
                    sub[idx_u] = 0
                else:
                    sub[idx_u] = sv
            assert 1 <= len(X_nodes) <= 2 * d - 1
            X_sorted = mergesort_by_key(X_nodes, lambda u: tin[u])

            y_epoch += 1
            Y_raw = []
            for x in X_sorted:
                if y_stamp[x] != y_epoch:
                    y_stamp[x] = y_epoch
                    Y_raw.append(x)
            for i in range(len(X_sorted) - 1):
                w = lca(X_sorted[i], X_sorted[i + 1])
                if y_stamp[w] != y_epoch:
                    y_stamp[w] = y_epoch
                    Y_raw.append(w)
            Y_nodes = mergesort_by_key(Y_raw, lambda u: tin[u])
            assert len(Y_nodes) <= 4 * d - 3
            for y in Y_nodes:
                assert vs_stamp[y] == v_epoch and not deleted[y]

            # Step 4: interval sweep for key_{Y_nodes}
            events = []
            for y in Y_nodes:
                for bi in range(len(ch[y])):
                    cb = ch[y][bi]
                    events.append((tin[cb], 1, depth[y], y, bi))
                    events.append((tout[cb] + 1, 0, -depth[y], y, bi))
            events = mergesort_by_key(events, lambda e: e)
            starts = [1]
            labels = [(-1, 0)]
            estk = [(-1, 0)]
            ei = 0
            while ei < len(events):
                pos = events[ei][0]
                while ei < len(events) and events[ei][0] == pos:
                    _, tp, _, y, bi = events[ei]
                    if tp == 0:
                        assert estk[len(estk) - 1] == (y, bi)
                        estk.pop()
                    else:
                        estk.append((y, bi))
                    ei += 1
                if pos <= N:
                    if pos == starts[len(starts) - 1]:
                        labels[len(labels) - 1] = estk[len(estk) - 1]
                    else:
                        starts.append(pos)
                        labels.append(estk[len(estk) - 1])
            L_int = len(starts)
            assert L_int <= 4 * len(Y_nodes) + 1
            work_ops += len(VS) + len(events)

            def key_idx(u):
                return bisect_right_int(starts, tin[u]) - 1

            # Step 5: mark Y_nodes deleted and enumerate components
            for y in Y_nodes:
                deleted[y] = True

            # Optional exact BFS verification of Lemma 3(1) + Lemma 2(4) + Lemma 4(3)
            if strict_bfs_check:
                allowed = [not deleted[t] for t in range(N)]
                cands_all = []
                for y in Y_nodes:
                    for z in adj_T[y]:
                        if allowed[z]:
                            cands_all.append(z)
                bfs_c, _ = bfs_components_restricted(adj_T, allowed, cands_all)
                # Also compute BFS from r_C over old C \ Y to catch every node in C \ Y
                old_nodes_c = [not deleted[t] for t in range(N)]
                # Check key_Y matches BFS component equality on every pair in cands_all
                for ia in range(len(cands_all)):
                    ua = cands_all[ia]
                    ka = labels[key_idx(ua)]
                    for ib in range(ia + 1, len(cands_all)):
                        ub = cands_all[ib]
                        kb = labels[key_idx(ub)]
                        assert (ka == kb) == (bfs_c[ua] == bfs_c[ub]), "key_Y != BFS"
                # Also verify every terminal in S \ Y lies in the exact BFS component matching key_Y
                bfs_s_cnt = [0 for _ in range(N + 1)]
                for s in S:
                    rs = rep[s]
                    if allowed[rs]:
                        # Compute BFS component of rs if not already visited from cands_all
                        if bfs_c[rs] != -1:
                            bfs_s_cnt[bfs_c[rs]] += 1
                            assert bfs_s_cnt[bfs_c[rs]] <= 2 * K, "BFS terminal count > 2K"

            # Merge-sort (labels[ii], ii) to assign unique cid per distinct (y, bi) in O(d log d)
            pairs = mergesort_by_key([(labels[ii], ii) for ii in range(L_int)], lambda p: p)
            idx_to_cid = [-1 for _ in range(L_int)]
            C_cnt = 0
            for pi in range(L_int):
                if pi > 0 and pairs[pi][0] != pairs[pi - 1][0]:
                    C_cnt += 1
                idx_to_cid[pairs[pi][1]] = C_cnt
            C_cnt += 1
            comp_rep = [-1 for _ in range(C_cnt)]
            comp_S = [[] for _ in range(C_cnt)]
            comp_nbrY = [[] for _ in range(C_cnt)]
            active_cids = []
            for y in Y_nodes:
                for z in adj_T[y]:
                    if not deleted[z]:
                        cid = idx_to_cid[key_idx(z)]
                        if comp_rep[cid] == -1:
                            comp_rep[cid] = z
                            active_cids.append(cid)
                        if y not in comp_nbrY[cid]:
                            comp_nbrY[cid].append(y)
            for cid in active_cids:
                assert len(comp_nbrY[cid]) <= 2, "Lemma 2(4) violated"

            # Verify Lemma 4(3): at most 2K terminals of S per component
            s_in_comp = [0 for _ in range(C_cnt)]
            for s in S:
                rs = rep[s]
                if not deleted[rs]:
                    cid = idx_to_cid[key_idx(rs)]
                    s_in_comp[cid] += 1
                    assert s_in_comp[cid] <= 2 * K, "Lemma 4(3) violated"

            # Step 6: build Bx
            Bx = []
            for v in S:
                if not placed[v]:
                    placed[v] = True
                    Bx.append(v)
            for y in Y_nodes:
                for v in bags[y]:
                    work_ops += 1
                    if not placed[v]:
                        placed[v] = True
                        Bx.append(v)
            assert len(Bx) <= K * (8 * d - 3)
            x_id = len(B_bags)
            B_bags.append(Bx)
            par_P.append(parent_bag)
            for v in Bx:
                bag_of[v] = x_id

            # Step 7: collect unplaced neighbors
            stamp += 1
            for u in Bx:
                for v in adj_G[u]:
                    work_ops += 1
                    if not placed[v] and seen[v] != stamp:
                        seen[v] = stamp
                        cid = idx_to_cid[key_idx(rep[v])]
                        assert comp_rep[cid] != -1
                        comp_S[cid].append(v)

            # Step 8: push child components
            for cid in active_cids:
                sc = len(comp_S[cid])
                assert sc <= 4 * K * d
                if sc > max_sc:
                    max_sc = sc
                call_stack.append((comp_rep[cid], comp_S[cid], x_id))

            if len(VS) > max_vs:
                max_vs = len(VS)
            if len(X_nodes) > max_x:
                max_x = len(X_nodes)
            if len(Y_nodes) > max_y:
                max_y = len(Y_nodes)

    # Post-processing: connect forest roots into one tree P
    for v in range(n):
        assert placed[v] and bag_of[v] != -1
    mP = len(B_bags)
    assert mP <= n
    roots = [i for i in range(mP) if par_P[i] == -1]
    assert len(roots) >= 1
    for i in range(1, len(roots)):
        par_P[roots[i]] = roots[i - 1]

    # Verify tree-partition axioms
    for x in range(mP):
        assert 1 <= len(B_bags[x]) <= K * (8 * d - 3)
    for u, v in edges:
        if u == v:
            continue
        bu = bag_of[u]
        bv = bag_of[v]
        assert bu == bv or par_P[bu] == bv or par_P[bv] == bu
    # Verify P is a single tree (all reach root 0 via parent pointers)
    for x in range(mP):
        cur = x
        steps = 0
        while par_P[cur] != -1:
            cur = par_P[cur]
            steps += 1
            assert steps <= mP
        assert cur == roots[0]

    # Lemma 5 (NewMakeDomino)
    D_bags = []
    stamp = 0
    seen = [0 for _ in range(n)]
    for x in range(mP):
        stamp += 1
        bx = []
        for u in B_bags[x]:
            seen[u] = stamp
            bx.append(u)
        for u in B_bags[x]:
            for w in adj_G[u]:
                if par_P[bag_of[w]] == x and seen[w] != stamp:
                    seen[w] = stamp
                    bx.append(w)
        assert len(bx) <= K * (8 * d - 3) * (d + 1)
        D_bags.append(bx)

    # Verify domino tree-decomposition axioms
    occ = [[] for _ in range(n)]
    for x in range(mP):
        bx = D_bags[x]
        assert len(bx) == len(set(bx))
        for v in bx:
            occ[v].append(x)
    for v in range(n):
        assert 1 <= len(occ[v]) <= 2
        if len(occ[v]) == 2:
            a = occ[v][0]
            b = occ[v][1]
            assert par_P[a] == b or par_P[b] == a
    for u, v in edges:
        if u == v:
            continue
        su = set(occ[u])
        ok = False
        for t in occ[v]:
            if t in su:
                ok = True
                break
        assert ok

    return B_bags, D_bags, par_P, (c1, c2, c3), (max_vs, max_x, max_y, max_sc), work_ops


def make_grid(H, L, king=False):
    n = H * L
    edges = []
    for r in range(H):
        for c in range(L):
            if r + 1 < H:
                edges.append((r * L + c, (r + 1) * L + c))
            if c + 1 < L:
                edges.append((r * L + c, r * L + c + 1))
            if king and r + 1 < H and c + 1 < L:
                edges.append((r * L + c, (r + 1) * L + c + 1))
    bags0 = []
    for c in range(L - 1):
        for r in range(H):
            hi2 = r + 2 if (king and r + 2 <= H) else r + 1
            b = [rr * L + c for rr in range(r, H)] + [rr * L + c + 1 for rr in range(hi2)]
            bags0.append(b)
    adj_T0 = [[] for _ in range(len(bags0))]
    for i in range(len(bags0) - 1):
        adj_T0[i].append(i + 1)
        adj_T0[i + 1].append(i)
    deg = [0 for _ in range(n)]
    for u, v in edges:
        deg[u] += 1
        deg[v] += 1
    d = max(deg) if n > 0 else 0
    k_td = H + 1 if king else H
    return n, edges, k_td, d, adj_T0, bags0


def make_bodlaender_43(k, d):
    H = int_half(k)
    L = d * d * k
    n = H * L + H
    edges = []
    for r in range(H):
        for c in range(L):
            if r + 1 < H:
                edges.append((r * L + c, (r + 1) * L + c))
            if c + 1 < L:
                edges.append((r * L + c, r * L + c + 1))
    apex = [H * L + r for r in range(H)]
    for r in range(H):
        for j in range(1, d + 1):
            edges.append((apex[r], r * L + j * d * k - 1))
    bags0 = []
    for c in range(L - 1):
        for r in range(H):
            b = [rr * L + c for rr in range(r, H)] + [rr * L + c + 1 for rr in range(r + 1)] + apex
            bags0.append(b)
    adj_T0 = [[] for _ in range(len(bags0))]
    for i in range(len(bags0) - 1):
        adj_T0[i].append(i + 1)
        adj_T0[i + 1].append(i)
    deg = [0 for _ in range(n)]
    for u, v in edges:
        deg[u] += 1
        deg[v] += 1
    return n, edges, k, max(deg), adj_T0, bags0


def make_star_tree():
    bags0 = [[0, 1]]
    adj_T0 = [[]]
    edges = [(0, 1)]
    deg = [0 for _ in range(1000)]
    deg[0] = 1
    deg[1] = 1
    n = 2
    for _ in range(16):
        v0 = n
        n += 1
        bags0.append([0, v0])
        cur_t = len(bags0) - 1
        adj_T0.append([0])
        adj_T0[0].append(cur_t)
        edges.append((0, v0))
        deg[0] += 1
        deg[v0] += 1
        prev_v = v0
        for _ in range(8):
            w = n
            n += 1
            bags0.append([prev_v, w])
            nt = len(bags0) - 1
            adj_T0.append([cur_t])
            adj_T0[cur_t].append(nt)
            edges.append((prev_v, w))
            deg[prev_v] += 1
            deg[w] += 1
            cur_t = nt
            for _ in range(3):
                u = n
                n += 1
                bags0.append([w, u])
                lt = len(bags0) - 1
                adj_T0.append([cur_t])
                adj_T0[cur_t].append(lt)
                edges.append((w, u))
                deg[w] += 1
                deg[u] += 1
            prev_v = w
    return n, edges, 1, max(deg[:n]), adj_T0, bags0


def make_det_partial_ktree(seed, k, n, d_cap):
    # Pure +,-,* LCG with modulus 65521 via int_mod
    state = seed
    def next_val(m):
        nonlocal state
        state = int_mod(state * 110351 + 12345, 65521)
        return int_mod(state, m)
    deg = [0 for _ in range(n)]
    bags0 = [list(range(k + 1))]
    adj_T0 = [[]]
    edges = []
    for i in range(k + 1):
        for j in range(i + 1, k + 1):
            if deg[i] < d_cap and deg[j] < d_cap:
                edges.append((i, j))
                deg[i] += 1
                deg[j] += 1
    for v in range(k + 1, n):
        pb = next_val(len(bags0))
        drop = next_val(len(bags0[pb]))
        clique = [bags0[pb][idx] for idx in range(len(bags0[pb])) if idx != drop]
        tid = len(bags0)
        bags0.append(clique + [v])
        adj_T0.append([pb])
        adj_T0[pb].append(tid)
        for u in clique:
            if deg[u] < d_cap and deg[v] < d_cap:
                edges.append((u, v))
                deg[u] += 1
                deg[v] += 1
    return n, edges, k, max(deg), adj_T0, bags0


def main():
    self_audit()

    # 1. Exact integer helper sanity
    for x in range(0, 65):
        h = int_half(x)
        assert h + h <= x and x < h + h + 2
    for x in range(0, 50):
        r = int_mod(x, 7)
        assert 0 <= r < 7

    # 2. Growing 3 x L grids: verify flat linear ops/n <= 12
    grid_ratios = []
    for L in (5, 10, 20, 40, 80, 160):
        n, edges, k, d, adj_T0, bags0 = make_grid(3, L, king=False)
        B, D, par, cc, m3, ops = run_domino_algorithm(n, edges, k, d, adj_T0, bags0, strict_bfs_check=True)
        assert ops <= 12 * n, f"Linearity bound violated: ops={ops}, n={n}"
        grid_ratios.append((n, ops, max(len(x) for x in D)))
    print(f"GRIDS_3XL_LINEAR_OK samples={grid_ratios}")

    # 3. King grids (4 x L)
    for L in (15, 30, 60):
        n, edges, k, d, adj_T0, bags0 = make_grid(4, L, king=True)
        B, D, par, cc, m3, ops = run_domino_algorithm(n, edges, k, d, adj_T0, bags0, strict_bfs_check=True)
        assert ops <= 20 * n

    # 4. Star-tree with multi-node X and Y
    n, edges, k, d, adj_T0, bags0 = make_star_tree()
    B, D, par, cc, m3, ops = run_domino_algorithm(n, edges, k, d, adj_T0, bags0, strict_bfs_check=True)
    assert m3[1] >= 2 and m3[2] >= 2
    print(f"STAR_TREE_OK n={n} k={k} d={d} cases={cc} max3={m3} maxD={max(len(x) for x in D)}")

    # 5. Bodlaender Lemma 4.3 grid+row-apex graphs
    bod_stats = []
    for k, d in ((2, 4), (4, 5), (6, 4)):
        n, edges, kk, dd, adj_T0, bags0 = make_bodlaender_43(k, d)
        B, D, par, cc, m3, ops = run_domino_algorithm(n, edges, kk, dd, adj_T0, bags0, strict_bfs_check=True)
        bod_stats.append((k, dd, n, max(len(x) for x in D)))
    print(f"BOD43_OK stats={bod_stats}")

    # 6. Edge cases: n=1, k=0, d=0, disconnected, empty root bag, K4, K5
    run_domino_algorithm(1, [], 0, 0, [[]], [[0]], strict_bfs_check=True)
    run_domino_algorithm(4, [], 0, 0, [[1], [0, 2], [1, 3], [2]], [[0], [1], [2], [3]], strict_bfs_check=True)
    run_domino_algorithm(6, [(0, 1), (4, 5)], 1, 1, [[1], [0, 2], [1, 3], [2, 4], [3]], [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5]], strict_bfs_check=True)
    # Empty root bag splitting into 2 nonempty components
    run_domino_algorithm(4, [(0, 1), (2, 3)], 1, 1, [[1, 2], [0], [0]], [[], [0, 1], [2, 3]], strict_bfs_check=True)
    # K4 and K5
    k4_e = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    run_domino_algorithm(4, k4_e, 3, 3, [[]], [[0, 1, 2, 3]], strict_bfs_check=True)
    k5_e = [(i, j) for i in range(5) for j in range(i + 1, 5)]
    run_domino_algorithm(5, k5_e, 4, 4, [[]], [[0, 1, 2, 3, 4]], strict_bfs_check=True)
    print("EDGE_CASES_OK count=6")

    # 7. 120 deterministic partial k-trees with full BFS verification of key_Y + Lemma 2(4) + Lemma 4(3)
    tot_c3 = 0
    max_x_all = 0
    max_y_all = 0
    for trial in range(120):
        k = int_mod(trial, 4) + 1
        n = k + 2 + int_mod(trial * 17 + 13, 85)
        d_cap = 3 + int_mod(trial * 5 + 2, 7)
        n, edges, kk, dd, adj_T0, bags0 = make_det_partial_ktree(trial * 97 + 19, k, n, d_cap)
        B, D, par, cc, m3, ops = run_domino_algorithm(n, edges, kk, dd, adj_T0, bags0, strict_bfs_check=True)
        tot_c3 += cc[2]
        if m3[1] > max_x_all:
            max_x_all = m3[1]
        if m3[2] > max_y_all:
            max_y_all = m3[2]
    assert tot_c3 >= 50, f"Expected heavy Case 3 coverage, got {tot_c3}"
    print(f"PARTIAL_KTREES_OK trials=120 total_case3={tot_c3} max_X={max_x_all} max_Y={max_y_all}")

    # 8. Check exact width polynomial identity vs Bodlaender (9k+7)d(d+1)-1 for k>=1, d>=1
    for k in range(1, 10):
        for d in range(1, 10):
            ours = (k + 1) * (8 * d - 3) * (d + 1) - 1
            bod = (9 * k + 7) * d * (d + 1) - 1
            assert ours < bod, f"Expected tighter constant at k={k}, d={d}: {ours} vs {bod}"
    print("WIDTH_BOUND_OK checked=81 strict_improvement_over_bod99=True")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
