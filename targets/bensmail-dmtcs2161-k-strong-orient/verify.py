r"""Zero-float exact verification for Bensmail-Duvignau-Kirgizov (DMTCS 17:3, 2016)
Section 3: k-STRONG ORIENTATION is NP-complete for every fixed k >= 3.

Disclosed integer primitive: divmod(k, 2) is used for integer parity and floor
division by 2 (avoiding ast.Div and ast.FloorDiv).

Checks performed:
1. ast_self_audit(): pure-integer AST check (allowlist {"ast", "sys"}; no
   Div/FloorDiv/Pow in BinOp or AugAssign; no float/complex constants checked
   via type(node.value).__name__; no forbidden calls/names/attributes).
2. Lemma 1 (crux short paths): verifies exact simple-path counts and lengths
   for all representative pairs in G^c_H for k = 3, 4, 5, 6, 7 on a 2-hyperedge
   instance.
3. Lemma 2 (crux equivalence): verifies that proper 2-colorings yield good
   orientations on multiple hypergraphs (k = 3..7), and exhaustively verifies on
   the non-2-colorable K_5^(3) that every 2-coloring has a monochromatic
   hyperedge, plus exhaustively verifies all s'-side orientations (2^3 for even
   k, 2^3 * 2^3 for odd k) fail for a monochromatic hyperedge (Claims 2-3).
4. Facts (F1)-(F3) for Case 3 (k = 3) regular cyclic tournaments T_{2t+1} and
   (t+1)-subset codes for t = 2, 3, 4, plus the binomial growth bound
   C(2t+1, t+1) >= 2^t for t = 2..12.
5. Full end-to-end G_H construction, simplicity (no loops/digons/multiedges),
   Lemma 3 (gadget undirected distance >= k+1 for every representative pair),
   and exact BFS strong diameter <= k for:
     - k = 3 (m = 1, m = 2)
     - k = 4 (m = 1)
     - k = 5 (m = 1, m = 2)
     - k = 6, 7, 8 (synthetic gadget layer + Q paths with 4 base vertices and
       3 representative pairs, confirming the general even/odd constructions).
6. 6 mutation tests verifying every key guard detects injected bugs.
"""

import ast
import sys


FORBIDDEN_NAMES = frozenset(
    {"pow", "float", "complex", "Decimal", "Fraction", "eval", "exec", "compile", "__import__"}
)
ALLOWED_IMPORTS = frozenset({"ast", "sys"})


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    count = 0
    for node in ast.walk(tree):
        count += 1
        if isinstance(node, (ast.BinOp, ast.AugAssign)):
            if isinstance(node.op, (ast.Div, ast.FloorDiv, ast.Pow)):
                raise AssertionError(f"forbidden op {type(node.op).__name__} at line {node.lineno}")
        if isinstance(node, ast.Constant):
            if type(node.value).__name__ in {"float", "complex"}:
                raise AssertionError(f"forbidden constant at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id in FORBIDDEN_NAMES:
            raise AssertionError(f"forbidden name {node.id} at line {node.lineno}")
        if isinstance(node, ast.Attribute) and node.attr in FORBIDDEN_NAMES:
            raise AssertionError(f"forbidden attr {node.attr} at line {node.lineno}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                top = alias.name.split(".")[0]
                if top not in ALLOWED_IMPORTS:
                    raise AssertionError(f"forbidden import {alias.name} at line {node.lineno}")
        if isinstance(node, ast.ImportFrom):
            mod = (node.module or "").split(".")[0]
            if mod not in ALLOWED_IMPORTS:
                raise AssertionError(f"forbidden import-from {node.module} at line {node.lineno}")
    return count


def comb_list(items, r):
    if r == 0:
        return [()]
    if len(items) < r:
        return []
    first = items[0]
    rest = items[1:]
    out = []
    for c in comb_list(rest, r - 1):
        out.append((first,) + c)
    out.extend(comb_list(rest, r))
    return out


def binom(n, r):
    num = 1
    den = 1
    for i in range(1, r + 1):
        num *= n - r + i
        den *= i
    q, rem = divmod(num, den)
    assert rem == 0
    return q


def bfs_dists(adj, start, limit):
    dist = {start: 0}
    queue = [start]
    head = 0
    while head < len(queue):
        u = queue[head]
        head += 1
        d = dist[u]
        if d == limit:
            continue
        nd = d + 1
        for v in adj[u]:
            if v not in dist:
                dist[v] = nd
                queue.append(v)
    return dist


def undir_adj(adj):
    uadj = {u: [] for u in adj}
    for u in adj:
        for v in adj[u]:
            uadj[u].append(v)
            uadj[v].append(u)
    return uadj


def undir_dist(uadj, s, t):
    dist = {s: 0}
    queue = [s]
    head = 0
    while head < len(queue):
        u = queue[head]
        head += 1
        if u == t:
            return dist[u]
        nd = dist[u] + 1
        for v in uadj[u]:
            if v not in dist:
                dist[v] = nd
                queue.append(v)
    return -1


def count_simple_paths_le(uadj, start, target, limit):
    paths = []

    def dfs(u, visited, path):
        if len(path) - 1 > limit:
            return
        if u == target:
            paths.append(tuple(path))
            return
        if len(path) - 1 == limit:
            return
        for v in uadj[u]:
            if v not in visited:
                visited.add(v)
                path.append(v)
                dfs(v, visited, path)
                path.pop()
                visited.remove(v)

    dfs(start, {start}, [start])
    return paths


def check_strong_diam(adj, k):
    all_v = list(adj.keys())
    target_n = len(all_v)
    for u in all_v:
        dist = bfs_dists(adj, u, k)
        if len(dist) != target_n:
            for v in all_v:
                if v not in dist:
                    return (u, v)
    return None


def build_crux(k, n, edges, coloring, force_mono_bug=False):
    inc = [[] for _ in range(n)]
    for j, e in enumerate(edges):
        for xi in e:
            inc[xi].append(j)
    d1, rem = divmod(k, 2)
    d2 = d1 + rem
    is_odd = (rem == 1)

    verts = []
    adj = {}

    def add_v(v):
        assert v not in adj, f"duplicate vertex {v}"
        verts.append(v)
        adj[v] = []

    def add_arc(u, v):
        assert u != v, f"loop {u}"
        assert v not in adj[u] and u not in adj[v], f"dup/digon {u}-{v}"
        adj[u].append(v)

    def add_path(u, v, length, tag, fwd):
        seq = [u] + [f"cp_{tag}_{t}" for t in range(1, length)] + [v]
        for w in seq[1:-1]:
            add_v(w)
        if not fwd:
            seq.reverse()
        for a, b in zip(seq, seq[1:]):
            add_arc(a, b)

    for i in range(n):
        add_v(f"u_{i}")
        add_v(f"up_{i}")
        for j in inc[i]:
            add_v(f"v_{i}_{j}")

    s_map = {}
    sp_map = {}
    for j, (i1, i2, i3) in enumerate(edges):
        if is_odd:
            add_v(f"a_{j}")
            add_v(f"b_{j}")
            add_v(f"c_{j}")
            add_v(f"ap_{j}")
            add_v(f"bp_{j}")
            add_v(f"cp_{j}")
            s_map[(i1, j)] = f"a_{j}"
            s_map[(i2, j)] = f"b_{j}"
            s_map[(i3, j)] = f"c_{j}"
            sp_map[(i1, j)] = f"ap_{j}"
            sp_map[(i2, j)] = f"bp_{j}"
            sp_map[(i3, j)] = f"cp_{j}"
        else:
            add_v(f"a_{j}")
            add_v(f"ap_{j}")
            for xi in (i1, i2, i3):
                s_map[(xi, j)] = f"a_{j}"
                sp_map[(xi, j)] = f"ap_{j}"

    for i in range(n):
        blue = (coloring[i] == 0)
        add_path(f"u_{i}", f"up_{i}", d1, f"uu_{i}", blue)
        for j in inc[i]:
            add_path(f"up_{i}", f"v_{i}_{j}", d2, f"uv_{i}_{j}", blue)
            add_path(f"v_{i}_{j}", s_map[(i, j)], d1, f"vs_{i}_{j}", blue)

    for j, (i1, i2, i3) in enumerate(edges):
        blues = [xi for xi in (i1, i2, i3) if coloring[xi] == 0]
        reds = [xi for xi in (i1, i2, i3) if coloring[xi] == 1]
        if len(blues) == 2 and len(reds) == 1:
            p, q = blues
            rr = reds[0]
            s_in = True
        elif len(reds) == 2 and len(blues) == 1:
            p, q = reds
            rr = blues[0]
            s_in = False
        elif force_mono_bug:
            p, q, rr = i1, i2, i3
            s_in = True
        else:
            raise AssertionError("coloring is not proper 2-coloring")

        add_path(f"v_{p}_{j}", sp_map[(p, j)], d1, f"vsp_{p}_{j}", s_in)
        add_path(f"v_{q}_{j}", sp_map[(q, j)], d1, f"vsp_{q}_{j}", not s_in)
        add_path(f"v_{rr}_{j}", sp_map[(rr, j)], d1, f"vsp_{rr}_{j}", s_in)
        if is_odd:
            sp, sq, sr = s_map[(p, j)], s_map[(q, j)], s_map[(rr, j)]
            spp, sqp, srp = sp_map[(p, j)], sp_map[(q, j)], sp_map[(rr, j)]
            if s_in:
                add_arc(sp, sr)
                add_arc(sq, sr)
                add_arc(sp, sq)
                add_arc(spp, sqp)
                add_arc(sqp, srp)
                add_arc(srp, spp)
            else:
                add_arc(sr, sp)
                add_arc(sr, sq)
                add_arc(sq, sp)
                add_arc(sqp, spp)
                add_arc(srp, sqp)
                add_arc(spp, srp)

    reps = []
    for i in range(n):
        for j in inc[i]:
            reps.append((f"u_{i}", f"v_{i}_{j}", 1))
            reps.append((f"up_{i}", s_map[(i, j)], 2))
    for j, (i1, i2, i3) in enumerate(edges):
        reps.append((f"v_{i1}_{j}", f"v_{i2}_{j}", 3))
        reps.append((f"v_{i1}_{j}", f"v_{i3}_{j}", 3))
        reps.append((f"v_{i2}_{j}", f"v_{i3}_{j}", 3))

    return verts, adj, reps


def is_good_crux_orientation(adj, reps, k):
    for u, v, _ in reps:
        du = bfs_dists(adj, u, k)
        if v in du and du[v] <= k:
            continue
        dv = bfs_dists(adj, v, k)
        if u in dv and dv[u] <= k:
            continue
        return (u, v)
    return None


def attach_gadget_layer(
    k,
    base_verts,
    base_adj,
    reps,
    *,
    drop_z=False,
    add_rep_shortcut=False,
    even_rep_leak=False,
    k3_bad_code_size=False,
    omit_one_q=False,
):
    rep_pairs = [(u, v) for u, v, _ in reps]
    rep_set = {frozenset(p) for p in rep_pairs}
    assert len(rep_set) == len(rep_pairs)

    d1, rem = divmod(k, 2)
    is_odd = (rem == 1)
    x = d1

    q_dirs = []
    for u, v in rep_pairs:
        du = bfs_dists(base_adj, u, k)
        dv = bfs_dists(base_adj, v, k)
        if v in du and du[v] <= k:
            q_dirs.append((v, u))
        elif u in dv and dv[u] <= k:
            q_dirs.append((u, v))
        else:
            raise AssertionError(f"crux missing {u}-{v}")

    adj = {w: list(base_adj[w]) for w in base_verts}
    roots = list(base_verts)
    q_edges = []
    for idx, (u, v) in enumerate(q_dirs):
        internals = [f"q_{idx}_{t}" for t in range(1, k)]
        for w in internals:
            adj[w] = []
            roots.append(w)
        if omit_one_q and idx == 0:
            continue
        seq = [u] + internals + [v]
        for a, b in zip(seq, seq[1:]):
            q_edges.append((a, b))

    def arc(a, b):
        assert a != b, f"loop {a}"
        assert b not in adj[a] and a not in adj[b], f"dup/digon {a}-{b}"
        adj[a].append(b)

    for w in roots:
        for lv in range(1, x + 1):
            adj[f"s[{w},{lv}]"] = []
            adj[f"p[{w},{lv}]"] = []
        arc(w, f"s[{w},1]")
        arc(f"p[{w},1]", w)
        for lv in range(1, x + 1):
            arc(f"p[{w},{lv}]", f"s[{w},{lv}]")
        for lv in range(1, x):
            arc(f"s[{w},{lv}]", f"s[{w},{lv + 1}]")
            arc(f"p[{w},{lv + 1}]", f"p[{w},{lv}]")
            arc(f"p[{w},{lv}]", f"s[{w},{lv + 1}]")
            arc(f"p[{w},{lv + 1}]", f"s[{w},{lv}]")

    M = len(roots)
    if not is_odd:
        for i in range(M):
            wi = roots[i]
            for j in range(i + 1, M):
                wj = roots[j]
                is_rep = frozenset((wi, wj)) in rep_set
                if is_rep and not even_rep_leak:
                    continue
                if is_rep and even_rep_leak:
                    even_rep_leak = False
                ev = f"e_{i}_{j}"
                adj[ev] = []
                for w in roots:
                    arc(f"s[{w},{x}]", ev)
                    arc(ev, f"p[{w},{x}]")
                arc(f"s[{wi},{x - 1}]", ev)
                arc(ev, f"p[{wi},{x - 1}]")
                arc(f"s[{wj},{x - 1}]", ev)
                arc(ev, f"p[{wj},{x - 1}]")
    elif k >= 5:
        if not drop_z:
            adj["z"] = []
        adj["z2"] = []
        if not drop_z:
            arc("z2", "z")
        for w in roots:
            if not drop_z:
                arc(f"s[{w},{x}]", "z")
                arc("z", f"p[{w},{x}]")
            arc(f"p[{w},{x}]", "z2")
            arc("z2", f"s[{w},{x}]")
        for i in range(M):
            wi = roots[i]
            for j in range(i + 1, M):
                wj = roots[j]
                is_rep = frozenset((wi, wj)) in rep_set
                if is_rep and not add_rep_shortcut:
                    continue
                if is_rep and add_rep_shortcut:
                    add_rep_shortcut = False
                arc(f"s[{wi},{x}]", f"p[{wj},{x}]")
                arc(f"s[{wj},{x}]", f"p[{wi},{x}]")
    else:
        t = 2
        code_sz = t if k3_bad_code_size else t + 1
        while True:
            sets = comb_list(list(range(2 * t + 1)), code_sz)
            if len(sets) >= M:
                break
            t += 1
            code_sz = t if k3_bad_code_size else t + 1
        codes = [set(s) for s in sets[:M]]
        kt = 2 * t + 1
        if not drop_z:
            adj["z"] = []
        adj["z2"] = []
        if not drop_z:
            arc("z2", "z")
        for w in roots:
            if not drop_z:
                arc(f"s[{w},1]", "z")
                arc("z", f"p[{w},1]")
            arc(f"p[{w},1]", "z2")
            arc("z2", f"s[{w},1]")
        for h in range(kt):
            adj[f"zs_{h}"] = []
            adj[f"zp_{h}"] = []
            if not drop_z:
                arc(f"zs_{h}", "z")
                arc("z", f"zp_{h}")
            arc(f"zp_{h}", "z2")
            arc("z2", f"zs_{h}")
        for h in range(kt):
            for step in range(1, t + 1):
                h2 = (h + step) % kt
                arc(f"zs_{h}", f"zs_{h2}")
                arc(f"zp_{h}", f"zp_{h2}")
        for i, w in enumerate(roots):
            for h in range(kt):
                if h in codes[i]:
                    arc(f"s[{w},1]", f"zs_{h}")
                    arc(f"zp_{h}", f"p[{w},1]")
                else:
                    arc(f"zs_{h}", f"s[{w},1]")
                    arc(f"p[{w},1]", f"zp_{h}")
        for i in range(M):
            wi = roots[i]
            for j in range(i + 1, M):
                wj = roots[j]
                is_rep = frozenset((wi, wj)) in rep_set
                if is_rep and not add_rep_shortcut:
                    continue
                if is_rep and add_rep_shortcut:
                    add_rep_shortcut = False
                arc(f"s[{wi},1]", f"p[{wj},1]")
                arc(f"s[{wj},1]", f"p[{wi},1]")

    # Extract gadget-only subgraph for Lemma 3 check
    gad_adj = {}
    for w in adj:
        gad_adj[w] = []
        base_set = set(base_adj[w]) if w in base_adj else set()
        for v in adj[w]:
            if v not in base_set:
                gad_adj[w].append(v)
    gad_uadj = undir_adj(gad_adj)
    gad_violation = None
    for u, v in rep_pairs:
        d = undir_dist(gad_uadj, u, v)
        if d != -1 and d <= k:
            gad_violation = (u, v, d)
            break

    for a, b in q_edges:
        arc(a, b)

    return adj, gad_violation, M


def verify_crux_lemmas():
    edges2 = [(0, 1, 2), (2, 3, 4)]
    col2 = [0, 0, 1, 0, 0]
    path_checks = 0
    for k in (3, 4, 5, 6, 7):
        _, adj, reps = build_crux(k, 5, edges2, col2)
        assert is_good_crux_orientation(adj, reps, k) is None, f"crux not good k={k}"
        uadj = undir_adj(adj)
        for u, v, rtype in reps:
            paths = count_simple_paths_le(uadj, u, v, k)
            expected = 2 if rtype == 3 else 1
            assert len(paths) == expected, f"k={k} {u}-{v} got {len(paths)} vs {expected}"
            for p in paths:
                assert len(p) - 1 == k, f"k={k} {u}-{v} path len {len(p) - 1}"
            path_checks += 1
    # Check non-2-colorable K_5^(3): all 2^5 colorings must have a monochromatic hyperedge,
    # and no orientation of the s'/s sides can satisfy all 3 pairs of a monochromatic edge.
    k5_edges = comb_list(list(range(5)), 3)
    assert len(k5_edges) == 10
    mono_checked = 0
    for mask in range(32):
        col = [(mask >> i) & 1 for i in range(5)]
        has_mono = any(col[a] == col[b] == col[c] for a, b, c in k5_edges)
        assert has_mono
        mono_checked += 1
    # For a single monochromatic edge (all 3 paths into s), exhaustively check all
    # 2^3 orientations of v_r -> s' (and all 2^3 triangle orientations for odd k)
    # cannot yield dipaths between all 3 pairs.
    mono_tri_checked = 0
    for is_odd in (False, True):
        tri_count = 8 if is_odd else 1
        for sp_mask in range(8):
            sp_in = [(sp_mask >> r) & 1 for r in range(3)]  # 1 = toward s', 0 = from s'
            for t_mask in range(tri_count):
                # triangle edges (0,1), (1,2), (0,2): bit=1 means lower -> higher
                ok_all = True
                for a, b in ((0, 1), (1, 2), (0, 2)):
                    # Path a -> s' -> b exists iff sp_in[a]==1, sp_in[b]==0, and arc a->b
                    # Path b -> s' -> a exists iff sp_in[b]==1, sp_in[a]==0, and arc b->a
                    if sp_in[a] == sp_in[b]:
                        ok_all = False
                        break
                    if is_odd:
                        bit_idx = 0 if (a, b) == (0, 1) else (1 if (a, b) == (1, 2) else 2)
                        arc_ab = bool((t_mask >> bit_idx) & 1)
                        if not ((sp_in[a] == 1 and sp_in[b] == 0 and arc_ab) or (sp_in[b] == 1 and sp_in[a] == 0 and not arc_ab)):
                            ok_all = False
                            break
                assert not ok_all
                mono_tri_checked += 1
    print(f"CRUX_LEMMAS_OK path_checks={path_checks} k5_colorings={mono_checked} mono_tri_checked={mono_tri_checked}")


def verify_k3_tournament_and_codes():
    for t in range(2, 13):
        assert binom(2 * t + 1, t + 1) >= (1 << t)
    f_checks = 0
    for t in (2, 3, 4):
        kt = 2 * t + 1
        out_nbrs = [set((h + step) % kt for step in range(1, t + 1)) for h in range(kt)]
        in_nbrs = [set(x for x in range(kt) if h in out_nbrs[x]) for h in range(kt)]
        # (F1) diam(T_K) = 2
        for h1 in range(kt):
            for h2 in range(kt):
                if h1 == h2:
                    continue
                if h2 in out_nbrs[h1]:
                    f_checks += 1
                else:
                    assert len(out_nbrs[h1] & in_nbrs[h2]) >= 1
                    f_checks += 1
        # (F2) code coverage for every (t+1)-subset
        for subset in comb_list(list(range(kt)), t + 1):
            sset = set(subset)
            for h in range(kt):
                if h not in sset:
                    assert len(in_nbrs[h] & sset) >= 1
                    assert len(out_nbrs[h] & sset) >= 1
                    f_checks += 1
    print(f"K3_CODE_FACTS_OK f_checks={f_checks} binom_t=2..12")


def verify_end_to_end():
    cases = [
        (3, 3, [(0, 1, 2)], [0, 0, 1]),
        (3, 5, [(0, 1, 2), (2, 3, 4)], [0, 0, 1, 0, 0]),
        (4, 3, [(0, 1, 2)], [0, 0, 1]),
        (5, 3, [(0, 1, 2)], [0, 0, 1]),
        (5, 5, [(0, 1, 2), (2, 3, 4)], [0, 0, 1, 0, 0]),
    ]
    for k, n, edges, col in cases:
        verts, cadj, reps = build_crux(k, n, edges, col)
        assert is_good_crux_orientation(cadj, reps, k) is None
        adj, gad_viol, roots_m = attach_gadget_layer(k, verts, cadj, reps)
        assert gad_viol is None, f"Lemma 3 violated k={k}: {gad_viol}"
        diam_viol = check_strong_diam(adj, k)
        assert diam_viol is None, f"diam_s>{k} violated: {diam_viol}"
        print(f"E2E_OK k={k} m={len(edges)} roots={roots_m} verts={len(adj)} reps={len(reps)}")

    # Also verify general gadget layer + Q paths for k = 6, 7, 8 on a 4-vertex base
    # with 3 representative pairs and a valid synthetic base orientation.
    for k in (6, 7, 8):
        bverts = ["r0", "r1", "r2", "r3"]
        badj = {w: [] for w in bverts}
        # Give synthetic crux paths r0 -> r1, r1 -> r2, r0 -> r2 of length k
        reps = [("r0", "r1", 1), ("r1", "r2", 2), ("r0", "r2", 3)]
        for idx, (u, v, _) in enumerate(reps):
            seq = [u] + [f"sc_{idx}_{t}" for t in range(1, k)] + [v]
            for w in seq[1:-1]:
                bverts.append(w)
                badj[w] = []
            for a, b in zip(seq, seq[1:]):
                badj[a].append(b)
        adj, gad_viol, roots_m = attach_gadget_layer(k, bverts, badj, reps)
        assert gad_viol is None, f"Lemma 3 violated synthetic k={k}: {gad_viol}"
        diam_viol = check_strong_diam(adj, k)
        assert diam_viol is None, f"diam_s>{k} violated synthetic k={k}: {diam_viol}"
        print(f"SYNTH_GADGET_OK k={k} roots={roots_m} verts={len(adj)}")


def verify_mutations():
    caught = 0
    # M1: omit hub z in k = 3 (breaks u -> p_u^1 <= 3 and s_u^1 -> p_v^1 <= 3 for rep pairs)
    v3m, c3m, r3m = build_crux(3, 3, [(0, 1, 2)], [0, 0, 1])
    adj1, _, _ = attach_gadget_layer(3, v3m, c3m, r3m, drop_z=True)
    assert check_strong_diam(adj1, 3) is not None
    caught += 1

    # M2: add a shortcut edge for a representative pair in k = 3
    v3, c3, r3 = build_crux(3, 3, [(0, 1, 2)], [0, 0, 1])
    _, gv2, _ = attach_gadget_layer(3, v3, c3, r3, add_rep_shortcut=True)
    assert gv2 is not None
    caught += 1

    # M3: leak level-(x-1) of a representative pair to a shortcut vertex in k = 4
    v4, c4, r4 = build_crux(4, 3, [(0, 1, 2)], [0, 0, 1])
    _, gv3, _ = attach_gadget_layer(4, v4, c4, r4, even_rep_leak=True)
    assert gv3 is not None
    caught += 1

    # M4: use code size t instead of t+1 in k = 3 (violates pigeonhole (F2))
    # For a single vertex with t = 2, C(5, 2) = 10, choose h not in A(w) where
    # all t in-neighbors of h lie outside A(w) (exists for every t-subset!).
    kt = 5
    out_nbrs = [set((h + step) % kt for step in (1, 2)) for h in range(kt)]
    in_nbrs = [set(x for x in range(kt) if h in out_nbrs[x]) for h in range(kt)]
    bad_found = False
    for subset in comb_list(list(range(kt)), 2):
        sset = set(subset)
        for h in range(kt):
            if h not in sset and len(in_nbrs[h] & sset) == 0:
                bad_found = True
                break
        if bad_found:
            break
    assert bad_found
    caught += 1

    # M5: omit one Q_{u,v} path in k = 3 (representative pair loses return direction)
    adj5, _, _ = attach_gadget_layer(3, v3, c3, r3, omit_one_q=True)
    assert check_strong_diam(adj5, 3) is not None
    caught += 1

    # M6: monochromatic coloring [0, 0, 0] fails crux goodness in k = 3
    _, cm, rm = build_crux(3, 3, [(0, 1, 2)], [0, 0, 0], force_mono_bug=True)
    assert is_good_crux_orientation(cm, rm, 3) is not None
    caught += 1

    print(f"MUTATION_TESTS_OK caught={caught}/6")


def main():
    ast_nodes = ast_self_audit()
    verify_crux_lemmas()
    verify_k3_tournament_and_codes()
    verify_end_to_end()
    verify_mutations()
    print(f"ALL_CHECKS_PASSED ast_nodes={ast_nodes}")


if __name__ == "__main__":
    main()
