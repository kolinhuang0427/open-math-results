"""Independent zero-float verifier for targets/cfhmsw-1105.0791-cra-unbounded/PROOF.md.

Written strictly from primary source (arXiv:1105.0791v2, cgta.tex) and PROOF.md
before reading verify.py. Uses only Python stdlib int/Fraction (zero floats, zero /).
"""

from collections import deque
from fractions import Fraction
import random


def is_connected_cra(pts: list[int], radii) -> bool:
    n = len(pts)
    adj = [[] for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            if radii[i] + radii[j] >= abs(pts[i] - pts[j]):
                adj[i].append(j)
                adj[j].append(i)
    seen = {0}
    q = deque([0])
    while q:
        u = q.popleft()
        for w in adj[u]:
            if w not in seen:
                seen.add(w)
                q.append(w)
    return len(seen) == n


def dp_1d_cra(pts: list[int]):
    """Exact O(m D) DP from PROOF.md §4 (Theorem 2)."""
    pts = sorted(pts)
    assert pts[0] == 0
    m = len(pts)
    D = pts[-1]
    inf = 2 * D + 1
    dp = [inf] * (2 * D + 1)
    parent = [None] * (2 * D + 1)
    # Init: single disk covering [0, b] => 2p <= b
    j = 0
    for b in range(2 * D + 1):
        while j + 1 < m and 2 * pts[j + 1] <= b:
            j += 1
        dp[b] = b - pts[j]
        parent[b] = (None, j, dp[b])
    # Transitions
    for b in range(D):
        base = dp[b]
        if base >= inf:
            continue
        for idx, p in enumerate(pts):
            if p <= b:
                continue
            b2 = 2 * p - b
            cand = base + (p - b)
            if cand < dp[b2]:
                dp[b2] = cand
                parent[b2] = (b, idx, p - b)
    best_b = min(range(D, 2 * D + 1), key=lambda x: dp[x])
    best_cost = dp[best_b]
    # Reconstruct radii
    radii = [0] * m
    cur = best_b
    while cur is not None:
        prev, idx, rad = parent[cur]
        assert radii[idx] == 0
        radii[idx] = rad
        cur = prev
    assert sum(radii) == best_cost
    assert is_connected_cra(pts, radii)
    return best_cost, radii


def brute_opt_trees_1d(pts: list[int]) -> int:
    """Exact OPT over ALL spanning trees of K_m via exact fractional LP? No, 1D integer radius brute force
    for small D (<= 14) or Cayley spanning-tree enumeration + exact tree-DP / shift check."""
    # For small m (<= 5), enumerate all labeled spanning trees via Prufer codes, and solve exact min sum r
    # s.t. r >= 0, r_u + r_v >= |p_u - p_v| for {u, v} in T using Lemma 1? Even simpler:
    # For ANY tree T, root at 0 and observe OPT(T) equals min over r_0 in [0..D] — wait, even simpler,
    # pure int DP on tree? For a path/tree of m<=5, enumerate all r_i in 0..D? No, solve exact tree LP via
    # 1D concavity on r_0 (min sum r_i as function of root radius r_0 in Fraction)!
    # Better yet: exact 2-colorable (bipartite!) TU matrix! Every tree is bipartite, so its edge-incidence
    # matrix is totally unimodular -> vertex optima are EXACT integers, found by exact min/max intervals!
    m = len(pts)
    def prufer_to_edges(seq):
        deg = [1] * m
        for v in seq:
            deg[v] += 1
        edges = []
        for v in seq:
            for u in range(m):
                if deg[u] == 1:
                    edges.append((u, v))
                    deg[u] -= 1
                    deg[v] -= 1
                    break
        rem = [u for u in range(m) if deg[u] == 1]
        edges.append((rem[0], rem[1]))
        return edges

    def tree_opt(edges):
        # For a bipartite tree, shift all odd vertices down by t and even vertices up by t:
        # exact OPT on T is min over r in Z_{>=0}^m with r_u+r_v >= d(u,v).
        # Because m<=5, solve exact piecewise-linear convex 1-var minimization via bottom-up DP of slopes!
        # Even simpler for m<=5: every optimal tree solution is determined by a tight spanning-subtree;
        # we simply check r_u + r_v == d(u,v) along the tree from each choice of r_0 in {0..D}!
        adj = [[] for _ in range(m)]
        for u, v in edges:
            d = abs(pts[u] - pts[v])
            adj[u].append((v, d))
            adj[v].append((u, d))
        # Bipartite 2-coloring of tree
        col = [-1] * m
        col[0] = 0
        q = deque([0])
        order = [0]
        par = [-1] * m
        while q:
            u = q.popleft()
            for w, _ in adj[u]:
                if col[w] == -1:
                    col[w] = 1 - col[u]
                    par[w] = u
                    order.append(w)
                    q.append(w)
        # Note: optimal r on a tree with r_u + r_v >= d_e can be computed by simple integer brute force over
        # r_0 in 0..D? Wait: r_i at non-zero degree vertices: since T is TU, we only need breakpoints!
        # For small D (<= 20), bottom-up tree DP on r_u in 0..D is 5 lines and 100% exact!
        D = pts[-1]
        def solve_node(u):
            # Returns list dp[rv] = min subtree cost given r[u] = rv for rv in 0..D
            children = [(w, d) for w, d in adj[u] if w != par[u]]
            res = [rv for rv in range(D + 1)]
            for w, d in children:
                cd = solve_node(w)
                # suffix min of cd from k..D
                suf = [0] * (D + 2)
                suf[D + 1] = 10 ** 9
                for k in range(D, -1, -1):
                    suf[k] = cd[k] if cd[k] < suf[k + 1] else suf[k + 1]
                for rv in range(D + 1):
                    need = d - rv
                    if need < 0:
                        need = 0
                    res[rv] += suf[need]
            return res
        return min(solve_node(0))

    if m == 2:
        return pts[1] - pts[0]
    best = 10 ** 9
    total_seqs = m ** (m - 2)
    for code in range(total_seqs):
        seq = []
        tmp = code
        for _ in range(m - 2):
            seq.append(tmp % m)
            tmp //= m
        val = tree_opt(prufer_to_edges(seq))
        if val < best:
            best = val
    return best


def reduce_subset_sum(a_list: list[int], S: int):
    n = len(a_list)
    assert n >= 1 and all(a > 0 for a in a_list)
    A = sum(a_list)
    assert 0 <= S <= A
    B = 16 * A
    b_ref = [0] + [(1 << i) * B for i in range(1, n + 1)]
    c_ref = [None] + [B] + [3 * (1 << (i - 2)) * B for i in range(2, n + 1)]
    for i in range(1, n + 1):
        assert 2 * c_ref[i] - b_ref[i] == b_ref[i - 1]
    D = (1 << n) * B + 2 * S
    K = D // 2
    assert 2 * K == D
    twins = []
    pts = [0, D]
    for i in range(1, n + 1):
        sign = 1 if ((n - i) % 2 == 0) else -1
        p0 = c_ref[i]
        p1 = c_ref[i] + sign * a_list[i - 1]
        twins.append((p0, p1))
        pts.extend([p0, p1])
    # Verify Lemma 2 strict level separation
    assert len(set(pts)) == 2 * n + 2
    prev_hi = 0
    for p0, p1 in twins:
        lo, hi = (p0, p1) if p0 < p1 else (p1, p0)
        assert prev_hi < lo < hi
        prev_hi = hi
    assert prev_hi < D
    assert D <= ((1 << n) * 16 + 2) * A
    return sorted(pts), twins, b_ref, c_ref, D, K


def solve_subset_sum_exact(a_list, S):
    n = len(a_list)
    for mask in range(1 << n):
        tot = sum(a_list[i] for i in range(n) if (mask >> i) & 1)
        if tot == S:
            return [(mask >> i) & 1 for i in range(n)]
    return None


def check_lemma1_tree_shift():
    rng = random.Random(20261213)
    for _ in range(20):
        m = rng.randint(2, 7)
        pts = sorted({0} | {rng.randint(1, 30) for _ in range(m - 1)})
        m = len(pts)
        if m < 2:
            continue
        Delta = pts[-1]
        # Build fractional connected radius assignment on random path/tree
        r_frac = [Fraction(0)] * m
        for i in range(m - 1):
            d = Fraction(pts[i + 1] - pts[i])
            alpha = Fraction(rng.randint(1, 9), 10)
            r_frac[i] = max(r_frac[i], d * alpha)
            r_frac[i + 1] = max(r_frac[i + 1], d * (1 - alpha))
        orig_sum = sum(r_frac)
        # Apply Lemma 1 bottom-up tree shift on path 0-1-...-(m-1) rooted at 0
        r_new = list(r_frac)
        # Leaves: m-1
        r_new[m - 2] += r_new[m - 1]
        r_new[m - 1] = Fraction(0)
        for u in range(m - 2, 0, -1):
            mu = max(Fraction(0), Fraction(pts[u + 1] - pts[u]) - r_new[u + 1])
            assert mu.denominator == 1 and 0 <= mu <= Delta and r_new[u] >= mu
            delta = r_new[u] - mu
            r_new[u] = mu
            r_new[u - 1] += delta
        m0 = max(Fraction(0), Fraction(pts[1] - pts[0]) - r_new[1])
        assert m0.denominator == 1 and 0 <= m0 <= Delta and r_new[0] >= m0
        r_new[0] = m0
        assert all(x.denominator == 1 and 0 <= x <= Delta for x in r_new)
        assert sum(r_new) <= orig_sum
        assert is_connected_cra(pts, r_new)
    print("  Lemma 1 bottom-up integer shift (20 random fractional instances): PASS")


def check_theorem2_vs_brute():
    rng = random.Random(1105)
    cases = [
        [0, 1],
        [0, 5, 10],
        [0, 1, 2, 10],
        [0, 3, 7, 8, 20],
        [0, 1, 4, 9, 16],
        [0, 2, 3, 15, 18],
    ]
    for _ in range(50):
        m = rng.randint(2, 5)
        D = rng.randint(m, 18)
        inner = sorted(rng.sample(range(1, D), m - 2))
        cases.append([0] + inner + [D])
    for pts in cases:
        dp_cost, dp_rad = dp_1d_cra(pts)
        br_cost = brute_opt_trees_1d(pts)
        assert dp_cost == br_cost, f"pts={pts}: dp={dp_cost} != brute={br_cost}"
    print(f"  Theorem 2 O(mD) DP vs exact all-spanning-trees OPT: {len(cases)}/{len(cases)} PASS")


def check_theorem1_reduction():
    instances = [
        ([5], 0),
        ([5], 5),
        ([5], 3),
        ([3, 7], 0),
        ([3, 7], 3),
        ([3, 7], 7),
        ([3, 7], 10),
        ([3, 7], 5),
        ([1, 1, 100], 2),
        ([1, 1, 100], 50),
        ([1, 1, 100], 101),
        ([4, 9, 15, 22], 24),
        ([4, 9, 15, 22], 25),
        ([2, 3, 5, 11, 23], 18),
        ([2, 3, 5, 11, 23], 19),
    ]
    for a_list, S in instances:
        pts, twins, b_ref, c_ref, D, K = reduce_subset_sum(a_list, S)
        sol = solve_subset_sum_exact(a_list, S)
        # Completeness check (Lemma 3)
        if sol is not None:
            b = [0]
            u_seq = []
            for i, x in enumerate(sol):
                ui = twins[i][x]
                u_seq.append(ui)
                b.append(2 * ui - b[-1])
            assert b[-1] == D
            rmap = {p: 0 for p in pts}
            for i, ui in enumerate(u_seq):
                rad = ui - b[i]
                assert rad >= 14 * sum(a_list) > a_list[i] > 0
                rmap[ui] = rad
            rads = [rmap[p] for p in pts]
            assert sum(rads) == K
            assert is_connected_cra(pts, rads)
        # Exact optimality check via O(mD) DP (only for small D <= 25000)
        if D <= 25000:
            opt_c, _ = dp_1d_cra(pts)
            assert (opt_c <= K) == (sol is not None), f"a={a_list}, S={S}: opt={opt_c}, K={K}, sol={sol}"
            if sol is not None:
                assert opt_c == K
            else:
                assert opt_c > K
    print(f"  Theorem 1 Subset Sum -> 1D/path CRA (Lemmas 2-4 vs exact DP): {len(instances)}/{len(instances)} PASS")


def main():
    check_lemma1_tree_shift()
    check_theorem2_vs_brute()
    check_theorem1_reduction()
    print("CHECK-3 ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
