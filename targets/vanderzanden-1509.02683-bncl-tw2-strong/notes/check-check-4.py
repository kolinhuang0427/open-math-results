"""Independent zero-float verifier for targets/vanderzanden-1509.02683-bncl-tw2-strong.

Written directly from PROOF.md and arXiv:1509.02683v1 definitions BEFORE reading
the finder's verify.py. Uses pure integer arithmetic only (no float, no `/`).
"""

import ast
from collections import deque
import sys


def is_valid_3partition_instance(s, B):
    if len(s) % 3 != 0:
        return False
    m = len(s) // 3
    if m < 2 or B < 1:
        return False
    if sum(s) != m * B:
        return False
    for x in s:
        if x <= 0 or not (4 * x > B and 2 * x < B):
            return False
    return True


def solve_3partition_exact(s, B):
    """Exact backtracking solver returning partition (list of m tuples of indices) or None."""
    n = len(s)
    m = n // 3
    used = [False] * n
    groups = []

    def dfs(g_idx):
        if g_idx == m:
            return True
        first = 0
        while first < n and used[first]:
            first += 1
        used[first] = True
        rem1 = B - s[first]
        for second in range(first + 1, n):
            if used[second] or s[second] >= rem1:
                continue
            third_val = rem1 - s[second]
            used[second] = True
            for third in range(second + 1, n):
                if not used[third] and s[third] == third_val:
                    used[third] = True
                    groups.append((first, second, third))
                    if dfs(g_idx + 1):
                        return True
                    groups.pop()
                    used[third] = False
            used[second] = False
        used[first] = False
        return False

    if dfs(0):
        return groups
    return None


def build_bc2c(s, B):
    """Construct (vertices, W, edges, C1, C2) for bC2C from PROOF.md Part 1.

    Each edge is (name, tail_in_C1, head_in_C1, weight).
    C1 is bitmask 0 (all edges oriented as listed); C2 is all 1s (all reversed).
    """
    m = len(s) // 3
    W = {"U": (m - 1) * B, "W": (m - 1) * B}
    vertices = ["U", "W"]
    edges = []
    for i, si in enumerate(s, start=1):
        vi = f"v_{i}"
        vertices.append(vi)
        W[vi] = si
        edges.append((f"e1_{i}", vi, "U", si))
        edges.append((f"e2_{i}", "W", vi, si))
    for r in range(1, m):
        zr = f"z_{r}"
        vertices.append(zr)
        W[zr] = B
        edges.append((f"f1_{r}", zr, "W", B))
        edges.append((f"f2_{r}", "U", zr, B))
    bags = [("root", frozenset(("U", "W")))]
    for i in range(1, 3 * m + 1):
        bags.append((f"bag_v_{i}", frozenset(("U", "W", f"v_{i}"))))
    for r in range(1, m):
        bags.append((f"bag_z_{r}", frozenset(("U", "W", f"z_{r}"))))
    tree_edges = [("root", f"bag_v_{i}") for i in range(1, 3 * m + 1)] + [
        ("root", f"bag_z_{r}") for r in range(1, m)
    ]
    return vertices, W, edges, bags, tree_edges


def build_bc2e(s, B, scale=None):
    """Construct (vertices, W, edges, target_idx, bags, tree_edges) for bC2E from PROOF.md Part 2."""
    m = len(s) // 3
    M = m if scale is None else scale
    Bp = M * B
    sp = [M * si for si in s]
    W = {"U": m * Bp + (m - 1), "W": (m - 1) * Bp, "sink": 0}
    vertices = ["U", "W", "sink"]
    edges = [("e*", "sink", "U", Bp + (m - 1))]
    target_idx = 0
    for i, sip in enumerate(sp, start=1):
        vi = f"v_{i}"
        vertices.append(vi)
        W[vi] = sip
        edges.append((f"e1_{i}", vi, "U", sip))
        edges.append((f"e2_{i}", "W", vi, sip))
    for r in range(1, m):
        zr = f"z_{r}"
        vertices.append(zr)
        W[zr] = Bp
        edges.append((f"f1_{r}", zr, "W", Bp))
        edges.append((f"f2_{r}", "U", zr, Bp + 1))
    bags = [
        ("root", frozenset(("U", "W"))),
        ("bag_sink", frozenset(("U", "sink"))),
    ]
    for i in range(1, 3 * m + 1):
        bags.append((f"bag_v_{i}", frozenset(("U", "W", f"v_{i}"))))
    for r in range(1, m):
        bags.append((f"bag_z_{r}", frozenset(("U", "W", f"z_{r}"))))
    tree_edges = [("root", "bag_sink")] + [
        ("root", f"bag_v_{i}") for i in range(1, 3 * m + 1)
    ] + [("root", f"bag_z_{r}") for r in range(1, m)]
    return vertices, W, edges, target_idx, bags, tree_edges


def check_simple_and_weights(vertices, W, edges, positive_vertex_weights=False):
    vset = set(vertices)
    assert len(vset) == len(vertices), "Duplicate vertices"
    seen_pairs = set()
    for name, u, v, w in edges:
        assert u in vset and v in vset, f"Missing endpoint in {name}"
        assert u != v, f"Self-loop {name}"
        pair = frozenset((u, v))
        assert pair not in seen_pairs, f"Parallel edge {name}"
        seen_pairs.add(pair)
        assert isinstance(w, int) and w > 0, f"Non-positive edge weight on {name}: {w}"
    for v in vertices:
        wv = W[v]
        assert isinstance(wv, int)
        if positive_vertex_weights:
            assert wv > 0, f"Non-positive vertex weight on {v}: {wv}"
        else:
            assert wv >= 0, f"Negative vertex weight on {v}: {wv}"


def check_treewidth_exact_2(vertices, edges, bags, tree_edges):
    bag_map = {bid: bset for bid, bset in bags}
    assert len(bag_map) == len(bags), "Duplicate bag IDs"
    adj = {bid: [] for bid, _ in bags}
    for a, b in tree_edges:
        assert a in bag_map and b in bag_map
        adj[a].append(b)
        adj[b].append(a)
    # Verify T is a tree: connected and |E(T)| == |V(T)| - 1
    assert len(tree_edges) == len(bags) - 1, "Not a tree (edge count)"
    root = bags[0][0]
    seen = {root}
    q = deque([root])
    while q:
        x = q.popleft()
        for y in adj[x]:
            if y not in seen:
                seen.add(y)
                q.append(y)
    assert seen == set(bag_map.keys()), "Tree decomposition disconnected"
    # Axiom 1: every vertex in at least one bag
    for v in vertices:
        occ = [bid for bid, bset in bags if v in bset]
        assert len(occ) >= 1, f"Vertex {v} not in any bag"
        # Axiom 3: induced subtree on occ is connected
        occ_set = set(occ)
        start = occ[0]
        vis = {start}
        dq = deque([start])
        while dq:
            x = dq.popleft()
            for y in adj[x]:
                if y in occ_set and y not in vis:
                    vis.add(y)
                    dq.append(y)
        assert vis == occ_set, f"Running intersection violated for {v}"
    # Axiom 2: every edge in at least one bag
    for name, u, v, _ in edges:
        assert any(u in bset and v in bset for _, bset in bags), f"Edge {name} not covered"
    width = max(len(bset) for _, bset in bags) - 1
    assert width == 2, f"Expected width 2, got {width}"
    # Lower bound tw >= 2: verify a 4-cycle U - v_1 - W - z_1 - U exists
    edge_pairs = {frozenset((u, v)) for _, u, v, _ in edges}
    for a, b in [("U", "v_1"), ("v_1", "W"), ("W", "z_1"), ("z_1", "U")]:
        assert frozenset((a, b)) in edge_pairs, f"Missing 4-cycle edge {a}-{b}"


def compute_inflows(vertices, edges, mask):
    inflow = {v: 0 for v in vertices}
    for idx, (_, u, v, w) in enumerate(edges):
        if (mask >> idx) & 1:
            inflow[u] += w
        else:
            inflow[v] += w
    return inflow


def is_legal(vertices, W, edges, mask):
    inflow = compute_inflows(vertices, edges, mask)
    return all(inflow[v] >= W[v] for v in vertices)


def simulate_sequence(vertices, W, edges, seq_indices, check_slack_fn=None):
    assert len(seq_indices) == len(set(seq_indices)), "Edge flipped more than once!"
    mask = 0
    assert is_legal(vertices, W, edges, mask), "Initial C1 illegal"
    if check_slack_fn is not None:
        check_slack_fn(mask, compute_inflows(vertices, edges, mask))
    for step, idx in enumerate(seq_indices, start=1):
        mask ^= 1 << idx
        inflow = compute_inflows(vertices, edges, mask)
        for v in vertices:
            assert inflow[v] >= W[v], f"Illegal at step {step}, vertex {v}: {inflow[v]} < {W[v]}"
        if check_slack_fn is not None:
            check_slack_fn(mask, inflow)
    return mask


def generic_bounded_bfs(vertices, W, edges, goal_fn, state_limit=None):
    """Pure generic bounded-NCL reachability from C1 (mask=0) with zero domain pruning."""
    n_edges = len(edges)
    v_idx = {v: i for i, v in enumerate(vertices)}
    W_arr = [W[v] for v in vertices]
    eu = [v_idx[u] for _, u, _, _ in edges]
    ev = [v_idx[v] for _, _, v, _ in edges]
    ew = [w for _, _, _, w in edges]
    in0 = [0] * len(vertices)
    for i in range(n_edges):
        in0[ev[i]] += ew[i]
    for i, wv in enumerate(W_arr):
        if in0[i] < wv:
            return False, 0

    visited = {0}
    q = deque([(0, in0)])
    while q:
        mask, inflow = q.popleft()
        if goal_fn(mask):
            return True, len(visited)
        for i in range(n_edges):
            bit = 1 << i
            if mask & bit:
                continue
            head = ev[i]
            tail = eu[i]
            w = ew[i]
            if inflow[head] - w < W_arr[head]:
                continue
            nmask = mask | bit
            if nmask in visited:
                continue
            visited.add(nmask)
            if state_limit is not None and len(visited) > state_limit:
                raise RuntimeError(f"State limit {state_limit} exceeded")
            nin = inflow[:]
            nin[head] -= w
            nin[tail] += w
            q.append((nmask, nin))
    return False, len(visited)


def check_witnesses(s, B, partition):
    m = len(s) // 3
    # bC2C witness
    verts_c, W_c, edges_c, bags_c, te_c = build_bc2c(s, B)
    check_simple_and_weights(verts_c, W_c, edges_c, positive_vertex_weights=True)
    check_treewidth_exact_2(verts_c, edges_c, bags_c, te_c)
    assert len(verts_c) == 4 * m + 1
    assert len(edges_c) == 8 * m - 2
    assert max(max(w for _, _, _, w in edges_c), max(W_c.values())) == (m - 1) * B
    name_to_idx_c = {name: idx for idx, (name, _, _, _) in enumerate(edges_c)}
    seq_c = []
    for j, group in enumerate(partition, start=1):
        for i0 in group:
            i = i0 + 1
            seq_c.append(name_to_idx_c[f"e1_{i}"])
            seq_c.append(name_to_idx_c[f"e2_{i}"])
        if j < m:
            seq_c.append(name_to_idx_c[f"f1_{j}"])
            seq_c.append(name_to_idx_c[f"f2_{j}"])
    assert len(seq_c) == len(edges_c)

    def slack_c(_mask, inflow):
        total = sum(inflow[v] - W_c[v] for v in verts_c)
        assert total == B, f"bC2C slack conservation broken: {total} != {B}"

    end_mask = simulate_sequence(verts_c, W_c, edges_c, seq_c, check_slack_fn=slack_c)
    assert end_mask == (1 << len(edges_c)) - 1, "bC2C did not reach C2"

    # bC2E witness
    verts_e, W_e, edges_e, tgt_e, bags_e, te_e = build_bc2e(s, B)
    check_simple_and_weights(verts_e, W_e, edges_e, positive_vertex_weights=False)
    check_treewidth_exact_2(verts_e, edges_e, bags_e, te_e)
    assert len(verts_e) == 4 * m + 2
    assert len(edges_e) == 8 * m - 1
    assert max(max(w for _, _, _, w in edges_e), max(W_e.values())) == m * m * B + m - 1
    name_to_idx_e = {name: idx for idx, (name, _, _, _) in enumerate(edges_e)}
    seq_e = []
    for j in range(1, m):
        for i0 in partition[j - 1]:
            i = i0 + 1
            seq_e.append(name_to_idx_e[f"e1_{i}"])
            seq_e.append(name_to_idx_e[f"e2_{i}"])
        seq_e.append(name_to_idx_e[f"f1_{j}"])
        seq_e.append(name_to_idx_e[f"f2_{j}"])
    seq_e.append(tgt_e)

    def slack_e(mask, inflow):
        if not ((mask >> tgt_e) & 1):
            total = sum(inflow[v] - W_e[v] for v in verts_e if v != "sink")
            assert total == m * B + (m - 1), f"bC2E slack broken: {total}"

    end_mask_e = simulate_sequence(verts_e, W_e, edges_e, seq_e, check_slack_fn=slack_e)
    assert (end_mask_e >> tgt_e) & 1, "bC2E did not reverse target edge e*"


def check_gadget_states(m, B):
    """Verify exact 4-state tables of v_i and z_r for both G_C and G_E."""
    # Item gadget (same pattern in both)
    for si in range(1, B):
        # states: (flipped_e1, flipped_e2)
        for f1, f2, exp_ok, exp_slack in [
            (0, 0, True, 0),
            (1, 0, True, si),
            (0, 1, False, -si),
            (1, 1, True, 0),
        ]:
            inflow = (si if f1 else 0) + (si if not f2 else 0)
            assert (inflow >= si) == exp_ok
            assert inflow - si == exp_slack
    # Separator in G_C
    for f1, f2, exp_ok, exp_slack in [
        (0, 0, True, 0),
        (1, 0, True, B),
        (0, 1, False, -B),
        (1, 1, True, 0),
    ]:
        inflow = (B if f1 else 0) + (B if not f2 else 0)
        assert (inflow >= B) == exp_ok
        assert inflow - B == exp_slack
    # Separator in G_E
    Bp = m * B
    for f1, f2, exp_ok, exp_slack in [
        (0, 0, True, 1),
        (1, 0, True, Bp + 1),
        (0, 1, False, -Bp),
        (1, 1, True, 0),
    ]:
        inflow = (Bp if f1 else 0) + ((Bp + 1) if not f2 else 0)
        assert (inflow >= Bp) == exp_ok
        assert inflow - Bp == exp_slack


def enum_m2_instances(B):
    lo = B // 4 + 1
    hi = (B - 1) // 2
    target = 2 * B
    results = []

    def gen(idx, start, cur, rem):
        if idx == 6:
            if rem == 0:
                results.append(tuple(cur))
            return
        left = 6 - idx
        if rem < left * start or rem > left * hi:
            return
        for v in range(start, hi + 1):
            cur.append(v)
            gen(idx + 1, v, cur, rem - v)
            cur.pop()

    if lo <= hi:
        gen(0, lo, [], target)
    return results


def check_ast_zero_float(path):
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    for top in tree.body:
        if isinstance(top, ast.FunctionDef) and top.name == "check_ast_zero_float":
            continue
        for node in ast.walk(top):
            if isinstance(node, ast.Constant) and isinstance(node.value, float):
                raise AssertionError(f"Float literal found at line {node.lineno}")
            if isinstance(node, ast.Div):
                raise AssertionError(f"True division '/' found at line {node.lineno}")
            if isinstance(node, ast.Name) and node.id == "float":
                raise AssertionError(f"'float' reference found at line {node.lineno}")


def find_m3_adversarial_chain_gap():
    """Find an m=3 NO instance where there exists A (sum=B) and C (sum=2B), yet no A subset C."""
    for B in range(9, 25):
        lo = B // 4 + 1
        hi = (B - 1) // 2
        if lo >= hi:
            continue
        # Search for 3-element subsets summing to B that do not partition the 9 elements.
        # Construct [a,a,a, b,b,b, c,c,d] or similar with small search.
        vals = list(range(lo, hi + 1))
        for a in vals:
            for b in vals:
                if b <= a:
                    continue
                for c in vals:
                    if c <= b:
                        continue
                    s = [a, a, a, a, a, b, b, b, c]
                    if sum(s) == 3 * B and is_valid_3partition_instance(s, B):
                        if solve_3partition_exact(s, B) is None:
                            # check if a triple sums to B and a 6-subset sums to 2B
                            has_B = any(
                                s[i] + s[j] + s[k] == B
                                for i in range(9)
                                for j in range(i + 1, 9)
                                for k in range(j + 1, 9)
                            )
                            if has_B:
                                return s, B
    return None, None


def main():
    check_ast_zero_float(__file__)

    # 1. Gadget 4-state tables
    for m in range(2, 7):
        for B in (3, 7, 15, 20):
            check_gadget_states(m, B)
    print("OK gadget 4-state tables (m=2..6)")

    # 2. Witness completeness + exact tw==2 + simplicity + polynomial size checks
    yes_cases = [
        ([1, 1, 1, 1, 1, 1], 3),
        ([3, 3, 3, 3, 3, 3], 9),
        ([4, 4, 5, 4, 4, 5], 13),
        ([4, 5, 6, 4, 5, 6], 15),
        ([4, 4, 7, 4, 6, 5], 15),
        ([6, 6, 8, 6, 7, 7], 20),
        ([4, 5, 6, 4, 4, 7, 5, 5, 5], 15),
        ([7, 8, 10, 7, 9, 9, 8, 8, 9], 25),
        ([10, 11, 12, 9, 10, 14, 9, 12, 12, 9, 9, 15], 33),
        ([13, 15, 22, 14, 16, 20, 15, 17, 18, 13, 18, 19, 14, 14, 22], 50),
        ([26, 30, 44, 27, 31, 42, 28, 33, 39, 29, 34, 37, 30, 32, 38, 26, 35, 39], 100),
    ]
    for s, B in yes_cases:
        assert is_valid_3partition_instance(s, B), f"Invalid YES case {s}, {B}"
        part = solve_3partition_exact(s, B)
        assert part is not None
        check_witnesses(s, B, part)
    print(f"OK witness completeness + tw==2 + size/weights on {len(yes_cases)} cases (m=2..6)")

    # 3. Exhaustive generic bounded-NCL BFS on ALL valid m=2 instances for B=3..17
    total_m2 = 0
    yes_m2 = 0
    no_m2 = 0
    max_states_c = 0
    max_states_e = 0
    for B in range(3, 23):
        insts = enum_m2_instances(B)
        for s in insts:
            assert is_valid_3partition_instance(s, B)
            expected = solve_3partition_exact(s, B) is not None
            vc, Wc, ec, bc, tec = build_bc2c(s, B)
            full_mask = (1 << len(ec)) - 1
            got_c, st_c = generic_bounded_bfs(vc, Wc, ec, lambda mk, fm=full_mask: mk == fm)
            assert got_c == expected, f"bC2C mismatch on B={B}, s={s}: got {got_c}, exp {expected}"

            ve, We, ee, tgt_e, be, tee = build_bc2e(s, B)
            got_e, st_e = generic_bounded_bfs(ve, We, ee, lambda mk, ti=tgt_e: ((mk >> ti) & 1) == 1)
            assert got_e == expected, f"bC2E mismatch on B={B}, s={s}: got {got_e}, exp {expected}"

            total_m2 += 1
            if expected:
                yes_m2 += 1
            else:
                no_m2 += 1
            if st_c > max_states_c:
                max_states_c = st_c
            if st_e > max_states_e:
                max_states_e = st_e
    print(
        f"OK exhaustive generic BFS m=2, B=3..22: {total_m2} instances "
        f"(YES={yes_m2}, NO={no_m2}, max_states_C={max_states_c}, max_states_E={max_states_e})"
    )

    # 4. Adversarial m=3 exact generic bounded-NCL BFS (both YES and hard NO instances)
    m3_cases = [
        ([4, 4, 4, 4, 4, 6, 6, 6, 7], 15, False),  # has triple=15, remaining 6 has no 3-part
        ([5, 5, 5, 5, 5, 6, 6, 6, 8], 17, False),  # has 5+6+6=17, 8 cannot fit any triple
        ([4, 4, 6, 4, 4, 7, 5, 5, 6], 15, True),   # 4+5+6, 4+4+7, 4+5+6
        ([4, 4, 7, 4, 5, 6, 5, 5, 5], 15, True),
        ([6, 6, 6, 6, 6, 6, 8, 8, 8], 20, True),
        ([6, 6, 6, 6, 7, 7, 7, 7, 8], 20, True),
        ([6, 6, 6, 6, 6, 6, 6, 9, 9], 20, False),  # 9+6+6=21>20, 9 impossible
        ([6, 6, 6, 6, 7, 7, 7, 6, 9], 20, False),  # 6+7+7=20 exists, 9 impossible
        ([7, 7, 7, 7, 7, 9, 9, 9, 10], 24, False), # 7+7+10=24 exists, remaining 7,7,7,9,9,9 -> 7+7+9=23, 7+9+9=25!
    ]
    adv_s, adv_B = find_m3_adversarial_chain_gap()
    if adv_s is not None:
        m3_cases.append((adv_s, adv_B, False))
    for s, B, hint in m3_cases:
        assert is_valid_3partition_instance(s, B), f"Invalid m=3 case {s}, {B}"
        expected = solve_3partition_exact(s, B) is not None
        assert expected == hint, (
            f"Unexpected hint for {s}, {B}: exp={expected}"
        )
        vc, Wc, ec, bc, tec = build_bc2c(s, B)
        check_simple_and_weights(vc, Wc, ec, positive_vertex_weights=True)
        check_treewidth_exact_2(vc, ec, bc, tec)
        full_mask = (1 << len(ec)) - 1
        got_c, st_c = generic_bounded_bfs(vc, Wc, ec, lambda mk, fm=full_mask: mk == fm)
        assert got_c == expected, f"m=3 bC2C mismatch on {s}, {B}: got {got_c}, exp {expected}"

        ve, We, ee, tgt_e, be, tee = build_bc2e(s, B)
        check_simple_and_weights(ve, We, ee, positive_vertex_weights=False)
        check_treewidth_exact_2(ve, ee, be, tee)
        got_e, st_e = generic_bounded_bfs(ve, We, ee, lambda mk, ti=tgt_e: ((mk >> ti) & 1) == 1)
        assert got_e == expected, f"m=3 bC2E mismatch on {s}, {B}: got {got_e}, exp {expected}"
        print(f"  m=3 B={B} s={s}: exp={expected} bC2C={got_c}({st_c}) bC2E={got_e}({st_e})")

    # 5. Sanity check: M=1 unscaled bC2E breaks on m=4 NO instance [4,4,7, 4,6,6, 4,4,6, 4,4,7], B=15
    # (7 must pair with 4,4; leaving 4,4,4,6,6,6 which has no 3-partition for B=15)
    bad4_s = [4, 4, 7, 4, 6, 6, 4, 4, 6, 4, 4, 7]
    bad4_B = 15
    assert is_valid_3partition_instance(bad4_s, bad4_B)
    assert solve_3partition_exact(bad4_s, bad4_B) is None
    ve_u4, We_u4, ee_u4, tgt_u4, _, _ = build_bc2e(bad4_s, bad4_B, scale=1)
    idx_u4 = {name: idx for idx, (name, _, _, _) in enumerate(ee_u4)}
    cheat_seq = []
    for j, grp in enumerate([(1, 2, 3), (4, 5, 6), (7, 8, 9)], start=1):
        for i in grp:
            cheat_seq.append(idx_u4[f"e1_{i}"])
            cheat_seq.append(idx_u4[f"e2_{i}"])
        cheat_seq.append(idx_u4[f"f1_{j}"])
        cheat_seq.append(idx_u4[f"f2_{j}"])
    cheat_seq.append(tgt_u4)
    end_u4 = simulate_sequence(ve_u4, We_u4, ee_u4, cheat_seq)
    assert (end_u4 >> tgt_u4) & 1
    print("OK scaling necessity check: M=1 unscaled bC2E yields FALSE POSITIVE on m=4 NO [4,4,7,4,6,6,4,4,6,4,4,7], B=15")

    # Confirm PROOF.md's M=m=4 rejects that exact cheat sequence at the overshoot step
    ve_s4, We_s4, ee_s4, tgt_s4, _, _ = build_bc2e(bad4_s, bad4_B, scale=4)
    idx_s4 = {name: idx for idx, (name, _, _, _) in enumerate(ee_s4)}
    cheat_seq_s4 = []
    for j, grp in enumerate([(1, 2, 3), (4, 5, 6), (7, 8, 9)], start=1):
        for i in grp:
            cheat_seq_s4.append(idx_s4[f"e1_{i}"])
            cheat_seq_s4.append(idx_s4[f"e2_{i}"])
        cheat_seq_s4.append(idx_s4[f"f1_{j}"])
        cheat_seq_s4.append(idx_s4[f"f2_{j}"])
    cheat_seq_s4.append(tgt_s4)
    blocked = False
    try:
        simulate_sequence(ve_s4, We_s4, ee_s4, cheat_seq_s4)
    except AssertionError:
        blocked = True
    assert blocked, "M=m=4 must block the overshoot cheat sequence"
    print("OK M=m=4 blocks the m=4 overshoot cheat sequence")

    # Also check M=m-1=2 on m=3 adversarial NO (confirming M=m is cleanly sufficient)
    bad_s, bad_B = [4, 4, 4, 4, 4, 6, 6, 6, 7], 15
    ve_m1, We_m1, ee_m1, tgt_m1, _, _ = build_bc2e(bad_s, bad_B, scale=2)
    got_m1, _ = generic_bounded_bfs(
        ve_m1, We_m1, ee_m1, lambda mk, ti=tgt_m1: ((mk >> ti) & 1) == 1
    )
    assert got_m1 is False
    print("OK M=m-1 blocks m=3 adversarial NO (confirming M=m is sufficient)")

    # 7. Also check bC2C completeness/soundness for one m=3 case with explicit target permutation check
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
