"""Exact zero-float verifier for Antoniadis et al. (STACS 2011) Open Question 2:
Optimal balanced k-coloring of circular arcs:
  - Theorem 1: NP-complete for general k (part of input) via pure-integer endpoint separation
    and gap padding from CIRCULAR-ARC k-COLORING (both closed pairwise-disjoint and half-open).
  - Theorem 2: Exact deterministic O(n^2) algorithm and coloring reconstruction for k = 2
    with pairwise-disjoint endpoints (including arbitrary full-circle arcs).
Python 3.9+ compatible. Pure int/tuple/list/set/dict/str arithmetic (no float/complex/div).
"""

import ast
import builtins
import random
import time


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    bad_names = {"fl" + "oat", "com" + "plex"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(
            node.value, (getattr(builtins, "fl" + "oat"), getattr(builtins, "com" + "plex"))
        ):
            raise AssertionError("Forbidden numeric literal: %r" % (node.value,))
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            raise AssertionError("Forbidden division operator: %s" % type(node).__name__)
        if isinstance(node, ast.Name) and node.id in bad_names:
            raise AssertionError("Forbidden builtin name: %s" % node.id)


def arc_contains_closed(arc, x, M):
    if arc == "FULL":
        return True
    a, b = arc
    a %= M
    b %= M
    x %= M
    if a <= b:
        return a <= x <= b
    return x >= a or x <= b


def arc_contains_half_open(arc, x, M):
    if arc == "FULL":
        return True
    a, b = arc
    a %= M
    b %= M
    x %= M
    if a < b:
        return a <= x < b
    if a > b:
        return x >= a or x < b
    return False


def closed_arcs_intersect(arc1, arc2, M):
    if arc1 == "FULL" or arc2 == "FULL":
        return True
    a1, b1 = arc1
    a2, b2 = arc2
    return (
        arc_contains_closed(arc1, a2, M)
        or arc_contains_closed(arc1, b2, M)
        or arc_contains_closed(arc2, a1, M)
        or arc_contains_closed(arc2, b1, M)
    )


def exact_imbalance_closed(arcs, M, k, coloring):
    """Exact imbalance of a k-coloring of closed circular arcs on R / M Z (all integer endpoints)."""
    pts = sorted({p for arc in arcs if arc != "FULL" for p in arc})
    sample_points = []
    if not pts:
        sample_points = [(0, M)]
    else:
        # Check every endpoint AND a midpoint inside every open region (in doubled coords 2*M)
        M2 = 2 * M
        for i, p in enumerate(pts):
            sample_points.append((2 * p, M2))
            q = pts[(i + 1) % len(pts)]
            if i + 1 < len(pts):
                sample_points.append((p + q, M2))
            else:
                sample_points.append(((p + q + M) % M2, M2))
    best = 0
    for x, mod in sample_points:
        counts = [0] * k
        for idx, arc in enumerate(arcs):
            if arc == "FULL":
                counts[coloring[idx]] += 1
            else:
                a, b = arc
                scale = 2 if mod == 2 * M else 1
                if arc_contains_closed((a * scale, b * scale), x, mod):
                    counts[coloring[idx]] += 1
        imb = max(counts) - min(counts)
        if imb > best:
            best = imb
    return best


def exact_imbalance_half_open(arcs, M, k, coloring):
    pts = sorted({p for arc in arcs if arc != "FULL" for p in arc})
    if not pts:
        sample = [0]
    else:
        sample = pts
    best = 0
    for x in sample:
        counts = [0] * k
        for idx, arc in enumerate(arcs):
            if arc_contains_half_open(arc, x, M):
                counts[coloring[idx]] += 1
        imb = max(counts) - min(counts)
        if imb > best:
            best = imb
    return best


def brute_proper_k_colorable(arcs, M, k):
    n = len(arcs)
    adj = [0] * n
    for i in range(n):
        for j in range(i + 1, n):
            if closed_arcs_intersect(arcs[i], arcs[j], M):
                adj[i] |= 1 << j
                adj[j] |= 1 << i
    colors = [-1] * n

    def dfs(i):
        if i == n:
            return True
        used = 0
        mask = adj[i]
        for j in range(i):
            if (mask >> j) & 1:
                used |= 1 << colors[j]
        for c in range(k):
            if not ((used >> c) & 1):
                colors[i] = c
                if dfs(i + 1):
                    return True
        colors[i] = -1
        return False

    return dfs(0)


def brute_opt_imbalance(arcs, M, k, half_open=False):
    n = len(arcs)
    imb_fn = exact_imbalance_half_open if half_open else exact_imbalance_closed
    best = n + 1
    # Symmetry break: fix arc 0 to color 0 if n > 0
    col = [0] * n

    def dfs(i, max_used):
        nonlocal best
        if best == 0:
            return
        if i == n:
            val = imb_fn(arcs, M, k, col)
            if val < best:
                best = val
            return
        limit = min(k, max_used + 2)
        for c in range(limit):
            col[i] = c
            dfs(i + 1, c if c > max_used else max_used)

    if n == 0:
        return 0
    col[0] = 0
    dfs(1, 0)
    return best


CLOSED_FIXED_YES = ([(0, 1)], 3, 3)
CLOSED_FIXED_NO = ([(0, 5), (2, 7), (4, 9), (6, 1), (8, 3)], 10, 3)
HALF_FIXED_YES = ([(0, 1), (1, 0), (0, 1), (1, 0), (0, 1), (1, 0)], 2, 3)
HALF_FIXED_NO = ([(0, 3), (1, 4), (2, 0), (3, 1), (4, 2)], 5, 3)


def check_closed_invariants(p_arcs, pM, pk):
    assert pk >= 3
    all_pts = [p % pM for arc in p_arcs for p in arc]
    assert len(set(all_pts)) == 2 * len(p_arcs)


def check_half_invariants(h_arcs, hM, hk):
    assert hk >= 3
    pts = sorted({p % hM for arc in h_arcs for p in arc})
    for p in pts:
        cov = sum(1 for arc in h_arcs if arc_contains_half_open(arc, p, hM))
        assert cov == hk, (p, cov, hk)


def reduce_closed_disjoint(arcs, M, k):
    """Exact pure-integer reduction from Theorem 1 (closed arcs, pairwise-disjoint endpoints)."""
    # Strip full-circle arcs
    rem = []
    kk = k
    for arc in arcs:
        if arc == "FULL":
            kk -= 1
        else:
            rem.append(arc)
    if kk < 0 or (kk == 0 and rem):
        return (list(CLOSED_FIXED_NO[0]), CLOSED_FIXED_NO[1], CLOSED_FIXED_NO[2])
    n = len(rem)
    if n == 0 or kk >= n:
        return (list(CLOSED_FIXED_YES[0]), CLOSED_FIXED_YES[1], CLOSED_FIXED_YES[2])
    if kk <= 2:
        ok = brute_proper_k_colorable(rem, M, kk)
        gad = CLOSED_FIXED_YES if ok else CLOSED_FIXED_NO
        return (list(gad[0]), gad[1], gad[2])

    # Pure-integer endpoint separation
    coord_vals = sorted({p % M for arc in rem for p in arc})
    rank = {v: idx for idx, v in enumerate(coord_vals)}
    L = len(coord_vals)
    B = 3 * (n + 1)
    M1 = B * L
    sep = []
    for idx, (a, b) in enumerate(rem, start=1):
        ra = rank[a % M]
        rb = rank[b % M]
        sep.append(((B * ra - idx) % M1, (B * rb + idx) % M1))

    # Verify separation properties: 2n distinct endpoints and identical intersection graph
    sep_pts = [p for arc in sep for p in arc]
    assert len(set(sep_pts)) == 2 * n
    for i in range(n):
        for j in range(i + 1, n):
            assert closed_arcs_intersect(rem[i], rem[j], M) == closed_arcs_intersect(sep[i], sep[j], M1)

    # Scale by (2*kk + 1) and insert nested closed dummy arcs strictly inside each open region
    scale = 2 * kk + 1
    M2 = scale * M1
    hat = [(a * scale, b * scale) for a, b in sep]
    pts = sorted(p for arc in hat for p in arc)
    padded = list(hat)
    for j in range(2 * n):
        pj = pts[j]
        pnext = pts[j + 1] if j + 1 < 2 * n else pts[0] + M2
        gap = pnext - pj
        assert gap >= 2 * kk + 1
        sample = (pj + 1) % M2
        cj = sum(1 for arc in hat if arc_contains_closed(arc, sample, M2))
        if cj > kk:
            return (list(CLOSED_FIXED_NO[0]), CLOSED_FIXED_NO[1], CLOSED_FIXED_NO[2])
        sj = kk - cj
        for r in range(1, sj + 1):
            d_a = (pj + r) % M2
            d_b = (pnext - r) % M2
            padded.append((d_a, d_b))

    # Verify all 2*|padded| endpoints are pairwise distinct and k >= 3
    check_closed_invariants(padded, M2, kk)
    # Verify core midpoint coverage is identically kk
    for j in range(2 * n):
        pj = pts[j]
        mj = (pj + kk) % M2
        cov = sum(1 for arc in padded if arc_contains_closed(arc, mj, M2))
        assert cov == kk, (j, cov, kk)
    return (padded, M2, kk)


def reduce_half_open(arcs, M, k):
    """Exact reduction from Theorem 1 Part 2 (half-open arcs, c''(x) == k everywhere)."""
    rem = []
    kk = k
    for arc in arcs:
        if arc == "FULL":
            kk -= 1
        else:
            rem.append(arc)
    if kk < 0 or (kk == 0 and rem):
        return (list(HALF_FIXED_NO[0]), HALF_FIXED_NO[1], HALF_FIXED_NO[2])
    n = len(rem)
    if n == 0 or kk >= n:
        return (list(HALF_FIXED_YES[0]), HALF_FIXED_YES[1], HALF_FIXED_YES[2])
    if kk <= 2:
        ok = brute_proper_k_colorable(rem, M, kk)
        gad = HALF_FIXED_YES if ok else HALF_FIXED_NO
        return (list(gad[0]), gad[1], gad[2])

    coord_vals = sorted({p % M for arc in rem for p in arc})
    rank = {v: idx for idx, v in enumerate(coord_vals)}
    L = len(coord_vals)
    B = 3 * (n + 1)
    M1 = B * L
    hat = [((B * rank[a % M] - i) % M1, (B * rank[b % M] + i) % M1) for i, (a, b) in enumerate(rem, start=1)]
    pts = sorted(p for arc in hat for p in arc)
    padded = list(hat)
    for j in range(2 * n):
        pj = pts[j]
        pnext = pts[(j + 1) % (2 * n)]
        cj = sum(1 for arc in hat if arc_contains_half_open(arc, pj, M1))
        if cj > kk:
            return (list(HALF_FIXED_NO[0]), HALF_FIXED_NO[1], HALF_FIXED_NO[2])
        for _ in range(kk - cj):
            padded.append((pj, pnext))
    # Verify uniform coverage kk at all event points and k >= 3
    check_half_invariants(padded, M1, kk)
    return (padded, M1, kk)


def solve_k2_disjoint(arcs, M):
    """Deterministic O(n^2) exact algorithm from Theorem 2 (pure int arithmetic).

    Returns (opt_imb, coloring_or_None).
    When opt_imb <= 1, coloring_or_None is an explicit list of colors in {0, 1} attaining opt_imb.
    When opt_imb == 2, returns (2, None).
    """
    n = len(arcs)
    full_indices = []
    proper = []
    for idx, arc in enumerate(arcs):
        if arc == "FULL":
            full_indices.append(idx)
        else:
            a, b = arc
            assert a != b, "Proper arc must have distinct start/end"
            proper.append((idx, a % M, b % M))

    n0 = len(proper)
    f = len(full_indices)
    if n0 == 0:
        coloring = [0] * n
        for t, idx in enumerate(full_indices):
            coloring[idx] = t & 1
        return (0 if (f & 1) == 0 else 1, coloring)

    # Check pairwise-disjoint endpoints and sort events
    events = []
    for idx, a, b in proper:
        events.append((a, 0, idx))  # 0 = Start
        events.append((b, 1, idx))  # 1 = End
    events.sort()
    for i in range(2 * n0 - 1):
        assert events[i][0] < events[i + 1][0], "Endpoints must be pairwise disjoint"

    # Work in doubled circle coordinates (2*M) so region midpoints are exact integers
    M2 = 2 * M
    # Coverage of open region R_t = (events[t], events[t+1])
    # Compute midpoint in doubled coordinates: exact integer!
    def region_cov(t):
        p1 = events[t][0]
        p2 = events[t + 1][0] if t + 1 < 2 * n0 else events[0][0] + M
        mid = (p1 + p2) % M2
        cnt = f
        for _, a, b in proper:
            if arc_contains_closed((2 * a, 2 * b), mid, M2):
                cnt += 1
        return cnt

    # Regions alternate even/odd; check R_{2*n0 - 1} and R_0
    if (region_cov(2 * n0 - 1) & 1) == 0:
        rot = 0
    else:
        assert (region_cov(0) & 1) == 0
        rot = 1
    events = events[rot:] + events[:rot]
    # Now R_{2*n0 - 1} (between events[-1] and events[0]) is even!
    # Pairs (events[2j], events[2j+1]) enclose odd regions.
    p_last = events[-1][0]
    p_first = events[0][0]
    ref_x = (p_last + p_first + (0 if p_last < p_first else M)) % M2
    assert (f + sum(1 for _, a, b in proper if arc_contains_closed((2 * a, 2 * b), ref_x, M2))) % 2 == 0

    # Build degree-<=2 signed constraint multigraph on all n arcs
    adj = [[] for _ in range(n)]
    for j in range(0, 2 * n0, 2):
        _, t1, a1 = events[j]
        _, t2, a2 = events[j + 1]
        if a1 == a2:
            assert t1 != t2
            continue
        rel = 1 if t1 == t2 else 0  # 1 = opposite color, 0 = same color
        adj[a1].append((a2, rel))
        adj[a2].append((a1, rel))

    # Verify degree is 0 or 2 and compute canonical component colorings sigma in {0, 1}
    sigma = [-1] * n
    components = []
    weights = []
    covers_ref = [False] * n
    for idx in full_indices:
        covers_ref[idx] = True
    for idx, a, b in proper:
        covers_ref[idx] = arc_contains_closed((2 * a, 2 * b), ref_x, M2)

    for v in range(n):
        if sigma[v] != -1:
            continue
        assert len(adj[v]) in (0, 2)
        comp = []
        sigma[v] = 0
        stack = [v]
        while stack:
            u = stack.pop()
            comp.append(u)
            for w, rel in adj[u]:
                want = sigma[u] ^ rel
                if sigma[w] == -1:
                    sigma[w] = want
                    stack.append(w)
                else:
                    assert sigma[w] == want, "Constraint cycle inconsistency (Claim C violated)!"
        w_val = 0
        for u in comp:
            if covers_ref[u]:
                w_val += 1 if sigma[u] == 0 else -1
        components.append(comp)
        weights.append(w_val)

    # Unary Subset-Sum DP with backtracking over sum in [-n, n]
    # Track reachable sums as dict: sum -> chosen sign (+1 or -1) for step i
    dp_history = []
    reachable = {0}
    for w in weights:
        nxt = {}
        for s in reachable:
            nxt[s + w] = 1
            nxt[s - w] = -1
        dp_history.append(nxt)
        reachable = set(nxt.keys())
        # Verify all partial sums stay inside [-n, n]
        assert all(-n <= s <= n for s in reachable)

    if 0 not in reachable:
        return (2, None)

    # Backtrack signs
    signs = [1] * len(weights)
    cur = 0
    for idx in range(len(weights) - 1, -1, -1):
        eps = dp_history[idx][cur]
        signs[idx] = eps
        cur -= eps * weights[idx]
    assert cur == 0

    coloring = [0] * n
    for comp, eps in zip(components, signs):
        flip = 0 if eps == 1 else 1
        for u in comp:
            coloring[u] = sigma[u] ^ flip

    # Verify Delta == 0 on ALL even regions
    for j in range(0, 2 * n0, 2):
        # Even region immediately BEFORE events[j]
        pa = events[j - 1][0]
        pb = events[j][0]
        ex = (pa + pb + (0 if pa < pb else M)) % M2
        delta = 0
        for idx in full_indices:
            delta += 1 if coloring[idx] == 0 else -1
        for idx, a, b in proper:
            if arc_contains_closed((2 * a, 2 * b), ex, M2):
                delta += 1 if coloring[idx] == 0 else -1
        assert delta == 0, ("Even region nonzero delta", delta)

    return (1, coloring)


def main():
    t0 = time.monotonic_ns()
    ast_self_audit(__file__)

    # 1. Test Theorem 1 padding reductions (closed disjoint AND half-open) on classic + random instances
    th1_cases = [
        # (arcs, M, k, expected_colorable)
        ([(0, 2), (1, 3), (2, 0)], 4, 2, False),               # K3
        ([(0, 2), (1, 3), (2, 0)], 4, 3, True),                # K3
        ([(0, 2), (2, 4), (4, 0)], 6, 2, False),               # C3 with shared endpoints
        ([(0, 2), (2, 4), (4, 0)], 6, 3, True),                # C3 with shared endpoints
        ([(0, 3), (2, 5), (4, 7), (6, 1)], 8, 2, True),        # C4
        ([(0, 3), (2, 5), (4, 7), (6, 9), (8, 1)], 10, 2, False),  # C5
        ([(0, 3), (2, 5), (4, 7), (6, 9), (8, 1)], 10, 3, True),   # C5
        ([(0, 3), (2, 5), (4, 7), (6, 9), (8, 11), (10, 13), (12, 1)], 14, 2, False),  # C7
        ([(0, 3), (2, 5), (4, 7), (6, 9), (8, 11), (10, 13), (12, 1)], 14, 3, True),   # C7
        ([(0, 0), (0, 2), (2, 2), (2, 0)], 4, 2, False),       # single-point + shared endpoints
        ([(0, 0), (0, 2), (2, 2), (2, 0)], 4, 3, True),
        (["FULL", (0, 2), (1, 3), (2, 0)], 4, 3, False),       # full-circle + K3
        (["FULL", (0, 2), (1, 3), (2, 0)], 4, 4, True),
        # 7-arc non-3-colorable circular-arc instance (max coverage == 4 at x=9; triggers early NO)
        ([(0, 4), (3, 7), (6, 10), (9, 1), (1, 5), (5, 9), (8, 0)], 12, 3, False),
        # Blocking 1 regression: two full-circle arcs with k = 1 (K2, not 1-colorable!)
        (["FULL", "FULL"], 4, 1, False),
        # Blocking 2 regression: k = 3 input triggering early NO gadget (must stay k=3, uniform c''=3)
        ([(0, 2), (1, 3), (2, 0), (0, 2)], 4, 3, False),
        # Non-early-return k = 3 NO instance (max coverage == 3, 4 arcs -> 8 padded closed arcs)
        ([(0, 5), (2, 7), (4, 1), (6, 3)], 8, 3, False),
        # Non-early-return k = 3 YES instance (max coverage == 3, 4 arcs -> 11 padded closed arcs)
        ([(0, 3), (1, 6), (4, 7), (5, 2)], 8, 3, True),
    ]
    th1_bf_closed = 0
    th1_bf_half = 0
    nontrivial_bf_k3_no = 0
    nontrivial_bf_k3_yes = 0
    for arcs, M, k, exp_col in th1_cases:
        if "FULL" not in arcs:
            assert brute_proper_k_colorable(arcs, M, k) == exp_col, (arcs, M, k, exp_col)
        p_arcs, pM, pk = reduce_closed_disjoint(arcs, M, k)
        # Check Theorem 1 Part 1 invariants on ALL returned instances (including early returns!)
        check_closed_invariants(p_arcs, pM, pk)
        if len(p_arcs) <= 12 and pk <= 3:
            opt_c = brute_opt_imbalance(p_arcs, pM, pk, half_open=False)
            assert opt_c == (1 if exp_col else 2), (arcs, k, opt_c, exp_col)
            th1_bf_closed += 1
            if len(p_arcs) > 5 and pk == 3:
                if exp_col:
                    nontrivial_bf_k3_yes += 1
                else:
                    nontrivial_bf_k3_no += 1
        # Always verify polynomial bound and disjoint endpoints
        assert len(p_arcs) <= 2 * len(arcs) * max(k, 1) + len(arcs) + 5

        h_arcs, hM, hk = reduce_half_open(arcs, M, k)
        # Check Theorem 1 Part 2 invariants on ALL returned instances (including early returns!)
        check_half_invariants(h_arcs, hM, hk)
        if len(h_arcs) <= 12 and hk <= 3:
            opt_h = brute_opt_imbalance(h_arcs, hM, hk, half_open=True)
            assert opt_h == (0 if exp_col else 2), (arcs, k, opt_h, exp_col)
            th1_bf_half += 1
    assert nontrivial_bf_k3_no >= 1 and nontrivial_bf_k3_yes >= 1

    # Also test exact padding equivalence on 15 small random instances with k = 3
    rng = random.Random(2011531)
    for _ in range(15):
        n = rng.randint(3, 5)
        M = 2 * n
        pts = list(range(M))
        rng.shuffle(pts)
        arcs = [(pts[2 * i], pts[2 * i + 1]) for i in range(n)]
        k = 3
        exp_col = brute_proper_k_colorable(arcs, M, k)
        p_arcs, pM, pk = reduce_closed_disjoint(arcs, M, k)
        if len(p_arcs) <= 11:
            opt_c = brute_opt_imbalance(p_arcs, pM, pk, half_open=False)
            assert opt_c == (1 if exp_col else 2), (arcs, opt_c, exp_col)
        # Constructive check for YES-instances: verify greedy extension achieves imb <= 1
        if exp_col:
            # Find a proper k-coloring of the original arcs and extend to dummy arcs
            col_orig = [-1] * n
            def find_col(i):
                if i == n: return True
                for c in range(k):
                    if all(not closed_arcs_intersect(arcs[i], arcs[j], M) or col_orig[j] != c for j in range(i)):
                        col_orig[i] = c
                        if find_col(i + 1): return True
                col_orig[i] = -1
                return False
            assert find_col(0)
            col_all = list(col_orig)
            # Assign dummy arcs by checking their midpoint
            for idx in range(n, len(p_arcs)):
                da, db = p_arcs[idx]
                mid = (da + db) % (2 * pM) if da < db else (da + db + pM) % (2 * pM)
                used = {col_all[j] for j in range(idx) if arc_contains_closed((2 * p_arcs[j][0], 2 * p_arcs[j][1]), mid, 2 * pM)}
                free = sorted(set(range(pk)) - used)
                assert free
                col_all.append(free[0])
            assert exact_imbalance_closed(p_arcs, pM, pk, col_all) == 1

    # 2. Test Theorem 2 (k = 2 exact O(n^2) algorithm) on edge cases
    edge_k2 = [
        ([], 4, 0),
        (["FULL"], 4, 1),
        (["FULL", "FULL"], 4, 0),
        (["FULL", "FULL", "FULL"], 4, 1),
        ([(0, 1)], 4, 1),
        ([(0, 3), (2, 1), (4, 5)], 6, 1),
        ([(0, 3), (2, 5), (4, 1)], 6, 2),                       # 3 pairwise-intersecting arcs
        (["FULL", (0, 3), (2, 5), (4, 1)], 6, 1),               # FULL shifts region parities -> opt=1!
        (["FULL", "FULL", (0, 3), (2, 5), (4, 1)], 6, 1),       # w=2 +/- 1 +/- 1 -> 0 reachable!
        ([(0, 4), (2, 6), (5, 9), (8, 12), (10, 14), (13, 1)], 16, 1),
    ]
    for arcs, M, exp_opt in edge_k2:
        got_opt, col = solve_k2_disjoint(arcs, M)
        br_opt = brute_opt_imbalance(arcs, M, 2, half_open=False)
        assert got_opt == exp_opt == br_opt, (arcs, got_opt, exp_opt, br_opt)
        if col is not None:
            meas = exact_imbalance_closed(arcs, M, 2, col)
            assert meas == got_opt, (arcs, meas, got_opt)

    # 3. Cross-check Theorem 2 against brute force on 400 random disjoint-endpoint instances
    rng2 = random.Random(5312011)
    yes_cnt = 0
    no_cnt = 0
    for _ in range(400):
        f = rng2.randint(0, 3)
        n0 = rng2.randint(0, 9 - f)
        M = max(2, 2 * n0)
        pts = list(range(M))
        rng2.shuffle(pts)
        arcs = ["FULL"] * f + [(pts[2 * i], pts[2 * i + 1]) for i in range(n0)]
        got_opt, col = solve_k2_disjoint(arcs, M)
        br_opt = brute_opt_imbalance(arcs, M, 2, half_open=False)
        assert got_opt == br_opt, (arcs, got_opt, br_opt)
        if col is not None:
            assert exact_imbalance_closed(arcs, M, 2, col) == got_opt
            yes_cnt += 1
        else:
            assert got_opt == 2
            no_cnt += 1

    # 4. Large-instance stress test for Theorem 2 (n = 120, 20 trials)
    large_yes = 0
    for _ in range(20):
        f = rng2.randint(0, 5)
        n0 = 120 - f
        M = 2 * n0
        pts = list(range(M))
        rng2.shuffle(pts)
        arcs = ["FULL"] * f + [(pts[2 * i], pts[2 * i + 1]) for i in range(n0)]
        got_opt, col = solve_k2_disjoint(arcs, M)
        assert got_opt in (1, 2)
        if col is not None:
            assert exact_imbalance_closed(arcs, M, 2, col) == 1
            large_yes += 1

    elapsed_ms, _ = divmod(time.monotonic_ns() - t0, 1000000)
    print("TH1_CASES=%d(bf_closed=%d,bf_half=%d,nt_k3_yes=%d,nt_k3_no=%d) TH2_RANDOM=%d(yes=%d,no=%d) TH2_LARGE=20(yes=%d)" % (len(th1_cases), th1_bf_closed, th1_bf_half, nontrivial_bf_k3_yes, nontrivial_bf_k3_no, yes_cnt + no_cnt, yes_cnt, no_cnt, large_yes))
    print("ALL_CHECKS_PASSED (elapsed_ms=%d)" % elapsed_ms)


if __name__ == "__main__":
    main()
