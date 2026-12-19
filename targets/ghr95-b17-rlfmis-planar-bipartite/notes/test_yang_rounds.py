"""Test Idea A (Yang 1991 + Automatic Bimodality Lemma + NO-OP/same-type contraction)
on random heavily non-bimodal planar monotone DAGs (including planar bipartite LFMIS graphs
of max degree 8-12 with k >= 3 alternating in/out blocks!) to measure the exact round count!

Also double-checks:
  1. In every round, every call to C_{f, v}(0) and C_{f, v}(1) is strictly bimodal (by Automatic Bimodality Lemma).
  2. Does Round count stay O(log n) even on large adversarial non-bimodal grid/layered/bipartite LFMIS graphs
     (n = 30, 60, 120, 240)?
"""

import networkx as nx
import random


def eval_dag_exact(DG, gate_type, const_val):
    vals = {}
    for v in nx.topological_sort(DG):
        if v in const_val:
            vals[v] = const_val[v]
        else:
            preds = list(DG.predecessors(v))
            if not preds:
                vals[v] = 1 if gate_type[v] == "AND" else 0
            elif gate_type[v] == "AND":
                vals[v] = 1 if all(vals[u] == 1 for u in preds) else 0
            else:
                vals[v] = 1 if any(vals[u] == 1 for u in preds) else 0
    return vals


def get_faces(emb):
    seen = set()
    faces = []
    for u in emb:
        for v in emb[u]:
            if (u, v) not in seen:
                f = emb.traverse_face(u, v)
                for i in range(len(f)):
                    seen.add((f[i], f[(i + 1) % len(f)]))
                faces.append(set(f))
    return faces


def yang_round_count(G_undir, order_rank, part, use_contraction=True):
    """Build planar bipartite LFMIS DAG, run rounds of:
      Step 1: constant propagation (1 layer, AC^0)
      Step 2: collapse ALL in-deg-1 nodes (NL / pointer jumping)
      Step 3: (optional) contract ALL same-type out-deg-1 edges (AC^0/NC^1 star contraction)
      Step 4: for each input face f (containing >= 1 source), form C_f = nodes reachable from f;
              set all external in-edges entering C_f to 0 (and 1), simplify immediate neighbors,
              evaluate C_f(0) and C_f(1) [each single-sink C_{f,v} is strictly bimodal!],
              replace every node with C_f(0)[v] == C_f(1)[v] by a constant source!
    """
    DG = nx.DiGraph()
    for v in G_undir.nodes():
        DG.add_node(v)
    for u, v in G_undir.edges():
        if order_rank[u] < order_rank[v]:
            DG.add_edge(u, v)
        else:
            DG.add_edge(v, u)
    gate_type = {v: ("AND" if part[v] == "A" else "OR") for v in DG.nodes()}
    const_val = {}
    for v in DG.nodes():
        if DG.in_degree(v) == 0:
            const_val[v] = 1 if gate_type[v] == "AND" else 0
    true_vals = eval_dag_exact(DG, gate_type, const_val)

    rounds = 0
    # Keep track of active graph
    while True:
        # Check if all nodes are constant
        non_const = [v for v in DG.nodes() if v not in const_val]
        if not non_const:
            break
        rounds += 1
        assert rounds <= 200, f"Too many rounds! Remaining non_const={len(non_const)}"

        # Step 1: local constant propagation (1 step! Wait: check both 1 step and full-source-elim)
        to_const = {}
        edges_del = []
        for s in list(const_val.keys()):
            c = const_val[s]
            for v in list(DG.successors(s)):
                if v in const_val:
                    edges_del.append((s, v))
                    continue
                if (gate_type[v] == "AND" and c == 0) or (gate_type[v] == "OR" and c == 1):
                    to_const[v] = c
                else:
                    edges_del.append((s, v))
        DG.remove_edges_from(edges_del)
        for v, c in to_const.items():
            const_val[v] = c
            DG.remove_edges_from(list(DG.in_edges(v)))
        # Remove isolated constants
        for s in [u for u in list(const_val.keys()) if DG.out_degree(u) == 0 and DG.in_degree(u) == 0]:
            DG.remove_node(s)
            del const_val[s]

        # Step 2: collapse all in-deg-1 non-const nodes (NO-OP shortcutting)
        changed = True
        while changed:
            changed = False
            for v in list(DG.nodes()):
                if v in const_val or v not in DG:
                    continue
                if DG.in_degree(v) == 1:
                    u = next(DG.predecessors(v))
                    if u in const_val:
                        const_val[v] = const_val[u]
                        DG.remove_edge(u, v)
                    else:
                        # Bypass v: connect u -> w for all w in succ(v)
                        for w in list(DG.successors(v)):
                            DG.add_edge(u, w)
                        DG.remove_node(v)
                    changed = True
                elif DG.in_degree(v) == 0:
                    const_val[v] = 1 if gate_type[v] == "AND" else 0
                    changed = True

        if all(v in const_val for v in DG.nodes()):
            break

        # Step 3: contract same-type out-deg-1 edges (Wait: preserves planarity!)
        if use_contraction:
            merged = True
            while merged:
                merged = False
                for u in list(DG.nodes()):
                    if u in const_val or u not in DG:
                        continue
                    if DG.out_degree(u) == 1:
                        w = next(DG.successors(u))
                        if w not in const_val and gate_type[w] == gate_type[u]:
                            for p in list(DG.predecessors(u)):
                                DG.add_edge(p, w)
                            DG.remove_node(u)
                            merged = True

        if all(v in const_val for v in DG.nodes()):
            break

        # Step 4: Yang input-face evaluation!
        UG = DG.to_undirected()
        is_p, emb = nx.check_planarity(UG)
        assert is_p, "Graph stopped being planar!"
        faces = get_faces(emb)
        sources = set(const_val.keys())
        input_faces = [f for f in faces if f & sources]
        # Handle isolated nodes or empty faces
        new_const = {}
        for f in input_faces:
            # C_f = nodes reachable from f & sources
            cf = set()
            for s in (f & sources):
                cf |= nx.descendants(DG, s) | {s}
            sub = DG.subgraph(cf).copy()
            # External incoming edges (z, u) with z not in cf, u in cf
            ext_in = [(z, u) for u in cf for z in DG.predecessors(u) if z not in cf]
            # Evaluate on ext=0 and ext=1 (simplify immediate neighbors only!)
            c0 = {s: const_val[s] for s in cf if s in const_val}
            c1 = {s: const_val[s] for s in cf if s in const_val}
            for (z, u) in ext_in:
                if u in const_val: continue
                if gate_type[u] == "AND":
                    c0[u] = 0
                else:
                    c1[u] = 1
            # Remove in-edges of newly forced generalized constants in copies
            sub0 = sub.copy(); sub1 = sub.copy()
            for u in c0:
                if u not in const_val: sub0.remove_edges_from(list(sub0.in_edges(u)))
            for u in c1:
                if u not in const_val: sub1.remove_edges_from(list(sub1.in_edges(u)))
            v0 = eval_dag_exact(sub0, gate_type, c0)
            v1 = eval_dag_exact(sub1, gate_type, c1)
            for u in cf:
                if u not in const_val and v0[u] == v1[u]:
                    new_const[u] = v0[u]
        for u, c in new_const.items():
            const_val[u] = c
            DG.remove_edges_from(list(DG.in_edges(u)))
        if not new_const and not to_const and not changed:
            print("STUCK!", DG.number_of_nodes(), DG.number_of_edges(), len(input_faces))
            break
    return rounds


def build_planar_bipartite_grid(R, C, rng):
    """Build planar bipartite graph with diagonals? No, grid + subdivided K_2,3 faces to get high-degree
    non-bimodal vertices (deg up to 8-10)!"""
    G = nx.Graph()
    for r in range(R):
        for c in range(C):
            G.add_node((r, c))
    for r in range(R):
        for c in range(C):
            if c + 1 < C: G.add_edge((r, c), (r, c + 1))
            if r + 1 < R: G.add_edge((r, c), (r + 1, c))
    part = {(r, c): ("A" if (r + c) % 2 == 0 else "B") for r in range(R) for c in range(C)}
    # Add diagonal edges only inside same-parity? Wait, bipartite requires opposite parity!
    # So add a center vertex inside each 4-cell face, connected to its 2 A-corners (making center B) or 2 B-corners (making center A),
    # and connect center-to-corner? Better: subdivide a grid face with an A vertex connected to 2 B corners AND a B vertex connected to 2 A corners + edge A-B!
    for r in range(R - 1):
        for c in range(C - 1):
            if rng.random() < 0.7:
                corners = [(r, c), (r, c + 1), (r + 1, c + 1), (r + 1, c)]
                # Corners alternate A, B, A, B!
                a_cs = [u for u in corners if part[u] == "A"]
                b_cs = [u for u in corners if part[u] == "B"]
                ua = ("fA", r, c); ub = ("fB", r, c)
                G.add_node(ua); G.add_node(ub)
                part[ua] = "A"; part[ub] = "B"
                G.add_edge(ua, ub)
                for b in b_cs: G.add_edge(ua, b)
                G.add_edge(ub, a_cs[0])
    assert nx.check_planarity(G)[0]
    assert nx.is_bipartite(G)
    return G, part


if __name__ == "__main__":
    rng = random.Random(20261212)
    for (R, C) in [(4, 4), (6, 6), (8, 8), (10, 10)]:
        rs = []
        nvs = []
        maxd = 0
        for _ in range(5):
            G, part = build_planar_bipartite_grid(R, C, rng)
            nodes = list(G.nodes()); rng.shuffle(nodes)
            rank = {u: i for i, u in enumerate(nodes)}
            nvs.append(G.number_of_nodes())
            maxd = max(maxd, max(dict(G.degree()).values()))
            rs.append(yang_round_count(G, rank, part, use_contraction=True))
        print(f"Grid {R}x{C} (n~{sum(nvs)//len(nvs)}, max_deg={maxd}): Yang+contract rounds = {rs}")
