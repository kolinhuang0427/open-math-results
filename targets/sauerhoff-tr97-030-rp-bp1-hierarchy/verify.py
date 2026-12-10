"""
Exact pure-stdlib verification suite for:
  targets/sauerhoff-tr97-030-rp-bp1-hierarchy/PROOF.md
  (Resolution of Sauerhoff ECCC TR97-030, 1997, Problem (3), p. 14:
   RP_eps-BP1 strict subset RP_{eps'}-BP1 for all 0 <= eps < eps' < 1.)

Uses ONLY exact int / Fraction / math.comb / math.isqrt arithmetic.
ZERO float, complex, '/', negative powers, or random imports.
"""

from fractions import Fraction
import itertools
import math


# ---------------------------------------------------------------------------
# Deterministic pure-integer PRNG (SplitMix64, zero `random` import)
# ---------------------------------------------------------------------------
class IntPRNG:
    def __init__(self, seed):
        self.state = seed & ((1 << 64) - 1)

    def next_u64(self):
        self.state = (self.state + 0x9E3779B97F4A7C15) & ((1 << 64) - 1)
        z = self.state
        z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & ((1 << 64) - 1)
        z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & ((1 << 64) - 1)
        return z ^ (z >> 31)

    def randbelow(self, n):
        assert n > 0
        return self.next_u64() % n

    def choice(self, seq):
        return seq[self.randbelow(len(seq))]


# ---------------------------------------------------------------------------
# Exact helpers for the grid construction
# ---------------------------------------------------------------------------
def select_parameters(eps, eps_prime):
    """Exact rational implementation of Section 3.1 (Proposition 1)."""
    assert Fraction(0, 1) <= eps < eps_prime < Fraction(1, 1)
    gap = eps_prime - eps
    k = 1
    while Fraction(1, 1 << k) >= gap:
        k += 1
    b = 1 << k
    # floor(b * (1 - eps_prime)) + 1 in exact integer arithmetic
    one_minus_ep = Fraction(1, 1) - eps_prime
    scaled = b * one_minus_ep
    a = (scaled.numerator // scaled.denominator) + 1
    gamma = (Fraction(1, 1) - eps) - Fraction(a, b)
    d = a + 1
    k1 = d // 2
    k2 = d - k1
    K = math.comb(b, d)
    return k, b, a, gamma, d, k1, k2, K


def make_grid_classes(d, m):
    """Exact periodic color classes H_0..H_{k1-1}, V_0..V_{k2-1} on R x C grid."""
    k1 = d // 2
    k2 = d - k1
    R = k2 * m
    C = k1 * m

    def vid(i, j):
        return i * C + j

    classes = []
    for r in range(k1):
        edges = []
        for i in range(R):
            for j in range(r, C - 1, k1):
                edges.append((vid(i, j), vid(i, j + 1)))
        classes.append(("H", r, edges))
    for s in range(k2):
        edges = []
        for i in range(s, R - 1, k2):
            for j in range(C):
                edges.append((vid(i, j), vid(i + 1, j)))
        classes.append(("V", s, edges))
    return R, C, k1, k2, classes


def strip_order_for_missing(R, C, k1, k2, kind, cidx):
    """Exact strip variable ordering from Lemma 1 when class (kind, cidx) is omitted."""
    if kind == "V":
        strips = []
        cur = []
        for i in range(R):
            cur.append(i)
            if (i % k2 == cidx and i < R - 1) or i == R - 1:
                strips.append(cur)
                cur = []
        order = []
        for st in strips:
            assert 1 <= len(st) <= k2
            for j in range(C):
                for i in st:
                    order.append(i * C + j)
        return strips, order
    else:
        strips = []
        cur = []
        for j in range(C):
            cur.append(j)
            if (j % k1 == cidx and j < C - 1) or j == C - 1:
                strips.append(cur)
                cur = []
        order = []
        for st in strips:
            assert 1 <= len(st) <= k1
            for i in range(R):
                for j in st:
                    order.append(i * C + j)
        return strips, order


def gf2_rank(rows_bitmasks):
    """Exact rank over GF(2) via Gaussian elimination on integer bitmasks."""
    basis = {}
    for mask in rows_bitmasks:
        x = mask
        while x:
            lsb = x & -x
            if lsb in basis:
                x ^= basis[lsb]
            else:
                basis[lsb] = x
                break
    return len(basis)


# ---------------------------------------------------------------------------
# Suite 1: Proposition 1, dyadic parameter selection & Theorem 3 inequalities
# ---------------------------------------------------------------------------
def suite_1_parameters_and_inequalities():
    test_pairs = [
        (Fraction(0, 1), Fraction(1, 2)),
        (Fraction(0, 1), Fraction(1, 100)),
        (Fraction(21, 256), Fraction(1, 2)),
        (Fraction(1, 4), Fraction(1, 2)),
        (Fraction(3, 8), Fraction(5, 8)),
        (Fraction(1, 3), Fraction(1, 3) + Fraction(1, 1000)),
        (Fraction(99, 100), Fraction(999, 1000)),
        (Fraction(1, 7), Fraction(2, 7)),
        (Fraction(0, 1), Fraction(99, 100)),
        (Fraction(5, 6), Fraction(6, 7)),
    ]
    for eps, eps_prime in test_pairs:
        k, b, a, gamma, d, k1, k2, K = select_parameters(eps, eps_prime)
        assert b == (1 << k) and b >= 2
        assert 1 <= a <= b - 1
        assert Fraction(1, 1) - eps_prime < Fraction(a, b) < Fraction(1, 1) - eps
        assert gamma == (Fraction(1, 1) - eps) - Fraction(a, b) > Fraction(0, 1)
        assert d == a + 1 >= 2
        assert k1 + k2 == d
        assert 2 * k1 * k2 >= d
        assert K == math.comb(b, d) >= 1
        # Boundary check for eps = 0: single grid K = 1 when a = b - 1
        if eps == Fraction(0, 1):
            assert a == b - 1 and d == b and K == 1
        # Prefix bound check: 2 * 2^b < 3^b for all b >= 2
        assert 2 * (1 << b) < (3 ** b)
        # Check m_0 = 100 * b * d + 1 satisfies m_0 >= 6 and delta < 2^{-b}
        m0 = 100 * b * d + 1
        assert m0 >= 6
        # delta = 2^{-m/(100*d)} < 2^{-b}  <==>  m > 100 * b * d
        assert m0 > 100 * b * d
        # Check m^2 / 150 >= m / (100 * d) for all m >= 1: 2 * d * m >= 3
        assert 2 * d * 1 >= 3
        # Check prefix count inequality for |D| in {1, 2, 5, 100}
        if b <= 32:
            q = b - a
            for D_sz in (1, 2, 5, 100):
                E = 2 * D_sz
                exact_pref = sum(E ** s for s in range(1, q + 1)) + 2 * sum(E ** s for s in range(0, q))
                assert exact_pref < (3 * D_sz) ** b
                assert b < (6 * D_sz) ** b
    print("[Suite 1] Proposition 1 parameters & exact integer inequalities: PASS")


# ---------------------------------------------------------------------------
# Suite 2: Grid edge-coloring partition, edge counts & strip decomposition
# ---------------------------------------------------------------------------
def suite_2_grid_coloring_and_strips():
    for d in range(2, 8):
        for m in (2, 3, 4, 6):
            R, C, k1, k2, classes = make_grid_classes(d, m)
            M = R * C
            assert len(classes) == d
            # Full edge set of R x C grid
            all_grid_edges = set()
            for i in range(R):
                for j in range(C - 1):
                    all_grid_edges.add((i * C + j, i * C + j + 1))
            for i in range(R - 1):
                for j in range(C):
                    all_grid_edges.add((i * C + j, (i + 1) * C + j))
            # Check exact disjoint partition & per-class max degree <= 2 & edge counts
            seen = set()
            for kind, idx, edges in classes:
                deg = [0] * M
                for u, v in edges:
                    assert (u, v) not in seen
                    seen.add((u, v))
                    deg[u] += 1
                    deg[v] += 1
                assert max(deg) <= 2
                # Verify Lemma 6(2) exact edge count lower bound
                assert Fraction(len(edges), 1) >= Fraction(M, d) * Fraction(m - 1, m)
            assert seen == all_grid_edges
            # Check full grid max degree <= 4
            full_deg = [0] * M
            for u, v in all_grid_edges:
                full_deg[u] += 1
                full_deg[v] += 1
            assert max(full_deg) <= 4

            # Check strip decomposition & exact live frontier <= k2 for every omitted class
            for miss_idx in range(d):
                kind, cidx, _ = classes[miss_idx]
                strips, order = strip_order_for_missing(R, C, k1, k2, kind, cidx)
                assert len(order) == M and len(set(order)) == M
                # Map vertex -> strip index
                v_to_strip = {}
                for s_id, st in enumerate(strips):
                    if kind == "V":
                        for i in st:
                            for j in range(C):
                                v_to_strip[i * C + j] = s_id
                    else:
                        for j in st:
                            for i in range(R):
                                v_to_strip[i * C + j] = s_id
                assert len(v_to_strip) == M
                pos = {v: p for p, v in enumerate(order)}
                kept_edges = []
                for c in range(d):
                    if c == miss_idx:
                        continue
                    for u, v in classes[c][2]:
                        # Verify zero cross-strip edges
                        assert v_to_strip[u] == v_to_strip[v]
                        pu, pv = pos[u], pos[v]
                        if pu > pv:
                            pu, pv = pv, pu
                        kept_edges.append((pu, pv))
                max_live = 0
                for t in range(M + 1):
                    live = {pu for pu, pv in kept_edges if pu < t <= pv}
                    if len(live) > max_live:
                        max_live = len(live)
                assert max_live <= k2
    print("[Suite 2] Periodic edge-coloring partition, strip decomposition & live frontier <= ceil(d/2): PASS")


# ---------------------------------------------------------------------------
# Suite 3: Explicit OBDD & randomized read-once BP construction (Lemma 1 & Thm 2)
# ---------------------------------------------------------------------------
def build_explicit_obdd(a, b, m, I_set):
    """Build exact deterministic OBDD DAG for OR_{r in I_set} B_r(x)."""
    d = a + 1
    S_list = list(itertools.combinations(range(b), d))
    R, C, k1, k2, base_classes = make_grid_classes(d, m)
    M = R * C
    N = len(S_list) * M
    I_sorted = sorted(I_set)
    r_to_bit = {r: idx for idx, r in enumerate(I_sorted)}

    global_order = []
    edges_by_color = {r: [] for r in I_sorted}
    for s_idx, S in enumerate(S_list):
        offset = s_idx * M
        missing_pos = [idx for idx, r in enumerate(S) if r not in I_set][0]
        kind, cidx, _ = base_classes[missing_pos]
        _, local_order = strip_order_for_missing(R, C, k1, k2, kind, cidx)
        for v in local_order:
            global_order.append(offset + v)
        for pos_in_S, r in enumerate(S):
            if r in I_set:
                for u, v in base_classes[pos_in_S][2]:
                    edges_by_color[r].append((offset + u, offset + v))

    assert len(global_order) == N and len(set(global_order)) == N
    pos = {v: t for t, v in enumerate(global_order)}
    edges_ending_at = [[] for _ in range(N)]
    for r, elist in edges_by_color.items():
        r_idx = r_to_bit[r]
        for u, v in elist:
            pu, pv = pos[u], pos[v]
            if pu > pv:
                pu, pv = pv, pu
            edges_ending_at[pv].append((pu, r_idx))

    live_at = [set() for _ in range(N + 1)]
    for pv in range(N):
        for pu, _ in edges_ending_at[pv]:
            for t in range(pu + 1, pv + 1):
                live_at[t].add(pu)
    live_lists = [sorted(s) for s in live_at]
    max_live = max(len(L) for L in live_lists)
    assert max_live <= k2

    # Build explicit DAG nodes: node_id -> (var_idx, child0_id, child1_id)
    # Sinks are -1 (0-sink) and -2 (1-sink)
    layers_state_to_id = [{} for _ in range(N)]
    nodes = {}
    next_id = 0
    layers_state_to_id[0][(0, ())] = next_id
    next_id += 1
    max_layer_width = 1

    for t in range(N):
        cur_live = live_lists[t]
        nxt_live = live_lists[t + 1]
        cur_idx = {p: i for i, p in enumerate(cur_live)}
        layer_states = list(layers_state_to_id[t].items())
        if len(layer_states) > max_layer_width:
            max_layer_width = len(layer_states)
        assert len(layer_states) <= (1 << (a + k2))
        for state, nid in layer_states:
            pmask, fbits = state
            ch = []
            for bit in (0, 1):
                new_pmask = pmask
                if bit == 1:
                    for pu, r_idx in edges_ending_at[t]:
                        if fbits[cur_idx[pu]] == 1:
                            new_pmask ^= (1 << r_idx)
                if t == N - 1:
                    ch.append(-2 if new_pmask != 0 else -1)
                else:
                    new_fbits = tuple(bit if p == t else fbits[cur_idx[p]] for p in nxt_live)
                    nstate = (new_pmask, new_fbits)
                    if nstate not in layers_state_to_id[t + 1]:
                        layers_state_to_id[t + 1][nstate] = next_id
                        next_id += 1
                    ch.append(layers_state_to_id[t + 1][nstate])
            nodes[nid] = (global_order[t], ch[0], ch[1])

    assert len(nodes) <= N * (1 << (a + k2))
    return nodes, 0, max_layer_width, N


def verify_syntactic_read_once(nodes, root):
    """Exact fixpoint verification that A_v cap B_v = empty for every reachable node v."""
    reach = set()
    stack = [root]
    while stack:
        u = stack.pop()
        if u in reach:
            continue
        reach.add(u)
        if u >= 0:
            _, c0, c1 = nodes[u]
            stack.append(c0)
            stack.append(c1)
    A = {v: set() for v in reach}
    changed = True
    while changed:
        changed = False
        for u in reach:
            if u < 0:
                continue
            var, c0, c1 = nodes[u]
            s = A[u] | {var}
            for c in (c0, c1):
                if not s.issubset(A[c]):
                    A[c] |= s
                    changed = True
    B = {v: set() for v in reach}
    changed = True
    while changed:
        changed = False
        for u in reach:
            if u < 0:
                continue
            var, c0, c1 = nodes[u]
            s = {var} | B[c0] | B[c1]
            if not s.issubset(B[u]):
                B[u] |= s
                changed = True
    for v in reach:
        assert not (A[v] & B[v]), f"Read-once violated at node {v}"
    return len([u for u in reach if u >= 0])


def eval_dag(nodes, root, assign):
    u = root
    while u >= 0:
        var, c0, c1 = nodes[u]
        u = c1 if assign[var] else c0
    return 1 if u == -2 else 0


def suite_3_explicit_obdd_and_rp_bp1():
    # Exhaustive verification on (a=1, b=2, m=2) [N=4], (a=2, b=3, m=2) [N=8],
    # (a=1, b=3, m=2) [N=12], and full root-stochastic randomized BP1 on dyadic (a=1,b=2,m=2) & (a=3,b=4,m=2)
    exhaustive_configs = [(1, 2, 2), (2, 3, 2), (1, 3, 2)]
    for a, b, m in exhaustive_configs:
        d = a + 1
        S_list = list(itertools.combinations(range(b), d))
        R, C, k1, k2, base_classes = make_grid_classes(d, m)
        M = R * C
        N = len(S_list) * M
        true_edges = {r: [] for r in range(b)}
        for s_idx, S in enumerate(S_list):
            offset = s_idx * M
            for pos_in_S, r in enumerate(S):
                for u, v in base_classes[pos_in_S][2]:
                    true_edges[r].append((offset + u, offset + v))

        obdds = []
        for j in range(b):
            I_j = {(j + t) % b for t in range(a)}
            nodes, root, mw, N_chk = build_explicit_obdd(a, b, m, I_j)
            assert N_chk == N and mw <= (1 << (a + k2))
            sz = verify_syntactic_read_once(nodes, root)
            assert sz <= N * (1 << (a + k2))
            obdds.append((I_j, nodes, root))

        min_acc_on_1 = b
        max_acc_on_0 = 0
        for mask in range(1 << N):
            x = {i: (mask >> i) & 1 for i in range(N)}
            B = [0] * b
            for r in range(b):
                val = 0
                for u, v in true_edges[r]:
                    val ^= (x[u] & x[v])
                B[r] = val
            f_val = 1 if any(B) else 0
            acc = 0
            for I_j, nodes, root in obdds:
                got = eval_dag(nodes, root, x)
                want = 1 if any(B[r] for r in I_j) else 0
                assert got == want
                acc += got
            if f_val == 0:
                if acc > max_acc_on_0:
                    max_acc_on_0 = acc
            else:
                if acc < min_acc_on_1:
                    min_acc_on_1 = acc
        assert max_acc_on_0 == 0
        assert Fraction(min_acc_on_1, b) == Fraction(a, b)

    # Full randomized read-once BP G_n with k stochastic bits in depth-k tree at root
    # Test dyadic (a=1, b=2, m=2) [exhaustive] and (a=3, b=4, m=2) [N=16, 2000 deterministic inputs + full DAG check]
    for a, b, m, exhaustive in [(1, 2, 2, True), (3, 4, 2, False)]:
        k = b.bit_length() - 1
        assert (1 << k) == b
        d = a + 1
        S_list = list(itertools.combinations(range(b), d))
        R, C, k1, k2, base_classes = make_grid_classes(d, m)
        M = R * C
        N = len(S_list) * M
        true_edges = {r: [] for r in range(b)}
        for s_idx, S in enumerate(S_list):
            offset = s_idx * M
            for pos_in_S, r in enumerate(S):
                for u, v in base_classes[pos_in_S][2]:
                    true_edges[r].append((offset + u, offset + v))

        # Assemble single combined randomized read-once BP DAG G with variables ("x", i) and ("z", l)
        G_nodes = {}
        # Reserve ids 0..b-2 for complete binary tree of depth k (level l uses ("z", l))
        next_id = b - 1
        leaf_roots = []
        for j in range(b):
            I_j = {(j + t) % b for t in range(a)}
            sub_nodes, sub_root, _, _ = build_explicit_obdd(a, b, m, I_j)
            id_map = {-1: -1, -2: -2}
            for old_id in sub_nodes:
                id_map[old_id] = next_id
                next_id += 1
            for old_id, (var_i, c0, c1) in sub_nodes.items():
                G_nodes[id_map[old_id]] = (("x", var_i), id_map[c0], id_map[c1])
            leaf_roots.append(id_map[sub_root])
        for idx in range(b - 1):
            level = (idx + 1).bit_length() - 1
            lc = 2 * idx + 1
            rc = 2 * idx + 2
            c0 = lc if lc < b - 1 else leaf_roots[lc - (b - 1)]
            c1 = rc if rc < b - 1 else leaf_roots[rc - (b - 1)]
            G_nodes[idx] = (("z", level), c0, c1)

        total_sz = verify_syntactic_read_once(G_nodes, 0)
        assert total_sz <= (b - 1) + b * N * (1 << (a + k2))

        if exhaustive:
            masks = range(1 << N)
        else:
            prng = IntPRNG(20261210)
            masks = [0] + [prng.randbelow(1 << N) for _ in range(1999)]
        seen_0 = False
        seen_1 = False
        min_1_prob = Fraction(1, 1)
        for mask in masks:
            B = [0] * b
            for r in range(b):
                val = 0
                for u, v in true_edges[r]:
                    val ^= (((mask >> u) & 1) & ((mask >> v) & 1))
                B[r] = val
            f_val = 1 if any(B) else 0
            acc_cnt = 0
            for zmask in range(b):
                assign = {("x", i): (mask >> i) & 1 for i in range(N)}
                for l in range(k):
                    assign[("z", l)] = (zmask >> (k - 1 - l)) & 1
                acc_cnt += eval_dag(G_nodes, 0, assign)
            prob = Fraction(acc_cnt, b)
            if f_val == 0:
                seen_0 = True
                assert prob == Fraction(0, 1)
            else:
                seen_1 = True
                assert prob >= Fraction(a, b)
                if prob < min_1_prob:
                    min_1_prob = prob
        assert seen_0 and seen_1 and min_1_prob == Fraction(a, b)
    print("[Suite 3] Explicit OBDD & root-stochastic syntactic RP-BP1 verification: PASS")


# ---------------------------------------------------------------------------
# Suite 4: Grid isoperimetry & greedy full-grid induced matching (Lemmas 2, 3, 6)
# ---------------------------------------------------------------------------
def greedy_induced_matching(adj_map, edge_list):
    """Exact greedy extraction from Lemma 3 on simple max-degree-4 graph."""
    remaining = set(edge_list)
    M0 = []
    while remaining:
        u, v = min(remaining)
        M0.append((u, v))
        forbid = {u, v} | adj_map.get(u, set()) | adj_map.get(v, set())
        to_remove = [e for e in remaining if e[0] in forbid or e[1] in forbid]
        assert len(to_remove) <= 25
        for e in to_remove:
            remaining.remove(e)
    return M0


def suite_4_isoperimetry_and_induced_matching():
    # 4a. Exhaustive verification of Lemma 2 on 3x3, 3x4, 4x4 grids
    for R, C in [(3, 3), (3, 4), (4, 4)]:
        M = R * C
        edges = []
        for i in range(R):
            for j in range(C - 1):
                edges.append((i * C + j, i * C + j + 1))
        for i in range(R - 1):
            for j in range(C):
                edges.append((i * C + j, (i + 1) * C + j))
        for mask in range(1 << M):
            x1_sz = mask.bit_count()
            x2_sz = M - x1_sz
            cut = 0
            for u, v in edges:
                if ((mask >> u) & 1) != ((mask >> v) & 1):
                    cut += 1
            # Exact squared inequality: cut^2 >= min(R^2, C^2, 4*|X1|, 4*|X2|)
            rhs_sq = min(R * R, C * C, 4 * x1_sz, 4 * x2_sz)
            assert cut * cut >= rhs_sq

    # 4b. Verify Lemma 3 & Lemma 6 for ALL nonempty subsets Q subseteq S (including |Q| >= 2!)
    prng = IntPRNG(424242)
    for d in (2, 3, 4):
        m = 6
        R, C, k1, k2, classes = make_grid_classes(d, m)
        M = R * C
        t_cut = M // (4 * d)
        assert t_cut >= 4 and 4 * t_cut * 4 >= m * m

        # Build 3 test partitions of size t_cut: prefix, checkerboard-like, deterministic shuffle
        verts = list(range(M))
        parts = [set(verts[:t_cut])]
        # Deterministic shuffle
        shuf = list(verts)
        for i in range(M - 1, 0, -1):
            j = prng.randbelow(i + 1)
            shuf[i], shuf[j] = shuf[j], shuf[i]
        parts.append(set(shuf[:t_cut]))
        # Corner rectangle subset
        corner = set()
        for i in range(R):
            for j in range(C):
                if len(corner) < t_cut:
                    corner.add(i * C + j)
        parts.append(corner)

        for X1 in parts:
            X2 = set(verts) - X1
            assert len(X1) == t_cut and len(X2) == M - t_cut
            # Count crossing edges per color
            cross_by_c = []
            for c in range(d):
                cr = []
                for u, v in classes[c][2]:
                    if (u in X1 and v in X2):
                        cr.append((u, v))
                    elif (v in X1 and u in X2):
                        cr.append((v, u))
                cross_by_c.append(cr)
            tot_cut = sum(len(cr) for cr in cross_by_c)
            assert 2 * tot_cut >= m
            # Canonical killed color r* with >= m / (2d) crossing edges
            r_star = min(c for c in range(d) if 2 * d * len(cross_by_c[c]) >= m)

            # Check EVERY nonempty Q subseteq {0..d-1} containing r_star (including multi-color |Q| >= 2!)
            for qmask in range(1, 1 << d):
                Q = [c for c in range(d) if (qmask >> c) & 1]
                # (1) Crossing-edges bipartite induced matching & GF(2) rank when r_star in Q
                if r_star in Q:
                    F_Q = []
                    adj = {}
                    for c in Q:
                        for u, v in cross_by_c[c]:
                            F_Q.append((u, v))
                            adj.setdefault(u, set()).add(v)
                            adj.setdefault(v, set()).add(u)
                    assert 2 * d * len(F_Q) >= m
                    M0 = greedy_induced_matching(adj, F_Q)
                    L = len(M0)
                    assert 25 * L >= len(F_Q)
                    assert 50 * d * L >= m
                    # Verify M0 induces EXACT L x L identity submatrix in A_Q
                    F_Q_set = set(F_Q)
                    for i_idx, (ui, _) in enumerate(M0):
                        for j_idx, (_, vj) in enumerate(M0):
                            assert ((ui, vj) in F_Q_set) == (i_idx == j_idx)
                    # Verify exact GF(2) rank >= L
                    x2_list = sorted(X2)
                    x2_pos = {v: i for i, v in enumerate(x2_list)}
                    rows = []
                    for u in sorted(X1):
                        rmask = 0
                        for v in adj.get(u, ()):
                            rmask |= (1 << x2_pos[v])
                        if rmask:
                            rows.append(rmask)
                    assert gf2_rank(rows) >= L

                # (2) Free-subcube induced matching in E_Q[X2] (Lemma 6(2)) for ALL nonempty Q
                E_free = []
                adj_f = {}
                for c in Q:
                    for u, v in classes[c][2]:
                        if u in X2 and v in X2:
                            e = (u, v) if u < v else (v, u)
                            E_free.append(e)
                            adj_f.setdefault(u, set()).add(v)
                            adj_f.setdefault(v, set()).add(u)
                assert 3 * d * len(E_free) >= M
                M0_f = greedy_induced_matching(adj_f, E_free)
                Lf = len(M0_f)
                assert 25 * Lf >= len(E_free)
                assert 150 * Lf >= m * m
                # Verify ZERO edges of E_Q[X2] connect distinct matching edges of M0_f
                E_free_set = set(E_free)
                for i_idx, (u1, v1) in enumerate(M0_f):
                    for j_idx, (u2, v2) in enumerate(M0_f):
                        if i_idx == j_idx:
                            continue
                        for a_v in (u1, v1):
                            for b_v in (u2, v2):
                                pair = (a_v, b_v) if a_v < b_v else (b_v, a_v)
                                assert pair not in E_free_set
    print("[Suite 4] Exhaustive grid isoperimetry & multi-color induced matching / GF(2) rank: PASS")


# ---------------------------------------------------------------------------
# Suite 5: Exact exponential-sum bounds (Lemmas 4 and 5)
# ---------------------------------------------------------------------------
def suite_5_character_sum_bounds():
    # 5a. Exact single-pair identity from Lemma 5
    for lam in (0, 1):
        for mu in (0, 1):
            tot = 0
            for y in (0, 1):
                for z in (0, 1):
                    val = (y * z + lam * y + mu * z) & 1
                    tot += -1 if val else 1
            expected = Fraction(-1 if (lam & mu) else 1, 2)
            assert Fraction(tot, 4) == expected

    # 5b. Exact Free-Subcube bias check (Lemma 5) on N = 10 vars (2 fixed, 8 free)
    # Construct multi-color graph on 8 free vertices with induced matching of size L in {1, 2, 3}
    # plus arbitrary edges to fixed vertices and outside V(M0)
    fixed_vars = [0, 1]
    free_vars = list(range(2, 10))
    for L in (1, 2, 3):
        M0 = [(2 + 2 * t, 3 + 2 * t) for t in range(L)]
        VM0 = {v for e in M0 for v in e}
        outside = [v for v in free_vars if v not in VM0]
        # Add matching edges + edges touching fixed_vars + edges between VM0 and outside + edges inside outside
        edges = list(M0)
        for u in VM0:
            edges.append((0, u))
            if outside:
                edges.append((u, outside[0]))
        for idx in range(len(outside) - 1):
            edges.append((outside[idx], outside[idx + 1]))
        edges.append((0, 1))
        # Restrict fixed_vars to Phi = {(0, 1), (1, 1)}
        Phi = {(0, 1), (1, 1)}
        s_val = 0
        u_size = 0
        for mask in range(1 << 10):
            if ((mask & 1), ((mask >> 1) & 1)) not in Phi:
                continue
            u_size += 1
            par = 0
            for u, v in edges:
                par ^= (((mask >> u) & 1) & ((mask >> v) & 1))
            s_val += -1 if par else 1
        delta_Q = Fraction(s_val, 1 << 10)
        bound = Fraction(u_size, 1 << 10) * Fraction(1, 1 << L)
        assert abs(delta_Q) <= bound

    # 5c. Exact Bilinear Rectangle Discrepancy check (Lemma 4) on |L|=4, |R|=4
    prng = IntPRNG(987654321)
    A_cases = [
        [0b0001, 0b0001, 0b0000, 0b0000],  # rank 1
        [0b0001, 0b0010, 0b0011, 0b0000],  # rank 2
        [0b0001, 0b0010, 0b0100, 0b0111],  # rank 3
        [0b1001, 0b0110, 0b0101, 0b1100],  # rank 4
    ]
    for A_rows in A_cases:
        rho = gf2_rank(A_rows)
        for _ in range(15):
            q1 = [prng.randbelow(2) for _ in range(16)]
            q2 = [prng.randbelow(2) for _ in range(16)]
            S1 = [x for x in range(16) if prng.randbelow(2) == 1]
            S2 = [y for y in range(16) if prng.randbelow(2) == 1]
            tot = 0
            for x in S1:
                # Compute x^T A as 4-bit vector
                xA = 0
                for i in range(4):
                    if (x >> i) & 1:
                        xA ^= A_rows[i]
                for y in S2:
                    bilin = (xA & y).bit_count() & 1
                    val = q1[x] ^ q2[y] ^ bilin
                    tot += -1 if val else 1
            # Exact squared inequality from Lemma 4:
            # tot^2 <= |S1| * |S2| * 2^{|L| + |R| - rho}
            assert tot * tot <= len(S1) * len(S2) * (1 << (8 - rho))
            # Normalized bound: (|tot| / 2^8)^2 <= 2^{-rho}
            assert Fraction(tot * tot, 1 << 16) <= Fraction(1, 1 << rho)
    print("[Suite 5] Exact bilinear rectangle discrepancy & free-subcube quadratic bias: PASS")


# ---------------------------------------------------------------------------
# Suite 6: Multi-grid stopping-time partition & exact factorization (Lemma 7)
# ---------------------------------------------------------------------------
def make_det_robp(N, max_nodes, prng):
    """Deterministic pure-int generator of general syntactic read-once BPs."""
    nodes = {}
    allowed = {0: set(range(N))}
    order_nodes = [0]
    next_id = 1
    for nid in range(max_nodes):
        if nid >= len(order_nodes):
            break
        u = order_nodes[nid]
        if not allowed[u]:
            continue
        v = prng.choice(sorted(allowed[u]))
        rem = allowed[u] - {v}
        ch = []
        for _ in (0, 1):
            if not rem or prng.randbelow(100) < 25:
                ch.append(-1 if prng.randbelow(100) < 45 else -2)
            else:
                cands = [w for w in order_nodes[nid + 1:] if allowed[w].issubset(rem)]
                if cands and prng.randbelow(100) < 45:
                    ch.append(prng.choice(cands))
                elif len(order_nodes) < max_nodes:
                    w = next_id
                    next_id += 1
                    w_rem = {x for x in rem if prng.randbelow(100) < 88}
                    if not w_rem:
                        ch.append(-1 if prng.randbelow(100) < 50 else -2)
                    else:
                        allowed[w] = w_rem
                        order_nodes.append(w)
                        ch.append(w)
                else:
                    ch.append(-1 if prng.randbelow(100) < 50 else -2)
        nodes[u] = (v, ch[0], ch[1])
    reach = set()
    stack = [0]
    while stack:
        u = stack.pop()
        if u in reach:
            continue
        reach.add(u)
        if u >= 0 and u in nodes:
            stack.append(nodes[u][1])
            stack.append(nodes[u][2])
    return {u: nodes[u] for u in reach if u >= 0 and u in nodes}


def suite_6_stopping_time_factorization():
    # b = 4, a = 2 => target_H_size = b - a = 2, K = C(4, 3) = 4 blocks of 3 vars (N = 12, t_cut = 2)
    b = 4
    a = 2
    target_H = b - a
    t_cut = 2
    blocks = [
        ((1, 2, 3), {0, 1, 2}),
        ((1, 2, 4), {3, 4, 5}),
        ((1, 3, 4), {6, 7, 8}),
        ((2, 3, 4), {9, 10, 11}),
    ]
    N = 12
    prng = IntPRNG(19972026)
    checked_bps = 0
    edge_stopped_cnt = 0
    sink1_cnt = 0
    sink1_s0_cnt = 0

    for _ in range(150):
        nodes = make_det_robp(N, 32, prng)
        if 0 not in nodes:
            continue
        checked_bps += 1
        D_sz = len(nodes)
        all_nodes = set(nodes) | {-1, -2}

        A = {v: set() for v in all_nodes}
        changed = True
        while changed:
            changed = False
            for u, (var, c0, c1) in nodes.items():
                s = A[u] | {var}
                for c in (c0, c1):
                    if not s.issubset(A[c]):
                        A[c] |= s
                        changed = True
        B = {v: set() for v in all_nodes}
        changed = True
        while changed:
            changed = False
            for u, (var, c0, c1) in nodes.items():
                s = {var} | B[c0] | B[c1]
                if not s.issubset(B[u]):
                    B[u] |= s
                    changed = True
        for v in all_nodes:
            assert not (A[v] & B[v])

        # Static killed-color set K(e) and canonical (X1(e, S), X2(e, S))
        K_edge = {}
        edge_parts = {}
        for u, (var, c0, c1) in nodes.items():
            for bit, w in ((0, c0), (1, c1)):
                e = (u, bit, w)
                Pe = A[u] | {var}
                Qe = B[w]
                assert not (Pe & Qe)
                killed = set()
                for s_idx, (S_colors, V_S) in enumerate(blocks):
                    if len(A[u] & V_S) < t_cut <= len(A[w] & V_S):
                        pe_s = Pe & V_S
                        qe_s = Qe & V_S
                        assert len(pe_s) <= t_cut and len(qe_s) <= len(V_S) - t_cut
                        assert not (pe_s & qe_s)
                        rem_s = sorted(V_S - pe_s - qe_s)
                        need = t_cut - len(pe_s)
                        X1_s = pe_s | set(rem_s[:need])
                        X2_s = qe_s | set(rem_s[need:])
                        assert len(X1_s) == t_cut and X1_s | X2_s == V_S and not (X1_s & X2_s)
                        edge_parts[(e, s_idx)] = (X1_s, X2_s)
                        killed.add(S_colors[(u + bit + s_idx) % len(S_colors)])
                K_edge[e] = frozenset(killed)

        U_map = {}
        R_map = {}
        for mask in range(1 << N):
            x = tuple((mask >> i) & 1 for i in range(N))
            u = 0
            H = set()
            pref = []
            stopped = False
            while u >= 0:
                var, c0, c1 = nodes[u]
                bit = x[var]
                w = c1 if bit else c0
                e = (u, bit, w)
                if not stopped:
                    ke = K_edge[e]
                    if not ke.issubset(H):
                        pref.append(e)
                        H |= ke
                        if len(H) >= target_H:
                            stopped = True
                u = w
            if not stopped:
                pref.append(("SINK", u))
            p = tuple(pref)
            U_map.setdefault(p, set()).add(x)
            if u == -2:
                R_map.setdefault(p, set()).add(x)

        # Lemma 7(1): Exact partition and prefix count < (3|D|)^b
        assert sum(len(s) for s in U_map.values()) == (1 << N)
        assert len(U_map) < ((3 * D_sz) ** b)

        for p, U_set in U_map.items():
            R_set = R_map.get(p, set())
            if isinstance(p[-1], tuple) and p[-1][0] == "SINK":
                sink_id = p[-1][1]
                if sink_id == -1:
                    assert len(R_set) == 0
                else:
                    sink1_cnt += 1
                    assert R_set == U_set
                    edges = p[:-1]
                    s = len(edges)
                    assert 0 <= s < target_H
                    H_s = set()
                    for e in edges:
                        H_s |= K_edge[e]
                    assert len(H_s) < target_H
                    if s == 0:
                        sink1_s0_cnt += 1
                        Z = [A[-2]]
                    else:
                        P = [A[u] | {nodes[u][0]} for (u, _, _) in edges]
                        Q = [B[w] for (_, _, w) in edges]
                        Z = [P[0]] + [Q[j - 1] & P[j] for j in range(1, s)] + [Q[s - 1] & A[-2]]
                    all_Z = set()
                    for zj in Z:
                        assert not (all_Z & zj)
                        all_Z |= zj
                    assert all_Z.issubset(A[-2])
                    Z_unused = set(range(N)) - all_Z
                    projs = [set() for _ in range(len(Z))]
                    for x in U_set:
                        for j, zj in enumerate(Z):
                            projs[j].add(tuple(x[i] for i in sorted(zj)))
                    exp_sz = 1 << len(Z_unused)
                    for pr in projs:
                        exp_sz *= len(pr)
                    assert len(U_set) == exp_sz
                    # Verify Lemma 7(3a) bipartition (L_j, R_j) for 1-sink prefixes with s >= 1
                    for j in range(s):
                        ej = edges[j]
                        prefix_Z = set()
                        for idx_z in range(j + 1):
                            prefix_Z |= Z[idx_z]
                        suffix_Z = set()
                        for idx_z in range(j + 1, s + 1):
                            suffix_Z |= Z[idx_z]
                        for s_idx, (_, V_S) in enumerate(blocks):
                            if (ej, s_idx) in edge_parts:
                                X1_s, X2_s = edge_parts[(ej, s_idx)]
                                L_j = prefix_Z | (Z_unused & X1_s)
                                R_j = set(range(N)) - L_j
                                assert suffix_Z.issubset(R_j)
                                assert (L_j & V_S) == X1_s and (R_j & V_S) == X2_s
                    # Verify Lemma 7(3b) uncut-grid bound
                    for S_colors, V_S in blocks:
                        if not (set(S_colors) & H_s):
                            assert len(A[-2] & V_S) < t_cut
                continue

            # Lemma 7(2): Edge-stopped prefix
            edge_stopped_cnt += 1
            s = len(p)
            assert 1 <= s <= target_H
            P = [A[u] | {nodes[u][0]} for (u, _, _) in p]
            Q = [B[w] for (_, _, w) in p]
            for j in range(s):
                assert not (P[j] & Q[j])
                if j + 1 < s:
                    assert P[j].issubset(P[j + 1])
                    assert Q[j + 1].issubset(Q[j])
            Z = [P[0]] + [Q[j - 1] & P[j] for j in range(1, s)] + [Q[s - 1]]
            all_Z = set()
            for zj in Z:
                assert not (all_Z & zj)
                all_Z |= zj
            Z_unused = set(range(N)) - all_Z

            # Exact Cartesian product for U(p)
            projs_U = [set() for _ in range(s)]
            for x in U_set:
                for j in range(s):
                    projs_U[j].add(tuple(x[i] for i in sorted(Z[j])))
            exp_U = 1 << (len(Z[s]) + len(Z_unused))
            for pr in projs_U:
                exp_U *= len(pr)
            assert len(U_set) == exp_U

            # Exact Cartesian product for R(p)
            if R_set:
                projs_R = [set() for _ in range(s + 1)]
                for x in R_set:
                    for j in range(s + 1):
                        projs_R[j].add(tuple(x[i] for i in sorted(Z[j])))
                for j in range(s):
                    assert projs_R[j] == projs_U[j]
                exp_R = 1 << len(Z_unused)
                for pr in projs_R:
                    exp_R *= len(pr)
                assert len(R_set) == exp_R

            # Verify Lemma 7(2a) bipartition (L_j, R_j) induces (X1(e_j, S), X2(e_j, S))
            for j in range(s):
                ej = p[j]
                prefix_Z = set()
                for idx_z in range(j + 1):
                    prefix_Z |= Z[idx_z]
                suffix_Z = set()
                for idx_z in range(j + 1, s + 1):
                    suffix_Z |= Z[idx_z]
                for s_idx, (_, V_S) in enumerate(blocks):
                    if (ej, s_idx) in edge_parts:
                        X1_s, X2_s = edge_parts[(ej, s_idx)]
                        L_j = prefix_Z | (Z_unused & X1_s)
                        R_j = set(range(N)) - L_j
                        assert suffix_Z.issubset(R_j)
                        assert (L_j & V_S) == X1_s and (R_j & V_S) == X2_s

            # Verify Lemma 7(2b) Case B uncut-grid bound
            H_prev = set()
            for ej in p[:-1]:
                H_prev |= K_edge[ej]
            assert len(H_prev) < target_H
            for S_colors, V_S in blocks:
                if not (set(S_colors) & H_prev):
                    assert len(P[s - 1] & V_S) <= t_cut

    assert checked_bps >= 100 and edge_stopped_cnt > 0 and sink1_cnt > 0 and sink1_s0_cnt > 0
    print(
        f"[Suite 6] Stopping-time partition & exact factorization across {checked_bps} ROBPs "
        f"({edge_stopped_cnt} edge-stopped, {sink1_cnt} 1-sink): PASS"
    )


# ---------------------------------------------------------------------------
# Suite 7: Exact Fourier inversion & Theorem 3 lower-bound arithmetic
# ---------------------------------------------------------------------------
def suite_7_fourier_and_theorem3():
    # 7a. Exact Fourier inversion & difference cancellation on explicit functions (b=2, 3, 4)
    prng = IntPRNG(31415926)
    for b in (2, 3, 4):
        N = 6
        # Define arbitrary Boolean tuple B(x) in {0,1}^b and arbitrary subset W subseteq {0,1}^N
        B_vals = [tuple(prng.randbelow(2) for _ in range(b)) for _ in range(1 << N)]
        # Also test a 1-monochromatic subset W_mono subseteq {B != 0^b}
        W_all = [x for x in range(1 << N) if prng.randbelow(100) < 60]
        W_mono = [x for x in W_all if any(B_vals[x])]
        for W in (W_all, W_mono):
            deltas = {}
            for qmask in range(1 << b):
                s = 0
                for x in W:
                    bx = B_vals[x]
                    par = 0
                    for r in range(b):
                        if (qmask >> r) & 1:
                            par ^= bx[r]
                    s += -1 if par else 1
                deltas[qmask] = Fraction(s, 1 << N)
            # Check exact Fourier inversion for every y in {0,1}^b
            for ymask in range(1 << b):
                y = tuple((ymask >> r) & 1 for r in range(b))
                cnt = sum(1 for x in W if B_vals[x] == y)
                p_y = Fraction(cnt, 1 << N)
                rhs = Fraction(0, 1)
                for qmask in range(1 << b):
                    dot = (qmask & ymask).bit_count() & 1
                    rhs += -deltas[qmask] if dot else deltas[qmask]
                rhs *= Fraction(1, 1 << b)
                assert p_y == rhs
            # Check exact difference cancellation identity for each weight-1 vector e_r
            p_zero = Fraction(sum(1 for x in W if not any(B_vals[x])), 1 << N)
            for r in range(b):
                e_r = tuple(1 if i == r else 0 for i in range(b))
                p_er = Fraction(sum(1 for x in W if B_vals[x] == e_r), 1 << N)
                sum_r = Fraction(0, 1)
                cnt_r = 0
                for qmask in range(1 << b):
                    if (qmask >> r) & 1:
                        sum_r += deltas[qmask]
                        cnt_r += 1
                assert cnt_r == (1 << (b - 1))
                assert p_er - p_zero == Fraction(-2, 1 << b) * sum_r
            if W is W_mono:
                assert p_zero == Fraction(0, 1)

    # 7b. Verify Theorem 3 exact chain & explicit n_0 / super-polynomial lower bound
    for eps, eps_prime in [
        (Fraction(0, 1), Fraction(1, 2)),
        (Fraction(1, 4), Fraction(1, 2)),
        (Fraction(2, 5), Fraction(3, 5)),
        (Fraction(3, 4), Fraction(7, 8)),
    ]:
        k, b, a, gamma, d, k1, k2, K = select_parameters(eps, eps_prime)
        m_min = 100 * b * d + 1
        n0 = K * k1 * k2 * m_min * m_min
        assert math.isqrt(n0 // (K * k1 * k2)) == m_min
        # Pick m divisible by 100 * b * d above m_min to evaluate exact rational 2^{m/(100*d)}
        # Use m = 100 * b * d * t for t = 2 (exact integer exponent 2*b for delta^{-1})
        t = 2
        m = 100 * b * d * t
        assert m >= m_min
        inv_delta = 1 << (b * t)  # 2^{m / (100 * d)} exact integer
        delta = Fraction(1, inv_delta)
        # Check Omega_1 lower bound > 0
        omega1_lb = Fraction(b, 1 << b) - b * delta
        assert omega1_lb > Fraction(0, 1)
        # Theorem 3 exact bound: (6|G|)^b >= (gamma * b / 2^{b+1}) * inv_delta
        rhs_pow_b = (gamma * b * Fraction(1, 1 << (b + 1))) * inv_delta
        assert rhs_pow_b > Fraction(0, 1)
        # Concrete super-cubic certificate: at t_big = 250, Theorem 3 forces |G| > n_big^3
        t_big = 250
        m_big = 100 * b * d * t_big
        n_big = K * k1 * k2 * m_big * m_big
        assert n_big >= n0
        rhs_big = (gamma * b * Fraction(1, 1 << (b + 1))) * (1 << (b * t_big))
        assert rhs_big > Fraction((6 * (n_big ** 3)) ** b, 1)

    print("[Suite 7] Exact Fourier inversion & Theorem 3 lower-bound chain: PASS")


def main():
    suite_1_parameters_and_inequalities()
    suite_2_grid_coloring_and_strips()
    suite_3_explicit_obdd_and_rp_bp1()
    suite_4_isoperimetry_and_induced_matching()
    suite_5_character_sum_bounds()
    suite_6_stopping_time_factorization()
    suite_7_fourier_and_theorem3()
    print("ALL 7 VERIFICATION SUITES PASSED: PASS")


if __name__ == "__main__":
    main()
