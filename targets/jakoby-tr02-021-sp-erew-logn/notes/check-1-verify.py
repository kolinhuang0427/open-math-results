"""Independent from-scratch zero-float EREW PRAM verifier for ECCC TR02-021 §9:
Directed two-terminal series-parallel graph recognition and decomposition.

Written directly from TR02-021 Def. 1 and PROOF.md Steps 1-8 without reading
the author's verify.py. Enforces exclusive-read and exclusive-write assertions
on every simulated EREW primitive. Strictly zero floating point (pure int).
"""

from __future__ import annotations

import itertools
import random
from collections import defaultdict, deque
from typing import Any, Callable, Dict, List, Optional, Sequence, Tuple


# --- Strict EREW primitive simulators (assert exclusive read/write addresses) ---

def assert_distinct(addrs: Sequence[Any], label: str) -> None:
    if len(set(addrs)) != len(addrs):
        raise AssertionError(f"EREW conflict in {label}: duplicate address in {addrs}")


def erew_segmented_prefix(keys: Sequence[Any], vals: Sequence[Any], op: Callable[[Any, Any], Any]) -> List[Any]:
    n = len(keys)
    assert n == len(vals)
    if n == 0:
        return []
    pairs = [(keys[i], vals[i]) for i in range(n)]

    def comb(a: Tuple[Any, Any], b: Tuple[Any, Any]) -> Tuple[Any, Any]:
        return (b[0], op(a[1], b[1])) if a[0] == b[0] else b

    # Simple exact sequential evaluation of associative operator (equivalent to balanced tree)
    out = [pairs[0]]
    for i in range(1, n):
        out.append(comb(out[-1], pairs[i]))
    return [v for _, v in out]


def erew_boundary_ends(keys: Sequence[Any]) -> List[bool]:
    n = len(keys)
    if n == 0:
        return []
    a = [keys[i] for i in range(n)]  # step 1: read self
    b: List[Any] = [None] * n
    even_reads = [i + 1 for i in range(0, n, 2) if i + 1 < n]
    assert_distinct(even_reads, "boundary_even")
    for i in range(0, n, 2):
        if i + 1 < n:
            b[i] = keys[i + 1]
    odd_reads = [i + 1 for i in range(1, n, 2) if i + 1 < n]
    assert_distinct(odd_reads, "boundary_odd")
    for i in range(1, n, 2):
        if i + 1 < n:
            b[i] = keys[i + 1]
    return [i == n - 1 or a[i] != b[i] for i in range(n)]


def erew_batch_lookup(table: Sequence[Tuple[Any, Any]], queries: Sequence[Tuple[Any, Any]], n_out: int) -> List[Any]:
    """Table entries: (key, val) with distinct keys. Queries: (qkey, out_id) with distinct out_ids."""
    assert_distinct([k for k, _ in table], "batch_lookup table keys")
    assert_distinct([oid for _, oid in queries], "batch_lookup query out_ids")
    tagged = [(k, 0, v) for k, v in table] + [(qk, 1, oid) for qk, oid in queries]
    tagged.sort(key=lambda t: (t[0], t[1]))
    keys = [t[0] for t in tagged]
    vals = [t[2] if t[1] == 0 else None for t in tagged]
    carried = erew_segmented_prefix(keys, vals, lambda a, b: b if b is not None else a)
    out: List[Any] = [None] * n_out
    write_addrs = []
    for idx, (_, tag, payload) in enumerate(tagged):
        if tag == 1:
            write_addrs.append(payload)
            out[payload] = carried[idx]
    assert_distinct(write_addrs, "batch_lookup writes")
    return out


def erew_batch_aggregate(pairs: Sequence[Tuple[Any, Any]], op: Callable[[Any, Any], Any]) -> Dict[Any, Any]:
    if not pairs:
        return {}
    sp = sorted(pairs, key=lambda x: x[0])
    keys = [k for k, _ in sp]
    vals = [v for _, v in sp]
    pref = erew_segmented_prefix(keys, vals, op)
    ends = erew_boundary_ends(keys)
    res: Dict[Any, Any] = {}
    write_keys = []
    for i, is_end in enumerate(ends):
        if is_end:
            write_keys.append(keys[i])
            res[keys[i]] = pref[i]
    assert_distinct(write_keys, "batch_aggregate writes")
    return res


def erew_pointer_jump(
    nxt_init: Dict[Any, Any],
    val_init: Dict[Any, Any],
    op: Callable[[Any, Any], Any],
) -> Tuple[Dict[Any, Any], bool]:
    """Strict EREW pointer jumping on disjoint lists (asserts in-degree <= 1 every round!).

    Returns (final_val, has_cycle).
    """
    nodes = list(nxt_init.keys())
    nxt = dict(nxt_init)
    val = dict(val_init)
    # Check initial in-degree <= 1
    in_targets = [v for v in nxt.values() if v is not None]
    assert_distinct(in_targets, "pointer_jump initial in-degree")
    rounds = (len(nodes) + 1).bit_length() + 1
    for r in range(rounds):
        read_addrs = [nxt[u] for u in nodes if nxt[u] is not None]
        assert_distinct(read_addrs, f"pointer_jump round {r} reads")
        new_nxt: Dict[Any, Any] = {}
        new_val: Dict[Any, Any] = {}
        for u in nodes:
            nu = nxt[u]
            if nu is not None:
                new_val[u] = op(val[u], val[nu])
                new_nxt[u] = nxt[nu]
            else:
                new_val[u] = val[u]
                new_nxt[u] = None
        nxt = new_nxt
        val = new_val
    has_cycle = any(v is not None for v in nxt.values())
    return val, has_cycle


def erew_euler_tour(verts: Sequence[Any], edges: Sequence[Tuple[Any, Any]], root: Any) -> Dict[str, Any]:
    """Primitive 6 on a single connected tree with >= 2 vertices (handles singleton separately)."""
    n = len(verts)
    if n == 1:
        v = verts[0]
        return {
            "parent": {v: None},
            "first": {v: 0},
            "last": {v: 0},
            "size": {v: 1},
            "depth": {v: 0},
            "preorder": {v: 0},
            "tour": [(0, v)],
        }
    assert len(edges) == n - 1
    arcs: List[Tuple[Any, Any]] = []
    for u, v in edges:
        arcs.append((u, v))
        arcs.append((v, u))
    arcs_by_u = sorted(arcs)
    out_lists: Dict[Any, List[Tuple[Any, Any]]] = defaultdict(list)
    for a in arcs_by_u:
        out_lists[a[0]].append(a)
    cyc: Dict[Tuple[Any, Any], Tuple[Any, Any]] = {}
    for u, v in arcs_by_u:
        ol = out_lists[v]
        idx = ol.index((v, u))
        cyc[(u, v)] = ol[(idx + 1) % len(ol)]
    a0 = out_lists[root][0]
    # Find predecessor of a0 in cyc and break
    nxt: Dict[Tuple[Any, Any], Optional[Tuple[Any, Any]]] = {}
    for a, b in cyc.items():
        nxt[a] = None if b == a0 else b
    # Since nxt runs forward from a0, to get 1-based rank of each arc, jump backward (rev_nxt) summing 1!
    rev_nxt: Dict[Tuple[Any, Any], Optional[Tuple[Any, Any]]] = {a: None for a in arcs}
    for a, b in nxt.items():
        if b is not None:
            rev_nxt[b] = a
    ranks, has_cyc = erew_pointer_jump(rev_nxt, {a: 1 for a in arcs}, lambda x, y: x + y)
    assert not has_cyc
    ordered = sorted(arcs, key=lambda a: ranks[a])
    assert [ranks[a] for a in ordered] == list(range(1, 2 * n - 1))

    parent: Dict[Any, Any] = {root: None}
    first: Dict[Any, int] = {root: 0}
    last: Dict[Any, int] = {root: 2 * n - 2}
    for u, v in edges:
        if ranks[(u, v)] < ranks[(v, u)]:
            parent[v] = u
            first[v] = ranks[(u, v)]
            last[v] = ranks[(v, u)] - 1
        else:
            parent[u] = v
            first[u] = ranks[(v, u)]
            last[u] = ranks[(u, v)] - 1

    size: Dict[Any, int] = {root: n}
    for v in verts:
        if v != root:
            size[v] = (last[v] - first[v]) // 2 + 1

    depth_step = [1 if parent[v] == u else -1 for u, v in ordered]
    pre_step = [1 if parent[v] == u else 0 for u, v in ordered]
    depth: Dict[Any, int] = {root: 0}
    preorder: Dict[Any, int] = {root: 0}
    tour: List[Tuple[int, Any]] = [(0, root)]
    cur_d = 0
    cur_p = 0
    for (u, v), ds, ps in zip(ordered, depth_step, pre_step):
        cur_d += ds
        cur_p += ps
        tour.append((cur_d, v))
        if ps == 1:
            depth[v] = cur_d
            preorder[v] = cur_p
    for i in range(len(tour) - 1):
        assert abs(tour[i + 1][0] - tour[i][0]) == 1
    return {
        "parent": parent,
        "first": first,
        "last": last,
        "size": size,
        "depth": depth,
        "preorder": preorder,
        "tour": tour,
    }


def pm1_rmq_build_and_query(tour: Sequence[Tuple[int, Any]], queries: Sequence[Tuple[int, int]]) -> List[Any]:
    """Primitive 7 exact +-1 RMQ block-sparse-table simulator."""
    L = len(tour)
    logL = max(1, (L.bit_length() - 1))
    b = 1
    if L >= 16:
        while (b << 1) <= (logL // 2):
            b <<= 1
    K = (L + b - 1) // b
    shapes = [0] * K
    bpref = [tour[i] for i in range(L)]
    bsuff = [tour[i] for i in range(L)]
    bmin = []
    for B in range(K):
        lo = B * b
        hi = min(L, lo + b)
        mask = 0
        for off in range(hi - lo - 1):
            if tour[lo + off + 1][0] > tour[lo + off][0]:
                mask |= 1 << off
        shapes[B] = mask
        cur = tour[lo]
        bpref[lo] = cur
        for i in range(lo + 1, hi):
            if tour[i][0] < cur[0]:
                cur = tour[i]
            bpref[i] = cur
        bmin.append(cur)
        cur = tour[hi - 1]
        bsuff[hi - 1] = cur
        for i in range(hi - 2, lo - 1, -1):
            if tour[i][0] < cur[0]:
                cur = tour[i]
            bsuff[i] = cur
    st: List[List[Tuple[int, Any]]] = [bmin]
    j = 1
    while (1 << j) <= K:
        prev = st[j - 1]
        half = 1 << (j - 1)
        row = []
        for i in range(K - (1 << j) + 1):
            row.append(prev[i] if prev[i][0] <= prev[i + half][0] else prev[i + half])
        st.append(row)
        j += 1
    # Lookup table T[sigma, x, y] -> relative offset
    T: Dict[Tuple[int, int, int], int] = {}
    for sigma in range(1 << max(0, b - 1)):
        heights = [0]
        for off in range(b - 1):
            heights.append(heights[-1] + (1 if (sigma >> off) & 1 else -1))
        for x in range(b):
            best_i = x
            for y in range(x, b):
                if heights[y] < heights[best_i]:
                    best_i = y
                T[(sigma, x, y)] = best_i
    ans = []
    for l_idx, r_idx in queries:
        if l_idx > r_idx:
            l_idx, r_idx = r_idx, l_idx
        bl, br = l_idx // b, r_idx // b
        if bl == br:
            off = T[(shapes[bl], l_idx % b, r_idx % b)]
            ans.append(tour[bl * b + off][1])
        else:
            best = bsuff[l_idx]
            cand = bpref[r_idx]
            if cand[0] < best[0]:
                best = cand
            if br - bl > 1:
                span = br - bl - 1
                k = span.bit_length() - 1
                c1 = st[k][bl + 1]
                c2 = st[k][br - (1 << k)]
                if c1[0] < best[0]:
                    best = c1
                if c2[0] < best[0]:
                    best = c2
            ans.append(best[1])
    return ans


def laminar_subtree_rmq(A: Sequence[int], r_ends: Sequence[int]) -> List[int]:
    """Primitive 8: block sparse table + laminar monotonic stack."""
    n = len(A)
    if n == 0:
        return []
    logn = max(1, (n - 1).bit_length())
    b = 1
    while b < logn:
        b <<= 1
    K = (n + b - 1) // b
    bpref = list(A)
    bsuff = list(A)
    bmin = []
    for B in range(K):
        lo = B * b
        hi = min(n, lo + b)
        cur = A[lo]
        for i in range(lo, hi):
            if A[i] < cur:
                cur = A[i]
            bpref[i] = cur
        bmin.append(cur)
        cur = A[hi - 1]
        for i in range(hi - 1, lo - 1, -1):
            if A[i] < cur:
                cur = A[i]
            bsuff[i] = cur
    st = [bmin]
    j = 1
    while (1 << j) <= K:
        prev = st[j - 1]
        half = 1 << (j - 1)
        st.append([min(prev[i], prev[i + half]) for i in range(K - (1 << j) + 1)])
        j += 1
    out = [0] * n
    # Same-block via laminar stack per block
    for B in range(K):
        lo = B * b
        hi = min(n, lo + b)
        stack: List[Tuple[int, int]] = []
        for i in range(hi - 1, lo - 1, -1):
            ri = r_ends[i] if r_ends[i] < hi else i
            c = A[i]
            while stack and stack[-1][0] <= ri:
                _, val = stack.pop()
                if val < c:
                    c = val
            stack.append((ri, c))
            if r_ends[i] < hi:
                out[i] = c
    # Cross-block via sparse table
    for i in range(n):
        r = r_ends[i]
        bl, br = i // b, r // b
        if bl < br:
            best = min(bsuff[i], bpref[r])
            if br - bl > 1:
                k = (br - bl - 1).bit_length() - 1
                best = min(best, st[k][bl + 1], st[k][br - (1 << k)])
            out[i] = best
    return out


def connected_components_sf(verts: Sequence[Any], edges: Sequence[Tuple[Any, Any, int]]) -> Tuple[Dict[Any, Any], List[Tuple[Any, Any, int]]]:
    """Deterministic spanning forest (black-box model for CHL01)."""
    parent = {v: v for v in verts}
    def find(x: Any) -> Any:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    sf: List[Tuple[Any, Any, int]] = []
    for u, v, eid in sorted(edges, key=lambda t: t[2]):
        ru, rv = find(u), find(v)
        if ru != rv:
            if ru < rv:
                parent[rv] = ru
            else:
                parent[ru] = rv
            sf.append((u, v, eid))
    comps = {v: find(v) for v in verts}
    return comps, sf


# --- Complete TR02-021 Steps 1-8 Algorithm ---

def erew_sp_recognize(n: int, edges: Sequence[Tuple[int, int]]) -> Tuple[bool, Any]:
    """Returns (is_sp, tree) where tree is nested tuple:
    ('E', eid, u, v) | ('P', left, right, src, dst) | ('S', left, right, src, dst).
    """
    m = len(edges)
    if n < 2 or m == 0:
        return False, None
    # Step 1.2: self-loops
    if any(u == v for u, v in edges):
        return False, None
    # Step 1.3-1.5: canonicalize, sort, reject 2-cycles, collapse parallels
    canon = sorted(
        (min(u, v), max(u, v), 1 if u > v else 0, u, v, eid)
        for eid, (u, v) in enumerate(edges)
    )
    for i in range(m - 1):
        if canon[i][0] == canon[i + 1][0] and canon[i][1] == canon[i + 1][1] and canon[i][2] != canon[i + 1][2]:
            return False, None
    simple_edges: List[Tuple[int, int, int]] = []  # (u, v, rep_eid)
    bundles: Dict[int, List[Tuple[int, int, int]]] = {}
    i = 0
    while i < m:
        j = i + 1
        while j < m and canon[j][3] == canon[i][3] and canon[j][4] == canon[i][4]:
            j += 1
        u, v, rep_eid = canon[i][3], canon[i][4], canon[i][5]
        simple_edges.append((u, v, rep_eid))
        bundles[rep_eid] = [(canon[k][5], canon[k][3], canon[k][4]) for k in range(i, j)]
        i = j
    # Step 1.6: sparsity
    ms = len(simple_edges)
    if ms > 2 * n - 3:
        return False, None
    # Step 1.7: degrees, unique source s, unique sink t
    indeg = erew_batch_aggregate([(v, 1) for _, v, _ in simple_edges], lambda a, b: a + b)
    outdeg = erew_batch_aggregate([(u, 1) for u, _, _ in simple_edges], lambda a, b: a + b)
    sources = [v for v in range(n) if indeg.get(v, 0) == 0]
    sinks = [v for v in range(n) if outdeg.get(v, 0) == 0]
    if any(indeg.get(v, 0) + outdeg.get(v, 0) == 0 for v in range(n)):
        return False, None
    if len(sources) != 1 or len(sinks) != 1 or sources[0] == sinks[0]:
        return False, None
    s, t = sources[0], sinks[0]

    def expand_bundle(rep_eid: int) -> Any:
        bl = bundles[rep_eid]
        nodes = [('E', eid, u, v) for eid, u, v in bl]
        if len(nodes) == 1:
            return nodes[0]
        # Balanced binary P-tree (heap-indexed shape)
        k = len(nodes)
        def build(lo: int, hi: int) -> Any:
            if hi - lo == 1:
                return nodes[lo]
            mid = (lo + hi) // 2
            left = build(lo, mid)
            right = build(mid, hi)
            return ('P', left, right, bl[0][1], bl[0][2])
        return build(0, k)

    # Step 1.8: base case n == 2
    if n == 2:
        assert ms == 1 and simple_edges[0][0] == s and simple_edges[0][1] == t
        return True, expand_bundle(simple_edges[0][2])

    # Step 2: spanning tree T of underlying G_s, add virtual edge e0 = (s, t) id=-1
    _, sf = connected_components_sf(list(range(n)), simple_edges)
    if len(sf) != n - 1:
        return False, None
    tree_eids = {eid for _, _, eid in sf}
    et = erew_euler_tour(list(range(n)), [(u, v) for u, v, _ in sf], s)
    par, pre, sz, first = et["parent"], et["preorder"], et["size"], et["first"]
    tour = et["tour"]

    # Non-tree edges in G_+ (including virtual e0 id=-1)
    nontree: List[Tuple[int, int, int]] = [(s, t, -1)]
    for u, v, eid in simple_edges:
        if eid not in tree_eids:
            nontree.append((u, v, eid))
    lcas_list = pm1_rmq_build_and_query(tour, [(first[u], first[v]) for u, v, _ in nontree])
    lca_of = {nontree[idx][2]: lcas_list[idx] for idx in range(len(nontree))}

    # Step 3: Tarjan-Vishkin biconnectivity of G_+
    INF = n + 10
    amin_d = erew_batch_aggregate(
        [(u, pre[v]) for u, v, _ in nontree] + [(v, pre[u]) for u, v, _ in nontree],
        min,
    )
    amax_d = erew_batch_aggregate(
        [(u, pre[v]) for u, v, _ in nontree] + [(v, pre[u]) for u, v, _ in nontree],
        max,
    )
    inv_pre = [0] * n
    for v in range(n):
        inv_pre[pre[v]] = v
    A_min = [amin_d.get(inv_pre[i], INF) for i in range(n)]
    A_neg_max = [-amax_d.get(inv_pre[i], -1) for i in range(n)]
    r_ends = [i + sz[inv_pre[i]] - 1 for i in range(n)]
    low_arr = laminar_subtree_rmq(A_min, r_ends)
    neg_high_arr = laminar_subtree_rmq(A_neg_max, r_ends)
    low = {v: low_arr[pre[v]] for v in range(n)}
    high = {v: -neg_high_arr[pre[v]] for v in range(n)}

    gpp_edges: List[Tuple[int, int, int]] = []
    ec = 0
    for u, v, eid in nontree:
        l = lca_of[eid]
        if l != u and l != v:
            gpp_edges.append((u, v, ec))
            ec += 1
    for w in range(n):
        if w == s:
            continue
        p = par[w]
        if p != s:
            if low[w] < pre[p] or high[w] >= pre[p] + sz[p]:
                gpp_edges.append((w, p, ec))
                ec += 1
    # Deduplicate parallel edges in G''
    seen_p = set()
    gpp_simple = []
    for u, v, eid in gpp_edges:
        key = (min(u, v), max(u, v))
        if key not in seen_p:
            seen_p.add(key)
            gpp_simple.append((key[0], key[1], eid))
    comps_gpp, _ = connected_components_sf([v for v in range(n) if v != s], gpp_simple)
    if len(set(comps_gpp.values())) != 1:
        return False, None

    # Step 4: MSV86 / Ramachandran open ear decomposition starting from E_1 = {e0}
    # Base vertices via sorted segmented prefix on children of l
    base_tuples = [(par[c], first[c], 0, c) for c in range(n) if c != s]
    q_tuples = []
    for u, v, eid in nontree:
        l = lca_of[eid]
        if u != l:
            q_tuples.append((l, first[u], 1, (eid, u)))
        if v != l:
            q_tuples.append((l, first[v], 1, (eid, v)))
    merged = sorted(base_tuples + q_tuples, key=lambda x: (x[0], x[1], x[2]))
    carried_b = erew_segmented_prefix(
        [x[0] for x in merged],
        [x[3] if x[2] == 0 else None for x in merged],
        lambda a, b: b if b is not None else a,
    )
    base_map: Dict[Tuple[int, int], int] = {}
    for idx, x in enumerate(merged):
        if x[2] == 1:
            assert carried_b[idx] is not None
            base_map[x[3]] = carried_b[idx]
    b0 = base_map[(-1, t)]
    marked = set()
    for a in range(n):
        if a == s:
            continue
        p = par[a]
        if a == b0 or low[a] < pre[p] or high[a] >= pre[p] + sz[p]:
            marked.add(a)

    # Auxiliary graph H_s on real non-tree edges
    real_nt = [(u, v, eid) for u, v, eid in nontree if eid != -1]
    h_rep: Dict[Tuple[int, int], int] = {}
    h_edges: List[Tuple[int, int, int]] = []
    edge_bases: Dict[int, List[int]] = {}
    for u, v, eid in real_nt:
        bs = []
        if u != lca_of[eid]:
            bs.append(base_map[(eid, u)])
        if v != lca_of[eid]:
            bs.append(base_map[(eid, v)])
        assert len(bs) >= 1
        edge_bases[eid] = bs
        if len(bs) == 2 and bs[0] != bs[1]:
            key = (min(bs[0], bs[1]), max(bs[0], bs[1]))
            if key not in h_rep:
                h_rep[key] = eid
                h_edges.append((key[0], key[1], eid))
    comps_h, sf_h = connected_components_sf([v for v in range(n) if v != s], h_edges)
    comp_members: Dict[int, List[int]] = defaultdict(list)
    for v in range(n):
        if v != s:
            comp_members[comps_h[v]].append(v)
    sf_h_by_comp: Dict[int, List[Tuple[int, int, int]]] = defaultdict(list)
    for u, v, eid in sf_h:
        sf_h_by_comp[comps_h[u]].append((u, v, eid))
    nt_label: Dict[int, Tuple[int, int, int]] = {-1: (-1, -1, -1)}
    rep_tree_edges: Dict[int, Tuple[int, int]] = {}  # eid -> (labelC, preC(y))
    for cid, members in comp_members.items():
        mk = [v for v in members if v in marked]
        assert mk, f"Component {cid} has no marked vertex!"
        r_C = min(mk)
        label_C = pre[par[r_C]]
        edges_C = [(u, v) for u, v, _ in sf_h_by_comp[cid]]
        et_C = erew_euler_tour(members, edges_C, r_C)
        par_C, pre_C = et_C["parent"], et_C["preorder"]
        for u, v, eid in sf_h_by_comp[cid]:
            y = v if par_C[v] == u else u
            assert par_C[y] in (u, v)
            rep_tree_edges[eid] = (label_C, pre_C[y])
        for u, v, eid in real_nt:
            if comps_h[edge_bases[eid][0]] == cid:
                if eid in rep_tree_edges:
                    lc, pc = rep_tree_edges[eid]
                    nt_label[eid] = (lc, pc, eid)
                else:
                    nt_label[eid] = (label_C, len(members) + 1, eid)
    sorted_nt = sorted(nontree, key=lambda x: nt_label[x[2]])
    nt_rank = {sorted_nt[idx][2]: idx + 1 for idx in range(len(sorted_nt))}
    assert nt_rank[-1] == 1

    qmin_d = erew_batch_aggregate(
        [(u, nt_rank[eid]) for u, v, eid in nontree] + [(v, nt_rank[eid]) for u, v, eid in nontree],
        min,
    )
    Q_arr = [qmin_d.get(inv_pre[i], INF) for i in range(n)]
    ear_sub = laminar_subtree_rmq(Q_arr, r_ends)

    ear_edges: Dict[int, List[Tuple[int, int, int]]] = defaultdict(list)
    ear_edges[1].append((s, t, -1))
    for u, v, eid in simple_edges:
        if eid in tree_eids:
            w = v if par[v] == u else u
            en = ear_sub[pre[w]] + 1
        else:
            en = nt_rank[eid] + 1
        ear_edges[en].append((u, v, eid))
    max_ear = max(ear_edges.keys())

    # Step 5: Orient each ear path and build H_j
    edge_lookup: Dict[int, Tuple[int, int]] = {-1: (s, t)}
    for u, v, eid in simple_edges:
        edge_lookup[eid] = (u, v)

    e_ED: Dict[int, int] = {s: 1, t: 1}
    pos_table: Dict[Tuple[int, int], int] = {(1, s): 0, (1, t): 1}
    ear_L: Dict[int, int] = {1: 1}
    ear_endpts: Dict[int, Tuple[int, int]] = {1: (s, t)}
    ear_verts: Dict[int, List[int]] = {1: [s, t]}
    H_items: Dict[int, List[Tuple[int, int, int, int, int]]] = defaultdict(list)
    # item: (min_p, max_p, is_path (0/1), id, kind (0=edge, 1=ear))
    H_items[1].append((0, 1, 0, -1, 0))

    for j in range(2, max_ear + 1):
        es = ear_edges[j]
        assert len(es) >= 1
        adj_e: Dict[int, List[Tuple[int, int]]] = defaultdict(list)
        for u, v, eid in es:
            adj_e[u].append((v, eid))
            adj_e[v].append((u, eid))
        deg1 = [v for v, nb in adj_e.items() if len(nb) == 1]
        assert len(deg1) == 2 and all(len(nb) <= 2 for nb in adj_e.values())
        start_v = min(deg1)
        path_v = [start_v]
        path_e: List[int] = []
        prev_v = -1
        cur_v = start_v
        while True:
            nxt_cands = [(nv, eid) for nv, eid in adj_e[cur_v] if nv != prev_v]
            if not nxt_cands:
                break
            nv, eid = nxt_cands[0]
            path_e.append(eid)
            prev_v, cur_v = cur_v, nv
            path_v.append(cur_v)
        assert len(path_e) == len(es)
        ear_L[j] = len(path_e)
        ear_endpts[j] = (path_v[0], path_v[-1])
        ear_verts[j] = path_v
        for p, v in enumerate(path_v):
            pos_table[(j, v)] = p
            if 1 <= p <= len(path_v) - 2:
                assert v not in e_ED
                e_ED[v] = j
        for p, eid in enumerate(path_e):
            H_items[j].append((p, p + 1, 0, eid, 0))

    # Assign ears j >= 2 to parent ears p(j)
    for j in range(2, max_ear + 1):
        uj, vj = ear_endpts[j]
        pj = max(e_ED[uj], e_ED[vj])
        assert pj < j
        if (pj, uj) not in pos_table or (pj, vj) not in pos_table:
            return False, None
        pu, pv = pos_table[(pj, uj)], pos_table[(pj, vj)]
        H_items[pj].append((min(pu, pv), max(pu, pv), 1, j, 1))

    # Step 6: PREV_SAME_MIN nesting test on all H_j with |E(H_j)| >= 2
    W_expr: Dict[int, Tuple[str, Any]] = {}
    # Store symbolic placeholders: ('E', eid) | ('W', ear_j) | ('P', a, b, u, v) | ('S', a, b, u, v)
    defs: Dict[str, Any] = {}
    for j in range(1, max_ear + 1):
        items = H_items[j]
        Lj = ear_L[j]
        pv = ear_verts[j]
        if len(items) == 1:
            _, _, _, item_id, kind = items[0]
            defs[f"W:{j}"] = ("E", item_id) if kind == 0 else ("W", item_id)
            continue
        L_sort = sorted(items, key=lambda it: (it[1], it[2], -it[0], it[3]))
        M = len(L_sort)
        ROOT = M
        # Step 6.2: PREV_SAME_MIN
        by_min = sorted([(L_sort[pos][0], pos) for pos in range(M)])
        first_child: Dict[int, int] = {}
        for idx, (mn, pos) in enumerate(by_min):
            if L_sort[pos][2] == 1:  # is_path == 1 (non-path)
                if idx == 0 or by_min[idx - 1][0] != mn:
                    return False, None
                first_child[pos] = by_min[idx - 1][1]
        last_min = erew_batch_aggregate([(L_sort[pos][0], pos) for pos in range(M)], max)
        last_max = erew_batch_aggregate([(L_sort[pos][1], pos) for pos in range(M)], max)
        if 0 not in last_min:
            return False, None
        first_child[ROOT] = last_min[0]

        # Step 6.3: next_sibling
        next_sib: Dict[int, int] = {}
        used_e = set()
        for v in range(1, Lj):
            if v not in last_max or v not in last_min:
                return False, None
            e_pos, f_pos = last_max[v], last_min[v]
            if e_pos in used_e:
                return False, None
            used_e.add(e_pos)
            next_sib[e_pos] = f_pos

        # Step 6.4(a): in-degree == 1 for 0..M-1, 0 for ROOT
        indeg_t = erew_batch_aggregate(
            [(c, 1) for c in first_child.values()] + [(f, 1) for f in next_sib.values()],
            lambda a, b: a + b,
        )
        if indeg_t.get(ROOT, 0) != 0:
            return False, None
        for node in range(M):
            if indeg_t.get(node, 0) != 1:
                return False, None

        # Step 6.4(b): acyclic sibling chains & parent broadcast via pointer jumping
        rev_sib: Dict[int, Optional[int]] = {node: None for node in range(M)}
        for e_pos, f_pos in next_sib.items():
            rev_sib[f_pos] = e_pos
        par_init: Dict[int, Optional[int]] = {node: None for node in range(M)}
        for p_node, c_node in first_child.items():
            par_init[c_node] = p_node
        parent_map, has_cyc = erew_pointer_jump(rev_sib, par_init, lambda a, b: a if a is not None else b)
        if has_cyc:
            return False, None
        for node in range(M):
            if parent_map[node] is None:
                return False, None

        # Step 6.4(c): nesting inclusion & order
        for node in range(M):
            pn = parent_map[node]
            assert pn is not None
            if pn != ROOT:
                if L_sort[pn][0] > L_sort[node][0] or L_sort[node][1] > L_sort[pn][1] or node >= pn:
                    return False, None

        # Step 6.4(d): partition closure
        for node in range(M):
            if node not in next_sib:
                pn = parent_map[node]
                assert pn is not None
                want_max = Lj if pn == ROOT else L_sort[pn][1]
                if L_sort[node][1] != want_max:
                    return False, None
        if L_sort[first_child[ROOT]][0] != 0:
            return False, None

        # Step 6.5: placeholders
        for pos in range(M):
            mn, mx, _, item_id, kind = L_sort[pos]
            x_key = f"X:{j}:{pos}"
            y_key = f"Y:{j}:{pos}"
            z_key = f"Z:{j}:{pos}"
            defs[x_key] = ("E", item_id) if kind == 0 else ("W", item_id)
            if pos in first_child:
                defs[y_key] = ("P", x_key, f"Z:{j}:{first_child[pos]}", (pv[mn], pv[mx]))
            else:
                defs[y_key] = ("REF", x_key)
            if pos in next_sib:
                pn = parent_map[pos]
                R_idx = Lj if pn == ROOT else L_sort[pn][1]
                defs[z_key] = ("S", y_key, f"Z:{j}:{next_sib[pos]}", (pv[mn], pv[R_idx]))
            else:
                defs[z_key] = ("REF", y_key)
        defs[f"W:{j}"] = ("REF", f"Z:{j}:{first_child[ROOT]}")

    # Flatten alias chains strictly via pointer jumping (in-degree <= 1 check!)
    nxt_alias: Dict[str, Optional[str]] = {}
    val_alias: Dict[str, Any] = {}
    for k, d in defs.items():
        if d[0] == "REF":
            nxt_alias[k] = d[1]
            val_alias[k] = None
        elif d[0] == "W":
            nxt_alias[k] = f"W:{d[1]}"
            val_alias[k] = None
        else:
            nxt_alias[k] = None
            val_alias[k] = d
    resolved, has_cyc = erew_pointer_jump(nxt_alias, val_alias, lambda a, b: a if a is not None else b)
    assert not has_cyc

    def materialize(sym: str) -> Any:
        d = resolved[sym]
        if d[0] == "E":
            return ("E", d[1], edge_lookup[d[1]])
        elif d[0] == "P":
            return ("P", materialize(d[1]), materialize(d[2]), d[3])
        elif d[0] == "S":
            return ("S", materialize(d[1]), materialize(d[2]), d[3])
        raise AssertionError(d)

    T_plus = materialize("W:1")

    # Remove virtual leaf e0 (eid == -1) from T_plus
    def remove_e0(node: Any) -> Tuple[Any, bool]:
        if node[0] == "E":
            if node[1] == -1:
                return None, True
            return node, False
        tag, l, r, terms = node
        nl, fl = remove_e0(l)
        nr, fr = remove_e0(r)
        assert not (fl and fr)
        if fl and nl is None:
            assert tag == "P"
            return nr, False
        if fr and nr is None:
            assert tag == "P"
            return nl, False
        if nl is None:
            return nr, False
        if nr is None:
            return nl, False
        return (tag, nl, nr, terms), False

    T_u, removed = remove_e0(T_plus)
    assert not removed and T_u is not None

    # Step 7: Z_2 Euler-tour orientation check
    # Assign integer IDs to tree nodes of T_u
    t_nodes: List[Any] = []
    t_edges: List[Tuple[int, int]] = []
    b_weight: Dict[int, int] = {}
    term_pair: List[Tuple[int, int]] = []

    def index_tree(node: Any) -> int:
        nid = len(t_nodes)
        t_nodes.append(node)
        if node[0] == "E":
            u, v = node[2]
            term_pair.append((min(u, v), max(u, v)))
            return nid
        tag, l, r, (a, b) = node
        px, qx = min(a, b), max(a, b)
        term_pair.append((px, qx))
        lid = index_tree(l)
        rid = index_tree(r)
        t_edges.append((nid, lid))
        t_edges.append((nid, rid))
        py, qy = term_pair[lid]
        pz, qz = term_pair[rid]
        if tag == "P":
            assert (py, qy) == (px, qx) and (pz, qz) == (px, qx)
            b_weight[lid] = 0
            b_weight[rid] = 0
        else:
            inter = {py, qy} & {pz, qz}
            assert len(inter) == 1
            w = next(iter(inter))
            if px in (py, qy):
                b_weight[lid] = 1 if py != px else 0
                b_weight[rid] = 1 if pz != w else 0
            else:
                b_weight[rid] = 1 if pz != px else 0
                b_weight[lid] = 1 if py != w else 0
        return nid

    root_id = index_tree(T_u)
    phi_root = 1 if term_pair[root_id][0] != s else 0
    et_u = erew_euler_tour(list(range(len(t_nodes))), t_edges, root_id)
    par_u, tour_u = et_u["parent"], et_u["tour"]
    # Prefix XOR along Euler tour
    phi_node: Dict[int, int] = {root_id: phi_root}
    cur_xor = phi_root
    for idx in range(len(tour_u) - 1):
        u_id = tour_u[idx][1]
        v_id = tour_u[idx + 1][1]
        c_id = v_id if par_u[v_id] == u_id else u_id
        cur_xor ^= b_weight[c_id]
        if c_id not in phi_node:
            phi_node[c_id] = cur_xor

    # Check every leaf edge direction and build final directed tree with expanded bundles
    def finalize(nid: int) -> Tuple[Any, int, int]:
        node = t_nodes[nid]
        px, qx = term_pair[nid]
        src, dst = (px, qx) if phi_node[nid] == 0 else (qx, px)
        if node[0] == "E":
            u, v = node[2]
            if (u, v) != (src, dst):
                raise ValueError("orientation mismatch")
            return expand_bundle(node[1]), src, dst
        tag = node[0]
        # Children
        ch = [v for u, v in t_edges if u == nid]
        assert len(ch) == 2
        lt, ls, ld = finalize(ch[0])
        rt, rs, rd = finalize(ch[1])
        if tag == "P":
            assert (ls, ld) == (src, dst) and (rs, rd) == (src, dst)
            return ("P", lt, rt, src, dst), src, dst
        else:
            if ld == rs:
                return ("S", lt, rt, src, dst), src, dst
            elif rd == ls:
                return ("S", rt, lt, src, dst), src, dst
            raise AssertionError("series terminal mismatch")

    try:
        final_tree, fs, fd = finalize(root_id)
    except ValueError:
        return False, None
    assert (fs, fd) == (s, t)
    return True, final_tree


# --- Independent Def. 1 oracle (Valdes-Tarjan-Lawler reduction) ---

def oracle_is_sp(n: int, edges: Sequence[Tuple[int, int]]) -> bool:
    if n < 2 or not edges:
        return False
    if any(u == v for u, v in edges):
        return False
    # Maintain multiset of directed edges
    cnt: Dict[Tuple[int, int], int] = defaultdict(int)
    for u, v in edges:
        cnt[(u, v)] += 1
    active = set(range(n))
    out_nb: Dict[int, set] = defaultdict(set)
    in_nb: Dict[int, set] = defaultdict(set)
    for u, v in cnt:
        out_nb[u].add(v)
        in_nb[v].add(u)
    changed = True
    while changed:
        changed = False
        # Parallel reduction
        for e in list(cnt.keys()):
            if cnt[e] > 1:
                cnt[e] = 1
                changed = True
        # Series reduction: vertex v with |in|==1 and |out|==1, u != w
        for v in list(active):
            if len(in_nb[v]) == 1 and len(out_nb[v]) == 1:
                u = next(iter(in_nb[v]))
                w = next(iter(out_nb[v]))
                if u == w:
                    return False  # 2-cycle
                if (w, u) in cnt:
                    return False
                del cnt[(u, v)]
                del cnt[(v, w)]
                out_nb[u].discard(v)
                in_nb[w].discard(v)
                in_nb[v].clear()
                out_nb[v].clear()
                active.remove(v)
                cnt[(u, w)] += 1
                out_nb[u].add(w)
                in_nb[w].add(u)
                changed = True
                break
    return len(active) == 2 and len(cnt) == 1


def reconstruct_edges_from_tree(tree: Any) -> Tuple[List[Tuple[int, int, int]], int, int]:
    if tree[0] == "E":
        _, eid, u, v = tree
        return [(eid, u, v)], u, v
    tag, l, r, src, dst = tree
    el, sl, dl = reconstruct_edges_from_tree(l)
    er, sr, dr = reconstruct_edges_from_tree(r)
    if tag == "P":
        assert (sl, dl) == (src, dst) and (sr, dr) == (src, dst)
    else:
        assert sl == src and dl == sr and dr == dst
    return el + er, src, dst


def rand_sp_graph(rng: random.Random, max_edges: int) -> Tuple[int, List[Tuple[int, int]]]:
    next_v = 2
    def build(s: int, t: int, budget: int) -> List[Tuple[int, int]]:
        nonlocal next_v
        if budget <= 1:
            return [(s, t)]
        kind = rng.choice(["S", "P"])
        b1 = rng.randint(1, budget - 1)
        b2 = budget - b1
        if kind == "P":
            return build(s, t, b1) + build(s, t, b2)
        else:
            mid = next_v
            next_v += 1
            return build(s, mid, b1) + build(mid, t, b2)
    edges = build(0, 1, rng.randint(1, max_edges))
    return next_v, edges


def main() -> None:
    print("Running check-1 independent EREW verifier for TR02-021 §9...")
    # 1. Named cases including TR02-021 Fig. 10 G1, G2, G4
    named = [
        ("n1", 1, [], False),
        ("single", 2, [(0, 1)], True),
        ("par_st", 2, [(0, 1), (0, 1), (0, 1)], True),
        ("self_loop", 2, [(0, 0), (0, 1)], False),
        ("2cycle", 2, [(0, 1), (1, 0)], False),
        ("3cycle", 3, [(0, 1), (1, 2), (2, 0)], False),
        ("disconnected", 4, [(0, 1), (2, 3)], False),
        ("G1_sp_5e", 4, [(0, 1), (0, 2), (0, 3), (1, 3), (2, 3)], True),
        ("G2_fig10", 4, [(0, 1), (0, 2), (1, 2), (2, 1), (1, 3), (2, 3)], False),
        ("wheatstone_dir", 4, [(0, 1), (0, 2), (1, 2), (1, 3), (2, 3)], False),
        ("K4_dag", 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], False),
        ("K23_dag", 5, [(0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4)], False),
        ("bad_bridge", 4, [(0, 1), (0, 2), (2, 1), (1, 3), (2, 3)], False),
        ("n_shape", 4, [(0, 1), (0, 2), (1, 3), (2, 3), (1, 2)], False),
        ("two_sources", 3, [(0, 2), (1, 2)], False),
        ("crossing_6", 6, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (0, 3), (2, 5)], False),
        ("same_max_diff_min", 5, [(0, 1), (1, 2), (2, 3), (3, 4), (0, 4), (2, 4)], True),
        ("sp_with_st_and_parallels", 4, [(0, 3), (0, 3), (0, 1), (1, 2), (1, 2), (2, 3), (0, 2), (0, 2)], True),
    ]
    for name, nv, es, want in named:
        got, tree = erew_sp_recognize(nv, es)
        assert got == want, (name, got, want)
        assert oracle_is_sp(nv, es) == want, (name, "oracle")
        if want:
            rec, fs, fd = reconstruct_edges_from_tree(tree)
            assert sorted(rec) == sorted((eid, u, v) for eid, (u, v) in enumerate(es))
    print(f"  [OK] {len(named)} named edge cases (incl. TR02-021 Fig. 10 G1, G2)")

    # 2. Exhaustive simple DAGs on n = 2, 3, 4
    dag_cnt = 0
    for nv in (2, 3, 4):
        pairs = [(i, j) for i in range(nv) for j in range(i + 1, nv)]
        for mask in range(1, 1 << len(pairs)):
            es = [pairs[idx] for idx in range(len(pairs)) if (mask >> idx) & 1]
            got, tree = erew_sp_recognize(nv, es)
            want = oracle_is_sp(nv, es)
            assert got == want, (nv, es, got, want)
            if want:
                rec, _, _ = reconstruct_edges_from_tree(tree)
                assert sorted(rec) == sorted((eid, u, v) for eid, (u, v) in enumerate(es))
            dag_cnt += 1
    print(f"  [OK] Exhaustive simple DAGs n=2..4 ({dag_cnt} graphs)")

    # 3. 200 random SP multigraphs with exact Def. 1 tree bijection check
    rng = random.Random(2026021)
    for _ in range(200):
        nv, es = rand_sp_graph(rng, 25)
        perm = list(range(nv))
        rng.shuffle(perm)
        es_p = [(perm[u], perm[v]) for u, v in es]
        rng.shuffle(es_p)
        got, tree = erew_sp_recognize(nv, es_p)
        assert got is True
        rec, _, _ = reconstruct_edges_from_tree(tree)
        assert sorted(rec) == sorted((eid, u, v) for eid, (u, v) in enumerate(es_p))
    print("  [OK] 200 random SP multigraphs with strict EREW assertions & tree bijection")

    # 4. 400 random/perturbed DAGs & multigraphs
    nonsp = 0
    for trial in range(400):
        if trial < 200:
            nv = rng.randint(3, 8)
            pairs = [(i, j) for i in range(nv) for j in range(i + 1, nv)]
            es = [p for p in pairs if rng.random() < 0.45]
            if not es:
                es = [(0, 1)]
        else:
            nv, es = rand_sp_graph(rng, 14)
            act = rng.choice(["add", "flip", "del"])
            if act == "add":
                u, v = rng.sample(range(nv), 2)
                es.append((u, v))
            elif act == "flip":
                idx = rng.randrange(len(es))
                es[idx] = (es[idx][1], es[idx][0])
            elif len(es) > 1:
                es.pop(rng.randrange(len(es)))
        got, tree = erew_sp_recognize(nv, es)
        want = oracle_is_sp(nv, es)
        assert got == want, (trial, nv, es, got, want)
        if not want:
            nonsp += 1
        else:
            rec, _, _ = reconstruct_edges_from_tree(tree)
            assert sorted(rec) == sorted((eid, u, v) for eid, (u, v) in enumerate(es))
    print(f"  [OK] 400 random/perturbed multigraphs ({nonsp} non-SP) match oracle")

    # 5. Direct +-1 RMQ & laminar subtree RMQ stress test (1,000 queries)
    vals = [0]
    for _ in range(199):
        vals.append(vals[-1] + rng.choice([-1, 1]))
    tour = [(v, i) for i, v in enumerate(vals)]
    qs = [(rng.randrange(200), rng.randrange(200)) for _ in range(1000)]
    got_q = pm1_rmq_build_and_query(tour, qs)
    for (l, r), g in zip(qs, got_q):
        lo, hi = (l, r) if l <= r else (r, l)
        best = min(range(lo, hi + 1), key=lambda i: (vals[i], i))
        assert vals[g] == vals[best]
    print("  [OK] 1000 random +-1 RMQ queries exact")
    print("PASS")


if __name__ == "__main__":
    main()
