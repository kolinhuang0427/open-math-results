import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = ("ast", "sys")
    imports = []
    bad = []
    banned_binops = (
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
    banned_names = ("fl" + "oat", "comp" + "lex", "ev" + "al", "ex" + "ec", "comp" + "ile")
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
                if alias.name not in allowed_imports:
                    bad.append("import:" + alias.name)
        elif isinstance(node, ast.ImportFrom):
            bad.append("importfrom:" + str(node.module))
        elif isinstance(node, ast.Constant) and type(node.value).__name__ in ("fl" + "oat", "comp" + "lex"):
            bad.append("const:" + type(node.value).__name__)
        elif isinstance(node, ast.BinOp) and isinstance(node.op, banned_binops):
            bad.append("binop:" + type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.Invert):
            bad.append("unop:Invert")
        elif isinstance(node, ast.Name) and node.id in banned_names:
            bad.append("name:" + node.id)
    assert not bad, "AST audit failed: " + str(bad)
    return nodes, sorted(set(imports)), bad


def factor_suffix(w):
    # w starts with 0, ends with 0, has at least one nonzero letter.
    # Decompose into maximal constant runs (letter, length).
    runs = []
    for ch in w:
        if runs and runs[-1][0] == ch:
            runs[-1] = (ch, runs[-1][1] + 1)
        else:
            runs.append((ch, 1))
    assert len(runs) >= 3
    x = runs[-3][0]
    y, k = runs[-2]
    z, ell = runs[-1]
    assert z == 0 and y != 0 and x != y
    u0_len = len(w) - (1 + k + ell)
    u0 = w[:u0_len]
    w_prime = w[u0_len:]
    assert u0 + w_prime == w
    assert w_prime == (x,) + (y,) * k + (0,) * ell
    return u0, x, y, k, ell


def factor_prefix(w):
    assert w[0] == 0 and w[-1] == 0
    alpha = 0
    while w[alpha] == 0:
        alpha = alpha + 1
    beta = 0
    while w[alpha + beta] != 0:
        beta = beta + 1
    assert alpha >= 1 and beta >= 1
    c_block = w[alpha : alpha + beta]
    assert w[alpha + beta] == 0
    u1 = w[alpha + beta + 1 :]
    assert (0,) * alpha + c_block + (0,) + u1 == w
    return alpha, c_block, u1


def build_bk(d, w, b_star):
    # States 0 (q0), 1..K (b_1..b_K), where K = len(w) + 1.
    assert d >= 3 and 1 <= b_star < d
    K = len(w) + 1
    n_b = K + 1
    delta = [[-1] * d for _ in range(n_b)]
    for g in range(d):
        delta[0][g] = 0 if g == 0 else 1
    for i in range(1, K):
        for g in range(d):
            delta[i][g] = 0 if g == 0 else i + 1
    for g in range(d):
        if g == 0:
            delta[K][g] = 0
        elif g == b_star:
            delta[K][g] = -1  # undefined missing transition
        else:
            delta[K][g] = K
    return K, delta


def bfs_dist(adj, start):
    n = len(adj)
    dist = [-1] * n
    dist[start] = 0
    queue = [start]
    head = 0
    while head < len(queue):
        u = queue[head]
        head = head + 1
        du = dist[u]
        for v in adj[u]:
            if dist[v] == -1:
                dist[v] = du + 1
                queue.append(v)
    return dist


def check_bk_props(d, w, b_star):
    K, delta = build_bk(d, w, b_star)
    n_b = K + 1
    # 1. Suffix stability: every suffix of w sends q0 -> q0.
    for start in range(len(w) + 1):
        cur = 0
        for ch in w[start:]:
            cur = delta[cur][ch]
            assert cur != -1
        assert cur == 0
    # 2. Reset to q0: every state q in Q_B maps under w to q0.
    for q in range(n_b):
        cur = q
        for ch in w:
            cur = delta[cur][ch]
            assert cur != -1
        assert cur == 0
    # 3. Distance barrier: shortest path q0 -> b_K has length K = len(w) + 1.
    adj = [[] for _ in range(n_b)]
    rev = [[] for _ in range(n_b)]
    for u in range(n_b):
        for g in range(d):
            v = delta[u][g]
            if v != -1:
                adj[u].append(v)
                rev[v].append(u)
    d_fwd = bfs_dist(adj, 0)
    assert d_fwd[K] == K
    # 4. Strong reachability between q0 and all of Q_B.
    d_rev = bfs_dist(rev, 0)
    for q in range(n_b):
        assert d_fwd[q] != -1 and d_rev[q] != -1


def check_wsat_schaefer():
    R = []
    for u1 in (0, 1):
        for u2 in (0, 1):
            for u3 in (0, 1):
                for u4 in (0, 1):
                    c1 = (u1 + u2 + u3 + u4) >= 1
                    c2 = (u1 + u2) <= 1
                    c3 = (u3 + u4) <= 1
                    if c1 and c2 and c3:
                        R.append((u1, u2, u3, u4))
    R_set = set(R)
    assert len(R) == 8
    assert (0, 0, 0, 0) not in R_set  # not 0-valid
    assert (1, 1, 1, 1) not in R_set  # not 1-valid
    a = (1, 0, 0, 1)
    b = (0, 1, 1, 0)
    assert a in R_set and b in R_set
    assert tuple(a[i] * b[i] for i in range(4)) not in R_set  # not Horn
    c = (1, 0, 1, 0)
    e = (0, 1, 0, 1)
    assert c in R_set and e in R_set
    or_ce = tuple(1 if c[i] + e[i] >= 1 else 0 for i in range(4))
    assert or_ce not in R_set  # not dual-Horn
    t1 = (1, 0, 0, 0)
    t2 = (0, 1, 0, 0)
    t3 = (0, 0, 1, 0)
    assert t1 in R_set and t2 in R_set and t3 in R_set
    maj = tuple(1 if t1[i] + t2[i] + t3[i] >= 2 else 0 for i in range(4))
    assert maj not in R_set  # not bijunctive
    xor = tuple(1 if t1[i] + t2[i] + t3[i] in (1, 3) else 0 for i in range(4))
    assert xor not in R_set  # not affine
    return len(R)


def build_base_graph(d, w, n_vars, clauses):
    u0, x, y, k, ell = factor_suffix(w)
    # Vertex 0 is q0.
    next_id = 1
    core_ids = []
    out_edges = [[]]  # populated at end for q0

    def new_v():
        nonlocal next_id
        vid = next_id
        next_id = next_id + 1
        out_edges.append([])
        core_ids.append(vid)
        return vid

    # Variable gadgets
    x_id = []
    v_hat_id = []
    w_id = []
    w_prime_id = []
    z_hat_id = []
    for _ in range(n_vars):
        xi = new_v()
        v_chain = []
        for _ in range(k - 1):
            v_chain.append(new_v())
        wi = new_v()
        wpi = new_v()
        z_chain = []
        for _ in range(ell - 1):
            z_chain.append(new_v())
        vhi = xi if k == 1 else v_chain[-1]
        zhi = 0 if ell == 1 else z_chain[0]
        x_id.append(xi)
        v_hat_id.append(vhi)
        w_id.append(wi)
        w_prime_id.append(wpi)
        z_hat_id.append(zhi)
        if k >= 2:
            out_edges[xi] = [v_chain[0]] * d
            for t in range(k - 2):
                out_edges[v_chain[t]] = [v_chain[t + 1]] * d
        out_edges[vhi] = [zhi] + [wi] * (d - 1)
        out_edges[wi] = [wpi] * d
        out_edges[wpi] = [zhi] * d
        if ell >= 2:
            for t in range(ell - 2):
                out_edges[z_chain[t]] = [z_chain[t + 1]] * d
            out_edges[z_chain[-1]] = [0] * d

    # Clause gadgets
    c_id = []
    cp_id = []
    cpp_id = []
    for cl in clauses:
        z1, z2, z3, z4 = cl
        cj = new_v()
        cpj = new_v()
        cppj = new_v()
        c_id.append(cj)
        cp_id.append(cpj)
        cpp_id.append(cppj)
        out_edges[cj] = [cpj] * (d - 1) + [cppj]
        out_edges[cpj] = [x_id[z1]] * (d - 1) + [x_id[z2]]
        out_edges[cppj] = [x_id[z3]] * (d - 1) + [x_id[z4]]

    out_edges[0] = [0] * d

    # Prefix delay chains if u0 nonempty
    u0_len = len(u0)
    if u0_len >= 1:
        orig_core = list(core_ids)
        for u in orig_core:
            chain = []
            for _ in range(u0_len):
                cid = next_id
                next_id = next_id + 1
                out_edges.append([])
                chain.append(cid)
            for t in range(u0_len - 1):
                out_edges[chain[t]] = [chain[t + 1]] * d
            out_edges[chain[-1]] = [u] * d

    meta = {
        "u0": u0,
        "x": x,
        "y": y,
        "k": k,
        "ell": ell,
        "x_id": x_id,
        "v_hat_id": v_hat_id,
        "w_id": w_id,
        "w_prime_id": w_prime_id,
        "z_hat_id": z_hat_id,
        "c_id": c_id,
        "cp_id": cp_id,
        "cpp_id": cpp_id,
        "n_q": next_id,
    }
    return out_edges, meta


def check_dag_and_reach_q0(out_edges):
    n = len(out_edges)
    # Check self-loops only at 0
    for u in range(n):
        if u == 0:
            assert out_edges[u] == [0] * len(out_edges[u])
        else:
            assert u not in out_edges[u]
    # Check every vertex in S reaches 0
    rev = [[] for _ in range(n)]
    for u in range(n):
        for v in out_edges[u]:
            rev[v].append(u)
    d_rev = bfs_dist(rev, 0)
    for u in range(n):
        assert d_rev[u] != -1
    # Check G[S] is a DAG via Kahn topological sort
    indeg = [0] * n
    for u in range(1, n):
        for v in out_edges[u]:
            if v >= 1:
                indeg[v] = indeg[v] + 1
    queue = [u for u in range(1, n) if indeg[u] == 0]
    seen = 0
    head = 0
    while head < len(queue):
        u = queue[head]
        head = head + 1
        seen = seen + 1
        for v in out_edges[u]:
            if v >= 1:
                indeg[v] = indeg[v] - 1
                if indeg[v] == 0:
                    queue.append(v)
    assert seen == n - 1


def multiset_match(row, expected):
    return sorted(row) == sorted(expected)


def build_sat_base_coloring(d, base_edges, meta, xi):
    n_q = meta["n_q"]
    x = meta["x"]
    y = meta["y"]
    x_id = meta["x_id"]
    v_hat_id = meta["v_hat_id"]
    w_id = meta["w_id"]
    z_hat_id = meta["z_hat_id"]
    c_id = meta["c_id"]
    cp_id = meta["cp_id"]
    cpp_id = meta["cpp_id"]

    delta = [list(base_edges[u]) for u in range(n_q)]
    for i in range(len(xi)):
        vhi = v_hat_id[i]
        zhi = z_hat_id[i]
        wi = w_id[i]
        key = 0 if xi[i] == 1 else y
        for g in range(d):
            delta[vhi][g] = zhi if g == key else wi
        assert multiset_match(delta[vhi], base_edges[vhi])

    def pick_target(v_edges, target_val, x_to_v):
        # Return index of an edge going to a vertex with xi == target_val
        for idx in range(len(v_edges)):
            vid = v_edges[idx]
            if xi[x_to_v[vid]] == target_val:
                return idx
        return -1

    x_to_v = {}
    for i in range(len(x_id)):
        x_to_v[x_id[i]] = i

    for j in range(len(c_id)):
        cj = c_id[j]
        cpj = cp_id[j]
        cppj = cpp_id[j]
        if pick_target(base_edges[cpj], 1, x_to_v) != -1:
            c1, c2 = cpj, cppj
        else:
            c1, c2 = cppj, cpj
        assert pick_target(base_edges[c1], 1, x_to_v) != -1
        assert pick_target(base_edges[c1], 0, x_to_v) != -1
        assert pick_target(base_edges[c2], 0, x_to_v) != -1

        # Color C_j: letter x -> c1, remaining letters -> remaining edges
        rem_cj = list(base_edges[cj])
        rem_cj.remove(c1)
        row_cj = [-1] * d
        row_cj[x] = c1
        ptr = 0
        for g in range(d):
            if g != x:
                row_cj[g] = rem_cj[ptr]
                ptr = ptr + 1
        delta[cj] = row_cj
        assert multiset_match(delta[cj], base_edges[cj])

        # Color c1: letter x -> 0-var, letter y -> 1-var
        e1 = list(base_edges[c1])
        t0 = e1[pick_target(e1, 0, x_to_v)]
        t1 = e1[pick_target(e1, 1, x_to_v)]
        assert t0 != t1
        e1.remove(t0)
        e1.remove(t1)
        row_c1 = [-1] * d
        row_c1[x] = t0
        row_c1[y] = t1
        ptr = 0
        for g in range(d):
            if g != x and g != y:
                row_c1[g] = e1[ptr]
                ptr = ptr + 1
        delta[c1] = row_c1
        assert multiset_match(delta[c1], base_edges[c1])

        # Color c2: letter x -> 0-var
        e2 = list(base_edges[c2])
        t0_2 = e2[pick_target(e2, 0, x_to_v)]
        e2.remove(t0_2)
        row_c2 = [-1] * d
        row_c2[x] = t0_2
        ptr = 0
        for g in range(d):
            if g != x:
                row_c2[g] = e2[ptr]
                ptr = ptr + 1
        delta[c2] = row_c2
        assert multiset_match(delta[c2], base_edges[c2])

    return delta


def build_full_graph(d, w, base_edges, b_star):
    alpha, c_block, u1 = factor_prefix(w)
    beta = len(c_block)
    K, bk_delta = build_bk(d, w, b_star)
    n_q = len(base_edges)
    N = n_q - 1  # |S|

    # Vertex layout:
    # 0 = q0
    # 1..N = S
    # N+1..N+K = b_1..b_K
    # F_{i,p} for i in 0..N-1 (representing s_{i+1}), p in 0..beta:
    #   id = N + K + 1 + i*(beta+1) + p
    f_base = N + K + 1
    n_total = f_base + N * (beta + 1)

    def f_id(i, p):
        return f_base + i * (beta + 1) + p

    def b_id(idx):
        return 0 if idx == 0 else N + idx

    out_edges = [[] for _ in range(n_total)]
    for s in range(1, n_q):
        out_edges[s] = list(base_edges[s])
    for idx in range(K + 1):
        u = b_id(idx)
        row = []
        for g in range(d):
            t = bk_delta[idx][g]
            row.append(f_id(0, 0) if t == -1 else b_id(t))
        out_edges[u] = row
    for i in range(N):
        nxt_i = i + 1 if i + 1 < N else N - 1
        out_edges[f_id(i, 0)] = [f_id(nxt_i, 0)] + [f_id(i, 1)] * (d - 1)
        for p in range(1, beta):
            out_edges[f_id(i, p)] = [f_id(i, 0)] + [f_id(i, p + 1)] * (d - 1)
        out_edges[f_id(i, beta)] = [0] + [i + 1] * (d - 1)

    # Structural verification: out-degree d, strong connectivity, self-loop at 0, dist(q0, F_{1,0}) == K
    rev = [[] for _ in range(n_total)]
    for u in range(n_total):
        assert len(out_edges[u]) == d
        for v in out_edges[u]:
            rev[v].append(u)
    assert 0 in out_edges[0]
    d_fwd = bfs_dist(out_edges, 0)
    d_rev = bfs_dist(rev, 0)
    for u in range(n_total):
        assert d_fwd[u] != -1 and d_rev[u] != -1
    assert d_fwd[b_id(K)] == K
    assert d_fwd[f_id(0, 0)] == K + 1
    assert K == len(w) + 1
    return out_edges, K, beta, f_base, N, bk_delta


def build_full_coloring(d, base_delta, full_edges, K, beta, f_base, N, bk_delta, b_star):
    n_total = len(full_edges)
    delta = [[-1] * d for _ in range(n_total)]

    def f_id(i, p):
        return f_base + i * (beta + 1) + p

    def b_id(idx):
        return 0 if idx == 0 else N + idx

    for s in range(1, N + 1):
        delta[s] = list(base_delta[s])
    for idx in range(K + 1):
        u = b_id(idx)
        for g in range(d):
            t = bk_delta[idx][g]
            delta[u][g] = f_id(0, 0) if t == -1 else b_id(t)
        assert multiset_match(delta[u], full_edges[u])
    for i in range(N):
        nxt_i = i + 1 if i + 1 < N else N - 1
        delta[f_id(i, 0)] = [f_id(nxt_i, 0)] + [f_id(i, 1)] * (d - 1)
        assert multiset_match(delta[f_id(i, 0)], full_edges[f_id(i, 0)])
        for p in range(1, beta):
            delta[f_id(i, p)] = [f_id(i, 0)] + [f_id(i, p + 1)] * (d - 1)
            assert multiset_match(delta[f_id(i, p)], full_edges[f_id(i, p)])
        delta[f_id(i, beta)] = [0] + [i + 1] * (d - 1)
        assert multiset_match(delta[f_id(i, beta)], full_edges[f_id(i, beta)])
    return delta


def verify_reset(delta, w):
    for q in range(len(delta)):
        cur = q
        for ch in w:
            cur = delta[cur][ch]
        assert cur == 0


def check_unsat_base_exhaustive(d, w, n_vars, clauses):
    # Prove directly by exhaustive backtracking over ALL valid colorings of G_{w,Phi}
    # that no coloring satisfies delta(Q, w) == {q0}.
    # Pre-check that the W-SAT instance itself is truly UNSAT.
    # Enumerate assignments without bit operations
    def check_all_xi(cur):
        if len(cur) == n_vars:
            ok = True
            for z1, z2, z3, z4 in clauses:
                if cur[z1] + cur[z2] + cur[z3] + cur[z4] < 1:
                    ok = False
                if cur[z1] + cur[z2] > 1:
                    ok = False
                if cur[z3] + cur[z4] > 1:
                    ok = False
            return ok
        return check_all_xi(cur + [0]) or check_all_xi(cur + [1])

    assert not check_all_xi([])
    base_edges, meta = build_base_graph(d, w, n_vars, clauses)
    check_dag_and_reach_q0(base_edges)
    # Also verify full graph structural properties (SC, aperiodic, dist > |w|)
    build_full_graph(d, w, base_edges, 1)

    # Check exhaustively that no choice of letter-to-edge assignments on variable switches
    # and clause vertices makes delta(u, w') == q0 for all u in V_core.
    # For each v_hat_i: which single letter in 0..d-1 maps v_hat_i -> z_hat_i (d choices).
    u0, x, y, k, ell = factor_suffix(w)
    w_prime = (x,) + (y,) * k + (0,) * ell
    n_q = meta["n_q"]
    x_id = meta["x_id"]
    v_hat_id = meta["v_hat_id"]
    c_id = meta["c_id"]
    cp_id = meta["cp_id"]
    cpp_id = meta["cpp_id"]

    # Compute distinct multiset permutations for each vertex of interest.
    def unique_perms(items):
        if len(items) <= 1:
            return [tuple(items)]
        res = []
        seen = set()
        for idx in range(len(items)):
            val = items[idx]
            if val not in seen:
                seen.add(val)
                rest = items[:idx] + items[idx + 1 :]
                for p in unique_perms(rest):
                    res.append((val,) + p)
        return res

    # Build variable assignments first, and prune clause vertices immediately!
    delta = [list(base_edges[u]) for u in range(n_q)]
    vh_perms = [unique_perms(base_edges[v_hat_id[i]]) for i in range(n_vars)]
    c_perms = [unique_perms(base_edges[c_id[j]]) for j in range(len(clauses))]
    cp_perms = [unique_perms(base_edges[cp_id[j]]) for j in range(len(clauses))]
    cpp_perms = [unique_perms(base_edges[cpp_id[j]]) for j in range(len(clauses))]

    def trace_wp(start):
        cur = start
        for ch in w_prime:
            cur = delta[cur][ch]
        return cur

    # Quick check: given fixed variable coloring, test whether every clause gadget has a valid coloring.
    def check_vars(vi):
        if vi == n_vars:
            for j in range(len(clauses)):
                ok_j = False
                for p_cp in cp_perms[j]:
                    delta[cp_id[j]] = list(p_cp)
                    if trace_wp(cp_id[j]) != 0:
                        continue
                    for p_cpp in cpp_perms[j]:
                        delta[cpp_id[j]] = list(p_cpp)
                        if trace_wp(cpp_id[j]) != 0:
                            continue
                        for p_c in c_perms[j]:
                            delta[c_id[j]] = list(p_c)
                            if trace_wp(c_id[j]) == 0:
                                ok_j = True
                                break
                        if ok_j:
                            break
                    if ok_j:
                        break
                if not ok_j:
                    return False
            # Also check variable start nodes (just in case)
            for i in range(n_vars):
                if trace_wp(x_id[i]) != 0:
                    return False
            return True
        for pv in vh_perms[vi]:
            delta[v_hat_id[vi]] = list(pv)
            if check_vars(vi + 1):
                return True
        return False

    assert not check_vars(0), "Unexpected coloring found for UNSAT instance!"


def enum_ava_words(d, length):
    # All words of exact length `length` starting and ending with 0, with at least one nonzero.
    out = []

    def gen(cur):
        if len(cur) == length - 1:
            if any(ch != 0 for ch in cur):
                out.append(tuple(cur + [0]))
            return
        for ch in range(d):
            gen(cur + [ch])

    gen([0])
    return out


def main():
    nodes, imports, bad = ast_self_audit(__file__)
    print("AST_SELF_AUDIT=PASS nodes=" + str(nodes) + " imports=" + str(imports) + " bad=" + str(bad))

    n_tuples = check_wsat_schaefer()
    print("WSAT_SCHAEFER_OK tuples=" + str(n_tuples) + " all6_violated=True")

    # Exhaustive B_K(w) check for d=3, lengths 3..6 (2 + 8 + 26 + 80 = 116 words)
    d3_count = 0
    for length in (3, 4, 5, 6):
        for w in enum_ava_words(3, length):
            check_bk_props(3, w, 1)
            check_bk_props(3, w, 2)
            d3_count = d3_count + 1
    extra_bk = [
        (4, (0, 1, 2, 0), 3),
        (4, (0, 2, 3, 0), 1),
        (4, (0, 1, 3, 2, 1, 0), 2),
        (4, (0, 0, 0, 1, 3, 3, 0), 3),
        (4, (0, 3, 1, 0), 2),
        (5, (0, 1, 3, 4, 0), 4),
        (5, (0, 4, 2, 1, 0), 2),
    ]
    for d, w, b_star in extra_bk:
        check_bk_props(d, w, b_star)
    print("BK_EXHAUSTIVE_OK d3_words=" + str(d3_count) + " extra_words=" + str(len(extra_bk)))

    # Full reduction SAT checks across diverse words and alphabets d=3, 4, 5
    # Instance A: n=2, m=1, [(0, 1, 0, 1)], xi=[1, 0] (repeated vars across halves)
    # Instance B: n=3, m=3, [(0, 1, 1, 2), (0, 2, 0, 1), (1, 2, 0, 2)], xi=[1, 0, 0]
    sat_cases = [
        (3, (0, 1, 0), 1, 2, [(0, 1, 0, 1)], [1, 0]),
        (3, (0, 1, 1, 0), 2, 2, [(0, 1, 0, 1)], [1, 0]),
        (3, (0, 2, 1, 0), 1, 2, [(0, 1, 0, 1)], [1, 0]),
        (3, (0, 1, 2, 0), 2, 2, [(0, 1, 0, 1)], [1, 0]),
        (3, (0, 2, 1, 0, 0), 1, 2, [(0, 1, 0, 1)], [1, 0]),
        (3, (0, 1, 0, 1, 0), 2, 2, [(0, 1, 0, 1)], [1, 0]),
        (3, (0, 0, 1, 2, 0), 1, 2, [(0, 1, 0, 1)], [1, 0]),
        (3, (0, 1, 2, 1, 1, 0), 2, 3, [(0, 1, 1, 2), (0, 2, 0, 1), (1, 2, 0, 2)], [1, 0, 0]),
        (3, (0, 0, 1, 1, 2, 2, 0), 1, 3, [(0, 1, 1, 2), (0, 2, 0, 1), (1, 2, 0, 2)], [1, 0, 0]),
        (4, (0, 1, 2, 0), 3, 2, [(0, 1, 0, 1)], [1, 0]),
        (4, (0, 2, 3, 0), 1, 3, [(0, 1, 1, 2), (0, 2, 0, 1), (1, 2, 0, 2)], [1, 0, 0]),
        (4, (0, 1, 3, 2, 1, 0), 2, 3, [(0, 1, 1, 2), (0, 2, 0, 1), (1, 2, 0, 2)], [1, 0, 0]),
        (5, (0, 1, 4, 3, 0), 4, 3, [(0, 1, 1, 2), (0, 2, 0, 1), (1, 2, 0, 2)], [1, 0, 0]),
    ]
    for d, w, b_star, n_vars, clauses, xi in sat_cases:
        base_edges, meta = build_base_graph(d, w, n_vars, clauses)
        check_dag_and_reach_q0(base_edges)
        base_delta = build_sat_base_coloring(d, base_edges, meta, xi)
        verify_reset(base_delta, w)
        full_edges, K, beta, f_base, N, bk_delta = build_full_graph(d, w, base_edges, b_star)
        full_delta = build_full_coloring(d, base_delta, full_edges, K, beta, f_base, N, bk_delta, b_star)
        verify_reset(full_delta, w)

    # Exhaustive UNSAT checks on G_{w,Phi} for n=3, m=3 Pigeonhole instance
    unsat_clauses = [(0, 1, 0, 1), (0, 2, 0, 2), (1, 2, 1, 2)]
    unsat_cases = [
        (3, (0, 1, 0), 3, unsat_clauses),
        (3, (0, 2, 1, 0), 3, unsat_clauses),
    ]
    for d, w, n_vars, clauses in unsat_cases:
        check_unsat_base_exhaustive(d, w, n_vars, clauses)

    print("FULL_REDUCTION_OK sat_cases=" + str(len(sat_cases)) + " unsat_cases=" + str(len(unsat_cases)))
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
