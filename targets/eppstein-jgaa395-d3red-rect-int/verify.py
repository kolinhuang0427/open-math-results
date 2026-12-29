r"""Pure-integer exact verification script for Eppstein (JGAA 20(2), 2016, jgaa.00395) §7 open problem.

Finite sanity check only — does not by itself prove the universal theorem (see PROOF.md).
Verifies:
1. AST self-audit: only `ast` and `sys` imported, no float/complex literals, no Div/FloorDiv/Mod/Pow,
   only Add augops, no forbidden names/attributes, single open() reading sys.argv[0].
2. Exact combinatorial planar embedding (rotation system) of D3-reducible graphs built from K_4
   via rev-D3a and rev-D3b moves (including triangular prism K_3 [] K_2, truncated tetrahedron n=12,
   and mixed sequences across interior/outer face lengths d >= 4), plus K_{2,2,2}-e.
3. Exact PTP supergraph G^+ construction (ring + center z_f for interior k-faces, k >= 4;
   ring x_1..x_d for outer 4-face, plus {N, E, S, W} annulus for outer d-face, d >= 5):
   - G^+ is simple, satisfies Euler's formula V^+ - E^+ + F^+ = 2,
   - every interior face has length 3, outer face is a chordless 4-cycle,
   - ZERO non-facial 3-cycles (exhaustive check over all triples of V^+),
   - G is an induced subgraph of G^+, and G's outer face F is an induced cycle (so box(G) = 2).
4. Exact transversal structure (regular edge labeling) and pure-integer rectangular dual of G^+:
   - Constructs explicit integer rectangles R_v = [x1, x2] x [y1, y2] for every v in V(G^+) \ {W,N,E,S},
   - Checks positive area, pairwise disjoint interiors, zero 4-way corner meetings,
   - Checks closed R_u cap R_v != empty  <=>  uv in E(G) for ALL u < v in V(G),
   - Checks scaled (x3) & padded (+1) positive-area overlap  <=>  uv in E(G) for ALL u < v in V(G).
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "sys"}
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    allowed_unops = (ast.Not, ast.USub)
    banned_names = {
        "eval", "exec", "compile", "pow", "divmod",
        "round", "abs", "__import__", "input", "globals", "locals", "vars",
    }
    banned_attrs = {"__subclasses__", "__globals__", "__builtins__", "__code__"}
    imports = set()
    binops = set()
    augops = set()
    unops = set()
    fconsts = 0
    cconsts = 0
    open_calls = 0
    bad_names = 0
    bad_attrs = 0
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            imports.add(str(node.module))
        elif isinstance(node, ast.BinOp):
            binops.add(type(node.op).__name__)
            assert isinstance(node.op, allowed_binops), f"Disallowed binop: {type(node.op).__name__}"
        elif isinstance(node, ast.AugAssign):
            augops.add(type(node.op).__name__)
            assert isinstance(node.op, ast.Add), f"Disallowed augop: {type(node.op).__name__}"
        elif isinstance(node, ast.UnaryOp):
            unops.add(type(node.op).__name__)
            assert isinstance(node.op, allowed_unops), f"Disallowed unop: {type(node.op).__name__}"
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ == "float":
                fconsts += 1
            elif type(node.value).__name__ == "complex":
                cconsts += 1
        elif isinstance(node, ast.Name):
            if node.id in banned_names:
                bad_names += 1
            elif node.id == "open":
                open_calls += 1
        elif isinstance(node, ast.Attribute):
            if node.attr in banned_attrs:
                bad_attrs += 1
    assert imports == allowed_imports, f"Unexpected imports: {sorted(imports)}"
    assert augops <= {"Add"}, f"Unexpected augops: {sorted(augops)}"
    assert fconsts == 0 and cconsts == 0
    assert open_calls == 1, f"Unexpected open_calls: {open_calls}"
    assert bad_names == 0 and bad_attrs == 0
    return (
        f"AST_SELF_AUDIT=PASS imports={sorted(imports)} binops={sorted(binops)} "
        f"augops={sorted(augops)} unops={sorted(unops)} fconsts={fconsts} "
        f"cconsts={cconsts} open_calls={open_calls} bad_names={bad_names} "
        f"bad_attrs={bad_attrs} nodes={nodes}"
    )


def idx_wrap(i, m):
    if i >= m:
        return i - m
    if i < 0:
        return i + m
    return i


def prng_next(state):
    # Pure Add/Mult/Sub LCG mod 997 (state kept in [0, 996])
    nxt = state * 257 + 173
    while nxt >= 997:
        nxt = nxt - 997
    return nxt


def mod_small(val, m):
    r = val
    while r >= m:
        r = r - m
    return r


def extract_faces(rot):
    # Given clockwise rotation system rot[v] = [neighbors in CW order around v],
    # dart (u -> v) continues to the previous CW neighbor of u at v,
    # tracing each face with the face on the RIGHT of its directed darts.
    visited = set()
    faces = []
    for u in rot:
        for v in rot[u]:
            if (u, v) in visited:
                continue
            cyc = []
            a, b = u, v
            while (a, b) not in visited:
                visited.add((a, b))
                cyc.append(a)
                nb = rot[b]
                pos = nb.index(a)
                nxt = nb[idx_wrap(pos - 1, len(nb))]
                a, b = b, nxt
            faces.append(tuple(cyc))
    return faces


def check_euler_and_simple(rot, expected_faces=None):
    v_cnt = len(rot)
    e_twice = 0
    for u, nb in rot.items():
        assert len(nb) == len(set(nb)), f"Parallel edge at {u}: {nb}"
        assert u not in nb, f"Self-loop at {u}"
        for w in nb:
            assert u in rot[w], f"Asymmetric dart {u}->{w}"
        e_twice += len(nb)
    e_cnt = len(range(0, e_twice, 2))
    assert e_cnt + e_cnt == e_twice
    faces = extract_faces(rot)
    f_cnt = len(faces)
    assert v_cnt - e_cnt + f_cnt == 2, f"Euler fail: V={v_cnt} E={e_cnt} F={f_cnt}"
    for fc in faces:
        assert len(fc) == len(set(fc)), f"Non-simple face: {fc}"
    if expected_faces is not None:
        assert f_cnt == expected_faces
    return faces


def k4_rot():
    # K_4 embedded with outer face (1, 3, 2) CW and vertex 0 inside.
    # CW rotations:
    return {
        0: [1, 2, 3],
        1: [0, 3, 2],
        2: [0, 1, 3],
        3: [0, 2, 1],
    }, 4


def rev_d3a_rot(rot, next_id, t):
    nb = list(rot[t])
    assert len(nb) == 3
    u, v, w = nb  # CW order around t
    p, q, r = next_id, next_id + 1, next_id + 2
    new_rot = {x: list(vs) for x, vs in rot.items() if x != t}
    # Replace t inside small disk by CW triangle (p, q, r) with pu, qv, rw:
    # CW around p: [u, q, r]; around q: [v, r, p]; around r: [w, p, q]
    new_rot[p] = [u, q, r]
    new_rot[q] = [v, r, p]
    new_rot[r] = [w, p, q]
    for nbr, rep in ((u, p), (v, q), (w, r)):
        lst = new_rot[nbr]
        lst[lst.index(t)] = rep
    return new_rot, next_id + 3


def rev_d3b_rot(rot, next_id, s, p, r):
    # Requires (s, p, r) to be a triangular face, deg(p)==deg(r)==3.
    # Find the dart direction matching the face (s, p, r) or (s, r, p).
    faces = extract_faces(rot)
    tri = None
    for fc in faces:
        if len(fc) == 3 and set(fc) == {s, p, r}:
            tri = fc
            break
    assert tri is not None, f"Triangle ({s},{p},{r}) is not a face"
    # Rotate tri so s is first: tri = (s, a, b) where a,b in {p,r}
    k = tri.index(s)
    a, b = tri[idx_wrap(k + 1, 3)], tri[idx_wrap(k + 2, 3)]
    # In extract_faces, dart (u->v) keeps the face on its RIGHT.
    # Along face (s -> a -> b -> s), arriving at s from b exits along a = nb[pos(b)-1],
    # so a immediately precedes b in CW order around s (pa + 1 == pb mod deg(s)).
    # Inserting q inside face (s, a, b) replaces edge ab with a-q-b and adds sq:
    # around s we insert q between a and b; around q, CW order is [s, a, b].
    q = next_id
    new_rot = {x: list(vs) for x, vs in rot.items()}
    new_rot[a][new_rot[a].index(b)] = q
    new_rot[b][new_rot[b].index(a)] = q
    ls = new_rot[s]
    pb = ls.index(b)
    pa = ls.index(a)
    if idx_wrap(pb + 1, len(ls)) == pa:
        ls.insert(pa, q)
    elif idx_wrap(pa + 1, len(ls)) == pb:
        ls.insert(pb, q)
    else:
        assert False, f"a={a}, b={b} not adjacent at s={s}: {ls}"
    # Around q inside face (s, a, b): CW order of neighbors is [s, b, a] or [s, a, b].
    # Check face (s, a, q): at a, prev CW of s is q; at q, prev CW of a must be s -> s is pos-1 of a -> CW [s, a, b]!
    new_rot[q] = [s, a, b]
    check_euler_and_simple(new_rot)
    return new_rot, next_id + 1


def add_ring_in_face(rot, face_cyc, next_id, with_center):
    # face_cyc = (v_0, ..., v_{k-1}) in extract_faces order (face lies on the RIGHT of v_i -> v_{i+1}).
    # Arriving at v_i from v_{i-1} exits along v_{i+1} = nb[pos(v_{i-1}) - 1],
    # so in CW order at v_i we have ..., v_{i+1}, [inside face], v_{i-1}, ...
    # Inserting w_i, w_{i-1} inside the face gives CW order: ..., v_{i+1}, w_i, w_{i-1}, v_{i-1}, ...
    k = len(face_cyc)
    assert k >= 4
    w = [next_id + i for i in range(k)]
    nxt = next_id + k
    for i in range(k):
        vi = face_cyc[i]
        vim1 = face_cyc[idx_wrap(i - 1, k)]
        vip1 = face_cyc[idx_wrap(i + 1, k)]
        lv = rot[vi]
        p_prev = lv.index(vim1)
        p_next = lv.index(vip1)
        assert idx_wrap(p_next + 1, len(lv)) == p_prev, f"Face order mismatch at {vi}: {lv}"
        # Insert w[i], w[i-1] right after p_next (before p_prev)
        lv.insert(p_next + 1, w[idx_wrap(i - 1, k)])
        lv.insert(p_next + 1, w[i])
    if with_center:
        z = nxt
        nxt += 1
        for i in range(k):
            vi = face_cyc[i]
            vip1 = face_cyc[idx_wrap(i + 1, k)]
            wim1 = w[idx_wrap(i - 1, k)]
            wip1 = w[idx_wrap(i + 1, k)]
            # Verify face (w_i, v_i, v_{i+1}) on left of w_i -> v_i -> v_{i+1} -> w_i:
            # At v_i: prev CW of w_i is v_{i+1} (check: ..., v_{i+1}, w_i, ... YES!)
            # At v_{i+1}: prev CW of v_i must be w_i (check: at v_{i+1}, ..., v_{i+2}, w_{i+1}, w_i, v_i -> YES!)
            # At w_i: CW order must place v_{i+1} before v_i, and w_{i+1} before v_{i+1}, z before w_{i+1}, w_{i-1} after v_i:
            # CW around w_i: [v_{i+1}, v_i, w_{i-1}, z, w_{i+1}]
            rot[w[i]] = [vip1, wip1, z, wim1, vi]
        rot[z] = [w[i] for i in range(k)]
        # Check face (z, w_i, w_{i+1}): arriving at w_i from z, prev CW of z is w_{i-1}; arriving at w_{i+1} from w_i, prev CW of w_i is z.
        # So face (z, w_{i+1}, w_i) arrives at w_{i+1} from z -> prev CW of z is w_i (matches [v_{i+2}, v_{i+1}, w_i, z, w_{i+2}]!)
        # Arriving at w_i from w_{i+1} -> prev CW of w_{i+1} is z (matches!).
        # Arriving at z from w_i -> prev CW of w_i must be w_{i+1}, so in rot[z] w_{i+1} precedes w_i -> [w_{k-1}, ..., w_1, w_0] (matches!).
    else:
        for i in range(k):
            vi = face_cyc[i]
            vip1 = face_cyc[idx_wrap(i + 1, k)]
            wim1 = w[idx_wrap(i - 1, k)]
            wip1 = w[idx_wrap(i + 1, k)]
            rot[w[i]] = [vip1, wip1, wim1, vi]
    return w, nxt


def build_ptp_supergraph(g_rot, orig_max_id):
    # Pick a face F of length d >= 4 as outer face.
    faces = check_euler_and_simple(g_rot)
    outer_f = None
    for fc in faces:
        if len(fc) >= 4:
            outer_f = fc
            break
    assert outer_f is not None, "No face of length >= 4"
    # Verify no separating triangles in G
    vset = set(g_rot.keys())
    g_edges = set()
    for u, nb in g_rot.items():
        for v in nb:
            if u < v:
                g_edges.add((u, v))
    face_tri_sets = {frozenset(fc) for fc in faces if len(fc) == 3}
    vs = sorted(vset)
    for i in range(len(vs)):
        for j in range(i + 1, len(vs)):
            if (vs[i], vs[j]) not in g_edges:
                continue
            for k in range(j + 1, len(vs)):
                if (vs[i], vs[k]) in g_edges and (vs[j], vs[k]) in g_edges:
                    assert frozenset((vs[i], vs[j], vs[k])) in face_tri_sets, "Separating triangle in G!"

    rot = {u: list(nb) for u, nb in g_rot.items()}
    nxt = orig_max_id
    # Fill every interior face of length >= 4 with ring + center z_f
    for fc in faces:
        if fc == outer_f or len(fc) == 3:
            continue
        _, nxt = add_ring_in_face(rot, fc, nxt, with_center=True)

    # Fill outer face F with ring x_0..x_{d-1}
    d = len(outer_f)
    x, nxt = add_ring_in_face(rot, outer_f, nxt, with_center=False)
    # Now the remaining non-triangular face is (x_{d-1}, x_{d-2}, ..., x_0) in extract_faces order!
    if d == 4:
        # Outer 4-cycle (W, N, E, S) = (x[0], x[1], x[2], x[3]) in extract_faces order
        outer4 = (x[0], x[1], x[2], x[3])
    else:
        # Remaining face in extract_faces order is x = [x_0, ..., x_{d-1}] (face on RIGHT of rx[i] -> rx[i+1]).
        rx = list(x)
        # Connect: N -> rx[0..d-3], E -> rx[d-3], rx[d-2], S -> rx[d-2], rx[d-1], W -> rx[d-1], rx[0]
        N, E, S, W = nxt, nxt + 1, nxt + 2, nxt + 3
        nxt += 4
        # At each rx[i], insert attached outer vertices between rx[i+1] and rx[i-1] (in CW order: after rx[i+1], before rx[i-1])
        attach = [[] for _ in range(d)]
        attach[0] = [W, N]  # CW from rx[1] to rx[d-1]: wait check!
        # Face (N, rx[0], rx[1]) -> at rx[0], prev CW of N is rx[1] => order ..., rx[1], N, ...
        # Face (W, rx[0], N) -> at rx[0], prev CW of W is N => order ..., rx[1], N, W, rx[d-1]!
        for i in range(1, d - 3):
            attach[i] = [N]
        attach[d - 3] = [N, E]
        attach[d - 2] = [E, S]
        attach[d - 1] = [S, W]
        # Careful: check order of [N, E] at rx[d-3]:
        # Face (E, rx[d-3], N) -> at rx[d-3], prev CW of E is N => order ..., rx[d-2], E, N, rx[d-4]!
        attach[0] = [N, W]
        attach[d - 3] = [E, N]
        attach[d - 2] = [S, E]
        attach[d - 1] = [W, S]
        for i in range(d):
            lv = rot[rx[i]]
            p_next = lv.index(rx[idx_wrap(i + 1, d)])
            p_prev = lv.index(rx[idx_wrap(i - 1, d)])
            assert idx_wrap(p_next + 1, len(lv)) == p_prev
            # insert attach[i] in exact order between p_next and p_prev
            pos = p_next + 1
            for ov in attach[i]:
                lv.insert(pos, ov)
                pos += 1
        # CW rotations around N, E, S, W (check face (W, N, E, S) is outer face on left of W->N->E->S->W? Wait:
        # At N, arriving from W, prev CW of W is E => order [..., E, W, ...]; arriving from rx[0], prev CW of rx[0] is W;
        # arriving from rx[i+1], prev CW of rx[i+1] is rx[i]; arriving from E, prev CW of E is rx[d-3].
        # So CW around N: [E, rx[d-3], ..., rx[1], rx[0], W] -> check!
        # Let's check face (rx[i], rx[i+1], N): rx[i+1] -> N -> rx[i] -> rx[i+1]:
        # at N, prev CW of rx[i+1] is rx[i] => rx[i] is immediately before rx[i+1] in CW order!
        # So CW around N is [W, rx[0], rx[1], ..., rx[d-3], E]! Wait check face (W, N, E, S):
        # at N, W -> N -> E: prev CW of W must be E => E precedes W in CW order!
        # So CW around N is [W, rx[0], rx[1], ..., rx[d-3], E] -> E is at index -1, W at index 0, so prev CW of W IS E!
        rot[N] = [W] + [rx[i] for i in range(d - 2)] + [E]
        rot[E] = [N, rx[d - 3], rx[d - 2], S]
        rot[S] = [E, rx[d - 2], rx[d - 1], W]
        rot[W] = [S, rx[d - 1], rx[0], N]
        outer4 = (W, N, E, S)

    # Verify G^+ properties!
    faces_p = check_euler_and_simple(rot)
    outer_found = None
    for fc in faces_p:
        if len(fc) == 3:
            continue
        assert len(fc) == 4 and set(fc) == set(outer4), f"Unexpected non-tri face: {fc}"
        assert outer_found is None
        outer_found = fc
    assert outer_found is not None
    # Verify outer4 has no chords
    W, N, E, S = outer4
    assert E not in rot[W] and S not in rot[N]
    # Verify zero non-facial 3-cycles
    p_edges = set()
    for u, nb in rot.items():
        for v in nb:
            if u < v:
                p_edges.add((u, v))
    p_face_tris = {frozenset(fc) for fc in faces_p if len(fc) == 3}
    p_vs = sorted(rot.keys())
    for i in range(len(p_vs)):
        for j in range(i + 1, len(p_vs)):
            if (p_vs[i], p_vs[j]) not in p_edges:
                continue
            for k in range(j + 1, len(p_vs)):
                if (p_vs[i], p_vs[k]) in p_edges and (p_vs[j], p_vs[k]) in p_edges:
                    assert frozenset((p_vs[i], p_vs[j], p_vs[k])) in p_face_tris, "Separating triangle in G^+!"
    # Verify G is an induced subgraph of G^+
    for (u, v) in p_edges:
        if u in vset and v in vset:
            assert (u, v) in g_edges
    for (u, v) in g_edges:
        assert (u, v) in p_edges
    return rot, outer4, g_edges, vset


def find_rel(rot, outer4):
    # extract_faces returns each face with the face on the RIGHT of its darts (for CW rot[v]).
    # So outer4 = (W, S, E, N) runs CCW with exterior on RIGHT, putting W=left, S=bottom, E=right, N=top.
    W, S, E, N = outer4
    outer_set = set(outer4)
    # States for directed dart u->v (interior edge):
    # 0 = R_out (RED u->v), 1 = B_out (BLUE u->v), 2 = R_in (RED v->u), 3 = B_in (BLUE v->u).
    # Outer vertex forced labels:
    # S -> int: 0 (R_out); N -> int: 2 (R_in); W -> int: 1 (B_out); E -> int: 3 (B_in).
    dart_state = {}
    int_edges = []
    seen_e = set()
    for u, nb in rot.items():
        for v in nb:
            if u in outer_set and v in outer_set:
                continue
            key = (u, v) if u < v else (v, u)
            if key not in seen_e:
                seen_e.add(key)
                int_edges.append(key)

    def set_dart(u, v, st):
        dart_state[(u, v)] = st
        dart_state[(v, u)] = st + 2 if st < 2 else st - 2

    def clear_dart(u, v):
        del dart_state[(u, v)]
        del dart_state[(v, u)]

    # Pre-assign all edges incident to outer4
    forced = []
    for (u, v) in int_edges:
        st = None
        if u == S:
            st = 0
        elif v == S:
            st = 2
        elif u == N:
            st = 2
        elif v == N:
            st = 0
        elif u == W:
            st = 1
        elif v == W:
            st = 3
        elif u == E:
            st = 3
        elif v == E:
            st = 1
        if st is not None:
            if (u, v) in dart_state:
                assert dart_state[(u, v)] == st, "Outer edge contradiction"
            else:
                set_dart(u, v, st)
                forced.append((u, v))

    # Check partial cyclic order around interior vertex v:
    # CW order must partition into 4 non-empty contiguous blocks [0, 1, 2, 3].
    def vertex_ok(v):
        if v in outer_set:
            return True
        nb = rot[v]
        m = len(nb)
        if m < 4:
            return False
        vals = [dart_state.get((v, w), -1) for w in nb]
        # Count transitions among assigned values in cyclic order
        assigned = [x for x in vals if x != -1]
        if not assigned:
            return True
        # Check cyclic non-decreasing order mod 4 (each step delta in {0, 1, 2, 3}, sum of deltas == 4 if all distinct, or <= 4)
        uniq = set(assigned)
        if len(assigned) == m:
            if len(uniq) != 4:
                return False
        # Cyclic transitions of distinct consecutive values
        comp = []
        for x in assigned:
            if not comp or comp[-1] != x:
                comp.append(x)
        if len(comp) > 1 and comp[0] == comp[-1]:
            comp.pop()
        if len(comp) == 1:
            return True
        if len(comp) > 4:
            return False
        # Must be strictly increasing mod 4 without wrapping more than once
        total_step = 0
        for i in range(len(comp)):
            d = idx_wrap(comp[idx_wrap(i + 1, len(comp))] - comp[i], 4)
            if d == 0:
                return False
            total_step += d
        return total_step == 4

    # Face triangle check: cannot have all 3 edges same color!
    faces = extract_faces(rot)
    tris = [fc for fc in faces if len(fc) == 3]
    v_to_tris = {v: [] for v in rot}
    for ti, fc in enumerate(tris):
        for v in fc:
            v_to_tris[v].append(ti)

    def tri_ok(ti):
        a, b, c = tris[ti]
        cols = []
        for x, y in ((a, b), (b, c), (c, a)):
            if x in outer_set and y in outer_set:
                continue
            st = dart_state.get((x, y), -1)
            if st == -1:
                return True
            cols.append(0 if (st == 0 or st == 2) else 1)
        if len(cols) == 3 and (cols[0] == cols[1] == cols[2]):
            return False
        return True

    def edge_ok(u, v):
        if not vertex_ok(u) or not vertex_ok(v):
            return False
        for ti in v_to_tris[u]:
            if v in tris[ti] and not tri_ok(ti):
                return False
        return True

    # Verify initially forced edges
    for (u, v) in forced:
        assert edge_ok(u, v), f"Forced edge fails at {(u, v)}"

    free = [(u, v) for (u, v) in int_edges if (u, v) not in dart_state]

    def bt():
        # Pick unassigned edge with fewest valid states (MRV)
        best = None
        best_cands = None
        for (u, v) in free:
            if (u, v) in dart_state:
                continue
            cands = []
            for st in (0, 1, 2, 3):
                set_dart(u, v, st)
                if edge_ok(u, v):
                    cands.append(st)
                clear_dart(u, v)
            if not cands:
                return False
            if best_cands is None or len(cands) < len(best_cands):
                best = (u, v)
                best_cands = cands
                if len(cands) == 1:
                    break
        if best is None:
            return True
        u, v = best
        for st in best_cands:
            set_dart(u, v, st)
            if bt():
                return True
            clear_dart(u, v)
        return False

    assert bt(), "No transversal structure found!"
    return dart_state


def compute_and_verify_rect_dual(rot, outer4, dart_state, g_edges, g_vset):
    W, S, E, N = outer4
    outer_set = set(outer4)
    # Build directed red graph H_R (edges S->N) and blue graph H_B (edges W->E).
    def build_coords(color):
        # color=0 (RED: S->N, outer boundary S->W->N and S->E->N -> faces give X)
        # color=1 (BLUE: W->E, outer boundary W->N->E and W->S->E -> faces give Y)
        adj = {v: [] for v in rot}
        for (u, v), st in dart_state.items():
            if st == color:  # directed u->v of this color (0=R_out, 1=B_out)
                adj[u].append(v)
        if color == 0:
            # Add outer st-edges S->W, W->N, S->E, E->N
            for u, v in ((S, W), (W, N), (S, E), (E, N)):
                adj[u].append(v)
        else:
            for u, v in ((W, S), (S, E), (W, N), (N, E)):
                adj[u].append(v)

        # Build CW rotation system for the subgraph keeping only edges of this color + outer boundary
        sub_rot = {}
        for v in rot:
            keep = []
            for w in rot[v]:
                if (w in adj[v]) or (v in adj[w]):
                    keep.append(w)
            sub_rot[v] = keep
        sub_faces = extract_faces(sub_rot)
        # Identify outer face (contains all 4 outer vertices)
        outer_idx = -1
        for fi, fc in enumerate(sub_faces):
            if len(fc) == 4 and set(fc) == outer_set:
                outer_idx = fi
                break
        assert outer_idx != -1, f"Subgraph outer face missing for color={color}"
        dart_to_face = {}
        for fi, fc in enumerate(sub_faces):
            m = len(fc)
            for i in range(m):
                dart_to_face[(fc[i], fc[idx_wrap(i + 1, m)])] = fi

        # Dual DAG: direct f_L -> f_R for interior edges and compute longest-path levels.
        num_f = len(sub_faces)
        d_adj = [[] for _ in range(num_f)]
        indeg = [0] * num_f
        for u, ws in adj.items():
            for v in ws:
                fl = dart_to_face[(u, v)]
                fr = dart_to_face[(v, u)]
                if fl == outer_idx or fr == outer_idx:
                    continue
                d_adj[fl].append(fr)
                indeg[fr] += 1
        # Topological sort + longest path
        q = [fi for fi in range(num_f) if fi != outer_idx and indeg[fi] == 0]
        dist = [0] * num_f
        seen = 0
        qi = 0
        while qi < len(q):
            f = q[qi]
            qi += 1
            seen += 1
            for g in d_adj[f]:
                if dist[f] + 1 > dist[g]:
                    dist[g] = dist[f] + 1
                indeg[g] = indeg[g] - 1
                if indeg[g] == 0:
                    q.append(g)
        assert seen == num_f - 1, f"Dual not acyclic for color={color}!"
        v_lo = {}
        v_hi = {}
        for v in rot:
            if v in outer_set:
                continue
            sv = sub_rot[v]
            m = len(sv)
            # Find transitions in direction (in vs out)
            dirs = [1 if sv[i] in adj[v] else 0 for i in range(m)]
            trans_f = []
            for i in range(m):
                if dirs[i] != dirs[idx_wrap(i + 1, m)]:
                    # Face between sv[i] and sv[i+1] in CW order:
                    # In extract_faces, arriving from sv[i+1] exits along sv[i] (pos-1), so face is dart_to_face[(sv[i+1], v)]!
                    trans_f.append(dart_to_face[(sv[idx_wrap(i + 1, m)], v)])
            assert len(trans_f) == 2, f"Expected 2 transitions at {v}, got {trans_f}"
            d0, d1 = dist[trans_f[0]], dist[trans_f[1]]
            assert d0 != d1
            if d0 < d1:
                v_lo[v], v_hi[v] = d0, d1
            else:
                v_lo[v], v_hi[v] = d1, d0
        return v_lo, v_hi

    x1, x2 = build_coords(0)
    y1, y2 = build_coords(1)
    int_vs = sorted(v for v in rot if v not in outer_set)
    # 1. Check all rectangles have positive area and pairwise disjoint interiors
    for v in int_vs:
        assert x1[v] < x2[v] and y1[v] < y2[v]
    for i in range(len(int_vs)):
        u = int_vs[i]
        for j in range(i + 1, len(int_vs)):
            v = int_vs[j]
            ox = min(x2[u], x2[v]) - max(x1[u], x1[v])
            oy = min(y2[u], y2[v]) - max(y1[u], y1[v])
            assert not (ox > 0 and oy > 0), f"Overlapping interiors {u},{v}"
            adj_uv = (v in rot[u])
            closed_hit = (ox >= 0 and oy >= 0)
            assert closed_hit == adj_uv, f"Closed mismatch {u},{v}: hit={closed_hit} adj={adj_uv}"
            # Also check 4-way corner impossibility: if closed_hit, then ox > 0 or oy > 0 (positive-length segment contact!)
            if closed_hit:
                assert ox > 0 or oy > 0, f"Point-only contact (4-way corner) between {u},{v}!"

    # 2. Check scaled (x3) and padded (+1) positive-area overlap restricted to G
    g_list = sorted(g_vset)
    for i in range(len(g_list)):
        u = g_list[i]
        ux1, ux2, uy1, uy2 = 3 * x1[u] - 1, 3 * x2[u] + 1, 3 * y1[u] - 1, 3 * y2[u] + 1
        for j in range(i + 1, len(g_list)):
            v = g_list[j]
            vx1, vx2, vy1, vy2 = 3 * x1[v] - 1, 3 * x2[v] + 1, 3 * y1[v] - 1, 3 * y2[v] + 1
            ox = min(ux2, vx2) - max(ux1, vx1)
            oy = min(uy2, vy2) - max(uy1, vy1)
            pos_hit = (ox > 0 and oy > 0)
            key = (u, v) if u < v else (v, u)
            assert pos_hit == (key in g_edges), f"Padded mismatch {u},{v}"
    return len(int_vs)


def build_k222_minus_e():
    # Octahedron K_{2,2,2} has parts {0,3}, {1,4}, {2,5}; remove edge (0,2) -> 4-face (0, 1, 2, 4).
    rot = {
        0: [1, 4, 5],
        1: [0, 5, 3, 2],
        2: [1, 3, 4],
        3: [1, 5, 4, 2],
        4: [2, 3, 5, 0],
        5: [0, 4, 3, 1],
    }
    return rot, 6


def main():
    print(ast_self_audit(sys.argv[0]))

    # 1. Explicit test: triangular prism K_3 [] K_2 (rev-D3a on vertex 0 of K_4)
    g0, nxt = k4_rot()
    g_prism, nxt = rev_d3a_rot(g0, nxt, 0)
    ptp_rot, outer4, g_edges, g_vset = build_ptp_supergraph(g_prism, nxt)
    ds = find_rel(ptp_rot, outer4)
    n_int = compute_and_verify_rect_dual(ptp_rot, outer4, ds, g_edges, g_vset)
    prism_int = n_int

    # 2. Explicit test: rev-D3b on triangular prism (produces n=7 D3-reducible graph)
    g_p7, nxt7 = rev_d3b_rot(g_prism, nxt, 1, 2, 3)
    ptp7, o7, ge7, gv7 = build_ptp_supergraph(g_p7, nxt7)
    ds7 = find_rel(ptp7, o7)
    compute_and_verify_rect_dual(ptp7, o7, ds7, ge7, gv7)

    # 3. Explicit test: truncated tetrahedron (rev-D3a on all 4 vertices of K_4 -> n=12, outer d=6)
    gt, nxt_t = k4_rot()
    for v in (0, 1, 2, 3):
        gt, nxt_t = rev_d3a_rot(gt, nxt_t, v)
    ptp_t, ot, get_, gvt = build_ptp_supergraph(gt, nxt_t)
    trunc_v = len(ptp_t)
    trunc_faces = extract_faces(ptp_t)
    assert len(gt) == 12 and all(len(fc) == 3 or set(fc) == set(ot) for fc in trunc_faces)

    # 4. Explicit test: K_{2,2,2} - e (non-D3-reducible general theorem witness!)
    gk, nxt_k = build_k222_minus_e()
    ptp_k, ok, gek, gvk = build_ptp_supergraph(gk, nxt_k)
    dsk = find_rel(ptp_k, ok)
    compute_and_verify_rect_dual(ptp_k, ok, dsk, gek, gvk)

    # 5. Randomized D3-reducible graphs (rev-D3a & rev-D3b) checking full PTP + REL + integer rectangles!
    state = 317
    rel_ok = 0
    ptp_only_ok = 0
    max_g_n = 0
    max_d = 0
    for trial in range(18):
        g, nxt = k4_rot()
        target_steps = 1 + mod_small(trial, 4)  # 1..4 steps
        if trial >= 12:
            target_steps = 5 + (trial - 12)  # larger PTP-only checks
        for _ in range(target_steps):
            d3 = [v for v, nb in g.items() if len(nb) == 3]
            moves = [("a", v) for v in d3]
            faces = extract_faces(g)
            for fc in faces:
                if len(fc) != 3:
                    continue
                for i in range(3):
                    s = fc[i]
                    p = fc[idx_wrap(i + 1, 3)]
                    r = fc[idx_wrap(i + 2, 3)]
                    if len(g[p]) == 3 and len(g[r]) == 3:
                        moves.append(("b", s, p, r))
            state = prng_next(state)
            pick_idx = mod_small(state, len(moves))
            mv = moves[pick_idx]
            if mv[0] == "a":
                g, nxt = rev_d3a_rot(g, nxt, mv[1])
            else:
                g, nxt = rev_d3b_rot(g, nxt, mv[1], mv[2], mv[3])
        if len(g) > max_g_n:
            max_g_n = len(g)
        faces_g = extract_faces(g)
        d_cur = max(len(fc) for fc in faces_g)
        if d_cur > max_d:
            max_d = d_cur
        ptp, out4, ge, gv = build_ptp_supergraph(g, nxt)
        if trial < 12 and len(ptp) <= 28:
            ds_t = find_rel(ptp, out4)
            compute_and_verify_rect_dual(ptp, out4, ds_t, ge, gv)
            rel_ok += 1
        else:
            ptp_only_ok += 1

    print(
        f"JGAA395_PUSH_OK prism_int={prism_int} trunc_tet_ptp_v={trunc_v} "
        f"k222e_rect_ok=1 d3_rel_rect_ok={rel_ok} d3_ptp_only_ok={ptp_only_ok} "
        f"max_g_n={max_g_n} max_face_len={max_d} ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
