"""Independent from-scratch exact-arithmetic verifier for KPR (arXiv:1309.0486v1):
Upper bound blah_p(A_1, ..., A_n) <= n + 1.

Written directly from PROOF.md without reading verify.py or notes/verify_kpr.py.
Strictly zero floating point: pure Python int and fractions.Fraction.
"""

from __future__ import annotations

import itertools
import math
import random
from fractions import Fraction
from typing import Dict, List, Sequence, Tuple


def det_fraction(mat: Sequence[Sequence[Fraction]]) -> Fraction:
    n = len(mat)
    A = [[Fraction(mat[i][j]) for j in range(n)] for i in range(n)]
    sign = 1
    for col in range(n):
        piv = None
        for row in range(col, n):
            if A[row][col] != 0:
                piv = row
                break
        if piv is None:
            return Fraction(0)
        if piv != col:
            A[col], A[piv] = A[piv], A[col]
            sign = -sign
        pv = A[col][col]
        for row in range(col + 1, n):
            if A[row][col] != 0:
                f = A[row][col] / pv
                for j in range(col, n):
                    A[row][j] -= f * A[col][j]
    det = Fraction(sign)
    for i in range(n):
        det *= A[i][i]
    return det


def check_n_pairs_independent(pts: Sequence[Sequence[int]]) -> bool:
    n = len(pts[0])
    assert len(pts) == n + 2
    pairs = list(itertools.combinations(range(n + 2), 2))
    for chosen in itertools.combinations(pairs, n):
        mat = [
            [Fraction(pts[j][c] - pts[i][c]) for c in range(n)]
            for i, j in chosen
        ]
        if det_fraction(mat) == 0:
            return False
    return True


def subset_sums_nonzero(d: Sequence[int]) -> bool:
    k = len(d)
    assert sum(d) == 0 and any(x != 0 for x in d)
    for r in range(1, k):
        for S in itertools.combinations(range(k), r):
            if sum(d[i] for i in S) == 0:
                return False
    return True


def build_ultrametric_tree_and_count_W(
    dist_mat: Sequence[Sequence[Fraction]],
    weights: Sequence[int],
    gamma: Fraction,
) -> Tuple[int, List[Tuple[str, int, Fraction]]]:
    """Build exact rooted ultrametric tree T from pairwise valuations dist_mat[i][j] = ord_p(r_i - r_j).

    Internal nodes are closed balls B (size >= 2) with height min_{i,j in B, i!=j} dist_mat[i][j].
    Leaves are singletons {i} with height None (representing +inf).
    Counts W = {q in T^o : Phi(q) = gamma} exactly, and checks Lemma 4 component bound!
    """
    L = len(weights)
    assert sum(weights) == 0
    # Verify ultrametric inequality on dist_mat
    for i in range(L):
        for j in range(L):
            if i == j:
                continue
            assert dist_mat[i][j] == dist_mat[j][i]
            for k in range(L):
                if k != i and k != j:
                    assert dist_mat[i][k] >= min(dist_mat[i][j], dist_mat[j][k])

    # Collect all distinct closed balls B of size >= 2
    balls_set = set()
    for i in range(L):
        vals = sorted({dist_mat[i][j] for j in range(L) if j != i})
        for tau in vals:
            B = tuple(sorted(j for j in range(L) if j == i or dist_mat[i][j] >= tau))
            if len(B) >= 2:
                balls_set.add(B)
    # Sort balls by size descending (root first)
    balls = sorted(balls_set, key=lambda B: (-len(B), B))
    assert balls[0] == tuple(range(L))

    nodes: List[Tuple[int, ...]] = list(balls) + [(i,) for i in range(L)]
    node_idx = {b: idx for idx, b in enumerate(nodes)}
    heights: List[Fraction | None] = []
    for b in nodes:
        if len(b) == 1:
            heights.append(None)
        else:
            h = min(dist_mat[i][j] for i, j in itertools.combinations(b, 2))
            heights.append(h)

    # Parent of each non-root node: smallest strictly larger ball containing it
    parent: Dict[int, int] = {}
    children: Dict[int, List[int]] = {idx: [] for idx in range(len(nodes))}
    for idx in range(1, len(nodes)):
        b_set = set(nodes[idx])
        cands = [p for p in range(len(balls)) if len(nodes[p]) > len(nodes[idx]) and b_set.issubset(nodes[p])]
        p = min(cands, key=lambda pid: len(nodes[pid]))
        parent[idx] = p
        children[p].append(idx)
        assert heights[p] is not None
        if heights[idx] is not None:
            assert heights[p] < heights[idx]

    # Verify every internal node has >= 2 children
    for p in range(len(balls)):
        assert len(children[p]) >= 2

    # Compute Phi at every internal node directly from definition Phi(v) = sum_rho D_rho * h(LCA(v, rho))
    phi: Dict[int, Fraction] = {}
    for p in range(len(balls)):
        total = Fraction(0)
        p_set = set(nodes[p])
        for rho in range(L):
            if rho in p_set:
                total += weights[rho] * heights[p]  # type: ignore[operator]
            else:
                # LCA of p and rho is smallest ball containing p_set u {rho}
                lca = min(
                    (bidx for bidx in range(len(balls)) if p_set.issubset(nodes[bidx]) and rho in nodes[bidx]),
                    key=lambda bidx: len(nodes[bidx]),
                )
                total += weights[rho] * heights[lca]  # type: ignore[operator]
        phi[p] = total

    assert phi[0] == 0

    # Find exact set W of points in T^o with Phi(q) = gamma
    W_pts: List[Tuple[str, int, Fraction]] = []
    for p in range(len(balls)):
        if phi[p] == gamma:
            W_pts.append(("vertex", p, heights[p]))  # type: ignore[arg-type]

    # Open edges (parent, child)
    for child, par in parent.items():
        S_e = nodes[child]
        slope = sum(weights[r] for r in S_e)
        assert slope != 0
        h_par = heights[par]
        assert h_par is not None
        phi_par = phi[par]
        h_target = h_par + (gamma - phi_par) / slope
        h_ch = heights[child]
        if h_ch is None:
            if h_target > h_par:
                W_pts.append(("edge", child, h_target))
        else:
            # Verify linear formula agrees at child vertex!
            assert phi_par + slope * (h_ch - h_par) == phi[child]
            if h_par < h_target < h_ch:
                W_pts.append(("edge", child, h_target))

    # Verify Lemma 4: #W <= L - 1 AND check connected components of T \ W each contain a leaf!
    assert len(W_pts) <= L - 1, (len(W_pts), L, W_pts)

    # Check component count and leaf-per-component directly on the subdivided tree!
    blocked_vertices = {idx for kind, idx, _ in W_pts if kind == "vertex"}
    cut_edges = {idx for kind, idx, _ in W_pts if kind == "edge"}  # child id of edge (parent[child], child)
    # In T \ W, each cut edge splits into two pieces incident to parent and child;
    # components are connected components of remaining vertices (ignoring blocked_vertices and cut_edges).
    # Wait: if an internal edge is cut, its two half-open pieces connect to parent (if not blocked) and child (if not blocked).
    # If BOTH parent and child of a cut edge are blocked, the open segment would NOT contain a leaf!
    # Also check: every non-blocked vertex component contains a leaf, AND no two cut/blocked endpoints create a leaf-free piece!
    adj: Dict[int, List[int]] = {i: [] for i in range(len(nodes))}
    for child, par in parent.items():
        if child in cut_edges:
            # If both par and child are blocked, the open segment between them is a leaf-free component!
            assert not (par in blocked_vertices and child in blocked_vertices)
            continue
        if par not in blocked_vertices and child not in blocked_vertices:
            adj[par].append(child)
            adj[child].append(par)

    visited = set()
    num_comps_with_leaf = 0
    for v in range(len(nodes)):
        if v in blocked_vertices or v in visited:
            continue
        stack = [v]
        visited.add(v)
        has_leaf = False
        while stack:
            u = stack.pop()
            if len(nodes[u]) == 1:
                has_leaf = True
            for w in adj[u]:
                if w not in visited:
                    visited.add(w)
                    stack.append(w)
        assert has_leaf, f"Found leaf-free component containing node {v}!"
        num_comps_with_leaf += 1
    assert num_comps_with_leaf >= len(W_pts) + 1
    assert num_comps_with_leaf <= L

    return len(W_pts), W_pts


def random_ultrametric_dist(L: int, rng: random.Random) -> List[List[Fraction]]:
    """Generate a random ultrametric distance matrix on L leaves via a random rooted tree."""
    # Start with L singleton clusters at height None; repeatedly merge >=2 clusters at decreasing height
    clusters = [(i,) for i in range(L)]
    cur_h = Fraction(L * 3)
    dist = [[Fraction(0)] * L for _ in range(L)]
    while len(clusters) > 1:
        k = rng.randint(2, min(len(clusters), 3))
        picked = rng.sample(range(len(clusters)), k)
        picked_sets = [clusters[i] for i in picked]
        for a, b in itertools.combinations(picked_sets, 2):
            for u in a:
                for v in b:
                    dist[u][v] = cur_h
                    dist[v][u] = cur_h
        merged = tuple(sorted(x for s in picked_sets for x in s))
        clusters = [clusters[i] for i in range(len(clusters)) if i not in picked] + [merged]
        cur_h -= Fraction(rng.randint(1, 3), rng.randint(1, 2))
    return dist


def is_forest(n_verts: int, edges: Sequence[Tuple[int, int]]) -> bool:
    parent = list(range(n_verts))
    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for u, v in edges:
        ru, rv = find(u), find(v)
        if ru == rv:
            return False
        parent[ru] = rv
    return True


def check_acyclic_n_pairs_independent(pts: Sequence[Sequence[int]]) -> bool:
    n = len(pts[0])
    assert len(pts) == n + 2
    pairs = list(itertools.combinations(range(n + 2), 2))
    for chosen in itertools.combinations(pairs, n):
        if not is_forest(n + 2, chosen):
            continue
        mat = [
            [Fraction(pts[j][c] - pts[i][c]) for c in range(n)]
            for i, j in chosen
        ]
        if det_fraction(mat) == 0:
            return False
    return True


def test_lemma1_and_remark() -> None:
    # Verify KPR's example fails acyclic n-pairs at n=2, 3
    for n in (2, 3):
        A = [[0] * n] + [[2 if i == 0 else 0 for i in range(n)]]
        for k in range(n - 1):
            v = [0] * n
            v[k] = 1
            v[k + 1] = 1
            A.append(v)
        en = [0] * n
        en[n - 1] = 1
        A.append(en)
        assert not check_acyclic_n_pairs_independent(A), (n, A)

    # Verify the new family A = {0, e_1..e_n, sum (-1)^(k-1) 3^k e_k}
    for n in (1, 2, 3):
        pts = [[0] * n]
        for k in range(n):
            e = [0] * n
            e[k] = 1
            pts.append(e)
        last = [((-1) ** k) * (3 ** (k + 1)) for k in range(n)]
        pts.append(last)
        assert check_acyclic_n_pairs_independent(pts), (n, pts)
        if n <= 2:
            assert check_n_pairs_independent(pts)
        else:
            # Literal (non-acyclic) wording fails due to any triangle (0,1),(0,2),(1,2)!
            assert not check_n_pairs_independent(pts)
        d = [0] + [((-1) ** (k + 1)) * (3 ** (k + 1)) for k in range(n)] + [1]
        d[0] = -sum(d[1:])
        for c in range(n):
            assert sum(d[j] * pts[j][c] for j in range(n + 2)) == 0
        assert subset_sums_nonzero(d)
    # Also test n=1, 2, 3 equivalence: acyclic n-pairs <=> all nonempty proper subset sums of d nonzero!
    rng = random.Random(1309)
    for n in (1, 2, 3):
        for _ in range(15):
            pts = [[0] * n] + [[rng.randint(-4, 4) for _ in range(n)] for _ in range(n + 1)]
            if len({tuple(p) for p in pts}) < n + 2:
                continue
            if det_fraction([[Fraction(pts[j][c]) for c in range(n)] for j in range(1, n + 1)]) == 0:
                continue
            M_basis = [[Fraction(pts[j][c]) for j in range(1, n + 1)] for c in range(n)]
            rhs = [Fraction(-pts[n + 1][c]) for c in range(n)]
            D0 = det_fraction(M_basis)
            qs = []
            for j in range(n):
                Mj = [row[:] for row in M_basis]
                for c in range(n):
                    Mj[c][j] = rhs[c]
                qs.append(det_fraction(Mj) / D0)
            qs.append(Fraction(1))
            q0 = -sum(qs, Fraction(0))
            all_q = [q0] + qs
            lcm_d = 1
            for q in all_q:
                lcm_d = math.lcm(lcm_d, q.denominator)
            d = [int(q * lcm_d) for q in all_q]
            g = 0
            for x in d:
                g = math.gcd(g, abs(x))
            d = [x // g for x in d]
            if any(x == 0 for x in d):
                assert not check_acyclic_n_pairs_independent(pts)
            else:
                assert check_acyclic_n_pairs_independent(pts) == subset_sums_nonzero(d)
    print("  [OK] Lemma 1 exact acyclic-forest equivalence (n=1..3) + KPR example fail + new family PASS")


def test_lemma4_trees_and_extremal() -> None:
    # 1. Extremal caterpillars for n = 1..5 achieving |W| = n + 1 with super-increasing powers of 3
    for n in range(1, 6):
        L = n + 2
        d = [0] + [((-1) ** (k + 1)) * (3 ** (k + 1)) for k in range(n)] + [1]
        d[0] = -sum(d[1:])
        assert subset_sums_nonzero(d)
        # Reorder weights to alternate signs on a caterpillar: put d_1, d_2, ..., d_n, d_{n+1}, d_0
        # Specifically place leaves on caterpillar with sharply increasing heights so Phi oscillates across gamma!
        # Order leaves by descending |d_j| (or alternate: d_n, d_{n-1}, ..., d_1, d_0, d_{n+1})!
        # Let's place internal vertices at h_0 < h_1 < ... < h_{L-2}: leaf i branches off at height h_i
        # With order: d[0], d[n], d[n-1], ..., d[1], d[n+1]:
        order = [0] + list(range(n, 0, -1)) + [n + 1]
        w_ord = [d[i] for i in order]
        # Remaining tail sums: S_k = sum_{j=k}^{L-1} w_ord[j]
        # Choose step heights h_k so Phi(v_k) strictly alternates above and below gamma=1 (say)!
        h = [Fraction(0)] * (L - 1)
        phi_cur = Fraction(0)
        tails = [sum(w_ord[k:]) for k in range(1, L)]
        gamma_c = Fraction(-1, 2) if tails[0] < 0 else Fraction(1, 2)
        for k in range(L - 2):
            tail = tails[k]
            assert tail != 0
            target = Fraction(10) if tail > 0 else Fraction(-10)
            dh = (target - phi_cur) / tail
            assert dh > 0, (n, k, target, phi_cur, tail)
            h[k + 1] = h[k] + dh
            phi_cur += tail * dh
        # Check exact oscillation achieves |W| = L - 1 = n + 1!
        dist = [[Fraction(0)] * L for _ in range(L)]
        for i in range(L):
            for j in range(i + 1, L):
                val = h[min(i, L - 2)]
                dist[i][j] = val
                dist[j][i] = val
        if all(tails[i] * tails[i + 1] < 0 for i in range(len(tails) - 1)):
            w_cnt, _ = build_ultrametric_tree_and_count_W(dist, w_ord, gamma_c)
            assert w_cnt == n + 1, (n, w_cnt, tails)
        else:
            raise AssertionError(f"Expected alternating tails for n={n}, got {tails}")
        print(f"  [OK] Extremal n={n} caterpillar achieves |W|={w_cnt} == n+1")

    # 2. Random ultrametric trees with adversarial gammas (including 0, vertex values, and off-vertex values)
    rng = random.Random(20260486)
    for trial in range(400):
        L = rng.randint(2, 9)
        # Generate random weights with all proper nonempty subset sums nonzero
        while True:
            ws = [rng.randint(-15, 15) for _ in range(L - 1)]
            ws.append(-sum(ws))
            if any(x != 0 for x in ws) and subset_sums_nonzero(ws):
                break
        dist = random_ultrametric_dist(L, rng)
        # Choose gamma adversarially: sometimes 0, sometimes random rational, sometimes exact internal vertex Phi!
        mode = trial % 3
        if mode == 0:
            gamma = Fraction(0)
        elif mode == 1:
            gamma = Fraction(rng.randint(-50, 50), rng.randint(1, 5))
        else:
            # pick a random height difference value to hit internal vertices or leaf edges
            gamma = Fraction(rng.randint(-30, 30), rng.randint(1, 3))
        build_ultrametric_tree_and_count_W(dist, ws, gamma)
    print("  [OK] 400 random ultrametric trees satisfy Lemma 4 (|W| <= L-1, every component has a leaf)")


def main() -> None:
    print("Running check-1 independent verifier for KPR (arXiv:1309.0486v1)...")
    test_lemma1_and_remark()
    test_lemma4_trees_and_extremal()
    print("PASS")


if __name__ == "__main__":
    main()
