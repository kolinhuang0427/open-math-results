import ast


# =============================================================================
# 1. Pure-Integer AST Self-Audit (imports == ['ast']; +, -, * only)
# =============================================================================

def ast_self_audit(filepath):
    with open(filepath, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=filepath)

    allowed_imports = {"ast"}
    found_imports = set()
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    allowed_unaryops = (ast.USub, ast.Not)
    forbidden_calls = {"eval", "exec", "compile", "__import__"}

    node_count = 0
    for node in ast.walk(tree):
        node_count = node_count + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                found_imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden: " + str(node.module))
        elif isinstance(node, ast.BinOp):
            if not isinstance(node.op, allowed_binops):
                raise AssertionError("Forbidden BinOp: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            if not isinstance(node.op, allowed_binops):
                raise AssertionError("Forbidden AugAssign: " + type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            if not isinstance(node.op, allowed_unaryops):
                raise AssertionError("Forbidden UnaryOp: " + type(node.op).__name__)
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError("Float/complex literal forbidden: " + repr(node.value))
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in forbidden_calls:
                raise AssertionError("Forbidden call: " + node.func.id)

    if found_imports != allowed_imports:
        raise AssertionError(
            "Import set mismatch: found=" + str(sorted(found_imports))
            + " expected=" + str(sorted(allowed_imports))
        )
    print("AST_SELF_AUDIT=PASS imports=" + str(sorted(found_imports)) + " nodes=" + str(node_count))


# =============================================================================
# 2. Pure-Integer Arithmetic Helpers (+, -, * only)
# =============================================================================

def rem_pos(x, m):
    """Exact non-negative remainder of x >= 0 modulo m > 0 using only +, -."""
    if x < 0 or m <= 0:
        raise AssertionError("rem_pos domain error")
    if x < m:
        return x
    powers = [m]
    cur = m
    while cur + cur <= x:
        cur = cur + cur
        powers.append(cur)
    idx = len(powers) - 1
    while idx >= 0:
        p = powers[idx]
        if x >= p:
            x = x - p
        idx = idx - 1
    return x


class DetRng:
    """Deterministic pure-integer PRNG using only +, -, *."""

    def __init__(self, seed):
        self.mod = 2147483647
        self.state = rem_pos(seed, self.mod)
        if self.state == 0:
            self.state = 1234567

    def next_int(self):
        # 48271 * state mod (2^31 - 1) using exact rem_pos
        self.state = rem_pos(48271 * self.state + 17, self.mod)
        return self.state

    def randrange(self, bound):
        return rem_pos(self.next_int(), bound)

    def shuffle(self, arr):
        i = len(arr) - 1
        while i > 0:
            j = self.randrange(i + 1)
            tmp = arr[i]
            arr[i] = arr[j]
            arr[j] = tmp
            i = i - 1


# =============================================================================
# 3. Direct Definition Checks (both H = K U T and G = H_bar = I U Q)
# =============================================================================

def make_adj(n, edges):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        if u != v:
            adj[u].add(v)
            adj[v].add(u)
    return adj


def complement_adj(n, adj):
    all_v = set(range(n))
    comp = []
    for u in range(n):
        c = all_v.difference(adj[u])
        if u in c:
            c.remove(u)
        comp.append(c)
    return comp


def is_clique(adj, verts):
    vl = list(verts)
    k = len(vl)
    for i in range(k):
        u = vl[i]
        nu = adj[u]
        for j in range(i + 1, k):
            if vl[j] not in nu:
                return False
    return True


def is_independent_set(adj, verts):
    vl = list(verts)
    k = len(vl)
    for i in range(k):
        u = vl[i]
        nu = adj[u]
        for j in range(i + 1, k):
            if vl[j] in nu:
                return False
    return True


def is_tp_deg_forest(adj, verts):
    """Exact O(|V_T|^2) trivially perfect ((C4, P4)-free) test via degree-descending rooted forest."""
    vlist = list(verts)
    k = len(vlist)
    if k <= 3:
        return True
    vset = set(vlist)
    buckets = [[] for _ in range(k)]
    for u in vlist:
        d = 0
        for w in adj[u]:
            if w in vset and w != u:
                d = d + 1
        buckets[d].append(u)
    order = []
    d = k - 1
    while d >= 0:
        for u in buckets[d]:
            order.append(u)
        d = d - 1
    pos = {}
    for i in range(k):
        pos[order[i]] = i
    parent = [-1] * k
    depth = [0] * k
    in_nb = [False] * k
    for i in range(k):
        u = order[i]
        cnt = 0
        p = -1
        earlier = []
        for w in adj[u]:
            if w in vset:
                pw = pos[w]
                if pw < i:
                    in_nb[pw] = True
                    earlier.append(pw)
                    cnt = cnt + 1
                    if pw > p:
                        p = pw
        if cnt > 0:
            ok = (cnt == depth[p] + 1)
            if ok:
                cur = p
                while cur != -1:
                    if not in_nb[cur]:
                        ok = False
                        break
                    cur = parent[cur]
            for pw in earlier:
                in_nb[pw] = False
            if not ok:
                return False
            parent[i] = p
            depth[i] = depth[p] + 1
    return True


def is_tp_4tuple(adj, verts):
    """Direct definition check: no induced C4 or P4 among all 4-vertex subsets."""
    vl = list(verts)
    m = len(vl)
    for a in range(m):
        va = vl[a]
        na = adj[va]
        for b in range(a + 1, m):
            vb = vl[b]
            nb = adj[vb]
            eab = 1 if vb in na else 0
            for c in range(b + 1, m):
                vc = vl[c]
                nc = adj[vc]
                eac = 1 if vc in na else 0
                ebc = 1 if vc in nb else 0
                for d in range(c + 1, m):
                    vd = vl[d]
                    ead = 1 if vd in na else 0
                    ebd = 1 if vd in nb else 0
                    ecd = 1 if vd in nc else 0
                    ec = eab + eac + ead + ebc + ebd + ecd
                    if ec == 3 or ec == 4:
                        degs = sorted([
                            eab + eac + ead,
                            eab + ebc + ebd,
                            eac + ebc + ecd,
                            ead + ebd + ecd,
                        ])
                        if (ec == 4 and degs == [2, 2, 2, 2]) or (ec == 3 and degs == [1, 1, 2, 2]):
                            return False
    return True


def is_2k2_p4_free_4tuple(adj, verts):
    """Direct definition check in G: no induced 2K2 or P4 among all 4-vertex subsets."""
    vl = list(verts)
    m = len(vl)
    for a in range(m):
        va = vl[a]
        na = adj[va]
        for b in range(a + 1, m):
            vb = vl[b]
            nb = adj[vb]
            eab = 1 if vb in na else 0
            for c in range(b + 1, m):
                vc = vl[c]
                nc = adj[vc]
                eac = 1 if vc in na else 0
                ebc = 1 if vc in nb else 0
                for d in range(c + 1, m):
                    vd = vl[d]
                    ead = 1 if vd in na else 0
                    ebd = 1 if vd in nb else 0
                    ecd = 1 if vd in nc else 0
                    ec = eab + eac + ead + ebc + ebd + ecd
                    if ec == 2 or ec == 3:
                        degs = sorted([
                            eab + eac + ead,
                            eab + ebc + ebd,
                            eac + ebc + ecd,
                            ead + ebd + ecd,
                        ])
                        if (ec == 2 and degs == [1, 1, 1, 1]) or (ec == 3 and degs == [1, 1, 2, 2]):
                            return False
    return True


def verify_both_witnesses(n, adjH, K, check_4tuple=True):
    """Verify K U T is valid (K, Free(C4,P4)) in H AND (O, Free(2K2,P4)) in G = H_bar."""
    Kset = set(K)
    Tset = set(range(n)).difference(Kset)
    if not is_clique(adjH, Kset):
        raise AssertionError("Witness K is not a clique in H")
    if not is_tp_deg_forest(adjH, Tset):
        raise AssertionError("Witness T is not TP in H")
    if check_4tuple:
        if not is_tp_4tuple(adjH, Tset):
            raise AssertionError("Witness T fails 4-tuple (C4,P4)-free check in H")
        adjG = complement_adj(n, adjH)
        if not is_independent_set(adjG, Kset):
            raise AssertionError("Witness I=K is not independent in G=H_bar")
        if not is_2k2_p4_free_4tuple(adjG, Tset):
            raise AssertionError("Witness Q=T fails 4-tuple (2K2,P4)-free check in G=H_bar")


def is_cobipartite(adj, verts):
    vl = list(verts)
    m = len(vl)
    col = [-1] * m
    for i in range(m):
        if col[i] != -1:
            continue
        col[i] = 0
        q = [i]
        while q:
            u = q.pop()
            nu = adj[vl[u]]
            for v in range(m):
                if v != u and vl[v] not in nu:
                    if col[v] == -1:
                        col[v] = 1 - col[u]
                        q.append(v)
                    elif col[v] == col[u]:
                        return False
    return True


# =============================================================================
# 4. Chordality, MCS-M Minimal Triangulation, and Maximal Cliques
# =============================================================================

def is_chordal_mcs(n, adj):
    """Exact chordality test via MCS + PEO verification (Rose-Tarjan-Lueker / Tarjan-Yannakakis)."""
    if n <= 3:
        return True
    label = [0] * n
    numbered = [False] * n
    peo = [0] * n
    idx = n - 1
    while idx >= 0:
        best_v = -1
        best_l = -1
        for u in range(n):
            if not numbered[u] and label[u] > best_l:
                best_l = label[u]
                best_v = u
        peo[idx] = best_v
        numbered[best_v] = True
        for w in adj[best_v]:
            if not numbered[w]:
                label[w] = label[w] + 1
        idx = idx - 1
    pos = [0] * n
    for i in range(n):
        pos[peo[i]] = i
    # Check PEO: for every v, its later neighbors form a clique
    for i in range(n):
        v = peo[i]
        later = [u for u in adj[v] if pos[u] > i]
        if len(later) >= 2:
            # Find earliest later neighbor w; check all other later neighbors are adj to w
            w = min(later, key=lambda x: pos[x])
            nw = adj[w]
            for u in later:
                if u != w and u not in nw:
                    return False
    return True


def mcs_m(n, adj, tie_key=None):
    """MCS-M minimal triangulation (Berry-Blair-Heggernes-Peyton 2004)."""
    if tie_key is None:
        tie_key = list(range(n))
    label = [0] * n
    numbered = [False] * n
    peo = [0] * n
    fill = [set(adj[i]) for i in range(n)]
    idx = n - 1
    while idx >= 0:
        best_v = -1
        best_l = -1
        best_t = -1
        for u in range(n):
            if not numbered[u]:
                lu = label[u]
                tu = tie_key[u]
                if lu > best_l or (lu == best_l and tu > best_t):
                    best_l = lu
                    best_t = tu
                    best_v = u
        v = best_v
        peo[idx] = v
        numbered[v] = True
        reach = set()
        for u in adj[v]:
            if not numbered[u]:
                reach.add(u)
        by_lbl = {}
        for u in range(n):
            if not numbered[u] and u not in reach and label[u] > 0:
                lu = label[u]
                if lu not in by_lbl:
                    by_lbl[lu] = []
                by_lbl[lu].append(u)
        for L in by_lbl:
            vis = {v}
            q = [v]
            while q:
                cur = q.pop()
                for nxt in adj[cur]:
                    if not numbered[nxt] and nxt not in vis:
                        if label[nxt] < L:
                            vis.add(nxt)
                            q.append(nxt)
                        elif label[nxt] == L:
                            reach.add(nxt)
        for u in reach:
            label[u] = label[u] + 1
            fill[v].add(u)
            fill[u].add(v)
        idx = idx - 1
    return fill, peo


def verify_minimal_triangulation(n, adj, fill):
    """Verify fill is a chordal supergraph of adj and deleting ANY single fill edge breaks chordality."""
    for u in range(n):
        if not adj[u].issubset(fill[u]):
            raise AssertionError("Fill graph is not a supergraph of H")
    if not is_chordal_mcs(n, fill):
        raise AssertionError("Fill graph is not chordal")
    fill_edges = []
    for u in range(n):
        for v in fill[u]:
            if u < v and v not in adj[u]:
                fill_edges.append((u, v))
    for u, v in fill_edges:
        fill[u].remove(v)
        fill[v].remove(u)
        still_chordal = is_chordal_mcs(n, fill)
        fill[u].add(v)
        fill[v].add(u)
        if still_chordal:
            raise AssertionError("Non-minimal fill edge found: " + str((u, v)))
    return len(fill_edges)


def maximal_cliques_chordal(n, fill, peo):
    pos = [0] * n
    for i in range(n):
        pos[peo[i]] = i
    cliques = []
    for i in range(n):
        v = peo[i]
        c = frozenset([v] + [u for u in fill[v] if pos[u] > i])
        cliques.append(c)
    max_cliques = []
    seen = set()
    for c in cliques:
        if c in seen:
            continue
        is_sub = False
        for other in cliques:
            if len(c) < len(other) and c.issubset(other):
                is_sub = True
                break
        if not is_sub:
            seen.add(c)
            max_cliques.append(c)
    return max_cliques


# =============================================================================
# 5. Pure-Integer Tarjan 2-SAT (no bitwise ops: lit in 0..nvars-1 = True, nvars..2*nvars-1 = False)
# =============================================================================

def solve_2sat_assign(nvars, clauses):
    N = nvars + nvars
    g = [[] for _ in range(N)]

    def neg(lit):
        if lit < nvars:
            return lit + nvars
        return lit - nvars

    for a, b in clauses:
        g[neg(a)].append(b)
        g[neg(b)].append(a)

    idx = 0
    indices = [-1] * N
    low = [0] * N
    onstack = [False] * N
    st = []
    comp = [-1] * N
    cid = 0

    for start in range(N):
        if indices[start] != -1:
            continue
        call_st = [(start, 0)]
        indices[start] = idx
        low[start] = idx
        idx = idx + 1
        st.append(start)
        onstack[start] = True
        while call_st:
            u, ei = call_st[-1]
            if ei < len(g[u]):
                call_st[-1] = (u, ei + 1)
                w = g[u][ei]
                if indices[w] == -1:
                    indices[w] = idx
                    low[w] = idx
                    idx = idx + 1
                    st.append(w)
                    onstack[w] = True
                    call_st.append((w, 0))
                elif onstack[w] and indices[w] < low[u]:
                    low[u] = indices[w]
            else:
                call_st.pop()
                if call_st:
                    p = call_st[-1][0]
                    if low[u] < low[p]:
                        low[p] = low[u]
                if low[u] == indices[u]:
                    while True:
                        w = st.pop()
                        onstack[w] = False
                        comp[w] = cid
                        if w == u:
                            break
                    cid = cid + 1

    assign = [False] * nvars
    for i in range(nvars):
        if comp[i] == comp[i + nvars]:
            return None
        assign[i] = (comp[i] < comp[i + nvars])
    return assign


# =============================================================================
# 6. Fast O(n^3) Wolk Clique-Cover Checker & Exact Polynomial-Time Algorithm
# =============================================================================

def check_clique_cover_fast(n, adj, M):
    """Exact O(n^3) 2-SAT check: does M admit K U S with K, S cliques and F U S TP?"""
    Mlist = sorted(M)
    Mset = set(Mlist)
    F = [v for v in range(n) if v not in Mset]
    Fset = set(F)
    if not is_cobipartite(adj, Mlist):
        return None
    if not is_tp_deg_forest(adj, Fset):
        return None
    m = len(Mlist)
    if m == 0:
        return set()

    NF_f = {}
    for f in F:
        s = adj[f].intersection(Fset)
        s.add(f)
        NF_f[f] = s
    NF_u = [adj[u].intersection(Fset) for u in Mlist]

    clauses = []
    # (C1) Non-edges in M => XOR: (~u OR ~v) AND (u OR v)
    for i in range(m):
        u = Mlist[i]
        nu_all = adj[u]
        for j in range(i + 1, m):
            if Mlist[j] not in nu_all:
                clauses.append((i + m, j + m))
                clauses.append((i, j))

    # (C2) 1-clauses: H[F U {u}] must be TP if u in S
    ok1 = [True] * m
    D_u = [None] * m
    for i in range(m):
        if not is_tp_deg_forest(adj, Fset.union({Mlist[i]})):
            clauses.append((i, i))
            ok1[i] = False
        else:
            nu = NF_u[i]
            D_u[i] = {f for f in nu if NF_f[f].issubset(nu)}

    # (C3) 2-clauses via Wolk's fast O(n) comparability test for adjacent u, v in M
    for i in range(m):
        if not ok1[i]:
            continue
        u = Mlist[i]
        nu = NF_u[i]
        du = D_u[i]
        nu_all = adj[u]
        for j in range(i + 1, m):
            if not ok1[j]:
                continue
            v = Mlist[j]
            if v not in nu_all:
                continue
            nv = NF_u[j]
            dv = D_u[j]
            tp_ok = False
            if nu.issubset(nv) and nv.difference(nu).issubset(dv):
                tp_ok = True
            elif nv.issubset(nu) and nu.difference(nv).issubset(du):
                tp_ok = True
            if not tp_ok:
                clauses.append((i, j))

    assign = solve_2sat_assign(m, clauses)
    if assign is None:
        return None
    return {Mlist[i] for i in range(m) if assign[i]}


def check_clique_cover_naive(n, adj, M):
    """Reference O(n^4) check using direct is_tp_deg_forest(F U {u, v})."""
    Mlist = sorted(M)
    Mset = set(Mlist)
    Fset = set(range(n)).difference(Mset)
    if not is_cobipartite(adj, Mlist) or not is_tp_deg_forest(adj, Fset):
        return None
    m = len(Mlist)
    if m == 0:
        return set()
    clauses = []
    for i in range(m):
        for j in range(i + 1, m):
            if Mlist[j] not in adj[Mlist[i]]:
                clauses.append((i + m, j + m))
                clauses.append((i, j))
    for i in range(m):
        if not is_tp_deg_forest(adj, Fset.union({Mlist[i]})):
            clauses.append((i, i))
    for i in range(m):
        for j in range(i + 1, m):
            if Mlist[j] in adj[Mlist[i]]:
                if not is_tp_deg_forest(adj, Fset.union({Mlist[i], Mlist[j]})):
                    clauses.append((i, j))
    assign = solve_2sat_assign(m, clauses)
    if assign is None:
        return None
    return {Mlist[i] for i in range(m) if assign[i]}


def solve_ktp_poly(n, adj):
    """Exact polynomial-time O(n^10) decision + construction algorithm for (K, Free(C4, P4))."""
    if is_tp_deg_forest(adj, range(n)):
        return set(), "Stage0_TP"
    K = check_clique_cover_fast(n, adj, set(range(n)))
    if K is not None:
        return K, "Stage0_cobip"

    tested = set()

    def try_M(M):
        Mf = frozenset(M)
        if Mf in tested:
            return None
        tested.add(Mf)
        return check_clique_cover_fast(n, adj, Mf)

    fillH, peoH = mcs_m(n, adj)
    F0 = maximal_cliques_chordal(n, fillH, peoH)

    # Stage 1a: M_H in F0
    for MH in F0:
        K = try_M(MH)
        if K is not None:
            return K, "Stage1_MH"

    # Precompute Y_e for all unordered non-edges e = (u, v) with u < v
    non_edges = []
    for u in range(n):
        nu = adj[u]
        for v in range(u + 1, n):
            if v not in nu:
                non_edges.append((u, v))

    Y_map = {}
    for u, v in non_edges:
        B = frozenset(adj[u].intersection(adj[v]))
        # Stage 1b: B_e itself
        K = try_M(B)
        if K is not None:
            return K, "Stage1_Be"
        D = [w for w in range(n) if w not in B]
        d_idx = {}
        for i in range(len(D)):
            d_idx[D[i]] = i
        nd = len(D)
        adjD = [set() for _ in range(nd)]
        for i in range(nd):
            a = D[i]
            for b in adj[a]:
                if b in d_idx:
                    adjD[i].add(d_idx[b])
        fillD, peoD = mcs_m(nd, adjD)
        Ys = [B]
        for Ml in maximal_cliques_chordal(nd, fillD, peoD):
            Ys.append(frozenset(B.union({D[i] for i in Ml})))
        Y_map[(u, v)] = Ys

    # Stage 2: Y_1 and M_H cap Y_1
    for e1 in non_edges:
        for Y1 in Y_map[e1]:
            K = try_M(Y1)
            if K is not None:
                return K, "Stage2_Y1"
            for MH in F0:
                K = try_M(MH.intersection(Y1))
                if K is not None:
                    return K, "Stage2_MH_Y1"

    # Stage 3 (Case 4c): M_H cap Y_1 cap Y_2
    for MH in F0:
        for e1 in non_edges:
            u1, v1 = e1
            if u1 not in MH or v1 not in MH:
                continue
            nu1 = adj[u1]
            for Y1 in Y_map[e1]:
                Z1 = MH.intersection(Y1)
                for z2 in Z1:
                    if z2 == u1 or z2 in nu1:
                        continue
                    e2 = (u1, z2) if u1 < z2 else (z2, u1)
                    for Y2 in Y_map[e2]:
                        K = try_M(Z1.intersection(Y2))
                        if K is not None:
                            return K, "Stage3_MH_Y1_Y2"

    # Stage 4 (Case 5ii): Y_1 cap Y_2 cap Y_3 for non-edges e1, e2 inside some MH (deduplicated: <= O(n^4) pairs => O(n^7) candidates)
    seen_e_pairs = set()
    for MH in F0:
        ne_MH = [(u, v) for (u, v) in non_edges if u in MH and v in MH]
        cnt = len(ne_MH)
        for idx1 in range(cnt):
            e1 = ne_MH[idx1]
            u1 = e1[0]
            nu1 = adj[u1]
            for idx2 in range(idx1 + 1, cnt):
                e2 = ne_MH[idx2]
                if (e1, e2) in seen_e_pairs:
                    continue
                seen_e_pairs.add((e1, e2))
                u2 = e2[0]
                if u1 == u2 or u2 in nu1:
                    continue
                e3 = (u1, u2) if u1 < u2 else (u2, u1)
                for Y1 in Y_map[e1]:
                    for Y2 in Y_map[e2]:
                        Z2 = Y1.intersection(Y2)
                        K = try_M(Z2)
                        if K is not None:
                            return K, "Stage4_Y1_Y2"
                        for Y3 in Y_map[e3]:
                            K = try_M(Z2.intersection(Y3))
                            if K is not None:
                                return K, "Stage4_Y1_Y2_Y3"

    return None, "NO"


# =============================================================================
# 7. Exact Bron-Kerbosch Brute-Force Reference Solver
# =============================================================================

def is_ktp_bruteforce(n, adj):
    all_v = set(range(n))
    found = [False]

    def bk(R, P, X):
        if found[0]:
            return
        if not P and not X:
            if is_tp_deg_forest(adj, all_v.difference(R)):
                found[0] = True
            return
        px = P.union(X)
        best_u = -1
        best_c = -1
        for v in px:
            c = len(P.intersection(adj[v]))
            if c > best_c:
                best_c = c
                best_u = v
        cands = list(P.difference(adj[best_u]))
        for v in cands:
            bk(R.union({v}), P.intersection(adj[v]), X.intersection(adj[v]))
            if found[0]:
                return
            P.remove(v)
            X.add(v)

    bk(set(), set(range(n)), set())
    return found[0]


# =============================================================================
# 8. Constructive Proof Oracle (Tests Steps 1-5 of the 3-Set Clique-Cover Theorem)
# =============================================================================

def verify_proof_constructively(n, adj, K, T, rng):
    K = set(K)
    T = set(T)
    if not is_clique(adj, K) or not is_tp_deg_forest(adj, T):
        raise AssertionError("Input (K, T) not valid")
    if len(K) == 0:
        if check_clique_cover_fast(n, adj, set()) is None:
            raise AssertionError("K_empty failed")
        return "K_empty"

    tieH = [rng.randrange(1000000) for _ in range(n)]
    fillH, peoH = mcs_m(n, adj, tieH)
    mcsH = maximal_cliques_chordal(n, fillH, peoH)
    MH = None
    for M in mcsH:
        if K.issubset(M):
            MH = M
            break
    if MH is None:
        raise AssertionError("K not contained in any maximal clique of H'")
    T0 = MH.intersection(T)
    if is_clique(adj, T0):
        Kout = check_clique_cover_fast(n, adj, MH)
        if Kout is None:
            raise AssertionError("Step1_MH failed")
        return "Step1_MH"

    cache_Y = {}

    def get_Y(u, v):
        key = (u, v) if u < v else (v, u)
        if key in cache_Y:
            return cache_Y[key]
        B = frozenset(adj[u].intersection(adj[v]))
        if K.issubset(B):
            cache_Y[key] = (B, B, frozenset())
            return cache_Y[key]
        D = [w for w in range(n) if w not in B]
        d_idx = {}
        for i in range(len(D)):
            d_idx[D[i]] = i
        nd = len(D)
        adjD = [set() for _ in range(nd)]
        for i in range(nd):
            a = D[i]
            for b in adj[a]:
                if b in d_idx:
                    adjD[i].add(d_idx[b])
        tieD = [rng.randrange(1000000) for _ in range(nd)]
        fillD, peoD = mcs_m(nd, adjD, tieD)
        KD = K.difference(B)
        MD = None
        for Ml in maximal_cliques_chordal(nd, fillD, peoD):
            Mcur = frozenset(D[i] for i in Ml)
            if KD.issubset(Mcur):
                MD = Mcur
                break
        if MD is None:
            raise AssertionError("KD not in any maximal clique of D'")
        Y = frozenset(B.union(MD))
        cache_Y[key] = (Y, B, MD)
        return cache_Y[key]

    T0list = sorted(T0)
    A_map = {}
    for i in range(len(T0list)):
        u = T0list[i]
        for j in range(i + 1, len(T0list)):
            v = T0list[j]
            if v not in adj[u]:
                A = frozenset(adj[u].intersection(adj[v]).intersection(T))
                if A not in A_map:
                    A_map[A] = (u, v)

    A_max = []
    for A in A_map:
        is_sub = False
        for other in A_map:
            if len(A) < len(other) and A.issubset(other):
                is_sub = True
                break
        if not is_sub:
            A_max.append(A)

    def get_comp(A, MD):
        rem = T.difference(A)
        MT = MD.intersection(rem)
        if not MT:
            return frozenset()
        start = next(iter(MT))
        cc = {start}
        q = [start]
        while q:
            w = q.pop()
            for nxt in adj[w].intersection(rem):
                if nxt not in cc:
                    cc.add(nxt)
                    q.append(nxt)
        if not MT.issubset(cc):
            raise AssertionError("Clique-Separator Lemma violated in constructive check")
        return frozenset(cc)

    info = {}
    for A in A_max:
        uA, vA = A_map[A]
        YA, BA, MDA = get_Y(uA, vA)
        if K.issubset(BA):
            if not is_clique(adj, BA.intersection(T)) or check_clique_cover_fast(n, adj, BA) is None:
                raise AssertionError("Step3_BA failed")
            return "Step3_BA"
        CA = get_comp(A, MDA)
        if not CA or not MH.intersection(MDA).intersection(CA):
            Mstar = MH.intersection(YA)
            if not K.issubset(Mstar) or not is_clique(adj, Mstar.intersection(T)):
                raise AssertionError("Step4a invariant failed")
            if check_clique_cover_fast(n, adj, Mstar) is None:
                raise AssertionError("Step4a 2-SAT failed")
            return "Step4a"
        A_prime = frozenset(a for a in A if len(adj[a].intersection(CA)) > 0)
        if A_prime == A:
            Mstar = MH.intersection(YA)
            if not K.issubset(Mstar) or not is_clique(adj, Mstar.intersection(T)):
                raise AssertionError("Step4b invariant failed")
            if check_clique_cover_fast(n, adj, Mstar) is None:
                raise AssertionError("Step4b 2-SAT failed")
            return "Step4b"
        if is_clique(adj, MH.intersection(CA)):
            Z1 = MH.intersection(YA)
            if is_clique(adj, Z1.intersection(T)):
                if check_clique_cover_fast(n, adj, Z1) is None:
                    raise AssertionError("Step4c_2set 2-SAT failed")
                return "Step4c_2set"
            z2 = next(iter(MH.intersection(YA).intersection(CA)))
            if z2 in adj[uA]:
                raise AssertionError("Step4c z2 adjacent to uA")
            Y2, _, _ = get_Y(uA, z2)
            Mstar = Z1.intersection(Y2)
            if not K.issubset(Mstar) or not is_clique(adj, Mstar.intersection(T)):
                raise AssertionError("Step4c_3set invariant failed")
            if check_clique_cover_fast(n, adj, Mstar) is None:
                raise AssertionError("Step4c_3set 2-SAT failed")
            return "Step4c_3set"
        info[A] = (uA, vA, YA, CA, A_prime)

    # Step 5: choose A* minimizing |C_A|
    A_star = min(A_max, key=lambda A: len(info[A][3]))
    u_s, v_s, Y_s, C_s, Ap_s = info[A_star]
    MHC = sorted(MH.intersection(C_s))
    x = -1
    y = -1
    for i in range(len(MHC)):
        for j in range(i + 1, len(MHC)):
            if MHC[j] not in adj[MHC[i]]:
                x = MHC[i]
                y = MHC[j]
                break
        if x != -1:
            break
    Axy = frozenset(adj[x].intersection(adj[y]).intersection(T))
    A2 = None
    for A in A_max:
        if Axy.issubset(A):
            A2 = A
            break
    u2, v2, Y2, C2, Ap2 = info[A2]
    if not Ap2.issubset(Ap_s):
        raise AssertionError("Subcase 5(i) contradiction violated")
    Z2 = Y_s.intersection(Y2)
    if is_clique(adj, Z2.intersection(T)):
        if not K.issubset(Z2) or check_clique_cover_fast(n, adj, Z2) is None:
            raise AssertionError("Step5_2set failed")
        return "Step5_2set"
    if u2 in adj[u_s] or u2 == u_s:
        raise AssertionError("Step5 u2 adjacent to u_s")
    Y3, _, _ = get_Y(u_s, u2)
    Mstar = Z2.intersection(Y3)
    if not K.issubset(Mstar) or not is_clique(adj, Mstar.intersection(T)):
        raise AssertionError("Step5_3set invariant failed")
    if check_clique_cover_fast(n, adj, Mstar) is None:
        raise AssertionError("Step5_3set 2-SAT failed")
    return "Step5_3set"


# =============================================================================
# 9. Graph Generators & Benchmark Suite
# =============================================================================

def gen_random_graph(rng, n, p_pct):
    adj = [set() for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            if rng.randrange(100) < p_pct:
                adj[i].add(j)
                adj[j].add(i)
    return adj


def gen_random_ktp(rng, t_sz, k_sz, p_leaf_pct, p_int_pct):
    n = t_sz + k_sz
    adj = [set() for _ in range(n)]
    parent = [-1] * t_sz
    for i in range(1, t_sz):
        if rng.randrange(100) < 85:
            parent[i] = rng.randrange(i)
        cur = parent[i]
        while cur != -1:
            adj[i].add(cur)
            adj[cur].add(i)
            cur = parent[cur]
    has_child = [False] * t_sz
    for i in range(t_sz):
        if parent[i] != -1:
            has_child[parent[i]] = True
    for i in range(t_sz, n):
        for j in range(i + 1, n):
            adj[i].add(j)
            adj[j].add(i)
    for k in range(t_sz, n):
        for u in range(t_sz):
            prob = p_int_pct if has_child[u] else p_leaf_pct
            if rng.randrange(100) < prob:
                adj[k].add(u)
                adj[u].add(k)
    return n, adj, set(range(t_sz, n)), set(range(t_sz))


def circulant(n, jumps):
    adj = [set() for _ in range(n)]
    for i in range(n):
        for d in jumps:
            u = rem_pos(i + d, n)
            if u != i:
                adj[i].add(u)
                adj[u].add(i)
    return adj


def make_cycle_bip_flower(d, m, k_dup, p_size, u0_size, span):
    idx = 0
    U0 = list(range(idx, idx + u0_size))
    idx = idx + u0_size
    Ks = []
    for _ in range(d):
        Ks.append(list(range(idx, idx + k_dup)))
        idx = idx + k_dup
    K = [v for g in Ks for v in g]
    comps = []
    for _ in range(m):
        Pc = list(range(idx, idx + p_size))
        idx = idx + p_size
        L = list(range(idx, idx + d))
        idx = idx + d
        comps.append((Pc, L))
    n = idx
    adj = [set() for _ in range(n)]

    def ae(a, b):
        if a != b:
            adj[a].add(b)
            adj[b].add(a)

    for a in K:
        for b in K:
            ae(a, b)
    all_T = U0 + [w for Pc, L in comps for w in Pc + L]
    for a in U0:
        for b in all_T:
            ae(a, b)
    for Pc, L in comps:
        for a in Pc:
            for b in Pc:
                ae(a, b)
            for l in L:
                ae(a, l)
        for i in range(d):
            for s in range(span):
                l = L[rem_pos(i + s, d)]
                for k in Ks[i]:
                    ae(k, l)
    return n, adj, K


def make_double_cyc():
    nA, adjA, KA = make_cycle_bip_flower(4, 3, 2, 1, 1, 2)
    nB, adjB, KB = make_cycle_bip_flower(4, 3, 2, 1, 1, 2)
    n = nA + nB
    adj = [set() for _ in range(n)]
    for u in range(nA):
        for v in adjA[u]:
            adj[u].add(v)
    for u in range(nB):
        for v in adjB[u]:
            adj[nA + u].add(nA + v)
    KA_set = set(KA)
    KB_set = {nA + v for v in KB}
    TA_set = set(range(nA)).difference(KA_set)
    TB_set = set(range(nA, n)).difference(KB_set)
    for a in KA_set:
        for b in KB_set.union(TB_set):
            adj[a].add(b)
            adj[b].add(a)
    for b in KB_set:
        for a in TA_set:
            adj[b].add(a)
            adj[a].add(b)
    return n, adj, sorted(KA_set.union(KB_set))


def make_asym_2tree():
    n = 22
    adj = [set() for _ in range(n)]

    def ae(a, b):
        if a != b:
            adj[a].add(b)
            adj[b].add(a)

    for i in range(8):
        for j in range(i + 1, 8):
            ae(i, j)
    for v in [9, 10, 11, 12, 13, 14]:
        ae(8, v)
    for v in [10, 11, 12, 13]:
        ae(9, v)
    for k in [0, 1, 2, 3]:
        for x in [10, 11, 12, 13]:
            ae(k, x)
    for i in range(4):
        ae(4 + i, 10 + i)
        ae(4 + i, 10 + rem_pos(i + 1, 4))
    for v in [16, 17, 18, 19, 20, 21]:
        ae(15, v)
    for v in [17, 18, 19, 20]:
        ae(16, v)
    for i in range(4):
        ae(4 + i, 17 + i)
        ae(4 + i, 17 + rem_pos(i + 1, 4))
    return n, adj, list(range(8))


def make_nested_cyc():
    n = 20
    adj = [set() for _ in range(n)]

    def ae(a, b):
        if a != b:
            adj[a].add(b)
            adj[b].add(a)

    for i in range(8):
        for j in range(i + 1, 8):
            ae(i, j)
    for v in range(9, 20):
        ae(8, v)
    for v in range(11, 20):
        ae(10, v)
    for v in [15, 16, 17, 18]:
        ae(14, v)
    groups = [[15, 16, 17, 18], [11], [12], [13]]
    for i in range(4):
        for v in groups[i] + groups[rem_pos(i + 1, 4)]:
            ae(i, v)
    for i in range(4):
        ae(4 + i, 15 + i)
        ae(4 + i, 15 + rem_pos(i + 1, 4))
    return n, adj, list(range(8))


def make_deep_threshold_chain(d):
    n = 3 * d
    adj = [set() for _ in range(n)]
    for i in range(d):
        for j in range(i + 1, d):
            adj[i].add(j)
            adj[j].add(i)
            adj[d + i].add(d + j)
            adj[d + j].add(d + i)
    for i in range(d):
        for j in range(i, d):
            adj[i].add(2 * d + j)
            adj[2 * d + j].add(i)
            adj[d + i].add(2 * d + j)
            adj[2 * d + j].add(d + i)
    return n, adj, list(range(d))


def make_sym_2branch_trap(nb):
    # A* = {0, 1} over B1 = {3, 4}; A2 = {0, 2} over B2 = {5, 6}; K = {7..10+nb}.
    k1a, k1b, k2a, k2b = 7, 8, 9, 10
    kb = list(range(11, 11 + nb))
    K = [k1a, k1b, k2a, k2b] + kb
    n = 11 + nb
    edges = [
        (0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6),
        (1, 3), (1, 4), (2, 5), (2, 6),
    ]
    for i in range(len(K)):
        for j in range(i + 1, len(K)):
            edges.append((K[i], K[j]))
    for v in [3, 2, 5, 6]:
        edges.append((k1a, v))
    for v in [4, 2, 5, 6]:
        edges.append((k1b, v))
    for v in [5, 1, 3, 4]:
        edges.append((k2a, v))
    for v in [6, 1, 3, 4]:
        edges.append((k2b, v))
    for b in kb:
        for v in [3, 4, 5, 6]:
            edges.append((b, v))
    return n, make_adj(n, edges), K


def permute_graph(n, adj, rng):
    perm = list(range(n))
    rng.shuffle(perm)
    padj = [set() for _ in range(n)]
    for u in range(n):
        for v in adj[u]:
            padj[perm[u]].add(perm[v])
    return padj, perm


# =============================================================================
# 10. Main Verification Suite
# =============================================================================

def main():
    ast_self_audit(__file__)
    rng = DetRng(20261226)

    # Check 1: Verify MCS-M minimal triangulation minimality on 60 graphs (n=6..12)
    total_fill_checked = 0
    for trial in range(60):
        n = 6 + rem_pos(trial, 7)
        p_pct = 30 + rem_pos(trial * 11, 45)
        adj = gen_random_graph(rng, n, p_pct)
        fill, _ = mcs_m(n, adj)
        total_fill_checked = total_fill_checked + verify_minimal_triangulation(n, adj, fill)
    print("CHECK1_MIN_TRIANGULATION=PASS graphs=60 fill_edges_minimality_checked=" + str(total_fill_checked))

    # Check 2: Verify Clique-Separator Lemma on 100 graphs K U (C1 + ... + Cr)
    for trial in range(100):
        k_sz = 1 + rng.randrange(5)
        num_c = 2 + rng.randrange(4)
        c_szs = [2 + rng.randrange(4) for _ in range(num_c)]
        n = k_sz + sum(c_szs)
        adj = [set() for _ in range(n)]
        for i in range(k_sz):
            for j in range(i + 1, k_sz):
                adj[i].add(j)
                adj[j].add(i)
        comp_id = [-1] * n
        off = k_sz
        for cid in range(num_c):
            sz = c_szs[cid]
            for a in range(sz):
                comp_id[off + a] = cid
                for b in range(a + 1, sz):
                    if rng.randrange(100) < 55:
                        adj[off + a].add(off + b)
                        adj[off + b].add(off + a)
                for k in range(k_sz):
                    if rng.randrange(100) < 55:
                        adj[off + a].add(k)
                        adj[k].add(off + a)
            off = off + sz
        tie = [rng.randrange(1000000) for _ in range(n)]
        fill, _ = mcs_m(n, adj, tie)
        for u in range(k_sz, n):
            for v in fill[u]:
                if v >= k_sz and comp_id[u] != comp_id[v]:
                    raise AssertionError("Clique-Separator Lemma failed!")
    print("CHECK2_CLIQUE_SEPARATOR_LEMMA=PASS graphs=100")

    # Check 3: Cross-check fast O(n^3) Wolk CheckCliqueCover against naive reference on 200 pairs
    wolk_yes = 0
    for trial in range(200):
        n = 6 + rng.randrange(7)
        adj = gen_random_graph(rng, n, 30 + rng.randrange(50))
        M = set()
        for v in range(n):
            if rng.randrange(100) < 60:
                M.add(v)
        Kf = check_clique_cover_fast(n, adj, M)
        Kn = check_clique_cover_naive(n, adj, M)
        if (Kf is None) != (Kn is None):
            raise AssertionError("Wolk fast vs naive mismatch at trial " + str(trial))
        if Kf is not None:
            wolk_yes = wolk_yes + 1
            verify_both_witnesses(n, adj, Kf, check_4tuple=True)
    print("CHECK3_WOLK_2SAT_FAST_VS_NAIVE=PASS pairs=200 yes=" + str(wolk_yes))

    # Check 4: Exhaustive blind end-to-end test on ALL labeled graphs n = 1, 2, 3, 4, 5 (1,099 graphs)
    exh_total = 0
    exh_yes = 0
    for n in range(1, 6):
        pairs = []
        for i in range(n):
            for j in range(i + 1, n):
                pairs.append((i, j))
        m = len(pairs)
        # Enumerate all 2^m bitvectors using pure-integer increment
        bits = [0] * m
        while True:
            edges = [pairs[k] for k in range(m) if bits[k] == 1]
            adj = make_adj(n, edges)
            ex = is_ktp_bruteforce(n, adj)
            K, _ = solve_ktp_poly(n, adj)
            if (K is not None) != ex:
                raise AssertionError("Exhaustive mismatch n=" + str(n))
            if K is not None:
                exh_yes = exh_yes + 1
                verify_both_witnesses(n, adj, K, check_4tuple=True)
            exh_total = exh_total + 1
            # Increment bitvector
            pos = 0
            while pos < m and bits[pos] == 1:
                bits[pos] = 0
                pos = pos + 1
            if pos == m:
                break
            bits[pos] = 1
    print("CHECK4_EXHAUSTIVE_N1_TO_5=PASS graphs=" + str(exh_total) + " yes=" + str(exh_yes))

    # Check 5: Blind end-to-end verification on 600 pseudo-random graphs n = 6..11
    rand_yes = 0
    rand_no = 0
    for n, cnt in [(6, 100), (7, 150), (8, 150), (9, 100), (10, 60), (11, 40)]:
        for _ in range(cnt):
            adj = gen_random_graph(rng, n, 28 + rng.randrange(50))
            ex = is_ktp_bruteforce(n, adj)
            K, _ = solve_ktp_poly(n, adj)
            if (K is not None) != ex:
                raise AssertionError("Random blind mismatch n=" + str(n))
            if K is not None:
                rand_yes = rand_yes + 1
                verify_both_witnesses(n, adj, K, check_4tuple=True)
            else:
                rand_no = rand_no + 1
    print("CHECK5_RANDOM_BLIND_N6_TO_11=PASS graphs=600 yes=" + str(rand_yes) + " no=" + str(rand_no))

    # Check 6: Hard Adversarial & Classical NO Benchmarks (12 graphs, up to n=18, ALL cross-checked by brute-force!)
    hard_nos = [
        ("C6", 6, make_adj(6, [(i, rem_pos(i + 1, 6)) for i in range(6)])),
        ("C7", 7, make_adj(7, [(i, rem_pos(i + 1, 7)) for i in range(7)])),
        ("K33", 6, make_adj(6, [(i, 3 + j) for i in range(3) for j in range(3)])),
        ("FP7_0", 7, make_adj(7, [(0,2),(0,3),(0,5),(1,2),(1,6),(2,5),(3,4),(3,5),(4,5),(4,6),(5,6)])),
        ("FP7_1", 7, make_adj(7, [(0,2),(0,4),(1,3),(1,5),(1,6),(2,5),(2,6),(3,4),(3,6),(4,6)])),
        ("FP9_0", 9, make_adj(9, [(0,8),(0,1),(0,2),(0,3),(1,2),(1,3),(1,5),(1,6),(1,7),(2,3),(2,4),(2,6),(2,8),(3,4),(3,7),(4,5),(4,6),(4,7),(4,8),(5,8),(5,6),(6,7),(7,8)])),
        ("FP10_0", 10, make_adj(10, [(0,1),(0,5),(0,9),(0,7),(1,2),(1,4),(1,5),(1,6),(1,7),(1,8),(1,9),(2,3),(2,4),(2,9),(3,4),(3,5),(3,6),(3,7),(3,9),(4,6),(5,7),(5,9),(6,8),(7,8)])),
        ("Petersen", 10, make_adj(10, [(0,1),(1,2),(2,3),(3,4),(4,0),(5,7),(7,9),(9,6),(6,8),(8,5),(0,5),(1,6),(2,7),(3,8),(4,9)])),
        ("C5_vee_C5", 10, make_adj(10, [(i, rem_pos(i + 1, 5)) for i in range(5)] + [(5 + i, 5 + rem_pos(i + 1, 5)) for i in range(5)] + [(i, 5 + j) for i in range(5) for j in range(5)])),
        ("co-M16", 16, circulant(16, [1, 2, 3, 4, 5, 6])),
        ("co-M18", 18, circulant(18, [1, 2, 3, 4, 5, 6, 7])),
        ("co-(C9+C9)", 18, circulant(18, [1, 2, 3, 4, 5, 6, 7, 9])),
    ]
    for name, n, adj in hard_nos:
        K, tag = solve_ktp_poly(n, adj)
        if K is not None:
            raise AssertionError("Hard NO returned YES: " + name)
        if is_ktp_bruteforce(n, adj):
            raise AssertionError("Hard NO was actually YES: " + name)
    print("CHECK6_HARD_NO_BENCHMARKS=PASS count=" + str(len(hard_nos)) + " bruteforce_confirmed=12")

    # Check 7: Hard Adversarial & Classical YES Benchmarks (tested BLIND with random permutations!)
    n_c4, adj_c4, _ = make_cycle_bip_flower(4, 3, 2, 1, 1, 2)
    n_a2, adj_a2, _ = make_asym_2tree()
    n_nc, adj_nc, _ = make_nested_cyc()
    n_dt, adj_dt, _ = make_deep_threshold_chain(4)
    n_dc, adj_dc, _ = make_double_cyc()
    q3_edges = [(0,1),(2,3),(4,5),(6,7),(0,2),(1,3),(4,6),(5,7),(0,4),(1,5),(2,6),(3,7)]
    co_q3 = complement_adj(8, make_adj(8, q3_edges))
    hard_yes = [
        ("co-C7", 7, complement_adj(7, make_adj(7, [(i, rem_pos(i + 1, 7)) for i in range(7)]))),
        ("co-C8", 8, complement_adj(8, make_adj(8, [(i, rem_pos(i + 1, 8)) for i in range(8)]))),
        ("co-Q3", 8, co_q3),
        ("P4_vee_P4", 8, make_adj(8, [(0,1),(1,2),(2,3),(4,5),(5,6),(6,7)] + [(i, j) for i in range(4) for j in range(4, 8)])),
        ("C4_vee_C4", 8, make_adj(8, [(0,1),(1,2),(2,3),(3,0),(4,5),(5,6),(6,7),(7,4)] + [(i, j) for i in range(4) for j in range(4, 8)])),
        ("n9_miss_elim", 9, make_adj(9, [(0,4),(0,5),(0,6),(2,3),(2,4),(2,6),(2,7),(2,8),(3,4),(4,7),(5,8),(5,7),(6,8)])),
        ("deep_threshold_d4", n_dt, adj_dt),
        ("cyc_4_2_m3_u1", n_c4, adj_c4),
        ("asym_2tree", n_a2, adj_a2),
        ("nested_cyc", n_nc, adj_nc),
        ("DOUBLE_CYC", n_dc, adj_dc),
    ]
    yes_tags = {}
    for name, n, adj in hard_yes:
        padj, _ = permute_graph(n, adj, rng)
        K, tag = solve_ktp_poly(n, padj)
        if K is None:
            raise AssertionError("Hard YES returned NO: " + name)
        verify_both_witnesses(n, padj, K, check_4tuple=(n <= 24))
        yes_tags[tag] = yes_tags.get(tag, 0) + 1
    print("CHECK7_HARD_YES_BLIND_BENCHMARKS=PASS count=" + str(len(hard_yes)) + " stages=" + str(sorted(yes_tags.items())))

    # Check 8: Constructive Proof Oracle across 300 random K+TP graphs + 160 adversarial trap runs (varied triangulations!)
    case_counts = {}
    for _ in range(300):
        t_sz = 4 + rng.randrange(13)
        k_sz = rng.randrange(7)
        n, adj, K, T = gen_random_ktp(rng, t_sz, k_sz, 25 + rng.randrange(65), rng.randrange(50))
        c = verify_proof_constructively(n, adj, K, T, rng)
        case_counts[c] = case_counts.get(c, 0) + 1

    trap_specs = [
        (make_cycle_bip_flower(4, 3, 2, 1, 1, 2), 20),
        (make_cycle_bip_flower(6, 3, 2, 1, 1, 3), 20),
        (make_asym_2tree(), 20),
        (make_nested_cyc(), 20),
        (make_double_cyc(), 20),
        (make_deep_threshold_chain(5), 20),
        (make_sym_2branch_trap(4), 40),
    ]
    trap_counts = {}
    trap_total = 0
    for (n, adj, K), reps in trap_specs:
        T = set(range(n)).difference(K)
        for _ in range(reps):
            c = verify_proof_constructively(n, adj, K, T, rng)
            trap_counts[c] = trap_counts.get(c, 0) + 1
            trap_total = trap_total + 1
    if trap_counts.get("Step5_3set", 0) < 1 or trap_counts.get("Step4c_3set", 0) < 1:
        raise AssertionError("Check 8 trap suite did not exercise both Step5_3set and Step4c_3set")

    print("CHECK8_CONSTRUCTIVE_PROOF_ORACLE=PASS random=300 traps=" + str(trap_total))
    print("  random_cases=" + str(sorted(case_counts.items())))
    print("  trap_cases=" + str(sorted(trap_counts.items())))
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
