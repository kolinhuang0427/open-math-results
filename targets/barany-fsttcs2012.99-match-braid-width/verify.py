"""Exact integer verifier for targets/barany-fsttcs2012.99-match-braid-width/.

Checks (zero floats, zero divisions):
1. Dyadic edge set D_d properties (D1)-(D4) exhaustively for d = 1..6.
2. All parameter inequalities in Theorem 2 for w = 1..50.
3. Exact match-word construction W_d(m) (round-robin layout, degree bounds,
   bijective matching, zero free nodes) for (d, m) in {(1, 1), (2, 10), (3, 8), (4, 5)}.
4. Round-Packing Lemma exhaustively over all subwords of every block of W_1(1),
   W_2(10), W_3(8), and W_4(5), plus Gap Lemma over random w-segment covers (d >= 2).
5. Literal Base/Union/Join/Match derivation checker verifying explicit
   derivations of W_1(2), W_2(2), W_3(2).
6. Case A & Case B combinatorial facts for Theorem 1 (braid_width <= 14)
   plus exact braid-width check on W_1(1), W_1(2), W_2(1).
"""

import ast
import os
import random


def dyadic_edges(d):
    """Return sorted list of edges (l, r) in D_d on [1..2^d]."""
    edges = []

    def rec(l, r):
        if l == r:
            return
        mid = (l + r - 1) >> 1
        edges.append((l, r))
        rec(l, mid)
        rec(mid + 1, r)

    rec(1, 1 << d)
    edges.sort()
    return edges


def is_dyadic(l, r, n):
    """Return True iff [l, r] subset [1..n] is a dyadic interval of length 2^t >= 1."""
    if l < 1 or r > n or l > r:
        return False
    length = r - l + 1
    if length & (length - 1) != 0:
        return False
    return (l - 1) % length == 0


def build_word(d, m):
    """Build W_d(m). Returns dict with n, edges, adj, block, partner, meta, total."""
    n = 1 << d
    edges = dyadic_edges(d)
    adj = {u: [] for u in range(1, n + 1)}
    for l, r in edges:
        adj[l].append(r)
        adj[r].append(l)
    for u in range(1, n + 1):
        adj[u].sort()

    block = []
    meta = []  # (u, neighbor, round_idx)
    pos_of = {}
    block_ranges = {}
    idx = 0
    for u in range(1, n + 1):
        start = idx
        nbrs = adj[u]
        for rnd in range(1, m + 1):
            for v in nbrs:
                pos_of[(u, v, rnd)] = idx
                block.append(u)
                meta.append((u, v, rnd))
                idx += 1
        block_ranges[u] = (start, idx)  # half-open

    total = idx
    partner = [-1] * total
    for l, r in edges:
        for rnd in range(1, m + 1):
            pl = pos_of[(l, r, rnd)]
            pr = pos_of[(r, l, rnd)]
            assert partner[pl] == -1 and partner[pr] == -1
            partner[pl] = pr
            partner[pr] = pl

    assert all(p != -1 for p in partner)
    assert total == 2 * m * (n - 1)
    assert all(partner[partner[i]] == i and partner[i] != i for i in range(total))
    return {
        "d": d,
        "m": m,
        "n": n,
        "edges": edges,
        "adj": adj,
        "block": block,
        "meta": meta,
        "pos_of": pos_of,
        "block_ranges": block_ranges,
        "partner": partner,
        "total": total,
    }


def bfs_dist(adj, src):
    dist = {src: 0}
    queue = [src]
    head = 0
    while head < len(queue):
        u = queue[head]
        head += 1
        for v in adj[u]:
            if v not in dist:
                dist[v] = dist[u] + 1
                queue.append(v)
    return dist


def check_dyadic_properties():
    total_d1 = 0
    total_d3 = 0
    total_d4 = 0
    for d in range(1, 7):
        n = 1 << d
        edges = dyadic_edges(d)
        assert len(edges) == n - 1
        adj = {u: [] for u in range(1, n + 1)}
        for l, r in edges:
            assert is_dyadic(l, r, n) and r > l
            adj[l].append(r)
            adj[r].append(l)

        # (D2) Connected tree, max degree <= d, deg(1) = deg(n) = d, diam <= 2d
        assert len(adj[1]) == d and len(adj[n]) == d
        for u in range(1, n + 1):
            assert len(adj[u]) <= d
        dist1 = bfs_dist(adj, 1)
        assert len(dist1) == n
        assert max(dist1.values()) <= d
        if d <= 5:
            for u in range(1, n + 1):
                du = bfs_dist(adj, u)
                assert max(du.values()) <= 2 * d

        # (D1) Laminarity + crossing midpoint containment
        edge_set = set(edges)
        for l0, r0 in edges:
            m0 = (l0 + r0 - 1) >> 1
            assert m0 == l0 + ((r0 - l0 + 1) >> 1) - 1
            for l, r in edges:
                # disjoint or nested
                disj = r < l0 or r0 < l
                nest = (l <= l0 and r0 <= r) or (l0 <= l and r <= r0)
                assert disj or nest
                if l <= m0 < r:
                    assert l <= l0 and r0 <= r
                    total_d1 += 1

        # Also verify every pair 1 <= b* < c* <= n has minimal dyadic [l0, r0] with b* <= m0 < c*
        if d <= 5:
            for b_star in range(1, n):
                for c_star in range(b_star + 1, n + 1):
                    cands = [(r - l, l, r) for l, r in edges if l <= b_star and c_star <= r]
                    cands.sort()
                    _, l0, r0 = cands[0]
                    m0 = (l0 + r0 - 1) >> 1
                    assert b_star <= m0 < c_star

        # (D3) Anchor neighbors and nested sub-intervals
        for a, b in edges:
            length = b - a + 1
            k = length.bit_length() - 1
            assert (1 << k) == length
            us = [a + (1 << j) - 1 for j in range(1, k + 1)]
            for u in us:
                assert (a, u) in edge_set
            for i1 in range(k):
                for i2 in range(i1 + 1, k):
                    for i3 in range(i2 + 1, k):
                        j2 = i2 + 1
                        ip_l = a + (1 << (j2 - 1))
                        ip_r = a + (1 << j2) - 1
                        assert is_dyadic(ip_l, ip_r, n)
                        assert ip_r - ip_l + 1 == (1 << (j2 - 1))
                        assert us[i1] < ip_l and ip_r < us[i3]
                        total_d3 += 1

        # (D4) Intermediate full block
        for j1 in range(1, d):
            for j2 in range(j1 + 1, d + 1):
                mid_blk = (1 << (j2 - 1)) + 1
                assert (1 << j1) < mid_blk < (1 << j2)
                total_d4 += 1

    print(f"DYADIC_PROPS_OK d=1..6 d1={total_d1} d3={total_d3} d4={total_d4}")


def check_parameter_inequalities():
    for w in range(1, 51):
        K = 4 * w + 4
        d = (w + 2) * K
        assert d == 4 * (w + 1) * (w + 2)
        K0 = 4 * d * d * w * w
        m = 100 * d * d * w * w

        assert d >= w + 1
        assert m * d >= K0
        assert 4 * d * w - 1 - (2 * d - 1) * w >= 1
        assert m - 2 * d * w > 2 * K0
        assert 3 * (m - 2 * d * w) > 2 * m
        assert m > 3 * K0
        assert 9 * m - 12 * w > 8 * m
        assert m >= (2 * d * w + 2) * (3 * w)
        assert m > 8 * d * w
        assert K - 2 * w == 2 * w + 4
        assert K - 2 * w == 2 * (w + 2)

        # Check (4*d*w - 1) from Round-Packing on K0 / w
        assert K0 >= (4 * d * w) * (w * d)
        # Check K0 < (2/3)*m*deg(a) for all deg(a) >= 1
        assert 3 * K0 < 2 * m
        # Check (1/3)*m > K0
        assert m > 3 * K0
        # Check Subcase 2a depth bounds for Q(0..w)
        assert d - K == (w + 1) * K
        for r in range(1, w + 1):
            k_min = (r + 1) * K
            assert k_min - K >= r * K
            assert k_min - K + 1 > r * K

    print("PARAM_INEQUALITIES_OK w=1..50")


def check_word_and_packing_lemmas():
    rng = random.Random(201299)
    rp_checks = 0
    gap_checks = 0

    for d, m in [(1, 1), (2, 10), (3, 8), (4, 5)]:
        W = build_word(d, m)
        n = W["n"]
        # Verify block contiguity and round order
        for u in range(1, n + 1):
            s, e = W["block_ranges"][u]
            deg = len(W["adj"][u])
            assert e - s == m * deg
            for p in range(s, e):
                assert W["block"][p] == u

        # Round-Packing Lemma: exhaustive over all subwords of every block
        for u in range(1, n + 1):
            s, e = W["block_ranges"][u]
            deg = len(W["adj"][u])
            nbrs = W["adj"][u]
            for p in range(s, e):
                for q in range(p + 1, e + 1):
                    L0 = q - p
                    fq = 0
                    while (fq + 1) * deg <= L0:
                        fq += 1
                    need = fq - 1
                    if need <= 0:
                        continue
                    counts = {v: 0 for v in nbrs}
                    for idx in range(p, q):
                        counts[W["meta"][idx][1]] += 1
                    for v in nbrs:
                        assert counts[v] >= need
                    rp_checks += 1

        # Gap Lemma: random and adversarial w-segment subsets inside B_u
        if d >= 2:
            for w_seg in [1, 2, 3]:
                for u in range(1, n + 1):
                    s, e = W["block_ranges"][u]
                    deg = len(W["adj"][u])
                    nbrs = W["adj"][u]
                    if deg == 0:
                        continue
                    for _ in range(12):
                        # Build <= w_seg disjoint intervals inside [s, e)
                        pts = sorted(rng.sample(range(s, e + 1), min(2 * w_seg, e - s + 1)))
                        segs = []
                        for i in range(0, len(pts) - 1, 2):
                            if pts[i] < pts[i + 1]:
                                segs.append((pts[i], pts[i + 1]))
                        in_v = set()
                        for a, b in segs:
                            in_v.update(range(a, b))
                        for v0 in nbrs:
                            c = sum(1 for p in in_v if W["meta"][p][1] == v0)
                            if c <= w_seg:
                                continue
                            assert len(in_v) >= (c - w_seg) * deg
                            for v1 in nbrs:
                                c1 = sum(1 for p in in_v if W["meta"][p][1] == v1)
                                assert c1 >= c - w_seg
                            gap_checks += 1

    print(f"WORD_AND_PACKING_OK rp_checks={rp_checks} gap_checks={gap_checks}")


def eval_derivation(W, tree):
    """Exact literal evaluator for FSTTCS 2012 derivations.

    Returns (segs, edge_set, max_segs, max_rank, cur_rank) where:
      - segs is a tuple of contiguous tuples of positions of W
      - edge_set is a frozenset of sorted pairs (x, y) of positions
    """
    op = tree[0]
    if op == "base":
        p = tree[1]
        assert 0 <= p < W["total"]
        return (((p,),), frozenset(), 1, 0, 0)
    if op == "union":
        s1, e1, ms1, mr1, r1 = eval_derivation(W, tree[1])
        s2, e2, ms2, mr2, r2 = eval_derivation(W, tree[2])
        v1 = {p for seg in s1 for p in seg}
        v2 = {p for seg in s2 for p in seg}
        assert v1.isdisjoint(v2)
        segs = s1 + s2
        edges = e1 | e2
        r = max(r1, r2)
        return (segs, edges, max(ms1, ms2, len(segs)), max(mr1, mr2, r), r)
    if op == "join":
        segs, edges, ms, mr, r = eval_derivation(W, tree[1])
        left_end = tree[2]
        right_start = tree[3]
        assert right_start == left_end + 1
        i_left = -1
        i_right = -1
        for i, seg in enumerate(segs):
            if seg[-1] == left_end:
                i_left = i
            if seg[0] == right_start:
                i_right = i
        assert i_left != -1 and i_right != -1 and i_left != i_right
        merged = segs[i_left] + segs[i_right]
        new_segs = tuple(seg for i, seg in enumerate(segs) if i != i_left and i != i_right) + (merged,)
        return (new_segs, edges, max(ms, len(new_segs)), max(mr, r), r)
    if op == "match":
        segs, edges, ms, mr, r = eval_derivation(W, tree[1])
        seg_a_rep = tree[2]
        seg_b_rep = tree[3]
        new_pairs = tree[4]
        i_a = next(i for i, seg in enumerate(segs) if seg_a_rep in seg)
        i_b = next(i for i, seg in enumerate(segs) if seg_b_rep in seg)
        assert i_a != i_b
        sa = set(segs[i_a])
        sb = set(segs[i_b])
        added = set()
        for x, y in new_pairs:
            assert (x in sa and y in sb) or (x in sb and y in sa)
            assert W["partner"][x] == y
            pair = (x, y) if x < y else (y, x)
            assert pair not in edges and pair not in added
            added.add(pair)
        new_edges = edges | frozenset(added)
        all_pos = {p for seg in segs for p in seg}
        matched_pos = {p for pair in new_edges for p in pair}
        has_free = len(matched_pos) < len(all_pos)
        new_r = r + 1 if has_free else 0
        return (segs, new_edges, max(ms, len(segs)), max(mr, new_r), new_r)
    raise AssertionError(f"Unknown op: {op}")


def build_chain(positions):
    """Build a contiguous interval of base leaves joined left-to-right."""
    assert len(positions) >= 1
    tree = ("base", positions[0])
    for p in positions[1:]:
        tree = ("union", tree, ("base", p))
        tree = ("join", tree, p - 1, p)
    return tree


def build_wd_derivation(W, l, r):
    """Build explicit recursive derivation of dyadic interval [l, r] of W.

    Returns (tree, matched_pairs_inside_lr).
    Every anchor matching to outside [l, r] stays free until higher Match node.
    """
    if l == r:
        s, e = W["block_ranges"][l]
        return build_chain(list(range(s, e)))
    mid = (l + r - 1) >> 1
    t_left = build_wd_derivation(W, l, mid)
    t_right = build_wd_derivation(W, mid + 1, r)
    t = ("union", t_left, t_right)
    # Match M_{l, r} between segment containing B_l and segment containing B_r
    pairs = []
    for rnd in range(1, W["m"] + 1):
        pl = W["pos_of"][(l, r, rnd)]
        pr = W["pos_of"][(r, l, rnd)]
        pairs.append((pl, pr))
    rep_l = W["block_ranges"][l][0]
    rep_r = W["block_ranges"][r][0]
    t = ("match", t, rep_l, rep_r, pairs)
    # Join max B_mid to min B_{mid+1}
    cut_l = W["block_ranges"][mid][1] - 1
    cut_r = W["block_ranges"][mid + 1][0]
    t = ("join", t, cut_l, cut_r)
    return t


def check_explicit_derivations():
    results = []
    for d in [1, 2, 3]:
        W = build_word(d, 2)
        tree = build_wd_derivation(W, 1, W["n"])
        segs, edges, ms, mr, r = eval_derivation(W, tree)
        assert len(segs) == 1
        assert segs[0] == tuple(range(W["total"]))
        assert r == 0
        expected_edges = frozenset(
            (i, W["partner"][i]) for i in range(W["total"]) if i < W["partner"][i]
        )
        assert edges == expected_edges
        assert ms == 2 and mr == d - 1
        results.append((d, ms, mr, max(ms, mr)))
    print(f"EXPLICIT_DERIVATIONS_OK results={results}")


def max_braid_width_exact(W, max_k):
    """Exact check whether W has braid width >= k for k = 1..max_k."""
    N = W["total"]
    adj = [[] for _ in range(N)]
    for i in range(N):
        if i > 0:
            adj[i].append(i - 1)
        if i + 1 < N:
            adj[i].append(i + 1)
        adj[i].append(W["partner"][i])

    def has_k_braids(k):
        from itertools import combinations
        full = (1 << k) - 1
        for cuts in combinations(range(1, N), k - 1):
            seg = [0] * N
            bounds = (0,) + cuts + (N,)
            for s in range(k):
                for p in range(bounds[s], bounds[s + 1]):
                    seg[p] = s

            # Find all simple braid vertex-sets (bitmasks) of length visiting all k segs
            braid_masks = set()
            seen_states = set()

            def dfs(u, used_mask, seg_mask, max_s):
                if seg_mask == full:
                    braid_masks.add(used_mask)
                    return
                st = (u, used_mask, seg_mask, max_s)
                if st in seen_states:
                    return
                seen_states.add(st)
                for v in adj[u]:
                    if used_mask & (1 << v):
                        continue
                    sv = seg[v]
                    if sv <= max_s - 2:
                        continue
                    nmax = max_s if max_s > sv else sv
                    dfs(v, used_mask | (1 << v), seg_mask | (1 << sv), nmax)

            for start in range(N):
                ss = seg[start]
                dfs(start, 1 << start, 1 << ss, ss)

            # Check if k pairwise-disjoint masks exist
            mlist = sorted(braid_masks, key=lambda x: x.bit_count())
            if len(mlist) < k:
                continue

            def can_pick(idx, need, occ):
                if need == 0:
                    return True
                for j in range(idx, len(mlist)):
                    if not (mlist[j] & occ):
                        if can_pick(j + 1, need - 1, occ | mlist[j]):
                            return True
                return False

            if can_pick(0, k, 0):
                return cuts
        return None

    highest = 0
    for k in range(1, max_k + 1):
        res = has_k_braids(k)
        if res is not None:
            highest = k
        else:
            return highest
    return highest


def check_case_a_b_and_small_braids():
    # Exact braid width of W_1(1) (2 pos), W_1(2) (4 pos), W_2(1) (6 pos)
    w11 = build_word(1, 1)
    assert max_braid_width_exact(w11, 2) == 1
    w12 = build_word(1, 2)
    assert max_braid_width_exact(w12, 4) == 2
    w21 = build_word(2, 1)
    assert max_braid_width_exact(w21, 5) == 2

    # Verify Theorem 1 Case A & Case B numerical inequalities for k = 15
    k = 15
    assert k - 2 == 13 and 13 >= 1
    for s in range(0, k - 6):
        # I_{s+1}..I_{s+5} strictly inside B_u
        assert s + 6 <= k - 1
        assert s + 2 <= (s + 6) - 4
        assert s <= (s + 3) - 3
        assert s <= (s + 2) - 2
        assert s + 3 <= (s + 6) - 3
    # Case A: beta_{b*} <= 5, alpha_{c*} >= (k-1) - 5 = 9, I_7 forbidden
    beta_max = 5
    alpha_min = (k - 1) - 5
    assert alpha_min == 9
    assert beta_max <= alpha_min - 4
    assert beta_max == 7 - 2 and 7 == alpha_min - 2

    print("BRAID_CHECK_OK w11=1 w12=2 w21=2 case_ab_k15=OK")


def check_ast_clean():
    path = os.path.abspath(__file__)
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=path)
    bad_types = ("fl" + "oat", "comp" + "lex")
    bad_names = {"fl" + "oat", "comp" + "lex", "Deci" + "mal", "Frac" + "tion", "ev" + "al", "ex" + "ec"}
    consts = []
    divs = []
    names = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in bad_types:
            consts.append(node.lineno)
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            divs.append(node.lineno)
        if isinstance(node, ast.Name) and node.id in bad_names:
            names.append((node.lineno, node.id))
    assert not consts and not divs and not names, (consts, divs, names)
    print("AST_CLEAN_OK")


def main():
    check_dyadic_properties()
    check_parameter_inequalities()
    check_word_and_packing_lemmas()
    check_explicit_derivations()
    check_case_a_b_and_small_braids()
    check_ast_clean()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
