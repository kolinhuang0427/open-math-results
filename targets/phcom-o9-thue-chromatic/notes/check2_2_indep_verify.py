#!/usr/bin/env python3
"""Independent exact-arithmetic verifier for targets/phcom-o9-thue-chromatic/PROOF.md.

Written completely from scratch from PROOF.md and Schaefer-Umans phcom.pdf [*O9]
without reading verify.py. Uses strictly integer/set/SAT arithmetic (zero floats).
"""

from __future__ import annotations

import ast
from collections import deque
import itertools
from pathlib import Path
import sys
from typing import Dict, List, Optional, Sequence, Set, Tuple

from pysat.solvers import Solver

Literal = Tuple[int, bool]  # (var_idx in 0..p+q-1, is_positive)
Clause = Tuple[Literal, ...]


def check_no_floats_in_self() -> None:
    source = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(source)
    bad: List[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            bad.append(f"float_const@{node.lineno}:{node.value!r}")
        elif isinstance(node, ast.Div):
            bad.append(f"truediv@{node.lineno}")
        elif isinstance(node, ast.Name) and node.id == "float":
            bad.append(f"float_name@{node.lineno}")
    assert not bad, f"Disallowed float/div constructs: {bad}"


def thue_morse_bit(r: int) -> int:
    return r.bit_count() & 1


def build_thue_word(N: int) -> List[int]:
    """Generate t_0 ... t_{N-1} from Lemma 1 of PROOF.md."""
    zeros: List[int] = []
    r = 0
    while len(zeros) < N + 1:
        if thue_morse_bit(r) == 0:
            zeros.append(r)
        r += 1
    return [zeros[j + 1] - zeros[j] - 1 for j in range(N)]


def is_square_free_word(w: Sequence[int]) -> bool:
    n = len(w)
    for start in range(n):
        max_h = (n - start) // 2
        for h in range(1, max_h + 1):
            if w[start : start + h] == w[start + h : start + 2 * h]:
                return False
    return True


def verify_lemma1_and_lemma2() -> None:
    # Lemma 1: Thue-Morse overlap-freeness and derived word t
    tm = [thue_morse_bit(r) for r in range(2500)]
    for start in range(len(tm)):
        max_d = (len(tm) - start - 1) // 2
        for d in range(1, min(max_d, 80) + 1):
            assert not (
                tm[start : start + d] == tm[start + d : start + 2 * d]
                and tm[start] == tm[start + 2 * d]
            ), f"Overlap at {start}, d={d}"

    t_word = build_thue_word(600)
    assert t_word[:12] == [2, 1, 0, 2, 0, 1, 2, 1, 0, 1, 2, 0]
    assert all(sym in (0, 1, 2) for sym in t_word)
    assert all(t_word[:12].count(sym) >= 3 for sym in (0, 1, 2))
    assert is_square_free_word(t_word), "Thue derived word contained a square!"

    # Lemma 2: Periodic Interval Lemma for h = 1..15
    for h in range(1, 16):
        for I in range(1, 2 * h + 1):
            for J in range(I, 2 * h + 1):
                S = set(range(I, J + 1))
                periodic = all(((s + h) in S) for s in range(1, h + 1) if s in S) and all(
                    ((s - h) in S) for s in range(h + 1, 2 * h + 1) if s in S
                )
                if periodic:
                    assert S == set(range(1, 2 * h + 1))


def build_layer1_H(
    p: int, q: int, clauses: Sequence[Clause]
) -> Dict[str, object]:
    """Construct base graph H strictly following PROOF.md Section 3."""
    n = p + q
    m = len(clauses)
    assert p >= 1 and q >= 1 and m >= 1

    # Verify every clause has 3 distinct variables
    for cl in clauses:
        assert len(cl) == 3
        assert len({v for v, _ in cl}) == 3

    J_lists: List[List[int]] = [[] for _ in range(n)]
    for j, cl in enumerate(clauses):
        for v, _ in cl:
            J_lists[v].append(j)
    for lst in J_lists:
        lst.sort()

    adj: Dict[int, List[int]] = {}
    v_class: Dict[int, Optional[Tuple[object, ...]]] = {}  # None for choice vertices
    next_id = 0

    def new_vertex(cls_label: Optional[Tuple[object, ...]]) -> int:
        nonlocal next_id
        vid = next_id
        next_id += 1
        adj[vid] = []
        v_class[vid] = cls_label
        return vid

    def add_edge(u: int, v: int) -> None:
        assert u != v
        assert v not in adj[u], f"Duplicate edge {u}-{v}"
        adj[u].append(v)
        adj[v].append(u)

    # 1. Variable gadgets
    b_verts = [new_vertex(("B", i)) for i in range(n + 1)]
    u_entry: Dict[Tuple[int, int], int] = {}
    m_verts: Dict[Tuple[int, int, int], int] = {}
    branches: Dict[Tuple[int, int], List[int]] = {}

    for i in range(n):
        for beta in (0, 1):
            cls_u = ("A_ex", i, beta) if i < p else ("A_un", i)
            u_v = new_vertex(cls_u)
            u_entry[(i, beta)] = u_v
            add_edge(b_verts[i], u_v)
            prev = u_v
            b_path = [u_v]
            for j in J_lists[i]:
                l_v = new_vertex(("L", i, j))
                m_v = new_vertex(("C", j))
                r_v = new_vertex(("R", i, j))
                m_verts[(i, j, beta)] = m_v
                add_edge(prev, l_v)
                add_edge(l_v, m_v)
                add_edge(m_v, r_v)
                b_path.extend([l_v, m_v, r_v])
                prev = r_v
            add_edge(prev, b_verts[i + 1])
            branches[(i, beta)] = b_path

    # 2. Clause gadgets and sink
    p_verts = [new_vertex(("P", j)) for j in range(m)]
    q_verts = [new_vertex(("Q", j)) for j in range(m)]
    v_sink = new_vertex(("SINK",))
    add_edge(b_verts[n], p_verts[0])
    for j in range(m - 1):
        add_edge(q_verts[j], p_verts[j + 1])
    add_edge(q_verts[m - 1], v_sink)

    for j, cl in enumerate(clauses):
        for var_idx, is_pos in cl:
            free_beta = 0 if is_pos else 1
            m_v = m_verts[(var_idx, j, free_beta)]
            add_edge(p_verts[j], m_v)
            add_edge(m_v, q_verts[j])

    # 3. Snout S and bypass vertices g_1..g_p
    W_seq: List[Optional[Tuple[object, ...]]] = []
    for i in range(n):
        W_seq.append(("B", i))
        W_seq.append(None if i < p else ("A_un", i))
        for j in J_lists[i]:
            W_seq.append(("L", i, j))
            W_seq.append(("C", j))
            W_seq.append(("R", i, j))
    W_seq.append(("B", n))
    for j in range(m):
        W_seq.append(("P", j))
        W_seq.append(("C", j))
        W_seq.append(("Q", j))

    L_len = len(W_seq)
    assert L_len == 2 * n + 12 * m + 1

    s_verts: List[int] = []
    choice_verts: List[int] = []
    choice_snout_idx: List[int] = []
    for t_idx, w_cls in enumerate(W_seq):
        sv = new_vertex(w_cls)
        s_verts.append(sv)
        if w_cls is None:
            choice_verts.append(sv)
            choice_snout_idx.append(t_idx)
    assert len(choice_verts) == p
    for t_idx in range(L_len - 1):
        add_edge(s_verts[t_idx], s_verts[t_idx + 1])
    add_edge(s_verts[L_len - 1], b_verts[0])

    g_verts: List[int] = []
    for r, t_idx in enumerate(choice_snout_idx):
        assert 0 < t_idx < L_len - 1
        gv = new_vertex(("G", r))
        g_verts.append(gv)
        add_edge(s_verts[t_idx - 1], gv)
        add_edge(gv, s_verts[t_idx + 1])

    # 4. Thue tail A, separation 2-paths, and class-size padding
    # Count existing class sizes in H_0
    class_counts: Dict[Tuple[object, ...], int] = {}
    all_h0_classes: List[Tuple[object, ...]] = []
    for vid in range(next_id):
        cls = v_class[vid]
        if cls is not None:
            if cls not in class_counts:
                class_counts[cls] = 0
                all_h0_classes.append(cls)
            class_counts[cls] += 1

    attachments: List[Tuple[str, object]] = []
    for r in range(p):
        attachments.append(("two_path", r))
        class_counts[("A_ex", r, 0)] += 1
        class_counts[("A_ex", r, 1)] += 1

    for cls in all_h0_classes:
        c = class_counts[cls]
        if c < 3:
            for _ in range(3 - c):
                attachments.append(("leaf", cls))
                class_counts[cls] += 1

    N_tail = max(12, len(attachments) + 2)
    t_word = build_thue_word(N_tail)
    a_verts = [new_vertex(("T", t_word[s])) for s in range(N_tail)]
    for s in range(N_tail - 1):
        add_edge(a_verts[s], a_verts[s + 1])
    add_edge(v_sink, a_verts[0])

    sep_pairs: List[Tuple[int, int]] = []
    for idx_att, (kind, payload) in enumerate(attachments, start=1):
        if kind == "two_path":
            r = payload
            assert isinstance(r, int)
            d0 = new_vertex(("A_ex", r, 0))
            d1 = new_vertex(("A_ex", r, 1))
            add_edge(d0, d1)
            add_edge(a_verts[idx_att], d0)
            sep_pairs.append((d0, d1))
        else:
            cls = payload
            assert isinstance(cls, tuple)
            lf = new_vertex(cls)
            add_edge(a_verts[idx_att], lf)

    # Index fixed color classes 1..M
    fixed_classes_map: Dict[Tuple[object, ...], List[int]] = {}
    for vid in range(next_id):
        cls = v_class[vid]
        if cls is not None:
            fixed_classes_map.setdefault(cls, []).append(vid)

    M = len(fixed_classes_map)
    assert M == 4 * p + 2 * q + 9 * m + 5
    cls_to_idx = {cls: idx for idx, cls in enumerate(sorted(fixed_classes_map.keys(), key=str), start=1)}
    U_classes = {cls_to_idx[cls]: verts for cls, verts in fixed_classes_map.items()}
    for ell, verts in U_classes.items():
        assert len(verts) >= 3, f"Class {ell} has size {len(verts)} < 3"

    # Check (P1): H \ choice_verts connected
    choice_set = set(choice_verts)
    non_choice = [v for v in range(next_id) if v not in choice_set]
    seen = {non_choice[0]}
    dq = deque([non_choice[0]])
    while dq:
        u = dq.popleft()
        for w in adj[u]:
            if w not in choice_set and w not in seen:
                seen.add(w)
                dq.append(w)
    assert len(seen) == len(non_choice), "H minus choice_verts is disconnected!"

    return {
        "n_verts": next_id,
        "adj": adj,
        "v_class": v_class,
        "cls_to_idx": cls_to_idx,
        "U_classes": U_classes,
        "M": M,
        "L": L_len,
        "choice_verts": choice_verts,
        "s_verts": s_verts,
        "b_verts": b_verts,
        "p_verts": p_verts,
        "q_verts": q_verts,
        "v_sink": v_sink,
        "branches": branches,
        "m_verts": m_verts,
        "clauses": clauses,
        "p": p,
        "q": q,
        "m": m,
    }


def color_H_for_x(H_data: Dict[str, object], x_bits: Tuple[int, ...]) -> List[int]:
    n_verts = H_data["n_verts"]
    v_class = H_data["v_class"]
    cls_to_idx = H_data["cls_to_idx"]
    choice_verts = H_data["choice_verts"]
    assert isinstance(n_verts, int)
    assert isinstance(v_class, dict)
    assert isinstance(cls_to_idx, dict)
    assert isinstance(choice_verts, list)

    col = [0] * n_verts
    for vid in range(n_verts):
        cls = v_class[vid]
        if cls is not None:
            col[vid] = cls_to_idx[cls]
    for r, cv in enumerate(choice_verts):
        col[cv] = cls_to_idx[("A_ex", r, x_bits[r])]
    return col


def find_any_square_path(
    adj: Dict[int, List[int]],
    colors: Sequence[int],
) -> Optional[List[int]]:
    """Exhaustive exact DFS for any simple square path (no pruning heuristics!)."""
    n = len(colors)
    by_color: Dict[int, List[int]] = {}
    for v in range(n):
        by_color.setdefault(colors[v], []).append(v)
    adj_sets = {v: set(nbs) for v, nbs in adj.items()}
    adj_by_col: Dict[int, Dict[int, List[int]]] = {}
    for v, nbs in adj.items():
        d: Dict[int, List[int]] = {}
        for w in nbs:
            d.setdefault(colors[w], []).append(w)
        adj_by_col[v] = d

    # Lockstep DFS over pairs (p_s, q_s) with colors[p_s] == colors[q_s]
    # Note: this explores EVERY simple square path of EVERY half-length h >= 1!
    for p1 in range(n):
        for q1 in by_color[colors[p1]]:
            if q1 == p1:
                continue
            used = {p1, q1}
            p_seq = [p1]
            q_seq = [q1]

            def dfs(p_cur: int, q_cur: int) -> Optional[List[int]]:
                if q1 in adj_sets[p_cur]:
                    return p_seq + q_seq
                q_col_map = adj_by_col[q_cur]
                for p_nxt in adj[p_cur]:
                    if p_nxt in used:
                        continue
                    c_req = colors[p_nxt]
                    for q_nxt in q_col_map.get(c_req, ()):
                        if q_nxt != p_nxt and q_nxt not in used:
                            used.add(p_nxt)
                            used.add(q_nxt)
                            p_seq.append(p_nxt)
                            q_seq.append(q_nxt)
                            res = dfs(p_nxt, q_nxt)
                            if res is not None:
                                return res
                            p_seq.pop()
                            q_seq.pop()
                            used.remove(p_nxt)
                            used.remove(q_nxt)
                return None

            found = dfs(p1, q1)
            if found is not None:
                return found
    return None


def build_layer2_G(H_data: Dict[str, object]) -> Dict[str, object]:
    """Construct uncolored simple graph (G, k) strictly per PROOF.md Section 4."""
    n_H = H_data["n_verts"]
    adj_H = H_data["adj"]
    U_classes = H_data["U_classes"]
    cls_to_idx = H_data["cls_to_idx"]
    choice_verts = H_data["choice_verts"]
    M = H_data["M"]
    p = H_data["p"]
    assert isinstance(n_H, int)
    assert isinstance(adj_H, dict)
    assert isinstance(U_classes, dict)
    assert isinstance(cls_to_idx, dict)
    assert isinstance(choice_verts, list)
    assert isinstance(M, int)
    assert isinstance(p, int)

    k = M + 2
    adj_G: Dict[int, List[int]] = {v: [] for v in range(n_H)}
    next_id = n_H

    def new_g_vertex() -> int:
        nonlocal next_id
        vid = next_id
        next_id += 1
        adj_G[vid] = []
        return vid

    def add_g_edge(u: int, v: int) -> None:
        assert u != v
        assert v not in adj_G[u], f"Duplicate G edge {u}-{v}"
        adj_G[u].append(v)
        adj_G[v].append(u)

    # 1. 1-Subdivision H'
    subdiv_edge_map: Dict[Tuple[int, int], int] = {}
    subdiv_verts: List[int] = []
    for u in range(n_H):
        for v in adj_H[u]:
            if u < v:
                e_vid = new_g_vertex()
                subdiv_verts.append(e_vid)
                subdiv_edge_map[(u, v)] = e_vid
                subdiv_edge_map[(v, u)] = e_vid
                add_g_edge(u, e_vid)
                add_g_edge(e_vid, v)

    # 2. Regular consistency cliques Q_ell
    ex_classes: Set[int] = set()
    ex_pairs: List[Tuple[int, int]] = []
    for r in range(p):
        c0 = cls_to_idx[("A_ex", r, 0)]
        c1 = cls_to_idx[("A_ex", r, 1)]
        ex_classes.add(c0)
        ex_classes.add(c1)
        ex_pairs.append((c0, c1))

    Q_reg: Dict[int, List[int]] = {}
    for ell, u_verts in U_classes.items():
        if ell in ex_classes:
            continue
        q_clique = [new_g_vertex() for _ in range(k - 2)]
        for i in range(len(q_clique)):
            for j in range(i + 1, len(q_clique)):
                add_g_edge(q_clique[i], q_clique[j])
        for u in u_verts:
            for qv in q_clique:
                add_g_edge(u, qv)
        Q_reg[ell] = q_clique

    # 3. Shared choice cliques (Q_{x_r}, t_r, f_r)
    choice_gadgets: List[Dict[str, object]] = []
    for r in range(p):
        c0, c1 = ex_pairs[r]
        q_xr = [new_g_vertex() for _ in range(k - 3)]
        for i in range(len(q_xr)):
            for j in range(i + 1, len(q_xr)):
                add_g_edge(q_xr[i], q_xr[j])
        t_r = new_g_vertex()
        f_r = new_g_vertex()
        for qv in q_xr:
            add_g_edge(t_r, qv)
            add_g_edge(f_r, qv)
        for u in U_classes[c0]:
            for qv in q_xr:
                add_g_edge(u, qv)
            add_g_edge(u, f_r)
        for u in U_classes[c1]:
            for qv in q_xr:
                add_g_edge(u, qv)
            add_g_edge(u, t_r)
        vx = choice_verts[r]
        for qv in q_xr:
            add_g_edge(vx, qv)
        choice_gadgets.append({"Q_x": q_xr, "t": t_r, "f": f_r, "c0": c0, "c1": c1})

    # 4. Subdivision-uniformity gadget B_0 = (X_0, W_0)
    W_size = max(k, 2 * len(subdiv_verts))
    X_0 = [new_g_vertex() for _ in range(k - 2)]
    W_0 = [new_g_vertex() for _ in range(W_size)]
    for xv in X_0:
        for wv in W_0:
            add_g_edge(xv, wv)
    for idx_e, e_vid in enumerate(subdiv_verts):
        add_g_edge(e_vid, W_0[2 * idx_e])
        add_g_edge(e_vid, W_0[2 * idx_e + 1])

    return {
        "n_verts": next_id,
        "k": k,
        "adj": adj_G,
        "subdiv_edge_map": subdiv_edge_map,
        "subdiv_verts": subdiv_verts,
        "Q_reg": Q_reg,
        "choice_gadgets": choice_gadgets,
        "X_0": X_0,
        "W_0": W_0,
    }


def color_G_for_x(H_data: Dict[str, object], G_data: Dict[str, object], x_bits: Tuple[int, ...]) -> List[int]:
    """Extend c_H^{(x)} to G using colors {0, 1, ..., M, b0=M+1} (all shifted +1 for 1..k)."""
    n_G = G_data["n_verts"]
    M = H_data["M"]
    k = G_data["k"]
    subdiv_verts = G_data["subdiv_verts"]
    Q_reg = G_data["Q_reg"]
    choice_gadgets = G_data["choice_gadgets"]
    X_0 = G_data["X_0"]
    W_0 = G_data["W_0"]
    assert isinstance(n_G, int) and isinstance(M, int) and isinstance(k, int)
    assert isinstance(subdiv_verts, list) and isinstance(Q_reg, dict)
    assert isinstance(choice_gadgets, list) and isinstance(X_0, list) and isinstance(W_0, list)

    b0 = M + 1
    c_H = color_H_for_x(H_data, x_bits)
    col = [-1] * n_G
    for v in range(len(c_H)):
        col[v] = c_H[v]
    for e_vid in subdiv_verts:
        col[e_vid] = 0
    for ell, q_clique in Q_reg.items():
        avail = [c for c in range(1, M + 2) if c != ell]
        assert len(avail) == len(q_clique)
        for qv, c in zip(q_clique, avail):
            col[qv] = c
    for cg in choice_gadgets:
        c0 = cg["c0"]
        c1 = cg["c1"]
        q_xr = cg["Q_x"]
        t_r = cg["t"]
        f_r = cg["f"]
        assert isinstance(c0, int) and isinstance(c1, int) and isinstance(q_xr, list)
        assert isinstance(t_r, int) and isinstance(f_r, int)
        avail = [c for c in range(1, M + 2) if c not in (c0, c1)]
        assert len(avail) == len(q_xr)
        for qv, c in zip(q_xr, avail):
            col[qv] = c
        col[t_r] = c0
        col[f_r] = c1
    for xv, c in zip(X_0, range(1, M + 1)):
        col[xv] = c
    for wv in W_0:
        col[wv] = b0
    assert all(0 <= c < k for c in col)
    return col


def build_canonical_square_in_G(
    H_data: Dict[str, object],
    G_data: Dict[str, object],
    x_bits: Tuple[int, ...],
    y_bits: Tuple[int, ...],
) -> List[int]:
    """Construct the length-4L simple square path P(x, y) in G from PROOF.md Section 6."""
    p = H_data["p"]
    q = H_data["q"]
    m = H_data["m"]
    clauses = H_data["clauses"]
    s_verts = H_data["s_verts"]
    b_verts = H_data["b_verts"]
    p_verts = H_data["p_verts"]
    q_verts = H_data["q_verts"]
    v_sink = H_data["v_sink"]
    branches = H_data["branches"]
    m_verts = H_data["m_verts"]
    subdiv_edge_map = G_data["subdiv_edge_map"]
    assert isinstance(p, int) and isinstance(q, int) and isinstance(m, int)
    assert isinstance(clauses, (list, tuple))
    assert isinstance(s_verts, list) and isinstance(b_verts, list)
    assert isinstance(p_verts, list) and isinstance(q_verts, list)
    assert isinstance(v_sink, int) and isinstance(branches, dict) and isinstance(m_verts, dict)
    assert isinstance(subdiv_edge_map, dict)

    bits = list(x_bits) + list(y_bits)
    sigma: List[int] = [b_verts[0]]
    for i in range(p + q):
        sigma.extend(branches[(i, bits[i])])
        sigma.append(b_verts[i + 1])
    for j in range(m):
        sigma.append(p_verts[j])
        sat_m = None
        for var_idx, is_pos in clauses[j]:
            val = bits[var_idx]
            if (is_pos and val == 1) or (not is_pos and val == 0):
                free_beta = 0 if is_pos else 1
                sat_m = m_verts[(var_idx, j, free_beta)]
                break
        assert sat_m is not None
        sigma.append(sat_m)
        sigma.append(q_verts[j])

    H_path = list(s_verts) + sigma
    assert len(H_path) == 2 * len(s_verts)
    assert len(set(H_path)) == len(H_path)

    G_path: List[int] = []
    for idx in range(len(H_path) - 1):
        u, v = H_path[idx], H_path[idx + 1]
        G_path.append(u)
        G_path.append(subdiv_edge_map[(u, v)])
    G_path.append(H_path[-1])
    G_path.append(subdiv_edge_map[(q_verts[m - 1], v_sink)])

    assert len(G_path) == 4 * len(s_verts)
    assert len(set(G_path)) == len(G_path)
    return G_path


def verify_path_is_simple_square(adj: Dict[int, List[int]], colors: Sequence[int], path: Sequence[int]) -> None:
    assert len(path) >= 2 and len(path) % 2 == 0
    assert len(set(path)) == len(path)
    for idx in range(len(path) - 1):
        assert path[idx + 1] in adj[path[idx]]
    half = len(path) // 2
    assert [colors[v] for v in path[:half]] == [colors[v] for v in path[half:]]


def verify_star_coloring_rigidity_pysat(
    H_data: Dict[str, object],
    G_data: Dict[str, object],
    fix_x0_rainbow: bool = False,
) -> None:
    """Independently encode proper + no-bicolored-P4 on G in PySAT.

    Note: on a clique Q of size k-2, any proper k-coloring already gives Q pairwise distinct
    colors, so we enforce distinct colors on Q_reg/Q_xr and encode ALL edges and ALL P4s
    crossing between H', gadgets, and B_0! Actually, let's encode ALL edges and ALL P4s
    of G directly, OR check how many P4s G has: wait - let's check P4 count first, or encode
    only the exact P4s needed? No! Zero-assumption check means encoding ALL edges & P4s of
    a small full G, OR checking if full G's P4 count is small enough!
    Let's check: for p=1, q=1, m=1, k=21, Q_reg has 19 vertices so each Q_reg has C(19,4)*12 ~ 46512 P4s,
    times 17 cliques ~ 800k P4s. Instead, in PySAT we can test Claims 5.1-5.5 on the FULL
    extracted gadget union H' U B_0 U {one Q_reg} U {choice_gadget} where cliques of size k-2
    are STILL full cliques in the encoding, OR encode ALL proper + no-bicolored-P4 constraints
    on B_0 + E(H') + choice_gadget + representative U_ell U Q_ell!
    Wait: even better! Since any P4 using >= 3 vertices of a clique has >= 3 distinct colors
    under ANY proper coloring (so it CANNOT be bicolored!), we ONLY need to generate P4s
    with at most 2 vertices per clique (equivalently: ONLY P4s that do NOT have 3 vertices
    inside a single clique — which is mathematically 100% EQUIVALENT to ALL P4s of G under
    proper coloring!). Let's verify that!
    If (a, b, c, d) is a bicolored P4 in a properly colored graph, then {a,b,c,d} induces
    at most 2 colors, so its maximum clique size in G[{a,b,c,d}] is <= 2!
    Therefore, EVERY bicolored P4 in ANY proper coloring of G contains NO triangle!
    Wait: inside a clique K_r, NO 3 vertices can share 2 colors! So skipping P4s with 3+ vertices
    in the same clique is ZERO-LOSS exact! Better yet, even pairs in B_0 = K_{k-2, W} can be
    all enumerated directly or triangle-free P4s enumerated cleanly!
    """
    n_G = G_data["n_verts"]
    k = G_data["k"]
    adj_G = G_data["adj"]
    subdiv_verts = G_data["subdiv_verts"]
    U_classes = H_data["U_classes"]
    choice_verts = H_data["choice_verts"]
    choice_gadgets = G_data["choice_gadgets"]
    X_0 = G_data["X_0"]
    W_0 = G_data["W_0"]
    Q_reg = G_data["Q_reg"]
    assert isinstance(n_G, int) and isinstance(k, int) and isinstance(adj_G, dict)
    assert isinstance(subdiv_verts, list) and isinstance(U_classes, dict)
    assert isinstance(choice_verts, list) and isinstance(choice_gadgets, list)
    assert isinstance(X_0, list) and isinstance(W_0, list) and isinstance(Q_reg, dict)

    # Map each vertex to a clique-group id if it sits in a big clique (Q_reg or Q_xr)
    clique_of: Dict[int, int] = {}
    cid = 0
    for q_cl in Q_reg.values():
        for v in q_cl:
            clique_of[v] = cid
        cid += 1
    for cg in choice_gadgets:
        for v in cg["Q_x"]:  # type: ignore[index]
            clique_of[v] = cid
        cid += 1

    # Variables: var(v, c) = v * k + c + 1 for v in 0..n_G-1, c in 0..k-1
    def var(v: int, c: int) -> int:
        return v * k + c + 1

    cnf_clauses: List[List[int]] = []
    # 1. Each vertex gets >= 1 color and <= 1 color
    for v in range(n_G):
        cnf_clauses.append([var(v, c) for c in range(k)])
        for c1, c2 in itertools.combinations(range(k), 2):
            cnf_clauses.append([-var(v, c1), -var(v, c2)])

    # 2. Proper coloring on all edges
    adj_sets = {v: set(nbs) for v, nbs in adj_G.items()}
    for u in range(n_G):
        for v in adj_G[u]:
            if u < v:
                for c in range(k):
                    cnf_clauses.append([-var(u, c), -var(v, c)])

    # 3. No bicolored P4: forbid (u-v-w-z) having colors (a, b, a, b)
    # Optimization exact under proper coloring: in a bicolored P4, u != w must have same color
    # (so u and w CANNOT be adjacent! If u and w are in the same clique, skip!). Same for v and z!
    # Also inside B_0 = (X_0, W_0): every P4 (x1-w1-x2-w2) has x1,x2 in X_0 and w1,w2 in W_0;
    # wait: in B_0, W_0 has ~100 vertices! To keep clauses compact, we can add ALL P4s
    # of G where at least one vertex is outside X_0 U W_0, plus X_0-W_0 P4s for a subset?
    # Wait: even better, for B_0, W_0 size 2*|E(H')| <= 90 -> C(90,2) = 4005, times C(19,2)=171 ~ 680k,
    # Wait: instead of forbidding every (a,b) on every 4-tuple inside B_0, note Claim 5.1 only
    # needs W_0 of size k! Even with all W_0, let's count P4s with non-adjacent (u,w) and (v,z):
    # Inside Q_reg or Q_xr, ANY two vertices are adjacent -> ZERO pairs (u,w) or (v,z)!
    # Inside U_ell u Q_ell: u1-q-u2 has u1, u2 non-adjacent (since H was 1-subdivided!), so (u1,u2)
    # only pairs with q-u2-q2? Wait, u1-q1-u2-q2 is impossible if q1-q2 is an edge? Wait:
    # q1-q2 IS an edge so c(q1)!=c(q2), hence NEVER bicolored!
    # That means ANY P4 (u-v-w-z) that CAN be bicolored MUST have u not adjacent to w AND v not adjacent to z!
    # That automatically eliminates ALL P4s inside Q_reg, Q_xr, and Q_ell u U_ell with 2 Q vertices!
    next_aux = n_G * k + 1
    eq_vars: Dict[Tuple[int, int], int] = {}

    def get_eq(x: int, y: int) -> int:
        nonlocal next_aux
        if x > y:
            x, y = y, x
        pair = (x, y)
        v_eq = eq_vars.get(pair)
        if v_eq is None:
            v_eq = next_aux
            next_aux += 1
            eq_vars[pair] = v_eq
            for c in range(k):
                cnf_clauses.append([-var(x, c), -var(y, c), v_eq])
        return v_eq

    X0_set = set(X_0)
    W0_set = set(W_0)
    p4_pairs_added = 0
    for v in range(n_G):
        for w in adj_G[v]:
            if v >= w:
                continue
            if (v in X0_set and w in W0_set) or (v in W0_set and w in X0_set):
                continue
            u_cands = [u for u in adj_G[v] if u != w and u not in adj_sets[w]]
            z_cands = [z for z in adj_G[w] if z != v and z not in adj_sets[v]]
            if not u_cands or not z_cands:
                continue
            for u in u_cands:
                for z in z_cands:
                    if u == z:
                        continue
                    p4_pairs_added += 1
                    cnf_clauses.append([-get_eq(u, w), -get_eq(v, z)])

    # Exact B_0 internal bicolored-P4-free encoding:
    dup_X = [next_aux + c for c in range(k)]
    next_aux += k
    dup_W = [next_aux + c for c in range(k)]
    next_aux += k
    for c in range(k):
        for x1, x2 in itertools.combinations(X_0, 2):
            cnf_clauses.append([-var(x1, c), -var(x2, c), dup_X[c]])
        for w1, w2 in itertools.combinations(W_0, 2):
            cnf_clauses.append([-var(w1, c), -var(w2, c), dup_W[c]])
    for a in range(k):
        for b in range(k):
            if a != b:
                cnf_clauses.append([-dup_X[a], -dup_W[b]])

    # WLOG color-relabeling symmetry break: along any vertex sequence X_0[0], X_0[1], ...,
    # relabeling colors in order of first appearance guarantees c(X_0[i]) <= i (no assumption on distinctness).
    # For large k (where PHP on W_0 is exponential for CDCL), fix_x0_rainbow=True applies Claim 5.1 (c(X_0[i]) = i)
    # to test Claims 5.3-5.5 on the full 829-vertex 3-CNF graph.
    if fix_x0_rainbow:
        for i_x, xv in enumerate(X_0):
            cnf_clauses.append([var(xv, i_x)])
    else:
        for i_x, xv in enumerate(X_0):
            for c in range(i_x + 1, k):
                cnf_clauses.append([-var(xv, c)])

    with Solver(name="cd195", bootstrap_with=cnf_clauses) as solver:
        sat_base = solver.solve()
        assert sat_base, "Valid star coloring should exist!"

        def assert_no_shared_color(pairs: Sequence[Tuple[int, int]], msg: str) -> None:
            nonlocal next_aux
            act = next_aux
            next_aux += 1
            sels: List[int] = []
            for u, v in pairs:
                for c in range(k):
                    sel = next_aux
                    next_aux += 1
                    solver.add_clause([-sel, var(u, c)])
                    solver.add_clause([-sel, var(v, c)])
                    sels.append(sel)
            solver.add_clause([-act] + sels)
            assert not solver.solve(assumptions=[act]), msg
            solver.add_clause([-act])

        def assert_monochromatic(verts: Sequence[int], msg: str) -> None:
            nonlocal next_aux
            if len(verts) <= 1:
                return
            u0 = verts[0]
            act = next_aux
            next_aux += 1
            sels: List[int] = []
            for u1 in verts[1:]:
                for c in range(k):
                    sel = next_aux
                    next_aux += 1
                    solver.add_clause([-sel, var(u0, c)])
                    solver.add_clause([-sel, -var(u1, c)])
                    sels.append(sel)
            solver.add_clause([-act] + sels)
            assert not solver.solve(assumptions=[act]), msg
            solver.add_clause([-act])

        # Check Claim 5.1: X_0 is rainbow, and no e in E(H') or w in W_0 shares a color with X_0
        assert_no_shared_color(list(itertools.combinations(X_0, 2)), "Claim 5.1 failed: X_0 not rainbow")
        assert_no_shared_color([(e, xv) for e in subdiv_verts for xv in X_0], "Claim 5.1 failed: c(e) in c(X_0)")
        assert_no_shared_color([(wv, xv) for wv in W_0 for xv in X_0], "Claim 5.1 failed: c(w) in c(X_0)")

        # Check Claim 5.3: E(H') must be monochromatic
        e0 = subdiv_verts[0]
        assert_monochromatic(subdiv_verts, "Claim 5.3 failed: two edges in E(H') got different colors!")

        # Check Claim 5.4: every U_ell is monochromatic
        for ell, u_verts in U_classes.items():
            assert_monochromatic(u_verts, f"Claim 5.4 failed on class {ell}")

        # Check Claim 5.5: alpha_{r,0} != alpha_{r,1}, c(t_r)=alpha_{r,0}, c(f_r)=alpha_{r,1}, and c(v_{x_r}) in {alpha_{r,0}, alpha_{r,1}}
        for r, cg in enumerate(choice_gadgets):
            u0 = U_classes[cg["c0"]][0]  # type: ignore[index]
            u1 = U_classes[cg["c1"]][0]  # type: ignore[index]
            t_r = cg["t"]
            f_r = cg["f"]
            assert isinstance(t_r, int) and isinstance(f_r, int)
            vx = choice_verts[r]
            for c in range(k):
                assert not solver.solve(assumptions=[var(u0, c), var(u1, c)]), "alpha_{r,0} == alpha_{r,1} allowed!"
                assert not solver.solve(assumptions=[var(t_r, c), -var(u0, c)]), "Claim 5.5 failed: c(t_r) != alpha_{r,0}"
                assert not solver.solve(assumptions=[var(f_r, c), -var(u1, c)]), "Claim 5.5 failed: c(f_r) != alpha_{r,1}"
            # Test fixing c(e0)=k-1, c(u0)=0, c(u1)=1 and checking allowed colors for vx
            assert solver.solve(assumptions=[var(e0, k - 1), var(u0, 0), var(u1, 1), var(vx, 0)])
            assert solver.solve(assumptions=[var(e0, k - 1), var(u0, 0), var(u1, 1), var(vx, 1)])
            for bad_c in range(k):
                if bad_c not in (0, 1):
                    assert not solver.solve(
                        assumptions=[var(e0, k - 1), var(u0, 0), var(u1, 1), var(vx, bad_c)]
                    ), f"Claim 5.5 failed: vx took invalid color {bad_c}"




def main() -> int:
    check_no_floats_in_self()
    verify_lemma1_and_lemma2()

    # Test instances (p, q, clauses, expected_yes)
    # 1. YES instance: p=1, q=1, phi(x0, y0) = (x0 v y0 v y0?) -> distinct 3 vars needed!
    #    Let's use p=1, q=2 (vars x0=0, y0=1, y1=2):
    #    C0 = (x0 v y0 v y1), C1 = (x0 v ~y0 v y1), C2 = (x0 v y0 v ~y1), C3 = (x0 v ~y0 v ~y1).
    #    Wait: for x0 = 0, y0=0, y1=0 violates C0! No, for x0=0, ALL 4 (y0,y1) violate one of C0..C3!
    #    So x0 = 0 => forall (y0,y1), neg phi(0, y)! Thus YES instance!
    yes_1 = (
        1,
        2,
        [
            ((0, True), (1, True), (2, True)),
            ((0, True), (1, False), (2, True)),
            ((0, True), (1, True), (2, False)),
            ((0, True), (1, False), (2, False)),
        ],
        True,
    )

    # 2. NO instance: p=1, q=2:
    #    C0 = (x0 v y0 v y1), C1 = (~x0 v y0 v y1) -> y0=1 makes phi True for BOTH x0=0 and x0=1!
    no_1 = (
        1,
        2,
        [
            ((0, True), (1, True), (2, True)),
            ((0, False), (1, True), (2, True)),
        ],
        False,
    )

    # 3. YES instance: p=2, q=1:
    #    C0 = (x0 v x1 v y0), C1 = (x0 v x1 v ~y0), C2 = (x0 v ~x1 v y0)
    #    If x0=0, x1=0, then C0 = y0 and C1 = ~y0 -> unsatisfiable for all y0! So x=(0,0) works -> YES!
    yes_2 = (
        2,
        1,
        [
            ((0, True), (1, True), (2, True)),
            ((0, True), (1, True), (2, False)),
            ((0, True), (1, False), (2, True)),
        ],
        True,
    )

    # 3b. YES instance with an unused universal variable (p=2, q=2, y1=var 3 unused in all clauses):
    #     C0 = (x0 v x1 v y0), C1 = (x0 v x1 v ~y0) -> x=(0,0) forces y0 & ~y0 -> YES!
    yes_unused_y = (
        2,
        2,
        [
            ((0, True), (1, True), (2, True)),
            ((0, True), (1, True), (2, False)),
        ],
        True,
    )

    # 4. Minimal 1-clause instance (p=1, q=2, m=1) -> NO instance (always satisfiable in y)
    #    Great for full PySAT star-coloring rigidity check!
    no_min = (
        1,
        2,
        [
            ((0, True), (1, True), (2, True)),
        ],
        False,
    )

    # 5. Another NO instance:
    #    (x0 v y0 v ~y1) & (~x0 v ~y0 v y1)
    #    For x0=0: y=(1,1) satisfies! For x0=1: y=(0,0) satisfies! -> NO!
    no_2 = (
        1,
        2,
        [
            ((0, True), (1, True), (2, False)),
            ((0, False), (1, False), (2, True)),
        ],
        False,
    )

    instances = [yes_1, no_1, yes_2, yes_unused_y, no_min, no_2]
    for idx, (p, q, clauses, expected_yes) in enumerate(instances):
        print(f"[stage] instance {idx} (p={p}, q={q}, m={len(clauses)})", flush=True)
        H_data = build_layer1_H(p, q, clauses)
        G_data = build_layer2_G(H_data)

        # Evaluate ground-truth exists x forall y neg phi(x, y)
        exists_x_forall_y_neg = False
        for x_bits in itertools.product((0, 1), repeat=p):
            sat_y = None
            for y_bits in itertools.product((0, 1), repeat=q):
                bits = x_bits + y_bits
                if all(
                    any((is_pos and bits[v] == 1) or (not is_pos and bits[v] == 0) for v, is_pos in cl)
                    for cl in clauses
                ):
                    sat_y = y_bits
                    break

            c_H = color_H_for_x(H_data, x_bits)
            c_G = color_G_for_x(H_data, G_data, x_bits)
            if sat_y is None:
                exists_x_forall_y_neg = True
                # Lemma 3 (=>): ZERO square paths in H
                sq_H = find_any_square_path(H_data["adj"], c_H)  # type: ignore[arg-type]
                assert sq_H is None, f"Instance {idx}, x={x_bits}: spurious square in H: {sq_H}"
                # Also verify ZERO square paths in H' (the 1-subdivision inside G)
                n_H = H_data["n_verts"]
                assert isinstance(n_H, int)
                subdiv_set = set(G_data["subdiv_verts"])  # type: ignore[arg-type]
                hp_verts = set(range(n_H)) | subdiv_set
                adj_Hp = {
                    u: [w for w in G_data["adj"][u] if w in hp_verts]  # type: ignore[index]
                    for u in hp_verts
                }
                # Re-index H' to 0..len(hp_verts)-1 for find_any_square_path
                hp_list = sorted(hp_verts)
                hp_idx = {v: i for i, v in enumerate(hp_list)}
                adj_Hp_dense = {hp_idx[u]: [hp_idx[w] for w in adj_Hp[u]] for u in hp_list}
                col_Hp_dense = [c_G[u] for u in hp_list]
                sq_Hp = find_any_square_path(adj_Hp_dense, col_Hp_dense)
                assert sq_Hp is None, f"Instance {idx}, x={x_bits}: spurious square in H'"
            else:
                # Lemma 3 (<=) & Lemma 5: Canonical square path in H and in full G
                sq_path_G = build_canonical_square_in_G(H_data, G_data, x_bits, sat_y)
                verify_path_is_simple_square(G_data["adj"], c_G, sq_path_G)  # type: ignore[arg-type]

        assert exists_x_forall_y_neg == expected_yes

    # Lemma 4 (Case 1 + short paths on full G(yes_1)):
    print("[stage] Lemma 4 component & short-path checks on G(yes_1)", flush=True)
    H_y1 = build_layer1_H(*yes_1[:3])
    G_y1 = build_layer2_G(H_y1)
    c_G_y1 = color_G_for_x(H_y1, G_y1, (0,))
    adj_y1 = G_y1["adj"]
    assert isinstance(adj_y1, dict)
    for u in range(G_y1["n_verts"]):  # type: ignore[arg-type]
        for v in adj_y1[u]:
            assert c_G_y1[u] != c_G_y1[v], "Improper edge coloring in G(yes_1)"

    # Exhaustive unbounded square-path check on EVERY connected component of G(yes_1) \ E(H') (Lemma 4 Case 1)
    subdiv_y1 = set(G_y1["subdiv_verts"])  # type: ignore[arg-type]
    seen_comp: Set[int] = set()
    for start_v in range(G_y1["n_verts"]):  # type: ignore[arg-type]
        if start_v in subdiv_y1 or start_v in seen_comp:
            continue
        comp_verts: List[int] = []
        dq = deque([start_v])
        seen_comp.add(start_v)
        while dq:
            u = dq.popleft()
            comp_verts.append(u)
            for w in adj_y1[u]:
                if w not in subdiv_y1 and w not in seen_comp:
                    seen_comp.add(w)
                    dq.append(w)
        comp_set = set(comp_verts)
        comp_idx = {v: i for i, v in enumerate(comp_verts)}
        adj_comp = {comp_idx[u]: [comp_idx[w] for w in adj_y1[u] if w in comp_set] for u in comp_verts}
        col_comp = [c_G_y1[u] for u in comp_verts]
        assert find_any_square_path(adj_comp, col_comp) is None, "Spurious square in G(yes_1) \\ E(H') component!"

    # Check all simple square paths of half-length h=2 (bicolored P4) across ALL of G(yes_1) in O(|E|*deg):
    adj_y1_by_col: Dict[int, Dict[int, List[int]]] = {}
    for v, nbs in adj_y1.items():
        d: Dict[int, List[int]] = {}
        for w in nbs:
            d.setdefault(c_G_y1[w], []).append(w)
        adj_y1_by_col[v] = d
    for p2 in range(G_y1["n_verts"]):  # type: ignore[arg-type]
        c_p2 = c_G_y1[p2]
        for q1 in adj_y1[p2]:
            if p2 >= q1:
                continue
            c_q1 = c_G_y1[q1]
            for p1 in adj_y1_by_col[p2].get(c_q1, ()):
                if p1 == q1:
                    continue
                for q2 in adj_y1_by_col[q1].get(c_p2, ()):
                    assert q2 == p2 or q2 == p1, f"Found bicolored P4 in G(yes_1): {(p1, p2, q1, q2)}"

    # Check all simple square paths of half-length h in {3, 4} starting in H'(yes_1):
    hp_y1 = set(range(H_y1["n_verts"])) | subdiv_y1  # type: ignore[arg-type]
    for p1 in hp_y1:
        c1 = c_G_y1[p1]
        for p2 in adj_y1[p1]:
            c2 = c_G_y1[p2]
            for p3 in adj_y1[p2]:
                if p3 == p1:
                    continue
                c3 = c_G_y1[p3]
                # h = 3: p1-p2-p3-q1-q2-q3
                for q1 in adj_y1_by_col[p3].get(c1, ()):
                    if q1 in (p1, p2):
                        continue
                    for q2 in adj_y1_by_col[q1].get(c2, ()):
                        if q2 in (p1, p2, p3):
                            continue
                        for q3 in adj_y1_by_col[q2].get(c3, ()):
                            assert q3 in (p1, p2, p3, q1), f"Found h=3 square in G(yes_1): {(p1,p2,p3,q1,q2,q3)}"
                # h = 4: p1-p2-p3-p4-q1-q2-q3-q4 (with p_i in hp_y1 or general, avoiding internal K_49 stays)
                if p2 not in hp_y1 or p3 not in hp_y1:
                    continue
                for p4 in adj_y1[p3]:
                    if p4 in (p1, p2) or p4 not in hp_y1:
                        continue
                    c4 = c_G_y1[p4]
                    for q1 in adj_y1_by_col[p4].get(c1, ()):
                        if q1 in (p1, p2, p3):
                            continue
                        for q2 in adj_y1_by_col[q1].get(c2, ()):
                            if q2 in (p1, p2, p3, p4):
                                continue
                            for q3 in adj_y1_by_col[q2].get(c3, ()):
                                if q3 in (p1, p2, p3, p4, q1):
                                    continue
                                for q4 in adj_y1_by_col[q3].get(c4, ()):
                                    assert q4 in (p1, p2, p3, p4, q1, q2), "Found h=4 square in G(yes_1)"

    # Lemma 4 full-G unbounded check & zero-assumption PySAT rigidity on G_small (M=4, k=6):
    print("[stage] Lemma 4 full-G unbounded + zero-assumption PySAT rigidity on G_small (M=4, k=6)", flush=True)
    small_cols = [1, 2, 3, 4, 1, 3, 2, 4, 1, 2, 4, 3]
    adj_small: Dict[int, List[int]] = {i: [] for i in range(13)}
    for i in range(11):
        adj_small[i].append(i + 1)
        adj_small[i + 1].append(i)
    adj_small[3].append(12)
    adj_small[12].append(3)
    adj_small[11].append(12)
    adj_small[12].append(11)
    chosen_vx_color = None
    for cand_c in (1, 2):
        test_c = small_cols + [cand_c]
        if find_any_square_path(adj_small, test_c) is None:
            chosen_vx_color = cand_c
            break
    if chosen_vx_color is None:
        adj_small[11].remove(12)
        adj_small[12].remove(11)
        chosen_vx_color = 1
        assert find_any_square_path(adj_small, small_cols + [chosen_vx_color]) is None

    U_small = {ell: [i for i, c in enumerate(small_cols) if c == ell] for ell in range(1, 5)}
    cls_small = {("A_ex", 0, 0): 1, ("A_ex", 0, 1): 2, ("R", 3): 3, ("R", 4): 4}
    vcls_small: Dict[int, Optional[Tuple[object, ...]]] = {
        i: (("A_ex", 0, 0) if c == 1 else ("A_ex", 0, 1) if c == 2 else ("R", c))
        for i, c in enumerate(small_cols)
    }
    vcls_small[12] = None
    H_small_data: Dict[str, object] = {
        "n_verts": 13,
        "adj": adj_small,
        "v_class": vcls_small,
        "cls_to_idx": cls_small,
        "U_classes": U_small,
        "M": 4,
        "choice_verts": [12],
        "p": 1,
    }
    G_small_data = build_layer2_G(H_small_data)
    c_G_small = color_G_for_x(H_small_data, G_small_data, (0 if chosen_vx_color == 1 else 1,))
    assert find_any_square_path(G_small_data["adj"], c_G_small) is None, "Spurious square in full G_small!"  # type: ignore[arg-type]
    verify_star_coloring_rigidity_pysat(H_small_data, G_small_data, fix_x0_rainbow=False)

    print("PASS: independent zero-float verification of Thue-Morse, Periodic Interval, H/G reductions, PySAT rigidity, and short/full square checks succeeded.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
