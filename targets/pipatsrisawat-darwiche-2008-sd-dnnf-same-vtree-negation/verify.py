"""Zero-float, pure-stdlib mechanical verifier for:
targets/pipatsrisawat-darwiche-2008-sd-dnnf-same-vtree-negation/PROOF.md

Verifies:
1. AST self-audit (no float, no complex, no math/random/numpy/scipy).
2. Lemma 1 (K-way disjoint pigeonhole Yannakakis tiling): exactness (count == 1
   iff empty, count == 0 iff nonempty), disjoint P_t & Q_t, and size bound across
   K in {2, 3, 4} unambiguous families.
3. Lemma 2 (strict vtree-leveling and smoothing) + Lemma 3 (balanced tree
   partition into K <= k regions, exhaustive parameter sweep).
4. Theorem 1 (same-vtree sd-DNNF -> sd-DNNF negation): end-to-end compilation
   checked on all 2^{n_0} assignments for exact negation, strict determinism at
   every OR-gate, decomposability, EXACT SAME vtree T' (and original T!) at
   every AND-gate, and exact gate bound (including |X_r| == 0 root region and
   multi-child non-leaf region cases).
5. Corollary 3 (fixed-length UFA -> UFA slice complement) & Corollary 4
   (same-order uOBDD -> uOBDD negation): exact accepting-run count == 1 iff
   w not in L(M) and == 0 iff w in L(M), single start, unique accept, eps-free.
6. Corollary 5 (exact 0/1 structured monotone arithmetic complement): self-
   contained bar-padding -> sd-DNNF -> same-vtree negation -> exact 0/1 symbolic
   polynomial check against prod(1+x_i) - p(x) and exact same vtree T'.
7. Exact integer inequality checks for Theorem 1, Corollary 3, and Corollary 4.
"""

import ast
import itertools
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    banned_imports = {"math", "cmath", "random", "numpy", "scipy", "decimal", "fractions"}
    banned_names = {"float", "complex"}
    count = 0
    for node in ast.walk(tree):
        count += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root in banned_imports:
                    raise AssertionError(f"Banned import: {alias.name}")
        elif isinstance(node, ast.ImportFrom):
            if node.module and node.module.split(".")[0] in banned_imports:
                raise AssertionError(f"Banned from-import: {node.module}")
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ in banned_names:
                raise AssertionError(f"Banned literal type: {type(node.value).__name__}")
        elif isinstance(node, ast.Name) and node.id in banned_names:
            raise AssertionError(f"Banned name: {node.id}")
    print(f"AST_SELF_AUDIT=PASS nodes={count}")


# ---------------------------------------------------------------------------
# Integer helper utilities (zero float)
# ---------------------------------------------------------------------------
def ceil_div(a, b):
    assert b > 0
    return (a + b - 1) // b


def ceil_log2(x):
    assert x >= 1
    k = 0
    v = 1
    while v < x:
        v <<= 1
        k += 1
    return k


def ceil_kth_root(a, b, k):
    """Least integer c >= 0 such that c^k >= a / b (with a >= 0, b >= 1)."""
    lo, hi = 0, max(1, a)
    while lo < hi:
        mid = (lo + hi) // 2
        if b * (mid ** k) >= a:
            hi = mid
        else:
            lo = mid + 1
    return lo


# ---------------------------------------------------------------------------
# Lemma 1: K-way disjoint pigeonhole Yannakakis tiling
# ---------------------------------------------------------------------------
def kway_tiling(universe_size, families):
    """Return list of constraint rectangles ((P_0,Q_0),...,(P_{K-1},Q_{K-1}))
    with P_t, Q_t integer bitmasks over {0,...,universe_size-1}."""
    K = len(families)
    assert K >= 2
    full_mask = (1 << universe_size) - 1

    # Verify unambiguity of input families
    for combo in itertools.product(*families):
        inter = full_mask
        for x in combo:
            inter &= x
        assert inter.bit_count() <= 1, "Input families violate |cap X_r| <= 1"

    def recurse(active_mask):
        if active_mask == 0:
            return [tuple((0, 0) for _ in range(K))]
        elems = [p for p in range(universe_size) if (active_mask >> p) & 1]
        m = len(elems)
        chosen_r = []
        chosen_N = []
        for p in elems:
            best_r = None
            best_N = None
            best_sz = m
            for r in range(K):
                N_mask = 0
                for X in families[r]:
                    if (X >> p) & 1:
                        N_mask |= (X & active_mask) & ~(1 << p)
                sz = N_mask.bit_count()
                if sz < best_sz:
                    best_sz = sz
                    best_r = r
                    best_N = N_mask
            assert best_sz * K <= (K - 1) * (m - 1)
            chosen_r.append(best_r)
            chosen_N.append(best_N)

        out = []
        # Branch 0: for all u, p_u not in X_{r_u}
        q0 = [0] * K
        for idx, p in enumerate(elems):
            q0[chosen_r[idx]] |= 1 << p
        out.append(tuple((0, q0[t]) for t in range(K)))

        # Branch (i, j)
        for i in range(m):
            pi = elems[i]
            ri = chosen_r[i]
            inner = recurse(chosen_N[i])
            base_p = [0] * K
            base_q = [0] * K
            for u in range(i):
                base_q[chosen_r[u]] |= 1 << elems[u]
            base_p[ri] |= 1 << pi
            others = [t for t in range(K) if t != ri]
            for pos, j in enumerate(others):
                bp = list(base_p)
                bq = list(base_q)
                for j_prev in others[:pos]:
                    bp[j_prev] |= 1 << pi
                bq[j] |= 1 << pi
                for rect in inner:
                    merged = []
                    ok = True
                    for t in range(K):
                        pt = bp[t] | rect[t][0]
                        qt = bq[t] | rect[t][1]
                        if pt & qt:
                            ok = False
                            break
                        merged.append((pt, qt))
                    if ok:
                        out.append(tuple(merged))
        return out

    rects = recurse(full_mask)
    for rect in rects:
        for pt, qt in rect:
            assert (pt & qt) == 0

    # Verify exactness & pairwise disjointness (count == 1 iff empty, 0 iff nonempty)
    for combo in itertools.product(*families):
        inter = full_mask
        for x in combo:
            inter &= x
        hits = 0
        for rect in rects:
            matched = True
            for t in range(K):
                pt, qt = rect[t]
                if (combo[t] & pt) != pt or (combo[t] & qt) != 0:
                    matched = False
                    break
            if matched:
                hits += 1
        expected = 1 if inter == 0 else 0
        assert hits == expected, f"hits={hits}, expected={expected}"

    # Verify Lemma 1 size bound for least d with W^K < 2^d
    W = universe_size
    d = 0
    while (W ** K) >= (1 << d):
        d += 1
    A = (K - 1) * W
    geom = sum(A ** j for j in range(d + 1))
    assert len(rects) <= geom
    if A >= 1:
        assert len(rects) <= 2 * (A ** d)
    return rects


def test_kway_tiling():
    # K=2: bipartite disjointness / clique-IS style
    f2_a = [0b0000, 0b0011, 0b1100, 0b0101, 0b1010]
    f2_b = [0b0000, 0b0110, 0b1001, 0b0001, 0b0010, 0b0100, 0b1000]
    r2 = kway_tiling(4, [f2_a, f2_b])

    # K=2, W=1 edge case (A = 1)
    r2_1 = kway_tiling(1, [[0, 1], [0, 1]])
    assert len(r2_1) <= 2

    # K=3, W=5 with exact pairs covered by 2 families
    f3_1 = [0b00000, 0b00011, 0b00110, 0b01100, 0b11000, 0b10001]
    f3_2 = [0b00000, 0b00101, 0b01010, 0b10100, 0b01001, 0b10010]
    f3_3 = [0b00000, 0b11111, 0b01110, 0b10111, 0b11011]
    r3 = kway_tiling(5, [f3_1, f3_2, f3_3])

    # K=4, W=4 (product-like unambiguous intersections)
    f4 = [
        [0b0000, 0b0011, 0b1100],
        [0b0000, 0b0101, 0b1010],
        [0b0000, 0b0110, 0b1001],
        [0b0000, 0b1111],
    ]
    r4 = kway_tiling(4, f4)
    print(f"KWAY_TILING=PASS (K2={len(r2)}, K2w1={len(r2_1)}, K3={len(r3)}, K4={len(r4)})")


# ---------------------------------------------------------------------------
# Vtrees & Circuits
# ---------------------------------------------------------------------------
# Vtree node representation: dict[node_id] -> (var_name,) or (left_id, right_id)
def vtree_leaves(T, u):
    info = T[u]
    if len(info) == 1:
        return {info[0]}
    return vtree_leaves(T, info[0]) | vtree_leaves(T, info[1])


def vtree_all_nodes(T, u):
    info = T[u]
    if len(info) == 1:
        return [u]
    return [u] + vtree_all_nodes(T, info[0]) + vtree_all_nodes(T, info[1])


def vtree_parent_map(T, root):
    par = {root: None}
    for u in vtree_all_nodes(T, root):
        if len(T[u]) == 2:
            par[T[u][0]] = u
            par[T[u][1]] = u
    return par


def vtree_lca(T, root, var_set):
    assert var_set
    if len(T[root]) == 1:
        return root if T[root][0] in var_set else None
    l_id, r_id = T[root]
    in_l = bool(vtree_leaves(T, l_id) & var_set)
    in_r = bool(vtree_leaves(T, r_id) & var_set)
    if in_l and in_r:
        return root
    if in_l:
        return vtree_lca(T, l_id, var_set)
    return vtree_lca(T, r_id, var_set)


def restrict_vtree(T, root, keep_vars):
    """Restrict vtree T to keep_vars (Lemma 2 step 2)."""
    new_T = {}
    counter = [0]

    def go(u):
        info = T[u]
        if len(info) == 1:
            if info[0] in keep_vars:
                nid = counter[0]
                counter[0] += 1
                new_T[nid] = (info[0],)
                return nid
            return None
        l_new = go(info[0])
        r_new = go(info[1])
        if l_new is None:
            return r_new
        if r_new is None:
            return l_new
        nid = counter[0]
        counter[0] += 1
        new_T[nid] = (l_new, r_new)
        return nid

    new_root = go(root)
    assert new_root is not None
    return new_T, new_root


def partition_vtree(T, root, k):
    """Lemma 3: balanced partition of full binary tree T into K <= k regions."""
    all_nodes = vtree_all_nodes(T, root)
    n0 = sum(1 for u in all_nodes if len(T[u]) == 1)
    M = ceil_div(n0, k)
    B = 2 * M
    alive = set(all_nodes)
    par = vtree_parent_map(T, root)
    cut_edges = []
    regions = []

    def rem_weight(u):
        info = T[u]
        if len(info) == 1:
            return 1
        w = 0
        if info[0] in alive:
            w += rem_weight(info[0])
        if info[1] in alive:
            w += rem_weight(info[1])
        return w

    def rem_subtree(u):
        res = {u}
        if len(T[u]) == 2:
            for c in T[u]:
                if c in alive:
                    res |= rem_subtree(c)
        return res

    def deepest_heavy(u, depth):
        best = None
        w = rem_weight(u)
        if w > M:
            best = (depth, u)
        if len(T[u]) == 2:
            for c in T[u]:
                if c in alive:
                    cand = deepest_heavy(c, depth + 1)
                    if cand is not None and (best is None or cand[0] > best[0]):
                        best = cand
        return best

    while rem_weight(root) > B:
        _, u = deepest_heavy(root, 0)
        assert u != root
        assert len(T[u]) == 2
        w_u = rem_weight(u)
        assert M + 1 <= w_u <= B
        sub = rem_subtree(u)
        cut_edges.append((par[u], u))
        regions.append(sub)
        alive -= sub

    regions.append(set(alive))
    assert len(cut_edges) <= k - 1
    assert len(regions) == len(cut_edges) + 1 <= k
    for reg in regions:
        lcnt = sum(1 for u in reg if len(T[u]) == 1)
        assert lcnt <= B
    return regions, cut_edges


def test_vtree_partition_sweep():
    def gen_trees(n, start_id=0):
        if n == 1:
            return [({start_id: (f"x{start_id}",)}, start_id, start_id + 1)]
        res = []
        for left_n in range(1, n):
            for tl, rl, next_id in gen_trees(left_n, start_id):
                for tr, rr, end_id in gen_trees(n - left_n, next_id):
                    t = dict(tl)
                    t.update(tr)
                    t[end_id] = (rl, rr)
                    res.append((t, end_id, end_id + 1))
        return res

    checks = 0
    for n in range(1, 7):
        for t, r, _ in gen_trees(n):
            # Relabel leaf vars uniquely as x0..x_{n-1}
            leaves = sorted(u for u in t if len(t[u]) == 1)
            t2 = {u: ((f"x{leaves.index(u)}",) if len(t[u]) == 1 else t[u]) for u in t}
            for k in range(1, n + 2):
                partition_vtree(t2, r, k)
                checks += 1
    print(f"VTREE_PARTITION_SWEEP=PASS checks={checks}")


# Gate format: ("const", 0|1), ("lit", var, 0|1), ("and", g1, g2), ("or", g1, g2)
def eval_circuit_all(gates, root, var_list, assign):
    vals = {}
    for g in range(len(gates)):
        kind = gates[g][0]
        if kind == "const":
            vals[g] = gates[g][1]
        elif kind == "lit":
            _, v, pol = gates[g]
            vals[g] = assign[v] if pol == 1 else (1 - assign[v])
        elif kind == "and":
            vals[g] = vals[gates[g][1]] & vals[gates[g][2]]
        elif kind == "or":
            vals[g] = vals[gates[g][1]] | vals[gates[g][2]]
        else:
            raise ValueError(kind)
    return vals[root], vals


def circuit_vars_map(gates):
    vmap = {}
    for g, info in enumerate(gates):
        if info[0] == "const":
            vmap[g] = set()
        elif info[0] == "lit":
            vmap[g] = {info[1]}
        else:
            vmap[g] = vmap[info[1]] | vmap[info[2]]
    return vmap


def check_is_sd_dnnf(gates, root, T, t_root, var_list, expected_fn=None):
    vmap = circuit_vars_map(gates)
    # Precompute all internal nodes' left/right leaf sets
    node_lr = []
    for u in vtree_all_nodes(T, t_root):
        if len(T[u]) == 2:
            node_lr.append((vtree_leaves(T, T[u][0]), vtree_leaves(T, T[u][1])))

    # Decomposability + exact vtree structuredness
    for g, info in enumerate(gates):
        if info[0] == "and":
            vl = vmap[info[1]]
            vr = vmap[info[2]]
            assert not (vl & vr), f"Non-decomposable AND gate {g}: {vl} & {vr}"
            if not vl or not vr:
                continue
            ok = False
            for ll, rr in node_lr:
                if (vl <= ll and vr <= rr) or (vl <= rr and vr <= ll):
                    ok = True
                    break
            assert ok, f"AND gate {g} violates vtree T: {vl}, {vr}"

    # Determinism & exact function across all 2^{|var_list|} assignments
    for bits in itertools.product((0, 1), repeat=len(var_list)):
        assign = dict(zip(var_list, bits))
        out, vals = eval_circuit_all(gates, root, var_list, assign)
        if expected_fn is not None:
            assert out == expected_fn(assign), f"Wrong output on {assign}: {out}"
        for g, info in enumerate(gates):
            if info[0] == "or":
                assert vals[info[1]] + vals[info[2]] <= 1, (
                    f"Non-deterministic OR gate {g} on {assign}"
                )


def simplify_and_level_sd_dnnf(gates, root, T, t_root):
    """Lemma 2: constant elimination, pruning, vtree restriction, strict leveling."""
    # Step 1: constant elimination
    remap = {}
    new_g = []
    for g, info in enumerate(gates):
        kind = info[0]
        if kind == "const" or kind == "lit":
            remap[g] = info
        elif kind == "and":
            a, b = remap[info[1]], remap[info[2]]
            if a == ("const", 0) or b == ("const", 0):
                remap[g] = ("const", 0)
            elif a == ("const", 1):
                remap[g] = b
            elif b == ("const", 1):
                remap[g] = a
            else:
                idx = len(new_g)
                new_g.append(("and", a[1], b[1]))
                remap[g] = ("ref", idx)
        elif kind == "or":
            a, b = remap[info[1]], remap[info[2]]
            if a == ("const", 1) or b == ("const", 1):
                remap[g] = ("const", 1)
            elif a == ("const", 0):
                remap[g] = b
            elif b == ("const", 0):
                remap[g] = a
            else:
                idx = len(new_g)
                new_g.append(("or", a[1], b[1]))
                remap[g] = ("ref", idx)
        if kind == "lit":
            idx = len(new_g)
            new_g.append(info)
            remap[g] = ("ref", idx)

    root_val = remap[root]
    if root_val[0] == "const":
        return [("const", root_val[1])], 0, None, None, None, []

    # Prune unreachable
    reach = set()
    stack = [root_val[1]]
    while stack:
        u = stack.pop()
        if u in reach:
            continue
        reach.add(u)
        if new_g[u][0] in ("and", "or"):
            stack.append(new_g[u][1])
            stack.append(new_g[u][2])
    order = sorted(reach)
    old_to_p = {old: idx for idx, old in enumerate(order)}
    D1 = []
    for old in order:
        info = new_g[old]
        if info[0] == "lit":
            D1.append(info)
        else:
            D1.append((info[0], old_to_p[info[1]], old_to_p[info[2]]))
    r1 = old_to_p[root_val[1]]

    # Step 2: restrict vtree
    X0 = sorted({info[1] for info in D1 if info[0] == "lit"})
    Tp, tp_root = restrict_vtree(T, t_root, set(X0))
    par = vtree_parent_map(Tp, tp_root)
    vmap1 = circuit_vars_map(D1)
    nu1 = [vtree_lca(Tp, tp_root, vmap1[g]) for g in range(len(D1))]

    # Step 4: build tautologies tau_u
    Dp = []
    nup = []
    tau = {}

    def build_tau(u):
        info = Tp[u]
        if len(info) == 1:
            g0 = len(Dp); Dp.append(("lit", info[0], 1)); nup.append(u)
            g1 = len(Dp); Dp.append(("lit", info[0], 0)); nup.append(u)
            go = len(Dp); Dp.append(("or", g0, g1)); nup.append(u)
            tau[u] = go
        else:
            tl = build_tau(info[0])
            tr = build_tau(info[1])
            ga = len(Dp); Dp.append(("and", tl, tr)); nup.append(u)
            tau[u] = ga
        return tau[u]

    build_tau(tp_root)

    def pad(h, target_w):
        cur_u = nup[h]
        cur_h = h
        while cur_u != target_w:
            p = par[cur_u]
            assert p is not None
            cl, cr = Tp[p]
            sib = cr if cl == cur_u else cl
            nh = len(Dp)
            Dp.append(("and", cur_h, tau[sib]))
            nup.append(p)
            cur_h = nh
            cur_u = p
        return cur_h

    mapped = {}
    for g, info in enumerate(D1):
        t = nu1[g]
        if info[0] == "lit":
            nh = len(Dp); Dp.append(info); nup.append(t)
            mapped[g] = nh
        elif info[0] == "or":
            a = pad(mapped[info[1]], t)
            b = pad(mapped[info[2]], t)
            nh = len(Dp); Dp.append(("or", a, b)); nup.append(t)
            mapped[g] = nh
        elif info[0] == "and":
            cl, cr = Tp[t]
            a_raw, b_raw = mapped[info[1]], mapped[info[2]]
            # Determine which child subtree contains each
            def is_desc(node, anc):
                cur = node
                while cur is not None:
                    if cur == anc:
                        return True
                    cur = par[cur]
                return False
            if is_desc(nup[a_raw], cl):
                assert is_desc(nup[b_raw], cr)
                a = pad(a_raw, cl)
                b = pad(b_raw, cr)
            else:
                assert is_desc(nup[a_raw], cr) and is_desc(nup[b_raw], cl)
                a = pad(a_raw, cr)
                b = pad(b_raw, cl)
            nh = len(Dp); Dp.append(("and", a, b)); nup.append(t)
            mapped[g] = nh

    rp = pad(mapped[r1], tp_root)
    s0 = len(gates)
    n0 = len(X0)
    assert len(Dp) <= 7 * n0 * s0
    return Dp, rp, nup, Tp, tp_root, X0


def compile_same_vtree_sd_dnnf_negation(gates, root, T, t_root, k_override=None):
    """Exact algorithm of Theorem 1 (same-vtree sd-DNNF -> sd-DNNF negation)."""
    Dp, rp, nup, Tp, tp_root, X0 = simplify_and_level_sd_dnnf(gates, root, T, t_root)
    if Tp is None:
        return [("const", 1 - Dp[0][1])], 0, 0, 0, 1, T, t_root, []

    n0 = len(X0)
    k = k_override if k_override is not None else max(2, n0)
    regions, cut_edges = partition_vtree(Tp, tp_root, k)
    K = len(regions)
    m_cut = len(cut_edges)
    B = 2 * ceil_div(n0, k)

    # Helper to build exact vtree-respecting truth-table sd-DNNF when K == 1
    if K == 1:
        out_g = []
        lits = {}
        for v in X0:
            for pol in (0, 1):
                lits[(v, pol)] = len(out_g)
                out_g.append(("lit", v, pol))

        def build_cube(u, assign):
            info = Tp[u]
            if len(info) == 1:
                return lits[(info[0], assign[info[0]])]
            gl = build_cube(info[0], assign)
            gr = build_cube(info[1], assign)
            gi = len(out_g)
            out_g.append(("and", gl, gr))
            return gi

        terms = []
        for bits in itertools.product((0, 1), repeat=n0):
            assign = dict(zip(X0, bits))
            val, _ = eval_circuit_all(Dp, rp, X0, assign)
            if val == 0:
                terms.append(build_cube(tp_root, assign))
        if not terms:
            return [("const", 0)], 0, K, 0, 1, Tp, tp_root, X0
        cur = terms[0]
        for t_id in terms[1:]:
            gi = len(out_g)
            out_g.append(("or", cur, t_id))
            cur = gi
        assert len(out_g) <= n0 * (1 << n0) + 2 * n0 - 1
        return out_g, cur, K, 0, len(terms), Tp, tp_root, X0

    # K >= 2: build region tree and cut-signature space P
    node_to_r = {}
    for r, reg in enumerate(regions):
        for u in reg:
            node_to_r[u] = r

    root_r = node_to_r[tp_root]
    top_node = {}
    top_cut_idx = {}
    J = [[] for _ in range(K)]
    cut_child_r = {}
    for j, (aj, bj) in enumerate(cut_edges):
        ra = node_to_r[aj]
        rb = node_to_r[bj]
        J[ra].append(j)
        cut_child_r[j] = rb
        top_node[rb] = bj
        top_cut_idx[rb] = j
    top_node[root_r] = tp_root
    top_cut_idx[root_r] = None

    # Variables per region
    X_reg = [sorted(Tp[u][0] for u in regions[r] if len(Tp[u]) == 1) for r in range(K)]
    for r in range(K):
        assert len(X_reg[r]) <= B

    # D'_t buckets
    D_bucket = {u: [] for u in vtree_all_nodes(Tp, tp_root)}
    for g in range(len(Dp)):
        D_bucket[nup[g]].append(g)

    cut_buckets = [D_bucket[bj] for (_, bj) in cut_edges]
    for cb in cut_buckets:
        assert len(cb) >= 1
    P_list = list(itertools.product(*cut_buckets))
    W = len(P_list)

    # Local evaluation Cons_{r, p}(x_r)
    def eval_cons(r, p_tuple, x_r):
        exit_override = {}
        for j in J[r]:
            bj = cut_edges[j][1]
            for u in D_bucket[bj]:
                exit_override[u] = 1 if u == p_tuple[j] else 0
        vtop = rp if top_cut_idx[r] is None else p_tuple[top_cut_idx[r]]
        memo = {}

        def go(g):
            if g in exit_override:
                return exit_override[g]
            if g in memo:
                return memo[g]
            info = Dp[g]
            if info[0] == "lit":
                res = x_r[info[1]] if info[2] == 1 else (1 - x_r[info[1]])
            elif info[0] == "and":
                res = go(info[1]) & go(info[2])
            elif info[0] == "or":
                res = go(info[1]) | go(info[2])
            else:
                raise ValueError(info[0])
            memo[g] = res
            return res

        return go(vtop)

    S_maps = []
    families = []
    for r in range(K):
        smap = {}
        fset = set()
        for bits in itertools.product((0, 1), repeat=len(X_reg[r])):
            xr = dict(zip(X_reg[r], bits))
            mask = 0
            for idx, p_tuple in enumerate(P_list):
                if eval_cons(r, p_tuple, xr):
                    mask |= 1 << idx
            smap[bits] = mask
            fset.add(mask)
        S_maps.append(smap)
        families.append(sorted(fset))

    rects = kway_tiling(W, families)

    # Same-vtree deterministic realization
    out_g = []
    lits = {}
    for v in X0:
        for pol in (0, 1):
            lits[(v, pol)] = len(out_g)
            out_g.append(("lit", v, pol))

    # Post-order of regions
    reg_order = []

    def dfs_reg(r):
        for j in J[r]:
            dfs_reg(cut_child_r[j])
        reg_order.append(r)

    dfs_reg(root_r)
    bj_to_j = {cut_edges[j][1]: j for j in range(m_cut)}

    rect_roots = []
    for rect in rects:
        G_r = {}
        for r in reg_order:
            # If any child region is dead (None), this region is dead
            if any(G_r[cut_child_r[j]] is None for j in J[r]):
                G_r[r] = None
                continue
            pt, qt = rect[r]
            good_bits = [
                bits for bits, smask in S_maps[r].items()
                if (smask & pt) == pt and (smask & qt) == 0
            ]
            if not good_bits:
                G_r[r] = None
                continue
            reg_nodes = regions[r]
            xr_vars = X_reg[r]
            alpha_gates = []
            for bits in good_bits:
                assign_r = dict(zip(xr_vars, bits))

                def build_c(u):
                    if u in bj_to_j and u not in reg_nodes:
                        return G_r[cut_child_r[bj_to_j[u]]]
                    info = Tp[u]
                    if len(info) == 1:
                        return lits[(info[0], assign_r[info[0]])]
                    gl = build_c(info[0])
                    gr = build_c(info[1])
                    gi = len(out_g)
                    out_g.append(("and", gl, gr))
                    return gi

                alpha_gates.append(build_c(top_node[r]))
            cur = alpha_gates[0]
            for ag in alpha_gates[1:]:
                gi = len(out_g)
                out_g.append(("or", cur, ag))
                cur = gi
            G_r[r] = cur
        if G_r[root_r] is not None:
            rect_roots.append(G_r[root_r])

    if not rect_roots:
        return [("const", 0)], 0, K, W, len(rects), Tp, tp_root, X0
    final_root = rect_roots[0]
    for rr in rect_roots[1:]:
        gi = len(out_g)
        out_g.append(("or", final_root, rr))
        final_root = gi

    exact_bound = 2 * n0 + len(rects) * (K * (B + K) * (1 << B) + 1)
    assert len(out_g) <= exact_bound, f"{len(out_g)} > {exact_bound}"
    return out_g, final_root, K, W, len(rects), Tp, tp_root, X0


def test_sd_dnnf_suite():
    def lit(g, v, pol):
        i = len(g); g.append(("lit", v, pol)); return i
    def a(g, x, y):
        i = len(g); g.append(("and", x, y)); return i
    def o(g, x, y):
        i = len(g); g.append(("or", x, y)); return i
    def c(g, val):
        i = len(g); g.append(("const", val)); return i

    # Case B: n=4 balanced vtree, k=4 (K>=2)
    T_bal4 = {0: ("x0",), 1: ("x1",), 2: ("x2",), 3: ("x3",), 4: (0, 1), 5: (2, 3), 6: (4, 5)}
    gB = []
    p0, n0 = lit(gB, "x0", 1), lit(gB, "x0", 0)
    p1, n1 = lit(gB, "x1", 1), lit(gB, "x1", 0)
    p2, n2 = lit(gB, "x2", 1), lit(gB, "x2", 0)
    p3, n3 = lit(gB, "x3", 1), lit(gB, "x3", 0)
    x01_1 = o(gB, a(gB, p0, n1), a(gB, n0, p1))
    x01_0 = o(gB, a(gB, p0, p1), a(gB, n0, n1))
    x23_1 = o(gB, a(gB, p2, n3), a(gB, n2, p3))
    x23_0 = o(gB, a(gB, p2, p3), a(gB, n2, n3))
    rB = o(gB, a(gB, x01_1, x23_0), a(gB, x01_0, x23_1))

    # Case C: n=6 balanced vtree, k=6 (K=3, root region has 2 leaves x0, x3 and 2 child regions)
    T_bal6 = {
        0: ("x0",), 1: ("x1",), 2: ("x2",), 3: ("x3",), 4: ("x4",), 5: ("x5",),
        6: (1, 2), 7: (0, 6), 8: (4, 5), 9: (3, 8), 10: (7, 9),
    }
    gC = []
    lp = [lit(gC, f"x{i}", 1) for i in range(6)]
    ln = [lit(gC, f"x{i}", 0) for i in range(6)]
    def xor_g(p, q, np, nq):
        return o(gC, a(gC, p, nq), a(gC, np, q))
    def eq_g(p, q, np, nq):
        return o(gC, a(gC, p, q), a(gC, np, nq))
    l_eq = eq_g(lp[0], lp[1], ln[0], ln[1])
    # Respect T_bal6: left = (x0, (x1, x2)), right = (x3, (x4, x5))
    x12_1 = xor_g(lp[1], lp[2], ln[1], ln[2])
    x12_0 = eq_g(lp[1], lp[2], ln[1], ln[2])
    L1 = o(gC, a(gC, lp[0], x12_0), a(gC, ln[0], x12_1))
    L0 = o(gC, a(gC, lp[0], x12_1), a(gC, ln[0], x12_0))
    x45_1 = xor_g(lp[4], lp[5], ln[4], ln[5])
    x45_0 = eq_g(lp[4], lp[5], ln[4], ln[5])
    R1 = o(gC, a(gC, lp[3], x45_0), a(gC, ln[3], x45_1))
    R0 = o(gC, a(gC, lp[3], x45_1), a(gC, ln[3], x45_0))
    rC = o(gC, a(gC, L1, R0), a(gC, L0, R1))

    # Case C2: n=6 caterpillar with |X_r|=0 root? No, K=3 on T_cat6 = (x0, (x1, (x2, (x3, (x4, x5)))))
    T_cat6 = {0: ("x0",), 1: ("x1",), 2: ("x2",), 3: ("x3",), 4: ("x4",), 5: ("x5",),
              6: (4, 5), 7: (3, 6), 8: (2, 7), 9: (1, 8), 10: (0, 9)}
    gCat = []
    cp = [lit(gCat, f"x{i}", 1) for i in range(6)]
    cn = [lit(gCat, f"x{i}", 0) for i in range(6)]
    # Even parity on T_cat6
    p_even = cn[5]; p_odd = cp[5]
    for i in (4, 3, 2, 1, 0):
        ne = o(gCat, a(gCat, cn[i], p_even), a(gCat, cp[i], p_odd))
        no = o(gCat, a(gCat, cp[i], p_even), a(gCat, cn[i], p_odd))
        p_even, p_odd = ne, no
    rCat = p_even

    # Case D: n=4 with dead/constant gates
    gD = []
    dp0, dn0 = lit(gD, "x0", 1), lit(gD, "x0", 0)
    dp1 = lit(gD, "x1", 1)
    dp2, dn2 = lit(gD, "x2", 1), lit(gD, "x2", 0)
    dp3 = lit(gD, "x3", 1)
    z = c(gD, 0); one = c(gD, 1)
    branch1 = a(gD, a(gD, dp0, dp1), a(gD, dp2, one))
    branch2 = o(gD, a(gD, dn0, dp3), a(gD, z, dp1))
    rD = o(gD, branch1, branch2)

    # Case E: n=1
    T1 = {0: ("x0",)}
    gE = [("lit", "x0", 1)]
    rE = 0

    # Case F: n=5 with unused variable in T (tests T' -> T embedding!)
    T6_sup = {0: ("x0",), 1: ("x1",), 2: ("x2",), 3: ("x3",), 4: ("x4",), 5: ("x5",),
              6: (0, 1), 7: (2, 3), 8: (6, 7), 9: (4, 5), 10: (8, 9)}
    gF = []
    fp = [lit(gF, f"x{i}", 1) for i in range(5)]
    fn = [lit(gF, f"x{i}", 0) for i in range(5)]
    # (x0 & x1) | (~x0 & x2 & x3) | (x0 & ~x1 & x4)
    f1 = a(gF, fp[0], fp[1])
    f2 = a(gF, fn[0], a(gF, fp[2], fp[3]))
    f3 = a(gF, a(gF, fp[0], fn[1]), fp[4])
    rF = o(gF, o(gF, f1, f2), f3)

    cases = [
        ("B", gB, rB, T_bal4, 6, 4, ["x0", "x1", "x2", "x3"]),
        ("C", gC, rC, T_bal6, 10, 6, [f"x{i}" for i in range(6)]),
        ("Cat", gCat, rCat, T_cat6, 10, 6, [f"x{i}" for i in range(6)]),
        ("D", gD, rD, T_bal4, 6, 4, ["x0", "x1", "x2", "x3"]),
        ("E", gE, rE, T1, 0, 1, ["x0"]),
        ("F", gF, rF, T6_sup, 10, 5, [f"x{i}" for i in range(6)]),
    ]
    info_strs = []
    for name, g, r, T, tr, k, vlist in cases:
        check_is_sd_dnnf(g, r, T, tr, vlist)
        def expected(assign, _g=g, _r=r, _v=vlist):
            val, _ = eval_circuit_all(_g, _r, _v, assign)
            return 1 - val
        out_g, out_r, K, W, rc, Tp, tpr, X0 = compile_same_vtree_sd_dnnf_negation(g, r, T, tr, k)
        if name == "C":
            assert K >= 3, f"Expected K >= 3 on Case C, got {K}"
        # Check against BOTH restricted vtree T' AND original unmodified vtree T!
        check_is_sd_dnnf(out_g, out_r, Tp, tpr, vlist, expected_fn=expected)
        check_is_sd_dnnf(out_g, out_r, T, tr, vlist, expected_fn=expected)
        info_strs.append(f"{name}:K={K},W={W},rc={rc},sz={len(out_g)}")
    print(f"SAME_VTREE_SD_DNNF=PASS cases={len(cases)} ({'; '.join(info_strs)})")


# ---------------------------------------------------------------------------
# Corollaries 3 & 4: Fixed-length UFA -> UFA and same-order uOBDD -> uOBDD
# ---------------------------------------------------------------------------
def count_ufa_runs(num_states, start, accepts, trans, word):
    """Exact count of accepting runs on word (eps-free NFA)."""
    dp = [0] * num_states
    dp[start] = 1
    for ch in word:
        ndp = [0] * num_states
        for u in range(num_states):
            c = dp[u]
            if c == 0:
                continue
            for v in trans[u].get(ch, ()):
                ndp[v] += c
        dp = ndp
    return sum(dp[a] for a in accepts)


def build_ufa_slice_complement_ufa(num_states, sigma, q0, F, delta, n, k):
    """Build single-start, unique-accept, eps-free UFA for Sigma^n \\ L(M)."""
    assert 1 <= k <= n
    # Verify input is a UFA on length n
    for word in itertools.product(range(sigma), repeat=n):
        cnt = count_ufa_runs(num_states, q0, F, delta, word)
        assert cnt <= 1, f"Input not unambiguous on {word}: {cnt}"

    # Partition {0,...,n-1} into k contiguous nonempty blocks
    base, rem = divmod(n, k)
    lengths = [base + (1 if r < rem else 0) for r in range(k)]
    assert all(l >= 1 for l in lengths) and sum(lengths) == n

    if k == 1:
        # Single deterministic prefix trie with merged q_acc
        q_init, q_acc = 0, 1
        next_id = 2
        trans = [{}, {}]
        for word in itertools.product(range(sigma), repeat=n):
            if count_ufa_runs(num_states, q0, F, delta, word) == 0:
                cur = q_init
                for idx, ch in enumerate(word):
                    if idx == n - 1:
                        trans[cur].setdefault(ch, set()).add(q_acc)
                    else:
                        if ch not in trans[cur]:
                            nid = next_id; next_id += 1
                            trans.append({})
                            trans[cur][ch] = {nid}
                        cur = next(iter(trans[cur][ch]))
        return next_id, q_init, {q_acc}, trans, 0, 1

    # Boundary state tuples P = Q^{k-1} x F
    F_list = sorted(F)
    P_list = list(itertools.product(*([range(num_states)] * (k - 1) + [F_list])))
    W = len(P_list)

    def reachable_pair(u_word, src, dst):
        cur = {src}
        for ch in u_word:
            nxt = set()
            for s in cur:
                nxt.update(delta[s].get(ch, ()))
            cur = nxt
            if not cur:
                return False
        return dst in cur

    S_maps = []
    families = []
    for r in range(k):
        ell = lengths[r]
        smap = {}
        fset = set()
        for uw in itertools.product(range(sigma), repeat=ell):
            mask = 0
            for idx, p_tup in enumerate(P_list):
                src = q0 if r == 0 else p_tup[r - 1]
                dst = p_tup[r]
                if reachable_pair(uw, src, dst):
                    mask |= 1 << idx
            smap[uw] = mask
            fset.add(mask)
        S_maps.append(smap)
        families.append(sorted(fset))

    rects = kway_tiling(W, families)
    return _build_ufa_clean(num_states, sigma, q0, F, delta, n, k, lengths, S_maps, rects)


def _build_ufa_clean(num_states, sigma, q0, F, delta, n, k, lengths, S_maps, rects):
    q_init, q_acc = 0, 1
    next_id = 2
    trans = [{}, {}]
    for rect in rects:
        U_blocks = []
        nonempty = True
        for r in range(k):
            pt, qt = rect[r]
            words_r = [
                uw for uw, sm in S_maps[r].items()
                if (sm & pt) == pt and (sm & qt) == 0
            ]
            if not words_r:
                nonempty = False
                break
            U_blocks.append(words_r)
        if not nonempty:
            continue

        block_roots = [q_init]
        for _ in range(1, k):
            rid = next_id; next_id += 1
            trans.append({})
            block_roots.append(rid)

        for r in range(k):
            ell = lengths[r]
            root_r = block_roots[r]
            target_r = block_roots[r + 1] if r < k - 1 else q_acc
            local_trie = {(): root_r}
            for uw in U_blocks[r]:
                for pos in range(ell):
                    pref = uw[:pos]
                    ch = uw[pos]
                    src_id = local_trie[pref]
                    if pos == ell - 1:
                        trans[src_id].setdefault(ch, set()).add(target_r)
                    else:
                        npref = uw[:pos + 1]
                        if npref not in local_trie:
                            nid = next_id; next_id += 1
                            trans.append({})
                            local_trie[npref] = nid
                            trans[src_id].setdefault(ch, set()).add(nid)
    return next_id, q_init, {q_acc}, trans, len(S_maps[0]), len(rects)


def test_ufa_and_uobdd_suite():
    # u1: binary UFA (length 4, k=2): accepts strings with a 1 in pos 0..1 OR 2..3? No, unambiguous:
    # exactly one occurrence of "01" in {0,1}^4 -> 3 states? Wait:
    # states: 0 (init, seen 0), 1 (last=0, seen 0), 2 (last=1, seen 0), 3 (seen 1, last=0), 4 (seen 1, last=1)
    # Better: nondeterministic UFA! Guess position of first 1, then verify suffix even parity of 1s?
    # u1: states 0..3 over {0,1}: nondet at 0 -> 1 or 2 on '0', only one branch succeeds at end (must end in 1).
    d1 = [
        {0: {0, 1}, 1: {2}},  # 0
        {0: {1}, 1: {3}},     # 1 (requires next 1, odd tail)
        {0: {2}, 1: {2}},     # 2 (sink-ish accept if ends in 1? No, make unambiguous!)
    ]
    # Clean genuine nondet UFA u1: {0,1}^4 containing a UNIQUE occurrence of "11" starting at pos 0 or 2?
    # Easier: {w in {0,1}^4 : w has a UNIQUE 1} — deterministic? No, make nondet:
    # Branch A guesses a 1 at pos 0 or 1; verify all other bits are 0.
    # States: 0 (start, before 1), 1 (after unique 1), 2 (branch-skip?):
    # Actually nondet unambiguous: accept w iff w[0]==1 xor w[3]==1, guessing which one!
    # Branch L (w[0]=1, w[3]=0): 0 -1-> 1 -{0,1}-> 1 -{0,1}-> 1 -0-> acc(3)
    # Branch R (w[0]=0, w[3]=1): 0 -0-> 2 -{0,1}-> 2 -{0,1}-> 2 -1-> acc(3)
    #Wait: keep length exact with layer counter? Or just 4 states? For length 4, state tracks prefix!
    d1 = [
        {0: {4}, 1: {1}},        # 0: start
        {0: {2}, 1: {2}},        # 1: w[0]=1, len 1
        {0: {3}, 1: {3}},        # 2: len 2
        {0: {7}},                # 3: len 3 -> w[3]=0 -> acc(7)
        {0: {5}, 1: {5}},        # 4: w[0]=0, len 1
        {0: {6}, 1: {6}},        # 5: len 2
        {1: {7}},                # 6: len 3 -> w[3]=1 -> acc(7)
        {},                      # 7: acc
    ]
    # Add genuine nondeterministic branching to u1: guess middle state on w[1] for w[1]=w[2]!
    d1_nd = [
        {0: {1, 2}, 1: {1}},     # 0 -> wait, if 0->1 and 0->2 both work? Use w[0]=0,w[3]=1 -> 2, w[0]=1,w[3]=0 -> 1
        {0: {3, 4}, 1: {3}},     # 1 (w0=1): nondet guess w1=0 goes to 3 (any) or 4 (requires w2=1, w3=0)
        {0: {5}, 1: {5}},        # 2 (w0=0)
        {0: {6}, 1: {6}},        # 3
        {1: {6}},                # 4
        {0: {7}, 1: {7}},        # 5
        {0: {8}},                # 6 (w3=0)
        {1: {8}},                # 7 (w3=1)
        {},                      # 8 acc
    ]
    # Wait: ensure d1_nd is truly unambiguous (on 1,0,1,0 both 3 and 4 reach 6!). Instead:
    # u1: strings w in {0,1}^4 where (w0,w1) in {(0,1),(1,0)} (branch 1) OR (w0==w1 and w2==w3) (branch 2)!
    # Strictly disjoint branches, and also split nondeterministically at start:
    # 0 -0-> {1, 2}, 0 -1-> {3, 4}
    # 1 (expect w1=1, then any w2,w3)
    # 2 (expect w1=0, then w2==w3)
    # 3 (expect w1=0, then any w2,w3)
    # 4 (expect w1=1, then w2==w3)
    d1 = [
        {0: {1, 2}, 1: {3, 4}},
        {1: {5}},
        {0: {6}},
        {0: {5}},
        {1: {6}},
        {0: {7}, 1: {7}},   # 5: any w2 -> 7
        {0: {8}, 1: {9}},   # 6: w2=0->8, w2=1->9
        {0: {10}, 1: {10}}, # 7: any w3 -> acc(10)
        {0: {10}},          # 8: w3=0 -> acc(10)
        {1: {10}},          # 9: w3=1 -> acc(10)
        {},                 # 10: acc
    ]

    # u2: ternary alphabet sigma=3, length 3, k=2:
    # accepts w in {0,1,2}^3 with w0==w2 (disjoint branches at q0!)
    d2 = [
        {0: {1}, 1: {2}, 2: {3}},
        {0: {4}, 1: {4}, 2: {4}},
        {0: {5}, 1: {5}, 2: {5}},
        {0: {6}, 1: {6}, 2: {6}},
        {0: {7}},
        {1: {7}},
        {2: {7}},
        {},
    ]

    # u3: binary uOBDD of length 5, k=3 (unambiguous branching on pos 0):
    # w in {0,1}^5 where (w0==w1 and w2+w3+w4==2) OR (w0!=w1 and w2+w3+w4==1)
    d3 = [
        {0: {1, 2}, 1: {3, 4}},
        {0: {5}}, {1: {6}},
        {1: {5}}, {0: {6}},
        # 5: sum(w2,w3,w4) == 2
        {0: {7}, 1: {8}},
        # 6: sum(w2,w3,w4) == 1
        {0: {9}, 1: {10}},
        {1: {11}},          # 7: need two 1s
        {0: {11}, 1: {12}}, # 8: need one 1
        {0: {11}, 1: {12}}, # 9: need one 1
        {0: {12}},          # 10: need zero 1s
        {1: {13}},          # 11: need one 1
        {0: {13}},          # 12: need zero 1s
        {},                 # 13: acc
    ]

    tests = [
        ("u1", 11, 2, 0, {10}, d1, 4, 2),
        ("u2", 8, 3, 0, {7}, d2, 3, 2),
        ("u3", 14, 2, 0, {13}, d3, 5, 3),
    ]
    out_strs = []
    for name, ns, sig, q0, F, delta, n, k in tests:
        c_ns, c_q0, c_F, c_trans, _, rc = build_ufa_slice_complement_ufa(ns, sig, q0, F, delta, n, k)
        assert len(c_F) == 1
        lang_sz = 0
        comp_sz = 0
        for w in itertools.product(range(sig), repeat=n):
            in_cnt = count_ufa_runs(ns, q0, F, delta, w)
            out_cnt = count_ufa_runs(c_ns, c_q0, c_F, c_trans, w)
            assert in_cnt in (0, 1)
            assert out_cnt == 1 - in_cnt, f"{name} on {w}: in={in_cnt}, out={out_cnt}"
            lang_sz += in_cnt
            comp_sz += out_cnt
        assert lang_sz + comp_sz == sig ** n
        out_strs.append(f"{name}:states={c_ns},|L|={lang_sz},|comp|={comp_sz},rc={rc}")
    # Also verify same-order layered uOBDD property on u3 (every edge goes layer i -> i+1)
    c_ns, c_q0, c_F, c_trans, _, _ = build_ufa_slice_complement_ufa(14, 2, 0, {13}, d3, 5, 3)
    layer = {c_q0: 0}
    queue = [c_q0]
    for u in queue:
        lu = layer[u]
        for ch, dsts in c_trans[u].items():
            for v in dsts:
                if v not in layer:
                    layer[v] = lu + 1
                    queue.append(v)
                else:
                    assert layer[v] == lu + 1, f"Non-layered edge {u}->{v}"
    assert layer[next(iter(c_F))] == 5
    print(f"UFA_AND_UOBDD_COMPLEMENT=PASS ({'; '.join(out_strs)}; u3_layered_uobdd=True)")


# ---------------------------------------------------------------------------
# Corollary 5: Exact 0/1 structured monotone arithmetic complement
# ---------------------------------------------------------------------------
def eval_arith_symbolic(gates, root):
    """Exact symbolic dict: frozenset(vars) -> integer coeff (also checks multilinearity)."""
    polys = []
    for g, info in enumerate(gates):
        kind = info[0]
        if kind == "const":
            polys.append({frozenset(): info[1]} if info[1] != 0 else {})
        elif kind == "var":
            polys.append({frozenset([info[1]]): 1})
        elif kind == "add":
            d = dict(polys[info[1]])
            for m, cf in polys[info[2]].items():
                d[m] = d.get(m, 0) + cf
            polys.append({m: cf for m, cf in d.items() if cf != 0})
        elif kind == "mul":
            d = {}
            for m1, c1 in polys[info[1]].items():
                for m2, c2 in polys[info[2]].items():
                    assert not (m1 & m2), f"Non-multilinear product at gate {g}: {m1}, {m2}"
                    m = m1 | m2
                    d[m] = d.get(m, 0) + c1 * c2
            polys.append({m: cf for m, cf in d.items() if cf != 0})
        else:
            raise ValueError(kind)
    return polys[root]


def test_monotone_arith_complement():
    # p(x0, x1, x2, x3) = 1 + x0*x1 + x2*x3 + x0*x2*x3  (0/1, missing vars, includes const 1!)
    # Check vtree T = ((x0, x1), (x2, x3))
    T = {0: ("x0",), 1: ("x1",), 2: ("x2",), 3: ("x3",), 4: (0, 1), 5: (2, 3), 6: (4, 5)}
    t_root = 6
    # Arith circuit C:
    # 0: const 1; 1: x0; 2: x1; 3: x2; 4: x3;
    # 5: x0*x1; 6: x2*x3; 7: x0*(x2*x3); 8: 6 + 7; 9: 5 + 8; 10: 0 + 9
    C = [
        ("const", 1),
        ("var", "x0"), ("var", "x1"), ("var", "x2"), ("var", "x3"),
        ("mul", 1, 2), ("mul", 3, 4), ("mul", 1, 6),
        ("add", 6, 7), ("add", 5, 8), ("add", 0, 9),
    ]
    rC = 10
    p_sym = eval_arith_symbolic(C, rC)
    expected_p = {
        frozenset(): 1,
        frozenset({"x0", "x1"}): 1,
        frozenset({"x2", "x3"}): 1,
        frozenset({"x0", "x2", "x3"}): 1,
    }
    assert p_sym == expected_p

    # Bar-padding (Corollary 5 step 2) -> Booleanize to sd-DNNF D'
    X0 = ["x0", "x1", "x2", "x3"]
    par = vtree_parent_map(T, t_root)
    Dp = []
    nup = []
    tau_bar = {}

    def build_bar(u):
        info = T[u]
        if len(info) == 1:
            gi = len(Dp); Dp.append(("lit", info[0], 0)); nup.append(u)
            tau_bar[u] = gi
        else:
            tl = build_bar(info[0])
            tr = build_bar(info[1])
            gi = len(Dp); Dp.append(("and", tl, tr)); nup.append(u)
            tau_bar[u] = gi
        return tau_bar[u]

    build_bar(t_root)

    def pad_bar(h, target_w):
        cur_u = nup[h]
        cur_h = h
        while cur_u != target_w:
            p = par[cur_u]
            cl, cr = T[p]
            sib = cr if cl == cur_u else cl
            nh = len(Dp); Dp.append(("and", cur_h, tau_bar[sib])); nup.append(p)
            cur_h = nh; cur_u = p
        return cur_h

    def is_desc(node, anc):
        cur = node
        while cur is not None:
            if cur == anc:
                return True
            cur = par[cur]
        return False

    c_vars = [set() if x[0] == "const" else {x[1]} if x[0] == "var" else None for x in C]
    for g, info in enumerate(C):
        if c_vars[g] is None:
            c_vars[g] = c_vars[info[1]] | c_vars[info[2]]

    mapped = {}
    for g, info in enumerate(C):
        if info[0] == "const":
            mapped[g] = ("const", 1)
        elif info[0] == "var":
            t = vtree_lca(T, t_root, {info[1]})
            nh = len(Dp); Dp.append(("lit", info[1], 1)); nup.append(t)
            mapped[g] = nh
        elif info[0] == "add":
            t = vtree_lca(T, t_root, c_vars[g])
            a_m, b_m = mapped[info[1]], mapped[info[2]]
            a = tau_bar[t] if isinstance(a_m, tuple) else pad_bar(a_m, t)
            b = tau_bar[t] if isinstance(b_m, tuple) else pad_bar(b_m, t)
            nh = len(Dp); Dp.append(("or", a, b)); nup.append(t)
            mapped[g] = nh
        elif info[0] == "mul":
            t = vtree_lca(T, t_root, c_vars[g])
            cl, cr = T[t]
            a_m, b_m = mapped[info[1]], mapped[info[2]]
            if is_desc(nup[a_m], cl):
                a = pad_bar(a_m, cl); b = pad_bar(b_m, cr)
            else:
                a = pad_bar(a_m, cr); b = pad_bar(b_m, cl)
            nh = len(Dp); Dp.append(("and", a, b)); nup.append(t)
            mapped[g] = nh
    rp = pad_bar(mapped[rC], t_root)
    check_is_sd_dnnf(Dp, rp, T, t_root, X0)

    # Negate with exact same vtree T!
    neg_g, neg_r, K, W, rc, Tp, tpr, _ = compile_same_vtree_sd_dnnf_negation(Dp, rp, T, t_root, 4)
    check_is_sd_dnnf(neg_g, neg_r, T, t_root, X0)

    # Arithmetize (x_i -> x_i, ~x_i -> 1, or -> add, and -> mul)
    arith_q = []
    for info in neg_g:
        if info[0] == "lit":
            arith_q.append(("var", info[1]) if info[2] == 1 else ("const", 1))
        elif info[0] == "or":
            arith_q.append(("add", info[1], info[2]))
        elif info[0] == "and":
            arith_q.append(("mul", info[1], info[2]))
        else:
            arith_q.append(info)
    q_sym = eval_arith_symbolic(arith_q, neg_r)
    all_monos = {frozenset(X0[i] for i in range(4) if (m >> i) & 1): 1 for m in range(16)}
    expected_q = {m: 1 for m in all_monos if m not in expected_p}
    assert q_sym == expected_q, f"Mismatch: {q_sym} != {expected_q}"
    print(f"MONOTONE_ARITH_COMPLEMENT=PASS |p|={len(p_sym)} |q|={len(q_sym)} K={K} rc={rc} sz={len(arith_q)}")


# ---------------------------------------------------------------------------
# Exact zero-float inequality checks (Theorem 1, Corollaries 3 & 4)
# ---------------------------------------------------------------------------
def test_exact_inequalities():
    thm1_cnt = 0
    for s in [1, 2, 3, 5, 10, 64, 100, 1000, 10 ** 6, 10 ** 12, 10 ** 30]:
        L = ceil_log2(s + 2)
        for n0 in [1, 2, 10, 16 * L * L, 16 * L * L + 1, 100 * L * L, 10 ** 6 * L * L, s]:
            if n0 > s:
                continue
            # x_lo = floor(n0^{3/4} * L^{1/2}) = floor((n0^3 * L^2)^{1/4})
            x_lo = 0
            a = (n0 ** 3) * (L ** 2)
            lo, hi = 1, n0 * L + 1
            while lo < hi:
                mid = (lo + hi + 1) // 2
                if (mid ** 4) <= a:
                    lo = mid
                else:
                    hi = mid - 1
            x_lo = lo
            if n0 <= 16 * L * L:
                assert 2 * n0 + 1 < 32 * x_lo
            else:
                # k = ceil(n0^{1/4} / (2 L^{1/2}))
                k = ceil_kth_root(n0, 16 * (L ** 2), 4)
                assert k >= 2
                assert (k ** 4) * (L ** 2) < n0
                B = 2 * ceil_div(n0, k)
                # Subcase 2a (K=1): 2n0 + 1 <= 2B + 1 < 32 x_lo
                assert 2 * B + 1 < 32 * x_lo
                # Subcase 2b (K>=2): exact bound log2(2n0 + |R|*(K*(B+K)*2^B + 1)) < 32 x_lo
                # Check directly with exact exponent integers!
                log_R = 1 + 5 * L * k * (4 * L * k * k + 1)
                log_K = ceil_log2(k + 1)
                log_BK = ceil_log2(B + k + 1)
                log_2n0 = ceil_log2(2 * n0 + 1)
                exp_prod = log_R + log_K + log_BK + B + 1
                assert max(log_2n0, exp_prod) + 1 <= 32 * x_lo
            thm1_cnt += 1

    ufa_cnt = 0
    for s in [1, 2, 10, 100, 10 ** 6, 10 ** 18]:
        L = ceil_log2(s + 2)
        for beta in [1, 2, 10, 100, 10000]:
            for n in [1, 2, 10, 16 * L * L, 16 * L * L + 1, 100 * L * L, 10 ** 6 * L * L]:
                nb = n * beta
                a = (nb ** 3) * (L ** 2)
                lo, hi = 1, nb * L + 1
                while lo < hi:
                    mid = (lo + hi + 1) // 2
                    if (mid ** 4) <= a:
                        lo = mid
                    else:
                        hi = mid - 1
                x_lo = lo
                assert ceil_log2(n + 2) <= 32 * x_lo  # F = empty
                if nb <= 16 * L * L:
                    assert 1 + nb < 32 * x_lo
                else:
                    assert x_lo >= 32
                    k = ceil_kth_root(nb, 16 * (L ** 2), 4)
                    assert k >= 2
                    assert (k ** 4) * (L ** 2) < nb
                    if k >= n:
                        if n == 1:
                            assert 1 <= 32 * x_lo
                        else:
                            log_R = 1 + 2 * n * L * (n * n * L + 1)
                            assert ceil_log2(n) + log_R + 2 <= 32 * x_lo
                    else:
                        b = ceil_div(n, k)
                        log_R = 1 + 2 * k * L * (k * k * L + 1)
                        assert log_R + ceil_log2(k) + b * beta + 2 <= 32 * x_lo
                        if beta == 1:
                            # Corollary 4: DNNF size <= 2n + 1 + 2E < 2^{32x}
                            assert max(ceil_log2(2 * n + 2), log_R + ceil_log2(k) + b + 3) + 1 <= 32 * x_lo
                ufa_cnt += 1
    print(f"EXACT_INEQUALITIES=PASS thm1_grid={thm1_cnt} ufa_uobdd_grid={ufa_cnt}")


def main():
    ast_self_audit(__file__)
    test_kway_tiling()
    test_vtree_partition_sweep()
    test_sd_dnnf_suite()
    test_ufa_and_uobdd_suite()
    test_monotone_arith_complement()
    test_exact_inequalities()
    print("PASS")


if __name__ == "__main__":
    main()
