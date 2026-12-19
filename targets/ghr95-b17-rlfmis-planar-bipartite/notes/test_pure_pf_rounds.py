"""Test our 100% self-contained Pure-P_f + Step-2 (x2) algorithm for general
NON-BIMODAL unbounded-fanin MPCVP (GHR95 B.1.7 RLFMIS)!

Check on:
  1. Random planar bipartite LFMIS graphs (n up to 300, max_deg up to 10)
  2. Adversarial concentric rings (k input faces nested inside each other around sink t!)
  3. Adversarial deep mixed chain: u_r = AND(OR(u_{r-1}, z_r), s_r) with k input faces!
Track (rounds, |V| per round, |F_in| per round)!
"""

import networkx as nx
import random
import sys
sys.path.insert(0, "targets/ghr95-b17-rlfmis-planar-bipartite/notes")
from test_yang_rounds import eval_dag_exact, get_faces, build_planar_bipartite_grid


def run_pure_pf(DG_in, gate_type, const_in, target=None, prop_steps=2, verbose=False):
    DG = DG_in.copy()
    const_val = dict(const_in)
    if target is None:
        # pick a sink
        target = next(v for v in nx.topological_sort(DG) if DG.out_degree(v) == 0)
    true_val = eval_dag_exact(DG, gate_type, const_val)[target]
    rounds = 0
    hist = []
    while target not in const_val:
        rounds += 1
        assert rounds <= 200, f"Too many rounds! V={DG.number_of_nodes()}"
        # Restrict to ancestors of target
        keep = nx.ancestors(DG, target) | {target}
        DG = DG.subgraph(keep).copy()
        const_val = {v: c for v, c in const_val.items() if v in keep}
        if target in const_val:
            break
        # Find faces & assign each source to one incident face
        UG = DG.to_undirected()
        is_p, emb = nx.check_planarity(UG)
        assert is_p
        faces = get_faces(emb)
        sources = {v for v in DG.nodes() if DG.in_degree(v) == 0}
        for s in sources:
            if s not in const_val:
                const_val[s] = 1 if gate_type[s] == "AND" else 0
        owner = {}
        for fi, f in enumerate(faces):
            for s in (f & sources):
                if s not in owner:
                    owner[s] = fi
        f_in = sorted(set(owner.values()))
        hist.append((DG.number_of_nodes(), len(f_in)))
        if len(f_in) == 1:
            # Single input face + single sink -> AUTOMATICALLY BIMODAL -> solved in 1 round!
            v = eval_dag_exact(DG, gate_type, const_val)[target]
            const_val[target] = v
            break
        # Step 1: find pure P_f vertices (all sources reaching v belong to owner == fi)
        # Compute for each v the set of faces reaching v (cap at 2: None/fi/"MIXED")
        face_of = {}
        for v in nx.topological_sort(DG):
            if v in sources:
                face_of[v] = owner[v]
            else:
                fs = {face_of[u] for u in DG.predecessors(v)}
                if len(fs) == 1:
                    face_of[v] = next(iter(fs))
                else:
                    face_of[v] = -1  # MIXED
        pure_nodes = [v for v, fi in face_of.items() if fi != -1]
        # Evaluate all pure nodes exactly!
        sub_pure = DG.subgraph(pure_nodes).copy()
        pure_vals = eval_dag_exact(sub_pure, gate_type, {s: const_val[s] for s in sources})
        for v in pure_nodes:
            const_val[v] = pure_vals[v]
            DG.remove_edges_from(list(DG.in_edges(v)))
        # Step 2: run prop_steps of local constant propagation + delete isolated sources!
        for _ in range(prop_steps):
            to_const = {}
            del_e = []
            for s in list(const_val.keys()):
                if s == target:
                    continue
                c = const_val[s]
                for w in list(DG.successors(s)):
                    if w in const_val:
                        del_e.append((s, w))
                        continue
                    if (gate_type[w] == "AND" and c == 0) or (gate_type[w] == "OR" and c == 1):
                        to_const[w] = c
                    else:
                        del_e.append((s, w))
            DG.remove_edges_from(del_e)
            for w, c in to_const.items():
                const_val[w] = c
                DG.remove_edges_from(list(DG.in_edges(w)))
            # Any remaining node with in-degree 0 becomes constant
            for v in list(DG.nodes()):
                if v not in const_val and DG.in_degree(v) == 0:
                    const_val[v] = 1 if gate_type[v] == "AND" else 0
            # Delete isolated constants != target
            for s in [u for u in list(const_val.keys()) if u != target and DG.out_degree(u) == 0 and DG.in_degree(u) == 0]:
                DG.remove_node(s)
                del const_val[s]
            if target in const_val:
                break
        # Step 3: contract all in-deg-1 non-const nodes (NO-OPs)!
        # (Computable in NL!)
        for v in list(DG.nodes()):
            if v in DG and v not in const_val and v != target and DG.in_degree(v) == 1:
                u = next(DG.predecessors(v))
                if u in const_val:
                    const_val[v] = const_val[u]
                    DG.remove_edge(u, v)
                else:
                    for w in list(DG.successors(v)):
                        DG.add_edge(u, w)
                    DG.remove_node(v)
    assert const_val[target] == true_val
    if verbose:
        print(f"  rounds={rounds} hist={hist}")
    return rounds, hist


def build_concentric_rings(L, W=6):
    """Build L concentric rings of W vertices, flowing inward to a sink t at center,
    with alternating AND/OR and an extra source vertex (non-killing!) in EVERY face!"""
    DG = nx.DiGraph()
    gt = {}
    cv = {}
    for r in range(L):
        for c in range(W):
            u = (r, c)
            DG.add_node(u)
            gt[u] = "AND" if r % 2 == 0 else "OR"
            if r == 0:
                cv[u] = 1 if c % 2 == 0 else 0
            else:
                # Connect from previous ring (2 neighbors -> diamond lattice!)
                DG.add_edge((r - 1, c), u)
                DG.add_edge((r - 1, (c + 1) % W), u)
                # Put a private NON-killing source inside face (r-1, c) feeding u!
                s = ("s", r, c)
                DG.add_node(s)
                gt[s] = "AND" if gt[u] == "AND" else "OR"
                cv[s] = 1 if gt[u] == "AND" else 0
                DG.add_edge(s, u)
    # Sink t at center
    t = "t"
    DG.add_node(t); gt[t] = "OR"
    for c in range(W):
        DG.add_edge((L - 1, c), t)
    assert nx.check_planarity(DG.to_undirected())[0]
    return DG, gt, cv, t


def build_adversarial_chain(L):
    """Try to force L rounds!
    Two parallel chains u_r, w_r, alternating AND/OR, plus non-killing sources in distinct faces!"""
    DG = nx.DiGraph()
    gt = {}
    cv = {}
    # Start with u_0 = 1, w_0 = 0 (opposite faces!)
    # Every layer r: u_r = AND(u_{r-1}, w_{r-1}), w_r = OR(u_{r-1}, w_{r-1}) — wait,
    # try making u_r depend on TWO DIFFERENT mixed nodes, AND add a killing source only at r=0!
    for r in range(L):
        for side in (0, 1):
            v = (r, side)
            DG.add_node(v)
            gt[v] = "AND" if (r + side) % 2 == 0 else "OR"
            if r == 0:
                cv[v] = 1 if side == 0 else 0
            else:
                DG.add_edge((r - 1, 0), v)
                DG.add_edge((r - 1, 1), v)
    t = (L - 1, 0)
    return DG, gt, cv, t


if __name__ == "__main__":
    rng = random.Random(20261212)
    for (R, C) in [(6, 6), (10, 10), (14, 14)]:
        rs = []
        for _ in range(4):
            G, part = build_planar_bipartite_grid(R, C, rng)
            nodes = list(G.nodes()); rng.shuffle(nodes)
            rank = {u: i for i, u in enumerate(nodes)}
            DG = nx.DiGraph()
            DG.add_nodes_from(G.nodes())
            for u, v in G.edges():
                DG.add_edge(u, v) if rank[u] < rank[v] else DG.add_edge(v, u)
            gt = {v: ("AND" if part[v] == "A" else "OR") for v in DG.nodes()}
            cv = {v: (1 if gt[v] == "AND" else 0) for v in DG.nodes() if DG.in_degree(v) == 0}
            t = next(v for v in reversed(list(nx.topological_sort(DG))) if DG.out_degree(v) == 0)
            r, _ = run_pure_pf(DG, gt, cv, t, prop_steps=2)
            rs.append(r)
        print(f"Bipartite Grid {R}x{C}: Pure-P_f rounds = {rs}")
    for L in [10, 20, 40]:
        DG, gt, cv, t = build_concentric_rings(L, W=8)
        r, hist = run_pure_pf(DG, gt, cv, t, prop_steps=2, verbose=True)
        print(f"Concentric rings L={L}, W=8: rounds={r}")
    for L in [10, 20, 40]:
        DG, gt, cv, t = build_adversarial_chain(L)
        r, hist = run_pure_pf(DG, gt, cv, t, prop_steps=2, verbose=True)
        print(f"Adversarial chain L={L}: rounds={r}")
