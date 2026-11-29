r"""Exact zero-float verification suite for Vanderzwet (2013, arXiv:1305.6376v1) Open Problem 3:
Fractional Pebbling Bounds on Pyramid Graphs Pi_h and d-ary Pyramids Pi^h_d.

Verifies (strictly using int and fractions.Fraction; zero floats):
  Suite 1: Explicit recursive half-pebbling upper bound FR(Pi^h_d) <= (d-1)*h/2 + 1
           for d=2 (h=2..8), d=3 (h=2..5), d=4 (h=2..4), d=5 (h=2..4), checking every
           move against both Cook et al. (1005.2642 Def. d:pebbling) and Vanderzwet's
           stricter white-topping rule (1305.6376v1 Sec. 2).
  Suite 2: Exact interval-containment reachability and all three Klawe niceness
           conditions (including super_root) on the shifted blowup G'(Pi^h_d, c).
  Suite 3: Exact black pebbling number B(G'(Pi^h_d, c)) = c*((d-1)*(h-1) + 1):
           exact BFS on small instances, disjoint off-path sibling paths on all
           leaf-to-super_root paths, and explicit constructive black pebblings.
  Suite 4: Bidirectional Schedule LR/RL Half-Overhead Sliding Lemma:
           exhaustive micro-step legality & <= floor(c/2) overhead verification over
           all 2^(3c) triples (P_v, A_L, A_R) for c=1..5, plus end-to-end compilation
           of half-pebblings of Pi_h (h=2..5) into persistent BW-pebblings of G'(Pi_h, c)
           with peak <= c*p + floor(c/2) + 1.
  Suite 5: Exact discrete 1/c BFS confirmations for Pi_2, Pi_3, Pi_4 (sliding and
           non-sliding), plus explicit structural barrier witnesses:
           (a) white-sliding fractional pebblings of Pi_3 (peak 2) and Pi_4 (peak 8/3),
           (b) no-white-sliding BW-pebbling of G'(Pi_2, 4) with 7 < 8 pebbles.
"""

from collections import deque
from fractions import Fraction
import itertools


# =============================================================================
# Graph constructors: d-ary pyramid Pi^h_d and shifted blowup G'(Pi^h_d, c)
# =============================================================================

def build_d_pyramid(d, h):
    """Build d-ary pyramid Pi^h_d with h levels r=0..h-1.
    Level r has 1 + (h - 1 - r)*(d - 1) nodes (r, col).
    Node (r, col) for r >= 1 has d children (r-1, col + j) for j = 0..d-1.
    """
    nodes = []
    idx = {}
    for r in range(h):
        width = 1 + (h - 1 - r) * (d - 1)
        for col in range(width):
            idx[(r, col)] = len(nodes)
            nodes.append((r, col))
    ch = []
    for r, col in nodes:
        if r == 0:
            ch.append(())
        else:
            ch.append(tuple(idx[(r - 1, col + j)] for j in range(d)))
    return nodes, ch, idx[(h - 1, 0)], idx


def build_shifted_blowup(d, h, c):
    """Build G'(Pi^h_d, c) with super_root.
    Level r in 0..h-1 has c * (1 + (h - 1 - r)*(d - 1)) nodes (r, p).
    Node (r, p) for r >= 1 has c*(d - 1) + 1 children (r-1, q) for q in [p, p + c*(d-1)].
    super_root has c children (h-1, 0)..(h-1, c-1).
    """
    nodes = []
    idx = {}
    step = c * (d - 1)
    for r in range(h):
        width = c * (1 + (h - 1 - r) * (d - 1))
        for p in range(width):
            idx[(r, p)] = len(nodes)
            nodes.append((r, p))
    super_root = len(nodes)
    nodes.append(("SR", 0))
    idx[("SR", 0)] = super_root

    ch = [[] for _ in nodes]
    for r in range(1, h):
        width = c * (1 + (h - 1 - r) * (d - 1))
        for p in range(width):
            ch[idx[(r, p)]] = [idx[(r - 1, q)] for q in range(p, p + step + 1)]
    ch[super_root] = [idx[(h - 1, p)] for p in range(c)]
    return nodes, ch, super_root, idx


# =============================================================================
# Suite 1: Constructive half-pebbling upper bound FR(Pi^h_d) <= (d-1)*h/2 + 1
# =============================================================================

def verify_half_pebbling_d_pyramid(d, h):
    """Generate and strictly verify a half-pebbling of Pi^h_d achieving peak (d-1)*h/2 + 1.
    Records structured move tuples so Suite 4 can compile them directly into G'(Pi_h, c).
    """
    nodes, ch, root_idx, idx = build_d_pyramid(d, h)
    n = len(nodes)
    half = Fraction(1, 2)
    one = Fraction(1)
    zero = Fraction(0)

    b = [zero] * n
    w = [zero] * n
    moves = []
    peak = zero
    hit_root = False

    def check_state(move_rec):
        nonlocal peak, hit_root
        for i in range(n):
            assert zero <= b[i] <= one and zero <= w[i] <= one
            assert b[i] + w[i] <= one
            assert b[i] in (zero, half, one) and w[i] in (zero, half, one)
        tot = sum(b) + sum(w)
        if tot > peak:
            peak = tot
        if b[root_idx] == one:
            hit_root = True
        moves.append(move_rec)

    def dec_b(v, amt):
        assert amt > zero and b[v] >= amt
        b[v] -= amt
        check_state(("dec_b", v, amt))

    def inc_w_to_full(v, amt):
        assert amt > zero and b[v] + w[v] + amt == one
        w[v] += amt
        check_state(("inc_w", v, amt))

    def rule3(v, new_b, drops=None):
        assert b[v] <= new_b <= one
        if not ch[v]:
            assert drops is None
            assert w[v] == zero
            b[v] = new_b
            check_state(("leaf_b", v, new_b))
        else:
            for u in ch[v]:
                assert b[u] + w[u] == one, f"Child {nodes[u]} not full when firing {nodes[v]}"
            w[v] = zero
            b[v] = new_b
            drop_map = {}
            if drops:
                for u, damt in drops.items():
                    assert u in ch[v] and damt > zero and b[u] >= damt
                    b[u] -= damt
                    drop_map[u] = damt
            check_state(("rule3", v, new_b, drop_map))

    def build_to_root(r_top, c_top, h_sub, target_b):
        v = idx[(r_top, c_top)]
        if h_sub == 2:
            for u in ch[v]:
                rule3(u, one)
            rule3(v, target_b, {u: one for u in ch[v]})
            return lambda: None

        # Sub-pyramids P_0, ..., P_{d-1} rooted at (r_top - 1, c_top + j), height h_sub - 1.
        # Notice all d sub-roots sit at level r_top - 1, so each sub-root is strictly
        # outside every other sub-pyramid P_{j'} (j' != j).
        sub_roots = ch[v]
        # 1. For j = 0..d-2: build P_j to b[sub_roots[j]] = 1/2 and clean up P_j.
        for j in range(d - 1):
            clean_j = build_to_root(r_top - 1, c_top + j, h_sub - 1, half)
            clean_j()
        # Now all P_0..P_{d-2} are empty except b[sub_roots[j]] = 1/2 for j=0..d-2.
        # 2. Build P_{d-1} to b[sub_roots[d-1]] = 1 (keeping its cleanup closure).
        clean_last = build_to_root(r_top - 1, c_top + (d - 1), h_sub - 1, one)
        # 3. Top up sub_roots[0..d-2] with w = 1/2 so all d children of v have weight 1.
        for j in range(d - 1):
            inc_w_to_full(sub_roots[j], half)
        # 4. Fire v: set w[v] = 0, b[v] = target_b, drop all black weights on children.
        drop_dict = {sub_roots[j]: half for j in range(d - 1)}
        drop_dict[sub_roots[d - 1]] = one
        rule3(v, target_b, drop_dict)

        def cleanup():
            # Clean white pebbles in P_{d-1} first (holding w = 1/2 on sub_roots[0..d-2]).
            clean_last()
            # Clean w = 1/2 on sub_roots[0..d-2] sequentially from left to right.
            for j in range(d - 1):
                clean_j2 = build_to_root(r_top - 1, c_top + j, h_sub - 1, zero)
                clean_j2()

        return cleanup

    clean_top = build_to_root(h - 1, 0, h, one)
    dec_b(root_idx, one)
    clean_top()

    assert all(x == zero for x in b) and all(x == zero for x in w)
    assert hit_root
    expected = Fraction((d - 1) * h, 2) + one
    assert peak == expected, f"Expected peak {expected}, got {peak}"
    return moves, peak


def run_suite_1():
    print("=== Suite 1: Constructive Half-Pebbling Upper Bound on Pi^h_d ===")
    cases = [
        (2, 2), (2, 3), (2, 4), (2, 5), (2, 6), (2, 7), (2, 8),
        (3, 2), (3, 3), (3, 4), (3, 5),
        (4, 2), (4, 3), (4, 4),
        (5, 2), (5, 3), (5, 4),
    ]
    saved_binary_moves = {}
    for d, h in cases:
        moves, peak = verify_half_pebbling_d_pyramid(d, h)
        if d == 2 and h <= 5:
            saved_binary_moves[h] = moves
        print(f"  Pi^{h}_{d}: PASS ({len(moves)} moves, exact peak = {peak})")
    print("Suite 1: PASS\n")
    return saved_binary_moves


# =============================================================================
# Suite 2: Exact Interval Reachability and Klawe Niceness of G'(Pi^h_d, c)
# =============================================================================

def verify_blowup_interval_and_niceness(d, h, c, check_antichain_max_m=3):
    nodes, ch, sr, idx = build_shifted_blowup(d, h, c)
    n = len(nodes)
    step = c * (d - 1)

    # Compute exact reachability (descendants including self) via DFS
    reach = [set() for _ in range(n)]
    for u in range(n):
        st = [u]
        vis = {u}
        while st:
            x = st.pop()
            for y in ch[x]:
                if y not in vis:
                    vis.add(y)
                    st.append(y)
        reach[u] = vis

    # 1. Exact interval-containment characterization for all non-SR nodes,
    #    and verify every node is reachable from super_root.
    assert len(reach[sr]) == n, "Not all nodes reachable from super_root!"
    for i in range(n - 1):
        r1, p1 = nodes[i]
        L1, R1 = p1, p1 + r1 * step
        for j in range(n - 1):
            r2, p2 = nodes[j]
            L2, R2 = p2, p2 + r2 * step
            expected = (L1 <= L2) and (R2 <= R1)
            assert (j in reach[i]) == expected, (
                f"Interval reach mismatch {(r1, p1)} -> {(r2, p2)}: got {j in reach[i]}, exp {expected}"
            )

    # 2. Klawe Condition 1: horizontal-shift DAG isomorphism between all cones at same level
    for r in range(h):
        width = c * (1 + (h - 1 - r) * (d - 1))
        base_cone = sorted(nodes[v] for v in reach[idx[(r, 0)]])
        for p in range(1, width):
            shifted = sorted((rv, pv - p) for rv, pv in (nodes[v] for v in reach[idx[(r, p)]]))
            assert shifted == base_cone, f"Cone isomorphism failed at level {r}, p={p}"
            # Also verify edges match under shift
            for rv, pv in (nodes[v] for v in reach[idx[(r, p)]]):
                v_id = idx[(rv, pv)]
                v0_id = idx[(rv, pv - p)]
                ch_shifted = sorted((rc, pc - p) for rc, pc in (nodes[y] for y in ch[v_id]))
                ch_base = sorted(nodes[y] for y in ch[v0_id])
                assert ch_shifted == ch_base

    # 3. Klawe Condition 2: no path between any two children of any vertex (including SR)
    for u in range(n):
        cu = ch[u]
        for a_i in range(len(cu)):
            for b_i in range(a_i + 1, len(cu)):
                a, b = cu[a_i], cu[b_i]
                assert b not in reach[a] and a not in reach[b], "Condition 2 failed!"

    # 4. Klawe Condition 3: explicit leftmost/rightmost path witness verified for antichains
    anc = [{v for v in range(n) if u in reach[v]} for u in range(n)]
    leaves = {v for v in range(n) if not ch[v]}

    def leftmost_path(v_id):
        r, p = nodes[v_id]
        path = [idx[(rr, p)] for rr in range(r, -1, -1)]
        for k in range(len(path) - 1):
            assert path[k + 1] in ch[path[k]]
        assert path[-1] in leaves
        return path

    def rightmost_path(v_id):
        r, p = nodes[v_id]
        R = p + r * step
        path = [idx[(rr, R - rr * step)] for rr in range(r, -1, -1)]
        for k in range(len(path) - 1):
            assert path[k + 1] in ch[path[k]]
        assert path[-1] in leaves
        return path

    # Note SR is comparable to all vertices so any antichain with m>=1 excludes SR.
    tested_antichains = 0
    non_sr = list(range(n - 1))
    for u in non_sr:
        ru, pu = nodes[u]
        Lu, Ru = pu, pu + ru * step
        forbidden = reach[u] | anc[u]
        avail = [v for v in non_sr if v not in forbidden]
        for m_sz in range(1, check_antichain_max_m + 1):
            for sub in itertools.combinations(avail, m_sz):
                if any(b in reach[a] for a in sub for b in sub if a != b):
                    continue
                tested_antichains += 1
                used = set()
                for v in sub:
                    rv, pv = nodes[v]
                    Lv, Rv = pv, pv + rv * step
                    # Verify strict simultaneous order on L and R
                    assert (Lv < Lu and Rv < Ru) or (Lv > Lu and Rv > Ru)
                    path = leftmost_path(v) if Lv < Lu else rightmost_path(v)
                    for w in path:
                        assert w not in forbidden, f"Path hits cone/anc of {nodes[u]}"
                        assert w not in used, f"Paths intersect at {nodes[w]}"
                        used.add(w)
    return n, tested_antichains


def run_suite_2():
    print("=== Suite 2: Interval Reachability & Klawe Niceness of G'(Pi^h_d, c) ===")
    cases = [
        (2, 2, 2, 3), (2, 2, 3, 3),
        (2, 3, 2, 3), (2, 3, 3, 2),
        (2, 4, 2, 2), (2, 4, 3, 1),
        (2, 5, 2, 1),
        (3, 2, 2, 3), (3, 3, 2, 2), (3, 4, 2, 1),
        (4, 2, 2, 3), (4, 3, 2, 1),
    ]
    for d, h, c, max_m in cases:
        nn, n_anti = verify_blowup_interval_and_niceness(d, h, c, check_antichain_max_m=max_m)
        print(f"  G'(Pi^{h}_{d}, c={c}) ({nn} nodes): interval-cone + Cond 1,2,3 PASS ({n_anti} antichains m<={max_m})")
    print("Suite 2: PASS\n")


# =============================================================================
# Suite 3: Exact Black Pebbling Number B(G'(Pi^h_d, c)) = c*((d-1)*(h-1) + 1)
# =============================================================================

def exact_black_pebble_bfs(ch, target):
    """Exact black pebbling number (with black sliding) via BFS over bitmasks."""
    n = len(ch)
    assert n <= 20
    for P in range(1, n + 1):
        q = deque([0])
        vis = {0}
        while q:
            mask = q.popleft()
            if (mask >> target) & 1:
                return P
            pop = mask.bit_count()
            # drop
            for v in range(n):
                if (mask >> v) & 1:
                    nm = mask & ~(1 << v)
                    if nm not in vis:
                        vis.add(nm)
                        q.append(nm)
            # place or slide
            for v in range(n):
                if (mask >> v) & 1:
                    continue
                if all((mask >> u) & 1 for u in ch[v]):
                    if pop + 1 <= P:
                        nm = mask | (1 << v)
                        if nm not in vis:
                            vis.add(nm)
                            q.append(nm)
                    for u in ch[v]:
                        nm = (mask & ~(1 << u)) | (1 << v)
                        if pop <= P and nm not in vis:
                            vis.add(nm)
                            q.append(nm)
    raise RuntimeError("No black pebbling found")


def verify_off_path_disjoint_paths(d, h, c):
    """Verify the |S| = c*((d-1)*(h-1)+1) - 1 disjoint leftmost/rightmost off-path
    sibling paths for ALL leaf-to-super_root paths P in G'(Pi^h_d, c).
    """
    nodes, ch, sr, idx = build_shifted_blowup(d, h, c)
    step = c * (d - 1)
    expected_S = c * ((d - 1) * (h - 1) + 1) - 1
    leaves = {v for v in range(len(nodes)) if not ch[v]}

    # Enumerate all paths P from super_root down to a leaf
    all_paths = []
    def dfs_path(cur, path):
        if not ch[cur]:
            all_paths.append(list(path))
            return
        for u in ch[cur]:
            path.append(u)
            dfs_path(u, path)
            path.pop()
    dfs_path(sr, [sr])

    for P in all_paths:
        P_set = set(P)
        # P = [sr, v_{h-1}, v_{h-2}, ..., v_0]
        level_node = {nodes[v][0]: v for v in P[1:]}
        S = []
        for v in P:
            for u in ch[v]:
                if u not in P_set:
                    S.append(u)
        assert len(S) == expected_S and len(set(S)) == expected_S
        used = set(P_set)
        for u in S:
            ru, pu = nodes[u]
            _, pv = nodes[level_node[ru]]
            assert pu != pv
            if pu < pv:
                qu = [idx[(rr, pu)] for rr in range(ru, -1, -1)]
            else:
                Ru = pu + ru * step
                qu = [idx[(rr, Ru - rr * step)] for rr in range(ru, -1, -1)]
            assert qu[-1] in leaves
            for k in range(len(qu) - 1):
                assert qu[k + 1] in ch[qu[k]]
            for w in qu:
                assert w not in used, f"Collision at {nodes[w]} for path P"
                used.add(w)
    return len(all_paths), expected_S


def verify_constructive_black_pebbling(d, h, c):
    """Explicitly construct and verify a black pebbling (with sliding) of G'(Pi^h_d, c)
    achieving peak exactly c*((d-1)*(h-1) + 1).
    """
    nodes, ch, sr, idx = build_shifted_blowup(d, h, c)
    n = len(nodes)
    peb = [0] * n
    peak = 0

    def place_leaf(v):
        nonlocal peak
        assert not ch[v] and peb[v] == 0
        peb[v] = 1
        peak = max(peak, sum(peb))

    def drop(v):
        assert peb[v] == 1
        peb[v] = 0

    def slide_to(v, slide_from):
        nonlocal peak
        assert peb[v] == 0 and all(peb[u] == 1 for u in ch[v])
        assert slide_from in ch[v]
        peb[slide_from] = 0
        peb[v] = 1
        peak = max(peak, sum(peb))

    def pebble_node(v):
        if peb[v] == 1:
            return
        if not ch[v]:
            place_leaf(v)
            return
        children = ch[v]
        # Pebble all children in order, keeping them pebbled until v is pebbled.
        for u in children:
            pebble_node(u)
        # Slide from the last child to v, then drop all other children.
        slide_to(v, children[-1])
        for u in children[:-1]:
            drop(u)

    pebble_node(sr)
    assert peb[sr] == 1 and sum(peb) == 1
    expected = c * ((d - 1) * (h - 1) + 1)
    assert peak == expected, f"Constructive B peak {peak} != {expected}"
    return peak


def run_suite_3():
    print("=== Suite 3: Exact Black Pebbling Number B(G'(Pi^h_d, c)) ===")
    # 3a. Exact BFS on small instances
    for d, h, c in [(2, 2, 2), (2, 2, 3), (2, 3, 2), (2, 3, 3), (3, 2, 2)]:
        _, ch, sr, _ = build_shifted_blowup(d, h, c)
        B = exact_black_pebble_bfs(ch, sr)
        exp = c * ((d - 1) * (h - 1) + 1)
        assert B == exp, f"BFS B={B} != {exp}"
        print(f"  BFS B(G'(Pi^{h}_{d}, c={c})) = {B} == {exp}: PASS")

    # 3b. Exhaustive off-path disjoint sibling paths over ALL leaf-to-SR paths
    for d, h, c in [(2, 2, 2), (2, 2, 3), (2, 3, 2), (2, 3, 3), (2, 4, 2), (3, 2, 2), (3, 3, 2)]:
        n_paths, s_sz = verify_off_path_disjoint_paths(d, h, c)
        print(f"  Off-path disjoint paths on G'(Pi^{h}_{d}, c={c}): {n_paths} paths, |S|={s_sz} PASS")

    # 3c. Explicit constructive black pebbling upper bound
    for d, h, c in [(2, 2, 2), (2, 3, 2), (2, 4, 2), (2, 4, 3), (2, 5, 2), (3, 2, 2), (3, 3, 2), (3, 4, 2)]:
        pk = verify_constructive_black_pebbling(d, h, c)
        print(f"  Constructive black pebbling G'(Pi^{h}_{d}, c={c}): peak = {pk} PASS")
    print("Suite 3: PASS\n")


# =============================================================================
# Suite 4: Bidirectional LR/RL Half-Overhead Sliding Lemma & Full G' Compilation
# =============================================================================

def execute_lr_or_rl_schedule(c, Pv, AL, AR):
    """Given subsets Pv, AL, AR of {0..c-1}, compute Schedule LR and Schedule RL,
    verify EVERY micro-step against G'(Pi_2, c) rules, and return (best_oh, best_mode, steps).
    """
    # Compute exact peaks
    def run_mode(mode):
        # Track state on uL[0..c-1] (initially all pebbled), uR[0..c-1] (initially all pebbled),
        # v[0..c-1] (initially Pv are empty, rest may be pebbled).
        uL = [1] * c
        uR = [1] * c
        v_occ = [0 if i in Pv else 1 for i in range(c)]
        cur = 0
        peak = 0
        seq = []
        if mode == "LR":
            for i in range(c):
                # v[i] children are uL[i..c-1] and uR[0..i]
                if i in Pv and i in AL:
                    assert v_occ[i] == 0 and uL[i] == 1
                    assert all(uL[j] == 1 for j in range(i, c))
                    assert all(uR[k] == 1 for k in range(0, i + 1))
                    # Black slide uL[i] -> v[i]
                    uL[i] = 0
                    v_occ[i] = 1
                    seq.append(("slide_L", i))
                else:
                    if i in Pv:
                        assert v_occ[i] == 0
                        assert all(uL[j] == 1 for j in range(i, c))
                        assert all(uR[k] == 1 for k in range(0, i + 1))
                        v_occ[i] = 1
                        cur += 1
                        if cur > peak:
                            peak = cur
                        seq.append(("place_v", i))
                    if i in AL:
                        assert uL[i] == 1
                        uL[i] = 0
                        cur -= 1
                        seq.append(("rem_L", i))
            for k in sorted(AR):
                assert uR[k] == 1
                uR[k] = 0
                cur -= 1
                seq.append(("rem_R", k))
        else:  # RL
            for i in range(c - 1, -1, -1):
                if i in Pv and i in AR:
                    assert v_occ[i] == 0 and uR[i] == 1
                    assert all(uL[j] == 1 for j in range(i, c))
                    assert all(uR[k] == 1 for k in range(0, i + 1))
                    # Black slide uR[i] -> v[i]
                    uR[i] = 0
                    v_occ[i] = 1
                    seq.append(("slide_R", i))
                else:
                    if i in Pv:
                        assert v_occ[i] == 0
                        assert all(uL[j] == 1 for j in range(i, c))
                        assert all(uR[k] == 1 for k in range(0, i + 1))
                        v_occ[i] = 1
                        cur += 1
                        if cur > peak:
                            peak = cur
                        seq.append(("place_v", i))
                    if i in AR:
                        assert uR[i] == 1
                        uR[i] = 0
                        cur -= 1
                        seq.append(("rem_R", i))
            for j in sorted(AL):
                assert uL[j] == 1
                uL[j] = 0
                cur -= 1
                seq.append(("rem_L", j))
        assert cur == len(Pv) - len(AL) - len(AR)
        assert all(v_occ[i] == 1 for i in Pv)
        assert all(uL[j] == 0 for j in AL) and all(uR[k] == 0 for k in AR)
        return peak, seq

    pk_lr, seq_lr = run_mode("LR")
    pk_rl, seq_rl = run_mode("RL")
    base = max(0, len(Pv) - len(AL) - len(AR))
    if pk_lr <= pk_rl:
        return pk_lr - base, "LR", seq_lr
    else:
        return pk_rl - base, "RL", seq_rl


def compile_fractional_to_Gprime_bw(h, c, moves):
    """Compile a valid 1/2-fractional pebbling of Pi_h into a PERSISTENT whole BW-pebbling
    of G'(Pi_h, c) (for even c >= 2) using Bidirectional LR/RL sliding, verifying EVERY move
    against Klawe's BW-pebbling rules and confirming peak <= c*p + floor(c/2) + 1.
    """
    assert c % 2 == 0
    pyr_nodes, pyr_ch, pyr_root, _ = build_d_pyramid(2, h)
    g_nodes, g_ch, sr, g_idx = build_shifted_blowup(2, h, c)
    n_g = len(g_nodes)
    # Map pyramid node v -> list of c blowup node IDs v[0..c-1]
    block = []
    for r, col in pyr_nodes:
        block.append([g_idx[(r, col * c + i)] for i in range(c)])

    B = [0] * n_g
    W = [0] * n_g
    peak = 0
    sr_placed = False
    n_bw_moves = 0

    def rec():
        nonlocal peak, n_bw_moves
        n_bw_moves += 1
        for x in range(n_g):
            assert B[x] in (0, 1) and W[x] in (0, 1) and B[x] + W[x] <= 1
        tot = sum(B) + sum(W)
        if tot > peak:
            peak = tot

    def place_b(x):
        assert B[x] == 0 and W[x] == 0
        assert all(B[u] + W[u] == 1 for u in g_ch[x])
        B[x] = 1
        rec()

    def slide_b(src, dst):
        assert B[dst] == 0 and W[dst] == 0 and B[src] == 1 and src in g_ch[dst]
        assert all(B[u] + W[u] == 1 for u in g_ch[dst])
        B[src] = 0
        B[dst] = 1
        rec()

    def rem_b(x):
        assert B[x] == 1
        B[x] = 0
        rec()

    def place_w(x):
        assert B[x] == 0 and W[x] == 0
        W[x] = 1
        rec()

    def rem_w(x):
        assert W[x] == 1
        assert all(B[u] + W[u] == 1 for u in g_ch[x])
        W[x] = 0
        rec()

    for mv in moves:
        kind = mv[0]
        if kind == "dec_b":
            _, v, amt = mv
            cnt = int(amt * c)
            b_pos = [x for x in block[v] if B[x] == 1]
            assert len(b_pos) >= cnt
            for x in b_pos[:cnt]:
                rem_b(x)
        elif kind == "inc_w":
            _, v, amt = mv
            cnt = int(amt * c)
            e_pos = [x for x in block[v] if B[x] == 0 and W[x] == 0]
            assert len(e_pos) >= cnt
            for x in e_pos[:cnt]:
                place_w(x)
        elif kind == "leaf_b":
            _, v, new_b = mv
            cur_b = sum(B[x] for x in block[v])
            target = int(new_b * c)
            e_pos = [x for x in block[v] if B[x] == 0 and W[x] == 0]
            for x in e_pos[:target - cur_b]:
                place_b(x)
        elif kind == "rule3":
            _, v, new_b, drop_map = mv
            uL, uR = pyr_ch[v]
            # 1. Remove all white pebbles on v[0..c-1]
            for x in block[v]:
                if W[x] == 1:
                    rem_w(x)
            # 2. Choose Pv, AL, AR
            cur_b = sum(B[x] for x in block[v])
            delta_v = int(new_b * c) - cur_b
            assert delta_v >= 0
            Pv = {i for i in range(c) if B[block[v][i]] == 0}
            Pv = set(sorted(Pv)[:delta_v])
            dL = int(drop_map.get(uL, Fraction(0)) * c)
            dR = int(drop_map.get(uR, Fraction(0)) * c)
            AL = set([i for i in range(c) if B[block[uL][i]] == 1][:dL])
            AR = set([i for i in range(c) if B[block[uR][i]] == 1][:dR])
            oh, _, seq = execute_lr_or_rl_schedule(c, Pv, AL, AR)
            assert oh <= c // 2
            for op, idx_i in seq:
                if op == "slide_L":
                    slide_b(block[uL][idx_i], block[v][idx_i])
                elif op == "slide_R":
                    slide_b(block[uR][idx_i], block[v][idx_i])
                elif op == "place_v":
                    place_b(block[v][idx_i])
                elif op == "rem_L":
                    rem_b(block[uL][idx_i])
                elif op == "rem_R":
                    rem_b(block[uR][idx_i])
        else:
            raise ValueError(kind)

        # If root just became fully pebbled and super_root not yet placed, place super_root!
        if not sr_placed and all(B[x] + W[x] == 1 for x in block[pyr_root]):
            place_b(sr)
            sr_placed = True

    assert sr_placed
    assert B[sr] == 1 and sum(B) == 1 and sum(W) == 0, "Did not end at persistent ({SR}, empty)!"
    return n_bw_moves, peak


def run_suite_4(saved_binary_moves):
    print("=== Suite 4: Bidirectional LR/RL Half-Overhead Sliding Lemma & G' Compilation ===")
    # 4a. Exhaustive micro-step check over ALL 2^(3c) triples for c=1..5
    for c in range(1, 6):
        worst = -1
        N = 1 << c
        for pv_m in range(N):
            Pv = {i for i in range(c) if (pv_m >> i) & 1}
            for al_m in range(N):
                AL = {i for i in range(c) if (al_m >> i) & 1}
                for ar_m in range(N):
                    AR = {i for i in range(c) if (ar_m >> i) & 1}
                    oh, _, _ = execute_lr_or_rl_schedule(c, Pv, AL, AR)
                    if oh > worst:
                        worst = oh
        assert worst <= c // 2, f"Overhead {worst} > {c // 2} for c={c}"
        print(f"  c={c}: EXHAUSTIVE all {N**3} triples verified, max overhead = {worst} <= {c // 2} PASS")

    # 4b. End-to-end compilation of half-pebblings of Pi_h (h=2..5) into persistent G'(Pi_h, c)
    for h in [2, 3, 4, 5]:
        p = Fraction(h, 2) + 1
        for c in [2, 4]:
            n_mv, peak = compile_fractional_to_Gprime_bw(h, c, saved_binary_moves[h])
            bound = int(c * p) + (c // 2) + 1
            klawe_lb = (c * h) // 2 + 1
            assert klawe_lb <= peak <= bound
            print(f"  Compile Pi_{h} -> G'(Pi_{h}, c={c}): {n_mv} BW moves, peak={peak} in [{klawe_lb}, {bound}] PASS")
    print("Suite 4: PASS\n")


# =============================================================================
# Suite 5: Exact Discrete BFS Small-h Confirmation & Structural Barrier Witnesses
# =============================================================================

def discrete_bfs_exact(h, c, cap_num, allow_slide=True):
    """Exact BFS for 1/c-discretized fractional pebbling of Pi_h with budget cap_num/c.
    Uses WLOG w[leaf]=0 and w[root]=0.
    """
    nodes, ch, root_idx, _ = build_d_pyramid(2, h)
    n = len(nodes)
    leaves = [i for i in range(n) if not ch[i]]
    internals = [i for i in range(n) if ch[i]]
    start = ((0,) * n, (0,) * n, 0)  # (b, w, hit_root)
    q = deque([start])
    vis = {start}
    while q:
        b, w, hit = q.popleft()
        if hit and sum(b) == 0 and sum(w) == 0:
            return True, len(vis)
        tot = sum(b) + sum(w)
        # (i) dec b by 1
        for i in range(n):
            if b[i] > 0:
                nb = list(b); nb[i] -= 1
                nst = (tuple(nb), w, hit)
                if nst not in vis:
                    vis.add(nst); q.append(nst)
        # (ii) inc w by 1 (non-leaf, non-root)
        if tot < cap_num:
            for i in internals:
                if i != root_idx and b[i] + w[i] < c:
                    nw = list(w); nw[i] += 1
                    nst = (b, tuple(nw), hit)
                    if nst not in vis:
                        vis.add(nst); q.append(nst)
            # leaf inc b by 1
            for i in leaves:
                if b[i] < c:
                    nb = list(b); nb[i] += 1
                    nst = (tuple(nb), w, hit)
                    if nst not in vis:
                        vis.add(nst); q.append(nst)
        # (iii) internal node firing
        for i in internals:
            u0, u1 = ch[i]
            if b[u0] + w[u0] == c and b[u1] + w[u1] == c:
                for new_bi in range(b[i], c + 1):
                    if new_bi == b[i] and w[i] == 0:
                        continue
                    base_tot = tot - w[i] + (new_bi - b[i])
                    need = max(0, base_tot - cap_num)
                    if not allow_slide:
                        if need > 0:
                            continue
                        nb = list(b); nw = list(w)
                        nw[i] = 0; nb[i] = new_bi
                        nhit = hit or (i == root_idx and new_bi == c)
                        nst = (tuple(nb), tuple(nw), nhit)
                        if nst not in vis:
                            vis.add(nst); q.append(nst)
                    else:
                        if need > b[u0] + b[u1]:
                            continue
                        for d0 in range(max(0, need - b[u1]), min(b[u0], need) + 1):
                            d1 = need - d0
                            nb = list(b); nw = list(w)
                            nw[i] = 0; nb[i] = new_bi
                            nb[u0] -= d0; nb[u1] -= d1
                            nhit = hit or (i == root_idx and new_bi == c)
                            nst = (tuple(nb), tuple(nw), nhit)
                            if nst not in vis:
                                vis.add(nst); q.append(nst)
    return False, len(vis)


def verify_white_sliding_barriers():
    """Verify explicit white-sliding fractional pebblings on Pi_3 (peak 2) and Pi_4 (peak 8/3),
    demonstrating that no white-sliding-insensitive argument can prove FR(Pi_h) >= h/2 + 1.
    """
    def run_ws_trace(h, trace_fn, expected_peak):
        nodes, ch, root_idx, idx = build_d_pyramid(2, h)
        n = len(nodes)
        b = [Fraction(0)] * n
        w = [Fraction(0)] * n
        peak = Fraction(0)
        hit = False

        def chk():
            nonlocal peak, hit
            for i in range(n):
                assert 0 <= b[i] and 0 <= w[i] and b[i] + w[i] <= 1
            tot = sum(b) + sum(w)
            if tot > peak:
                peak = tot
            if b[root_idx] == 1:
                hit = True

        def inc_b_leaf(coord, amt):
            v = idx[coord]
            assert not ch[v]
            b[v] += amt; chk()

        def dec_b(coord, amt):
            v = idx[coord]
            assert b[v] >= amt
            b[v] -= amt; chk()

        def inc_w(coord, amt):
            v = idx[coord]
            w[v] += amt; chk()

        def rule3(coord, new_b, drops):
            v = idx[coord]
            for u in ch[v]:
                assert b[u] + w[u] == 1
            w[v] = Fraction(0)
            assert new_b >= b[v]
            b[v] = new_b
            for dc, damt in drops.items():
                u = idx[dc]
                assert u in ch[v] and b[u] >= damt
                b[u] -= damt
            chk()

        def white_slide(coord, target_child_coord):
            # Cook et al. 1005.2642 Sec 4.3 rule (iv) (generalized to any w(v) > 0,
            # or exact w(v) = 1 when applicable): here we check exact Cook et al. rule:
            # all children except target_child have value 1; w(v) decreases to 0 and
            # w(target_child) increases so b(target_child) + w(target_child) = 1.
            # (Note: in Cook et al. Thm t:eight-thirds, w(v) = 2/3 slides to target_child
            #  which already has b = 1/3, setting w(target_child) = 2/3 so b+w = 1!)
            v = idx[coord]
            tc = idx[target_child_coord]
            assert tc in ch[v]
            for u in ch[v]:
                if u != tc:
                    assert b[u] + w[u] == 1
            amt = Fraction(1) - b[tc] - w[tc]
            assert amt <= w[v] and w[v] > 0
            w[v] = Fraction(0)
            w[tc] += amt
            assert b[tc] + w[tc] == 1
            chk()

        trace_fn(inc_b_leaf, dec_b, inc_w, rule3, white_slide)
        assert hit and all(x == 0 for x in b) and all(x == 0 for x in w)
        assert peak == expected_peak, f"Expected {expected_peak}, got {peak}"
        return peak

    # Pi_3 with white sliding: peak = 2 (< 5/2)
    def trace_pi3(inc_b_leaf, dec_b, inc_w, rule3, white_slide):
        one = Fraction(1)
        inc_b_leaf((0, 0), one); inc_b_leaf((0, 1), one)
        rule3((1, 0), one, {(0, 0): one, (0, 1): one})
        inc_w((1, 1), one)
        rule3((2, 0), one, {(1, 0): one})
        dec_b((2, 0), one)
        inc_b_leaf((0, 1), one)
        white_slide((1, 1), (0, 2))
        dec_b((0, 1), one)
        rule3((0, 2), Fraction(0), {})  # remove white pebble from leaf (0, 2)

    # Pi_4 with white sliding (Cook et al. 1005.2642 Thm t:eight-thirds transferred to Pi_4): peak = 8/3 (< 3)
    def trace_pi4(inc_b_leaf, dec_b, inc_w, rule3, white_slide):
        one = Fraction(1); t1 = Fraction(1, 3); t2 = Fraction(2, 3)
        # Step 1: Pebble u0=(2,0) to b(2,0) = 1/3 and clean P_L (peak 7/3)
        inc_b_leaf((0, 0), one); inc_b_leaf((0, 1), one)
        rule3((1, 0), one, {(0, 0): one, (0, 1): one})
        inc_w((1, 1), one)
        rule3((2, 0), t1, {(1, 0): one})
        inc_b_leaf((0, 1), one)            # weight 1/3 + 1 + 1 = 7/3
        white_slide((1, 1), (0, 2))        # weight 1/3 + 1 + 1 = 7/3
        dec_b((0, 1), one)
        rule3((0, 2), Fraction(0), {})     # now ONLY b(2,0) = 1/3!
        # Step 2: Inside P_R, set b(1,1) = 1/3 (peak 7/3)
        inc_b_leaf((0, 1), one); inc_b_leaf((0, 2), one)
        rule3((1, 1), t1, {(0, 1): one, (0, 2): one})  # b(2,0)=1/3, b(1,1)=1/3
        # Step 3: Set b(1,2) = 1 (peak 1/3 + 1/3 + 2 = 8/3)
        inc_b_leaf((0, 2), one); inc_b_leaf((0, 3), one)
        rule3((1, 2), one, {(0, 2): one, (0, 3): one})  # b(2,0)=1/3, b(1,1)=1/3, b(1,2)=1
        # Step 4: Put w(1,1) = 2/3, slide b(1,2) to b(2,1) = 1, drop b(1,1) = 1/3
        inc_w((1, 1), t2)                  # weight 7/3
        rule3((2, 1), one, {(1, 2): one, (1, 1): t1})  # b(2,0)=1/3, b(2,1)=1, w(1,1)=2/3 (weight 2)
        # Step 5: Put w(2,0) = 2/3 (weight 8/3), slide b(2,1) to root (3,0), drop all blacks
        inc_w((2, 0), t2)                  # weight 8/3
        rule3((3, 0), one, {(2, 0): t1, (2, 1): one})
        dec_b((3, 0), one)                 # now w(2,0)=2/3, w(1,1)=2/3 (weight 4/3)
        # Step 6: Clean w(1,1)=2/3 by white sliding onto (0,2) with b(0,1)=1, b(0,2)=1/3 (peak 8/3)
        inc_b_leaf((0, 1), one); inc_b_leaf((0, 2), t1)  # weight 4/3 + 4/3 = 8/3
        white_slide((1, 1), (0, 2))        # w(2,0)=2/3, b(0,1)=1, b(0,2)=1/3, w(0,2)=2/3 (weight 8/3)
        dec_b((0, 1), one)
        rule3((0, 2), t1, {})              # clear w(0,2)=2/3
        dec_b((0, 2), t1)                  # now ONLY w(2,0) = 2/3!
        # Step 7: Clean w(2,0) = 2/3 using 2-pebble Pi_3 strategy (peak 2 + 2/3 = 8/3)
        inc_b_leaf((0, 0), one); inc_b_leaf((0, 1), one)  # weight 8/3
        rule3((1, 0), one, {(0, 0): one, (0, 1): one})
        inc_w((1, 1), one)                 # weight 8/3
        rule3((2, 0), Fraction(0), {(1, 0): one})  # clear w(2,0) = 2/3! Now only w(1,1) = 1
        inc_b_leaf((0, 1), one)
        white_slide((1, 1), (0, 2))
        dec_b((0, 1), one)
        rule3((0, 2), Fraction(0), {})

    p3 = run_ws_trace(3, trace_pi3, Fraction(2))
    p4 = run_ws_trace(4, trace_pi4, Fraction(8, 3))
    return p3, p4


def verify_Gprime_pruning_barrier():
    """Verify that G'(Pi_2, c) has a valid NO-WHITE-SLIDING BW-pebbling strictly below 2*c:
    - Visiting at c=4: peak = 7 < 8 = 2*4.
    - Persistent (ending at ({SR}, empty)) at c=6: peak = 11 < 12 = 2*6.
    """
    def run_barrier(c, persistent):
        nodes, ch, sr, idx = build_shifted_blowup(2, 2, c)
        n = len(nodes)
        B = [0] * n
        W = [0] * n
        peak = 0

        def chk():
            nonlocal peak
            for x in range(n):
                assert B[x] in (0, 1) and W[x] in (0, 1) and B[x] + W[x] <= 1
            peak = max(peak, sum(B) + sum(W))

        def place_b(coord):
            x = idx[coord]
            assert B[x] == 0 and W[x] == 0 and all(B[u] + W[u] == 1 for u in ch[x])
            B[x] = 1; chk()

        def slide_b(src_c, dst_c):
            s, d = idx[src_c], idx[dst_c]
            assert B[s] == 1 and B[d] == 0 and W[d] == 0 and s in ch[d]
            assert all(B[u] + W[u] == 1 for u in ch[d])
            B[s] = 0; B[d] = 1; chk()

        def rem_b(coord):
            x = idx[coord]; assert B[x] == 1; B[x] = 0; chk()

        def place_w(coord):
            x = idx[coord]; assert B[x] == 0 and W[x] == 0; W[x] = 1; chk()

        def rem_w(coord):
            x = idx[coord]
            assert W[x] == 1 and all(B[u] + W[u] == 1 for u in ch[x])
            W[x] = 0; chk()

        k = c // 2
        # Pebble (1, 0), ..., (1, k-1) in black using c + k pebbles
        for q in range(c + 1):
            place_b((0, q))
        slide_b((0, 0), (1, 0))
        for j in range(1, k):
            place_b((0, c + j))
            slide_b((0, j), (1, j))
        for q in range(k, c + k):
            rem_b((0, q))
        # Put W on (1, k), ..., (1, c-1), slide (1, 0) -> SR, drop (1, 1)..(1, k-1)
        for j in range(k, c):
            place_w((1, j))
        slide_b((1, 0), ("SR", 0))
        for j in range(1, k):
            rem_b((1, j))
        if not persistent:
            rem_b(("SR", 0))
        # Clean W=(1, k)..(1, c-1) WITHOUT white sliding
        for q in range(k, k + c + 1):
            place_b((0, q))
        rem_w((1, k))
        for j in range(k + 1, c):
            rem_b((0, j - 1))
            place_b((0, j + c))
            rem_w((1, j))
        for q in range(c - 1, 2 * c):
            rem_b((0, q))
        if persistent:
            assert B[sr] == 1 and sum(B) == 1 and sum(W) == 0
        else:
            assert sum(B) == 0 and sum(W) == 0
        return peak

    pk_vis = run_barrier(4, persistent=False)
    pk_per = run_barrier(6, persistent=True)
    assert pk_vis == 7 and pk_per == 11
    return pk_vis, pk_per


def run_suite_5():
    print("=== Suite 5: Exact Small-h BFS & Structural Barrier Witnesses ===")
    checks = [
        (2, 1, 1, True, False), (2, 1, 2, True, True),
        (2, 1, 2, False, False), (2, 1, 3, False, True),
        (2, 2, 3, True, False), (2, 2, 4, True, True),
        (3, 2, 4, True, False), (3, 2, 5, True, True),
        (3, 2, 5, False, False), (3, 2, 6, False, True),
        (3, 3, 7, True, False), (3, 3, 8, True, True),
        (3, 4, 9, True, False), (3, 4, 10, True, True),
        (4, 2, 5, True, False), (4, 2, 6, True, True),
        (4, 2, 6, False, False), (4, 2, 7, False, True),
    ]
    for h, c, cap, slide, exp in checks:
        got, st = discrete_bfs_exact(h, c, cap, allow_slide=slide)
        assert got == exp, f"Mismatch Pi_{h} c={c} cap={cap}/{c} slide={slide}: got {got}, exp {exp}"
        tag = "SAT" if got else "UNSAT"
        mode = "slide" if slide else "no-slide"
        print(f"  Pi_{h} ({mode}) budget {Fraction(cap, c)} (c={c}): {tag} ({st} states) PASS")

    p3, p4 = verify_white_sliding_barriers()
    print(f"  White-sliding barrier witnesses: Pi_3 peak = {p3} (< 5/2), Pi_4 peak = {p4} (< 3) PASS")
    pk_vis, pk_per = verify_Gprime_pruning_barrier()
    print(f"  G'(Pi_2, c) pruning barrier (no white sliding): visiting c=4 peak={pk_vis} < 8, persistent c=6 peak={pk_per} < 12 PASS")
    print("Suite 5: PASS\n")


if __name__ == "__main__":
    saved = run_suite_1()
    run_suite_2()
    run_suite_3()
    run_suite_4(saved)
    run_suite_5()
    print("PASS")
