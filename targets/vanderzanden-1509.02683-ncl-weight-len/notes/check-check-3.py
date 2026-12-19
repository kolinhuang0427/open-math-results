"""Independent zero-float verifier for targets/vanderzanden-1509.02683-ncl-weight-len/PROOF.md.

Written strictly from primary source (arXiv:1509.02683v1) and PROOF.md definitions
before reading verify.py. Uses only Python stdlib int arithmetic (zero floats).
"""

from collections import deque
from itertools import combinations


def c2(k: int) -> int:
    assert k >= 0
    return (k * (k - 1)) // 2


def build_c2e_instance(n: int, edges: list[tuple[int, int]], k: int):
    """Build (vertices, min_inflow, edge_list, weights, c1, target_idx, l_bound)."""
    assert k >= 3
    norm_edges = []
    seen = set()
    for u, v in edges:
        assert 0 <= u < n and 0 <= v < n and u != v
        e = (u, v) if u < v else (v, u)
        assert e not in seen, f"duplicate edge {e}"
        seen.add(e)
        norm_edges.append(e)
    m = len(norm_edges)

    vertices: list[str] = ["sink", "T"]
    min_inflow: dict[str, int] = {"sink": 0, "T": k * (k - 1)}
    for v in range(n):
        name = f"v_{v}"
        vertices.append(name)
        min_inflow[name] = k - 1
    for i in range(m):
        name = f"ve_{i}"
        vertices.append(name)
        min_inflow[name] = 2
    vertices.append("S")
    min_inflow["S"] = 0

    edge_list: list[tuple[str, str]] = []
    weights: list[int] = []
    c1: list[int] = []  # 0 means u -> v as stored in edge_list, 1 means v -> u

    # Target edge e^* = (sink -> T)
    edge_list.append(("sink", "T"))
    weights.append(k * (k - 1))
    c1.append(0)
    target_idx = 0

    # (T -> v) of weight k - 1
    for v in range(n):
        edge_list.append(("T", f"v_{v}"))
        weights.append(k - 1)
        c1.append(0)

    # (u -> v_e), (v -> v_e) of weight 1
    for i, (u, v) in enumerate(norm_edges):
        edge_list.append((f"v_{u}", f"ve_{i}"))
        weights.append(1)
        c1.append(0)
        edge_list.append((f"v_{v}", f"ve_{i}"))
        weights.append(1)
        c1.append(0)

    # (v_e -> S) of weight 2
    for i in range(m):
        edge_list.append((f"ve_{i}", "S"))
        weights.append(2)
        c1.append(0)

    l_bound = 1 + k + k * (k - 1) + c2(k)
    assert 2 * l_bound == 3 * k * k - k + 2
    assert len(vertices) == 3 + n + m
    assert len(edge_list) == 1 + n + 3 * m
    check_simple_and_weights(vertices, min_inflow, edge_list, weights, k)
    return vertices, min_inflow, edge_list, weights, c1, target_idx, l_bound, norm_edges


def build_c2c_instance(n: int, edges: list[tuple[int, int]], k: int):
    """Build (vertices, min_inflow, edge_list, weights, c1, c2_cfg, l_prime, norm_edges)."""
    assert k >= 3
    m_val = c2(k)
    assert 2 * m_val == k * (k - 1)
    norm_edges = []
    seen = set()
    for u, v in edges:
        assert 0 <= u < n and 0 <= v < n and u != v
        e = (u, v) if u < v else (v, u)
        assert e not in seen
        seen.add(e)
        norm_edges.append(e)
    m = len(norm_edges)

    vertices: list[str] = ["LA", "LT", "LB", "LE", "T"]
    min_inflow: dict[str, int] = {
        "LA": 2 * m_val,
        "LT": 2 * m_val,
        "LB": 2 * m_val,
        "LE": m_val,
        "T": 2 * m_val,
    }
    for v in range(n):
        name = f"v_{v}"
        vertices.append(name)
        min_inflow[name] = k - 1
    for i in range(m):
        name = f"ve_{i}"
        vertices.append(name)
        min_inflow[name] = 2
    vertices.append("S")
    min_inflow["S"] = 0

    edge_list: list[tuple[str, str]] = []
    weights: list[int] = []
    c1: list[int] = []
    c2_cfg: list[int] = []

    # L = (LA -> T)
    edge_list.append(("LA", "T"))
    weights.append(2 * m_val)
    c1.append(0)
    c2_cfg.append(0)

    # H_0 edges
    for v in range(n):
        edge_list.append(("T", f"v_{v}"))
        weights.append(k - 1)
        c1.append(0)
        c2_cfg.append(0)
    for i, (u, v) in enumerate(norm_edges):
        edge_list.append((f"v_{u}", f"ve_{i}"))
        weights.append(1)
        c1.append(0)
        c2_cfg.append(0)
        edge_list.append((f"v_{v}", f"ve_{i}"))
        weights.append(1)
        c1.append(0)
        c2_cfg.append(0)
    for i in range(m):
        edge_list.append((f"ve_{i}", "S"))
        weights.append(2)
        c1.append(0)
        c2_cfg.append(0)

    # Latch edges Lambda = {e1, e2, a, e3, e4}
    latch = [
        ("LA", "LT", 2 * m_val),  # e1
        ("LB", "LA", 2 * m_val),  # e2
        ("LT", "LB", m_val),      # a
        ("LT", "LE", m_val),      # e3
        ("LE", "LB", m_val),      # e4
    ]
    for u, v, w in latch:
        edge_list.append((u, v))
        weights.append(w)
        c1.append(0)
        c2_cfg.append(1)

    l_bound = 1 + k + k * (k - 1) + m_val
    l_prime = 2 * l_bound + 5
    assert l_prime == 3 * k * k - k + 7
    assert len(vertices) == 6 + n + m
    assert len(edge_list) == 6 + n + 3 * m
    check_simple_and_weights(vertices, min_inflow, edge_list, weights, k)
    return vertices, min_inflow, edge_list, weights, c1, c2_cfg, l_prime, norm_edges


def check_simple_and_weights(vertices, min_inflow, edge_list, weights, k):
    assert len(vertices) == len(set(vertices))
    vset = set(vertices)
    assert set(min_inflow.keys()) == vset
    seen_e = set()
    for (u, v), w in zip(edge_list, weights):
        assert u in vset and v in vset and u != v
        e = (u, v) if u < v else (v, u)
        assert e not in seen_e, f"parallel edge {e}"
        seen_e.add(e)
        assert isinstance(w, int) and w > 0
    for v, req in min_inflow.items():
        assert isinstance(req, int) and req >= 0
    wmax_e = max(weights)
    wmax_v = max(min_inflow.values())
    assert wmax_e == k * (k - 1), f"wmax_e={wmax_e}"
    assert wmax_v == k * (k - 1), f"wmax_v={wmax_v}"


def compute_inflows(vertices, edge_list, weights, cfg):
    inflow = {v: 0 for v in vertices}
    for (u, v), w, d in zip(edge_list, weights, cfg):
        head = v if d == 0 else u
        inflow[head] += w
    return inflow


def is_legal(vertices, min_inflow, edge_list, weights, cfg) -> bool:
    inflow = compute_inflows(vertices, edge_list, weights, cfg)
    return all(inflow[v] >= min_inflow[v] for v in vertices)


def simulate_moves(vertices, min_inflow, edge_list, weights, start_cfg, seq, bounded=False):
    assert is_legal(vertices, min_inflow, edge_list, weights, start_cfg)
    cfg = list(start_cfg)
    inflow = compute_inflows(vertices, edge_list, weights, cfg)
    flipped = set()
    for step, idx in enumerate(seq):
        if bounded:
            assert idx not in flipped, f"edge {idx} flipped twice at step {step}"
            flipped.add(idx)
        u, v = edge_list[idx]
        w = weights[idx]
        if cfg[idx] == 0:
            # u -> v becomes v -> u
            inflow[v] -= w
            inflow[u] += w
            cfg[idx] = 1
            assert inflow[v] >= min_inflow[v], f"step {step} violated {v}: {inflow[v]} < {min_inflow[v]}"
        else:
            inflow[u] -= w
            inflow[v] += w
            cfg[idx] = 0
            assert inflow[u] >= min_inflow[u], f"step {step} violated {u}: {inflow[u]} < {min_inflow[u]}"
    # Double-check full recomputation
    assert compute_inflows(vertices, edge_list, weights, cfg) == inflow
    return cfg


def build_edge_index(edge_list):
    idx = {}
    for i, (u, v) in enumerate(edge_list):
        idx[(u, v)] = i
        idx[(v, u)] = i
    return idx


def clique_sequence_c2e(edge_list, norm_edges, clique_verts):
    kset = set(clique_verts)
    eidx = build_edge_index(edge_list)
    k_edges = [(i, u, v) for i, (u, v) in enumerate(norm_edges) if u in kset and v in kset]
    assert len(k_edges) == c2(len(clique_verts))
    seq = []
    # Phase 1: (v_e -> S)
    for i, _, _ in k_edges:
        seq.append(eidx[(f"ve_{i}", "S")])
    # Phase 2: (u -> v_e), (v -> v_e)
    for i, u, v in k_edges:
        seq.append(eidx[(f"v_{u}", f"ve_{i}")])
        seq.append(eidx[(f"v_{v}", f"ve_{i}")])
    # Phase 3: (T -> v)
    for u in clique_verts:
        seq.append(eidx[("T", f"v_{u}")])
    # Phase 4: e^* = (sink -> T)
    seq.append(eidx[("sink", "T")])
    return seq


def check_latch_exhaustive(k_values):
    """For each k, enumerate all 2^6 orientations of (L, e1, e2, a, e3, e4) on {LA, LT, LB, LE}."""
    for k in k_values:
        m_val = c2(k)
        verts = ["LA", "LT", "LB", "LE"]
        req = {"LA": 2 * m_val, "LT": 2 * m_val, "LB": 2 * m_val, "LE": m_val}
        edges = [
            ("LA", "T"),   # idx 0 = L (external)
            ("LA", "LT"),  # idx 1 = e1
            ("LB", "LA"),  # idx 2 = e2
            ("LT", "LB"),  # idx 3 = a
            ("LT", "LE"),  # idx 4 = e3
            ("LE", "LB"),  # idx 5 = e4
        ]
        wts = [2 * m_val, 2 * m_val, 2 * m_val, m_val, m_val, m_val]
        legal_states = set()
        for mask in range(1 << 6):
            inflow = {v: 0 for v in verts}
            for i, ((u, v), w) in enumerate(zip(edges, wts)):
                head = v if ((mask >> i) & 1) == 0 else u
                if head in inflow:
                    inflow[head] += w
            if all(inflow[v] >= req[v] for v in verts):
                legal_states.add(mask)

        c1_mask = 0b000000
        c2_mask = 0b111110  # bits 1..5 flipped, bit 0 (L) still 0
        assert c1_mask in legal_states
        assert c2_mask in legal_states

        # Check all single flips from c1_mask and c2_mask
        for base in (c1_mask, c2_mask):
            neighbors = [base ^ (1 << i) for i in range(6) if (base ^ (1 << i)) in legal_states]
            assert neighbors == [base ^ 1], f"k={k}, base={bin(base)}, neighbors={neighbors}"

        # Exact BFS from c1_mask to c2_mask allowing L flips
        dist = {c1_mask: 0}
        q = deque([c1_mask])
        while q:
            cur = q.popleft()
            for i in range(6):
                nxt = cur ^ (1 << i)
                if nxt in legal_states and nxt not in dist:
                    dist[nxt] = dist[cur] + 1
                    q.append(nxt)
        assert dist[c2_mask] == 7, f"k={k}, shortest latch toggle={dist[c2_mask]}"

        # Check explicit 5-move order (L already flipped to 1): e2(2), a(3), e4(5), e3(4), e1(1)
        cur = c1_mask ^ 1
        assert cur in legal_states
        for bit in (2, 3, 5, 4, 1):
            cur ^= 1 << bit
            assert cur in legal_states, f"k={k}, failed at bit {bit}"
        assert cur == (c2_mask ^ 1)
        assert (cur ^ 1) == c2_mask
        print(f"  latch k={k}: M={m_val}, legal={len(legal_states)}/64, locked=YES, min_toggle=7")


def check_completeness():
    # (label, n, edges, k, clique)
    cases = [
        ("K3", 3, [(0, 1), (1, 2), (0, 2)], 3, [0, 1, 2]),
        ("K4-e+iso (k=3)", 5, [(0, 1), (1, 2), (0, 2), (0, 3), (1, 3)], 3, [0, 1, 2]),
        ("K4 (k=4)", 4, list(combinations(range(4), 2)), 4, [0, 1, 2, 3]),
        ("K5-e (k=4)", 5, [e for e in combinations(range(5), 2) if e != (0, 4)], 4, [0, 1, 2, 3]),
        ("K5 (k=5)", 5, list(combinations(range(5), 2)), 5, [0, 1, 2, 3, 4]),
        ("K6 (k=6)", 6, list(combinations(range(6), 2)), 6, [0, 1, 2, 3, 4, 5]),
    ]
    for label, n, edges, k, clique in cases:
        # C2E & bC2E
        verts, req, elist, wts, c1, tidx, l_bound, norm_edges = build_c2e_instance(n, edges, k)
        seq = clique_sequence_c2e(elist, norm_edges, clique)
        assert len(seq) == l_bound
        end_cfg = simulate_moves(verts, req, elist, wts, c1, seq, bounded=True)
        assert end_cfg[tidx] == 1

        # C2C
        v2, r2, e2, w2, c1_2, c2_2, l_prime, norm2 = build_c2c_instance(n, edges, k)
        eidx2 = build_edge_index(e2)
        kset = set(clique)
        k_edges = [(i, u, v) for i, (u, v) in enumerate(norm2) if u in kset and v in kset]
        sigma = []
        for i, _, _ in k_edges:
            sigma.append(eidx2[(f"ve_{i}", "S")])
        for i, u, v in k_edges:
            sigma.append(eidx2[(f"v_{u}", f"ve_{i}")])
            sigma.append(eidx2[(f"v_{v}", f"ve_{i}")])
        for u in clique:
            sigma.append(eidx2[("T", f"v_{u}")])
        sigma.append(eidx2[("LA", "T")])  # L
        assert len(sigma) == l_bound
        latch_seq = [
            eidx2[("LB", "LA")],  # e2
            eidx2[("LT", "LB")],  # a
            eidx2[("LE", "LB")],  # e4
            eidx2[("LT", "LE")],  # e3
            eidx2[("LA", "LT")],  # e1
        ]
        full_seq = sigma + latch_seq + list(reversed(sigma))
        assert len(full_seq) == l_prime
        end_c2c = simulate_moves(v2, r2, e2, w2, c1_2, full_seq, bounded=False)
        assert end_c2c == c2_2
        print(f"  completeness {label} (k={k}): C2E/bC2E len={l_bound}, C2C len={l_prime} PASS")


def check_all_orientations_within_l(n, edges, k, expected_yes: bool, label: str):
    """Brute-force ALL legal configurations C^* with e^* reversed and d_H(C1, C^*) <= l.

    Uses exact recursive enumeration over flipped edge subsets of size <= l (no lemma pruning),
    skipping only subsets whose total size > l or enumerating all 2^|E| when |E| <= 20.
    """
    verts, req, elist, wts, c1, tidx, l_bound, _ = build_c2e_instance(n, edges, k)
    assert is_legal(verts, req, elist, wts, c1)
    ne = len(elist)
    v2i = {v: i for i, v in enumerate(verts)}
    req_arr = [req[v] for v in verts]
    e_u = [v2i[u] for u, _ in elist]
    e_v = [v2i[v] for _, v in elist]

    # Precompute bitmask of candidate legal C^*
    other_edges = [i for i in range(ne) if i != tidx]
    found = 0
    if ne <= 20:
        for mask in range(1 << ne):
            if ((mask >> tidx) & 1) == 0:
                continue
            if mask.bit_count() > l_bound:
                continue
            inflow = [0] * len(verts)
            for i in range(ne):
                head = e_v[i] if ((mask >> i) & 1) == 0 else e_u[i]
                inflow[head] += wts[i]
            if all(inflow[j] >= req_arr[j] for j in range(len(verts))):
                found += 1
    else:
        # Exact enumeration of subsets of other_edges of size <= l_bound - 1
        base_in = [0] * len(verts)
        for i in range(ne):
            d = 1 if i == tidx else 0
            base_in[e_v[i] if d == 0 else e_u[i]] += wts[i]
        # Track remaining maximum possible inflow from undecided edges? Actually
        # check combinations by flipping edges starting from e^*=1:
        # Since flipping e changes (head drops w, tail gains w), only safe to prune
        # when remaining sum of weights incident to a deficient vertex < deficit.
        max_flips = l_bound - 1
        # Exact recursive subset enumeration over edges not equal to tidx
        rem_gain = [[0] * len(verts) for _ in range(len(other_edges) + 1)]
        for pos in range(len(other_edges) - 1, -1, -1):
            ei = other_edges[pos]
            row = rem_gain[pos + 1].copy()
            # In baseline (d=0), flipping ei adds wts[ei] to e_u[ei]
            row[e_u[ei]] += wts[ei]
            rem_gain[pos] = row

        # Also check no vertex can drop below req if we don't flip its incoming?
        # Wait: every unflipped edge keeps its baseline contribution; flipping ONLY removes from e_v and adds to e_u.
        # So vertex j needs at least max(0, req[j] - cur_in[j]) additional inflow from remaining flips!
        def dfs(pos: int, flips_left: int, cur_in: list[int]):
            nonlocal found
            # Exact necessary condition: for every vertex, cur_in[j] + rem_gain[pos][j] >= req_arr[j]
            for j in range(len(verts)):
                if cur_in[j] + rem_gain[pos][j] < req_arr[j]:
                    return
            if pos == len(other_edges):
                found += 1
                return
            ei = other_edges[pos]
            u, v, w = e_u[ei], e_v[ei], wts[ei]
            # Branch 0: do not flip ei
            dfs(pos + 1, flips_left, cur_in)
            # Branch 1: flip ei
            if flips_left > 0:
                cur_in[v] -= w
                cur_in[u] += w
                dfs(pos + 1, flips_left - 1, cur_in)
                cur_in[u] -= w
                cur_in[v] += w

        dfs(0, max_flips, base_in)

    assert (found > 0) == expected_yes, f"{label}: found={found}, expected_yes={expected_yes}"
    print(f"  soundness-all-C* {label} (k={k}, |E|={ne}, l={l_bound}): valid_C*={found} (expected_yes={expected_yes}) PASS")


def bfs_c2e_exact(n, edges, k, expected_yes: bool, label: str):
    """Unpruned BFS over exact legal configurations of G' up to depth l."""
    verts, req, elist, wts, c1, tidx, l_bound, _ = build_c2e_instance(n, edges, k)
    v2i = {v: i for i, v in enumerate(verts)}
    req_arr = [req[v] for v in verts]
    e_u = [v2i[u] for u, _ in elist]
    e_v = [v2i[v] for _, v in elist]
    ne = len(elist)

    start_mask = 0
    in0 = compute_inflows(verts, elist, wts, c1)
    assert all(in0[v] >= req[v] for v in verts)
    in0_arr = tuple(in0[v] for v in verts)

    visited = {start_mask: 0}
    q = deque([(start_mask, 0, in0_arr)])
    hit_depth = None
    while q:
        mask, d, inf = q.popleft()
        if ((mask >> tidx) & 1) == 1:
            hit_depth = d
            break
        if d == l_bound:
            continue
        for i in range(ne):
            bit = (mask >> i) & 1
            tail = e_u[i] if bit == 0 else e_v[i]
            head = e_v[i] if bit == 0 else e_u[i]
            if inf[head] - wts[i] < req_arr[head]:
                continue
            nmask = mask ^ (1 << i)
            if nmask not in visited:
                visited[nmask] = d + 1
                ninf = list(inf)
                ninf[head] -= wts[i]
                ninf[tail] += wts[i]
                q.append((nmask, d + 1, tuple(ninf)))

    assert (hit_depth is not None) == expected_yes, f"{label}: hit_depth={hit_depth}, expected={expected_yes}"
    if expected_yes:
        assert hit_depth == l_bound, f"{label}: hit_depth={hit_depth} != l={l_bound}"
    print(f"  BFS-C2E {label} (k={k}, |E|={ne}, l={l_bound}): visited={len(visited)}, hit_depth={hit_depth} PASS")


def bfs_c2c_exact(n, edges, k, expected_yes: bool, label: str):
    """Exact unpruned BFS (or meet-in-the-middle for speed) on G_C2C up to depth l'."""
    verts, req, elist, wts, c1, c2_cfg, l_prime, _ = build_c2c_instance(n, edges, k)
    v2i = {v: i for i, v in enumerate(verts)}
    req_arr = [req[v] for v in verts]
    e_u = [v2i[u] for u, _ in elist]
    e_v = [v2i[v] for _, v in elist]
    ne = len(elist)

    def cfg_to_mask(cfg):
        m = 0
        for i, b in enumerate(cfg):
            if b:
                m |= 1 << i
        return m

    start_mask = cfg_to_mask(c1)
    goal_mask = cfg_to_mask(c2_cfg)
    assert is_legal(verts, req, elist, wts, c1)
    assert is_legal(verts, req, elist, wts, c2_cfg)

    # Full forward BFS up to l_prime
    # Since reversing a legal move is always legal in NCL, distance is symmetric!
    # Check full component if small, else exact depth-limited BFS from start up to l_prime.
    d1 = l_prime // 2          # e.g., 15 for l'=31
    d2 = l_prime - d1          # e.g., 16 for l'=31

    def expand_exact(root_mask: int, max_d: int, root_cfg):
        in_d = compute_inflows(verts, elist, wts, root_cfg)
        in_arr = tuple(in_d[v] for v in verts)
        dist = {root_mask: 0}
        q = deque([(root_mask, 0, in_arr)])
        while q:
            mask, d, inf = q.popleft()
            if d == max_d:
                continue
            for i in range(ne):
                bit = (mask >> i) & 1
                tail = e_u[i] if bit == 0 else e_v[i]
                head = e_v[i] if bit == 0 else e_u[i]
                if inf[head] - wts[i] < req_arr[head]:
                    continue
                nmask = mask ^ (1 << i)
                if nmask not in dist:
                    dist[nmask] = d + 1
                    ninf = list(inf)
                    ninf[head] -= wts[i]
                    ninf[tail] += wts[i]
                    q.append((nmask, d + 1, tuple(ninf)))
        return dist

    if ne <= 15:
        dist_f = expand_exact(start_mask, l_prime, c1)
        hit = dist_f.get(goal_mask)
        assert (hit is not None) == expected_yes
        print(f"  BFS-C2C {label} (k={k}, |E|={ne}, l'={l_prime}): visited={len(dist_f)}, hit_depth={hit} PASS")
    else:
        # Meet-in-the-middle is 100% exact because NCL moves are reversible:
        # there is a walk of length <= d1 + d2 from start to goal iff exists x with
        # dist(start, x) <= d1 and dist(goal, x) <= d2.
        dist_f = expand_exact(start_mask, d1, c1)
        dist_b = expand_exact(goal_mask, d2, c2_cfg)
        common = set(dist_f.keys()) & set(dist_b.keys())
        hit = min((dist_f[x] + dist_b[x] for x in common), default=None)
        assert (hit is not None) == expected_yes, f"{label}: hit={hit}, expected={expected_yes}"
        if expected_yes:
            assert hit == l_prime, f"{label}: hit={hit} != l'={l_prime}"
        print(
            f"  MITM-BFS-C2C {label} (k={k}, |E|={ne}, l'={l_prime}): "
            f"|F|={len(dist_f)}, |B|={len(dist_b)}, hit_depth={hit} PASS"
        )


def check_remark_l39_bug():
    """Verify PROOF.md L39 remark about attaching a single dummy edge of weight 1."""
    # Attaching a single dummy vertex d_S with edge (d_S -> S) of weight 1 gives d_S inflow 0.
    # Also verify the fix: a 3-cycle x->y(2), y->z(2), z->x(1) with W(x)=1, W(y)=2, W(z)=2
    # is legal, strictly positive, frozen, and attaching (x -> S) wt 1 with W(S)=1 keeps W(v)>=1.
    verts = ["x", "y", "z", "S"]
    req = {"x": 1, "y": 2, "z": 2, "S": 1}
    edges = [("x", "y"), ("y", "z"), ("z", "x"), ("x", "S")]
    wts = [2, 2, 1, 1]
    c1 = [0, 0, 0, 0]
    assert is_legal(verts, req, edges, wts, c1)
    # No edge in the 3-cycle nor (x -> S) can reverse when S has no other inflow!
    for i in range(4):
        nxt = list(c1)
        nxt[i] ^= 1
        assert not is_legal(verts, req, edges, wts, nxt), f"edge {i} unexpectedly reversed"
    # Even if S has extra inflow (say 2 from v_e->S), (x->S) reversing only drops in(S) by 1
    # (never enabling an extra v_e->S flip) and adds 1 to x (which could then let z->x reverse? No:
    # if z->x reverses, in(z) drops from 2 to 1 < W(z)=2!).
    print("  L39 remark check: single dummy edge leaves new endpoint with W=0; 3-cycle fix verified")


def main():
    print("1. Exhaustive 4-vertex scaled latch check (all 64 orientations):")
    check_latch_exhaustive(range(3, 11))

    print("2. Completeness simulation (C2E, bC2E, C2C):")
    check_completeness()

    print("3. Exhaustive C^* soundness check (all legal C^* with e^*=1, d_H <= l):")
    check_all_orientations_within_l(3, [], 3, False, "empty3")
    check_all_orientations_within_l(3, [(0, 1), (1, 2)], 3, False, "P3")
    check_all_orientations_within_l(3, [(0, 1), (1, 2), (0, 2)], 3, True, "K3")
    check_all_orientations_within_l(4, [(0, 1), (0, 2), (0, 3)], 3, False, "K1,3")
    check_all_orientations_within_l(4, [(0, 1), (1, 2), (2, 3), (3, 0)], 3, False, "C4")
    check_all_orientations_within_l(4, [(0, 1), (1, 2), (0, 2)], 3, True, "K3+iso")
    check_all_orientations_within_l(5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)], 3, False, "C5")
    check_all_orientations_within_l(
        4, [e for e in combinations(range(4), 2) if e != (0, 3)], 4, False, "K4-e"
    )
    check_all_orientations_within_l(
        5, [(0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4)], 3, False, "K2,3"
    )

    print("4. Exact unpruned BFS on C2E:")
    bfs_c2e_exact(3, [], 3, False, "empty3")
    bfs_c2e_exact(3, [(0, 1), (1, 2)], 3, False, "P3")
    bfs_c2e_exact(3, [(0, 1), (1, 2), (0, 2)], 3, True, "K3")
    bfs_c2e_exact(4, [(0, 1), (0, 2), (0, 3)], 3, False, "K1,3")

    print("5. Exact unpruned BFS / meet-in-the-middle BFS on C2C:")
    bfs_c2c_exact(3, [], 3, False, "empty3")
    bfs_c2c_exact(3, [(0, 1), (1, 2)], 3, False, "P3")
    bfs_c2c_exact(3, [(0, 1), (1, 2), (0, 2)], 3, True, "K3")

    print("6. Check L39 remark:")
    check_remark_l39_bug()

    print("CHECK-3 ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
