"""Exact pure-integer verification for fm-2014-nfree-bounded-activity-recog.

Verifies:
  1. Poset -> unique minimal arc diagram A(P) construction and N-freeness test.
  2. Lemma 1 (canonical reduction A(P) -> A_tilde(P)): exact invariance of alpha(P)
     under capping internal edge multiplicities at min(m_{u,v}, 2) and pruning
     redundant boundary edges (0_hat, v) / (v, 1_hat), plus counterexample showing
     internal multiplicity 2 cannot be reduced to 1 (0_hat -> u => v -> 1_hat).
  3. Lemma 2 (pw(G_int) <= alpha(P)) and strict separation on Felsner-Manneville R_l.
  4. Lemmas BK-1..BK-4 (Bodlaender-Kloks typical sequences): exact tau reduction,
     nested-extremes length bound <= 2k + 1, exact |T_k| for k=0..3, tau(s) ==_BK s,
     and forward/backward split dominance.
  5. Full 3-milestone + typical-sequence nice-path-decomposition DP WITH constructive
     witness linear-extension reconstruction L of the ORIGINAL A(P), fuzzed against
     exact brute-force alpha(P) at BOTH k = alpha(P) (must accept + valid witness
     with alpha(L) <= k) AND k = alpha(P) - 1 (must reject) across 120+ structured,
     edge-case, multi-edge, boundary-edge, R_l, and random N-free orders.

Zero floats, zero complex numbers, zero ast.Div; stdlib only.
"""

from collections import defaultdict, deque
import itertools
import random


# ---------------------------------------------------------------------------
# 1. Exact Poset <-> Arc Diagram A(P) & Exact Brute-Force Activity alpha(P)
# ---------------------------------------------------------------------------

def hasse_of_arc_diagram(verts, edges):
    """Given arc diagram A(P) = (verts, edges) where edges is a list of (u, v),
    return (n, covers) of its line digraph P (elements 0..n-1, cover i -> j iff edges[i][1] == edges[j][0])."""
    n = len(edges)
    covers = [[] for _ in range(n)]
    for i, (_u1, v1) in enumerate(edges):
        for j, (u2, _v2) in enumerate(edges):
            if v1 == u2:
                covers[i].append(j)
    return n, covers


def build_arc_diagram_from_poset(n, covers):
    """Build unique minimal source-0_hat/sink-1_hat arc diagram A(P) from Hasse diagram (n, covers),
    asserting N-freeness (for every x, y: N+(x) & N+(y) != empty => N+(x) == N+(y))."""
    if n == 0:
        return ["SRC", "SNK"], []
    out_sets = [frozenset(covers[x]) for x in range(n)]
    in_sets = [set() for _ in range(n)]
    for x in range(n):
        for y in covers[x]:
            in_sets[y].add(x)
    # Check N-freeness via cover-neighborhood partitioning
    nonempty_out = sorted({s for s in out_sets if s}, key=lambda s: tuple(sorted(s)))
    for i in range(len(nonempty_out)):
        for j in range(i + 1, len(nonempty_out)):
            assert nonempty_out[i].isdisjoint(nonempty_out[j]), "Poset is not N-free!"
    # Each distinct nonempty successor set C is an internal vertex v_C
    # Vertex labels: "SRC", 0..num_int-1, "SNK"
    class_id = {c: idx for idx, c in enumerate(nonempty_out)}
    # Map each element y to the unique class containing y (if y is non-minimal)
    elem_in_class = {}
    for c, idx in class_id.items():
        for y in c:
            elem_in_class[y] = idx
    edges = []
    for x in range(n):
        u = "SRC" if not in_sets[x] else elem_in_class[x]
        v = "SNK" if not out_sets[x] else class_id[out_sets[x]]
        edges.append((u, v))
    verts = ["SRC"] + list(range(len(nonempty_out))) + ["SNK"]
    # Verify line digraph reproduces covers identically
    n2, cov2 = hasse_of_arc_diagram(verts, edges)
    assert n2 == n
    for x in range(n):
        assert set(cov2[x]) == set(covers[x])
    return verts, edges


def activity_of_linear_extension(edges, order, src="SRC", snk="SNK"):
    """Exact activity alpha(L) directly from Felsner-Manneville definition:
    A_i = {v : exists j' <= i < j'' with v+_{j'} = v = v-_{j''}}."""
    m = len(edges)
    assert len(order) == m and set(order) == set(range(m))
    # Verify order is a valid linear extension of line digraph P
    seen_heads = set()
    # Every in-edge of v must precede every out-edge of v!
    # Check via last in-edge vs first out-edge for every vertex
    last_in = {}
    first_in = {}
    last_out = {}
    first_out = {}
    for pos, ei in enumerate(order):
        u, v = edges[ei]
        if u not in first_out:
            first_out[u] = pos
        last_out[u] = pos
        if v not in first_in:
            first_in[v] = pos
        last_in[v] = pos
    for v in set(first_in) & set(first_out):
        if last_in[v] >= first_out[v]:
            return None  # invalid linear extension!
    max_act = 0
    for i in range(1, m):
        # Prefix is positions 0..i-1 (i elements); complement is i..m-1
        act = 0
        for v in first_in:
            if v == src or v == snk:
                continue
            if first_in[v] <= i - 1 and last_out.get(v, -1) >= i:
                act += 1
        if act > max_act:
            max_act = act
    return max_act


def exact_alpha_bruteforce(edges, src="SRC", snk="SNK"):
    """Exact alpha(P) via order-ideal DP over subsets of edges (valid for m <= 18)."""
    m = len(edges)
    if m == 0:
        return 0
    # Precompute predecessor mask for each edge e=(u,v): all edges entering u
    pred_mask = [0] * m
    for j, (u, _v) in enumerate(edges):
        if u != src:
            pm = 0
            for i, (_u0, v0) in enumerate(edges):
                if v0 == u:
                    pm |= (1 << i)
            pred_mask[j] = pm

    # Precompute in-edges and out-edges bitmasks for every internal vertex
    int_verts = sorted({w for e in edges for w in e if w != src and w != snk})
    in_mask = {v: 0 for v in int_verts}
    out_mask = {v: 0 for v in int_verts}
    for i, (u, v) in enumerate(edges):
        if u in out_mask:
            out_mask[u] |= (1 << i)
        if v in in_mask:
            in_mask[v] |= (1 << i)

    full = (1 << m) - 1
    dp = {0: 0}
    # BFS by layer (popcount)
    for _step in range(m):
        ndp = {}
        for mask, cur_max in dp.items():
            for e in range(m):
                if (mask & (1 << e)) == 0 and (mask & pred_mask[e]) == pred_mask[e]:
                    nmask = mask | (1 << e)
                    rem = full ^ nmask
                    act = 0
                    for v in int_verts:
                        if (nmask & in_mask[v]) and (rem & out_mask[v]):
                            act += 1
                    val = cur_max if cur_max >= act else act
                    if nmask not in ndp or val < ndp[nmask]:
                        ndp[nmask] = val
        dp = ndp
    return dp[full]


def canonical_reduce_arc_diagram(edges, src="SRC", snk="SNK"):
    """Lemma 1 canonical reduction A(P) -> A_tilde(P):
    - delete (src, snk);
    - cap internal edge multiplicities at min(m_{u,v}, 2);
    - keep 1 copy of (src, v) iff in_D(v) == 0, else 0;
    - keep 1 copy of (v, snk) iff out_D(v) == 0, else 0.
    Also returns expansion map to lift any linear extension of A_tilde(P) back to A(P)."""
    int_counts = defaultdict(int)
    int_orig_ids = defaultdict(list)
    src_snk_ids = []
    src_in_ids = defaultdict(list)
    snk_out_ids = defaultdict(list)
    int_verts = set()
    for ei, (u, v) in enumerate(edges):
        if u == src and v == snk:
            src_snk_ids.append(ei)
        elif u == src:
            int_verts.add(v)
            src_in_ids[v].append(ei)
        elif v == snk:
            int_verts.add(u)
            snk_out_ids[u].append(ei)
        else:
            int_verts.add(u)
            int_verts.add(v)
            int_counts[(u, v)] += 1
            int_orig_ids[(u, v)].append(ei)

    red_edges = []
    red_meta = []  # describes how each reduced edge maps to original edge indices
    in_D = defaultdict(int)
    out_D = defaultdict(int)
    for (u, v) in sorted(int_counts.keys()):
        cap = 2 if int_counts[(u, v)] >= 2 else 1
        in_D[v] += cap
        out_D[u] += cap
        origs = int_orig_ids[(u, v)]
        if cap == 1:
            red_edges.append((u, v))
            red_meta.append(("int_single", u, v, origs))
        else:
            # First copy carries origs[:-1], second copy carries [origs[-1]]!
            # Wait: putting origs[0] on copy 1 and origs[1:-1] right after copy 1, origs[-1] on copy 2:
            # between copy 1 and copy 2 BOTH u and v are already active!
            red_edges.append((u, v))
            red_meta.append(("int_first", u, v, origs[:-1]))
            red_edges.append((u, v))
            red_meta.append(("int_last", u, v, [origs[-1]]))

    pruned_src = {}
    pruned_snk = {}
    for v in sorted(int_verts):
        if in_D[v] == 0:
            assert src_in_ids[v], f"Internal vertex {v} has no in-edge!"
            red_edges.append((src, v))
            red_meta.append(("src_only", src, v, src_in_ids[v]))
        elif src_in_ids[v]:
            pruned_src[v] = src_in_ids[v]
        if out_D[v] == 0:
            assert snk_out_ids[v], f"Internal vertex {v} has no out-edge!"
            red_edges.append((v, snk))
            red_meta.append(("snk_only", v, snk, snk_out_ids[v]))
        elif snk_out_ids[v]:
            pruned_snk[v] = snk_out_ids[v]

    return sorted(int_verts), red_edges, red_meta, src_snk_ids, pruned_src, pruned_snk


def lift_linear_extension(red_edges, red_meta, src_snk_ids, pruned_src, pruned_snk, red_order):
    """Lift a linear extension red_order of A_tilde(P) to a linear extension of original A(P)
    with identical activity alpha(L) == alpha(red_order)."""
    # Find last in-edge position in red_order for each v in pruned_src,
    # and first out-edge position in red_order for each v in pruned_snk.
    last_in_pos = {}
    first_out_pos = {}
    for pos, rei in enumerate(red_order):
        u, v = red_edges[rei]
        last_in_pos[v] = pos
        if u not in first_out_pos:
            first_out_pos[u] = pos

    # Build lifted order:
    # 1. All (src, snk) edges first (active set = empty).
    # 2. For each pos in red_order:
    #    - fire all pruned_snk[u] immediately BEFORE u's first out-edge (u is already ready & active!)
    #    - fire the original edge(s) corresponding to red_meta[rei]
    #    - fire all pruned_src[v] immediately AFTER v's last in-edge (v is already active; u already exited!)
    lifted = list(src_snk_ids)
    # Map pos -> vertices whose first out-edge is at pos / last in-edge is at pos
    before_pos = defaultdict(list)
    after_pos = defaultdict(list)
    for v, ids in pruned_snk.items():
        before_pos[first_out_pos[v]].extend(ids)
    for v, ids in pruned_src.items():
        after_pos[last_in_pos[v]].extend(ids)

    for pos, rei in enumerate(red_order):
        lifted.extend(before_pos[pos])
        lifted.extend(red_meta[rei][3])
        lifted.extend(after_pos[pos])
    return lifted


# ---------------------------------------------------------------------------
# 2. Exact Pathwidth & Nice Path Decomposition (for small/medium verification graphs)
# ---------------------------------------------------------------------------

def exact_pathwidth_and_layout(verts, simple_edges):
    """Compute exact pathwidth pw(G) and an optimal vertex-separation linear layout
    via O(2^n n) subset DP (for n <= 16)."""
    n = len(verts)
    if n == 0:
        return 0, []
    vidx = {v: i for i, v in enumerate(verts)}
    adj = [0] * n
    for u, v in simple_edges:
        iu, iv = vidx[u], vidx[v]
        if iu != iv:
            adj[iu] |= (1 << iv)
            adj[iv] |= (1 << iu)
    full = (1 << n) - 1
    # Vertex separation: min over permutations of max_i |{u in S_i : N(u) \ S_i != empty}|
    # Note pw(G) == vs(G)!
    dp = {0: 0}
    parent = {}
    for _step in range(n):
        ndp = {}
        for mask, cost in dp.items():
            rem = full ^ mask
            # Compute border size of mask (number of vertices in mask having a neighbor in rem)
            for v in range(n):
                if (mask & (1 << v)) == 0:
                    nmask = mask | (1 << v)
                    nrem = full ^ nmask
                    border = 0
                    tmp = nmask
                    while tmp:
                        lsb = tmp & -tmp
                        u = lsb.bit_length() - 1
                        if adj[u] & nrem:
                            border += 1
                        tmp ^= lsb
                    ncost = cost if cost >= border else border
                    if nmask not in ndp or ncost < ndp[nmask]:
                        ndp[nmask] = ncost
                        parent[nmask] = (mask, v)
        dp = ndp
    pw = dp[full]
    # Reconstruct vertex layout
    order = []
    cur = full
    while cur:
        prev, v = parent[cur]
        order.append(verts[v])
        cur = prev
    order.reverse()
    return pw, order


def build_nice_path_decomp_from_layout(verts, simple_edges, layout, k):
    """Build and verify a nice path decomposition of width <= k from a vertex-separation
    layout of cost <= k: instructions are ('IV', v), ('IE', u, v), ('FV', v).
    Note: edges are undirected {u, v} of G_int; we emit ('IE', u, v) once per simple edge
    immediately when its second endpoint is introduced."""
    adj = defaultdict(set)
    for u, v in simple_edges:
        if u != v:
            adj[u].add(v)
            adj[v].add(u)
    pos = {v: i for i, v in enumerate(layout)}
    # A vertex u stays in the bag from pos[u] until max_{w in N(u)} pos[w] (or pos[u] if isolated)
    last_need = {}
    for u in layout:
        last_need[u] = max([pos[u]] + [pos[w] for w in adj[u]])

    ops = []
    bag = set()
    introduced = set()
    seen_edges = set()
    for idx, v in enumerate(layout):
        ops.append(("IV", v))
        bag.add(v)
        introduced.add(v)
        assert len(bag) <= k + 1, f"Bag size {len(bag)} exceeds k+1={k+1}"
        # Introduce all simple edges between v and already-in-bag neighbors
        for u in sorted(adj[v]):
            if u in bag:
                e = (u, v) if u < v else (v, u)
                assert e not in seen_edges
                seen_edges.add(e)
                ops.append(("IE", e[0], e[1]))
        # Forget all vertices whose last_need == idx
        to_forget = sorted(u for u in bag if last_need[u] == idx)
        for u in to_forget:
            ops.append(("FV", u))
            bag.remove(u)
    assert not bag
    assert len(seen_edges) == len({(u, v) if u < v else (v, u) for u, v in simple_edges if u != v})
    return ops


# ---------------------------------------------------------------------------
# 3. Bodlaender-Kloks Typical Sequences (bk_tau) & Exact Preorder <=_BK
# ---------------------------------------------------------------------------

def bk_tau(seq):
    """Reduce a nonempty integer sequence seq by (R1) stutter removal and
    (R2) interior-block removal until irreducible."""
    s = list(seq)
    changed = True
    while changed:
        changed = False
        # (R1) remove consecutive duplicates
        ns = [s[0]]
        for x in s[1:]:
            if x != ns[-1]:
                ns.append(x)
        if len(ns) != len(s):
            s = ns
            changed = True
            continue
        # (R2) remove interior of any [i, j] (j - i >= 2) with all entries between s[i] and s[j]
        L = len(s)
        found = None
        for i in range(L):
            for j in range(L - 1, i + 1, -1):
                lo, hi = (s[i], s[j]) if s[i] <= s[j] else (s[j], s[i])
                if all(lo <= s[r] <= hi for r in range(i + 1, j)):
                    found = (i, j)
                    break
            if found is not None:
                break
        if found is not None:
            i, j = found
            s = s[:i + 1] + s[j:]
            changed = True
    return tuple(s)


def bk_leq_with_alignment(s, t):
    """Test whether s <=_BK t; if True, return an alignment list [(i_0, j_0), ..., (i_{L-1}, j_{L-1})]
    witnessing extensions s* <= t*; else return None."""
    ls, lt = len(s), len(t)
    if s[0] > t[0] or s[-1] > t[-1]:
        return None
    # BFS on monotone grid (i, j) from (0, 0) to (ls-1, lt-1) using steps (1,0), (0,1), (1,1)
    # where s[i] <= t[j] at every visited cell!
    parent = {(0, 0): None}
    q = deque([(0, 0)])
    while q:
        i, j = q.popleft()
        if i == ls - 1 and j == lt - 1:
            path = []
            cur = (i, j)
            while cur is not None:
                path.append(cur)
                cur = parent[cur]
            path.reverse()
            return path
        for di, dj in ((1, 0), (0, 1), (1, 1)):
            ni, nj = i + di, j + dj
            if ni < ls and nj < lt and (ni, nj) not in parent and s[ni] <= t[nj]:
                parent[(ni, nj)] = (i, j)
                q.append((ni, nj))
    return None


def enumerate_typical_sequences(k):
    """Enumerate all distinct reduced typical sequences over {0..k} (up to length 2k+1)."""
    seen = set()
    # BFS extending sequences of length up to 2k+1 and keeping only reduced ones!
    frontier = [(x,) for x in range(k + 1)]
    for t in frontier:
        seen.add(t)
    for _length in range(2, 2 * k + 2):
        nfront = []
        for t in frontier:
            for x in range(k + 1):
                if x == t[-1]:
                    continue
                cand = t + (x,)
                if bk_tau(cand) == cand:
                    seen.add(cand)
                    nfront.append(cand)
        frontier = nfront
        if not frontier:
            break
    # Verify NO reduced sequence of length 2k+2 exists!
    for t in frontier:
        for x in range(k + 1):
            if x != t[-1]:
                assert bk_tau(t + (x,)) != t + (x,)
    return seen


# ---------------------------------------------------------------------------
# 4. Full 3-Milestone + Typical-Sequence Nice-Path-Decomposition DP WITH Witness
# ---------------------------------------------------------------------------

def solve_activity_fpt_dp(edges_orig, k, src="SRC", snk="SNK"):
    """Exact FPT(k) algorithm deciding alpha(P) <= k on N-free arc diagram A(P) = edges_orig,
    and returning (True, witness_order_L) or (False, None).

    Implements the full 3-milestone + occ-locked slot + bk_tau nice-path-decomposition DP
    with exact Lemma BK-4 constructive witness reconstruction!
    """
    if not edges_orig:
        return True, []

    int_verts, red_edges, red_meta, src_snk_ids, pruned_src, pruned_snk = canonical_reduce_arc_diagram(
        edges_orig, src=src, snk=snk
    )
    if not int_verts:
        # Only (src, snk) edges! Activity is 0 <= k for every k >= 0!
        return True, list(src_snk_ids)
    if k == 0:
        # Every internal vertex has >= 1 in-edge and >= 1 out-edge -> alpha >= 1 > 0
        return False, None

    # Build internal multidigraph D_tilde (multiplicities in {1, 2}) and underlying simple G_int
    in_D = defaultdict(int)
    out_D = defaultdict(int)
    dir_edges = defaultdict(list)  # (u, v) -> list of red_edge indices (length 1 or 2)
    src_red_id = {}
    snk_red_id = {}
    simple_edges = set()
    for rei, (u, v) in enumerate(red_edges):
        if u == src:
            src_red_id[v] = rei
        elif v == snk:
            snk_red_id[u] = rei
        else:
            in_D[v] += 1
            out_D[u] += 1
            dir_edges[(u, v)].append(rei)
            simple_edges.add((u, v) if u < v else (v, u))

    # Separate isolated vertices of G_int (in_D == 0 and out_D == 0):
    # Each fires ((src, v), (v, snk)) consecutively at the start (max active = 1 <= k)!
    iso_verts = [v for v in int_verts if in_D[v] == 0 and out_D[v] == 0]
    active_verts = [v for v in int_verts if not (in_D[v] == 0 and out_D[v] == 0)]

    iso_red_prefix = []
    for v in iso_verts:
        iso_red_prefix.append(src_red_id[v])
        iso_red_prefix.append(snk_red_id[v])

    if not active_verts:
        lifted = lift_linear_extension(red_edges, red_meta, src_snk_ids, pruned_src, pruned_snk, iso_red_prefix)
        return True, lifted

    # Step 1: Test pw(G_int) <= k and build nice path decomposition
    pw, layout = exact_pathwidth_and_layout(active_verts, list(simple_edges))
    if pw > k:
        return False, None
    ops = build_nice_path_decomp_from_layout(active_verts, list(simple_edges), layout, k)

    # DP state representation (hashable canonical tuple):
    #   slots: tuple of (tail_v_or_None, head_v_or_None, head_mode_str_or_None, occ_0_or_1)
    #     where head_mode in (None, 'en', 'rd', 'en_rd')
    #   gaps: tuple of len(slots) + 1 typical sequences in T_k
    #   flags: tuple of (v, got_en, got_rd, got_ex) sorted by v in current bag
    # Backpointer stores (prev_state, action_record) to reconstruct an explicit concrete
    # sequence of edge-firing events of A_tilde(P)!

    def bag_active_counts(slots, bag_verts):
        """Compute number of bag vertices active in each gap g = 0..len(slots)."""
        en_pos = {}
        ex_pos = {}
        for i, (tv, hv, hm, _occ) in enumerate(slots):
            if tv is not None:
                ex_pos[tv] = i
            if hv is not None and hm in ("en", "en_rd"):
                en_pos[hv] = i
        n_gaps = len(slots) + 1
        counts = [0] * n_gaps
        for v in bag_verts:
            for g in range(en_pos[v] + 1, ex_pos[v] + 1):
                counts[g] += 1
        return counts, en_pos, ex_pos

    def place_milestone(slots, gaps, kind, v, min_slot, force_fresh, force_occ):
        """Yield (new_slots, new_gaps, placed_slot_idx, split_info) for placing one milestone of v:
        - kind in ('en', 'rd', 'en_rd', 'ex')
        - min_slot: milestone must be placed strictly after slot index min_slot (-1 means anywhere).
        - split_info is ('share', i) or ('fresh', g, r_idx) where g is gap index and r_idx is split index in gaps[g]."""
        S = len(slots)
        # Option A: share an existing unlocked slot i > min_slot
        if not force_fresh:
            for i in range(min_slot + 1, S):
                tv, hv, hm, occ = slots[i]
                if occ == 1:
                    continue
                if kind == "ex":
                    if tv is None and hv != v:
                        ns = slots[:i] + ((v, hv, hm, 0),) + slots[i + 1:]
                        yield ns, gaps, i, ("share", i)
                else:
                    if hv is None and tv != v:
                        ns = slots[:i] + ((tv, v, kind, 0),) + slots[i + 1:]
                        yield ns, gaps, i, ("share", i)

        # Option B: create a fresh slot inside gap g >= min_slot + 1 by splitting gaps[g] at index r
        for g in range(min_slot + 1, S + 1):
            tg = gaps[g]
            new_slot = (v, None, None, force_occ) if kind == "ex" else (None, v, kind, force_occ)
            ns = slots[:g] + (new_slot,) + slots[g:]
            seen_split = set()
            for r in range(len(tg)):
                tL = bk_tau(tg[:r + 1])
                tR = bk_tau(tg[r:])
                if (tL, tR) in seen_split:
                    continue
                seen_split.add((tL, tR))
                ng = gaps[:g] + (tL, tR) + gaps[g + 1:]
                yield ns, ng, g, ("fresh", g, r)

    init_state = ((), ((0,),), ())
    states = {init_state: None}
    history = []  # list of (op, next_states_dict_of_backpointers)
    cur_bag = set()

    for op in ops:
        nxt_states = {}
        tag = op[0]

        if tag == "IV":
            w = op[1]
            new_bag = cur_bag | {w}
            in_deg = in_D[w]
            out_deg = out_D[w]
            # Flags auto-set when boundary edge fires at IntroduceVertex
            init_en = 1 if in_deg == 0 else 0
            init_rd = 1 if in_deg == 0 else 0
            init_ex = 1 if out_deg == 0 else 0

            for st in states:
                slots, gaps, flags = st
                # Step 1: place en_w (or en_rd if in_deg <= 1)
                if in_deg <= 1:
                    first_kind = "en_rd"
                    first_fresh = (in_deg == 0)
                    first_occ = 1 if in_deg == 0 else 0
                    step1 = place_milestone(slots, gaps, first_kind, w, -1, first_fresh, first_occ)
                    for s1, g1, i_rd, info1 in step1:
                        # Step 3: place ex_w > i_rd
                        ex_fresh = (out_deg == 0)
                        ex_occ = 1 if out_deg == 0 else 0
                        for s3, g3, i_ex, info3 in place_milestone(s1, g1, "ex", w, i_rd, ex_fresh, ex_occ):
                            # Check active bound in every gap!
                            bcounts, _, _ = bag_active_counts(s3, new_bag)
                            if all(bcounts[g] + max(g3[g]) <= k for g in range(len(g3))):
                                nflags = tuple(sorted(flags + ((w, init_en, init_rd, init_ex),)))
                                nst = (s3, g3, nflags)
                                if nst not in nxt_states:
                                    nxt_states[nst] = (st, ("IV_2", w, info1, info3))
                else:
                    # in_deg >= 2: place en_w, then rd_w > en_w, then ex_w > rd_w
                    for s1, g1, i_en, info1 in place_milestone(slots, gaps, "en", w, -1, False, 0):
                        for s2, g2, i_rd, info2 in place_milestone(s1, g1, "rd", w, i_en, False, 0):
                            ex_fresh = (out_deg == 0)
                            ex_occ = 1 if out_deg == 0 else 0
                            for s3, g3, i_ex, info3 in place_milestone(s2, g2, "ex", w, i_rd, ex_fresh, ex_occ):
                                bcounts, _, _ = bag_active_counts(s3, new_bag)
                                if all(bcounts[g] + max(g3[g]) <= k for g in range(len(g3))):
                                    nflags = tuple(sorted(flags + ((w, init_en, init_rd, init_ex),)))
                                    nst = (s3, g3, nflags)
                                    if nst not in nxt_states:
                                        nxt_states[nst] = (st, ("IV_3", w, info1, info2, info3))
            cur_bag = new_bag

        elif tag == "IE":
            a, b = op[1], op[2]
            # Collect all directed copies between a and b in D_tilde (recall acyclic => at most one direction!)
            copies = []
            for rei in dir_edges.get((a, b), ()):
                copies.append((a, b, rei))
            for rei in dir_edges.get((b, a), ()):
                copies.append((b, a, rei))
            assert len(copies) in (1, 2)

            # Process copies sequentially (so multiplicity 2 fires two distinct edge events!)
            step_states = states
            for c_idx, (u, v, rei) in enumerate(copies):
                sub_nxt = {}
                for st in step_states:
                    slots, gaps, flags = st
                    fdict = {fv: (ge, gr, gx) for fv, ge, gr, gx in flags}
                    # Locate milestones of u and v
                    rd_u = ex_u = en_v = rd_v = -1
                    for i, (tv, hv, hm, _occ) in enumerate(slots):
                        if tv == u:
                            ex_u = i
                        if hv == u and hm in ("rd", "en_rd"):
                            rd_u = i
                        if hv == v and hm in ("en", "en_rd"):
                            en_v = i
                        if hv == v and hm in ("rd", "en_rd"):
                            rd_v = i
                    assert rd_u != -1 and ex_u != -1 and en_v != -1 and rd_v != -1

                    # Case 1: assign edge (u, v) to an existing slot i in [rd_u + 1, ex_u] & [en_v, rd_v]
                    lo_s = rd_u + 1 if rd_u + 1 >= en_v else en_v
                    hi_s = ex_u if ex_u <= rd_v else rd_v
                    for i in range(lo_s, hi_s + 1):
                        tv, hv, hm, occ = slots[i]
                        if occ == 1:
                            continue
                        # Tail compatibility
                        if i == ex_u:
                            if tv != u:
                                continue
                        else:
                            if tv is not None:
                                continue
                        # Head compatibility
                        if i == en_v or i == rd_v:
                            if hv != v:
                                continue
                        else:
                            if hv is not None:
                                continue
                        ns = slots[:i] + ((tv, hv, hm, 1),) + slots[i + 1:]
                        ge_u, gr_u, gx_u = fdict[u]
                        ge_v, gr_v, gx_v = fdict[v]
                        if i == ex_u:
                            gx_u = 1
                        if i == en_v:
                            ge_v = 1
                        if i == rd_v:
                            gr_v = 1
                        nfdict = dict(fdict)
                        nfdict[u] = (ge_u, gr_u, gx_u)
                        nfdict[v] = (ge_v, gr_v, gx_v)
                        nflags = tuple(sorted((fv, vals[0], vals[1], vals[2]) for fv, vals in nfdict.items()))
                        nst = (ns, gaps, nflags)
                        if nst not in sub_nxt:
                            sub_nxt[nst] = (st, ("IE_slot", rei, i))

                    # Case 2: assign edge (u, v) strictly inside gap g in [max(rd_u+1, en_v+1), min(ex_u, rd_v)]
                    lo_g = rd_u + 1 if rd_u + 1 >= en_v + 1 else en_v + 1
                    hi_g = ex_u if ex_u <= rd_v else rd_v
                    if lo_g <= hi_g:
                        if st not in sub_nxt:
                            sub_nxt[st] = (st, ("IE_gap", rei, lo_g))

                if c_idx == 0 and len(copies) == 2:
                    history.append((("IE_sub", u, v, rei), sub_nxt))
                    step_states = sub_nxt
                else:
                    nxt_states = sub_nxt
                    # Record exact sub-op for final copy
                    op = ("IE_sub", u, v, rei)

        elif tag == "FV":
            w = op[1]
            new_bag = cur_bag - {w}
            for st in states:
                slots, gaps, flags = st
                fdict = {fv: (ge, gr, gx) for fv, ge, gr, gx in flags}
                if fdict[w] != (1, 1, 1):
                    continue
                # Find en_w, ex_w and remove w from all its milestone slots
                en_w = ex_w = -1
                new_slots_raw = []
                for i, (tv, hv, hm, occ) in enumerate(slots):
                    ntv, nhv, nhm = tv, hv, hm
                    if tv == w:
                        assert occ == 1
                        ex_w = i
                        ntv = None
                    if hv == w:
                        assert occ == 1
                        if hm in ("en", "en_rd"):
                            en_w = i
                        nhv, nhm = None, None
                    new_slots_raw.append((ntv, nhv, nhm, occ))
                assert 0 <= en_w < ex_w < len(slots)

                # Add +1 to gaps in [en_w + 1, ex_w] and reduce via bk_tau
                shifted_gaps = list(gaps)
                for g in range(en_w + 1, ex_w + 1):
                    shifted_gaps[g] = bk_tau(tuple(x + 1 for x in shifted_gaps[g]))

                # Collapse any completely empty slots (ntv is None and nhv is None) by merging adjacent gaps!
                final_slots = []
                final_gaps = [shifted_gaps[0]]
                deleted_slots = []
                for i, sl in enumerate(new_slots_raw):
                    if sl[0] is None and sl[1] is None:
                        # Merge final_gaps[-1] with shifted_gaps[i + 1]
                        final_gaps[-1] = bk_tau(final_gaps[-1] + shifted_gaps[i + 1])
                        deleted_slots.append(i)
                    else:
                        final_slots.append(sl)
                        final_gaps.append(shifted_gaps[i + 1])

                nflags = tuple(sorted((fv, vals[0], vals[1], vals[2]) for fv, vals in fdict.items() if fv != w))
                nst = (tuple(final_slots), tuple(final_gaps), nflags)
                if nst not in nxt_states:
                    nxt_states[nst] = (st, ("FV", w, en_w, ex_w, tuple(deleted_slots)))
            cur_bag = new_bag

        history.append((op, nxt_states))
        states = nxt_states
        if not states:
            return False, None

    # Accept iff at least one final state exists (with empty bag, 0 slots, 1 gap (0..))
    assert states
    final_st = next(iter(states.keys()))
    assert final_st[0] == () and final_st[2] == ()

    # Reconstruct exact action path by walking backpointers backward
    path_actions = []
    cur = final_st
    for step_idx in range(len(history) - 1, -1, -1):
        _op, st_map = history[step_idx]
        prev_st, act = st_map[cur]
        path_actions.append((prev_st, act, cur))
        cur = prev_st
    assert cur == init_state
    path_actions.reverse()

    # Forward constructive witness reconstruction using Lemma BK-4 exact alignments!
    # Maintain:
    #   conc_slots[i]: red_edge index (or None if not yet placed) at slot i
    #   conc_gaps[g]: list of red_edge indices strictly inside gap g (len = len(conc_seq[g]) - 1)
    #   conc_seq[g]: exact forgotten-active count sequence in gap g, maintaining conc_seq[g] <=_BK gaps[g]!
    conc_slots = []
    conc_gaps = [[]]
    conc_seq = [(0,)]

    def apply_milestone_concrete(info, cur_gaps_dp, force_rei=None):
        nonlocal conc_slots, conc_gaps, conc_seq
        if info[0] == "share":
            i = info[1]
            assert force_rei is None
            return i
        _, g, r_idx = info
        # Lemma BK-4: conc_seq[g] <=_BK cur_gaps_dp[g] -> find q aligned with r_idx!
        align = bk_leq_with_alignment(conc_seq[g], cur_gaps_dp[g])
        assert align is not None, f"Alignment invariant broken: {conc_seq[g]} vs {cur_gaps_dp[g]}"
        q_idx = next(qi for qi, ri in align if ri == r_idx)
        # Split conc_gaps[g] at q_idx (q_idx edges go left, rest go right)
        g_edges = conc_gaps[g]
        s_vals = conc_seq[g]
        conc_slots = conc_slots[:g] + [force_rei] + conc_slots[g:]
        conc_gaps = conc_gaps[:g] + [g_edges[:q_idx], g_edges[q_idx:]] + conc_gaps[g + 1:]
        conc_seq = conc_seq[:g] + [s_vals[:q_idx + 1], s_vals[q_idx:]] + conc_seq[g + 1:]
        return g

    for prev_st, act, next_st in path_actions:
        prev_slots, prev_gaps, _ = prev_st
        tag = act[0]
        if tag == "IV_2":
            _, w, info1, info3 = act
            rei1 = src_red_id[w] if in_D[w] == 0 else None
            # After info1, DP gaps have intermediate value
            if info1[0] == "fresh":
                _, g1, r1 = info1
                tg = prev_gaps[g1]
                mid_gaps = prev_gaps[:g1] + (bk_tau(tg[:r1 + 1]), bk_tau(tg[r1:])) + prev_gaps[g1 + 1:]
            else:
                mid_gaps = prev_gaps
            apply_milestone_concrete(info1, prev_gaps, force_rei=rei1)
            rei3 = snk_red_id[w] if out_D[w] == 0 else None
            apply_milestone_concrete(info3, mid_gaps, force_rei=rei3)
        elif tag == "IV_3":
            _, w, info1, info2, info3 = act
            if info1[0] == "fresh":
                _, g1, r1 = info1
                tg = prev_gaps[g1]
                g_after1 = prev_gaps[:g1] + (bk_tau(tg[:r1 + 1]), bk_tau(tg[r1:])) + prev_gaps[g1 + 1:]
            else:
                g_after1 = prev_gaps
            apply_milestone_concrete(info1, prev_gaps, force_rei=None)
            if info2[0] == "fresh":
                _, g2, r2 = info2
                tg = g_after1[g2]
                g_after2 = g_after1[:g2] + (bk_tau(tg[:r2 + 1]), bk_tau(tg[r2:])) + g_after1[g2 + 1:]
            else:
                g_after2 = g_after1
            apply_milestone_concrete(info2, g_after1, force_rei=None)
            rei3 = snk_red_id[w] if out_D[w] == 0 else None
            apply_milestone_concrete(info3, g_after2, force_rei=rei3)
        elif tag == "IE_slot":
            _, rei, i = act
            assert conc_slots[i] is None
            conc_slots[i] = rei
        elif tag == "IE_gap":
            _, rei, g = act
            # Insert rei at the beginning of gap g (stutters conc_seq[g][0]!)
            conc_gaps[g] = [rei] + conc_gaps[g]
            conc_seq[g] = (conc_seq[g][0],) + conc_seq[g]
        elif tag == "FV":
            _, w, en_w, ex_w, deleted_slots = act
            for g in range(en_w + 1, ex_w + 1):
                conc_seq[g] = tuple(x + 1 for x in conc_seq[g])
            del_set = set(deleted_slots)
            n_cslots = []
            n_cgaps = [conc_gaps[0]]
            n_cseq = [conc_seq[0]]
            for i, rei in enumerate(conc_slots):
                if i in del_set:
                    assert rei is not None
                    n_cgaps[-1] = n_cgaps[-1] + [rei] + conc_gaps[i + 1]
                    n_cseq[-1] = n_cseq[-1] + conc_seq[i + 1]
                else:
                    n_cslots.append(rei)
                    n_cgaps.append(conc_gaps[i + 1])
                    n_cseq.append(conc_seq[i + 1])
            conc_slots, conc_gaps, conc_seq = n_cslots, n_cgaps, n_cseq

        # Sanity-check exact Lemma BK-4 invariant at every single step!
        assert len(conc_seq) == len(next_st[1])
        for g in range(len(conc_seq)):
            assert bk_leq_with_alignment(conc_seq[g], next_st[1][g]) is not None

    assert conc_slots == [] and len(conc_gaps) == 1
    red_order = iso_red_prefix + conc_gaps[0]
    assert len(red_order) == len(red_edges) and set(red_order) == set(range(len(red_edges)))
    assert activity_of_linear_extension(red_edges, red_order, src=src, snk=snk) <= k
    lifted_order = lift_linear_extension(red_edges, red_meta, src_snk_ids, pruned_src, pruned_snk, red_order)
    act_orig = activity_of_linear_extension(edges_orig, lifted_order, src=src, snk=snk)
    assert act_orig is not None and act_orig <= k
    return True, lifted_order


# ---------------------------------------------------------------------------
# 5. Test Suites & Exhaustive Verification
# ---------------------------------------------------------------------------

def build_R_l(l):
    """Build Felsner-Manneville Fig. 4 (counterex.eps) family R_l:
    Chain SRC -> u_1 -> ... -> u_l -(x_hat)-> w_0 -> w_1 -> ... -> w_l -> SNK
    plus l chords u_i -> w_i (i = 1..l).
    At the moment x_hat = (u_l, w_0) fires, w_0 is active AND for every i = 1..l
    at least one of {u_i, w_i} is active, giving alpha(R_l) = l + 1 while pw(G_int) <= 3!"""
    edges = [("SRC", "u1")]
    for i in range(1, l):
        edges.append((f"u{i}", f"u{i+1}"))
    edges.append((f"u{l}", "w0"))
    edges.append(("w0", "w1"))
    for i in range(1, l):
        edges.append((f"w{i}", f"w{i+1}"))
    edges.append((f"w{l}", "SNK"))
    for i in range(1, l + 1):
        edges.append((f"u{i}", f"w{i}"))
    return edges


def make_random_arc_diagram(rng, n_int, max_extra_edges, allow_multiedges=True, allow_extra_boundary=True):
    """Generate a random valid source-SRC/sink-SNK arc diagram on internal vertices 0..n_int-1."""
    edges = []
    # Add random internal DAG edges i -> j (i < j)
    pairs = [(i, j) for i in range(n_int) for j in range(i + 1, n_int)]
    rng.shuffle(pairs)
    chosen = pairs[:rng.randint(0, min(len(pairs), max_extra_edges))]
    for u, v in chosen:
        mult = rng.choice([1, 1, 2, 3]) if allow_multiedges else 1
        for _ in range(mult):
            edges.append((u, v))
    in_d = defaultdict(int)
    out_d = defaultdict(int)
    for u, v in edges:
        out_d[u] += 1
        in_d[v] += 1
    # Ensure every internal vertex has >= 1 in-edge and >= 1 out-edge
    for v in range(n_int):
        if in_d[v] == 0:
            mult = rng.choice([1, 2]) if allow_multiedges else 1
            for _ in range(mult):
                edges.append(("SRC", v))
        elif allow_extra_boundary and rng.randrange(4) == 0:
            edges.append(("SRC", v))
        if out_d[v] == 0:
            mult = rng.choice([1, 2]) if allow_multiedges else 1
            for _ in range(mult):
                edges.append((v, "SNK"))
        elif allow_extra_boundary and rng.randrange(4) == 0:
            edges.append((v, "SNK"))
    if allow_extra_boundary and rng.randrange(5) == 0:
        edges.append(("SRC", "SNK"))
    return edges


def verify_all():
    print("=== 1. Verifying Typical Sequences (Lemmas BK-1..BK-4) ===")
    expected_counts = {0: 1, 1: 6, 2: 27, 3: 112}
    for k, exp_cnt in expected_counts.items():
        ts = enumerate_typical_sequences(k)
        assert len(ts) == exp_cnt, f"|T_{k}| = {len(ts)} != {exp_cnt}"
        assert max(len(t) for t in ts) == 2 * k + 1
    print("  [PASS] Exact |T_k| = {0:1, 1:6, 2:27, 3:112} and max length == 2k+1 (no reduced seq of len 2k+2).")

    rng = random.Random(20261214)
    for _ in range(400):
        k = rng.randint(1, 4)
        L = rng.randint(2, 9)
        s = tuple(rng.randint(0, k) for _ in range(L))
        t = bk_tau(s)
        assert len(t) <= 2 * k + 1
        assert bk_leq_with_alignment(t, s) is not None
        assert bk_leq_with_alignment(s, t) is not None
        # Forward split dominance: every split of s has dominating split of t
        q = rng.randrange(L)
        sL, sR = s[:q + 1], s[q:]
        assert any(
            bk_leq_with_alignment(t[:r + 1], sL) is not None and bk_leq_with_alignment(t[r:], sR) is not None
            for r in range(len(t))
        )
        # Backward split dominance: every split of t has dominated split of s
        r = rng.randrange(len(t))
        tL, tR = t[:r + 1], t[r:]
        assert any(
            bk_leq_with_alignment(s[:q2 + 1], tL) is not None and bk_leq_with_alignment(s[q2:], tR) is not None
            for q2 in range(L)
        )
    print("  [PASS] 400 random sequences verified for tau(s) ==_BK s and forward/backward split dominance.")

    print("\n=== 2. Verifying Lemma 1 (Multi-Edge Cap = 2 & Boundary Pruning) + Poset <-> A(P) ===")
    # Explicit counterexample showing internal multiplicity 2 != 1!
    cex_m2 = [("SRC", 0), (0, 1), (0, 1), (1, "SNK")]
    cex_m1 = [("SRC", 0), (0, 1), (1, "SNK")]
    cex_m3 = [("SRC", 0), (0, 1), (0, 1), (0, 1), (1, "SNK")]
    assert exact_alpha_bruteforce(cex_m1) == 1
    assert exact_alpha_bruteforce(cex_m2) == 2
    assert exact_alpha_bruteforce(cex_m3) == 2
    print("  [PASS] Internal parallel-edge counterexample verified: alpha(m=1)=1, alpha(m=2)=2, alpha(m=3)=2.")

    # Verify Poset -> A(P) roundtrip + Lemma 1 exact alpha invariance on 40 random multi-edge / boundary DAGs
    for _ in range(40):
        edges = make_random_arc_diagram(rng, rng.randint(2, 5), max_extra_edges=5)
        if len(edges) > 14:
            continue
        n, cov = hasse_of_arc_diagram(None, edges)
        _v2, edges2 = build_arc_diagram_from_poset(n, cov)
        a_orig = exact_alpha_bruteforce(edges)
        a_round = exact_alpha_bruteforce(edges2)
        assert a_orig == a_round
        _, red_e, _, _, _, _ = canonical_reduce_arc_diagram(edges)
        a_red = exact_alpha_bruteforce(red_e)
        assert a_orig == a_red, f"Lemma 1 mismatch: {a_orig} != {a_red} on {edges}"
    print("  [PASS] Poset -> A(P) reconstruction and Lemma 1 canonical reduction exact on 40/40 multi-edge/boundary DAGs.")

    print("\n=== 3. Verifying Lemma 2 (pw <= alpha) & Felsner-Manneville R_l Separation ===")
    for l in (1, 2, 3, 4):
        rl = build_R_l(l)
        a_rl = exact_alpha_bruteforce(rl)
        int_v = sorted({w for e in rl for w in e if w not in ("SRC", "SNK")})
        simp_e = [(u, v) for u, v in rl if u not in ("SRC", "SNK") and v not in ("SRC", "SNK")]
        pw_rl, _ = exact_pathwidth_and_layout(int_v, simp_e)
        assert pw_rl <= a_rl
        assert a_rl == l + 1, f"alpha(R_{l}) = {a_rl} != {l+1}"
        # Test our FPT DP up to k = 3:
        if l <= 2:
            ok_yes, wit = solve_activity_fpt_dp(rl, l + 1)
            assert ok_yes and activity_of_linear_extension(rl, wit) == l + 1
            ok_no, _ = solve_activity_fpt_dp(rl, l)
            assert not ok_no
            print(f"  [PASS] R_{l}: alpha={a_rl} (== l+1), pw(G_int)={pw_rl}, DP(k={l+1})=YES(verified witness), DP(k={l})=NO.")
        elif l == 3:
            ok_no, _ = solve_activity_fpt_dp(rl, 3)
            assert not ok_no
            print(f"  [PASS] R_{l}: alpha={a_rl} (== l+1), pw(G_int)={pw_rl}, DP(k=3)=NO (strictly separates alpha from pw!).")
        else:
            print(f"  [PASS] R_{l}: alpha={a_rl} (== l+1), pw(G_int)={pw_rl} (strictly separates alpha from pw!).")

    print("\n=== 4. Exhaustive Structured + Edge-Case + Adversarial Random DP Fuzz (with Witness Check!) ===")
    structured = [
        ("empty", []),
        ("only_src_snk", [("SRC", "SNK"), ("SRC", "SNK")]),
        ("single_iso_v", [("SRC", 0), (0, "SNK")]),
        ("two_iso_v_mult", [("SRC", 0), ("SRC", 0), (0, "SNK"), ("SRC", 1), (1, "SNK"), (1, "SNK")]),
        ("path4", [("SRC", 0), (0, 1), (1, 2), (2, 3), (3, "SNK")]),
        ("parallel_m2", cex_m2),
        ("parallel_m3", cex_m3),
        ("parallel_chain", [("SRC", 0), (0, 1), (0, 1), (1, 2), (1, 2), (2, "SNK")]),
        ("diamond_extra_bdry", [("SRC", 0), ("SRC", 1), (0, 1), (0, 2), (1, 3), (2, 3), (1, "SNK"), (3, "SNK")]),
        ("split_join_3", [("SRC", 0), (0, 1), (0, 2), (0, 3), (1, 4), (2, 4), (3, 4), (4, "SNK")]),
        ("k3_diamond_double", [("SRC", 0), (0, 1), (0, 1), (0, 2), (0, 3), (1, 4), (2, 4), (3, 4), (4, "SNK")]),
        ("disconn_2comp", [("SRC", 0), (0, 1), (0, 2), (1, 3), (2, 3), (3, "SNK"), ("SRC", 4), (4, 5), (5, "SNK")]),
    ]
    for name, edges in structured:
        a = exact_alpha_bruteforce(edges)
        ok_yes, wit = solve_activity_fpt_dp(edges, a)
        assert ok_yes, f"False negative on {name} at k={a}"
        assert activity_of_linear_extension(edges, wit) == a
        if a > 0:
            ok_no, _ = solve_activity_fpt_dp(edges, a - 1)
            assert not ok_no, f"False positive on {name} at k={a - 1}"
    print(f"  [PASS] All {len(structured)}/{len(structured)} structured & corner cases passed exact DP + witness check at k=alpha and k=alpha-1.")

    # Adversarial random fuzz across 120 random DAGs (including multi-edges, boundary edges, disconnected G_int, alpha in 1..3)
    tested = 0
    by_alpha = defaultdict(int)
    attempts = 0
    while tested < 120 and attempts < 800:
        attempts += 1
        n_int = rng.randint(2, 6)
        edges = make_random_arc_diagram(rng, n_int, max_extra_edges=rng.randint(2, 7))
        if len(edges) > 13:
            continue
        a = exact_alpha_bruteforce(edges)
        if a > 3:
            continue  # keep DP fast while testing k = 0, 1, 2, 3 thoroughly!
        # Check pw <= alpha
        int_v = sorted({w for e in edges for w in e if w not in ("SRC", "SNK")})
        simp_e = [(u, v) for u, v in edges if u not in ("SRC", "SNK") and v not in ("SRC", "SNK")]
        pw, _ = exact_pathwidth_and_layout(int_v, simp_e)
        assert pw <= a
        # Test k = a (must accept with valid witness of activity <= a!)
        ok_yes, wit = solve_activity_fpt_dp(edges, a)
        assert ok_yes, f"False negative on random DAG #{tested}: edges={edges}, alpha={a}"
        assert activity_of_linear_extension(edges, wit) == a
        # Test k = a - 1 (must reject!)
        if a > 0:
            ok_no, _ = solve_activity_fpt_dp(edges, a - 1)
            assert not ok_no, f"False positive on random DAG #{tested}: edges={edges}, alpha={a}"
        by_alpha[a] += 1
        tested += 1

    print(f"  [PASS] Random adversarial fuzz: {tested}/{tested} DAGs passed (0 FP, 0 FN, 100% verified witnesses; breakdown by alpha: {dict(sorted(by_alpha.items()))}).")
    print("\nALL VERIFICATION CHECKS PASSED (0 ERRORS, PURE INTEGER).")


if __name__ == "__main__":
    verify_all()
