#!/usr/bin/env python3
"""Exact zero-float mechanical verifier for targets/gopalan-2006-sat-diameter-exponent/.

Checks:
1. Suite 1: Exact variable/clause counts (N_K = 3K - 2, m_2 = 4, m_K = 7K - 11 for K >= 3),
   clause arities in {2, 3}, and strictly distinct variables inside every clause for K = 2..25.
2. Suite 2: Exhaustive exact BFS verification of G(phi_{2K}) and G(psi_{2K}) for K = 2..5
   (N = 4, 7, 10, 13 variables): confirms G(phi_{2K}) path length == 2^{K+1} - 2,
   every solution of psi_{2K} projects to a solution of phi_{2K}, G(psi_{2K}) is globally
   connected, and dist_{G(psi_{2K})}(s*, t*) >= 2^{K+1} - 2 >= 2^K.
3. Suite 3: Exact inductive witness path construction (Lemma 3) for K = 2..8, checking
   every state satisfies psi_{2K}, every step has Hamming distance exactly 1, and
   the path reaches t*_{2K} from s*_{2K} in at least 2^{K+1} - 2 steps.
4. Suite 4: Exact faithful expression verification over S = {R_NAE} (Corollary 3.3 / Figure 1(b))
   for K = 2 (N_nae = 8 vars, exhaustive BFS) and K = 3 (N_nae = 15 vars, exact exhaustive BFS),
   confirming global connectivity and min_dist >= 2^{K+1} - 2.
"""

from collections import deque


def build_gkmp_quadratic_formula(K):
    clauses = []
    for j in range(1, K + 1):
        a, b = 2 * j - 2, 2 * j - 1
        clauses.append(((a, False), (b, True)))
    for j in range(2, K + 1):
        a, b = 2 * j - 2, 2 * j - 1
        for i in range(0, 2 * j - 4):
            clauses.append(((a, True), (b, False), (i, False)))
        clauses.append(((a, True), (b, False), (2 * j - 4, True)))
        clauses.append(((a, True), (b, False), (2 * j - 3, True)))
    return 2 * K, clauses


def build_linear_3cnf(K):
    assert K >= 2
    num_x = 2 * K
    num_z = K - 2
    N = num_x + num_z

    def z_idx(j):
        return num_x + (j - 1)

    clauses = []
    for j in range(1, K + 1):
        a, b = 2 * j - 2, 2 * j - 1
        clauses.append(((a, False), (b, True)))

    for j in range(1, K - 1):
        z = z_idx(j)
        a, b = 2 * j - 2, 2 * j - 1
        clauses.append(((z, False), (a, False)))
        clauses.append(((z, False), (b, False)))
        if j >= 2:
            clauses.append(((z, False), (z_idx(j - 1), True)))

    for j in range(2, K + 1):
        a, b = 2 * j - 2, 2 * j - 1
        clauses.append(((a, True), (b, False), (2 * j - 4, True)))
        clauses.append(((a, True), (b, False), (2 * j - 3, True)))
        if j >= 3:
            clauses.append(((a, True), (b, False), (z_idx(j - 2), True)))

    return N, clauses


def eval_cnf(clauses, assign_bits):
    for cl in clauses:
        ok = False
        for var, sign in cl:
            val = (assign_bits >> var) & 1
            if (val == 1) == sign:
                ok = True
                break
        if not ok:
            return False
    return True


def bfs_component_diameter(N, clauses, start_state):
    sat_set = set()
    for mask in range(1 << N):
        if eval_cnf(clauses, mask):
            sat_set.add(mask)
    assert start_state in sat_set

    def bfs(src):
        dist = {src: 0}
        dq = deque([src])
        far = src
        while dq:
            u = dq.popleft()
            far = u
            for b in range(N):
                v = u ^ (1 << b)
                if v in sat_set and v not in dist:
                    dist[v] = dist[u] + 1
                    dq.append(v)
        return dist, far

    d1, end1 = bfs(start_state)
    d2, end2 = bfs(end1)
    return len(sat_set), len(d1), d2[end2], d1


def test_suite_1_syntax_and_counts():
    for K in range(2, 26):
        N, clauses = build_linear_3cnf(K)
        assert N == 3 * K - 2
        expected_m = 4 if K == 2 else 7 * K - 11
        assert len(clauses) == expected_m, f"K={K}: {len(clauses)} != {expected_m}"
        for cl in clauses:
            assert len(cl) in (2, 3)
            vars_in_cl = [v for v, _ in cl]
            assert len(set(vars_in_cl)) == len(vars_in_cl), f"Repeated var in {cl}"
            for v in vars_in_cl:
                assert 0 <= v < N
    print("Suite 1 (Lemma 1 exact variable/clause counts & distinct variables for K=2..25): PASS")


def test_suite_2_exhaustive_bfs():
    for K in range(2, 6):
        nq, cl_q = build_gkmp_quadratic_formula(K)
        N, cl_lin = build_linear_3cnf(K)
        t_q = (1 << (2 * K - 2)) | (1 << (2 * K - 1))
        total_q, comp_q, diam_q, dist_q = bfs_component_diameter(nq, cl_q, 0)
        assert comp_q == total_q == (1 << (K + 1)) - 1
        assert dist_q[t_q] == diam_q == (1 << (K + 1)) - 2

        total_sat, comp_size, diam_lin, dist_lin = bfs_component_diameter(N, cl_lin, 0)
        assert comp_size == total_sat  # Globally connected
        assert t_q in dist_lin
        # Projection soundness: every solution of psi_{2K} projects to a solution of phi_{2K}
        mask_x = (1 << (2 * K)) - 1
        for st in dist_lin:
            assert eval_cnf(cl_q, st & mask_x)
        assert dist_lin[t_q] >= (1 << (K + 1)) - 2 >= (1 << K)
        assert diam_lin >= dist_lin[t_q]
    print("Suite 2 (Lemma 2 & 3 exhaustive BFS K=2..5: projection soundness, connectivity, dist >= 2^{K+1}-2): PASS")


def build_inductive_path(K):
    """Exact inductive path from s*_{2K} to t*_{2K} in G(psi_{2K}) (Lemma 3)."""
    if K == 2:
        return [
            0b0000,  # (0,0,0,0)
            0b0010,  # (0,1,0,0)
            0b0011,  # (1,1,0,0)
            0b1011,  # (1,1,0,1)
            0b1111,  # (1,1,1,1)
            0b1110,  # (0,1,1,1)
            0b1100,  # (0,0,1,1)
        ]
    sub = build_inductive_path(K - 1)
    # In K variables: x_0..x_{2K-3} at bits 0..2K-3, x_{2K-2}, x_{2K-1} at bits 2K-2, 2K-1,
    # z_1..z_{K-3} at bits 2K..3K-4, z_{K-2} at bit 3K-3.
    # Subproblem state `st` has x_0..x_{2K-3} in bits 0..2K-3, z_1..z_{K-3} in bits 2K-2..3K-6.
    x_mask_sub = (1 << (2 * K - 2)) - 1

    def lift(st, x_top0, x_top1, z_top):
        x_part = st & x_mask_sub
        z_part = st >> (2 * K - 2)
        return x_part | (x_top0 << (2 * K - 2)) | (x_top1 << (2 * K - 1)) | (z_part << (2 * K)) | (z_top << (3 * K - 3))

    path = [lift(st, 0, 0, 0) for st in sub]
    curr = path[-1]
    # Flip z_1..z_{K-2} sequentially 0 -> 1
    for j in range(1, K - 1):
        curr = curr ^ (1 << (2 * K + j - 1))
        path.append(curr)
    # Cross bridge: flip x_{2K-1} (bit 2K-1) 0 -> 1, then x_{2K-2} (bit 2K-2) 0 -> 1
    curr = curr ^ (1 << (2 * K - 1))
    path.append(curr)
    curr = curr ^ (1 << (2 * K - 2))
    path.append(curr)
    # Unwind z_{K-2}..z_1 sequentially 1 -> 0
    for j in range(K - 2, 0, -1):
        curr = curr ^ (1 << (2 * K + j - 1))
        path.append(curr)
    # Run reversed sub-path with x_top = (1, 1), z_top = 0
    for st in reversed(sub[:-1]):
        path.append(lift(st, 1, 1, 0))
    return path


def test_suite_3_inductive_path_witnesses():
    for K in range(2, 9):
        N, clauses = build_linear_3cnf(K)
        path = build_inductive_path(K)
        assert path[0] == 0
        assert path[-1] == ((1 << (2 * K - 2)) | (1 << (2 * K - 1)))
        for idx, st in enumerate(path):
            assert eval_cnf(clauses, st), f"K={K}, step={idx} invalid!"
            if idx > 0:
                diff = st ^ path[idx - 1]
                assert diff != 0 and (diff & (diff - 1)) == 0, f"K={K}, step={idx} non-unit Hamming step!"
        assert len(path) - 1 >= (1 << (K + 1)) - 2
    print("Suite 3 (Explicit inductive Lemma 3 witness paths for K=2..8, length >= 2^{K+1}-2): PASS")


def test_suite_4_nae_faithful_translation():
    def is_nae(a, b, c):
        return not (a == b == c)

    for K in (2, 3):
        N, cl_lin = build_linear_3cnf(K)
        cl2 = [cl for cl in cl_lin if len(cl) == 2]
        cl3 = [cl for cl in cl_lin if len(cl) == 3]
        N_nae = N + 2 * len(cl3)
        sat_nae = set()
        for mask in range(1 << N_nae):
            ok = True
            for (v1, s1), (v2, s2) in cl2:
                l1 = ((mask >> v1) & 1) if s1 else (1 - ((mask >> v1) & 1))
                l2 = ((mask >> v2) & 1) if s2 else (1 - ((mask >> v2) & 1))
                if not is_nae(l1, l2, 0):
                    ok = False
                    break
            if not ok:
                continue
            for idx, ((v1, s1), (v2, s2), (v3, s3)) in enumerate(cl3):
                l1 = ((mask >> v1) & 1) if s1 else (1 - ((mask >> v1) & 1))
                l2 = ((mask >> v2) & 1) if s2 else (1 - ((mask >> v2) & 1))
                l3 = ((mask >> v3) & 1) if s3 else (1 - ((mask >> v3) & 1))
                y1 = (mask >> (N + 2 * idx)) & 1
                y2 = (mask >> (N + 2 * idx + 1)) & 1
                if not (is_nae(l1, l2, y1) and is_nae(l2, l3, y2) and is_nae(y1, y2, 1)):
                    ok = False
                    break
            if ok:
                sat_nae.add(mask)

        start = next(m for m in sat_nae if (m & ((1 << N) - 1)) == 0)
        dist = {start: 0}
        dq = deque([start])
        while dq:
            u = dq.popleft()
            for b in range(N_nae):
                v = u ^ (1 << b)
                if v in sat_nae and v not in dist:
                    dist[v] = dist[u] + 1
                    dq.append(v)
        assert len(dist) == len(sat_nae)
        t_bits = (1 << (2 * K - 2)) | (1 << (2 * K - 1))
        min_d = min(d for st, d in dist.items() if (st & ((1 << N) - 1)) == t_bits)
        assert min_d >= (1 << (K + 1)) - 2
    print("Suite 4 (Exact R_NAE Corollary 3.3 translation K=2,3 globally connected & min_dist >= 2^{K+1}-2): PASS")


if __name__ == "__main__":
    test_suite_1_syntax_and_counts()
    test_suite_2_exhaustive_bfs()
    test_suite_3_inductive_path_witnesses()
    test_suite_4_nae_faithful_translation()
    print("PASS")
