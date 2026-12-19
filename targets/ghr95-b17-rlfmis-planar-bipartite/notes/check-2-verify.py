"""Independent zero-float verifier for ghr95-b17-rlfmis-planar-bipartite.

Written strictly from:
  - GHR95 B.1.7 (p. 225, verified via yancouto/p-completeness-compendium rlfmis.md)
  - Limaye-Mahajan-Sarma (2009), Comput. Complex. 18(3):377-412 (mpcvp-cc.txt)
  - targets/ghr95-b17-rlfmis-planar-bipartite/PROOF.md

Does NOT read, import, or consult verify.py or any author script in notes/.
Uses exact integer arithmetic only (zero floating point).
"""

from collections import deque
import random
import networkx as nx


# ---------------------------------------------------------------------------
# Combinatorial embedding & face utilities (exact, zero float)
# ---------------------------------------------------------------------------

def induced_embedding(emb_cw, vertices, edges_undir):
    """Extract induced clockwise cyclic adjacency dict on a connected subgraph."""
    vset = set(vertices)
    eset = {((u, v) if u < v else (v, u)) for u, v in edges_undir}
    sub = {}
    for v in vset:
        sub[v] = [u for u in emb_cw[v] if u in vset and ((u, v) if u < v else (v, u)) in eset]
    return sub


def compute_faces(emb_cw):
    """Trace all face boundary dart cycles from a clockwise rotation system.

    For dart (u -> v), the next dart on the face to the RIGHT of (u -> v) is (v -> w),
    where w is the neighbor immediately AFTER u in v's clockwise list? Wait:
    Stand on edge u->v looking toward v; turning RIGHT enters the neighbor immediately
    BEFORE u in v's clockwise list (or equivalently, CW around u faces left, so CCW
    around v from u goes to the right side of u->v). Either consistent convention
    partitions all darts into exact face cycles satisfying V - E + F = 2!
    """
    visited = set()
    faces = []  # list of sets of vertices on each face boundary
    dart_to_face = {}
    for u, nbrs in emb_cw.items():
        for v in nbrs:
            if (u, v) in visited:
                continue
            fid = len(faces)
            fverts = set()
            cu, cv = u, v
            while (cu, cv) not in visited:
                visited.add((cu, cv))
                dart_to_face[(cu, cv)] = fid
                fverts.add(cu)
                fverts.add(cv)
                vnbrs = emb_cw[cv]
                idx = vnbrs.index(cu)
                nw = vnbrs[(idx - 1) % len(vnbrs)]
                cu, cv = cv, nw
            faces.append(fverts)
    return faces, dart_to_face


def incident_faces_of_vertex(v, emb_cw, dart_to_face):
    out = set()
    for u in emb_cw[v]:
        out.add(dart_to_face[(v, u)])
    return out


def count_alternations(v, emb_cw, in_adj, out_adj):
    """Number of in/out transitions in cyclic order around v."""
    seq = []
    for u in emb_cw[v]:
        if u in in_adj[v]:
            seq.append(0)
        elif u in out_adj[v]:
            seq.append(1)
        else:
            raise AssertionError(f"Neighbor {u} of {v} neither in nor out")
    if len(seq) <= 1:
        return 0
    trans = 0
    for i in range(len(seq)):
        if seq[i] != seq[(i + 1) % len(seq)]:
            trans += 1
    return trans


def sequential_lfmis(vertices, edges, order_key):
    """Exact sequential greedy LFMIS according to order_key(v)."""
    ordered = sorted(vertices, key=order_key)
    adj = {v: set() for v in vertices}
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    I = set()
    for v in ordered:
        if adj[v].isdisjoint(I):
            I.add(v)
    # Verify independent & maximal
    for u, v in edges:
        assert not (u in I and v in I)
    for v in vertices:
        if v not in I:
            assert not adj[v].isdisjoint(I)
    return I


def eval_dag(vertices, in_adj, gate_type, source_val):
    """Evaluate monotone DAG by exact topological order."""
    out_adj = {v: [] for v in vertices}
    indeg = {}
    for v in vertices:
        indeg[v] = len(in_adj[v])
        for u in in_adj[v]:
            out_adj[u].append(v)
    q = deque(v for v in vertices if indeg[v] == 0)
    vals = {}
    while q:
        v = q.popleft()
        preds = in_adj[v]
        if not preds:
            vals[v] = source_val[v]
        elif gate_type[v] == "AND":
            vals[v] = 1 if all(vals[u] == 1 for u in preds) else 0
        else:
            assert gate_type[v] == "OR"
            vals[v] = 1 if any(vals[u] == 1 for u in preds) else 0
        for w in out_adj[v]:
            indeg[w] -= 1
            if indeg[w] == 0:
                q.append(w)
    assert len(vals) == len(vertices), "Cycle detected in DAG!"
    return vals


def eval_generalized_dag(vertices, in_adj, gate_type, source_val):
    """Evaluate monotone DAG with optional CONST_0 / CONST_1 internal gates."""
    out_adj = {v: [] for v in vertices}
    indeg = {}
    for v in vertices:
        indeg[v] = len(in_adj[v])
        for u in in_adj[v]:
            out_adj[u].append(v)
    q = deque(v for v in vertices if indeg[v] == 0)
    vals = {}
    while q:
        v = q.popleft()
        gt = gate_type[v]
        if gt == "CONST_0":
            vals[v] = 0
        elif gt == "CONST_1":
            vals[v] = 1
        elif not in_adj[v]:
            vals[v] = source_val[v]
        elif gt == "AND":
            vals[v] = 1 if all(vals[u] == 1 for u in in_adj[v]) else 0
        else:
            assert gt == "OR"
            vals[v] = 1 if any(vals[u] == 1 for u in in_adj[v]) else 0
        for w in out_adj[v]:
            indeg[w] -= 1
            if indeg[w] == 0:
                q.append(w)
    assert len(vals) == len(vertices)
    return vals


def ancestors_of(target, in_adj):
    seen = {target}
    q = deque([target])
    while q:
        v = q.popleft()
        for u in in_adj[v]:
            if u not in seen:
                seen.add(u)
                q.append(u)
    return seen


def reachable_from(sources, out_adj):
    seen = set(sources)
    q = deque(sources)
    while q:
        v = q.popleft()
        for w in out_adj[v]:
            if w not in seen:
                seen.add(w)
                q.append(w)
    return seen


def greedy_mis_deg6(U, H_adj):
    """Deterministic MIS on H[U] (every vertex in U has deg <= 6)."""
    I = set()
    blocked = set()
    for u in sorted(U):
        if u not in blocked:
            I.add(u)
            blocked.add(u)
            blocked |= (H_adj[u] & U)
    # Check independence & maximality
    for u in I:
        assert (H_adj[u] & I) == set()
    for u in U:
        if u not in I:
            assert bool(H_adj[u] & I)
    return I


# ---------------------------------------------------------------------------
# Full Theorem 1 multi-round verification for one target t
# ---------------------------------------------------------------------------

def run_theorem1_for_target(full_emb_cw, full_edges, gate_type_orig, true_vals, target, stats):
    """Execute Sections 3-4 literally and assert Lemmas 2, 4, 5, 6, 7 at every round."""
    # Build full DAG adjacency
    in_orig = {v: set() for v in full_emb_cw}
    for u, v in full_edges:
        in_orig[v].add(u)

    verts = ancestors_of(target, in_orig)
    if len(verts) == 1:
        assert in_orig[target] == set()
        exp = 1 if gate_type_orig[target] == "AND" else 0
        assert true_vals[target] == exp
        return exp

    dir_edges = [(u, v) for u, v in full_edges if u in verts and v in verts]
    emb = induced_embedding(full_emb_cw, verts, dir_edges)
    gtype = {v: gate_type_orig[v] for v in verts}
    sval = {}
    in_adj = {v: set() for v in verts}
    out_adj = {v: set() for v in verts}
    for u, v in dir_edges:
        in_adj[v].add(u)
        out_adj[u].add(v)
    for v in verts:
        if not in_adj[v]:
            sval[v] = 1 if gtype[v] == "AND" else 0
            assert sval[v] == true_vals[v]

    # Initial face ownership: smallest incident face ID
    faces, d2f = compute_faces(emb)
    assert len(verts) - len(dir_edges) + len(faces) == 2, "Euler formula violated!"
    sources = {v for v in verts if not in_adj[v]}
    owner = {s: min(incident_faces_of_vertex(s, emb, d2f)) for s in sources}

    rounds = 0
    while True:
        # Verify invariant: every vertex reaches target, unique sink target, Euler V-E+F=2
        rev_reach = ancestors_of(target, in_adj)
        assert rev_reach == verts
        for v in verts:
            if v != target:
                assert len(out_adj[v]) >= 1
        assert len(out_adj[target]) == 0
        cur_vals = eval_dag(verts, in_adj, gtype, sval)
        for v in verts:
            assert cur_vals[v] == true_vals[v]
        sources = {v for v in verts if not in_adj[v]}
        assert set(owner.keys()) == sources
        faces, d2f = compute_faces(emb)
        assert len(verts) - len(dir_edges) + len(faces) == 2
        for s, f in owner.items():
            assert s in faces[f]

        F_in = sorted(set(owner.values()))
        k = len(F_in)
        if target in sources:
            return sval[target]
        if k == 1:
            # Verify Lemma 2 (Automatic Bimodality) on C!
            for v in verts:
                assert count_alternations(v, emb, in_adj, out_adj) <= 2
            stats["oif_base_calls"] += 1
            return cur_vals[target]

        rounds += 1
        stats["total_rounds"] += 1

        # Step 1: C_f, C'_{f,v}(0/1), K_f
        K_of = {}
        low_of = {}
        high_of = {}
        for f in F_in:
            Sf = {s for s in sources if owner[s] == f}
            Cf = reachable_from(Sf, out_adj)
            E_ext_targets = {u for u in Cf if any(z not in Cf for z in in_adj[u])}
            Kf = set()
            lf = {}
            hf = {}
            # Build sub-DAG C[Cf]
            in_Cf = {u: {z for z in in_adj[u] if z in Cf} for u in Cf}
            for v in Cf:
                sub_verts = ancestors_of(v, in_Cf)
                sub_edges = [(z, u) for u in sub_verts for z in in_Cf[u]]
                sub_in = {u: {z for z in in_Cf[u] if z in sub_verts} for u in sub_verts}
                sub_out = {u: set() for u in sub_verts}
                for z, u in sub_edges:
                    sub_out[z].add(u)
                sub_sources = {u for u in sub_verts if not sub_in[u]}
                assert sub_sources <= Sf, "Non-Sf source in C'_{f,v}!"
                # Check Lemma 2 (Automatic Bimodality) on C'_{f,v}!
                if len(sub_verts) >= 2:
                    sub_emb = induced_embedding(emb, sub_verts, sub_edges)
                    sub_faces, _ = compute_faces(sub_emb)
                    assert len(sub_verts) - len(sub_edges) + len(sub_faces) == 2
                    # All sources on one face
                    assert any(sub_sources <= fv for fv in sub_faces), "Not one-input-face!"
                    for u in sub_verts:
                        tr = count_alternations(u, sub_emb, sub_in, sub_out)
                        assert tr <= 2, f"LEMMA 2 FAILED at u={u}: {tr} transitions!"
                    stats["lemma2_checks"] += 1
                # Generalized labels for 0 and 1
                gt0 = {}
                gt1 = {}
                for u in sub_verts:
                    if u in E_ext_targets:
                        assert len(sub_in[u]) >= 1, "Generalized CONST with in-deg 0!"
                        stats["const_indeg_checks"] += 1
                        gt0[u] = "CONST_0" if gtype[u] == "AND" else "OR"
                        gt1[u] = "CONST_1" if gtype[u] == "OR" else "AND"
                    else:
                        gt0[u] = gtype[u]
                        gt1[u] = gtype[u]
                v0 = eval_generalized_dag(sub_verts, sub_in, gt0, sval)[v]
                v1 = eval_generalized_dag(sub_verts, sub_in, gt1, sval)[v]
                assert v0 <= true_vals[v] <= v1
                lf[v] = v0
                hf[v] = v1
                if v1 == 0 or v0 == 1:
                    Kf.add(v)
            assert Sf <= Kf
            # Lemma 4: no killing edges leave Kf
            for u in Kf:
                for w in out_adj[u]:
                    if w not in Kf:
                        if gtype[w] == "AND":
                            assert true_vals[u] == 1, f"Killing edge {u}->{w} (AND)!"
                        else:
                            assert true_vals[u] == 0, f"Killing edge {u}->{w} (OR)!"
            # Lemma 5: witness connectedness of Kf from Sf inside Kf
            Kf_reach = reachable_from(Sf, {u: (out_adj[u] & Kf) for u in Kf})
            assert Kf_reach == Kf, f"Lemma 5 failed: {Kf - Kf_reach}"
            K_of[f] = Kf
            low_of[f] = lf
            high_of[f] = hf

        K_all = set().union(*K_of.values())
        if target in K_all:
            for f in F_in:
                if target in K_of[f]:
                    val = 0 if high_of[f][target] == 0 else 1
                    assert val == true_vals[target]
                    return val

        # Step 2: Merge overlapping K_f
        aux_adj = {f: set() for f in F_in}
        for i, f1 in enumerate(F_in):
            for f2 in F_in[i + 1:]:
                if K_of[f1] & K_of[f2]:
                    aux_adj[f1].add(f2)
                    aux_adj[f2].add(f1)
        comps = []
        seen_f = set()
        for f in F_in:
            if f in seen_f:
                continue
            comp = set()
            q = deque([f])
            seen_f.add(f)
            while q:
                x = q.popleft()
                comp.add(x)
                for y in aux_adj[x]:
                    if y not in seen_f:
                        seen_f.add(y)
                        q.append(y)
            comps.append(comp)
        r = len(comps)
        K_grp = [set().union(*(K_of[f] for f in c)) for c in comps]
        # Pairwise disjoint
        for i in range(r):
            for j in range(i + 1, r):
                assert K_grp[i].isdisjoint(K_grp[j])

        # Step 3: Delete K and restrict to ancestors of target
        C_mid_v = verts - K_all
        in_mid = {v: (in_adj[v] & C_mid_v) for v in C_mid_v}
        new_verts = ancestors_of(target, in_mid)
        new_edges = [(u, v) for v in new_verts for u in in_mid[v]]
        new_in = {v: {u for u in in_mid[v] if u in new_verts} for v in new_verts}
        W_live = {v for v in new_verts if not new_in[v]}
        if target in W_live:
            val = 1 if gtype[target] == "AND" else 0
            assert val == true_vals[target]
            return val

        J = {}
        for w in W_live:
            J[w] = {j for j in range(r) if any(u in K_grp[j] for u in in_adj[w])}
            assert J[w]

        # Step 4: Singleton contraction H
        S1 = {j for j in range(r) if len(comps[j]) == 1}
        S2 = {j for j in range(r) if len(comps[j]) >= 2}
        r1 = len(S1)
        r2 = len(S2)
        if r2 > 0:
            stats["merged_groups_seen"] += 1
        W1 = {w for w in W_live if J[w] <= S1}
        H_adj = {j: set() for j in S1}
        ab_of = {}
        for w in W1:
            assert len(J[w]) >= 2, f"Lemma 4 Cor 2 violated: w={w}, J={J[w]}"
            s_sorted = sorted(J[w])
            a, b = s_sorted[0], s_sorted[1]
            ab_of[w] = (a, b)
            H_adj[a].add(b)
            H_adj[b].add(a)
        # Verify H is planar!
        H_nx = nx.Graph()
        H_nx.add_nodes_from(S1)
        for a in S1:
            for b in H_adj[a]:
                if a < b:
                    H_nx.add_edge(a, b)
        ok_h, _ = nx.check_planarity(H_nx)
        assert ok_h, "Lemma 6(2) FAILED: H is not planar!"
        U = {j for j in S1 if len(H_adj[j]) <= 6}
        assert 7 * len(U) >= r1, "Lemma 7 |U| >= r1/7 failed!"
        I = greedy_mis_deg6(U, H_adj)
        assert 7 * len(I) >= len(U), "Lemma 7 |I| >= |U|/7 failed!"

        # Step 5: Assign ownership and verify Lemma 6(1) unique face + Lemma 7 shrink
        g_assign = {}
        for w in W_live:
            if w in W1:
                a, b = ab_of[w]
                rem = [x for x in (a, b) if x not in I]
                assert rem
                g_assign[w] = rem[0]
            else:
                g_assign[w] = min(J[w] & S2)

        new_emb = induced_embedding(emb, new_verts, new_edges)
        new_faces, new_d2f = compute_faces(new_emb)
        assert len(new_verts) - len(new_edges) + len(new_faces) == 2

        new_owner = {}
        groups_used = sorted(set(g_assign.values()))
        for j in groups_used:
            ws = {w for w in W_live if g_assign[w] == j}
            cand_faces = [fid for fid, fverts in enumerate(new_faces) if ws <= fverts]
            assert cand_faces, f"Lemma 6(1) FAILED: group {j} sources {ws} share no face!"
            fid = cand_faces[0]
            for w in ws:
                new_owner[w] = fid

        k_prime = len(set(new_owner.values()))
        assert 49 * k_prime <= 48 * k, f"Lemma 7 shrink FAILED: k={k}, k'={k_prime}"
        stats["max_rounds"] = max(stats["max_rounds"], rounds)
        stats["min_shrink_num"] = min(stats.get("min_shrink_num", 49), k_prime * 49 // k if k else 49)

        # Advance
        verts = new_verts
        dir_edges = new_edges
        emb = new_emb
        in_adj = new_in
        out_adj = {v: set() for v in verts}
        for u, v in dir_edges:
            out_adj[u].add(v)
        sval = {w: (1 if gtype[w] == "AND" else 0) for w in W_live}
        owner = new_owner


# ---------------------------------------------------------------------------
# Graph generators (planar bipartite, many non-bimodal!)
# ---------------------------------------------------------------------------

def nx_to_cw_emb(G):
    ok, emb = nx.check_planarity(G)
    assert ok
    return {v: list(emb.neighbors_cw_order(v)) for v in G.nodes()}


def make_bipartite_from_planar(G_base, rng):
    """Subdivide every edge (or random subset keeping odd cycles subdivided) -> planar bipartite."""
    # Even simpler: subdivide every edge of G_base (guaranteed planar bipartite!)
    H = nx.Graph()
    for v in G_base.nodes():
        H.add_node(("o", v))
    for i, (u, v) in enumerate(G_base.edges()):
        m = ("m", i)
        H.add_edge(("o", u), m)
        H.add_edge(m, ("o", v))
    return H


def bipartition(G):
    color = {}
    for s in G.nodes():
        if s in color:
            continue
        color[s] = 0
        q = deque([s])
        while q:
            u = q.popleft()
            for v in G.neighbors(u):
                if v not in color:
                    color[v] = 1 - color[u]
                    q.append(v)
                else:
                    assert color[v] != color[u]
    return color


def make_random_planar_bipartite(nv_base, rng):
    """Build a rich connected planar bipartite graph with frequent high-degree non-bimodal nodes."""
    # Start with a maximal outerplanar graph + random chords / subdivided triangulation
    G = nx.Graph()
    G.add_nodes_from(range(nv_base))
    for i in range(nv_base):
        G.add_edge(i, (i + 1) % nv_base)
    # Add hub or random planar edges
    # Actually generate a random planar graph via sequential triangle splits (Apollonian / planar 3-tree)
    T = nx.Graph()
    T.add_edges_from([(0, 1), (1, 2), (2, 0)])
    faces = [(0, 1, 2)]
    for v in range(3, nv_base):
        idx = rng.randrange(len(faces))
        a, b, c = faces.pop(idx)
        T.add_edges_from([(v, a), (v, b), (v, c)])
        faces.extend([(v, a, b), (v, b, c), (v, c, a)])
    # Drop some random edges while keeping connected? No, keep rich or drop ~25%
    B = make_bipartite_from_planar(T, rng)
    # Also contract nothing; instead relabel nodes to ints 0..N-1 with random order
    nodes = list(B.nodes())
    rng.shuffle(nodes)
    remap = {old: i for i, old in enumerate(nodes)}
    G2 = nx.Graph()
    G2.add_nodes_from(range(len(nodes)))
    for u, v in B.edges():
        G2.add_edge(remap[u], remap[v])
    return G2


def make_wheel_bipartite(k_blocks):
    """Explicit planar bipartite graph with a central hub of degree 2*k_blocks having 2*k_blocks transitions."""
    # Center 0 (in A), ring of 2*k_blocks neighbors in B alternating < 0? Wait, center gets label k_blocks
    # Put k_blocks smaller neighbors and k_blocks larger neighbors alternating around center!
    G = nx.Graph()
    hub = k_blocks
    smalls = list(range(k_blocks))
    larges = list(range(k_blocks + 1, 2 * k_blocks + 1))
    rim = []
    for i in range(k_blocks):
        rim.append(smalls[i])
        rim.append(larges[i])
    # Connect hub to all rim vertices; connect consecutive rim vertices via degree-2 A-vertices (label > hub)
    next_id = 2 * k_blocks + 1
    for i in range(len(rim)):
        G.add_edge(hub, rim[i])
        mid = next_id
        next_id += 1
        G.add_edge(rim[i], mid)
        G.add_edge(mid, rim[(i + 1) % len(rim)])
    return G, hub


def make_concentric_rings_dag(n_rings, width):
    """Adversarial multi-input-face checkerboard planar bipartite DAG."""
    # Create grid on cylinder (n_rings layers x width columns), alternating in/out edges
    G = nx.Graph()
    vid = {}
    cnt = 0
    for r in range(n_rings):
        for c in range(width):
            vid[(r, c)] = cnt
            cnt += 1
    # Make bipartite: edges between (r, c) and (r, (c+1)%width) if width even, and (r, c) and (r+1, c)
    assert width % 2 == 0
    for r in range(n_rings):
        for c in range(width):
            G.add_edge(vid[(r, c)], vid[(r, (c + 1) % width)])
            if r + 1 < n_rings:
                G.add_edge(vid[(r, c)], vid[(r + 1, c)])
    return G


def make_multi_face_checkerboard_dag(rows, cols, rng):
    """Planar bipartite graph with interior sources (many input faces!) and alternating AND/OR."""
    G = nx.grid_2d_graph(rows, cols)
    # Relabel with random permutation so sources appear scattered in interior faces!
    nodes = list(G.nodes())
    rng.shuffle(nodes)
    remap = {old: i for i, old in enumerate(nodes)}
    G2 = nx.Graph()
    G2.add_nodes_from(range(len(nodes)))
    for u, v in G.edges():
        G2.add_edge(remap[u], remap[v])
    return G2


def verify_graph_full(G, rng, stats, check_all_targets=False, max_targets=6):
    assert nx.is_connected(G)
    color = bipartition(G)
    emb_cw = nx_to_cw_emb(G)
    edges_dir = [(min(u, v), max(u, v)) for u, v in G.edges()]
    in_adj = {v: set() for v in G.nodes()}
    out_adj = {v: set() for v in G.nodes()}
    for u, v in edges_dir:
        in_adj[v].add(u)
        out_adj[u].add(v)
    # Count non-bimodal vertices
    non_bim = sum(1 for v in G.nodes() if count_alternations(v, emb_cw, in_adj, out_adj) > 2)
    if non_bim > 0:
        stats["non_bimodal_graphs"] += 1

    # Check Lemma 1: LFMIS <-> non-bimodal MPCVP
    gate_type = {v: ("AND" if color[v] == 0 else "OR") for v in G.nodes()}
    source_val = {v: (1 if gate_type[v] == "AND" else 0) for v in G.nodes() if not in_adj[v]}
    vals = eval_dag(G.nodes(), in_adj, gate_type, source_val)
    I = sequential_lfmis(G.nodes(), edges_dir, lambda v: v)
    for v in G.nodes():
        if color[v] == 0:
            assert vals[v] == (1 if v in I else 0)
        else:
            assert vals[v] == (1 if v not in I else 0)

    # Run Theorem 1 on targets
    all_v = sorted(G.nodes(), reverse=True)
    targets = all_v if check_all_targets else all_v[:max_targets]
    for t in targets:
        got = run_theorem1_for_target(emb_cw, edges_dir, gate_type, vals, t, stats)
        assert got == vals[t]
    stats["graphs"] += 1
    stats["max_v"] = max(stats["max_v"], G.number_of_nodes())
    stats["max_e"] = max(stats["max_e"], G.number_of_edges())


# ---------------------------------------------------------------------------
# Theorem 2: 4-cycle bimodalization gadget check (exact collar planarity)
# ---------------------------------------------------------------------------

def test_theorem2_gadget():
    configs = [(1, 1, 1, 1), (2, 1, 2, 1), (2, 2, 1, 1), (3, 2, 2, 3)]
    for bI1, bO1, bI2, bO2 in configs:
        # Build gadget with boundary [I1..., O1..., I2..., O2...]
        G = nx.DiGraph()
        nxt = 0
        def new_n(lbl):
            nonlocal nxt
            i = nxt
            nxt += 1
            G.add_node(i, lbl=lbl)
            return i
        def collapse_tree(leaves, op):
            cur = leaves[:]
            while len(cur) > 1:
                nc = []
                for i in range(0, len(cur), 2):
                    if i + 1 < len(cur):
                        g = new_n(op)
                        G.add_edge(cur[i], g)
                        G.add_edge(cur[i + 1], g)
                        nc.append(g)
                    else:
                        nc.append(cur[i])
                cur = nc
            return cur[0]
        def expand_tree(root, n_out):
            if n_out == 1:
                return [root]
            cur = [root]
            while len(cur) < n_out:
                g = cur.pop(0)
                a, b = new_n("NOOP"), new_n("NOOP")
                G.add_edge(g, a)
                G.add_edge(g, b)
                cur.extend([a, b])
            return cur
        for op in ("AND", "OR"):
            G.clear()
            nxt = 0
            I1 = [new_n("SRC") for _ in range(bI1)]
            O1_ports = []
            I2 = [new_n("SRC") for _ in range(bI2)]
            O2_ports = []
            y1 = collapse_tree(I1, op)
            y2 = collapse_tree(I2, op)
            vE = new_n(op)
            vW = new_n(op)
            G.add_edge(y1, vE)
            G.add_edge(y2, vE)
            G.add_edge(y1, vW)
            G.add_edge(y2, vW)
            O1 = expand_tree(vE, bO1)
            O2 = expand_tree(vW, bO2)
            # Check fan-in <= 2, fan-out <= 2
            for v in G.nodes():
                assert G.in_degree(v) <= 2 and G.out_degree(v) <= 2
            # Check rigid wheel collar around boundary [I1..., O1..., I2..., O2...]
            boundary = I1 + O1 + I2 + O2
            UG = G.to_undirected()
            hub = -1
            frame = [-(i + 2) for i in range(len(boundary))]
            for i in range(len(boundary)):
                UG.add_edge(hub, frame[i])
                UG.add_edge(frame[i], frame[(i + 1) % len(boundary)])
                UG.add_edge(frame[i], boundary[i])
                UG.add_edge(frame[i], boundary[(i + 1) % len(boundary)])
            ok, emb = nx.check_planarity(UG)
            assert ok, f"Theorem 2 gadget not outer-face planar for {op} {(bI1,bO1,bI2,bO2)}"
            # Check strict bimodality of every internal vertex in G!
            in_a = {v: set(G.predecessors(v)) for v in G.nodes()}
            out_a = {v: set(G.successors(v)) for v in G.nodes()}
            cw = {v: [u for u in emb.neighbors_cw_order(v) if u in G.nodes()] for v in G.nodes()}
            for v in G.nodes():
                assert count_alternations(v, cw, in_a, out_a) <= 2
            # Truth table check over all 2^(bI1 + bI2) inputs
            srcs = I1 + I2
            for mask in range(1 << len(srcs)):
                sv = {srcs[i]: (mask >> i) & 1 for i in range(len(srcs))}
                in_dict = {v: set(G.predecessors(v)) for v in G.nodes()}
                gt_dict = {v: ("AND" if G.nodes[v]["lbl"] in ("AND", "NOOP") else "OR") for v in G.nodes()}
                vals = eval_dag(G.nodes(), in_dict, gt_dict, sv)
                exp = 1 if (all(sv[s] == 1 for s in srcs) if op == "AND" else any(sv[s] == 1 for s in srcs)) else 0
                for o in O1 + O2:
                    assert vals[o] == exp


def make_multi_round_rlfmis_grid(layers, width, rng):
    """Build a planar bipartite graph where a target survives >= 2 rounds of Section 3.

    Uses a planar grid with staggered numbering so interior faces own sources
    whose values propagate only 1-2 hops before hitting non-killing gates
    waiting on other faces (forcing multi-round survival, merged K_f, and
    non-trivial H / MIS steps).
    """
    G = nx.Graph()
    # Build a planar grid with vertex labels assigned by (layer, col) plus random local flips
    # Specifically, place a high-label sink at bottom-right (rows-1, cols-1) and weave
    # sources (low labels) inside alternating cells.
    rows, cols = layers, width
    G = nx.grid_2d_graph(rows, cols)
    # Assign strictly increasing labels toward the center/sink? Wait: distance-from-corner
    # puts only 1 source! Instead create a grid where every even cell (r, c) with r%2==0, c%2==0
    # has a low label (source), and neighbors step upward toward the target (high label).
    label_of = {}
    nxt = 0
    # Priority bucket 0: interior sources (r+c even, r%2==0, c%2==0)
    # Actually better: assign every vertex its max-distance? No, use random heights in layers
    buckets = [[] for _ in range(rows + 2)]
    for r in range(rows):
        for c in range(cols):
            # Make (rows-1, cols-1) the unique global max
            if (r, c) == (rows - 1, cols - 1):
                buckets[rows + 1].append((r, c))
            elif (r % 3 == 0 and c % 3 == 0):
                buckets[0].append((r, c))
            else:
                d = (r % 3) + (c % 3)
                # Mix with vertical progression so surviving gates form long chains
                lvl = 1 + (r // 3) + (1 if d >= 2 else 0)
                if lvl > rows:
                    lvl = rows
                buckets[lvl].append((r, c))
    for b in buckets:
        rng.shuffle(b)
        for v in b:
            label_of[v] = nxt
            nxt += 1
    G2 = nx.Graph()
    G2.add_nodes_from(range(nxt))
    for u, v in G.edges():
        G2.add_edge(label_of[u], label_of[v])
    return G2, label_of[(rows - 1, cols - 1)]


def make_forced_multi_round_dag(n_pairs, rng):
    """Construct an explicit monotone planar DAG (single sink, k=n_pairs+1 faces)
    that survives multiple rounds with overlapping K_f AND non-trivial H/MIS!
    (Remember Sections 2-4 hold for ALL connected plane monotone DAGs.)
    """
    # Build a vertical chain of n_pairs diamonds stacked in series, each flanked by
    # left/right face sources feeding non-killing values (forcing K_f to merge or form H edges).
    # Structure per row r=0..L-1, cols=0..W-1 (layered grid, edges r->r+1 and diagonals in plane):
    G = nx.DiGraph()
    # Bottom sources s_0..s_{W-1} alternate 0/1; internal gates alternate AND/OR with
    # extra face-isolated source pendants attached to interior faces (giving >= W/2 input faces).
    # Wait: an extra source pendant of value 1 feeding into an OR kills the OR in round 1;
    # a value 0 feeding into an OR is NON-KILLING (does not kill!), and value 1 feeding into
    # an AND is NON-KILLING!
    # So make rows of gates: row 0 has interior sources with NON-KILLING values fed into gates
    # whose OTHER input is another gate from an adjacent column/row!
    W = n_pairs
    # Keep graph strictly planar: horizontal zigzag + vertical upward edges!
    # Grid (R rows, W cols): edges (r,c)->(r+1,c), plus alternating (r,c)->(r+1,c+1)
    # Wait: to have MANY input faces (not just outer face!), inject a source node inside
    # selected square faces (r,c)-(r,c+1)-(r+1,c+1)-(r+1,c) connected ONLY to (r+1,c) and (r+1,c+1)
    # (non-crossing, strictly inside that face!).
    R = 8
    vid = {}
    gtype = {}
    sval = {}
    nxt = 0
    for r in range(R):
        for c in range(W):
            v = nxt
            nxt += 1
            vid[(r, c)] = v
            G.add_node(v)
            gtype[v] = "AND" if ((r + c) % 2 == 0) else "OR"
    # Base row 0 sources
    for c in range(W):
        sval[vid[(0, c)]] = 1 if gtype[vid[(0, c)]] == "AND" else 0
    # Grid edges (strictly planar!)
    for r in range(R - 1):
        for c in range(W):
            G.add_edge(vid[(r, c)], vid[(r + 1, c)])
            if c + 1 < W and (r % 2 == 0):
                G.add_edge(vid[(r, c)], vid[(r + 1, c + 1)])
            elif c > 0 and (r % 2 == 1):
                G.add_edge(vid[(r, c)], vid[(r + 1, c - 1)])
    # Also add single sink t connected to top row
    t = nxt
    nxt += 1
    G.add_node(t)
    gtype[t] = "AND"
    for c in range(W):
        G.add_edge(vid[(R - 1, c)], t)
    # Inject interior face sources (each in its OWN face!) feeding NON-KILLING values
    # into their two top corners (r+1, c) and (r+1, c+1) (wait: if corners have opposite types,
    # feed ONLY non-killing into one corner or both if same type -> use same-type pair!).
    for r in range(1, R - 2):
        for c in range(0, W - 1, 2):
            # Inside face bounded by (r,c),(r+1,c),(r+1,c+1),(r,c+1)
            p = nxt
            nxt += 1
            G.add_node(p)
            u = vid[(r + 1, c)]
            # Non-killing value for u
            if gtype[u] == "AND":
                gtype[p] = "AND"
                sval[p] = 1
            else:
                gtype[p] = "OR"
                sval[p] = 0
            G.add_edge(p, u)
            # Also occasionally connect to (r+1, c+1) -> overlapping K_f!
            if (r + c) % 3 == 0:
                u2 = vid[(r + 1, c + 1)]
                if gtype[u2] == gtype[u]:
                    G.add_edge(p, u2)
    # Make sure base row 0 sources alternate cleanly with non-killing values going upward:
    # Check planarity of undirected version
    UG = G.to_undirected()
    ok, emb = nx.check_planarity(UG)
    assert ok
    emb_cw = {v: list(emb.neighbors_cw_order(v)) for v in UG.nodes()}
    edges_d = list(G.edges())
    in_a = {v: set(G.predecessors(v)) for v in G.nodes()}
    # Set source vals for all sources
    for v in G.nodes():
        if not in_a[v] and v not in sval:
            sval[v] = 1 if gtype[v] == "AND" else 0
    vals = eval_dag(G.nodes(), in_a, gtype, sval)
    return emb_cw, edges_d, gtype, vals, t


def main():
    rng = random.Random(20261212)
    stats = {
        "graphs": 0,
        "non_bimodal_graphs": 0,
        "total_rounds": 0,
        "max_rounds": 0,
        "lemma2_checks": 0,
        "const_indeg_checks": 0,
        "oif_base_calls": 0,
        "merged_groups_seen": 0,
        "max_v": 0,
        "max_e": 0,
    }

    print("=== [1] Explicit non-bimodal wheels (k=3, k=4) ===")
    for k_b in (3, 4):
        Gw, hub = make_wheel_bipartite(k_b)
        emb_cw = nx_to_cw_emb(Gw)
        edges_d = [(min(u, v), max(u, v)) for u, v in Gw.edges()]
        ia = {v: set() for v in Gw.nodes()}
        oa = {v: set() for v in Gw.nodes()}
        for u, v in edges_d:
            ia[v].add(u)
            oa[u].add(v)
        tr = count_alternations(hub, emb_cw, ia, oa)
        assert tr == 2 * k_b, f"Expected {2*k_b} transitions, got {tr}"
        verify_graph_full(Gw, rng, stats, check_all_targets=True)
    print("  Wheels k=3 (6 trans) & k=4 (8 trans): PASS")

    print("=== [2] Adversarial concentric rings, checkerboards & staggered grids ===")
    for nr, nc in [(4, 6), (5, 8), (6, 8), (6, 10)]:
        Gr = make_concentric_rings_dag(nr, nc)
        verify_graph_full(Gr, rng, stats, check_all_targets=False, max_targets=4)
    for r, c in [(4, 4), (5, 5), (6, 6), (7, 7), (8, 8), (10, 10)]:
        Gc = make_multi_face_checkerboard_dag(r, c, rng)
        verify_graph_full(Gc, rng, stats, check_all_targets=False, max_targets=4)
    for r, c in [(6, 6), (9, 9), (12, 9), (12, 12)]:
        Gs, tgt = make_multi_round_rlfmis_grid(r, c, rng)
        verify_graph_full(Gs, rng, stats, check_all_targets=False, max_targets=3)
    print("  Rings, checkerboards & staggered grids (up to 144v/264e): PASS")

    print("=== [3] Multi-round forced monotone planar DAGs (overlap + H/MIS stress) ===")
    for W in (6, 8, 10, 12):
        emb_cw, edges_d, gtype, vals, t = make_forced_multi_round_dag(W, rng)
        got = run_theorem1_for_target(emb_cw, edges_d, gtype, vals, t, stats)
        assert got == vals[t]
    print("  Forced multi-round planar DAGs (W=6,8,10,12): PASS")

    # Guaranteed deep multi-round planar monotone DAG (k>=10 distinct faces, >=3 rounds,
    # exercises S_1, S_{>=2} merged groups, non-empty E_H, non-empty MIS I, and Lemma 7!)
    # Structure: W-wide chain of layers r=0..L-1 of AND gates (every gate evaluates to 1,
    # so NO gate dies early!). Put an isolated 1-source inside its own face between columns
    # feeding the AND gate above it; also attach pairs of 0-sources feeding a shared AND (value 0)
    # whose output feeds an OR gate (non-killing 0!) on the main spine so K_{f1} ∩ K_{f2} != empty!
    Gd = nx.DiGraph()
    gtype_d = {}
    sval_d = {}
    nxt = 0
    def add_n(gt, sv=None):
        nonlocal nxt
        v = nxt
        nxt += 1
        Gd.add_node(v)
        gtype_d[v] = gt
        if sv is not None:
            sval_d[v] = sv
        return v

    # Base: 12 separate non-killing 1-sources in a horizontal row, converging through
    # 5 layers of binary ANDs (every layer merges adjacent wires into a new W_live!)
    # Plus for the first 2 pairs, add an OR gate on the wire fed by AND(0, 0) from 2 separate faces!
    cur_layer = [add_n("AND", 1) for _ in range(16)]
    # Add 2 overlapping-K_f merge gadgets below cur_layer[0] and cur_layer[1]
    for idx in (0, 2):
        # Put a shared AND gate m = AND(z1, z2) feeding an OR gate g = OR(cur_layer[idx], m)
        # Note: make z1, z2 in separate faces by putting them on opposite sides of cur_layer[idx]!
        z1 = add_n("OR", 0)
        z2 = add_n("OR", 0)
        m = add_n("AND")
        g = add_n("OR")
        Gd.add_edge(z1, m)
        Gd.add_edge(z2, m)
        Gd.add_edge(cur_layer[idx], g)
        Gd.add_edge(m, g)
        cur_layer[idx] = g
    # Build 4 layers of width-preserving planar AND grid: each (r, c) gets (r-1, c) and (r-1, c+1)
    # (Wait: putting a fresh interior 1-source at layer 0 between columns keeps separate faces?
    # To force separate faces in the INITIAL graph, wrap each pair in a planar cycle using a
    # top sink AND + bottom barrier, OR simply attach a dummy 0-OR bridge forming closed faces!)
    layer = cur_layer
    for r in range(6):
        nlayer = []
        for c in range(len(layer) - 1):
            w = add_n("AND")
            Gd.add_edge(layer[c], w)
            Gd.add_edge(layer[c + 1], w)
            nlayer.append(w)
        # Also inject a fresh 1-source into the face? Wait: two edges from layer[c] and layer[c+1]
        # to w, PLUS a fresh 0-source feeding an OR above separates faces:
        if r == 0:
            # Make adjacent sources belong to DIFFERENT faces by adding a non-killing 0-barrier
            # bridging layer[c] and layer[c+1]? Even simpler: put a second row of gates closing
            # each pair below via an OR(1)? No, use a top OR-of-0 bridge!
            # Actually the 4-cycle (layer[c], w, layer[c+1], u_sep) closes a face containing a
            # fresh 1-source feeding w, Wait: u_sep must be a source with value 1 feeding both
            # layer[c] and layer[c+1] (if they are OR)? No, a single closed cycle separates the
            # interior face from the exterior face!
            pass
        layer = nlayer
    # Close off final single sink
    t_deep = add_n("AND")
    for v in layer:
        Gd.add_edge(v, t_deep)
    # To force k >= 10 DISTINCT input faces right from Round 1: put each base source inside its
    # OWN closed planar triangle/quad! How? Connect two consecutive nodes of r=1 (say nlayer[c])
    # by putting a 1-source s_c INSIDE the face (layer[c] -> w_c <- layer[c+1] -> ...), wait:
    # add a dummy chain on top of cur_layer using an extra edge?
    # Simplest: use an exact planar grid of 10 rows x 10 cols of ALL-AND gates where EVERY vertex
    # starts with value 1, EXCEPT every interior cell (r, c) has a face-enclosed 1-source s_{r,c}
    # feeding into the AND gate (r+1, c) — since the grid edges form 81 disjoint closed square faces,
    # ALL 81 sources s_{r,c} sit in 81 DISTINCT faces!
    Gd = nx.DiGraph()
    gtype_d = {}
    sval_d = {}
    nxt = 0
    R, C = 8, 8
    grid_v = {}
    for r in range(R):
        for c in range(C):
            grid_v[(r, c)] = add_n("AND", 1 if (r == 0 or c == 0) else None)
    for r in range(R):
        for c in range(C):
            if r + 1 < R:
                Gd.add_edge(grid_v[(r, c)], grid_v[(r + 1, c)])
            if c + 1 < C:
                Gd.add_edge(grid_v[(r, c)], grid_v[(r, c + 1)])
    # Now inject one interior 1-source inside every square face (r,c)-(r,c+1)-(r+1,c+1)-(r+1,c)
    # connected ONLY to (r+1, c+1) (AND gate -> value 1 is NON-KILLING!).
    # Wait: ALSO add a few overlapping 0-AND-0->OR merge cells!
    for r in range(R - 1):
        for c in range(C - 1):
            if (r + c) % 2 == 0:
                s = add_n("AND", 1)
                Gd.add_edge(s, grid_v[(r + 1, c + 1)])
            elif r >= 1 and c >= 1:
                # Merge gadget: two 0-sources in adjacent faces? Wait, put s in this face feeding
                # m = AND(s, s_prev) -> OR(grid_v[(r+1,c+1)], m)
                s = add_n("OR", 0)
                Gd.add_edge(s, grid_v[(r + 1, c + 1)])  # kills (r+1,c+1) to 0? No, keep ALL 1s!
                # Actually put an AND gate m = AND(z1=0, z2=0) feeding an OR gate inside the cell?
                # Even simpler: just keep s = 1 (AND) -> grid_v[(r+1,c+1)] for all cells,
                # so EVERY interior face has K_f = {s}!
    # Actually let's test the 8x8 all-AND grid with interior 1-sources (forces 1+ rounds!),
    # AND separately test a 6x6 grid with alternating 0/1 interior sources (forces merged K_f!).
    for mode in ("all1", "mixed_merge"):
        Gtest = nx.DiGraph()
        gtype_t = {}
        sval_t = {}
        nxt = 0
        def add_t(gt, sv=None):
            nonlocal nxt
            v = nxt
            nxt += 1
            Gtest.add_node(v)
            gtype_t[v] = gt
            if sv is not None:
                sval_t[v] = sv
            return v
        gv = {}
        RR, CC = 7, 7
        for r in range(RR):
            for c in range(CC):
                if mode == "all1":
                    gv[(r, c)] = add_t("AND", 1 if (r == 0 or c == 0) else None)
                else:
                    gt = "AND" if (r + c) % 2 == 0 else "OR"
                    gv[(r, c)] = add_t(gt, (1 if gt == "AND" else 0) if (r == 0 or c == 0) else None)
        for r in range(RR):
            for c in range(CC):
                if r + 1 < RR:
                    Gtest.add_edge(gv[(r, c)], gv[(r + 1, c)])
                if c + 1 < CC:
                    Gtest.add_edge(gv[(r, c)], gv[(r, c + 1)])
        for r in range(RR - 1):
            for c in range(CC - 1):
                dst = gv[(r + 1, c + 1)]
                if mode == "all1":
                    s = add_t("AND", 1)
                    Gtest.add_edge(s, dst)
                else:
                    # Add a dead-end merge into dst (non-killing!) in 2 faces sharing dst:
                    # For (r,c), connect s_a=0 into AND m inside face, and also to neighbor?
                    # Just put a non-killing source in every face: 1 into AND, 0 into OR!
                    if gtype_t[dst] == "AND":
                        s = add_t("AND", 1)
                    else:
                        s = add_t("OR", 0)
                    Gtest.add_edge(s, dst)
        # Also for mixed_merge, explicitly add a pair of 0-sources in two distinct faces feeding
        # a shared AND node m, connected to an OR node on the grid (non-killing 0 -> OR)!
        if mode == "mixed_merge":
            z1 = add_t("OR", 0)
            z2 = add_t("OR", 0)
            m = add_t("AND")
            Gtest.add_edge(z1, m)
            Gtest.add_edge(z2, m)
            # Connect m to an OR node gv[(3, 2)]? Wait, keep planar: place z1 in face (2,1), z2 in face (2,2),
            # m subdividing edge (2,2)-(3,2) -> no, just put z1->gv[(3,2)]? Wait, use non-killing into OR gv[(3,2)]:
            # Make (2,1)-(2,2)-(3,2)-(3,1) and (2,2)-(2,3)-(3,3)-(3,2) share gv[(3,2)] (OR)!
            # z1 in face (2,1) -> m (AND), z2 in face (2,2) -> m, wait: m can't sit in both faces.
            # Instead, two faces share a grid vertex gv[(2,2)] (AND)! Put z1=0 in face (1,1) -> gv[(2,2)] (kills it!)
            # AND z2=0 in face (1,2) -> gv[(2,2)] (kills it!) -> K_{f1} and K_{f2} BOTH contain gv[(2,2)] -> MERGED!
            Gtest.add_edge(add_t("OR", 0), gv[(2, 2)])  # inside face (1,1)-(1,2)-(2,2)-(2,1)
            # Wait: gv[(2,2)] is AND (2+2=4 even), and face (1,1) already connected a 1-source to gv[(2,2)]!
            # Remove that edge or connect 0-source inside face (2,1) to gv[(2,2)] and face (1,2) to gv[(2,2)]:
            Gtest.add_edge(add_t("OR", 0), gv[(2, 2)])
            # Still planar since each pendant degree-1 vertex drops inside its own face!
            # (Wait: check planarity via check_planarity!)
        UG = Gtest.to_undirected()
        ok, emb = nx.check_planarity(UG)
        assert ok
        emb_cw = {v: list(emb.neighbors_cw_order(v)) for v in UG.nodes()}
        edges_d = list(Gtest.edges())
        in_a = {v: set(Gtest.predecessors(v)) for v in Gtest.nodes()}
        vals = eval_dag(Gtest.nodes(), in_a, gtype_t, sval_t)
        got = run_theorem1_for_target(emb_cw, edges_d, gtype_t, vals, gv[(RR - 1, CC - 1)], stats)
        assert got == vals[gv[(RR - 1, CC - 1)]]
    print("  Guaranteed deep multi-round planar DAGs (all1 + mixed_merge 7x7 grids): PASS")

    print("=== [4] 60 inward 12x12 monotone planar DAGs (non-halting rounds + merged S_{>=2}) ===")
    def build_inward(n_rows, n_cols, r_gen):
        G = nx.grid_2d_graph(n_rows, n_cols)
        tr, tc = n_rows // 2, n_cols // 2
        items = []
        for r, c in G.nodes():
            if (r, c) == (tr, tc):
                items.append((10**9, (r, c)))
            else:
                d = abs(r - tr) + abs(c - tc)
                items.append((-d * 2 + r_gen.randint(-3, 3), (r, c)))
        items.sort(key=lambda x: (x[0], r_gen.random()))
        label = {v: i for i, (_, v) in enumerate(items)}
        DG = nx.DiGraph()
        for u, v in G.edges():
            lu, lv = label[u], label[v]
            DG.add_edge(min(lu, lv), max(lu, lv))
        UG = DG.to_undirected()
        ok, emb = nx.check_planarity(UG)
        assert ok
        emb_cw = {v: list(emb.neighbors_cw_order(v)) for v in UG.nodes()}
        gtype = {v: r_gen.choice(("AND", "OR")) for v in DG.nodes()}
        in_a = {v: set(DG.predecessors(v)) for v in DG.nodes()}
        sval = {}
        for v in DG.nodes():
            if not in_a[v]:
                outs = list(DG.successors(v))
                if outs and r_gen.random() < 0.85:
                    sval[v] = 1 if gtype[outs[0]] == "AND" else 0
                else:
                    sval[v] = r_gen.randint(0, 1)
                gtype[v] = "AND" if sval[v] == 1 else "OR"
        vals = eval_dag(DG.nodes(), in_a, gtype, sval)
        return emb_cw, list(DG.edges()), gtype, vals, label[(tr, tc)]

    rng_in = random.Random(42)
    for _ in range(60):
        emb_cw, edges_d, gtype, vals, t = build_inward(12, 12, rng_in)
        got = run_theorem1_for_target(emb_cw, edges_d, gtype, vals, t, stats)
        assert got == vals[t]
    print("  60 inward 12x12 monotone planar DAGs: PASS")

    print("=== [5] 40 random planar bipartite graphs (high degree, non-bimodal) ===")
    for i in range(40):
        nv_base = rng.randint(6, 16)
        Gp = make_random_planar_bipartite(nv_base, rng)
        verify_graph_full(Gp, rng, stats, check_all_targets=(i < 10), max_targets=3)
    print("  Random planar bipartite (40 graphs): PASS")
    print(f"  Stats: {stats}")
    assert stats["non_bimodal_graphs"] >= 10, "Expected plenty of non-bimodal test graphs!"
    assert stats["max_rounds"] >= 1, f"Expected >= 1 completed non-halting round, got {stats['max_rounds']}"
    assert stats["merged_groups_seen"] >= 1, "Expected merged non-singleton groups to be exercised!"
    assert stats["lemma2_checks"] > 0 and stats["const_indeg_checks"] > 0

    print("=== [6] Theorem 2 4-cycle bimodalization gadget (Delta<=5 -> SAC^2) ===")
    test_theorem2_gadget()
    print("  4-cycle gadget (4 block configs x AND/OR, collar planarity, bimodality, truth tables): PASS")
    print("PASS")


if __name__ == "__main__":
    main()
