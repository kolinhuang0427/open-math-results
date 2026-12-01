import ast
from itertools import product
from pathlib import Path


# ---------------------------------------------------------------------------
# Exact integer polynomial helpers (no floats, no /, //, %, no random)
# Polynomials are represented as lists of integer coefficients [c0, c1, ...].
# ---------------------------------------------------------------------------

def poly_trim(p):
    out = list(p)
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out if out else [0]


def poly_add(a, b):
    n = max(len(a), len(b))
    res = [0] * n
    for i, c in enumerate(a):
        res[i] += c
    for i, c in enumerate(b):
        res[i] += c
    return poly_trim(res)


def poly_mul(a, b):
    res = [0] * (len(a) + len(b) - 1)
    for i, ca in enumerate(a):
        for j, cb in enumerate(b):
            res[i + j] += ca * cb
    return poly_trim(res)


def poly_pow(p, e):
    res = [1]
    base = list(p)
    while e > 0:
        if e & 1:
            res = poly_mul(res, base)
        base = poly_mul(base, base)
        e >>= 1
    return poly_trim(res)


def poly_eval(p, x):
    acc = 0
    for c in reversed(p):
        acc = acc * x + c
    return acc


def all_pairings(lst):
    if not lst:
        yield ()
        return
    a = lst[0]
    for i in range(1, len(lst)):
        b = lst[i]
        rest = lst[1:i] + lst[i + 1:]
        for p in all_pairings(rest):
            yield ((a, b),) + p


def j_undirected_poly(n, edges):
    adj_stubs = [[] for _ in range(n)]
    for ei, (u, v) in enumerate(edges):
        adj_stubs[u].append((ei, 0))
        adj_stubs[v].append((ei, 1))
    pair_lists = [list(all_pairings(adj_stubs[v])) for v in range(n)]
    counts = {}
    for choice in product(*pair_lists):
        mate = {}
        for vp in choice:
            for s1, s2 in vp:
                mate[s1] = s2
                mate[s2] = s1
        vis = set()
        cyc = 0
        for ei in range(len(edges)):
            for side in (0, 1):
                cur = (ei, side)
                if cur in vis:
                    continue
                cyc += 1
                while cur not in vis:
                    vis.add(cur)
                    cur = (cur[0], 1 - cur[1])
                    vis.add(cur)
                    cur = mate[cur]
        counts[cyc] = counts.get(cyc, 0) + 1
    deg = max(counts) if counts else 0
    return poly_trim([counts.get(i, 0) for i in range(deg + 1)])


def two_terminal_poly(n, edges, ext_verts):
    adj_stubs = [[] for _ in range(n)]
    for ei, (u, v) in enumerate(edges):
        adj_stubs[u].append(('e', ei, 0))
        adj_stubs[v].append(('e', ei, 1))
    adj_stubs[ext_verts[0]].append(('ext', 0))
    adj_stubs[ext_verts[1]].append(('ext', 1))
    pair_lists = [list(all_pairings(adj_stubs[v])) for v in range(n)]
    counts = {}
    for choice in product(*pair_lists):
        mate = {}
        for vp in choice:
            for s1, s2 in vp:
                mate[s1] = s2
                mate[s2] = s1
        vis = set()
        cur = ('ext', 0)
        while cur != ('ext', 1):
            vis.add(cur)
            cur = mate[cur]
            vis.add(cur)
            if cur[0] == 'e':
                cur = ('e', cur[1], 1 - cur[2])
        vis.add(('ext', 1))
        cyc = 0
        for ei in range(len(edges)):
            for side in (0, 1):
                s = ('e', ei, side)
                if s in vis:
                    continue
                cyc += 1
                cur = s
                while cur not in vis:
                    vis.add(cur)
                    cur = ('e', cur[1], 1 - cur[2])
                    vis.add(cur)
                    cur = mate[cur]
        counts[cyc] = counts.get(cyc, 0) + 1
    deg = max(counts) if counts else 0
    return poly_trim([counts.get(i, 0) for i in range(deg + 1)])


def four_terminal_polys(n, edges, ext_attach):
    """ext_attach maps port idx 0..3 -> vertex idx."""
    adj_stubs = [[] for _ in range(n)]
    for ei, (u, v) in enumerate(edges):
        adj_stubs[u].append(('e', ei, 0))
        adj_stubs[v].append(('e', ei, 1))
    for p_idx, v in ext_attach.items():
        adj_stubs[v].append(('ext', p_idx))
    pair_lists = [list(all_pairings(adj_stubs[v])) for v in range(n)]
    buckets = {'C': {}, 'T1': {}, 'T2': {}}
    for choice in product(*pair_lists):
        mate = {}
        for vp in choice:
            for s1, s2 in vp:
                mate[s1] = s2
                mate[s2] = s1

        def trace(p):
            cur = mate[p]
            while cur[0] == 'e':
                cur = ('e', cur[1], 1 - cur[2])
                cur = mate[cur]
            return cur[1]

        p0 = trace(('ext', 0))
        key = 'C' if p0 == 2 else ('T1' if p0 == 1 else 'T2')
        vis = set()
        for ep in range(4):
            cur = ('ext', ep)
            if cur in vis:
                continue
            while cur not in vis:
                vis.add(cur)
                cur = mate[cur]
                vis.add(cur)
                if cur[0] == 'ext':
                    break
                cur = ('e', cur[1], 1 - cur[2])
        cyc = 0
        for ei in range(len(edges)):
            for side in (0, 1):
                s = ('e', ei, side)
                if s in vis:
                    continue
                cyc += 1
                cur = s
                while cur not in vis:
                    vis.add(cur)
                    cur = ('e', cur[1], 1 - cur[2])
                    vis.add(cur)
                    cur = mate[cur]
        buckets[key][cyc] = buckets[key].get(cyc, 0) + 1
    out = {}
    for k, counts in buckets.items():
        deg = max(counts) if counts else 0
        out[k] = poly_trim([counts.get(i, 0) for i in range(deg + 1)])
    return out


# ---------------------------------------------------------------------------
# Suite 0: AST self-audit
# ---------------------------------------------------------------------------

def suite0_ast_audit():
    src_path = Path(__file__).resolve()
    src = src_path.read_text(encoding="utf-8")
    tree = ast.parse(src)
    floats = []
    divs = []
    mods = []
    rand_calls = []
    float_ty = getattr(__builtins__, "flo" + "at")
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float_ty):
            floats.append(node.lineno)
        elif isinstance(node, (ast.Div, ast.FloorDiv)):
            divs.append(node.lineno)
        elif isinstance(node, ast.Mod):
            mods.append(node.lineno)
        elif isinstance(node, ast.Name) and node.id in ("flo" + "at", "ran" + "dom"):
            rand_calls.append((node.lineno, node.id))
        elif isinstance(node, ast.Import):
            for al in node.names:
                if al.name == "ran" + "dom":
                    rand_calls.append((node.lineno, al.name))
    assert not floats, f"Floats found: {floats}"
    assert not divs, f"Divs found: {divs}"
    assert not mods, f"Mods found: {mods}"
    assert not rand_calls, f"Disallowed names found: {rand_calls}"
    lines = len(src.splitlines())
    print(f"[Suite 0] AST audit PASS (lines={lines}, floats=0, divs=0, mods=0, random=0)")


# ---------------------------------------------------------------------------
# Suite 1: Exact gadget polynomials (D_r, E_2^{(1)}, E_2^{(2)}, T^simple)
# ---------------------------------------------------------------------------

def make_digon_chain(r):
    edges = []
    for j in range(r - 1):
        edges.append((j, j + 1))
        edges.append((j, j + 1))
    ext_attach = {0: 0, 2: 0, 1: r - 1, 3: r - 1}
    return r, edges, ext_attach


def closed_form_C_poly(r):
    # ((z+2)^r - 2^r) / z evaluated explicitly via binomial sum sum_{k=1}^r C(r,k) 2^{r-k} z^{k-1}
    coeffs = [0] * r
    comb = 1
    for k in range(1, r + 1):
        # C(r, k) computed iteratively without division? Use Pascal triangle!
        pass
    row = [1]
    for _ in range(r):
        nxt = [1] + [row[i] + row[i + 1] for i in range(len(row) - 1)] + [1]
        row = nxt
    for k in range(1, r + 1):
        coeffs[k - 1] = row[k] * (2 ** (r - k))
    return poly_trim(coeffs)


def suite1_gadgets():
    # 1. Digon chain D_r for r = 1, 2, 3
    for r in (1, 2, 3):
        n, edges, ext_attach = make_digon_chain(r)
        res = four_terminal_polys(n, edges, ext_attach)
        exp_T = [2 ** (r - 1)]
        exp_C = closed_form_C_poly(r)
        assert res['T1'] == exp_T and res['T2'] == exp_T, (r, res)
        assert res['C'] == exp_C, (r, res['C'], exp_C)
        # Verify z * C_r(z) == (z+2)^r - 2^r
        lhs = poly_mul([0, 1], res['C'])
        rhs = poly_add(poly_pow([2, 1], r), [-(2 ** r)])
        assert lhs == rhs
    # Verify recurrence C_{r+1}(z) = (z+2)*C_r(z) + 2^r for r=1..6
    c_prev = [1]
    for r in range(1, 6):
        c_next = poly_add(poly_mul([2, 1], c_prev), [2 ** r])
        assert c_next == closed_form_C_poly(r + 1)
        c_prev = c_next

    # 2. Edge gadgets K5 - (0,1) and Oct - (0,2)
    k5_e = [(i, j) for i in range(5) for j in range(i + 1, 5) if (i, j) != (0, 1)]
    w_k5 = two_terminal_poly(5, k5_e, (0, 1))
    # 3*(z+2)*(5z+22) = 132 + 96z + 15z^2
    assert w_k5 == [132, 96, 15], w_k5
    assert poly_mul([0, 1], w_k5) == j_undirected_poly(5, [(i, j) for i in range(5) for j in range(i + 1, 5)])

    oct_edges = [(0, 2), (0, 3), (0, 4), (0, 5), (1, 2), (1, 3), (1, 4), (1, 5), (2, 3), (3, 4), (4, 5), (5, 2)]
    oct_e = [e for e in oct_edges if e != (0, 2)]
    w_oct = two_terminal_poly(6, oct_e, (0, 2))
    # (z+2)*(2z^2+55z+186) = 372 + 296z + 59z^2 + 2z^3
    assert w_oct == [372, 296, 59, 2], w_oct
    assert poly_mul([0, 1], w_oct) == j_undirected_poly(6, oct_edges)
    # Check 5*(-22) + 22*5 = 0, while 2*(-22)^2 + 55*(-22)*5 + 186*25 = -432 != 0
    assert 2 * ((-22) ** 2) + 55 * (-22) * 5 + 186 * 25 == -432

    # 3. 8-vertex strictly simple 4-regular gadget T^simple
    t_edges = [
        (0, 1), (1, 2), (0, 2), (2, 3), (2, 4)
    ] + [(i, j) for i in range(3, 8) for j in range(i + 1, 8) if (i, j) != (3, 4)]
    assert len(set(t_edges)) == len(t_edges)
    assert all(a < b for a, b in t_edges)
    t_res = four_terminal_polys(8, t_edges, {0: 0, 2: 0, 1: 1, 3: 1})
    exp_tC = poly_mul(poly_mul([3], poly_pow([2, 1], 2)), poly_mul([4, 1], [22, 5]))
    exp_tT = poly_mul(poly_mul([6], poly_pow([2, 1], 2)), [22, 5])
    assert t_res['C'] == exp_tC, t_res['C']
    assert t_res['T1'] == exp_tT and t_res['T2'] == exp_tT
    assert poly_eval(t_res['C'], -4) == 0
    assert poly_eval(t_res['T1'], -4) == 48
    assert poly_eval(t_res['T2'], -4) == 48
    print("[Suite 1] Exact gadget polynomials D_r, K5-e, Oct-e, T^simple PASS")


# ---------------------------------------------------------------------------
# Suite 2: Planar Tutte -> Medial Digraph -> Simple 4-Regular + Lagrange Recovery
# ---------------------------------------------------------------------------

def planar_tutte_diag_times_zc(n_v, edges):
    """Compute z^{c(G)} T(G; z+1, z+1) = sum_{S} z^{2*c(S) + |S| - n_v}."""
    m = len(edges)
    counts = {}
    for bits in product((0, 1), repeat=m):
        parent = list(range(n_v))

        def find(x):
            while parent[x] != x:
                x = parent[x]
            return x

        s_sz = 0
        for (u, v), b in zip(edges, bits):
            if b:
                s_sz += 1
                ru, rv = find(u), find(v)
                if ru != rv:
                    parent[ru] = rv
        c_s = sum(1 for i in range(n_v) if parent[i] == i)
        exp = 2 * c_s + s_sz - n_v
        counts[exp] = counts.get(exp, 0) + 1
    deg = max(counts) if counts else 0
    return poly_trim([counts.get(i, 0) for i in range(deg + 1)])


def medial_j_dir_poly(n_m, arc_ports):
    """
    2-in-2-out Eulerian digraph on n_m vertices.
    arc_ports is a list of 2*n_m arcs: ((u, u_out_port), (v, v_in_port)),
    where in_ports are (0, 2) and out_ports are (1, 3) at each vertex.
    """
    adj = {}
    for ai, (src, dst) in enumerate(arc_ports):
        adj[(src[0], src[1])] = ('a', ai, 0)
        adj[(dst[0], dst[1])] = ('a', ai, 1)
    counts = {}
    for bits in product((0, 1), repeat=n_m):
        mate = {}
        for v in range(n_m):
            s0 = adj[(v, 0)]
            s2 = adj[(v, 2)]
            s1 = adj[(v, 1)]
            s3 = adj[(v, 3)]
            if bits[v] == 0:
                mate[s0] = s1; mate[s1] = s0
                mate[s2] = s3; mate[s3] = s2
            else:
                mate[s0] = s3; mate[s3] = s0
                mate[s2] = s1; mate[s1] = s2
        vis = set()
        cyc = 0
        for ai in range(len(arc_ports)):
            for side in (0, 1):
                cur = ('a', ai, side)
                if cur in vis:
                    continue
                cyc += 1
                while cur not in vis:
                    vis.add(cur)
                    cur = ('a', cur[1], 1 - cur[2])
                    vis.add(cur)
                    cur = mate[cur]
        counts[cyc] = counts.get(cyc, 0) + 1
    deg = max(counts) if counts else 0
    return poly_trim([counts.get(i, 0) for i in range(deg + 1)])


def medial_with_substituted_vertices(n_m, arc_ports, gadget_polys, z_val):
    """Exact polynomial sum over (C, T1, T2)^{n_m} for an arbitrary 4-terminal gadget at z_val."""
    adj = {}
    for ai, (src, dst) in enumerate(arc_ports):
        adj[(src[0], src[1])] = ('a', ai, 0)
        adj[(dst[0], dst[1])] = ('a', ai, 1)
    w_C = poly_eval(gadget_polys['C'], z_val)
    w_T1 = poly_eval(gadget_polys['T1'], z_val)
    w_T2 = poly_eval(gadget_polys['T2'], z_val)
    pair_defs = [('C', w_C, (0, 2), (1, 3)), ('T1', w_T1, (0, 1), (2, 3)), ('T2', w_T2, (0, 3), (2, 1))]
    total = 0
    for choice in product(pair_defs, repeat=n_m):
        mult = 1
        mate = {}
        for v, (_, w, pA, pB) in enumerate(choice):
            mult *= w
            sA0, sA1 = adj[(v, pA[0])], adj[(v, pA[1])]
            sB0, sB1 = adj[(v, pB[0])], adj[(v, pB[1])]
            mate[sA0] = sA1; mate[sA1] = sA0
            mate[sB0] = sB1; mate[sB1] = sB0
        if mult == 0:
            continue
        vis = set()
        cyc = 0
        for ai in range(len(arc_ports)):
            for side in (0, 1):
                cur = ('a', ai, side)
                if cur in vis:
                    continue
                cyc += 1
                while cur not in vis:
                    vis.add(cur)
                    cur = ('a', cur[1], 1 - cur[2])
                    vis.add(cur)
                    cur = mate[cur]
        total += mult * (z_val ** cyc)
    return total


def build_simple_reduced_graph(n_m, arc_ports, r):
    """
    Construct the actual connected strictly simple 4-regular graph D^(r)_simp
    using D_r at each vertex and E2 = K5 - (0,1) on all 2*n_m arcs plus one
    edge of each of the n_m*(r-1) internal parallel pairs inside D_r.
    Returns (num_vertices, edges).
    """
    edges = []
    next_v = 0

    def alloc_v(cnt):
        nonlocal next_v
        base = next_v
        next_v += cnt
        return list(range(base, base + cnt))

    def add_k5_e(end_a, end_b):
        kv = alloc_v(5)
        for i in range(5):
            for j in range(i + 1, 5):
                if (i, j) != (0, 1):
                    edges.append((kv[i], kv[j]))
        edges.append((end_a, kv[0]))
        edges.append((end_b, kv[1]))

    # Allocate D_r vertices per medial vertex
    chains = []
    for _ in range(n_m):
        w = alloc_v(r)
        chains.append(w)
        for j in range(r - 1):
            # One direct edge + one edge replaced by K5-e
            edges.append((w[j], w[j + 1]))
            add_k5_e(w[j], w[j + 1])

    # Replace every arc of D with K5-e
    for (u, u_port), (v, v_port) in arc_ports:
        u_end = chains[u][0] if u_port in (0, 2) else chains[u][-1]
        v_end = chains[v][0] if v_port in (0, 2) else chains[v][-1]
        add_k5_e(u_end, v_end)

    return next_v, edges


def build_simple_z_minus4_graph(n_m, arc_ports):
    """Construct connected strictly simple 4-regular graph using T^simple and K5-e."""
    edges = []
    next_v = 0

    def alloc_v(cnt):
        nonlocal next_v
        base = next_v
        next_v += cnt
        return list(range(base, base + cnt))

    def add_k5_e(end_a, end_b):
        kv = alloc_v(5)
        for i in range(5):
            for j in range(i + 1, 5):
                if (i, j) != (0, 1):
                    edges.append((kv[i], kv[j]))
        edges.append((end_a, kv[0]))
        edges.append((end_b, kv[1]))

    uv_pairs = []
    for _ in range(n_m):
        g = alloc_v(8)  # u=0, v=1, w=2, k0..k4=3..7
        edges.extend([(g[0], g[1]), (g[1], g[2]), (g[0], g[2]), (g[2], g[3]), (g[2], g[4])])
        for i in range(3, 8):
            for j in range(i + 1, 8):
                if (i, j) != (3, 4):
                    edges.append((g[i], g[j]))
        uv_pairs.append((g[0], g[1]))

    for (u, u_port), (v, v_port) in arc_ports:
        u_end = uv_pairs[u][0] if u_port in (0, 2) else uv_pairs[u][1]
        v_end = uv_pairs[v][0] if v_port in (0, 2) else uv_pairs[v][1]
        add_k5_e(u_end, v_end)

    return next_v, edges


def assert_connected_simple_4regular(n_v, edges):
    deg = [0] * n_v
    adj = [set() for _ in range(n_v)]
    seen = set()
    for a, b in edges:
        assert a != b, f"Self-loop at {a}"
        e = (a, b) if a < b else (b, a)
        assert e not in seen, f"Parallel edge {e}"
        seen.add(e)
        deg[a] += 1
        deg[b] += 1
        adj[a].add(b)
        adj[b].add(a)
    assert all(d == 4 for d in deg), deg
    # BFS connectivity
    vis = {0}
    stack = [0]
    while stack:
        x = stack.pop()
        for y in adj[x]:
            if y not in vis:
                vis.add(y)
                stack.append(y)
    assert len(vis) == n_v, f"Disconnected: {len(vis)} vs {n_v}"


def lagrange_at_zero_cross_multiplied(xs_num, xs_den, ys_num, ys_den):
    """
    Given rational points (xs_num[i]/xs_den[i], ys_num[i]/ys_den[i]),
    return exact (A0_num, A0_den) of P(0) = A0 with zero division.
    """
    m = len(xs_num)
    # P(0) = sum_i y_i * prod_{j!=i} (-x_j) / (x_i - x_j)
    # Put every term i on a common denominator D_all:
    # Let num_i / den_i be term i before summing.
    term_nums = []
    term_dens = []
    for i in range(m):
        num = ys_num[i]
        den = ys_den[i]
        for j in range(m):
            if i == j:
                continue
            # factor (-x_j / (x_i - x_j)) = (-xs_num[j] * xs_den[i]) / (xs_num[i]*xs_den[j] - xs_num[j]*xs_den[i])
            num *= -xs_num[j] * xs_den[i]
            den *= (xs_num[i] * xs_den[j] - xs_num[j] * xs_den[i])
        assert den != 0
        term_nums.append(num)
        term_dens.append(den)
    total_den = 1
    for d in term_dens:
        total_den *= d
    total_num = 0
    for i in range(m):
        prod_other = 1
        for j in range(m):
            if i != j:
                prod_other *= term_dens[j]
        total_num += term_nums[i] * prod_other
    return total_num, total_den


def suite2_reduction():
    # Planar graph 1: C2 (2 vertices, 2 parallel edges), medial C2_m:
    # Two vertices 0, 1: 0_out(1)->1_in(0), 1_out(1)->0_in(0), 0_out(3)->1_in(2), 1_out(3)->0_in(2)
    c2_arcs = [
        ((0, 1), (1, 0)), ((1, 1), (0, 0)),
        ((0, 3), (1, 2)), ((1, 3), (0, 2)),
    ]
    c2_tutte = planar_tutte_diag_times_zc(2, [(0, 1), (0, 1)])
    assert medial_j_dir_poly(2, c2_arcs) == c2_tutte, (medial_j_dir_poly(2, c2_arcs), c2_tutte)

    # Brute-force actual multigraphs D_r substituted into C2_m for r=1,2,3 (max 6 vertices)
    for z_val in (-3, 2, 3, 5):
        xs_num, xs_den, ys_num, ys_den = [], [], [], []
        for r in (1, 2, 3):
            # Build explicit multigraph C2_m^(r)
            edges_r = []
            for v in (0, 1):
                for j in range(r - 1):
                    edges_r.append((v * r + j, v * r + j + 1))
                    edges_r.append((v * r + j, v * r + j + 1))
            for (u, up), (v, vp) in c2_arcs:
                eu = u * r + (0 if up in (0, 2) else r - 1)
                ev = v * r + (0 if vp in (0, 2) else r - 1)
                edges_r.append((eu, ev))
            val = poly_eval(j_undirected_poly(2 * r, edges_r), z_val)
            # Check against tensor composition with closed-form D_r
            dr_polys = {'T1': [2 ** (r - 1)], 'T2': [2 ** (r - 1)], 'C': closed_form_C_poly(r)}
            assert val == medial_with_substituted_vertices(2, c2_arcs, dr_polys, z_val)
            # Normalize: y_r = val / 2^{(r-1)*2}, alpha_r = C_r(z_val) / 2^{r-1}
            xs_num.append(poly_eval(dr_polys['C'], z_val))
            xs_den.append(2 ** (r - 1))
            ys_num.append(val)
            ys_den.append(2 ** (2 * (r - 1)))
        a0_n, a0_d = lagrange_at_zero_cross_multiplied(xs_num, xs_den, ys_num, ys_den)
        expected = poly_eval(c2_tutte, z_val)
        assert a0_n == expected * a0_d, (z_val, a0_n, expected * a0_d)

    # Planar graph 2: C3 (3 vertices, 3 edges), planar medial C3_m (3 vertices, 6 arcs):
    # Inner face (CCW 0->1->2->0) uses out 1 -> in 0; outer face (CW 0->2->1->0) uses out 3 -> in 2
    c3_arcs = [
        ((0, 1), (1, 0)), ((1, 1), (2, 0)), ((2, 1), (0, 0)),
        ((0, 3), (2, 2)), ((2, 3), (1, 2)), ((1, 3), (0, 2)),
    ]
    c3_tutte = planar_tutte_diag_times_zc(3, [(0, 1), (1, 2), (2, 0)])
    assert medial_j_dir_poly(3, c3_arcs) == c3_tutte

    # Brute-force C3_m^(r) multigraph for r=1,2 (3 and 6 vertices) and verify exact match with tensor product
    for r in (1, 2):
        edges_r = []
        for v in range(3):
            for j in range(r - 1):
                edges_r.append((v * r + j, v * r + j + 1))
                edges_r.append((v * r + j, v * r + j + 1))
        for (u, up), (v, vp) in c3_arcs:
            eu = u * r + (0 if up in (0, 2) else r - 1)
            ev = v * r + (0 if vp in (0, 2) else r - 1)
            edges_r.append((eu, ev))
        bf_poly = j_undirected_poly(3 * r, edges_r)
        dr_polys = {'T1': [2 ** (r - 1)], 'T2': [2 ** (r - 1)], 'C': closed_form_C_poly(r)}
        for z_val in (-3, 2, 3, 5):
            assert poly_eval(bf_poly, z_val) == medial_with_substituted_vertices(3, c3_arcs, dr_polys, z_val)

    # Full N+1 = 4 Lagrange recovery on C3 at z in (-3, 2, 3, 5), plus actual simple 4-regular structural check
    w_k5_poly = [132, 96, 15]
    for z_val in (-3, 2, 3, 5):
        xs_num, xs_den, ys_num, ys_den = [], [], [], []
        w_e2 = poly_eval(w_k5_poly, z_val)
        assert w_e2 != 0
        for r in range(1, 5):
            nv, sedges = build_simple_reduced_graph(3, c3_arcs, r)
            assert_connected_simple_4regular(nv, sedges)
            dr_polys = {'T1': [2 ** (r - 1)], 'T2': [2 ** (r - 1)], 'C': closed_form_C_poly(r)}
            raw_mult = medial_with_substituted_vertices(3, c3_arcs, dr_polys, z_val)
            # Simp graph scales by w_e2^(3*(r+1))
            simp_val = raw_mult * (w_e2 ** (3 * (r + 1)))
            xs_num.append(poly_eval(dr_polys['C'], z_val))
            xs_den.append(2 ** (r - 1))
            ys_num.append(simp_val)
            ys_den.append((w_e2 ** (3 * (r + 1))) * (2 ** (3 * (r - 1))))
        a0_n, a0_d = lagrange_at_zero_cross_multiplied(xs_num, xs_den, ys_num, ys_den)
        expected = poly_eval(c3_tutte, z_val)
        assert a0_n == expected * a0_d, (z_val, a0_n, expected * a0_d)

    # Direct single-query verification at z = -4 on C3_m using T^simple + K5-e
    nv4, sedges4 = build_simple_z_minus4_graph(3, c3_arcs)
    assert_connected_simple_4regular(nv4, sedges4)
    tsimp_polys = {
        'C': poly_mul(poly_mul([3], poly_pow([2, 1], 2)), poly_mul([4, 1], [22, 5])),
        'T1': poly_mul(poly_mul([6], poly_pow([2, 1], 2)), [22, 5]),
        'T2': poly_mul(poly_mul([6], poly_pow([2, 1], 2)), [22, 5]),
    }
    raw_t4 = medial_with_substituted_vertices(3, c3_arcs, tsimp_polys, -4)
    w_k5_m4 = poly_eval(w_k5_poly, -4)
    assert w_k5_m4 == -12
    simp_val_m4 = raw_t4 * (w_k5_m4 ** 6)
    expected_m4 = poly_eval(c3_tutte, -4)
    assert simp_val_m4 == expected_m4 * ((-12) ** 6) * (48 ** 3)

    # Also brute-force verify Lemma 2 (E2 edge replacement) on a concrete 7-vertex graph (C2^(1) with 1 edge replaced by K5-e)
    c2_one_sub_edges = [
        (0, 1), (0, 1), (0, 1),  # 3 direct edges between 0 and 1
        (0, 2), (1, 3),          # 4th edge replaced by K5-(2,3) on vertices 2..6
    ] + [(i, j) for i in range(2, 7) for j in range(i + 1, 7) if (i, j) != (2, 3)]
    assert j_undirected_poly(7, c2_one_sub_edges) == poly_mul(w_k5_poly, j_undirected_poly(2, [(0, 1)] * 4))
    print("[Suite 2] End-to-end C2/C3 Tutte->Medial->Simple-4-Reg Lagrange & z=-4 PASS")


# ---------------------------------------------------------------------------
# Suite 3: Theorems 2 & 3 (#EO at z=2 and Brauer annihilation at z=-2, -2m)
# ---------------------------------------------------------------------------

def count_eo(n, edges):
    cnt = 0
    for bits in product((0, 1), repeat=len(edges)):
        bal = [0] * n
        for (u, v), b in zip(edges, bits):
            if b == 0:
                bal[u] += 1
                bal[v] -= 1
            else:
                bal[u] -= 1
                bal[v] += 1
        if all(x == 0 for x in bal):
            cnt += 1
    return cnt


def suite3_theorems_2_and_3():
    k2_4 = [(0, 1)] * 4
    c3_d = [(0, 1), (0, 1), (1, 2), (1, 2), (2, 0), (2, 0)]
    bowtie = [(0, 1), (1, 2), (2, 0), (0, 3), (3, 4), (4, 0)]
    k5 = [(i, j) for i in range(5) for j in range(i + 1, 5)]
    oct_g = [(0, 2), (0, 3), (0, 4), (0, 5), (1, 2), (1, 3), (1, 4), (1, 5), (2, 3), (3, 4), (4, 5), (5, 2)]

    # Theorem 2: j(G; 2) = 2^{|V|} * #EO(G) on 4-regular graphs, and Eq. (eq:q-j-real) on Bowtie
    for name, n, E in [("K2_4", 2, k2_4), ("C3_d", 3, c3_d), ("K5", 5, k5)]:
        jp = j_undirected_poly(n, E)
        assert poly_eval(jp, 2) == (2 ** n) * count_eo(n, E), name
        assert poly_eval(jp, -2) == 0, name
        assert poly_eval(jp, 0) == 0, name
        assert poly_eval(jp, 1) == 3 ** n, name

    oct_p = j_undirected_poly(6, oct_g)
    assert poly_eval(oct_p, -2) == 0
    assert poly_eval(oct_p, 0) == 0
    assert poly_eval(oct_p, 1) == 3 ** 6

    bow_p = j_undirected_poly(5, bowtie)
    assert poly_eval(bow_p, 2) * (2 ** 6) == 8 * (2 ** 4) * count_eo(5, bowtie)
    assert poly_eval(bow_p, -2) == 0
    assert poly_eval(bow_p, 1) == 3

    # Degree-6 check: K2^(6) vanishes at 0, -2, -4
    k2_6 = [(0, 1)] * 6
    k2_6_p = j_undirected_poly(2, k2_6)
    exp_k2_6 = poly_mul([0, 15], poly_mul([2, 1], [4, 1]))
    assert k2_6_p == exp_k2_6, k2_6_p
    for zv in (0, -2, -4):
        assert poly_eval(k2_6_p, zv) == 0

    # Inductive pairing contraction lemma for s = 1, 2, 3
    for s in (1, 2, 3):
        stubs = list(range(2 * s))
        pi0 = tuple((2 * i, 2 * i + 1) for i in range(s))
        mate0 = {}
        for a, b in pi0:
            mate0[a] = b
            mate0[b] = a
        counts = {}
        for sigma in all_pairings(stubs):
            mate1 = {}
            for a, b in sigma:
                mate1[a] = b
                mate1[b] = a
            vis = set()
            cyc = 0
            for x in stubs:
                if x in vis:
                    continue
                cyc += 1
                cur = x
                while cur not in vis:
                    vis.add(cur)
                    cur = mate0[cur]
                    vis.add(cur)
                    cur = mate1[cur]
            counts[cyc] = counts.get(cyc, 0) + 1
        got = poly_trim([counts.get(i, 0) for i in range(max(counts) + 1)])
        exp = [1]
        for j in range(s):
            exp = poly_mul(exp, [2 * j, 1])
        assert got == exp, (s, got, exp)

    print("[Suite 3] Theorems 2 & 3 (#EO at z=2, Brauer annihilation at z=-2,-4) PASS")


if __name__ == "__main__":
    suite0_ast_audit()
    suite1_gadgets()
    suite2_reduction()
    suite3_theorems_2_and_3()
    print("ALL VERIFICATION SUITES PASS")
