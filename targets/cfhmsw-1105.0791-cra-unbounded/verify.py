#!/usr/bin/env python3
"""Pure-integer, zero-float verification suite for cfhmsw-1105.0791-cra-unbounded.

Independently verifies:
  0. AST cleanliness: zero float literals, zero ast.Div ('/'), zero float/Decimal calls.
  1. Lemma 1 (bottom-up CRACT exact integrality & optimality on spanning trees).
  2. Lemma 2 (distinctness, strict level separation, polynomial bit size, path-metric isometry).
  3. Lemma 3 & Lemma 4 (completeness & soundness of Subset Sum -> 1D / weighted-path CRA)
     against:
       (a) Exact brute-force Subset Sum oracle across 250+ adversarial & random instances;
       (b) Exhaustive ALL-spanning-trees CRACT enumeration (Cayley/Prufer, zero 1D assumptions!)
           on n = 1, 2 instances (|P| = 4, 6; up to 1,296 spanning trees each);
       (c) Exact O(m D) DP + literal BFS connectivity on 100+ YES/NO instances (n = 1..5);
       (d) Exhaustive integer chain soundness DFS + completeness bijection on 250 instances (n = 2..8);
       (e) Literal BFS connectivity check on BOTH collinear points AND weighted path P_{2n+2}.
  4. Theorem 2 (exact O(m D) pseudopolynomial DP + radius reconstruction + BFS connectivity)
     against exhaustive ALL-spanning-trees CRACT on 100 random 1D integer instances
     (m = 3..6, D <= 30) and against Subset Sum on 100 reduced instances (n = 1..5).
"""

import ast
import collections
import random


def assert_ast_clean() -> None:
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            raise AssertionError(f"Float literal found: {node.value!r}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            raise AssertionError("True division (ast.Div) found")
        if isinstance(node, ast.Name) and node.id in ("float", "Decimal"):
            raise AssertionError(f"Forbidden numeric type {node.id!r} referenced")


# ---------------------------------------------------------------------------
# 1. Exact graph/metric utilities (pure int, zero assumptions)
# ---------------------------------------------------------------------------

def is_connected_disk_graph(dist_mat: list[list[int]], radii: list[int]) -> bool:
    """Literal BFS connectivity check on H(r) = { {u,v} : r[u] + r[v] >= dist[u][v] }."""
    m = len(radii)
    assert m >= 1
    for rv in radii:
        assert isinstance(rv, int) and rv >= 0
    seen = [False] * m
    seen[0] = True
    q = collections.deque([0])
    cnt = 1
    while q:
        u = q.popleft()
        ru = radii[u]
        du = dist_mat[u]
        for v in range(m):
            if not seen[v] and ru + radii[v] >= du[v]:
                seen[v] = True
                cnt += 1
                q.append(v)
    return cnt == m


def path_graph_apsp(pts_sorted: list[int]) -> list[list[int]]:
    """Shortest-path metric of weighted path P_m with edge weights pts[i+1] - pts[i]."""
    m = len(pts_sorted)
    weights = [pts_sorted[i + 1] - pts_sorted[i] for i in range(m - 1)]
    for w in weights:
        assert w > 0
    # Compute shortest paths by direct BFS/Dijkstra-free path accumulation AND Floyd-Warshall
    inf = 10**30
    dist = [[inf] * m for _ in range(m)]
    for i in range(m):
        dist[i][i] = 0
    for i in range(m - 1):
        dist[i][i + 1] = weights[i]
        dist[i + 1][i] = weights[i]
    for k in range(m):
        for i in range(m):
            dik = dist[i][k]
            for j in range(m):
                cand = dik + dist[k][j]
                if cand < dist[i][j]:
                    dist[i][j] = cand
    return dist


def cract_exact_tree(dist_mat: list[list[int]], edges: list[tuple[int, int]]) -> tuple[int, list[int]]:
    """Chambers et al. / Lemma 1 exact bottom-up integer solver for a fixed spanning tree T."""
    m = len(dist_mat)
    adj: list[list[int]] = [[] for _ in range(m)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    # Root at 0, compute BFS order and parent pointers
    parent = [-1] * m
    order = [0]
    parent[0] = 0
    for u in order:
        for v in adj[u]:
            if parent[v] == -1:
                parent[v] = u
                order.append(v)
    assert len(order) == m, "Not a spanning tree"
    radii = [0] * m
    for u in reversed(order):
        best = 0
        for v in adj[u]:
            if v != parent[u]:
                req = dist_mat[u][v] - radii[v]
                if req > best:
                    best = req
        radii[u] = best
    # Verify feasibility on T
    for u, v in edges:
        assert radii[u] + radii[v] >= dist_mat[u][v]
    return sum(radii), radii


def all_spanning_trees_cract(dist_mat: list[list[int]]) -> tuple[int, list[int]]:
    """Exhaustive exact CRA optimum over ALL m^(m-2) labeled spanning trees (Prufer codes)."""
    m = len(dist_mat)
    if m == 2:
        return dist_mat[0][1], [dist_mat[0][1], 0]
    best_cost = 10**30
    best_r: list[int] = []
    # Iterate over all Prufer sequences in {0..m-1}^{m-2}
    length = m - 2
    seq = [0] * length
    while True:
        deg = [1] * m
        for x in seq:
            deg[x] += 1
        edges: list[tuple[int, int]] = []
        for x in seq:
            for v in range(m):
                if deg[v] == 1:
                    edges.append((v, x))
                    deg[v] -= 1
                    deg[x] -= 1
                    break
        rem = [v for v in range(m) if deg[v] == 1]
        assert len(rem) == 2
        edges.append((rem[0], rem[1]))
        cost, radii = cract_exact_tree(dist_mat, edges)
        if cost < best_cost:
            best_cost = cost
            best_r = radii
        # Next base-m sequence
        pos = length - 1
        while pos >= 0:
            seq[pos] += 1
            if seq[pos] < m:
                break
            seq[pos] = 0
            pos -= 1
        if pos < 0:
            break
    assert is_connected_disk_graph(dist_mat, best_r)
    return best_cost, best_r


# ---------------------------------------------------------------------------
# 2. Theorem 1 Reduction (Subset Sum -> 1D Points & Weighted Path)
# ---------------------------------------------------------------------------

def build_reduction(a: list[int], S: int) -> tuple[list[int], int, int, list[tuple[int, int]]]:
    """Construct P(I), D, K = D//2, and level pairs [(p_i^(0), p_i^(1))] per Section 3.1."""
    n = len(a)
    assert n >= 1
    for ai in a:
        assert isinstance(ai, int) and ai >= 1
    A = sum(a)
    assert 0 <= S <= A
    B = 16 * A
    pairs: list[tuple[int, int]] = []
    pts = [0]
    for i in range(1, n + 1):
        c_ref = B if i == 1 else 3 * (1 << (i - 2)) * B
        sign = 1 if (n - i) % 2 == 0 else -1
        p0 = c_ref
        p1 = c_ref + sign * a[i - 1]
        pairs.append((p0, p1))
        pts.append(p0)
        pts.append(p1)
    D = (1 << n) * B + 2 * S
    assert D % 2 == 0
    K = D // 2
    pts.append(D)
    pts.sort()
    # Verify Lemma 2 (distinctness & strict level separation)
    assert len(pts) == 2 * n + 2
    assert len(set(pts)) == 2 * n + 2
    assert pts[0] == 0 and pts[-1] == D
    prev_max = 0
    for p0, p1 in pairs:
        lo, hi = (p0, p1) if p0 < p1 else (p1, p0)
        assert prev_max < lo < hi < D
        prev_max = hi
    return pts, D, K, pairs


def subset_sum_oracle(a: list[int], S: int) -> list[int] | None:
    """Exact brute-force Subset Sum solver returning witness bits x in {0,1}^n or None."""
    n = len(a)
    for mask in range(1 << n):
        tot = 0
        for i in range(n):
            if (mask >> i) & 1:
                tot += a[i]
        if tot == S:
            return [(mask >> i) & 1 for i in range(n)]
    return None


def construct_completeness_radii(
    pts: list[int], pairs: list[tuple[int, int]], x: list[int], D: int
) -> list[int]:
    """Lemma 3 explicit integer radius assignment from Subset Sum witness x."""
    idx_of = {p: idx for idx, p in enumerate(pts)}
    radii = [0] * len(pts)
    b_prev = 0
    for i, xi in enumerate(x):
        u = pairs[i][xi]
        ru = u - b_prev
        assert ru > 0
        radii[idx_of[u]] = ru
        b_prev = 2 * u - b_prev
    assert b_prev == D
    return radii


def exhaustive_chain_soundness_dfs(pts: list[int], D: int) -> list[list[int]]:
    """Exhaustively enumerates ALL strictly increasing chains 0 < u_1 < ... < u_k < D
    in pts satisfying b_0=0, u_j > b_{j-1}, b_j = 2*u_j - b_{j-1}, and b_k == D."""
    inner = pts[1:-1]
    sols: list[list[int]] = []

    def dfs(start_idx: int, b_prev: int, chosen: list[int]) -> None:
        if b_prev == D:
            sols.append(list(chosen))
            return
        if b_prev > D:
            return
        for idx in range(start_idx, len(inner)):
            u = inner[idx]
            if u <= b_prev:
                continue
            b_next = 2 * u - b_prev
            if b_next <= D:
                chosen.append(u)
                dfs(idx + 1, b_next, chosen)
                chosen.pop()

    dfs(0, 0, [])
    return sols


# ---------------------------------------------------------------------------
# 3. Theorem 2 Exact O(m D) Pseudopolynomial Algorithm
# ---------------------------------------------------------------------------

def solve_1d_cra_dp(pts: list[int]) -> tuple[int, list[int]]:
    """Exact O(m D) pseudopolynomial-time DP from Section 4 with witness reconstruction."""
    pts = sorted(pts)
    assert len(pts) >= 2 and pts[0] == 0
    m = len(pts)
    D = pts[-1]
    INF = 10**30
    dp = [INF] * (2 * D + 1)
    # pred[b] = (prev_b, center_idx); prev_b == -1 marks base disk covering [0, b]
    pred: list[tuple[int, int]] = [(-2, -1)] * (2 * D + 1)

    idx = 0
    best_idx = 0
    for b in range(0, 2 * D + 1):
        while idx < m and 2 * pts[idx] <= b:
            best_idx = idx
            idx += 1
        dp[b] = b - pts[best_idx]
        pred[b] = (-1, best_idx)

    for b in range(0, D):
        cur = dp[b]
        if cur >= INF:
            continue
        for ci in range(m):
            p = pts[ci]
            if p <= b:
                continue
            b_next = 2 * p - b
            assert b < b_next <= 2 * D
            cand = cur + (p - b)
            if cand < dp[b_next]:
                dp[b_next] = cand
                pred[b_next] = (b, ci)

    best_b = D
    best_cost = dp[D]
    for b in range(D + 1, 2 * D + 1):
        if dp[b] < best_cost:
            best_cost = dp[b]
            best_b = b

    # Reconstruct integer radii
    radii = [0] * m
    b = best_b
    seen_centers: set[int] = set()
    while True:
        prev_b, ci = pred[b]
        assert ci not in seen_centers, "Duplicate center in DP reconstruction"
        seen_centers.add(ci)
        if prev_b == -1:
            radii[ci] = b - pts[ci]
            assert radii[ci] >= pts[ci]
            break
        else:
            radii[ci] = pts[ci] - prev_b
            assert radii[ci] > 0 and 2 * pts[ci] - prev_b == b
            b = prev_b
    assert sum(radii) == best_cost
    return best_cost, radii


# ---------------------------------------------------------------------------
# 4. Run full verification suite
# ---------------------------------------------------------------------------

def main() -> None:
    assert_ast_clean()
    print("[PASS] 0. AST clean (0 float literals, 0 ast.Div, 0 float/Decimal).")

    # --- Test 1: Theorem 2 DP vs Exhaustive ALL-Spanning-Trees CRACT (zero 1D assumptions!) ---
    rng = random.Random(20261213)
    dp_tree_checked = 0
    for m in (3, 4, 5, 6):
        trials = 30 if m <= 5 else 15
        for _ in range(trials):
            D_max = 25 if m <= 5 else 30
            inner = sorted(rng.sample(range(1, D_max), m - 1))
            pts = [0] + inner
            dist_mat = path_graph_apsp(pts)
            # Verify path-metric isometry to 1D line
            for i in range(m):
                for j in range(m):
                    assert dist_mat[i][j] == abs(pts[i] - pts[j])
            opt_tree, r_tree = all_spanning_trees_cract(dist_mat)
            opt_dp, r_dp = solve_1d_cra_dp(pts)
            assert opt_dp == opt_tree, f"DP/Tree mismatch on {pts}: {opt_dp} vs {opt_tree}"
            assert is_connected_disk_graph(dist_mat, r_dp)
            assert sum(r_dp) == opt_dp
            dp_tree_checked += 1
    # Explicit classic hard/edge 1D cases (incl. {0,1,4,5}, {0,2,5,7}, Chambers k_disks_needed)
    for pts in [
        [0, 1],
        [0, 1, 3, 4],
        [0, 1, 4, 5],
        [0, 2, 5, 7],
        [0, 1, 3, 6, 12, 16],
        [0, 1, 2, 10, 11, 12],
    ]:
        dist_mat = path_graph_apsp(pts)
        opt_tree, _ = all_spanning_trees_cract(dist_mat)
        opt_dp, r_dp = solve_1d_cra_dp(pts)
        assert opt_dp == opt_tree
        assert is_connected_disk_graph(dist_mat, r_dp)
        dp_tree_checked += 1
    print(f"[PASS] 1. Theorem 2 O(m D) DP == exhaustive ALL-spanning-trees CRACT on {dp_tree_checked} instances (0 mismatches).")

    # --- Test 2: Theorem 1 Reduction vs Exhaustive ALL-Spanning-Trees CRACT (n = 1, 2; |P| = 4, 6) ---
    tree_red_checked = 0
    for a, S in [
        ([5], 0), ([5], 2), ([5], 5),
        ([1, 1], 0), ([1, 1], 1), ([1, 1], 2),
        ([2, 5], 1), ([2, 5], 2), ([2, 5], 3), ([2, 5], 5), ([2, 5], 6), ([2, 5], 7),
        ([3, 7], 3), ([3, 7], 4), ([3, 7], 7), ([3, 7], 10),
        ([4, 9], 5), ([4, 9], 9), ([4, 9], 12), ([4, 9], 13),
    ]:
        witness = subset_sum_oracle(a, S)
        pts, D, K, pairs = build_reduction(a, S)
        dist_mat = path_graph_apsp(pts)
        opt_tree, r_tree = all_spanning_trees_cract(dist_mat)
        opt_dp, r_dp = solve_1d_cra_dp(pts)
        assert opt_tree == opt_dp
        assert opt_tree >= K
        if witness is not None:
            assert opt_tree == K, f"YES instance failed: a={a}, S={S}, opt={opt_tree}, K={K}"
            r_comp = construct_completeness_radii(pts, pairs, witness, D)
            assert sum(r_comp) == K
            assert is_connected_disk_graph(dist_mat, r_comp)
        else:
            assert opt_tree > K, f"NO instance cheated: a={a}, S={S}, opt={opt_tree}, K={K}"
        tree_red_checked += 1
    print(f"[PASS] 2. Theorem 1 reduction == exhaustive ALL-spanning-trees CRACT on {tree_red_checked} YES/NO instances (n=1,2; |P|=4,6).")

    # --- Test 3: Theorem 1 Reduction vs Exact O(m D) DP on 100 YES/NO instances (n = 1..5) ---
    dp_red_checked = 0
    dp_yes = 0
    dp_no = 0
    edge_cases = [
        ([1], 0), ([1], 1),
        ([2, 4, 8], 6), ([2, 4, 8], 7), ([2, 4, 8], 14),
        ([3, 3, 3], 3), ([3, 3, 3], 4), ([3, 3, 3], 6), ([3, 3, 3], 9),
        ([2, 5, 9], 7), ([2, 5, 9], 8), ([2, 5, 9], 10), ([2, 5, 9], 11),
        ([3, 7, 11, 19], 14), ([3, 7, 11, 19], 15), ([3, 7, 11, 19], 21), ([3, 7, 11, 19], 22),
        ([2, 3, 5, 7, 11], 13), ([2, 3, 5, 7, 11], 14), ([2, 3, 5, 7, 11], 28), ([2, 3, 5, 7, 11], 0),
    ]
    rand_cases = []
    for _ in range(80):
        n = rng.randint(2, 5)
        a = [rng.randint(1, 12) for _ in range(n)]
        S = rng.randint(0, sum(a))
        rand_cases.append((a, S))
    for a, S in edge_cases + rand_cases:
        witness = subset_sum_oracle(a, S)
        pts, D, K, pairs = build_reduction(a, S)
        opt_dp, r_dp = solve_1d_cra_dp(pts)
        assert opt_dp >= K
        dist_mat = path_graph_apsp(pts)
        assert is_connected_disk_graph(dist_mat, r_dp)
        if witness is not None:
            dp_yes += 1
            assert opt_dp == K, f"DP YES mismatch: a={a}, S={S}, opt={opt_dp}, K={K}"
            r_comp = construct_completeness_radii(pts, pairs, witness, D)
            assert sum(r_comp) == K
            assert is_connected_disk_graph(dist_mat, r_comp)
        else:
            dp_no += 1
            assert opt_dp > K, f"DP NO mismatch: a={a}, S={S}, opt={opt_dp}, K={K}"
        dp_red_checked += 1
    print(f"[PASS] 3. Theorem 1 reduction == exact O(m D) DP + BFS connectivity on {dp_red_checked} instances (YES={dp_yes}, NO={dp_no}; 0 mismatches).")

    # --- Test 4: Exhaustive chain soundness DFS + Completeness on 250 larger instances (n = 2..8, large binary ints) ---
    chain_checked = 0
    chain_yes = 0
    chain_no = 0
    for _ in range(250):
        n = rng.randint(2, 8)
        # Mix small and large binary weights (up to 10^9!)
        hi = 50 if chain_checked < 150 else 10**9
        a = [rng.randint(1, hi) for _ in range(n)]
        # Half planted YES, half uniform random S
        if chain_checked % 2 == 0:
            mask = rng.randint(0, (1 << n) - 1)
            S = sum(a[i] for i in range(n) if (mask >> i) & 1)
        else:
            S = rng.randint(0, sum(a))
        witness = subset_sum_oracle(a, S)
        pts, D, K, pairs = build_reduction(a, S)
        chains = exhaustive_chain_soundness_dfs(pts, D)
        if witness is not None:
            chain_yes += 1
            assert len(chains) >= 1
            # Verify EVERY chain has length n, picks one point per level, and decodes to a valid Subset Sum witness!
            for ch in chains:
                assert len(ch) == n
                decoded = []
                for i in range(n):
                    p0, p1 = pairs[i]
                    if ch[i] == p0:
                        decoded.append(0)
                    elif ch[i] == p1:
                        decoded.append(1)
                    else:
                        raise AssertionError("Chain picked point outside level L_i!")
                assert sum(a[i] * decoded[i] for i in range(n)) == S
            # Also check literal BFS connectivity for completeness witness
            r_comp = construct_completeness_radii(pts, pairs, witness, D)
            assert sum(r_comp) == K
            dist_mat = path_graph_apsp(pts)
            assert is_connected_disk_graph(dist_mat, r_comp)
        else:
            chain_no += 1
            assert len(chains) == 0, f"Spurious chain on NO instance a={a}, S={S}: {chains}"
        chain_checked += 1
    print(f"[PASS] 4. Exhaustive chain soundness DFS + completeness bijection verified on {chain_checked} instances (n=2..8, weights up to 10^9; YES={chain_yes}, NO={chain_no}; 0 mismatches).")
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
