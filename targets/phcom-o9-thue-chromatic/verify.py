#!/usr/bin/env python3
r"""
Exact zero-float mechanical verifier for targets/phcom-o9-thue-chromatic (PROOF.md):
Sigma_2^p-completeness of THUE CHROMATIC NUMBER ([*O9]).

Checks:
  1. Lemma 1: Thue-Morse derived square-free word over {0, 1, 2} (exact up to N=1000).
  2. Lemmas 3-5 (End-to-end reduction): Full construction (G, k) on 8 YES/NO instances
     (2-CNF and 3-CNF, including unused-variable edge case), checking:
       - (P1) connectivity of H \ {v_{x_r}},
       - (P2) |U_ell| >= 3 for every fixed color class,
       - (P3) separation 2-path for every existential pair (A_{r,0}, A_{r,1}),
       - exact square-freeness of H and H' for every UNSAT existential assignment x,
       - exact simplicity, adjacency, and squareness of canonical length-4L path P(x, y)
         in G for every SAT assignment (x, y).
  3. Lemma 4 (Full-G Zero-Leakage): Exhaustive exact square-path search across ALL
     simple paths of ALL lengths in a complete 90-vertex graph
     G = H' U (union Q_i) U (Q_x, t, f) U B_0 (k=7) for both choice colors.
  4. Lemma 5 (PySAT Star-Coloring Rigidity): Exact SAT proof (Glucose4) over all
     star k-colorings of the 90-vertex graph G (k=7) verifying:
       - Step 4a (zero symmetry breaking): X_0 must be rainbow;
       - Step 4b (Claim 5.1): E(H') subseteq [k] \ c(X_0);
       - Step 4c (Claim 5.3): all E(H') receive one common color c_0;
       - Step 4d (Claim 5.4): all fixed classes U_1, U_2, U_3, U_T, U_F are monochromatic;
       - Step 4e (Claim 5.5): alpha_T != alpha_F and c(v_x) in {alpha_T, alpha_F},
         with both choices feasible.

Uses strictly exact integer arithmetic and SAT (zero floating point).
"""

import itertools
from collections import defaultdict, deque
from pysat.solvers import Glucose4


def thue_morse_squarefree(length):
    """Return prefix of length `length` of the Thue-Morse derived square-free word
    over {0, 1, 2}, and verify exact square-freeness."""
    word = []
    n = 0
    last_zero = None
    while len(word) < length:
        if bin(n).count("1") % 2 == 0:
            if last_zero is not None:
                gap = n - last_zero - 1
                assert gap in (0, 1, 2)
                word.append(gap)
            last_zero = n
        n += 1
    for i in range(length):
        for h in range(1, (length - i) // 2 + 1):
            assert word[i : i + h] != word[i + h : i + 2 * h], (
                f"Square detected in Thue word at index {i}, half-len {h}"
            )
    return word


def find_square_exact(adj, colors, names=None):
    """Exact search for ANY simple square path (p_1..p_h, q_1..q_h) of ANY length 2h >= 2.
    Returns (True, (path_verts, color_seq)) if a square exists, else (False, None)."""
    n = len(colors)
    by_color = defaultdict(list)
    for i, c in enumerate(colors):
        by_color[c].append(i)
    adj_set = [set(adj[u]) for u in range(n)]
    adj_by_col = [defaultdict(list) for _ in range(n)]
    for u in range(n):
        for v in adj[u]:
            adj_by_col[u][colors[v]].append(v)

    visited = [False] * n
    p1 = []
    p2 = []

    def dfs(u, v, v0):
        if v0 in adj_set[u]:
            full = p1 + p2
            return True, (full, [colors[x] for x in full])
        for c, nu_list in adj_by_col[u].items():
            nv_list = adj_by_col[v].get(c)
            if not nv_list:
                continue
            for nu in nu_list:
                if visited[nu]:
                    continue
                for nv in nv_list:
                    if visited[nv] or nu == nv:
                        continue
                    visited[nu] = True
                    visited[nv] = True
                    p1.append(nu)
                    p2.append(nv)
                    ok, res = dfs(nu, nv, v0)
                    if ok:
                        return True, res
                    p1.pop()
                    p2.pop()
                    visited[nu] = False
                    visited[nv] = False
        return False, None

    for c, verts in by_color.items():
        m_v = len(verts)
        for i in range(m_v):
            for j in range(i + 1, m_v):
                for u0, v0 in ((verts[i], verts[j]), (verts[j], verts[i])):
                    visited[u0] = True
                    visited[v0] = True
                    p1.append(u0)
                    p2.append(v0)
                    ok, res = dfs(u0, v0, v0)
                    if ok:
                        path_v, seq_c = res
                        if names is not None:
                            return True, ([names[x] for x in path_v], seq_c)
                        return True, res
                    p1.pop()
                    p2.pop()
                    visited[u0] = False
                    visited[v0] = False
    return False, None


def is_connected(adj, excluded=frozenset()):
    verts = [v for v in adj if v not in excluded]
    if not verts:
        return True
    seen = {verts[0]}
    q = deque([verts[0]])
    while q:
        u = q.popleft()
        for w in adj[u]:
            if w not in excluded and w not in seen:
                seen.add(w)
                q.append(w)
    return len(seen) == len(verts)


def build_reduction(p, q, clauses):
    """Exact implementation of the reduction from Sections 3 & 4 of PROOF.md."""
    n = p + q
    m = len(clauses)
    assert p >= 1 and q >= 1 and m >= 1
    for C in clauses:
        vs = [abs(lit) for lit in C]
        assert len(vs) == len(set(vs)) and all(1 <= v <= n for v in vs)

    J = {i: [] for i in range(1, n + 1)}
    for j, C in enumerate(clauses, start=1):
        for lit in C:
            J[abs(lit)].append(j)

    H_nodes = []
    H_class = []
    H_adj = {}

    def new_H(name, cls):
        idx = len(H_nodes)
        H_nodes.append(name)
        H_class.append(cls)
        H_adj[idx] = []
        return idx

    def add_H(u, v):
        if v not in H_adj[u]:
            H_adj[u].append(v)
            H_adj[v].append(u)

    # 1. Variable & clause gadgets
    b_node = {i: new_H(f"b_{i}", f"B_{i}") for i in range(1, n + 2)}
    m_node = {}
    branch_paths = {}

    for i in range(1, n + 1):
        for bit in (0, 1):
            cls = f"A_{i}_{bit}" if i <= p else f"A_{i}"
            u0 = new_H(f"u_{i}_{bit}", cls)
            seq = [u0]
            add_H(b_node[i], u0)
            prev = u0
            for j in J[i]:
                lv = new_H(f"l_{i}_{j}_{bit}", f"L_{i}_{j}")
                mv = new_H(f"m_{i}_{j}_{bit}", f"C_{j}")
                rv = new_H(f"r_{i}_{j}_{bit}", f"R_{i}_{j}")
                m_node[(i, j, bit)] = mv
                add_H(prev, lv)
                add_H(lv, mv)
                add_H(mv, rv)
                seq.extend([lv, mv, rv])
                prev = rv
            add_H(prev, b_node[i + 1])
            branch_paths[(i, bit)] = seq

    p_node = {}
    q_node = {}
    prev = b_node[n + 1]
    for j in range(1, m + 1):
        pj = new_H(f"p_{j}", f"P_{j}")
        qj = new_H(f"q_{j}", f"Q_{j}")
        p_node[j] = pj
        q_node[j] = qj
        add_H(prev, pj)
        for lit in clauses[j - 1]:
            i = abs(lit)
            free_bit = 0 if lit > 0 else 1
            mv = m_node[(i, j, free_bit)]
            add_H(pj, mv)
            add_H(mv, qj)
        prev = qj

    v_sink = new_H("v_sink", "SINK")
    add_H(q_node[m], v_sink)

    # 2. Snout S
    snout_spec = []
    for i in range(1, n + 1):
        snout_spec.append((f"s_B_{i}", f"B_{i}"))
        if i <= p:
            snout_spec.append((f"v_x_{i}", ("CHOICE", i)))
        else:
            snout_spec.append((f"s_A_{i}", f"A_{i}"))
        for j in J[i]:
            snout_spec.append((f"s_L_{i}_{j}", f"L_{i}_{j}"))
            snout_spec.append((f"s_C_{i}_{j}", f"C_{j}"))
            snout_spec.append((f"s_R_{i}_{j}", f"R_{i}_{j}"))
    snout_spec.append((f"s_B_{n+1}", f"B_{n+1}"))
    for j in range(1, m + 1):
        snout_spec.append((f"s_P_{j}", f"P_{j}"))
        snout_spec.append((f"s_C_cl_{j}", f"C_{j}"))
        snout_spec.append((f"s_Q_{j}", f"Q_{j}"))

    snout_nodes = []
    choice_v = {}
    for name, cls in snout_spec:
        v = new_H(name, cls)
        snout_nodes.append(v)
        if isinstance(cls, tuple) and cls[0] == "CHOICE":
            choice_v[cls[1]] = v
    for idx in range(len(snout_nodes) - 1):
        add_H(snout_nodes[idx], snout_nodes[idx + 1])
    add_H(snout_nodes[-1], b_node[1])

    # 3. Bypass vertices g_r around each choice vertex v_{x_r}
    for r in range(1, p + 1):
        pos = snout_nodes.index(choice_v[r])
        assert 0 < pos < len(snout_nodes) - 1
        gr = new_H(f"g_{r}", f"G_{r}")
        add_H(snout_nodes[pos - 1], gr)
        add_H(gr, snout_nodes[pos + 1])

    # 4. Thue tail A, separation 2-paths, and padding leaves (attached to a_1, a_2, ...)
    class_members = defaultdict(list)
    for v, cls in enumerate(H_class):
        if not isinstance(cls, tuple):
            class_members[cls].append(v)

    attachments = []
    planned_add = defaultdict(int)
    for r in range(1, p + 1):
        c0, c1 = f"A_{r}_0", f"A_{r}_1"
        attachments.append(("2path", c0, c1))
        planned_add[c0] += 1
        planned_add[c1] += 1
    for cls in sorted(class_members.keys()):
        cur = len(class_members[cls]) + planned_add[cls]
        while cur < 3:
            attachments.append(("leaf", cls))
            cur += 1

    N_tail = max(12, len(attachments) + 2)
    tw = thue_morse_squarefree(N_tail)
    tail_nodes = [new_H(f"a_{idx}", f"T_{tw[idx]}") for idx in range(N_tail)]
    add_H(v_sink, tail_nodes[0])
    for idx in range(N_tail - 1):
        add_H(tail_nodes[idx], tail_nodes[idx + 1])

    sep_paths = []
    for s_idx, att in enumerate(attachments, start=1):
        anchor = tail_nodes[s_idx]
        if att[0] == "2path":
            _, c0, c1 = att
            d0 = new_H(f"d0_{s_idx}_{c0}", c0)
            d1 = new_H(f"d1_{s_idx}_{c1}", c1)
            add_H(anchor, d0)
            add_H(d0, d1)
            sep_paths.append((anchor, d0, d1))
        else:
            _, c0 = att
            d0 = new_H(f"leaf_{s_idx}_{c0}", c0)
            add_H(anchor, d0)

    # Verify structural invariants (P1), (P2), (P3) of Layer 1
    assert is_connected(H_adj, excluded=set(choice_v.values())), "(P1) H^- not connected"
    class_members = defaultdict(list)
    for v, cls in enumerate(H_class):
        if not isinstance(cls, tuple):
            class_members[cls].append(v)
    for cls, mems in class_members.items():
        assert len(mems) >= 3, f"(P2) Class {cls} has size {len(mems)} < 3"
    assert len(sep_paths) == p, "(P3) Missing separation 2-paths"

    all_fixed_classes = sorted(class_members.keys())
    M = len(all_fixed_classes)
    cls_to_col = {cls: idx + 1 for idx, cls in enumerate(all_fixed_classes)}
    b0_col = M + 1
    k = M + 2

    # 5. Layer 2: G = H' + regular Q_ell + shared choice (Qx_r, t_r, f_r) + B_0
    G_nodes = []
    G_adj = {}

    def new_G(name):
        idx = len(G_nodes)
        G_nodes.append(name)
        G_adj[idx] = []
        return idx

    def add_G(u, v):
        if v not in G_adj[u]:
            G_adj[u].append(v)
            G_adj[v].append(u)

    H_to_G = [new_G(H_nodes[v]) for v in range(len(H_nodes))]
    E_subdiv = []
    edge_to_subdiv = {}
    for u in range(len(H_nodes)):
        for v in H_adj[u]:
            if u < v:
                e = new_G(f"e_{H_nodes[u]}__{H_nodes[v]}")
                add_G(H_to_G[u], e)
                add_G(e, H_to_G[v])
                E_subdiv.append(e)
                edge_to_subdiv[(u, v)] = e
                edge_to_subdiv[(v, u)] = e

    intended_col = {}
    for v in range(len(H_nodes)):
        cls = H_class[v]
        if not isinstance(cls, tuple):
            intended_col[H_to_G[v]] = cls_to_col[cls]
    for e in E_subdiv:
        intended_col[e] = 0

    ex_classes = {f"A_{r}_{b}" for r in range(1, p + 1) for b in (0, 1)}

    for cls in all_fixed_classes:
        if cls in ex_classes:
            continue
        my_col = cls_to_col[cls]
        Q = []
        for cc in range(1, k):
            if cc == my_col:
                continue
            qv = new_G(f"Q_{cls}_c{cc}")
            intended_col[qv] = cc
            Q.append(qv)
        for i in range(len(Q)):
            for j in range(i + 1, len(Q)):
                add_G(Q[i], Q[j])
        for hv in class_members[cls]:
            for qv in Q:
                add_G(H_to_G[hv], qv)

    for r in range(1, p + 1):
        c0_cls, c1_cls = f"A_{r}_0", f"A_{r}_1"
        col0, col1 = cls_to_col[c0_cls], cls_to_col[c1_cls]
        Qx = []
        for cc in range(1, k):
            if cc in (col0, col1):
                continue
            qv = new_G(f"Qx_{r}_c{cc}")
            intended_col[qv] = cc
            Qx.append(qv)
        for i in range(len(Qx)):
            for j in range(i + 1, len(Qx)):
                add_G(Qx[i], Qx[j])
        t_v = new_G(f"t_{r}")
        f_v = new_G(f"f_{r}")
        intended_col[t_v] = col0
        intended_col[f_v] = col1
        for qv in Qx:
            add_G(t_v, qv)
            add_G(f_v, qv)
        for hv in class_members[c0_cls]:
            for qv in Qx:
                add_G(H_to_G[hv], qv)
            add_G(H_to_G[hv], f_v)
        for hv in class_members[c1_cls]:
            for qv in Qx:
                add_G(H_to_G[hv], qv)
            add_G(H_to_G[hv], t_v)
        for qv in Qx:
            add_G(H_to_G[choice_v[r]], qv)

    X0 = []
    for cc in range(1, b0_col):
        xv = new_G(f"B0_X_c{cc}")
        intended_col[xv] = cc
        X0.append(xv)
    W0_size = max(k, 2 * len(E_subdiv))
    W0 = []
    for i in range(W0_size):
        wv = new_G(f"B0_W_{i}")
        intended_col[wv] = b0_col
        W0.append(wv)
    for xv in X0:
        for wv in W0:
            add_G(xv, wv)
    for i, e in enumerate(E_subdiv):
        add_G(e, W0[2 * i])
        add_G(e, W0[2 * i + 1])

    def coloring_for_x(x_bits):
        cols = [intended_col.get(v, -1) for v in range(len(G_nodes))]
        for r in range(1, p + 1):
            cols[H_to_G[choice_v[r]]] = cls_to_col[f"A_{r}_{x_bits[r - 1]}"]
        assert all(0 <= c < k for c in cols)
        return cols

    def canonical_square_path(x_bits, y_bits):
        z_bits = [None] + list(x_bits) + list(y_bits)
        h_second = [b_node[1]]
        for i in range(1, n + 1):
            h_second.extend(branch_paths[(i, z_bits[i])])
            h_second.append(b_node[i + 1])
        for j in range(1, m + 1):
            h_second.append(p_node[j])
            picked = None
            for lit in clauses[j - 1]:
                i = abs(lit)
                sat = (z_bits[i] == 1) if lit > 0 else (z_bits[i] == 0)
                if sat:
                    free_bit = 0 if lit > 0 else 1
                    picked = m_node[(i, j, free_bit)]
                    break
            assert picked is not None
            h_second.append(picked)
            h_second.append(q_node[j])
        assert len(h_second) == len(snout_nodes)
        full_H = snout_nodes + h_second
        g_path = []
        for idx, hv in enumerate(full_H):
            g_path.append(H_to_G[hv])
            if idx + 1 < len(full_H):
                g_path.append(edge_to_subdiv[(hv, full_H[idx + 1])])
            else:
                g_path.append(edge_to_subdiv[(q_node[m], v_sink)])
        return g_path

    return {
        "H_adj": H_adj,
        "H_nodes": H_nodes,
        "H_to_G": H_to_G,
        "E_subdiv": E_subdiv,
        "G_adj": G_adj,
        "G_nodes": G_nodes,
        "k": k,
        "L": len(snout_nodes),
        "coloring_for_x": coloring_for_x,
        "canonical_square_path": canonical_square_path,
    }


def check_lemma_1():
    print("[Check 1] Lemma 1: Thue-Morse derived square-free word (N=1000)...")
    w = thue_morse_squarefree(1000)
    expected_prefix = [2, 1, 0, 2, 0, 1, 2, 1, 0, 1, 2, 0]
    assert w[:12] == expected_prefix, f"Unexpected prefix {w[:12]}"
    for sym in (0, 1, 2):
        assert w[:12].count(sym) == 4
    print("  Prefix t_0..t_11 verified, 0 squares in length 1000. OK")


def check_end_to_end():
    print("[Check 2] Lemmas 3-5: End-to-end reduction on 8 YES/NO instances...")
    tests = [
        ("YES_2cnf_simple", 1, 1, [[1, 2], [1, -2]], True),
        ("NO_2cnf_xor", 1, 1, [[1, 2], [-1, -2]], False),
        ("YES_3cnf_2x1y", 2, 1, [[1, 2, 3], [1, 2, -3]], True),
        ("YES_3cnf_1x2y", 1, 2, [[1, 2, 3], [1, 2, -3], [1, -2, 3], [1, -2, -3]], True),
        ("NO_3cnf_1x2y", 1, 2, [[1, 2, 3], [-1, -2, 3]], False),
        ("NO_3cnf_2x1y", 2, 1, [[1, 2, 3], [-1, -2, -3]], False),
        ("YES_3cnf_mixed", 2, 1, [[-1, 2, 3], [-1, 2, -3], [1, -2, 3]], True),
        ("YES_unused_var", 2, 1, [[1, 3], [1, -3]], True),  # x_2 has J_2 = []
    ]
    for name, p, q, clauses, expected_yes in tests:
        R = build_reduction(p, q, clauses)
        G_adj, G_nodes, k, L = R["G_adj"], R["G_nodes"], R["k"], R["L"]
        H_prime_verts = list(R["H_to_G"]) + list(R["E_subdiv"])
        hp_idx = {v: i for i, v in enumerate(H_prime_verts)}
        hp_adj = {
            i: [hp_idx[u] for u in G_adj[v] if u in hp_idx]
            for i, v in enumerate(H_prime_verts)
        }
        hp_names = [G_nodes[v] for v in H_prime_verts]
        any_nonrep = False
        for x_bits in itertools.product((0, 1), repeat=p):
            sat_y = None
            for y_bits in itertools.product((0, 1), repeat=q):
                z = [None] + list(x_bits) + list(y_bits)
                if all(
                    any((z[abs(l)] == 1) if l > 0 else (z[abs(l)] == 0) for l in C)
                    for C in clauses
                ):
                    sat_y = y_bits
                    break
            cols = R["coloring_for_x"](x_bits)
            # Check properness of full G coloring
            for u in range(len(G_nodes)):
                for v in G_adj[u]:
                    assert cols[u] != cols[v], f"Improper edge ({G_nodes[u]}, {G_nodes[v]})"
            hp_cols = [cols[v] for v in H_prime_verts]
            h_cols = [cols[v] for v in R["H_to_G"]]
            if sat_y is None:
                has_sq_h, bad_h = find_square_exact(R["H_adj"], h_cols, R["H_nodes"])
                assert not has_sq_h, f"{name} x={x_bits}: unexpected square in H: {bad_h}"
                has_sq_hp, bad_hp = find_square_exact(hp_adj, hp_cols, hp_names)
                assert not has_sq_hp, f"{name} x={x_bits}: unexpected square in H': {bad_hp}"
                any_nonrep = True
            else:
                gp = R["canonical_square_path"](x_bits, sat_y)
                assert len(gp) == 4 * L
                assert len(set(gp)) == len(gp)
                for idx in range(len(gp) - 1):
                    assert gp[idx + 1] in G_adj[gp[idx]]
                cseq = [cols[v] for v in gp]
                assert cseq[: 2 * L] == cseq[2 * L :]
                has_sq_hp, _ = find_square_exact(hp_adj, hp_cols, hp_names)
                assert has_sq_hp
        assert any_nonrep == expected_yes
        print(f"  {name}: |V(G)|={len(G_nodes)}, k={k}, L={L} -> OK")


def build_rigidity_benchmark(choice_col):
    """Build a complete 90-vertex graph G = H' U Q_1..Q_3 U (Qx,t,f) U B_0 (k=7)
    containing all Layer-2 gadget types simultaneously."""
    k = 7  # 0=subdiv, 1..3=regular, 4=U_T, 5=U_F, 6=b0
    H_edges = [
        (0, 3), (3, 6), (6, 1), (1, 7), (7, 4), (4, 2), (2, 5), (5, 8),
        (8, 9), (9, 12),
        (6, 10), (7, 11), (4, 13), (5, 14),
        (0, 15), (15, 3),
    ]
    H_cols = [1, 1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 4, 5, 5, 5, choice_col]
    adj = {}
    cols = []
    names = []

    def new_v(name, col):
        idx = len(adj)
        adj[idx] = []
        names.append(name)
        cols.append(col)
        return idx

    def add(a, b):
        if b not in adj[a]:
            adj[a].append(b)
            adj[b].append(a)

    V_H = [new_v(f"H{i}", H_cols[i]) for i in range(16)]
    E_H = []
    for a, b in H_edges:
        e = new_v(f"e_{a}_{b}", 0)
        add(V_H[a], e)
        add(e, V_H[b])
        E_H.append(e)
    for col, grp in ((1, [0, 1, 2]), (2, [3, 4, 5]), (3, [6, 7, 8])):
        Q = [new_v(f"Q{col}_{c}", c) for c in range(1, k) if c != col]
        for i in range(len(Q)):
            for j in range(i + 1, len(Q)):
                add(Q[i], Q[j])
        for u in grp:
            for q in Q:
                add(V_H[u], q)
    Qx = [new_v(f"Qx_{c}", c) for c in range(1, k) if c not in (4, 5)]
    for i in range(len(Qx)):
        for j in range(i + 1, len(Qx)):
            add(Qx[i], Qx[j])
    t_v = new_v("t", 4)
    f_v = new_v("f", 5)
    for q in Qx:
        add(t_v, q)
        add(f_v, q)
    for u in (9, 10, 11):
        for q in Qx:
            add(V_H[u], q)
        add(V_H[u], f_v)
    for u in (12, 13, 14):
        for q in Qx:
            add(V_H[u], q)
        add(V_H[u], t_v)
    for q in Qx:
        add(V_H[15], q)
    X0 = [new_v(f"X0_{c}", c) for c in range(1, k - 1)]
    W0 = [new_v(f"W0_{i}", k - 1) for i in range(2 * len(E_H))]
    for x in X0:
        for w in W0:
            add(x, w)
    for i, e in enumerate(E_H):
        add(e, W0[2 * i])
        add(e, W0[2 * i + 1])
    return adj, cols, names, V_H, E_H, X0, k


def check_full_G_zero_leakage():
    print("[Check 3] Lemma 4: Full 90-vertex G exact zero-leakage check (all path lengths)...")
    for ch in (4, 5):
        adj, cols, names, _, _, _, k = build_rigidity_benchmark(ch)
        has_sq, bad = find_square_exact(adj, cols, names)
        assert not has_sq, f"Spurious square in full G (choice={ch}): {bad}"
        print(f"  choice={ch}, |V(G)|={len(adj)}, k={k}: 0 squares of ANY length! OK")


def check_pysat_rigidity():
    print("[Check 4] Lemma 5: PySAT exhaustive star-coloring rigidity on 90-vertex G (k=7)...")
    adj, _, _, V_H, E_H, X0, k = build_rigidity_benchmark(4)
    n = len(adj)

    def var(v, c):
        return v * k + c + 1

    clauses = []
    for v in range(n):
        clauses.append([var(v, c) for c in range(k)])
        for c1 in range(k):
            for c2 in range(c1 + 1, k):
                clauses.append([-var(v, c1), -var(v, c2)])
    for u in range(n):
        for v in adj[u]:
            if u < v:
                for c in range(k):
                    clauses.append([-var(u, c), -var(v, c)])
    next_var = n * k + 1
    two_nbrs = {}
    for u in range(n):
        nbrs = adj[u]
        if len(nbrs) < 2:
            continue
        for c in range(k):
            s1 = [next_var + i for i in range(len(nbrs))]
            next_var += len(nbrs)
            s2 = [next_var + i for i in range(len(nbrs))]
            next_var += len(nbrs)
            clauses.append([-var(nbrs[0], c), s1[0]])
            for i in range(1, len(nbrs)):
                x = var(nbrs[i], c)
                clauses.append([-s1[i - 1], s1[i]])
                clauses.append([-x, s1[i]])
                clauses.append([-s2[i - 1], s2[i]])
                clauses.append([-s1[i - 1], -x, s2[i]])
            two_nbrs[(u, c)] = s2[-1]
    for u in range(n):
        for v in adj[u]:
            if u < v:
                for c1 in range(k):
                    for c2 in range(k):
                        if c1 == c2:
                            continue
                        if (u, c2) in two_nbrs and (v, c1) in two_nbrs:
                            clauses.append(
                                [-var(u, c1), -var(v, c2), -two_nbrs[(u, c2)], -two_nbrs[(v, c1)]]
                            )

    # Step 4a (Zero symmetry breaking): Prove X0[0] and X0[1] cannot share a color.
    # By symmetry of X0 in B_0, this proves X0 is rainbow in EVERY star k-coloring!
    with Glucose4(bootstrap_with=clauses + [[var(X0[0], 1)], [var(X0[1], 1)]]) as s:
        assert not s.solve(), "X0 is NOT forced rainbow!"
    print("  Step 4a (Zero-assumption): X_0 forced rainbow -> OK")

    # Now fixing X0[i] = i+1 (i=0..k-3) is 100% WLOG by color relabeling!
    sym_X0 = [[var(X0[i], i + 1)] for i in range(k - 2)]

    # Step 4b (Claim 5.1): Every e in E_H must lie in {0, k-1}
    with Glucose4(bootstrap_with=clauses + sym_X0) as s:
        s.add_clause([-var(E_H[0], 0)])
        s.add_clause([-var(E_H[0], k - 1)])
        assert not s.solve(), "Claim 5.1 violated!"
    print("  Step 4b (Claim 5.1): c(E(H')[0]) forced in [k] \\ c(X_0) -> OK")

    # Now fixing c(E_H[0]) = 0 is 100% WLOG by swapping 0 <-> k-1!
    base = clauses + sym_X0 + [[var(E_H[0], 0)]]

    # Step 4c (Claim 5.3): All subdivision vertices E_H forced to color 0
    with Glucose4(bootstrap_with=base) as s:
        s.add_clause([-var(e, 0) for e in E_H[1:]])
        assert not s.solve(), "Claim 5.3 violated: E(H') not monochromatic!"
    print("  Step 4c (Claim 5.3): ALL E(H') forced monochromatic -> OK")

    # Step 4d (Claim 5.4): All fixed classes U_1, U_2, U_3, U_T, U_F forced monochromatic
    groups = [("U1", [0, 1, 2]), ("U2", [3, 4, 5]), ("U3", [6, 7, 8]), ("UT", [9, 10, 11]), ("UF", [12, 13, 14])]
    for gname, grp in groups:
        for u in grp[1:]:
            with Glucose4(bootstrap_with=base) as s:
                for c in range(k):
                    s.add_clause([-var(V_H[grp[0]], c), -var(V_H[u], c)])
                assert not s.solve(), f"Claim 5.4 violated on {gname}!"
    print("  Step 4d (Claim 5.4): ALL 5 fixed classes forced monochromatic -> OK")

    # Step 4e (Claim 5.5): alpha_T != alpha_F AND c(v_x) in {alpha_T, alpha_F}, both feasible
    with Glucose4(bootstrap_with=base) as s:
        for c in range(k):
            s.add_clause([-var(V_H[9], c), var(V_H[12], c)])
            s.add_clause([var(V_H[9], c), -var(V_H[12], c)])
        assert not s.solve(), "Claim 5.5 violated: alpha_T == alpha_F!"
    with Glucose4(bootstrap_with=base) as s:
        for c in range(k):
            s.add_clause([-var(V_H[15], c), -var(V_H[9], c)])
            s.add_clause([-var(V_H[15], c), -var(V_H[12], c)])
        assert not s.solve(), "Claim 5.5 violated: c(v_x) outside {alpha_T, alpha_F}!"
    for target_idx in (9, 12):
        with Glucose4(bootstrap_with=base) as s:
            for c in range(k):
                s.add_clause([-var(V_H[15], c), var(V_H[target_idx], c)])
                s.add_clause([var(V_H[15], c), -var(V_H[target_idx], c)])
            assert s.solve(), f"Choice target {target_idx} unexpectedly UNSAT!"
    print("  Step 4e (Claim 5.5): alpha_T != alpha_F, c(v_x) in {alpha_T, alpha_F}, both feasible -> OK")


if __name__ == "__main__":
    check_lemma_1()
    check_end_to_end()
    check_full_G_zero_leakage()
    check_pysat_rigidity()
    print("PASS")
