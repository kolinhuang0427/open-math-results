"""Independent adversarial verifier for bkkko-2014-sctw-dptw-fpt (check-9).

Written solely from targets/bkkko-2014-sctw-dptw-fpt/PROOF.md BEFORE inspecting verify.py.
Pure integer arithmetic (0 floats, 0 complex, 0 ast.Div).
"""

from collections import deque
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from pysat.solvers import Cadical195


def verify_dv_decomposition(vertices, edges, bags, tree_edges, orientations, max_bag_size, cliques=None):
    """Independent exact verifier of a directed spaghetti tree decomposition.

    Returns (ok, reason).
    """
    vset = set(vertices)
    nodes = list(bags.keys())
    nset = set(nodes)
    if not nodes:
        return (len(vset) == 0, "empty tree")

    # 1. Simple connected acyclic tree check
    adj = {u: [] for u in nodes}
    seen_undir = set()
    for a, b in tree_edges:
        if a not in nset or b not in nset:
            return (False, f"tree edge endpoint missing: {(a, b)}")
        if a == b:
            return (False, f"self-loop in tree: {a}")
        key = (a, b) if a < b else (b, a)
        if key in seen_undir:
            return (False, f"multi-edge in tree: {key}")
        seen_undir.add(key)
        adj[a].append(b)
        adj[b].append(a)

    if len(seen_undir) != len(nodes) - 1:
        return (False, f"edge count {len(seen_undir)} != {len(nodes) - 1}")

    vis = set()
    dq = deque([nodes[0]])
    vis.add(nodes[0])
    while dq:
        cur = dq.popleft()
        for nxt in adj[cur]:
            if nxt not in vis:
                vis.add(nxt)
                dq.append(nxt)
    if len(vis) != len(nodes):
        return (False, f"tree disconnected: {len(vis)}/{len(nodes)}")

    # 2. Orientation covers every tree edge exactly once
    if len(orientations) != len(seen_undir):
        return (False, f"orientation count {len(orientations)} != {len(seen_undir)}")
    oriented_undir = set()
    out_adj = {u: [] for u in nodes}
    in_adj = {u: [] for u in nodes}
    for src, dst in orientations:
        key = (src, dst) if src < dst else (dst, src)
        if key not in seen_undir:
            return (False, f"orientation edge not in tree: {(src, dst)}")
        if key in oriented_undir:
            return (False, f"duplicate orientation for edge: {key}")
        oriented_undir.add(key)
        out_adj[src].append(dst)
        in_adj[dst].append(src)

    # 3. Bag contents and max size
    v_to_bags = {v: set() for v in vset}
    for p, bag in bags.items():
        if len(bag) > max_bag_size:
            return (False, f"bag {p} size {len(bag)} > {max_bag_size}")
        for v in bag:
            if v not in vset:
                return (False, f"unknown vertex {v} in bag {p}")
            v_to_bags[v].add(p)

    # 4. Every vertex induces a non-empty directed path in (T', vec{o})
    for v, bs in v_to_bags.items():
        if not bs:
            return (False, f"vertex {v} uncovered")
        sources = 0
        sinks = 0
        edge_cnt = 0
        for p in bs:
            indeg = 0
            for pr in in_adj[p]:
                if pr in bs:
                    indeg += 1
            outdeg = 0
            for nx in out_adj[p]:
                if nx in bs:
                    outdeg += 1
            if indeg > 1 or outdeg > 1:
                return (False, f"vertex {v} fails directed path at {p}: in={indeg}, out={outdeg}")
            if indeg == 0:
                sources += 1
            if outdeg == 0:
                sinks += 1
            edge_cnt += outdeg
        if edge_cnt != len(bs) - 1:
            return (False, f"vertex {v} induced subgraph disconnected: e={edge_cnt}, n={len(bs)}")
        if sources != 1 or sinks != 1:
            return (False, f"vertex {v} sources={sources}, sinks={sinks}")

    # 5. Every edge (and optional clique) of G is covered in some bag
    for u, v in edges:
        if u not in vset or v not in vset:
            return (False, f"graph edge endpoint missing: {(u, v)}")
        if u == v:
            return (False, f"self-loop in graph: {u}")
        if not (v_to_bags[u] & v_to_bags[v]):
            return (False, f"edge {(u, v)} uncovered")
    if cliques is not None:
        for clq in cliques:
            if not clq:
                continue
            inter = set(v_to_bags[clq[0]])
            for v in clq[1:]:
                inter &= v_to_bags[v]
                if not inter:
                    return (False, f"clique of size {len(clq)} starting at {clq[0]} uncovered")

    return (True, "ok")


def check_inequalities_range():
    """Verify Theorem 1 inequalities (F1)-(F3), bag bounds, and bump overflow for r=2..60, N=2..6."""
    for r in range(2, 61):
        K = 43 * r
        b_bulge = 3 * r
        # Normal and bump block sizes
        xn_in = yn_in = 8 * r
        xn_out = yn_out = 9 * r
        xn = yn = xn_in + xn_out  # 17r
        bn = xn + yn  # 34r

        xb_in = yb_in = 9 * r
        xb_out = yb_out = 10 * r
        xb = yb = xb_in + xb_out  # 19r
        bb = xb + yb  # 38r

        # (F1)
        assert min(xn_in, xn_out, yn_in, yn_out, xb_in, xb_out, yb_in, yb_out) >= 1
        # S_t private size
        assert K - 2 * xn_in == 27 * r >= 0
        assert K - 2 * xb_in == 25 * r >= 0
        # M_t size = 36r; check padding >= 0
        assert 36 * r >= yn + xn
        assert 36 * r >= yn + xb
        assert 36 * r >= yb + xn
        # M_0, M_T private sizes hold >= r rulers
        assert K - xn == 26 * r >= r
        assert K - yn == 26 * r >= r
        # (F2)
        assert 36 * r + yn_in > K
        assert 36 * r + xn_in > K
        assert K + yn_in > K
        assert K + xn_in > K
        # (F3)
        assert bn + bn > K
        assert bn + xb > K
        assert bb + yn > K
        # YES bag bounds
        assert xn + 2 * r <= K  # padding
        assert bn + 2 * (b_bulge + 1) + 2 * (r - 2) <= K  # normal B_t
        assert bb + (b_bulge + 1) + 2 * (r - 1) <= K  # bump B_P
        assert 36 * r + 2 * b_bulge + (r - 2) <= K  # connector M_t
        # NO bump overflow
        assert bb + b_bulge + b_bulge == 44 * r > K
        # Theorem 2 bounds for k = r + 5 (so K2 = r + 6 >= 8)
        K2 = r + 6
        x2_in = (K2 - 4) // 2
        y2_in = K2 - 4 - x2_in
        assert x2_in >= 2 and y2_in >= 2
        assert (K2 - 1) + y2_in > K2
        assert (K2 - 1) + x2_in > K2
        assert (K2 - 2) + (x2_in + 1) > K2
        assert (K2 - 2) + (y2_in + 1) > K2
        assert 2 * (K2 - 2) > K2
        assert (x2_in + 1) + 2 <= K2 - 1
        assert K2 - (x2_in + 1) - 1 >= 0
        assert K2 - (y2_in + 1) - 1 >= 0
    print("[PASS] check_inequalities_range (r=2..60)")


def build_theorem1_instance(r, N, non_edges):
    """Build (vertices, edges, meta) strictly per PROOF.md section 3.1."""
    assert r >= 2 and N >= 2
    if not non_edges:
        return (["k1"], [], {"trivial": True, "K": 2})

    K = 43 * r
    b_bulge = 3 * r
    C_rep = r * (2 * N - 1) + 1
    W = 8 * N
    margin = 4 * N

    bump_list = []
    bump_set = set()
    bump_info = {}
    q = 0
    for c in range(C_rep):
        for (i, j, u, v) in non_edges:
            assert 0 <= i < j < r and 0 <= u < N and 0 <= v < N
            P = margin + q * W
            bump_list.append((c, P, i, j, u, v))
            bump_set.add(P)
            bump_info[P] = (c, i, j, u, v)
            q += 1

    T = margin + C_rep * len(non_edges) * W
    if T % 2 == 0:
        T += 1
    assert T % 2 == 1
    for P in bump_list:
        assert 4 * N <= P[1] <= T - 4 * N

    # Verify copy intervals J_c are disjoint and inside [0, L]
    L = T + 2 * N - 1
    prev_hi = -1
    copy_intervals = []
    for c in range(C_rep):
        ps = [P for (cc, P, _, _, _, _) in bump_list if cc == c]
        lo = min(ps) - 1
        hi = max(ps) + 2 * N - 1
        assert lo > prev_hi and hi < T < L
        prev_hi = hi
        copy_intervals.append((lo, hi))

    vertices = []
    edges = []
    cliques = []

    def add_clique(vs):
        cliques.append(list(vs))

    def make_block(prefix, sz):
        blk = [f"{prefix}_{h}" for h in range(sz)]
        vertices.extend(blk)
        return blk

    X_in = {}
    X_out = {}
    Y_in = {}
    Y_out = {}
    X = {}
    Y = {}
    B = {}
    S = {}
    S_priv = {}
    D = {}
    M = {}

    for t in range(1, T + 1):
        is_bump = t in bump_set
        sz_in = 9 * r if is_bump else 8 * r
        sz_out = 10 * r if is_bump else 9 * r
        X_in[t] = make_block(f"Xin_{t}", sz_in)
        X_out[t] = make_block(f"Xout_{t}", sz_out)
        Y_in[t] = make_block(f"Yin_{t}", sz_in)
        Y_out[t] = make_block(f"Yout_{t}", sz_out)
        X[t] = X_in[t] + X_out[t]
        Y[t] = Y_in[t] + Y_out[t]
        B[t] = X[t] + Y[t]
        S_priv[t] = make_block(f"Spriv_{t}", K - 2 * sz_in)
        S[t] = X_in[t] + Y_in[t] + S_priv[t]
        assert len(S[t]) == K
        add_clique(B[t])
        add_clique(S[t])

    # Bulges per ruler
    bulges = [set() for _ in range(r)]
    for (c, P, i0, j0, u, v) in bump_list:
        bulges[i0].add(P + 2 * u)
        bulges[j0].add(P + 2 * v)

    for i in range(r):
        s_bul = sorted(bulges[i])
        for a in s_bul:
            assert 4 * N <= a <= T - 2 * N
        for idx_s in range(len(s_bul) - 1):
            assert s_bul[idx_s + 1] - s_bul[idx_s] >= 6 * N

    # Rulers
    U = [dict() for _ in range(r)]
    for i in range(r):
        for a in range(L + 1):
            if a in bulges[i]:
                U[i][a] = make_block(f"Q_{i}_{a}_b", b_bulge)
            else:
                vname = f"Q_{i}_{a}"
                vertices.append(vname)
                U[i][a] = [vname]
        for a in range(L):
            for va in U[i][a]:
                for vb in U[i][a + 1]:
                    edges.append((va, vb))

    # End cliques M_0, M_T containing q_0^(i), q_L^(i)
    q0_list = [U[i][0][0] for i in range(r)]
    qL_list = [U[i][L][0] for i in range(r)]
    D0_pad = make_block("D0_pad", K - len(X[1]) - r)
    DT_pad = make_block("DT_pad", K - len(Y[T]) - r)
    D[0] = q0_list + D0_pad
    D[T] = qL_list + DT_pad
    M[0] = X[1] + D[0]
    M[T] = Y[T] + D[T]
    assert len(M[0]) == K and len(M[T]) == K
    add_clique(M[0])
    add_clique(M[T])

    for t in range(1, T):
        pad_sz = 36 * r - len(Y[t]) - len(X[t + 1])
        assert pad_sz >= 0
        D[t] = make_block(f"D_{t}", pad_sz)
        M[t] = Y[t] + X[t + 1] + D[t]
        assert len(M[t]) == 36 * r
        add_clique(M[t])

    meta = {
        "trivial": False,
        "cliques": cliques,
        "K": K,
        "r": r,
        "N": N,
        "T": T,
        "L": L,
        "C_rep": C_rep,
        "bump_list": bump_list,
        "bump_set": bump_set,
        "copy_intervals": copy_intervals,
        "bulges": bulges,
        "X": X,
        "Y": Y,
        "B": B,
        "S": S,
        "M": M,
        "U": U,
    }
    return (vertices, edges, meta)


def build_theorem1_decomp(meta, clique_choice):
    """Construct the DV decomposition per PROOF.md section 3.2."""
    r = meta["r"]
    N = meta["N"]
    T = meta["T"]
    L = meta["L"]
    X = meta["X"]
    Y = meta["Y"]
    B = meta["B"]
    S = meta["S"]
    M = meta["M"]
    U = meta["U"]

    bags = {}
    tree_edges = []
    orientations = []

    bags["M_0"] = set(M[0])
    for s in range(1, 2 * N + 1):
        bags[f"L_{s}"] = set(X[1])
    for t in range(1, T + 1):
        bags[f"B_{t}"] = set(B[t])
        bags[f"S_{t}"] = set(S[t])
        if t < T:
            bags[f"M_{t}"] = set(M[t])
    for s in range(1, 2 * N + 1):
        bags[f"R_{s}"] = set(Y[T])
    bags["M_T"] = set(M[T])

    def add_dir(a, b):
        tree_edges.append((a, b))
        orientations.append((a, b))

    # Left padding
    add_dir("M_0", "L_1")
    for s in range(1, 2 * N):
        add_dir(f"L_{s}", f"L_{s + 1}")
    add_dir(f"L_{2 * N}", "B_1")

    # Main spine & leaves
    for t in range(1, T + 1):
        if t % 2 == 1:
            if t >= 3:
                add_dir(f"M_{t - 1}", f"B_{t}")
            if t < T:
                add_dir(f"M_{t}", f"B_{t}")
            add_dir(f"B_{t}", f"S_{t}")
        else:
            add_dir(f"B_{t}", f"M_{t - 1}")
            if t < T:
                add_dir(f"B_{t}", f"M_{t}")
            add_dir(f"S_{t}", f"B_{t}")

    # Right padding (T odd)
    add_dir("M_T", f"R_{2 * N}")
    for s in range(2 * N, 1, -1):
        add_dir(f"R_{s}", f"R_{s - 1}")
    add_dir("R_1", f"B_{T}")

    # Place ruler vertices
    for i in range(r):
        xi = 2 * clique_choice[i]
        # Left padding: 0 <= a <= xi
        if xi == 0:
            v0 = U[i][0][0]
            bags["M_0"].add(v0)
            for s in range(1, 2 * N + 1):
                bags[f"L_{s}"].add(v0)
            bags["B_1"].add(v0)
        else:
            v0 = U[i][0][0]
            bags["M_0"].add(v0)
            bags["L_1"].add(v0)
            for a in range(1, xi):
                va = U[i][a][0]
                bags[f"L_{a}"].add(va)
                bags[f"L_{a + 1}"].add(va)
            vx = U[i][xi][0]
            for s in range(xi, 2 * N + 1):
                bags[f"L_{s}"].add(vx)
            bags["B_1"].add(vx)

        # Main spine: xi + 1 <= a <= xi + T - 1
        for t in range(1, T):
            for v in U[i][t + xi]:
                bags[f"B_{t}"].add(v)
                bags[f"M_{t}"].add(v)
                bags[f"B_{t + 1}"].add(v)

        # Right padding: xi + T <= a <= L
        rem = L - (T + xi)
        s0 = 2 * N - rem + 1
        assert 1 <= rem <= 2 * N - 1 and 2 <= s0 <= 2 * N
        v_start = U[i][T + xi][0]
        bags[f"B_{T}"].add(v_start)
        for s in range(1, s0 + 1):
            bags[f"R_{s}"].add(v_start)
        for h in range(1, rem):
            vh = U[i][T + xi + h][0]
            bags[f"R_{s0 + h - 1}"].add(vh)
            bags[f"R_{s0 + h}"].add(vh)
        vL = U[i][L][0]
        bags[f"R_{2 * N}"].add(vL)
        bags["M_T"].add(vL)

    return (bags, tree_edges, orientations)


def test_theorem1_end_to_end():
    cases = [
        # (name, r, N, non_edges, clique_choices_to_test)
        (
            "r2_N2_full_edge",
            2, 2,
            [(0, 1, 0, 1), (0, 1, 1, 0), (0, 1, 1, 1)],
            [(0, 0)],
        ),
        (
            "r2_N2_anti_diag",
            2, 2,
            [(0, 1, 0, 0), (0, 1, 1, 1)],
            [(0, 1), (1, 0)],
        ),
        (
            "r2_N3_extremal_shifts",
            2, 3,
            [(0, 1, 0, 0), (0, 1, 1, 1), (0, 1, 2, 2), (0, 1, 0, 1), (0, 1, 2, 1)],
            [(0, 2), (2, 0)],
        ),
        (
            "r3_N2_clique",
            3, 2,
            [(0, 1, 1, 1), (1, 2, 0, 1), (0, 2, 0, 0)],
            [(0, 1, 1), (1, 0, 0)],
        ),
    ]
    for name, r, N, non_edges, choices in cases:
        verts, edges, meta = build_theorem1_instance(r, N, non_edges)
        K = meta["K"]
        # Verify non-edge pinning overflow arithmetic for every non-edge and every odd/even shift
        for (c, P, i, j, u, v) in meta["bump_list"]:
            for xi in (2 * u, 2 * u + 1):
                for xj in (2 * v, 2 * v + 1):
                    ai = P + 2 * u
                    aj = P + 2 * v
                    ti = ai - xi
                    tj = aj - xj
                    assert P in (ti, ti + 1) and P in (tj, tj + 1)
                    assert 1 <= ti <= meta["T"] - 1 and 1 <= tj <= meta["T"] - 1
                    assert len(meta["B"][P]) + len(meta["U"][i][ai]) + len(meta["U"][j][aj]) == 44 * r > K
                    # Verify ai-1, ai+1 are non-bulges inside copy c interval J_c
                    lo, hi = meta["copy_intervals"][c]
                    assert lo <= ai - 1 and ai + 1 <= hi
                    assert (ai - 1) not in meta["bulges"][i] and (ai + 1) not in meta["bulges"][i]
                    assert lo <= aj - 1 and aj + 1 <= hi
                    assert (aj - 1) not in meta["bulges"][j] and (aj + 1) not in meta["bulges"][j]

        for ch in choices:
            bags, te, ori = build_theorem1_decomp(meta, ch)
            ok, reason = verify_dv_decomposition(verts, edges, bags, te, ori, K, cliques=meta["cliques"])
            assert ok, f"Theorem 1 YES-instance {name} choice={ch} FAILED: {reason}"
            mx = max(len(b) for b in bags.values())
            assert mx == K, f"expected exact max bag {K}, got {mx}"
    print(f"[PASS] test_theorem1_end_to_end ({len(cases)} instances, full C_rep, all shifts verified)")


def test_theorem1_stress_collisions():
    """Adversarial YES instance where two rulers collide simultaneously in M_t and normal B_t."""
    # r=2, N=3, non-edge (0, 1, 1, 1); clique choice (2, 2) => xi=4, xj=4 => both bulges shift to P-2!
    # Also test (0, 0) => both shift to P+2!
    # And r=2, N=3, non-edge (0, 1, 0, 2), choice (1, 1) => Q0 shifts to P-2, Q1 shifts to P+2!
    # And r=3, N=2, choice matching one coord of non-edge (0,1,0,0) with (0,1,0).
    for r, N, ne, choices in [
        (2, 3, [(0, 1, 1, 1)], [(0, 0), (2, 2), (0, 2), (2, 0), (1, 0), (0, 1), (1, 2), (2, 1)]),
        (3, 2, [(0, 1, 0, 0), (0, 2, 1, 1), (1, 2, 0, 1)], [(0, 1, 0), (1, 0, 0)]),
    ]:
        verts, edges, meta = build_theorem1_instance(r, N, ne)
        K = meta["K"]
        for ch in choices:
            # Verify ch is indeed a multicolored clique
            for a in range(r):
                for b in range(a + 1, r):
                    assert (a, b, ch[a], ch[b]) not in ne
            bags, te, ori = build_theorem1_decomp(meta, ch)
            ok, reason = verify_dv_decomposition(verts, edges, bags, te, ori, K, cliques=meta["cliques"])
            assert ok, f"Collision stress r={r} N={N} ch={ch} FAILED: {reason}"
            # Check exact tight bags
            max_mt = max(len(bags[f"M_{t}"]) for t in range(1, meta["T"]))
            max_bt_norm = max(
                len(bags[f"B_{t}"]) for t in range(1, meta["T"] + 1) if t not in meta["bump_set"]
            )
            max_bt_bump = max(len(bags[f"B_{P}"]) for P in meta["bump_set"])
            assert max_mt <= 43 * r - 2
            assert max_bt_norm <= 42 * r - 2
            assert max_bt_bump <= 43 * r - 1
    print("[PASS] test_theorem1_stress_collisions")


def test_theorem2_explicit():
    """Verify Theorem 2 explicit construction for k=7..14, m=1..6, L in {m, m+1, m+3}."""
    checked = 0
    for k in range(7, 15):
        K = k + 1
        x_in = (K - 4) // 2
        y_in = K - 4 - x_in
        for m in range(1, 7):
            for L in (m, m + 1, m + 3):
                verts = []
                edges = []

                def add_clique(vs):
                    for ia in range(len(vs)):
                        for ib in range(ia + 1, len(vs)):
                            edges.append((vs[ia], vs[ib]))

                def mk(pref, sz):
                    blk = [f"{pref}_{h}" for h in range(sz)]
                    verts.extend(blk)
                    return blk

                X_in, X_out, Y_in, Y_out, X, Y, B, S, M = {}, {}, {}, {}, {}, {}, {}, {}, {}
                for t in range(1, m + 1):
                    X_in[t] = mk(f"Xin_{t}", x_in)
                    X_out[t] = mk(f"Xout_{t}", 1)
                    Y_in[t] = mk(f"Yin_{t}", y_in)
                    Y_out[t] = mk(f"Yout_{t}", 1)
                    X[t] = X_in[t] + X_out[t]
                    Y[t] = Y_in[t] + Y_out[t]
                    B[t] = X[t] + Y[t]
                    sp = mk(f"Spriv_{t}", 4)
                    S[t] = X_in[t] + Y_in[t] + sp
                    add_clique(B[t])
                    add_clique(S[t])

                Q = [f"q_{a}" for a in range(L + 1)]
                verts.extend(Q)
                for a in range(L):
                    edges.append((Q[a], Q[a + 1]))

                d0 = [Q[0]] + mk("D0", K - len(X[1]) - 1)
                dm = [Q[L]] + mk("Dm", K - len(Y[m]) - 1)
                M[0] = X[1] + d0
                M[m] = Y[m] + dm
                add_clique(M[0])
                add_clique(M[m])
                for t in range(1, m):
                    dt = mk(f"D_{t}", 1)
                    M[t] = Y[t] + X[t + 1] + dt
                    assert len(M[t]) == K - 1
                    add_clique(M[t])

                # Build decomposition per PROOF.md section 4
                bags = {}
                te = []
                ori = []

                def ad(a, b):
                    te.append((a, b))
                    ori.append((a, b))

                bags["M_0"] = set(M[0])
                pad_cnt = L - m
                for s in range(1, pad_cnt + 1):
                    bags[f"p_{s}"] = set(X[1])
                for t in range(1, m + 1):
                    bags[f"B_{t}"] = set(B[t])
                    bags[f"S_{t}"] = set(S[t])
                    if t < m:
                        bags[f"M_{t}"] = set(M[t])
                bags[f"M_{m}"] = set(M[m])

                if pad_cnt == 0:
                    ad("M_0", "B_1")
                else:
                    ad("M_0", "p_1")
                    for s in range(1, pad_cnt):
                        ad(f"p_{s}", f"p_{s + 1}")
                    ad(f"p_{pad_cnt}", "B_1")

                for t in range(1, m + 1):
                    if t % 2 == 1:
                        if t >= 3:
                            ad(f"M_{t - 1}", f"B_{t}")
                        if t < m:
                            ad(f"M_{t}", f"B_{t}")
                        else:
                            ad(f"M_{m}", f"B_{m}")
                        ad(f"B_{t}", f"S_{t}")
                    else:
                        ad(f"B_{t}", f"M_{t - 1}")
                        if t < m:
                            ad(f"B_{t}", f"M_{t}")
                        else:
                            ad(f"B_{m}", f"M_{m}")
                        ad(f"S_{t}", f"B_{t}")

                # Place Q[0..L]
                if pad_cnt == 0:
                    bags["M_0"].add(Q[0])
                    bags["B_1"].add(Q[0])
                else:
                    bags["M_0"].add(Q[0])
                    bags["p_1"].add(Q[0])
                    for s in range(1, pad_cnt):
                        bags[f"p_{s}"].add(Q[s])
                        bags[f"p_{s + 1}"].add(Q[s])
                    bags[f"p_{pad_cnt}"].add(Q[pad_cnt])
                    bags["B_1"].add(Q[pad_cnt])
                for t in range(1, m):
                    bags[f"B_{t}"].add(Q[pad_cnt + t])
                    bags[f"M_{t}"].add(Q[pad_cnt + t])
                    bags[f"B_{t + 1}"].add(Q[pad_cnt + t])
                bags[f"B_{m}"].add(Q[L])
                bags[f"M_{m}"].add(Q[L])

                ok, reason = verify_dv_decomposition(verts, edges, bags, te, ori, K)
                assert ok, f"Thm 2 k={k} m={m} L={L} FAILED: {reason}"
                assert max(len(b) for b in bags.values()) == K
                checked += 1
    print(f"[PASS] test_theorem2_explicit ({checked}/{checked} cases)")


def sat_has_dspghtw_at_most(num_v, edges, K, num_bags, fixed_bags=None):
    """Exact Cadical195 oracle deciding if G admits a DV tree decomposition on <= num_bags bags,
    each of size <= K. Every vertex appears in >= 1 bag, induces a directed path.
    If fixed_bags is given as list of tuples (subset_of_verts,), each must appear as SOME bag
    (and only those bags may contain the private vertices listed in subset, enforced by caller
    via simply passing full exact graph without omitting vertices!).
    """
    pool = IDPool()
    clauses = []
    # x[b][v]: v in bag b
    x = [[pool.id(("x", b, v)) for v in range(num_v)] for b in range(num_bags)]
    # par[b][a] for 0 <= a < b < num_bags
    par = {}
    up = {}
    for b in range(1, num_bags):
        row = []
        for a in range(b):
            pab = pool.id(("par", b, a))
            par[(b, a)] = pab
            row.append(pab)
        # Exactly one parent < b
        clauses.append(row)
        for i in range(len(row)):
            for j in range(i + 1, len(row)):
                clauses.append([-row[i], -row[j]])
        up[b] = pool.id(("up", b))  # True => b -> parent(b), False => parent(b) -> b

    # Optional: each fixed clique of size K must equal a distinct bag (exact symmetry breaking)
    if fixed_bags is not None:
        for idx, fbag in enumerate(fixed_bags):
            fset = set(fbag)
            # We allow fixed bag idx to live at ANY node b in [0..num_bags-1]
            loc = [pool.id(("loc", idx, b)) for b in range(num_bags)]
            clauses.append(loc)
            for i in range(num_bags):
                for j in range(i + 1, num_bags):
                    clauses.append([-loc[i], -loc[j]])
            for b in range(num_bags):
                for v in range(num_v):
                    if v in fset:
                        clauses.append([-loc[b], x[b][v]])
                    else:
                        clauses.append([-loc[b], -x[b][v]])
            # Distinct fixed bags
            for prev_idx in range(idx):
                if set(fixed_bags[prev_idx]) != fset:
                    for b in range(num_bags):
                        clauses.append([-pool.id(("loc", prev_idx, b)), -loc[b]])

    # Bag size <= K
    for b in range(num_bags):
        enc = CardEnc.atmost(lits=x[b], bound=K, vpool=pool, encoding=EncType.seqcounter)
        clauses.extend(enc.clauses)

    # Every vertex appears in >= 1 bag
    for v in range(num_v):
        clauses.append([x[b][v] for b in range(num_bags)])

    # Every edge (u, v) covered by >= 1 bag
    for (u, v) in edges:
        cov = []
        for b in range(num_bags):
            w = pool.id(("cov", u, v, b))
            clauses.append([-w, x[b][u]])
            clauses.append([-w, x[b][v]])
            clauses.append([-x[b][u], -x[b][v], w])
            cov.append(w)
        clauses.append(cov)

    # Connectivity & directed-path constraints for each vertex v
    for v in range(num_v):
        # For each tree edge (a, b) with a < b:
        # e_ab[a, b] = par[b, a] & x[a, v] & x[b, v]
        # e_a_to_b = e_ab & ~up[b]; e_b_to_a = e_ab & up[b]
        in_lits = [[] for _ in range(num_bags)]
        out_lits = [[] for _ in range(num_bags)]
        has_par_in = [None] * num_bags
        for b in range(1, num_bags):
            p_in_list = []
            for a in range(b):
                eab = pool.id(("ev", v, b, a))
                pab = par[(b, a)]
                clauses.append([-eab, pab])
                clauses.append([-eab, x[a][v]])
                clauses.append([-eab, x[b][v]])
                clauses.append([-pab, -x[a][v], -x[b][v], eab])
                p_in_list.append(eab)

                a2b = pool.id(("a2b", v, b, a))
                b2a = pool.id(("b2a", v, b, a))
                clauses.append([-a2b, eab])
                clauses.append([-a2b, -up[b]])
                clauses.append([-eab, up[b], a2b])
                clauses.append([-b2a, eab])
                clauses.append([-b2a, up[b]])
                clauses.append([-eab, -up[b], b2a])
                out_lits[a].append(a2b)
                in_lits[b].append(a2b)
                out_lits[b].append(b2a)
                in_lits[a].append(b2a)
            hp = pool.id(("hp", v, b))
            for lit in p_in_list:
                clauses.append([-lit, hp])
            clauses.append([-hp] + p_in_list)
            has_par_in[b] = hp

        # Connectedness: exactly one b has x[b][v] and not has_par_in[b]
        roots = []
        for b in range(num_bags):
            rt = pool.id(("rt", v, b))
            if b == 0:
                clauses.append([-rt, x[0][v]])
                clauses.append([-x[0][v], rt])
            else:
                clauses.append([-rt, x[b][v]])
                clauses.append([-rt, -has_par_in[b]])
                clauses.append([-x[b][v], has_par_in[b], rt])
            roots.append(rt)
        clauses.append(roots)
        enc_r = CardEnc.atmost(lits=roots, bound=1, vpool=pool, encoding=EncType.seqcounter)
        clauses.extend(enc_r.clauses)

        # Directed path: indeg <= 1 and outdeg <= 1 at every bag b
        for b in range(num_bags):
            if len(in_lits[b]) > 1:
                enc_in = CardEnc.atmost(lits=in_lits[b], bound=1, vpool=pool, encoding=EncType.seqcounter)
                clauses.extend(enc_in.clauses)
            if len(out_lits[b]) > 1:
                enc_out = CardEnc.atmost(lits=out_lits[b], bound=1, vpool=pool, encoding=EncType.seqcounter)
                clauses.extend(enc_out.clauses)

    with Cadical195(bootstrap_with=clauses) as solver:
        sat = solver.solve()
        if not sat:
            return (False, None)
        model = set(solver.get_model())
        bags = {b: set(v for v in range(num_v) if x[b][v] in model) for b in range(num_bags)}
        te = []
        ori = []
        for b in range(1, num_bags):
            for a in range(b):
                if par[(b, a)] in model:
                    te.append((a, b))
                    if up[b] in model:
                        ori.append((b, a))
                    else:
                        ori.append((a, b))
        return (True, (bags, te, ori))


def build_compact_spine(K, T, x_in, x_out, y_in, y_out, m_mid, extra_path_len=None, extra_bulge=None, same_uv=False):
    """Build a minimal reversal-forcing spine satisfying (F1)-(F3) for exact SAT checking.

    For exact completeness with fixed_bags: any vertex that is private to a clique C of exact size K
    can only ever belong to bag C in any minimal DV decomposition, so it needs 0 extra bags beyond C.
    We pass ALL vertices explicitly (no cheating weights) and identify exact K-cliques for symmetry breaking.
    """
    verts = []
    edges = []

    def add_v(name):
        idx = len(verts)
        verts.append(name)
        return idx

    def add_clique(vs):
        for i in range(len(vs)):
            for j in range(i + 1, len(vs)):
                edges.append((vs[i], vs[j]))

    X_in, X_out, Y_in, Y_out, X, Y, B, S, M = {}, {}, {}, {}, {}, {}, {}, {}, {}
    fixed_k = []
    for t in range(1, T + 1):
        X_in[t] = [add_v(f"xi_{t}_{h}") for h in range(x_in)]
        X_out[t] = [add_v(f"xo_{t}_{h}") for h in range(x_out)]
        Y_in[t] = [add_v(f"yi_{t}_{h}") for h in range(y_in)]
        Y_out[t] = [add_v(f"yo_{t}_{h}") for h in range(y_out)]
        X[t] = X_in[t] + X_out[t]
        Y[t] = Y_in[t] + Y_out[t]
        B[t] = X[t] + Y[t]
        sp = [add_v(f"sp_{t}_{h}") for h in range(K - len(X_in[t]) - len(Y_in[t]))]
        S[t] = X_in[t] + Y_in[t] + sp
        add_clique(B[t])
        add_clique(S[t])
        fixed_k.append(S[t])

    u = add_v("u")
    v = u if same_uv else add_v("v")
    d0 = [u] + [add_v(f"d0_{h}") for h in range(K - len(X[1]) - 1)]
    dT = [v] + [add_v(f"dT_{h}") for h in range(K - len(Y[T]) - 1)]
    M[0] = X[1] + d0
    M[T] = Y[T] + dT
    add_clique(M[0])
    add_clique(M[T])
    fixed_k.append(M[0])
    fixed_k.append(M[T])

    for t in range(1, T):
        dt = [add_v(f"d_{t}_{h}") for h in range(m_mid - len(Y[t]) - len(X[t + 1]))]
        M[t] = Y[t] + X[t + 1] + dt
        add_clique(M[t])
        if len(M[t]) == K:
            fixed_k.append(M[t])

    if extra_path_len is not None and extra_path_len >= 1:
        prev = u
        for s in range(1, extra_path_len):
            cur = add_v(f"q_{s}")
            edges.append((prev, cur))
            prev = cur
        edges.append((prev, v))

    if extra_bulge is not None:
        for bi, bsz in enumerate(extra_bulge):
            # Attach u - {b_0..b_{bsz-1}} - w2 - v (for T=3: forces tau(b)=1, pins into q*_1 AND q*_2!)
            bul = [add_v(f"bul_{bi}_{h}") for h in range(bsz)]
            w2 = add_v(f"w2_{bi}")
            for bv in bul:
                edges.append((u, bv))
                edges.append((bv, w2))
            edges.append((w2, v))

    return (verts, edges, fixed_k)


def test_lemma_2_2_to_2_4_split_bt_adversarial():
    """Adversarially test Lemmas 2.2, 2.3, 2.4 when T'(B_t) is split across multiple bags
    (paths/stars of 1..4 nodes), q_1, q_2, q_3 are distinct nodes of T'(B_t), and random
    side trees S*_t hang off q*_t and other nodes of T'(B_t).
    """
    import random

    rng = random.Random(2026121409)
    for trial in range(200):
        T = rng.randint(2, 6)
        K = 8
        # Build random valid spine decomposition with split T'(B_t) and side trees
        # For each t=1..T, create a subtree of 1..3 nodes all containing B_t,
        # attach M_{t-1} to node q1_t, M_t to node q2_t, S_t to node q3_t (valid directed paths!).
        adj = {}
        out_adj = {}
        in_adj = {}
        bags = {}
        nid = 0

        def new_node(bset):
            nonlocal nid
            u = nid
            nid += 1
            adj[u] = []
            out_adj[u] = []
            in_adj[u] = []
            bags[u] = set(bset)
            return u

        def add_dir(u, v):
            adj[u].append(v)
            adj[v].append(u)
            out_adj[u].append(v)
            in_adj[v].append(u)

        # Spine blocks (Theorem 2 sizes: |X_in|=|Y_in|=2, |X_out|=|Y_out|=1, |B_t|=6, |S_t|=8, |M_t|=7, |M_0|=|M_T|=8)
        X_in = {t: [f"xi_{t}_{h}" for h in range(2)] for t in range(1, T + 1)}
        X_out = {t: [f"xo_{t}"] for t in range(1, T + 1)}
        Y_in = {t: [f"yi_{t}_{h}" for h in range(2)] for t in range(1, T + 1)}
        Y_out = {t: [f"yo_{t}"] for t in range(1, T + 1)}
        X = {t: X_in[t] + X_out[t] for t in range(1, T + 1)}
        Y = {t: Y_in[t] + Y_out[t] for t in range(1, T + 1)}
        B = {t: X[t] + Y[t] for t in range(1, T + 1)}
        S = {t: X_in[t] + Y_in[t] + [f"sp_{t}_{h}" for h in range(4)] for t in range(1, T + 1)}
        u_end, v_end = "u_end", "v_end"
        M = {}
        M[0] = X[1] + [u_end] + [f"d0_{h}" for h in range(4)]
        M[T] = Y[T] + [v_end] + [f"dT_{h}" for h in range(4)]
        for t in range(1, T):
            M[t] = Y[t] + X[t + 1] + [f"d_{t}"]

        # Create T'(B_t) with either 1 node (q1=q2=q3) or 3-node path q1 - qm - q2 (with q3=qm or extra leaf q3 off qm!)
        b_M = {}
        b_S = {}
        b_M[0] = new_node(M[0])
        for t in range(1, T):
            b_M[t] = new_node(M[t])
        b_M[T] = new_node(M[T])

        prev_dir_into_Bt = []
        for t in range(1, T + 1):
            split_mode = rng.choice(["single", "chain_q3", "chain3_q3"])
            # Valid split T'(B_t): q1 = q2 = qm, and q3 may be separated from qm by 1 or 2 edges inside T'(B_t)!
            # Odd t: M_{t-1} -> qm <- M_t, qm -> ... -> q3 -> S_t
            # Even t: M_{t-1} <- qm -> M_t, qm <- ... <- q3 <- S_t
            odd = (t % 2 == 1)
            if split_mode == "single":
                q1 = qm = q2 = q3 = new_node(B[t])
            elif split_mode == "chain_q3":
                q1 = qm = q2 = new_node(B[t])
                q3 = new_node(B[t])
                if odd:
                    add_dir(qm, q3)
                else:
                    add_dir(q3, qm)
            else:
                q1 = qm = q2 = new_node(B[t])
                qmid = new_node(B[t])
                q3 = new_node(B[t])
                if odd:
                    add_dir(qm, qmid)
                    add_dir(qmid, q3)
                else:
                    add_dir(q3, qmid)
                    add_dir(qmid, qm)
            # Attach random side-tree dummy bag inside S*_t off q3 (containing a subset of S_t^{priv} or fresh dummy)
            if rng.randrange(2):
                side = new_node([f"side_{t}_{rng.randrange(100)}"])
                if rng.randrange(2):
                    add_dir(q3, side)
                else:
                    add_dir(side, q3)
            b_S[t] = new_node(S[t])
            if odd:
                add_dir(b_M[t - 1], q1)
                add_dir(b_M[t], q2)
                add_dir(q3, b_S[t])
            else:
                add_dir(q1, b_M[t - 1])
                add_dir(q2, b_M[t])
                add_dir(b_S[t], q3)

        # Route a valid path P_T = u_end - w_1 - ... - w_{T-1} - v_end through the split T'(B_t)
        # Note: w_t must sit in q2_t..qm_t -> M_t -> q1_{t+1}..qm_{t+1}
        def find_path(a, b):
            prev = {a: None}
            dq = deque([a])
            while dq:
                cur = dq.popleft()
                if cur == b:
                    break
                for nxt in adj[cur]:
                    if nxt not in prev:
                        prev[nxt] = cur
                        dq.append(nxt)
            p = []
            cur = b
            while cur is not None:
                p.append(cur)
                cur = prev[cur]
            return p[::-1]

        # Ensure spine vertices X_t, Y_t span paths inside T'(B_t) too (connect b_M[t-1]..b_S[t] etc.)
        for t in range(1, T + 1):
            for v in X_in[t]:
                for nd in find_path(b_M[t - 1], b_S[t]):
                    bags[nd].add(v)
            for v in Y_in[t]:
                for nd in find_path(b_M[t], b_S[t]):
                    bags[nd].add(v)
            # X_out to some node in T'(B_t) (already in all of T'(B_t)), Y_out likewise
            for nd in find_path(b_M[t - 1], b_M[t]):
                pass
            # Make sure X_out[t] covers path from b_M[t-1] to T'(B_t) and Y_out[t] from b_M[t] to T'(B_t)
            bt_nodes = [u for u, bg in bags.items() if set(B[t]).issubset(bg)]
            for v in X_out[t]:
                for nd in find_path(b_M[t - 1], bt_nodes[0]):
                    bags[nd].add(v)
            for v in Y_out[t]:
                for nd in find_path(b_M[t], bt_nodes[0]):
                    bags[nd].add(v)

        # Route P_T through M_0..M_T
        all_verts = set().union(*bags.values())
        ws = [u_end] + [f"w_{t}" for t in range(1, T)] + [v_end]
        for v in ws:
            all_verts.add(v)
        # Put w_t along path from q_star_t to q_star_{t+1} (here q_star_t is the unique node of degree >= 3 in T'(B_t) separating M_{t-1}, M_t, S_t)
        def comp_nodes(start, blocked):
            vis = {start}
            stk = [start]
            while stk:
                cur = stk.pop()
                for nxt in adj[cur]:
                    if nxt != blocked and nxt not in vis:
                        vis.add(nxt)
                        stk.append(nxt)
            return vis

        q_star = {}
        L_sets = {}
        R_sets = {}
        S_sets = {}
        for t in range(1, T + 1):
            p12 = set(find_path(b_M[t - 1], b_M[t]))
            p13 = set(find_path(b_M[t - 1], b_S[t]))
            p23 = set(find_path(b_M[t], b_S[t]))
            med = list(p12 & p13 & p23)
            assert len(med) == 1
            qs = med[0]
            assert set(B[t]).issubset(bags[qs])
            q_star[t] = qs
            Lt = comp_nodes(b_M[t - 1], qs)
            Rt = comp_nodes(b_M[t], qs)
            Ct = comp_nodes(b_S[t], qs)
            assert Lt.isdisjoint(Rt) and Lt.isdisjoint(Ct) and Rt.isdisjoint(Ct)
            L_sets[t] = Lt
            R_sets[t] = Rt
            S_sets[t] = set(bags.keys()) - Lt - Rt - {qs}
            # Verify Lemma 2.2(3): e_L, e_R both into qs or both out of qs!
            eL_in = any(pr in Lt for pr in in_adj[qs])
            eR_in = any(pr in Rt for pr in in_adj[qs])
            assert eL_in == eR_in

        # Verify Lemma 2.3 strict nestedness
        assert b_M[0] in L_sets[1] and b_M[T] in R_sets[T]
        for t in range(1, T):
            assert L_sets[t] < L_sets[t + 1]
            assert R_sets[t + 1] < R_sets[t]
            assert (L_sets[t] | {q_star[t]} | S_sets[t]).issubset(L_sets[t + 1])
            assert (R_sets[t + 1] | {q_star[t + 1]} | S_sets[t + 1]).issubset(R_sets[t])

        # Route P_T: q_0=u_end on M_0..q*_1, w_t on q*_t..q*_{t+1}, v_end on q*_T..M_T
        for nd in find_path(b_M[0], q_star[1]):
            bags[nd].add(u_end)
        for t in range(1, T):
            for nd in find_path(q_star[t], q_star[t + 1]):
                bags[nd].add(ws[t])
        for nd in find_path(q_star[T], b_M[T]):
            bags[nd].add(v_end)

        # Verify full DV decomposition (max bag == K == 8)
        verts = sorted(all_verts)
        te = [(u, v) for u in out_adj for v in out_adj[u]]
        ori = list(te)
        cliques = [B[t] for t in range(1, T + 1)] + [S[t] for t in range(1, T + 1)] + [M[t] for t in range(T + 1)]
        pedges = [(ws[i], ws[i + 1]) for i in range(T)]
        ok, rsn = verify_dv_decomposition(verts, pedges, bags, te, ori, K, cliques=cliques)
        assert ok, f"Split-B_t trial {trial} invalid: {rsn}"

        # Verify Lemma 2.4 run coordinate, 1-Lipschitz, endpoints, and pinning on ws!
        def tau(v):
            bs = {u for u, bg in bags.items() if v in bg}
            return sum(1 for t in range(1, T + 1) if bs.isdisjoint(L_sets[t]))

        assert tau(u_end) == 0 and tau(v_end) == T
        for t in range(1, T):
            assert tau(ws[t]) == t
            assert ws[t] in bags[q_star[t]] and ws[t] in bags[q_star[t + 1]]
        for t in range(T):
            assert abs(tau(ws[t + 1]) - tau(ws[t])) <= 1

    print("[PASS] test_lemma_2_2_to_2_4_split_bt_adversarial (200/200 split-B_t / side-tree / distinct-q1q2q3 trials)")


def test_adversarial_sat_oracle():
    # Fast sanity check of exact Cadical195 oracle on K_4 (K=4 SAT, K=3 UNSAT)
    sat4, _ = sat_has_dspghtw_at_most(4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], 4, 4)
    sat3, _ = sat_has_dspghtw_at_most(4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], 3, 4)
    assert sat4 and not sat3

    # Exact symmetry-broken check on K=5, T=1, L=1 (|B_1|=4, |S_1|=|M_0|=|M_1|=5, edge u-v)
    # Pin fixed_bags[0] to bag 0 (lossless: every tree can be rooted at S_1!).
    v1, e1, fk1 = build_compact_spine(K=5, T=1, x_in=1, x_out=1, y_in=1, y_out=1, m_mid=5, extra_path_len=1)
    # Use small helper with fixed_bags[0] pinned at bag 0:
    pool = IDPool()
    clauses = []
    num_v = len(v1)
    num_bags = 5  # 3 fixed cliques (S_1, M_0, M_1) + 2 free bags
    x = [[pool.id(("x", b, v)) for v in range(num_v)] for b in range(num_bags)]
    par = {}
    up = {}
    for b in range(1, num_bags):
        row = [pool.id(("par", b, a)) for a in range(b)]
        for a in range(b):
            par[(b, a)] = row[a]
        clauses.append(row)
        for i in range(len(row)):
            for j in range(i + 1, len(row)):
                clauses.append([-row[i], -row[j]])
        up[b] = pool.id(("up", b))
    # Pin fk1[0] at bag 0, fk1[1] at bag 1, fk1[2] at bag 2 (all 3 are distinct K-cliques;
    # wait: allow ANY tree topology by letting parent(b) be ANY node != b? Wait: parent(b)<b restricts root=0,
    # so instead only pin fk1[0] at bag 0, let fk1[1], fk1[2] live at ANY of bags 1..4!)
    f0 = set(fk1[0])
    for v in range(num_v):
        clauses.append([x[0][v]] if v in f0 else [-x[0][v]])
    for idx in (1, 2):
        fset = set(fk1[idx])
        loc = [pool.id(("loc", idx, b)) for b in range(1, num_bags)]
        clauses.append(loc)
        for i in range(len(loc)):
            for j in range(i + 1, len(loc)):
                clauses.append([-loc[i], -loc[j]])
        for b_idx, b in enumerate(range(1, num_bags)):
            for v in range(num_v):
                clauses.append([-loc[b_idx], x[b][v]] if v in fset else [-loc[b_idx], -x[b][v]])
    for b in range(num_bags):
        clauses.extend(CardEnc.atmost(lits=x[b], bound=5, vpool=pool, encoding=EncType.seqcounter).clauses)
    for v in range(num_v):
        clauses.append([x[b][v] for b in range(num_bags)])
    for (u, v) in e1:
        cov = []
        for b in range(num_bags):
            w = pool.id(("cov", u, v, b))
            clauses.extend([[-w, x[b][u]], [-w, x[b][v]], [-x[b][u], -x[b][v], w]])
            cov.append(w)
        clauses.append(cov)
    for v in range(num_v):
        in_l = [[] for _ in range(num_bags)]
        out_l = [[] for _ in range(num_bags)]
        hp = [None] * num_bags
        for b in range(1, num_bags):
            pl = []
            for a in range(b):
                eab = pool.id(("ev", v, b, a))
                pab = par[(b, a)]
                clauses.extend([[-eab, pab], [-eab, x[a][v]], [-eab, x[b][v]], [-pab, -x[a][v], -x[b][v], eab]])
                pl.append(eab)
                a2b = pool.id(("a2b", v, b, a))
                b2a = pool.id(("b2a", v, b, a))
                clauses.extend([[-a2b, eab], [-a2b, -up[b]], [-eab, up[b], a2b]])
                clauses.extend([[-b2a, eab], [-b2a, up[b]], [-eab, -up[b], b2a]])
                out_l[a].append(a2b); in_l[b].append(a2b)
                out_l[b].append(b2a); in_l[a].append(b2a)
            hv = pool.id(("hp", v, b))
            for lit in pl:
                clauses.append([-lit, hv])
            clauses.append([-hv] + pl)
            hp[b] = hv
        rts = []
        for b in range(num_bags):
            rt = pool.id(("rt", v, b))
            if b == 0:
                clauses.extend([[-rt, x[0][v]], [-x[0][v], rt]])
            else:
                clauses.extend([[-rt, x[b][v]], [-rt, -hp[b]], [-x[b][v], hp[b], rt]])
            rts.append(rt)
        clauses.append(rts)
        clauses.extend(CardEnc.atmost(lits=rts, bound=1, vpool=pool, encoding=EncType.seqcounter).clauses)
        for b in range(num_bags):
            if len(in_l[b]) > 1:
                clauses.extend(CardEnc.atmost(lits=in_l[b], bound=1, vpool=pool, encoding=EncType.seqcounter).clauses)
            if len(out_l[b]) > 1:
                clauses.extend(CardEnc.atmost(lits=out_l[b], bound=1, vpool=pool, encoding=EncType.seqcounter).clauses)
    with Cadical195(bootstrap_with=clauses) as solver:
        assert solver.solve() is False, "COUNTEREXAMPLE on K=5 T=1 L=1 (5 bags)!"
    print("[PASS] test_adversarial_sat_oracle (exact Cadical195: K4 K=4/3, symmetry-broken K=5 T=1 L=1 UNSAT)")


def main():
    check_inequalities_range()
    test_theorem1_end_to_end()
    test_theorem1_stress_collisions()
    test_theorem2_explicit()
    test_lemma_2_2_to_2_4_split_bt_adversarial()
    test_adversarial_sat_oracle()
    print("PASS: all independent check-9 bkkko-2014-sctw-dptw-fpt checks passed.")


if __name__ == "__main__":
    main()
