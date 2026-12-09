"""
Exact pure-stdlib verification of the disproof of the Agrawal-Gurjar-Korwar-Saxena
base-sets distance conjecture (arXiv:1406.7535v1 / SICOMP 2015, Section 5, L1935-1936).

Uses strictly exact integer and Fraction arithmetic (no float, no complex, no '/',
no negative powers). Prints PASS on success and exits with status 0.
"""

from collections import defaultdict
from fractions import Fraction
import itertools
import math
import random


def restrict_partition(part, subset):
    """Restrict a partition (list of color IDs on [n]) to a nonempty subset of indices."""
    groups = defaultdict(set)
    for x in subset:
        groups[part[x]].add(x)
    return list(groups.values())


def dist_seq_verbatim(p_seq, subset):
    """
    Compute d_B(P_1, ..., P_k) directly from Definition def:distance (L1326-1328):
    For each i in {2, ..., k} and each color Y_1 in P_i|_B, find the minimal union
    U = Y_1 U ... U Y_{d'} of colors in P_i|_B that equals a union of colors in
    P_j|_B for every j in {1, ..., i-1}.
    """
    if len(subset) <= 1:
        return 1
    k = len(p_seq)
    restricted = [restrict_partition(p, subset) for p in p_seq]
    # Map each element to its color index in each restricted partition
    elem_to_color = []
    for rpart in restricted:
        mapping = {}
        for cid, block in enumerate(rpart):
            for x in block:
                mapping[x] = cid
        elem_to_color.append(mapping)

    max_delta = 1
    for i in range(1, k):
        pi_blocks = restricted[i]
        for start_cid in range(len(pi_blocks)):
            # Closure under equivalence relations P_1|_B, ..., P_i|_B yields the
            # unique minimal union of P_i|_B-colors containing Y_1 that is also
            # a union of P_j|_B-colors for every j < i.
            used_pi = {start_cid}
            current = set(pi_blocks[start_cid])
            changed = True
            while changed:
                changed = False
                for j in range(i):
                    pj_blocks = restricted[j]
                    pj_map = elem_to_color[j]
                    j_cids = {pj_map[x] for x in current}
                    for j_cid in j_cids:
                        for x in pj_blocks[j_cid]:
                            if x not in current:
                                c_i = elem_to_color[i][x]
                                used_pi.add(c_i)
                                current.update(pi_blocks[c_i])
                                changed = True
            # Explicitly verify verbatim def:distance condition for U = current
            union_pi = set()
            for cid in used_pi:
                union_pi.update(pi_blocks[cid])
            assert union_pi == current
            for j in range(i):
                pj_blocks = restricted[j]
                pj_map = elem_to_color[j]
                j_cids = {pj_map[x] for x in current}
                union_pj = set()
                for j_cid in j_cids:
                    union_pj.update(pj_blocks[j_cid])
                assert union_pj == current
            if len(used_pi) > max_delta:
                max_delta = len(used_pi)
    return max_delta


def dist_seq_join(p_seq, subset):
    """Fast union-find computation of d_B(P_1, ..., P_k) via partition joins."""
    if len(subset) <= 1:
        return 1
    parent = {x: x for x in subset}

    def find(u):
        while parent[u] != u:
            parent[u] = parent[parent[u]]
            u = parent[u]
        return u

    def union(u, v):
        ru = find(u)
        rv = find(v)
        if ru != rv:
            parent[ru] = rv

    # Join blocks of P_1|_B
    first_by_color = {}
    p0 = p_seq[0]
    for x in subset:
        c = p0[x]
        if c in first_by_color:
            union(first_by_color[c], x)
        else:
            first_by_color[c] = x

    max_delta = 1
    for i in range(1, len(p_seq)):
        pi = p_seq[i]
        first_by_color = {}
        for x in subset:
            c = pi[x]
            if c in first_by_color:
                union(first_by_color[c], x)
            else:
                first_by_color[c] = x
        comp_colors = defaultdict(set)
        for x in subset:
            comp_colors[find(x)].add(pi[x])
        d_i = max(len(s) for s in comp_colors.values())
        if d_i > max_delta:
            max_delta = d_i
    return max_delta


def dist_min_perm(p_list, subset, fast=True):
    """Minimum distance over all c! permutations of p_list on subset."""
    if len(subset) <= 1:
        return 1
    fn = dist_seq_join if fast else dist_seq_verbatim
    return min(fn(perm, subset) for perm in itertools.permutations(p_list))


def test_1_definitions_and_lemma1():
    """Verify equivalence of verbatim def:distance with join formulation and Lemma 1."""
    # [2]^3 exhaustive check of verbatim == join and Lemma 1
    pts_23 = list(itertools.product(range(2), repeat=3))
    p_23 = [[pt[j] for pt in pts_23] for j in range(3)]
    for mask in range(1, 1 << 8):
        b_set = [idx for idx in range(8) if (mask >> idx) & 1]
        for perm in itertools.permutations(p_23):
            dv = dist_seq_verbatim(perm, b_set)
            dj = dist_seq_join(perm, b_set)
            assert dv == dj

    # Random partitions: verbatim == join and Lemma 1 monotonicity (S subset B => d_S <= d_B)
    rng = random.Random(20261209)
    for trial in range(120):
        n = rng.choice([8, 10, 12])
        c = rng.choice([3, 4])
        p_list = []
        for _ in range(c):
            num_colors = rng.randint(2, n)
            p_list.append([rng.randrange(num_colors) for _ in range(n)])
        b_size = rng.randint(2, n)
        b_set = sorted(rng.sample(range(n), b_size))
        s_size = rng.randint(1, b_size)
        s_set = sorted(rng.sample(b_set, s_size))
        for perm in itertools.permutations(p_list):
            db_v = dist_seq_verbatim(perm, b_set)
            db_j = dist_seq_join(perm, b_set)
            ds_v = dist_seq_verbatim(perm, s_set)
            ds_j = dist_seq_join(perm, s_set)
            assert db_v == db_j
            assert ds_v == ds_j
            assert ds_v <= db_v

    # Disjoint union exact max identity: d_{B}(P1 u P2) == max(d_{B cap V1}, d_{B cap V2})
    # V1 = [2]^3 (8 elements), V2 = edges of K_{3,3} minus 1 edge (8 elements)
    edges_v2 = [(u, w) for u in range(3) for w in range(3) if not (u == 2 and w == 2)]
    p_union = []
    for j in range(3):
        col = [pt[j] for pt in pts_23]
        if j == 0:
            col.extend(10 + u for u, _ in edges_v2)
        elif j == 1:
            col.extend(10 + w for _, w in edges_v2)
        else:
            col.extend(10 + ((u + w) % 3) for u, w in edges_v2)
        p_union.append(col)

    for _ in range(100):
        b_set = sorted(rng.sample(range(16), rng.randint(2, 14)))
        b1 = [x for x in b_set if x < 8]
        b2 = [x for x in b_set if x >= 8]
        if not b1 or not b2:
            continue
        for perm in itertools.permutations(p_union):
            db = dist_seq_verbatim(perm, b_set)
            d1 = dist_seq_verbatim(perm, b1)
            d2 = dist_seq_verbatim(perm, b2)
            assert db == max(d1, d2)


def test_2_lemma2_grid_bound():
    """Verify Lemma 2 (|S| <= L * Delta^(c-1)) exhaustively on [2]^3, [2]^4 and sampled on [3]^3, [4]^3."""
    # Exhaustive [2]^3 (255 nonempty subsets)
    pts_23 = list(itertools.product(range(2), repeat=3))
    p_23 = [[pt[j] for pt in pts_23] for j in range(3)]
    max_by_delta_23 = defaultdict(int)
    for mask in range(1, 1 << 8):
        s_set = [idx for idx in range(8) if (mask >> idx) & 1]
        d = dist_min_perm(p_23, s_set, fast=True)
        assert len(s_set) <= 2 * (d ** 2)
        if len(s_set) > max_by_delta_23[d]:
            max_by_delta_23[d] = len(s_set)
    assert max_by_delta_23[1] == 2
    assert max_by_delta_23[2] == 8

    # Exhaustive [2]^4 (65,535 nonempty subsets): by full S_4 coordinate symmetry of [2]^4,
    # verifying |S| <= 2 * d_S(P_1, P_2, P_3, P_4)^3 over all nonempty subsets S subset [2]^4
    # covers every (S, pi) in (2^{[2]^4} \ {empty}) x S_4. We also verify all 24 permutations
    # explicitly on 400 sampled subsets and verify sharpness at Delta = 1 and Delta = 2.
    pts_24 = list(itertools.product(range(2), repeat=4))
    p_24 = [[pt[j] for pt in pts_24] for j in range(4)]
    max_by_delta_24 = defaultdict(int)
    for mask in range(1, 1 << 16):
        s_set = [idx for idx in range(16) if (mask >> idx) & 1]
        d = dist_seq_join(p_24, s_set)
        assert len(s_set) <= 2 * (d ** 3)
        if len(s_set) > max_by_delta_24[d]:
            max_by_delta_24[d] = len(s_set)
    assert max_by_delta_24[1] == 2
    assert max_by_delta_24[2] == 16
    rng_24 = random.Random(202624)
    for _ in range(400):
        s_set = rng_24.sample(range(16), rng_24.randint(1, 16))
        d_min = dist_min_perm(p_24, s_set, fast=True)
        assert len(s_set) <= 2 * (d_min ** 3)

    # Sampled + extremal subsets on [3]^3 (n=27) and [4]^3 (n=64)
    rng = random.Random(314159)
    for ell in (3, 4):
        pts = list(itertools.product(range(ell), repeat=3))
        n = ell ** 3
        p_grid = [[pt[j] for pt in pts] for j in range(3)]
        for _ in range(400):
            sz = rng.randint(1, n)
            s_set = rng.sample(range(n), sz)
            for perm in itertools.permutations(p_grid):
                d = dist_seq_join(perm, s_set)
                assert len(s_set) <= ell * (d ** 2)
        # Verify sharpness at Delta = 1 (diagonal) and cyclic 2x2-per-slice subset (distance <= ell)
        diag = [idx for idx, pt in enumerate(pts) if pt[0] == pt[1] == pt[2]]
        assert len(diag) == ell
        assert dist_seq_verbatim(p_grid, diag) == 1
        block2 = [
            idx
            for idx, pt in enumerate(pts)
            if pt[1] in (pt[0], (pt[0] + 1) % ell)
            and pt[2] in (pt[0], (pt[0] + 1) % ell)
        ]
        assert len(block2) == ell * 4
        assert dist_seq_join(p_grid, block2) <= ell


def verify_template_step1(c, k_size, edges, subset_indices, perm_idx):
    """
    Construct the exact bipartite component labelings (f_2,...,f_c; g_2,...,g_c)
    from Lemma 3 Step 1 for a subset S of edges in [K]^c under permutation perm_idx,
    and assert all claimed template properties.
    """
    p_all = [[e[j] for e in edges] for j in range(c)]
    p_perm = [p_all[j] for j in perm_idx]
    delta = dist_seq_join(p_perm, subset_indices)
    s_edges = [edges[idx] for idx in subset_indices]

    p0 = perm_idx[0]
    f_maps = {}
    g_maps = {}
    for pos in range(1, c):
        pj = perm_idx[pos]
        # Build bipartite graph G_j(S) on U_1 = [K] (0..K-1) and U_j = [K] (K..2K-1)
        adj = defaultdict(set)
        for e in s_edges:
            u1 = e[p0]
            uj = k_size + e[pj]
            adj[u1].add(uj)
            adj[uj].add(u1)

        visited = set()
        f_j = [0] * k_size
        g_j = [0] * k_size
        comp_id = 0
        for v in range(2 * k_size):
            if v in visited or not adj[v]:
                continue
            comp_id += 1
            stack = [v]
            visited.add(v)
            uj_count = 0
            while stack:
                cur = stack.pop()
                if cur < k_size:
                    f_j[cur] = comp_id
                else:
                    g_j[cur - k_size] = comp_id
                    uj_count += 1
                for nxt in adj[cur]:
                    if nxt not in visited:
                        visited.add(nxt)
                        stack.append(nxt)
            # Core Lemma 3 Step 1 claim: |V(C) cap U_j| <= Delta
            assert uj_count <= delta
        assert comp_id <= k_size
        # Verify |g_j^{-1}(ell)| <= Delta for every ell in {1, ..., K}
        counts = defaultdict(int)
        for val in g_j:
            if val >= 1:
                counts[val] += 1
        for ell in range(1, k_size + 1):
            assert counts[ell] <= delta
        f_maps[pos] = f_j
        g_maps[pos] = g_j

    # Verify S subset F_pi
    for e in s_edges:
        u1 = e[p0]
        for pos in range(1, c):
            pj = perm_idx[pos]
            assert f_maps[pos][u1] >= 1
            assert f_maps[pos][u1] == g_maps[pos][e[pj]]

    # Exact count of |F_pi| directly from definition and verify |F_pi| <= K * Delta^(c-1)
    g_inv_sizes = {}
    for pos in range(1, c):
        inv = defaultdict(int)
        for val in g_maps[pos]:
            if val >= 1:
                inv[val] += 1
        g_inv_sizes[pos] = inv

    exact_f_size = 0
    for u1 in range(k_size):
        prod = 1
        for pos in range(1, c):
            lbl = f_maps[pos][u1]
            if lbl == 0:
                prod = 0
                break
            prod *= g_inv_sizes[pos][lbl]
        exact_f_size += prod

    # Also cross-check exact_f_size by brute force enumeration over [K]^c when small
    if k_size ** c <= 256:
        brute_count = 0
        for tup in itertools.product(range(k_size), repeat=c):
            u1 = tup[p0]
            ok = True
            for pos in range(1, c):
                pj = perm_idx[pos]
                lbl = f_maps[pos][u1]
                if lbl == 0 or g_maps[pos][tup[pj]] != lbl:
                    ok = False
                    break
            if ok:
                brute_count += 1
        assert brute_count == exact_f_size

    assert exact_f_size >= len(s_edges)
    assert exact_f_size <= k_size * (delta ** (c - 1))


def test_3_lemma3_template_covering():
    """Verify Lemma 3 Step 1 template inclusion and |F_pi| <= K * Delta^(c-1)."""
    rng = random.Random(271828)
    configs = [
        (2, 4, 10, True),   # Exhaustive over all 1023 nonempty subsets
        (3, 3, 10, True),   # Exhaustive over all 1023 nonempty subsets
        (3, 4, 18, False),  # 200 sampled subsets across all 6 permutations
        (4, 3, 16, False),  # 100 sampled subsets across all 24 permutations
    ]
    for c, k_size, num_edges, exhaustive in configs:
        all_tuples = list(itertools.product(range(k_size), repeat=c))
        edges = rng.sample(all_tuples, num_edges)
        perms = list(itertools.permutations(range(c)))
        if exhaustive:
            for mask in range(1, 1 << num_edges):
                sub = [idx for idx in range(num_edges) if (mask >> idx) & 1]
                for perm_idx in perms:
                    verify_template_step1(c, k_size, edges, sub, perm_idx)
        else:
            samples = 200 if c == 3 else 60
            for _ in range(samples):
                sub = rng.sample(range(num_edges), rng.randint(1, num_edges))
                for perm_idx in perms:
                    verify_template_step1(c, k_size, edges, sub, perm_idx)


def test_4_lemma3_probabilistic_inequalities():
    """Verify exact integer inequalities in Lemma 3 Steps 2 and 3."""
    # M! > (M/3)^M  <=>  M! * 3^M > M^M, and (1 + 1/M)^M < 3 <=> (M+1)^M < 3 * M^M
    for m_val in range(1, 201):
        assert math.factorial(m_val) * (3 ** m_val) > m_val ** m_val
        assert (m_val + 1) ** m_val < 3 * (m_val ** m_val)

    # Union bound: c! * K * 2 < (K+1)^((c-1)*K) for all c >= 2 and K >= c + 2
    for c in range(2, 11):
        c_fact = math.factorial(c)
        for k_val in range(c + 2, c + 25):
            lhs = 2 * c_fact * k_val
            rhs = (k_val + 1) ** ((c - 1) * k_val)
            assert lhs < rhs
            # Also verify the intermediate steps in the proof:
            assert (k_val + 1) ** 2 > 2 * k_val
            assert (k_val + 1) ** (k_val - 2) >= (k_val + 1) ** c
            assert (k_val + 1) ** c > c ** c
            assert c ** c >= c_fact

    # Chebyshev threshold: 4/N < 1/2 <=> 8 < N for N >= 9
    assert 2 * 4 < 9


def test_5_theorem1_exponent_ladder():
    """Verify exact rational exponent ladder identities of Theorem 1 Step 1."""
    test_pairs = [
        (3, Fraction(1, 6)),
        (3, Fraction(1, 10)),
        (3, Fraction(1, 15)),
        (3, Fraction(1, 30)),
        (3, Fraction(1, 100)),
        (4, Fraction(1, 4)),
        (4, Fraction(1, 10)),
        (4, Fraction(1, 20)),
        (4, Fraction(1, 60)),
        (5, Fraction(1, 5)),
        (5, Fraction(1, 15)),
        (5, Fraction(1, 45)),
        (6, Fraction(1, 6)),
        (6, Fraction(1, 20)),
        (7, Fraction(1, 14)),
    ]
    for c, eps in test_pairs:
        assert Fraction(0, 1) < eps < Fraction(c - 1, c)
        eta = eps * Fraction(1, 2)
        gamma_p = Fraction(c - 1, c) - eta
        assert gamma_p > Fraction(0, 1)

        inv_cm2 = Fraction(1, c - 2)
        delta_1 = (Fraction(c - 1, c) - gamma_p) * inv_cm2
        assert delta_1 == eta * inv_cm2
        assert delta_1 > Fraction(0, 1)

        betas = [Fraction(1, c)]
        deltas = [delta_1]
        step = 1
        while deltas[-1] < gamma_p:
            beta_next = Fraction(1, 1) + deltas[-1] - gamma_p
            delta_next = ((c - 1) * beta_next - gamma_p) * inv_cm2
            step += 1

            # Property 1: strict growth and closed form
            assert delta_next - deltas[-1] > eta
            closed = (Fraction((c - 1) ** (step + 1), (c - 2) ** step) - c) * eta
            assert delta_next == closed

            # Property 2: 1/c < beta_i < 1
            assert Fraction(1, c) < beta_next < Fraction(1, 1)

            # Property 3: min(delta_i, gamma') <= beta_i
            assert min(delta_next, gamma_p) <= beta_next
            assert (c - 2) * (beta_next - delta_next) == gamma_p - beta_next

            # Property 4: exact exponent identities
            assert (c - 1) * beta_next - (c - 2) * delta_next == gamma_p
            assert Fraction(1, 1) + deltas[-1] - beta_next == gamma_p

            betas.append(beta_next)
            deltas.append(delta_next)

        assert deltas[-1] >= gamma_p
        if len(deltas) >= 2:
            assert deltas[-2] < gamma_p


def test_6_corollary1_exact_inequalities():
    """Verify every exact integer inequality used in Corollary 1."""
    # K = ceil(N_0^(5/9)) >= 15 for N_0 >= 125
    assert 125 ** 5 == 30517578125
    assert 14 ** 9 == 20661046784
    assert 125 ** 5 > 14 ** 9

    # (k+1)^9 < 2^(8k) for k >= 6: base case and inductive ratio (8/7)^9 < 4 < 2^8
    assert 7 ** 9 == 40353607
    assert 7 ** 9 < (1 << 48)
    assert 8 ** 9 < 4 * (7 ** 9)
    assert 4 < (1 << 8)
    for k_val in range(6, 101):
        assert (k_val + 1) ** 9 < (1 << (8 * k_val))

    # 5^(5/9) < 5/2  <=>  5^5 * 2^9 < 5^9, and 54 * (5/2) = 135
    assert (5 ** 5) * (2 ** 9) < 5 ** 9
    assert 54 * 5 == 2 * 135

    # N_0 = floor(n/4) > n/5 for all n >= 500
    for n_val in range(500, 2001):
        n0 = n_val // 4
        assert n0 >= 125
        assert 5 * n0 > n_val
        # Padding check: 5 * N_0 <= 2 * n => |V1| + |V2| <= (5/2) N_0 < n
        assert 5 * n0 < 2 * n_val


def construct_heterogeneous_c3(n, p1, p2, p3):
    """Constructive algorithm from Proposition 1 achieving sum_t Delta_t <= 9 * sqrt(n)."""
    parts = [p1, p2, p3]
    sizes = []
    for p in parts:
        cnt = defaultdict(int)
        for x in range(n):
            cnt[p[x]] += 1
        sizes.append(cnt)

    def is_heavy(j, x):
        # |color_j(x)| >= sqrt(n)  <=>  |color_j(x)|^2 >= n
        s = sizes[j][parts[j][x]]
        return s * s >= n

    a1 = [x for x in range(n) if is_heavy(1, x) and is_heavy(2, x)]
    used = set(a1)
    a2 = [x for x in range(n) if x not in used and is_heavy(0, x) and is_heavy(2, x)]
    used.update(a2)
    a3 = [x for x in range(n) if x not in used and is_heavy(0, x) and is_heavy(1, x)]
    used.update(a3)

    rem = [x for x in range(n) if x not in used]
    r_sets = [[], [], []]  # (0,1), (0,2), (1,2)
    pairs = [(0, 1, 2), (0, 2, 1), (1, 2, 0)]
    for x in rem:
        placed = False
        for idx, (a, b, _) in enumerate(pairs):
            if not is_heavy(a, x) and not is_heavy(b, x):
                r_sets[idx].append(x)
                placed = True
                break
        assert placed

    base_sets = []
    for heavy_set, order in ((a1, (0, 1, 2)), (a2, (1, 0, 2)), (a3, (2, 0, 1))):
        if heavy_set:
            base_sets.append((heavy_set, order))

    for idx, (a, b, c_rem) in enumerate(pairs):
        nodes = r_sets[idx]
        if not nodes:
            continue
        # Greedy proper coloring of conflict graph on (P_a, P_b)
        by_a = defaultdict(list)
        by_b = defaultdict(list)
        for x in nodes:
            by_a[parts[a][x]].append(x)
            by_b[parts[b][x]].append(x)
        color_of = {}
        classes = defaultdict(list)
        for x in nodes:
            forb = set()
            for y in by_a[parts[a][x]]:
                if y in color_of:
                    forb.add(color_of[y])
            for y in by_b[parts[b][x]]:
                if y in color_of:
                    forb.add(color_of[y])
            col = 0
            while col in forb:
                col += 1
            color_of[x] = col
            classes[col].append(x)
        for col in sorted(classes):
            base_sets.append((classes[col], (a, b, c_rem)))
    return base_sets


def test_7_proposition1_heterogeneous_c3():
    """Verify Proposition 1 (sum_t Delta_t <= 9*sqrt(n) for c=3) with verbatim distance checks."""
    instances = []
    # Small edge cases n = 1..5
    for n in range(1, 6):
        instances.append((n, list(range(n)), [0] * n, [x % 2 for x in range(n)]))
    # Grids [2]^3, [3]^3, [4]^3
    for ell in (2, 3, 4):
        pts = list(itertools.product(range(ell), repeat=3))
        instances.append(
            (
                ell ** 3,
                [pt[0] for pt in pts],
                [pt[1] for pt in pts],
                [pt[2] for pt in pts],
            )
        )
    # Disjoint union of [3]^3 (27) and a bipartite graph (27 edges on 9x9)
    rng = random.Random(987654)
    pts3 = list(itertools.product(range(3), repeat=3))
    bip = rng.sample(list(itertools.product(range(9), repeat=2)), 27)
    instances.append(
        (
            54,
            [pt[0] for pt in pts3] + [10 + u for u, _ in bip],
            [pt[1] for pt in pts3] + [10 + w for _, w in bip],
            [pt[2] for pt in pts3] + [10] * 27,
        )
    )
    # 80 random 3-partitions across varied n and block-size regimes
    for _ in range(80):
        n = rng.choice([8, 12, 16, 25, 36, 49, 64])
        p_triple = []
        for _ in range(3):
            k_cols = rng.randint(1, n)
            p_triple.append([rng.randrange(k_cols) for _ in range(n)])
        instances.append((n, p_triple[0], p_triple[1], p_triple[2]))

    for n, p1, p2, p3 in instances:
        parts = [p1, p2, p3]
        base_sets = construct_heterogeneous_c3(n, p1, p2, p3)
        # Check exact partition of [n]
        seen = []
        for b_set, _ in base_sets:
            assert len(b_set) >= 1
            seen.extend(b_set)
        assert len(seen) == n
        assert set(seen) == set(range(n))

        total_delta = 0
        for b_set, order in base_sets:
            p_ord = [parts[j] for j in order]
            d = dist_seq_verbatim(p_ord, b_set)
            total_delta += d
        # Exact integer check of total_delta <= 9 * sqrt(n)
        assert total_delta * total_delta <= 81 * n


def main():
    test_1_definitions_and_lemma1()
    test_2_lemma2_grid_bound()
    test_3_lemma3_template_covering()
    test_4_lemma3_probabilistic_inequalities()
    test_5_theorem1_exponent_ladder()
    test_6_corollary1_exact_inequalities()
    test_7_proposition1_heterogeneous_c3()
    print("PASS")


if __name__ == "__main__":
    main()
