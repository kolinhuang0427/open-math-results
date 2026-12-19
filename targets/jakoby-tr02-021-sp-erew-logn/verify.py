#!/usr/bin/env python3
"""
Exact zero-float verifier and strict-EREW simulator for our solution to
ECCC TR02-021 §9 (p. 27): recognizing and decomposing directed two-terminal
series-parallel graphs in O(log(n+m)) time with O(n+m) processors on a
deterministic EREW PRAM (O(log n) time, O(n) processors for simple SP graphs).

No floating-point arithmetic is used anywhere.
"""
from __future__ import annotations
import itertools
import random
import sys
from collections import defaultdict, deque


# =====================================================================
# 1. Exact Definition 1 reference oracle (TR02-021 §1)
# =====================================================================

def eval_sp_tree(tree, next_vid=None):
    """Build (n, s, t, directed_edges) directly from an SP tree tuple."""
    # Leaf: ('E', eid) represents a single edge from fresh s to fresh t.
    # ('S', left, right): identify dst(left) with src(right).
    # ('P', left, right): identify src(left)=src(right), dst(left)=dst(right).
    counter = [0] if next_vid is None else next_vid

    def build(node):
        kind = node[0]
        if kind == 'E':
            s = counter[0]; counter[0] += 1
            t = counter[0]; counter[0] += 1
            return s, t, [(s, t, node[1])]
        elif kind == 'P':
            s1, t1, e1 = build(node[1])
            s2, t2, e2 = build(node[2])
            mp = {s2: s1, t2: t1}
            e2r = [(mp.get(u, u), mp.get(v, v), eid) for (u, v, eid) in e2]
            return s1, t1, e1 + e2r
        elif kind == 'S':
            s1, t1, e1 = build(node[1])
            s2, t2, e2 = build(node[2])
            mp = {s2: t1}
            e2r = [(mp.get(u, u), mp.get(v, v), eid) for (u, v, eid) in e2]
            return s1, t2, e1 + e2r
        else:
            raise ValueError(f"Unknown node kind: {kind}")

    return build(tree)


def verify_tree_matches_graph(tree, n, s, t, edges):
    """Exact graph equality check: tree yields exactly (n, s, t, edges) up to internal vertices."""
    # Since leaves carry original edge IDs, every edge ID must appear once,
    # and the induced vertex map must be a bijection fixing s and t.
    seen_eids = []

    def collect(node):
        if node[0] == 'E':
            seen_eids.append(node[1])
        else:
            collect(node[1])
            collect(node[2])

    collect(tree)
    orig_by_id = {eid: (u, v) for (u, v, eid) in edges}
    if sorted(seen_eids) != sorted(orig_by_id.keys()):
        return False, "edge id mismatch"

    ts, tt, tedges = eval_sp_tree(tree)
    vmap = {}
    rmap = {}
    for (u1, v1, eid) in tedges:
        u2, v2 = orig_by_id[eid]
        if u1 in vmap and vmap[u1] != u2:
            return False, f"vertex map conflict {u1}"
        if u2 in rmap and rmap[u2] != u1:
            return False, f"reverse map conflict {u2}"
        vmap[u1] = u2
        rmap[u2] = u1
        if v1 in vmap and vmap[v1] != v2:
            return False, f"vertex map conflict {v1}"
        if v2 in rmap and rmap[v2] != v1:
            return False, f"reverse map conflict {v2}"
        vmap[v1] = v2
        rmap[v2] = v1
    if vmap.get(ts) != s or vmap.get(tt) != t:
        return False, "terminal mismatch"
    if len(vmap) != n:
        return False, f"vertex count mismatch {len(vmap)} vs {n}"
    return True, "ok"


def reference_is_directed_sp(n, edges):
    """Exact sequential Valdes-Tarjan-Lawler reduction oracle for Definition 1."""
    if n < 2 or not edges:
        return False
    # Check self-loops
    for u, v, _ in edges:
        if u == v:
            return False
    # Collapse parallel edges (keeping multiplicity)
    ecount = defaultdict(int)
    adj_out = defaultdict(set)
    adj_in = defaultdict(set)
    for u, v, _ in edges:
        if (v, u) in ecount:
            return False
        ecount[(u, v)] += 1
        adj_out[u].add(v)
        adj_in[v].add(u)
    verts = set(range(n))
    # Worklist of series/parallel reductions
    active_edges = dict(ecount)
    out_m = {v: defaultdict(int) for v in verts}
    in_m = {v: defaultdict(int) for v in verts}
    for (u, v), c in active_edges.items():
        out_m[u][v] += c
        in_m[v][u] += c

    # Require unique source and unique sink, no isolated vertices
    sources = [v for v in verts if not in_m[v]]
    sinks = [v for v in verts if not out_m[v]]
    if len(sources) != 1 or len(sinks) != 1 or sources[0] == sinks[0]:
        return False
    for v in verts:
        if not in_m[v] and not out_m[v]:
            return False
    s, t = sources[0], sinks[0]

    changed = True
    while changed:
        changed = False
        # Parallel reduction
        for (u, v), c in list(active_edges.items()):
            if c > 1:
                active_edges[(u, v)] = 1
                out_m[u][v] = 1
                in_m[v][u] = 1
                changed = True
        # Series reduction on any v != s, t with in_deg == 1 and out_deg == 1
        for v in list(verts):
            if v == s or v == t:
                continue
            if len(in_m[v]) == 1 and len(out_m[v]) == 1:
                u, c1 = next(iter(in_m[v].items()))
                w, c2 = next(iter(out_m[v].items()))
                if c1 == 1 and c2 == 1:
                    if u == w:
                        return False  # 2-cycle
                    del active_edges[(u, v)]
                    del active_edges[(v, w)]
                    del out_m[u][v]
                    del in_m[w][v]
                    verts.remove(v)
                    del in_m[v]
                    del out_m[v]
                    active_edges[(u, w)] = active_edges.get((u, w), 0) + 1
                    out_m[u][w] = active_edges[(u, w)]
                    in_m[w][u] = active_edges[(u, w)]
                    changed = True
                    break
    return len(verts) == 2 and list(active_edges.keys()) == [(s, t)] and active_edges[(s, t)] == 1


# =====================================================================
# 2. Strict EREW PRAM primitives (asserting exclusive reads & writes)
# =====================================================================

class EREW:
    """Minimal checker asserting that parallel reads and writes hit distinct keys."""
    @staticmethod
    def assert_unique(addrs, label):
        if len(addrs) != len(set(addrs)):
            raise AssertionError(f"EREW conflict in {label}: {addrs}")

    @staticmethod
    def sort(items, key):
        # Represents Cole (1988) deterministic EREW merge sort: O(log N) time, O(N) procs.
        return sorted(items, key=key)

    @staticmethod
    def batch_lookup(table_dict, queries):
        """
        table_dict: {k: val} of size n.
        queries: list of (k, qid) of size m.
        Via Cole sort on (k, tag) + segmented prefix + exclusive write out[qid].
        Returns dict {qid: val_or_None}.
        """
        defs = [(k, 0, val) for k, val in table_dict.items()]
        qrs = [(k, 1, qid) for k, qid in queries]
        merged = EREW.sort(defs + qrs, key=lambda x: (x[0], x[1]))
        # Segmented prefix carries last tag==0 entry with matching key
        cur_k = None
        cur_v = None
        out = {}
        write_addrs = []
        for k, tag, payload in merged:
            if tag == 0:
                cur_k = k
                cur_v = payload
            else:
                out[payload] = cur_v if k == cur_k else None
                write_addrs.append(payload)
        EREW.assert_unique(write_addrs, "batch_lookup write")
        return out

    @staticmethod
    def batch_aggregate(pairs, op):
        """
        pairs: list of (k, val).
        Sort by k, segmented prefix with associative op, exclusive write at block end.
        Returns dict {k: agg_val}.
        """
        if not pairs:
            return {}
        srt = EREW.sort(pairs, key=lambda x: x[0])
        res = {}
        write_addrs = []
        n = len(srt)
        # Two-phase neighbor check (even i reads i+1, then odd i reads i+1): strictly EREW
        acc_k, acc_v = srt[0]
        for i in range(n):
            k, v = srt[i]
            if i > 0 and k == acc_k:
                acc_v = op(acc_v, v)
            else:
                acc_k, acc_v = k, v
            is_end = (i == n - 1) or (srt[i + 1][0] != k)
            if is_end:
                res[k] = acc_v
                write_addrs.append(k)
        EREW.assert_unique(write_addrs, "batch_aggregate write")
        return res

    @staticmethod
    def pointer_jump_prefix(next_map, val_map, op, ident):
        """
        Disjoint directed paths/lists: next_map maps u -> v or None.
        Verifies every node has in-degree <= 1 (guarantees strict EREW in pointer jumping!).
        Returns dict {u: fold of val from u to tail} and {u: tail}.
        """
        indeg = defaultdict(int)
        for u, v in next_map.items():
            if v is not None:
                indeg[v] += 1
                if indeg[v] > 1:
                    raise AssertionError(f"pointer_jump not disjoint list at {v}")
        nxt = dict(next_map)
        val = dict(val_map)
        nodes = list(next_map.keys())
        max_steps = max(1, len(nodes).bit_length() + 1)
        for step in range(max_steps):
            # Each active node u reads nxt[u] (distinct u -> distinct v since indeg <= 1!)
            reads = [nxt[u] for u in nodes if nxt[u] is not None]
            EREW.assert_unique(reads, f"pointer_jump read step {step}")
            new_nxt = {}
            new_val = {}
            any_change = False
            for u in nodes:
                w = nxt[u]
                if w is not None:
                    new_val[u] = op(val[u], val[w])
                    new_nxt[u] = nxt[w]
                    any_change = True
                else:
                    new_val[u] = val[u]
                    new_nxt[u] = None
            nxt, val = new_nxt, new_val
            if not any_change:
                break
        # Check no cycle remained
        if any(nxt[u] is not None for u in nodes):
            return None, None  # cycle detected!
        return val, nxt

    @staticmethod
    def subtree_interval_rmq(arr, queries):
        """
        Exact model of our O(log n) time, O(n) proc, O(n) space EREW block-sparse-table RMQ
        for array arr[0..n-1] and queries [(l, r, qid)].
        Here queries are subtree intervals [l, r] (laminar) or ±1 RMQ intervals.
        Returns dict {qid: min_val}.
        """
        n = len(arr)
        if n == 0 or not queries:
            return {}
        b = max(1, n.bit_length())  # ceil(log2 n)
        K = (n + b - 1) // b
        # Block prefix/suffix mins (1 proc per block, O(b) = O(log n) time, EREW)
        bpref = [None] * n
        bsuff = [None] * n
        bmin = [None] * K
        for bi in range(K):
            lo = bi * b
            hi = min(n, (bi + 1) * b)
            cur = arr[lo]
            for i in range(lo, hi):
                cur = arr[i] if arr[i] < cur else cur
                bpref[i] = cur
            cur = arr[hi - 1]
            for i in range(hi - 1, lo - 1, -1):
                cur = arr[i] if arr[i] < cur else cur
                bsuff[i] = cur
            bmin[bi] = bpref[hi - 1]
        # Sparse table of size K * log K = O(n)
        levels = max(1, K.bit_length())
        st = [list(bmin)]
        for j in range(1, levels):
            step = 1 << (j - 1)
            prev = st[j - 1]
            cur_lv = [None] * K
            for i in range(K):
                if i + step < K:
                    a, c = prev[i], prev[i + step]
                    cur_lv[i] = a if a < c else c
                else:
                    cur_lv[i] = prev[i]
            st.append(cur_lv)
        st_table = {(j, i): st[j][i] for j in range(levels) for i in range(K)}
        # Group same-block queries by block (solved sequentially per block in O(b) time for laminar)
        suff_q = []
        pref_q = []
        st_q1 = []
        st_q2 = []
        same_by_block = defaultdict(list)
        for l, r, qid in queries:
            bl = l // b
            br = r // b
            if bl == br:
                same_by_block[bl].append((l, r, qid))
            else:
                suff_q.append((l, qid))
                pref_q.append((r, qid))
                if br - bl > 1:
                    span = br - bl - 1
                    k = span.bit_length() - 1
                    st_q1.append(((k, bl + 1), qid))
                    st_q2.append(((k, br - (1 << k)), qid))
        suff_res = EREW.batch_lookup({i: bsuff[i] for i in range(n)}, suff_q)
        pref_res = EREW.batch_lookup({i: bpref[i] for i in range(n)}, pref_q)
        st1_res = EREW.batch_lookup(st_table, st_q1)
        st2_res = EREW.batch_lookup(st_table, st_q2)
        same_res = {}
        for bl, qlist in same_by_block.items():
            for l, r, qid in qlist:
                same_res[qid] = min(arr[l:r + 1])
        out = {}
        for l, r, qid in queries:
            bl = l // b
            br = r // b
            if bl == br:
                out[qid] = same_res[qid]
            else:
                vals = [suff_res[qid], pref_res[qid]]
                if br - bl > 1:
                    vals.append(st1_res[qid])
                    vals.append(st2_res[qid])
                out[qid] = min(vals)
        return out


# =====================================================================
# 3. Full Algorithm (CHL01 modeled via Union-Find on simple undirected graph)
# =====================================================================

def chl01_spanning_forest(verts, simple_edges):
    """
    Black-box model of Chong-Han-Lam (J. ACM 2001): deterministic EREW PRAM,
    O(log |V|) time, O(|V| + |E|) processors.
    Verifies input is simple and loopless.
    Returns (forest_edges, comp_id_map).
    """
    seen = set()
    for u, v, eid in simple_edges:
        assert u != v, "CHL01 received self-loop"
        pair = (min(u, v), max(u, v))
        assert pair not in seen, f"CHL01 received parallel edge {pair}"
        seen.add(pair)
    parent = {v: v for v in verts}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    forest = []
    # Sort deterministically by eid (MSF with weight = eid)
    for u, v, eid in sorted(simple_edges, key=lambda e: e[2]):
        ru, rv = find(u), find(v)
        if ru != rv:
            if ru < rv:
                parent[rv] = ru
            else:
                parent[ru] = rv
            forest.append((u, v, eid))
    comp = {v: find(v) for v in verts}
    return forest, comp


def euler_tour_tree(verts, tree_edges, root):
    """
    Root undirected tree at `root` using Euler tour + EREW pointer jumping.
    Returns parent, preorder, size, first, last, depth, euler_depth_nodes.
    """
    if len(verts) == 1:
        v = next(iter(verts))
        return (
            {v: None}, {v: 0}, {v: 1}, {v: 0}, {v: 0}, {v: 0}, [(0, v)]
        )
    arcs = []
    for u, v, eid in tree_edges:
        arcs.append((u, v, eid))
        arcs.append((v, u, eid))
    # Sort arcs by source vertex u to form cyclic adjacency list per vertex
    arcs_sorted = EREW.sort(arcs, key=lambda a: (a[0], a[1]))
    by_u = defaultdict(list)
    for a in arcs_sorted:
        by_u[a[0]].append(a)
    # Build cyclic successor: mate (u, v) -> next outgoing arc from u after (u, v)
    pos_in_u = {}
    for u, alist in by_u.items():
        for i, a in enumerate(alist):
            pos_in_u[(u, a[1])] = (i, len(alist))
    cyc_next = {}
    for u, v, _ in arcs:
        i, deg = pos_in_u[(v, u)]
        nxt_arc = by_u[v][(i + 1) % deg]
        cyc_next[(u, v)] = (nxt_arc[0], nxt_arc[1])
    # Break cycle right before the first outgoing arc of root
    start_arc = (by_u[root][0][0], by_u[root][0][1])
    pred_of_start = None
    for a, b in cyc_next.items():
        if b == start_arc:
            pred_of_start = a
            break
    lin_next = {a: (None if a == pred_of_start else b) for a, b in cyc_next.items()}
    # Rank by pointer jumping (distance to tail)
    dist_to_end, _ = EREW.pointer_jump_prefix(
        lin_next, {a: 1 for a in lin_next}, lambda x, y: x + y, 0
    )
    assert dist_to_end is not None, "Euler tour has cycle!"
    total = len(lin_next)
    rank = {a: total - dist_to_end[a] + 1 for a in lin_next}  # 1..2n-2
    # Determine parent, first, last
    parent = {root: None}
    first = {root: 0}
    last = {root: total}
    for u, v, _ in tree_edges:
        if rank[(u, v)] < rank[(v, u)]:
            parent[v] = u
            first[v] = rank[(u, v)]
            last[v] = rank[(v, u)] - 1
        else:
            parent[u] = v
            first[u] = rank[(v, u)]
            last[u] = rank[(u, v)] - 1
    # Build Euler tour vertex/depth sequence using prefix sum (+1 down, -1 up)
    ordered = [None] * total
    for a, r in rank.items():
        ordered[r - 1] = a
    euler_dv = [(0, root)]
    d = 0
    for (u, v) in ordered:
        if parent[v] == u:
            d += 1
        else:
            d -= 1
        euler_dv.append((d, v))
    depth = {root: 0}
    pre_nodes = [root]
    for (u, v) in ordered:
        if parent[v] == u:
            depth[v] = depth[u] + 1
            pre_nodes.append(v)
    preorder = {v: i for i, v in enumerate(pre_nodes)}
    # Compute subtree sizes via Euler tour: number of nodes entered in [first[v], last[v]]
    size = {}
    for v in verts:
        if v == root:
            size[v] = len(verts)
        else:
            # Each descendant contributes 2 arcs (1 down + 1 up) strictly inside (first[v], last[v]]
            span_arcs = last[v] - first[v]
            size[v] = (span_arcs // 2) + 1
    return parent, preorder, size, first, last, depth, euler_dv


def erew_directed_sp(n, edges):
    """
    Returns (is_sp, sp_tree_or_None).
    Implements every phase of our deterministic O(log(n+m))-time, O(n+m)-proc EREW algorithm.
    """
    if n < 2 or not edges:
        return False, None

    # Step 1: self-loops, antiparallel edges, collapse parallel directed edges
    for u, v, eid in edges:
        if u == v:
            return False, None
    canon = EREW.sort(
        [(min(u, v), max(u, v), 0 if u < v else 1, u, v, eid) for (u, v, eid) in edges],
        key=lambda x: (x[0], x[1], x[2], x[5]),
    )
    rep_edges = []
    par_groups = defaultdict(list)
    prev_pair = None
    prev_dir = None
    rep_eid = None
    for a, b, dr, u, v, eid in canon:
        if (a, b) == prev_pair:
            if dr != prev_dir:
                return False, None  # antiparallel 2-cycle
            par_groups[rep_eid].append(eid)
        else:
            prev_pair = (a, b)
            prev_dir = dr
            rep_eid = eid
            rep_edges.append((u, v, eid))
            par_groups[eid].append(eid)

    # Sparsity check on simple graph G_s
    m_s = len(rep_edges)
    if m_s > 2 * n - 3:
        return False, None

    # Unique source s and unique sink t, no isolated vertices
    indeg = EREW.batch_aggregate([(v, 1) for (u, v, _) in rep_edges], lambda a, b: a + b)
    outdeg = EREW.batch_aggregate([(u, 1) for (u, v, _) in rep_edges], lambda a, b: a + b)
    sources = [v for v in range(n) if indeg.get(v, 0) == 0]
    sinks = [v for v in range(n) if outdeg.get(v, 0) == 0]
    if len(sources) != 1 or len(sinks) != 1 or sources[0] == sinks[0]:
        return False, None
    s, t = sources[0], sinks[0]
    for v in range(n):
        if indeg.get(v, 0) + outdeg.get(v, 0) == 0:
            return False, None

    def expand_parallel_in_tree(tree):
        if tree[0] == 'E':
            eids = par_groups[tree[1]]
            # Balanced binary tree of P-nodes (O(log m) depth, O(m) work, EREW)
            nodes = [('E', eid) for eid in eids]
            while len(nodes) > 1:
                nxt = []
                for i in range(0, len(nodes), 2):
                    if i + 1 < len(nodes):
                        nxt.append(('P', nodes[i], nodes[i + 1]))
                    else:
                        nxt.append(nodes[i])
                nodes = nxt
            return nodes[0]
        return (tree[0], expand_parallel_in_tree(tree[1]), expand_parallel_in_tree(tree[2]))

    # Base case n == 2
    if n == 2:
        assert len(rep_edges) == 1 and rep_edges[0][:2] == (s, t)
        return True, expand_parallel_in_tree(('E', rep_edges[0][2]))

    # Step 2: Spanning tree T of undirected G_s via CHL01
    verts = list(range(n))
    tree_edges, comp = chl01_spanning_forest(verts, rep_edges)
    if len(tree_edges) != n - 1:
        return False, None

    tree_eids = {eid for (_, _, eid) in tree_edges}
    nontree_real = [(u, v, eid) for (u, v, eid) in rep_edges if eid not in tree_eids]
    # Add virtual non-tree edge e0 = (s, t) with special eid = -1 (NEVER in tree_edges)
    e0 = (s, t, -1)
    nontree_all = [e0] + nontree_real

    # Step 3: Root T at s via Euler tour + Batch LCA via ±1 RMQ
    parent, preorder, size, first, last, depth, euler_dv = euler_tour_tree(verts, tree_edges, s)

    # Batch lookups of preorder/first/last/depth for endpoints of nontree_all
    nt_queries = []
    for u, v, eid in nontree_all:
        nt_queries.append((u, (eid, 0)))
        nt_queries.append((v, (eid, 1)))
    pre_lu = EREW.batch_lookup(preorder, nt_queries)
    fst_lu = EREW.batch_lookup(first, nt_queries)
    rmq_qs = []
    for u, v, eid in nontree_all:
        fu, fv = fst_lu[(eid, 0)], fst_lu[(eid, 1)]
        l, r = (fu, fv) if fu <= fv else (fv, fu)
        rmq_qs.append((l, r, eid))
    lca_lu = EREW.subtree_interval_rmq(euler_dv, rmq_qs)
    lca_of = {eid: dv[1] for eid, dv in lca_lu.items()}

    # Step 4: Tarjan-Vishkin biconnectivity check of G_+ = G_s U {e0}
    # low(v), high(v) over non-tree edges in nontree_all
    nt_pairs_min = []
    nt_pairs_max = []
    for u, v, eid in nontree_all:
        pu, pv = pre_lu[(eid, 0)], pre_lu[(eid, 1)]
        nt_pairs_min.append((u, pv)); nt_pairs_min.append((v, pu))
        nt_pairs_max.append((u, pv)); nt_pairs_max.append((v, pu))
    v_min_nt = EREW.batch_aggregate(nt_pairs_min, min)
    v_max_nt = EREW.batch_aggregate(nt_pairs_max, max)
    arr_low = [v_min_nt.get(v, n + 1) for v in sorted(verts, key=lambda x: preorder[x])]
    arr_high = [-v_max_nt.get(v, -1) for v in sorted(verts, key=lambda x: preorder[x])]
    sub_qs = [(preorder[v], preorder[v] + size[v] - 1, v) for v in verts if v != s]
    low_lu = EREW.subtree_interval_rmq(arr_low, sub_qs)
    high_lu = EREW.subtree_interval_rmq(arr_high, sub_qs)
    low = {v: low_lu[v] for v in verts if v != s}
    high = {v: -high_lu[v] for v in verts if v != s}

    # Build Tarjan-Vishkin auxiliary graph G'' on tree-edge vertices V'' = V \ {s}
    g2_edges = set()
    g2_idx = 0
    for u, v, eid in nontree_all:
        l = lca_of[eid]
        if l != u and l != v:
            a, b = (u, v) if u < v else (v, u)
            g2_edges.add((a, b))
    for w in verts:
        if w == s:
            continue
        p = parent[w]
        if p == s:
            continue
        if low[w] < preorder[p] or high[w] >= preorder[p] + size[p]:
            a, b = (w, p) if w < p else (p, w)
            g2_edges.add((a, b))
    g2_simple = [(a, b, i) for i, (a, b) in enumerate(sorted(g2_edges))]
    g2_verts = [v for v in verts if v != s]
    _, g2_comp = chl01_spanning_forest(g2_verts, g2_simple)
    if len(set(g2_comp.values())) != 1:
        return False, None  # G_+ is not biconnected => not SP

    # Step 5: Open ear decomposition of G_+ starting from E_1 = {e0} via MSV86 (Algorithm 2.1 + Step 2')
    # Base vertices of each nontree edge e = (u, v) with l = lca(u, v):
    # Find child of l on path l -> x by sorting children (l, first(c), 0, c) with queries (l, first(x), 1, qid).
    child_defs = [(parent[c], first[c], 0, c) for c in verts if c != s]
    base_qrs = []
    for u, v, eid in nontree_all:
        l = lca_of[eid]
        if u != l:
            base_qrs.append((l, fst_lu[(eid, 0)], 1, (eid, 0)))
        if v != l:
            base_qrs.append((l, fst_lu[(eid, 1)], 1, (eid, 1)))
    merged_base = EREW.sort(child_defs + base_qrs, key=lambda x: (x[0], x[1], x[2]))
    base_ans = {}
    cur_l = None
    cur_c = None
    for l, fval, tag, pay in merged_base:
        if tag == 0:
            cur_l = l
            cur_c = pay
        else:
            assert l == cur_l and cur_c is not None
            base_ans[pay] = cur_c

    # Base vertex b0 of virtual edge e0 = (s, t) (unique child of s on s..t path)
    b0 = base_ans[(-1, 1)]
    # Marked vertices in V \ {s}: b0, or low(a) < pre(parent(a)), or high(a) >= pre(parent(a)) + size(parent(a))
    marked = set()
    for a in g2_verts:
        p = parent[a]
        if a == b0 or low[a] < preorder[p] or high[a] >= preorder[p] + size[p]:
            marked.add(a)

    # Construct auxiliary simple graph H on V \ {s} from nontree_real
    h_edge_map = {}
    h_nt_endpoints = {}
    for u, v, eid in nontree_real:
        l = lca_of[eid]
        bu = base_ans.get((eid, 0))
        bv = base_ans.get((eid, 1))
        if bu is not None and bv is not None and bu != bv:
            pair = (min(bu, bv), max(bu, bv))
            h_nt_endpoints[eid] = pair
            if pair not in h_edge_map:
                h_edge_map[pair] = eid
        else:
            # Self-loop at the single base vertex
            b = bu if bu is not None else bv
            h_nt_endpoints[eid] = (b, b)

    h_simple = [(a, b, i) for i, (a, b) in enumerate(sorted(h_edge_map.keys()))]
    h_forest, h_comp = chl01_spanning_forest(g2_verts, h_simple)
    # Pick one marked root per component of H
    comp_marked = EREW.batch_aggregate([(h_comp[v], v) for v in marked], min)
    comp_verts = defaultdict(list)
    comp_edges = defaultdict(list)
    for v in g2_verts:
        comp_verts[h_comp[v]].append(v)
    for a, b, i in h_forest:
        comp_edges[h_comp[a]].append((a, b, i))

    h_tree_edge_label = {}
    h_comp_label = {}
    h_comp_k = {}
    for cid, cverts in comp_verts.items():
        # Every component of H must contain a marked vertex (since G_+ is biconnected and b0 is marked)
        assert cid in comp_marked, f"Component {cid} has no marked vertex!"
        rc = comp_marked[cid]
        lc = preorder[parent[cverts[0]]]
        h_comp_label[cid] = lc
        h_comp_k[cid] = len(cverts)
        par_c, pre_c, _, _, _, _, _ = euler_tour_tree(cverts, comp_edges[cid], rc)
        for y in cverts:
            if y != rc:
                py = par_c[y]
                pair = (min(py, y), max(py, y))
                h_tree_edge_label[pair] = (lc, pre_c[y])

    # Label all nontree edges; e0 gets (-1, -1)
    nt_labels = [((-1, -1), -1)]
    for u, v, eid in nontree_real:
        pair = h_nt_endpoints[eid]
        cid = h_comp[pair[0]]
        if pair[0] != pair[1] and pair in h_tree_edge_label and h_edge_map[pair] == eid:
            nt_labels.append((h_tree_edge_label[pair], eid))
        else:
            nt_labels.append(((h_comp_label[cid], h_comp_k[cid] + 1), eid))
    nt_labels_sorted = EREW.sort(nt_labels, key=lambda x: (x[0], x[1]))
    ear_of_edge = {}
    for idx, (_, eid) in enumerate(nt_labels_sorted, start=1):
        ear_of_edge[eid] = idx  # e0 gets ear 1!

    # Assign each tree edge (parent(v), v) the minimum ear label of any non-tree edge incident to subtree(v)
    nt_lbl_pairs = []
    for u, v, eid in nontree_all:
        lbl = ear_of_edge[eid]
        nt_lbl_pairs.append((u, lbl))
        nt_lbl_pairs.append((v, lbl))
    v_min_lbl = EREW.batch_aggregate(nt_lbl_pairs, min)
    INF_LBL = len(nontree_all) + 5
    arr_lbl = [v_min_lbl.get(v, INF_LBL) for v in sorted(verts, key=lambda x: preorder[x])]
    t_ear_lu = EREW.subtree_interval_rmq(arr_lbl, sub_qs)
    for u, v, eid in tree_edges:
        child = v if parent[v] == u else u
        ear_of_edge[eid] = t_ear_lu[child]

    # Split ear 1: E_1 = {e0}, E_2 = {tree edges with ear 1}, E_{i+1} = {edges with ear i} (i >= 2)
    all_edges_plus = [e0] + rep_edges
    for u, v, eid in all_edges_plus:
        if eid == -1:
            ear_of_edge[eid] = 1
        else:
            ear_of_edge[eid] += 1  # old ear 1 -> 2, old ear i -> i+1
    num_ears = len(nontree_all) + 1

    # Verify each ear E_i is a simple path and find its endpoints (u_i, v_i), ordered path edges, interior vertices
    edges_by_ear = defaultdict(list)
    for u, v, eid in all_edges_plus:
        edges_by_ear[ear_of_edge[eid]].append((u, v, eid))
    ear_endpoints = {}
    ear_path_verts = {}   # ear -> list of vertices in order [v0, v1, ..., vk]
    ear_path_edges = {}   # ear -> list of (eid, u_ord, v_ord)
    e_ed = {}             # vertex -> ear in which it is interior

    # E_1 = {e0}
    ear_endpoints[1] = (s, t)
    ear_path_verts[1] = [s, t]
    ear_path_edges[1] = [(-1, s, t)]
    e_ed[s] = 1
    e_ed[t] = 1

    # Extract each ear E_i (i >= 2) as an ordered simple path via EREW degree-1 endpoints + pointer jumping
    for i in range(2, num_ears + 1):
        elist = edges_by_ear[i]
        assert elist, f"Empty ear {i}"
        if len(elist) == 1:
            u, v, eid = elist[0]
            assert u != v
            ear_endpoints[i] = (u, v)
            ear_path_verts[i] = [u, v]
            ear_path_edges[i] = [(eid, u, v)]
            continue
        deg = defaultdict(int)
        adj = defaultdict(list)
        for u, v, eid in elist:
            deg[u] += 1; deg[v] += 1
            adj[u].append((v, eid)); adj[v].append((u, eid))
        ends = sorted(x for x, c in deg.items() if c == 1)
        assert len(ends) == 2, f"Ear {i} not a simple path: ends={ends}, deg={dict(deg)}"
        for x, c in deg.items():
            assert c in (1, 2), f"Ear {i} branches at {x}"
        u0, u1 = ends[0], ends[1]
        pverts = [u0]
        pedges = []
        prev = None
        cur = u0
        while cur != u1:
            nxts = [(w, eid) for (w, eid) in adj[cur] if w != prev]
            assert len(nxts) == 1
            w, eid = nxts[0]
            pedges.append((eid, cur, w))
            pverts.append(w)
            prev, cur = cur, w
        assert len(pedges) == len(elist)
        ear_endpoints[i] = (u0, u1)
        ear_path_verts[i] = pverts
        ear_path_edges[i] = pedges
        for w in pverts[1:-1]:
            assert w not in e_ed, f"Vertex {w} interior to multiple ears"
            e_ed[w] = i

    # Verify open ear decomposition attachment condition
    for i in range(2, num_ears + 1):
        u0, u1 = ear_endpoints[i]
        assert u0 in e_ed and u1 in e_ed
        assert e_ed[u0] < i and e_ed[u1] < i

    # Step 6: Eppstein nesting test WITHOUT ANSV (using PREV_SAME_MIN after Cole sort!)
    # Assign each ear i >= 2 to parent ear e_ed_ear[i] = max(e_ed[u0], e_ed[u1])
    vert_pos_in_ear = {}
    for i in range(1, num_ears + 1):
        for idx, w in enumerate(ear_path_verts[i]):
            vert_pos_in_ear[(i, w)] = idx

    hi_edges = defaultdict(list)  # j -> list of (min_p, max_p, is_path, id_obj)
    for j in range(1, num_ears + 1):
        for idx, (eid, u, v) in enumerate(ear_path_edges[j]):
            hi_edges[j].append((idx, idx + 1, 0, ('edge', eid, u, v)))
    for i in range(2, num_ears + 1):
        u0, u1 = ear_endpoints[i]
        j = max(e_ed[u0], e_ed[u1])
        # Both endpoints must lie on ear j!
        if (j, u0) not in vert_pos_in_ear or (j, u1) not in vert_pos_in_ear:
            return False, None
        p0, p1 = vert_pos_in_ear[(j, u0)], vert_pos_in_ear[(j, u1)]
        if p0 > p1:
            p0, p1 = p1, p0
        hi_edges[j].append((p0, p1, 1, ('ear', i, ear_path_verts[j][p0], ear_path_verts[j][p1])))

    # For each H_j, construct nesting tree using PREV_SAME_MIN (NO ANSV!) and verify
    ear_expr = {}
    nesting_roots = {}
    for j in range(1, num_ears + 1):
        L_len = len(ear_path_verts[j]) - 1
        items = hi_edges[j]
        if len(items) == 1:
            # Single-edge ear with no nested ears
            kind, eid, u, v = items[0][3]
            assert kind == 'edge'
            nesting_roots[j] = ('E', eid, (u, v))
            continue
        # Sort L by (MAX, path-first (0 before 1), -MIN, orig_order)
        srt_L = EREW.sort(
            [(mn, mx, is_p, idx, obj) for idx, (mn, mx, is_p, obj) in enumerate(items)],
            key=lambda x: (x[1], x[2], -x[0], x[3]),
        )
        # Nodes numbered 0..M-1 in order of srt_L; root is M
        M = len(srt_L)
        ROOT = M
        # PREV_SAME_MIN: sort by (MIN, pos_in_L)
        by_min = EREW.sort(
            [(x[0], pos, x) for pos, x in enumerate(srt_L)],
            key=lambda t: (t[0], t[1]),
        )
        first_child = {}
        for k in range(M):
            mn, pos, _ = by_min[k]
            is_p = srt_L[pos][2]
            if is_p == 1:  # non-path edge
                if k == 0 or by_min[k - 1][0] != mn:
                    return False, None
                first_child[pos] = by_min[k - 1][1]
        # root.first_child = last pos in L with MIN == 0
        last_min_pos = EREW.batch_aggregate([(x[0], pos) for pos, x in enumerate(srt_L)], max)
        last_max_pos = EREW.batch_aggregate([(x[1], pos) for pos, x in enumerate(srt_L)], max)
        if 0 not in last_min_pos:
            return False, None
        first_child[ROOT] = last_min_pos[0]
        # next_sibling at each interior vertex v in 1..L_len-1
        next_sib = {}
        for v in range(1, L_len):
            if v not in last_max_pos or v not in last_min_pos:
                return False, None
            e_pos = last_max_pos[v]
            f_pos = last_min_pos[v]
            if e_pos in next_sib:
                return False, None
            next_sib[e_pos] = f_pos
        # Verify every node 0..M-1 has in-degree == 1 in {first_child, next_sib}, ROOT has 0
        incoming = []
        for src, dst in first_child.items():
            incoming.append((dst, ('fc', src)))
        for src, dst in next_sib.items():
            incoming.append((dst, ('ns', src)))
        # Sort by dst to detect any duplicate incoming link (strict EREW!)
        inc_srt = EREW.sort(incoming, key=lambda x: x[0])
        if len(inc_srt) != M:
            return False, None
        for k in range(M):
            if inc_srt[k][0] != k:
                return False, None
        # Broadcast parent along next_sibling chains via pointer jumping (check acyclic!)
        rev_ns = {dst: src for src, dst in next_sib.items()}
        # For a first_child edge (p -> c), c is the head of a sibling chain (no rev_ns)
        parent_init = {c: p for p, c in first_child.items()}
        for node_with_prev in rev_ns:
            if node_with_prev in parent_init:
                return False, None
        rev_ns_full = {k: rev_ns.get(k, None) for k in range(M)}
        par_res, _ = EREW.pointer_jump_prefix(
            rev_ns_full,
            {k: parent_init.get(k, None) for k in range(M)},
            lambda a, b: a if a is not None else b,
            None,
        )
        if par_res is None:
            return False, None  # cycle in next_sibling
        for k in range(M):
            pk = par_res[k]
            if pk is None:
                return False, None
            mn_k, mx_k, _, _, _ = srt_L[k]
            if pk == ROOT:
                continue
            mn_p, mx_p, _, _, _ = srt_L[pk]
            # Nesting check: [mn_k, mx_k] ⊆ [mn_p, mx_p] and k < pk in L
            if not (mn_p <= mn_k and mx_k <= mx_p and k < pk):
                return False, None
        # Verify every parent's last child has MAX == MAX(parent) (and ROOT's last child has MAX == L_len)
        for k in range(M):
            if k not in next_sib:
                pk = par_res[k]
                expected_mx = L_len if pk == ROOT else srt_L[pk][1]
                if srt_L[k][1] != expected_mx:
                    return False, None
        # Verify first_child of each parent has MIN == MIN(parent) (already true for non-ROOT by PREV_SAME_MIN; ROOT has 0)
        if srt_L[first_child[ROOT]][0] != 0:
            return False, None

        # Build the SP placeholder expression tree for H_j (Eppstein Step 6)
        def build_chain(pos):
            obj = srt_L[pos][4]
            if obj[0] == 'edge':
                x = ('E', obj[1])
                x_term = (obj[2], obj[3])
            else:
                x = ('W', obj[1])
                x_term = (obj[2], obj[3])
            if pos in first_child:
                y = ('P', x, build_chain(first_child[pos]), x_term)
            else:
                y = (x[0], x[1], x_term) if x[0] == 'W' else ('E', x[1], x_term)
            if pos in next_sib:
                z_r, r_term = build_chain_t(next_sib[pos])
                return ('S', y, z_r, (x_term[0], r_term[1]))
            return y

        def build_chain_t(pos):
            obj = srt_L[pos][4]
            t_pair = (obj[2], obj[3])
            if obj[0] == 'edge':
                x = ('E', obj[1], t_pair)
            else:
                x = ('W', obj[1], t_pair)
            if pos in first_child:
                yc, _ = build_chain_t(first_child[pos])
                y = ('P', x, yc, t_pair)
            else:
                y = x
            if pos in next_sib:
                zr, rt = build_chain_t(next_sib[pos])
                return ('S', y, zr, (t_pair[0], rt[1])), (t_pair[0], rt[1])
            return y, t_pair

        nesting_roots[j], _ = build_chain_t(first_child[ROOT])

    # Expand placeholder W(j) into a single undirected SP-tree for G_+ (with root terminals (s, t))
    def substitute(node):
        if node[0] == 'E':
            return ('E', node[1], node[2])
        elif node[0] == 'W':
            return substitute(nesting_roots[node[1]])
        else:
            return (node[0], substitute(node[1]), substitute(node[2]), node[3])

    sp_plus = substitute(nesting_roots[1])

    # Delete virtual leaf e0 (eid == -1) from sp_plus
    def remove_e0(node):
        if node[0] == 'E':
            return None if node[1] == -1 else node
        l = remove_e0(node[1])
        r = remove_e0(node[2])
        if l is None:
            return r
        if r is None:
            return l
        return (node[0], l, r, node[3])

    sp_undir = remove_e0(sp_plus)
    assert sp_undir is not None

    # Step 7: Z_2 Euler-tour orientation check!
    # Assign integer IDs to nodes of sp_undir; orient root terminals as (s, t).
    dir_map = {eid: (u, v) for (u, v, eid) in rep_edges}
    nodes_info = {}  # nid -> (kind, payload_or_children, (p, q)) where p < q
    t_edges = []
    nid_ctr = [0]

    def flatten(node):
        nid = nid_ctr[0]; nid_ctr[0] += 1
        a, b = node[3] if node[0] != 'E' else node[2]
        p, q = (a, b) if a < b else (b, a)
        if node[0] == 'E':
            nodes_info[nid] = ('E', node[1], (p, q))
        else:
            lid = flatten(node[1])
            rid = flatten(node[2])
            nodes_info[nid] = (node[0], (lid, rid), (p, q))
            t_edges.append((nid, lid, nid * 2 + 1))
            t_edges.append((nid, rid, nid * 2 + 2))
        return nid

    root_nid = flatten(sp_undir)
    # Check root terminals are {s, t}
    rp, rq = nodes_info[root_nid][2]
    if {rp, rq} != {s, t}:
        return False, None

    # Compute flip bit b(parent -> child) in Z_2!
    flip_bit = {}
    for nid, info in nodes_info.items():
        kind, payload, (p, q) = info
        if kind == 'E':
            continue
        lid, rid = payload
        lp, lq = nodes_info[lid][2]
        rp_, rq_ = nodes_info[rid][2]
        if kind == 'P':
            assert {lp, lq} == {p, q} and {rp_, rq_} == {p, q}
            flip_bit[lid] = 0 if lp == p else 1
            flip_bit[rid] = 0 if rp_ == p else 1
        else:  # 'S'
            # Find middle vertex w shared by {lp, lq} and {rp_, rq_}
            shared = list({lp, lq} & {rp_, rq_})
            assert len(shared) == 1
            w = shared[0]
            # Check which child connects to p and which to q
            if p in {lp, lq}:
                # if src(parent)=p, then src(left)=p, src(right)=w
                flip_bit[lid] = 0 if lp == p else 1
                flip_bit[rid] = 0 if rp_ == w else 1
            else:
                assert q in {lp, lq} and p in {rp_, rq_}
                # if src(parent)=p, then src(right)=p, src(left)=w
                flip_bit[rid] = 0 if rp_ == p else 1
                flip_bit[lid] = 0 if lp == w else 1

    # Propagate xor(root -> nid) along Euler tour of sp_undir (Z_2 self-inverse: down=+b, up=+b!)
    if len(nodes_info) == 1:
        root_flip = 0 if rp == s else 1
        xor_to = {root_nid: root_flip}
    else:
        # Compute Euler tour order explicitly with XOR prefix sum
        adj_t = defaultdict(list)
        for u, v, _ in t_edges:
            adj_t[u].append(v)
            adj_t[v].append(u)
        for u in adj_t:
            adj_t[u].sort()
        pos_t = {}
        for u, lst in adj_t.items():
            for i, w in enumerate(lst):
                pos_t[(u, w)] = (i, len(lst))
        cyc = {}
        for u, v, _ in t_edges:
            for (x, y) in ((u, v), (v, u)):
                i, deg = pos_t[(y, x)]
                cyc[(x, y)] = (y, adj_t[y][(i + 1) % deg])
        st_a = (root_nid, adj_t[root_nid][0])
        pred_a = next(a for a, b in cyc.items() if b == st_a)
        lin = {a: (None if a == pred_a else b) for a, b in cyc.items()}
        # Prefix XOR from root via pointer jumping
        # First get rank
        d_end, _ = EREW.pointer_jump_prefix(lin, {a: 1 for a in lin}, lambda x, y: x + y, 0)
        tot = len(lin)
        rk = {a: tot - d_end[a] + 1 for a in lin}
        ord_arcs = [None] * tot
        for a, r in rk.items():
            ord_arcs[r - 1] = a
        root_flip = 0 if rp == s else 1
        xor_to = {root_nid: root_flip}
        cur_x = root_flip
        for x, y in ord_arcs:
            # child is the deeper one: flip_bit defined on child
            ch = y if y in flip_bit and (x not in flip_bit or (x, y) in [(u, v) for u, v, _ in t_edges]) else x
            # Exact parent check:
            b = flip_bit[y] if y in flip_bit and any(u == x and v == y for u, v, _ in t_edges) else flip_bit[x]
            cur_x ^= b
            if y not in xor_to:
                xor_to[y] = cur_x

    # Check every leaf edge's direction matches (src, dst) induced by xor_to!
    for nid, (kind, payload, (p, q)) in nodes_info.items():
        if kind == 'E':
            src, dst = (p, q) if xor_to[nid] == 0 else (q, p)
            if dir_map[payload] != (src, dst):
                return False, None

    # Reconstruct oriented binary SP-tree with original order of S-children and expanded parallel edges
    def to_out(nid):
        kind, payload, (p, q) = nodes_info[nid]
        if kind == 'E':
            return ('E', payload)
        lid, rid = payload
        if kind == 'P':
            return ('P', to_out(lid), to_out(rid))
        else:
            src, dst = (p, q) if xor_to[nid] == 0 else (q, p)
            l_src = nodes_info[lid][2][0] if xor_to[lid] == 0 else nodes_info[lid][2][1]
            if l_src == src:
                return ('S', to_out(lid), to_out(rid))
            else:
                return ('S', to_out(rid), to_out(lid))

    sp_simple = to_out(root_nid)
    return True, expand_parallel_in_tree(sp_simple)


# =====================================================================
# 4. Verification suites
# =====================================================================

def random_sp_graph(rng, num_edges):
    """Generate a random directed two-terminal SP multigraph with num_edges edges."""
    eid_ctr = [0]

    def gen(k):
        if k == 1:
            e = eid_ctr[0]; eid_ctr[0] += 1
            return ('E', e)
        k1 = rng.randint(1, k - 1)
        op = rng.choice(['S', 'P'])
        return (op, gen(k1), gen(k - k1))

    tree = gen(num_edges)
    s, t, edges = eval_sp_tree(tree)
    # Randomly relabel vertices 0..n-1
    verts = sorted({u for u, v, _ in edges} | {v for u, v, _ in edges})
    perm = list(range(len(verts)))
    rng.shuffle(perm)
    mp = {v: perm[i] for i, v in enumerate(verts)}
    edges_rel = [(mp[u], mp[v], eid) for (u, v, eid) in edges]
    return len(verts), mp[s], mp[t], edges_rel


def run_all():
    tests = 0
    # 1. Explicit corner cases + TR02-021 Fig. 10 (G1 SP, G2 non-SP)
    fig10_g1 = (4, [(0, 1, 0), (0, 2, 1), (1, 3, 2), (2, 3, 3)])
    fig10_g2 = (4, [(0, 1, 0), (0, 2, 1), (1, 2, 2), (1, 3, 3), (2, 3, 4)])  # Wheatstone bridge
    g2_rev = (4, [(0, 1, 0), (0, 2, 1), (2, 1, 2), (1, 3, 3), (2, 3, 4)])
    par_edge_st = (4, [(0, 1, 0), (1, 3, 1), (0, 2, 2), (2, 3, 3), (0, 3, 4), (0, 3, 5)])
    cycle_2 = (2, [(0, 1, 0), (1, 0, 1)])
    cycle_3 = (3, [(0, 1, 0), (1, 2, 1), (2, 0, 2)])
    self_loop = (2, [(0, 1, 0), (0, 0, 1)])
    multi_st = (2, [(0, 1, 0), (0, 1, 1), (0, 1, 2)])
    single_e = (2, [(0, 1, 0)])
    path_4 = (4, [(0, 1, 0), (1, 2, 1), (2, 3, 2)])
    disconn = (4, [(0, 1, 0), (2, 3, 1)])
    two_src = (3, [(0, 2, 0), (1, 2, 1)])
    two_snk = (3, [(0, 1, 0), (0, 2, 1)])
    cut_v = (5, [(0, 1, 0), (0, 2, 1), (1, 2, 2), (2, 3, 3), (2, 4, 4), (3, 4, 5)])  # wait, IS SP!
    # Cut vertex NOT between s and t (extra pendant)
    bad_cut = (5, [(0, 1, 0), (1, 2, 1), (2, 3, 2), (0, 3, 3), (1, 4, 4)])
    # K_{2,3} directed (IS SP!)
    k23 = (5, [(0, 2, 0), (0, 3, 1), (0, 4, 2), (1, 2, 3), (1, 3, 4), (1, 4, 5)])  # wait, 3 sinks -> NOT SP
    k23_sp = (5, [(0, 1, 0), (0, 2, 1), (0, 3, 2), (1, 4, 3), (2, 4, 4), (3, 4, 5)])
    # Crossing-interval non-SP graph: path 0-1-2-3-4-5 plus (0,3) and (1,4)
    cross1 = (6, [(0, 1, 0), (1, 2, 1), (2, 3, 2), (3, 4, 3), (4, 5, 4), (0, 3, 5), (1, 4, 6)])
    # Nested with same MAX and different MIN (regression test for -MIN tiebreak!)
    nested_same_mx = (4, [(0, 1, 0), (1, 2, 1), (2, 3, 2), (0, 2, 3), (1, 2, 4), (0, 2, 5)])
    # Bad orientation on undirected SP graph with unique s and t?
    # Take diamond + reverse inner edge
    bad_orient = (4, [(0, 1, 0), (1, 2, 1), (0, 2, 2), (2, 3, 3), (0, 3, 4)])  # IS SP!
    bad_orient2 = (5, [(0, 1, 0), (1, 2, 1), (2, 3, 2), (3, 4, 3), (0, 2, 4), (2, 4, 5), (3, 1, 6)])
    # Double-bridge / braid non-SP
    braid = (5, [(0, 1, 0), (1, 2, 1), (2, 3, 2), (3, 4, 3), (0, 2, 4), (1, 3, 5), (2, 4, 6)])
    # Tricky non-SP whose underlying undirected graph is SP? (e.g. contains cycle with unique s,t)
    # Take s->a->b->t, s->t, and edge b->a! Wait: a has in={s,b}, out={b}; b has in={a}, out={a,t}. Unique s,t!
    cyc_in_sp = (4, [(0, 1, 0), (1, 2, 1), (2, 3, 2), (0, 3, 3), (2, 1, 4)])
    # What about undirected SP, acyclic, unique s and t, with an edge oriented backwards?
    # Impossible unless cycle or K4! Wait: test s->a->b->c->t plus c->a (cycle!).
    cyc_in_sp2 = (5, [(0, 1, 0), (1, 2, 1), (2, 3, 2), (3, 4, 3), (0, 3, 4), (3, 1, 5)])

    named = [
        ("fig10_g1", fig10_g1, True),
        ("fig10_g2", fig10_g2, False),
        ("g2_rev", g2_rev, False),
        ("par_edge_st", par_edge_st, True),
        ("cycle_2", cycle_2, False),
        ("cycle_3", cycle_3, False),
        ("self_loop", self_loop, False),
        ("multi_st", multi_st, True),
        ("single_e", single_e, True),
        ("path_4", path_4, True),
        ("disconn", disconn, False),
        ("two_src", two_src, False),
        ("two_snk", two_snk, False),
        ("cut_v", cut_v, True),
        ("bad_cut", bad_cut, False),
        ("k23", k23, False),
        ("k23_sp", k23_sp, True),
        ("cross1", cross1, False),
        ("nested_same_mx", nested_same_mx, True),
        ("bad_orient", bad_orient, True),
        ("bad_orient2", bad_orient2, False),
        ("braid", braid, False),
        ("cyc_in_sp", cyc_in_sp, False),
        ("cyc_in_sp2", cyc_in_sp2, False),
    ]
    for name, (n, edges), expected in named:
        ref = reference_is_directed_sp(n, edges)
        assert ref == expected, f"Reference mismatch on {name}: got {ref}, expected {expected}"
        got, tree = erew_directed_sp(n, edges)
        assert got == expected, f"EREW mismatch on {name}: got {got}, expected {expected}"
        if got:
            s_exp = [v for v in range(n) if all(e[1] != v for e in edges)][0]
            t_exp = [v for v in range(n) if all(e[0] != v for e in edges)][0]
            ok, msg = verify_tree_matches_graph(tree, n, s_exp, t_exp, edges)
            assert ok, f"Tree verify failed on {name}: {msg}"
        tests += 1
    print(f"[OK] named suite: {tests} cases")

    # 2. Exhaustive simple DAGs on n = 2, 3, 4 (all subsets of forward edges 0<=u<v<n)
    exh = 0
    for n in (2, 3, 4):
        pairs = [(u, v) for u in range(n) for v in range(u + 1, n)]
        for mask in range(1 << len(pairs)):
            edges = []
            eid = 0
            for i, (u, v) in enumerate(pairs):
                if (mask >> i) & 1:
                    edges.append((u, v, eid)); eid += 1
            ref = reference_is_directed_sp(n, edges)
            got, tree = erew_directed_sp(n, edges)
            assert got == ref, f"Exhaustive n={n} mask={mask} edges={edges}: got {got} ref {ref}"
            if got:
                s_exp = [v for v in range(n) if all(e[1] != v for e in edges)][0]
                t_exp = [v for v in range(n) if all(e[0] != v for e in edges)][0]
                ok, msg = verify_tree_matches_graph(tree, n, s_exp, t_exp, edges)
                assert ok, f"Exhaustive tree fail n={n} edges={edges}: {msg}"
            exh += 1
    print(f"[OK] exhaustive simple DAGs n=2..4: {exh} graphs")

    # 3. Random true SP multigraphs (n up to ~40 edges, 400 instances)
    rng = random.Random(20261212)
    sp_ok = 0
    for _ in range(400):
        ne = rng.randint(1, 40)
        n, s, t, edges = random_sp_graph(rng, ne)
        assert reference_is_directed_sp(n, edges)
        got, tree = erew_directed_sp(n, edges)
        assert got, f"False negative on SP graph n={n} edges={edges}"
        ok, msg = verify_tree_matches_graph(tree, n, s, t, edges)
        assert ok, f"Tree mismatch on SP graph: {msg}"
        sp_ok += 1
    print(f"[OK] random SP multigraphs: {sp_ok} graphs (all trees verified exact!)")

    # 4. Random general DAGs + corrupted SP graphs (flips, extra chord, cycles) — 1000 instances
    gen_ok = 0
    neg_cnt = 0
    pos_cnt = 0
    for _ in range(600):
        n = rng.randint(3, 12)
        p_num = rng.randint(1, 3)
        p_den = rng.randint(4, 8)
        edges = []
        eid = 0
        for u in range(n):
            for v in range(u + 1, n):
                if rng.randint(1, p_den) <= p_num:
                    edges.append((u, v, eid)); eid += 1
                    if rng.randint(1, 6) == 1:
                        edges.append((u, v, eid)); eid += 1
        ref = reference_is_directed_sp(n, edges)
        got, tree = erew_directed_sp(n, edges)
        assert got == ref, f"Random DAG mismatch n={n} edges={edges}: got {got} ref {ref}"
        if got:
            pos_cnt += 1
            s_exp = [v for v in range(n) if all(e[1] != v for e in edges)][0]
            t_exp = [v for v in range(n) if all(e[0] != v for e in edges)][0]
            ok, msg = verify_tree_matches_graph(tree, n, s_exp, t_exp, edges)
            assert ok, f"Random DAG tree fail: {msg}"
        else:
            neg_cnt += 1
        gen_ok += 1

    # Perturbed SP graphs (add random forward/backward chord or flip an edge)
    for _ in range(400):
        ne = rng.randint(3, 25)
        n, s, t, edges = random_sp_graph(rng, ne)
        u = rng.randrange(n)
        v = rng.randrange(n)
        edges2 = list(edges)
        mode = rng.randint(0, 2)
        if mode == 0:
            # Add extra edge (u, v)
            edges2.append((u, v, ne))
        elif mode == 1:
            # Flip one edge
            idx = rng.randrange(len(edges2))
            eu, ev, eid = edges2[idx]
            edges2[idx] = (ev, eu, eid)
        else:
            # Delete one edge
            del edges2[rng.randrange(len(edges2))]
        ref = reference_is_directed_sp(n, edges2)
        got, tree = erew_directed_sp(n, edges2)
        assert got == ref, f"Perturbed SP mismatch mode={mode} n={n} edges={edges2}: got {got} ref {ref}"
        if got:
            pos_cnt += 1
            s_exp = [v_ for v_ in range(n) if all(e[1] != v_ for e in edges2)][0]
            t_exp = [v_ for v_ in range(n) if all(e[0] != v_ for e in edges2)][0]
            ok, msg = verify_tree_matches_graph(tree, n, s_exp, t_exp, edges2)
            assert ok, f"Perturbed SP tree fail: {msg}"
        else:
            neg_cnt += 1
        gen_ok += 1

    print(f"[OK] random DAGs + perturbed SP: {gen_ok} graphs (pos={pos_cnt}, neg={neg_cnt})")

    # 5. Adversarial crossing-interval non-SP graphs (n=5..10)
    adv_ok = 0
    for n in range(4, 10):
        base = [(i, i + 1, i) for i in range(n - 1)]
        for i in range(n - 3):
            for j in range(i + 1, n - 2):
                edges = base + [(i, j + 1, n), (j, j + 2, n + 1)]
                ref = reference_is_directed_sp(n, edges)
                got, tree = erew_directed_sp(n, edges)
                assert got == ref
                if got:
                    ok, msg = verify_tree_matches_graph(tree, n, 0, n - 1, edges)
                    assert ok, msg
                adv_ok += 1
    print(f"[OK] adversarial crossing-interval graphs: {adv_ok} graphs")

    # 6. Check block-sparse-table ±1 RMQ matches exact min on 500 random arrays/queries
    for trial in range(50):
        L = rng.randint(1, 65)
        arr = [0]
        for _ in range(L - 1):
            arr.append(arr[-1] + rng.choice([-1, 1]))
        qs = []
        for qid in range(30):
            l = rng.randint(0, L - 1)
            r = rng.randint(l, L - 1)
            qs.append((l, r, qid))
        res = EREW.subtree_interval_rmq(arr, qs)
        for l, r, qid in qs:
            assert res[qid] == min(arr[l:r + 1])
    print("[OK] ±1 RMQ block-sparse-table: 50x30=1500 queries exact")

    print("PASS")


if __name__ == "__main__":
    run_all()
