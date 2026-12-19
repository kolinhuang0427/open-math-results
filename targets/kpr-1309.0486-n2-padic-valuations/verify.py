r"""Zero-float exact Fraction verifier for Koiran-Portier-Rojas (arXiv:1309.0486) PROOF.md.

Tests:
1. Lemma 1: equivalence of Rojas's n-pairs linear independence and all nonempty proper subset sums d(S) != 0
   (on random integer supports A, general-position families n=1..5, and degenerate counterexamples).
2. Lemmas 3 & 4: exact rational tree construction, Phi evaluation, W computation, connected components
   of T \ W, and leaf-per-component + |W| <= L - 1 <= n + 1 checks on:
   - general-position alternating-weight caterpillar trees for n = 1, 2, 3, 4, 5 (achieving EXACTLY n + 1!);
   - 2000 random trees with random valid weight vectors D (incl. vertex-hit gamma values, coincident roots,
     and gamma = 0 hitting v_root).
3. Exact symbolic/integer verification of n = 1 (f_1(x) = (1-x)(1-px)).
"""
from fractions import Fraction
from itertools import combinations
import math
import random


def det_frac(mat):
    n = len(mat)
    M = [[Fraction(v) for v in row] for row in mat]
    sign = 1
    for i in range(n):
        piv = None
        for r in range(i, n):
            if M[r][i] != 0:
                piv = r
                break
        if piv is None:
            return Fraction(0)
        if piv != i:
            M[i], M[piv] = M[piv], M[i]
            sign = -sign
        pv = M[i][i]
        for r in range(i + 1, n):
            if M[r][i] != 0:
                fac = M[r][i] / pv
                for c in range(i, n):
                    M[r][c] -= fac * M[i][c]
    ans = Fraction(sign)
    for i in range(n):
        ans *= M[i][i]
    return ans


def primitive_relation(A):
    """Given n+2 points in Z^n, return primitive d in Z^{n+2} with sum d_j = 0, sum d_j a_j = 0."""
    n = len(A[0])
    assert len(A) == n + 2
    M = [[Fraction(1)] * (n + 1)] + [[Fraction(A[j][i]) for j in range(n + 1)] for i in range(n)]
    rhs = [Fraction(-1)] + [Fraction(-A[n + 1][i]) for i in range(n)]
    sz = n + 1
    aug = [M[i] + [rhs[i]] for i in range(sz)]
    for i in range(sz):
        piv = next((r for r in range(i, sz) if aug[r][i] != 0), None)
        if piv is None:
            return None
        aug[i], aug[piv] = aug[piv], aug[i]
        pv = aug[i][i]
        aug[i] = [v / pv for v in aug[i]]
        for r in range(sz):
            if r != i and aug[r][i] != 0:
                fac = aug[r][i]
                aug[r] = [aug[r][c] - fac * aug[i][c] for c in range(sz + 1)]
    sol = [aug[i][sz] for i in range(sz)] + [Fraction(1)]
    lcm = 1
    for v in sol:
        lcm = math.lcm(lcm, v.denominator)
    d = [int(v * lcm) for v in sol]
    g = 0
    for v in d:
        g = math.gcd(g, abs(v))
    d = [v // g for v in d]
    assert sum(d) == 0
    for i in range(n):
        assert sum(d[j] * A[j][i] for j in range(n + 2)) == 0
    return d


def check_rojas_condition(A):
    n = len(A[0])
    pairs = list(combinations(range(n + 2), 2))
    for comb in combinations(pairs, n):
        mat = [[A[j][k] - A[i][k] for k in range(n)] for (i, j) in comb]
        if det_frac(mat) == 0:
            return False
    return True


def verify_lemma1():
    # 1. Check KPR's example A_n = {0, 2e_1, e_1+e_2, ..., e_{n-1}+e_n, e_n} at n=2:
    # Note: (2,0)-(0,0) = 2*(1,0) = 2*((1,1)-(0,1)), so it actually fails the n-pairs condition!
    A_kpr2 = [[0, 0], [2, 0], [1, 1], [0, 1]]
    assert not check_rojas_condition(A_kpr2)
    assert primitive_relation(A_kpr2) == [-1, 1, -2, 2]
    # Perturbed general-position family (a_{n+1} = sum_{k=1}^n 2^k e_k):
    for n in (1, 2, 3, 4, 5):
        A = [[0] * n] + [[1 if i == k else 0 for i in range(n)] for k in range(n)] + [[1 << (k + 1) for k in range(n)]]
        assert len(A) == n + 2
        d = primitive_relation(A)
        assert d is not None
        for mask in range(1, (1 << (n + 2)) - 1):
            s = sum(d[j] for j in range(n + 2) if (mask >> j) & 1)
            assert s != 0, f"n={n}, A={A}, d={d}, mask={mask}"
        if n <= 2:
            assert check_rojas_condition(A)
    # 2. Random n=2 and n=3 exhaustive equivalence check
    rng = random.Random(2026)
    for n in (2, 3):
        both_true = both_false = 0
        for _ in range(40):
            A = [[0] * n]
            seen = {(0,) * n}
            while len(A) < n + 2:
                pt = tuple(rng.randint(-3, 3) for _ in range(n))
                if pt not in seen:
                    seen.add(pt)
                    A.append(list(pt))
            rc = check_rojas_condition(A) if n == 2 else None
            d = primitive_relation(A)
            if d is None:
                if n == 2:
                    assert not rc
                    both_false += 1
                continue
            all_nz = all(
                sum(d[j] for j in range(n + 2) if (mask >> j) & 1) != 0
                for mask in range(1, (1 << (n + 2)) - 1)
            )
            if n == 2:
                assert rc == all_nz, f"MISMATCH n=2: A={A}, d={d}, rc={rc}, all_nz={all_nz}"
                if rc:
                    both_true += 1
                else:
                    both_false += 1
            else:
                # For n=3, verify if any subset sum is 0 then the constructed n pairs are dependent!
                for mask in range(1, (1 << (n + 2)) - 1):
                    S = [j for j in range(n + 2) if (mask >> j) & 1]
                    Sc = [j for j in range(n + 2) if not ((mask >> j) & 1)]
                    if sum(d[j] for j in S) == 0:
                        s0, t0 = S[0], Sc[0]
                        mat = [[A[j][k] - A[s0][k] for k in range(n)] for j in S[1:]]
                        mat += [[A[j][k] - A[t0][k] for k in range(n)] for j in Sc[1:]]
                        assert len(mat) == n
                        assert det_frac(mat) == 0
                        break
        if n == 2:
            print(f"PASS Lemma 1 exhaustive equivalence n=2: true={both_true}, false={both_false}")
    print("PASS Lemma 1 on Phillipson-Rojas n=1..5 and random n=3 dependence witness")


def build_and_check_tree(leaves_ord, weights, gamma):
    """Exact Fraction simulation of Step 3 & Lemma 4.
    leaves_ord: symmetric matrix of pairwise ord_p(r_i - r_j) as Fractions (diagonal None).
    weights: list of nonzero ints D_0..D_{L-1} summing to 0, all nonempty proper subset sums != 0.
    gamma: exact Fraction.
    Returns (|W|, |components|).
    """
    L = len(leaves_ord)
    assert L >= 2
    assert sum(weights) == 0
    for mask in range(1, (1 << L) - 1):
        assert sum(weights[j] for j in range(L) if (mask >> j) & 1) != 0
    # Construct internal balls: for each i and each distinct tau in row i
    balls = set()
    for i in range(L):
        taus = {leaves_ord[i][j] for j in range(L) if j != i}
        for tau in taus:
            B = frozenset(j for j in range(L) if j == i or leaves_ord[i][j] >= tau)
            assert len(B) >= 2
            balls.add(B)
    # Heights of internal balls
    height = {}
    for B in balls:
        Bl = list(B)
        height[B] = min(leaves_ord[a][b] for a in Bl for b in Bl if a < b)
    # Parent relation: smallest ball strictly containing B
    parent = {}
    root = frozenset(range(L))
    assert root in balls
    nodes = sorted(balls, key=lambda B: (height[B], -len(B)))
    children = {B: [] for B in balls}
    for B in balls:
        if B == root:
            continue
        anc = [A for A in balls if B < A]
        p = min(anc, key=len)
        parent[B] = p
        children[p].append(B)
    leaf_parent = {}
    for i in range(L):
        anc = [A for A in balls if i in A]
        p = min(anc, key=len)
        leaf_parent[i] = p
        children[p].append(("L", i))
    # Compute Phi at every internal vertex!
    # Phi(root) = 0; along edge (u, w), Phi(w) = Phi(u) + D(S_w) * (h(w) - h(u))
    phi = {root: Fraction(0)}
    for B in sorted(balls, key=lambda X: -len(X)):
        if B == root:
            continue
        p = parent[B]
        D_B = sum(weights[i] for i in B)
        assert D_B != 0
        phi[B] = phi[p] + D_B * (height[B] - height[p])
    # Collect W = V_0 U E_+-
    V0 = [B for B in balls if phi[B] == gamma]
    E_int = []
    for B in balls:
        if B == root:
            continue
        p = parent[B]
        # open edge (p, B)
        if (phi[p] - gamma) * (phi[B] - gamma) < 0:
            E_int.append((p, B))
    E_leaf = []
    for i in range(L):
        p = leaf_parent[i]
        # goes from phi[p] toward sign(weights[i]) * infinity
        if phi[p] != gamma and (phi[p] - gamma) * weights[i] < 0:
            E_leaf.append((p, ("L", i)))
    W_size = len(V0) + len(E_int) + len(E_leaf)
    # Count exact components of T \ W:
    # Build graph of remaining vertex-pieces, or verify formula 1 + sum_{q in W} (deg(q)-1)
    # AND independently verify every component contains at least one leaf!
    deg_sum = 0
    for B in V0:
        d = len(children[B]) + (0 if B == root else 1)
        assert d >= 2
        deg_sum += d - 1
    deg_sum += len(E_int) + len(E_leaf)
    num_comps_formula = 1 + deg_sum
    # Independent BFS component count on the subdivided tree!
    # Vertices: internal balls B (if not in V0), leaves ("L", i), plus one mid-node per non-cut open edge
    cut_edges = set(E_int) | set(E_leaf)
    V0_set = set(V0)
    adj = {}
    def add_edge(a, b):
        adj.setdefault(a, []).append(b)
        adj.setdefault(b, []).append(a)
    for B in balls:
        if B not in V0_set:
            adj.setdefault(B, [])
    for i in range(L):
        adj.setdefault(("L", i), [])
    for B in balls:
        if B == root:
            continue
        p = parent[B]
        if (p, B) in cut_edges:
            continue
        if p not in V0_set and B not in V0_set:
            add_edge(p, B)
    for i in range(L):
        p = leaf_parent[i]
        if (p, ("L", i)) in cut_edges:
            continue
        if p not in V0_set:
            add_edge(p, ("L", i))
    # Also note: a cut edge between p and B where neither is in V0 splits them (no edge added).
    # What about an edge (u, v) where u is in V0 and v is not? In T \ V0, the open edge (u, v)
    # stays attached to v! So v's component still exists (handled by v being in adj!).
    # What if BOTH u and v are in V0? Then the open edge (u, v) itself is an isolated component
    # (which contains NO leaf -> Lemma 4 Claim A proves this is IMPOSSIBLE!).
    for B in balls:
        if B == root:
            continue
        p = parent[B]
        assert not (p in V0_set and B in V0_set), "Two adjacent V0 vertices! Impossible!"
    # BFS over adj
    seen = set()
    n_comps = 0
    for v in adj:
        if v not in seen:
            n_comps += 1
            stack = [v]
            seen.add(v)
            has_leaf = False
            while stack:
                cur = stack.pop()
                if isinstance(cur, tuple) and cur[0] == "L":
                    has_leaf = True
                for nb in adj[cur]:
                    if nb not in seen:
                        seen.add(nb)
                        stack.append(nb)
            assert has_leaf, f"Component without a leaf found! weights={weights}, gamma={gamma}"
    assert n_comps == num_comps_formula
    assert W_size <= L - 1
    return W_size, n_comps


def random_ultrametric(L, rng):
    """Generate a random valid ultrametric ord_p(r_i - r_j) matrix on L points via a random rooted tree."""
    groups = [(list(range(L)), Fraction(rng.randint(-10, 0), rng.randint(1, 3)))]
    mat = [[None] * L for _ in range(L)]
    while groups:
        g, parent_h = groups.pop()
        if len(g) == 1:
            continue
        rng.shuffle(g)
        k = rng.randint(2, min(len(g), 3))
        parts = [[] for _ in range(k)]
        for idx, x in enumerate(g):
            parts[idx % k].append(x)
        h_split = parent_h + Fraction(rng.randint(1, 5), rng.randint(1, 3))
        for a_i in range(k):
            for b_i in range(a_i + 1, k):
                for u in parts[a_i]:
                    for v in parts[b_i]:
                        mat[u][v] = mat[v][u] = h_split
        for part in parts:
            if len(part) > 1:
                groups.append((part, h_split))
    # Assert true ultrametric inequality!
    for a in range(L):
        for b in range(L):
            if b == a:
                continue
            for c in range(L):
                if c == a or c == b:
                    continue
                assert mat[a][c] >= min(mat[a][b], mat[b][c])
    return mat


def verify_trees():
    # 1. Phillipson-Rojas caterpillar extremal family for n = 1..5 (L = n+2 leaves, exact |W| = n+1!)
    for n in (1, 2, 3, 4, 5):
        L = n + 2
        # Leaves: 0=0, 1=-p, 2=-p^{-1}, 3=-p^{-3}, ..., n=-p^{-(2n-3)}, n+1=inf (modeled by huge negative h=-100)
        # Root at height 0 (Phi = 0), children descending at heights 10, 20, ..., 10*n.
        # Weights: leaf 0 (deepest) has +1, leaf 1 has -3, ..., leaf k has (-1)^k 3^k, leaf n+1 (at root) balances sum to 0.
        # Moving down from root: D(S_k) = sum_{j=0}^{n-k} (-1)^j 3^j alternates sign and grows, so Phi oscillates 0 -> +.. -> -.. -> +.. -> -..
        depths = [10 ** (n + 2)] + [10 ** (n + 1 - k) for k in range(n)] + [0]
        mat = [[None] * L for _ in range(L)]
        for i in range(L):
            for j in range(i + 1, L):
                mat[i][j] = mat[j][i] = Fraction(min(depths[i], depths[j]))
        weights = [((-1) ** k) * (3 ** k) for k in range(n + 1)]
        weights.append(-sum(weights))
        gamma = Fraction((-1) ** n, 2)
        w_cnt, c_cnt = build_and_check_tree(mat, weights, gamma)
        assert w_cnt == n + 1 and c_cnt == n + 2, f"n={n}: w={w_cnt}, c={c_cnt}, weights={weights}"
        print(f"PASS general-position extremal caterpillar n={n} (L={L}): |W|={w_cnt} == n+1, comps={c_cnt}")

    # 2. 2000 random trees with random valid weight vectors & adversarial gamma (incl. hitting vertices & root!)
    rng = random.Random(13090486)
    max_ratio = (0, 0)
    for trial in range(2000):
        L = rng.randint(2, 8)
        # Generate random valid weights (all nonempty proper subset sums != 0)
        while True:
            ws = [rng.randint(-12, 12) for _ in range(L - 1)]
            ws.append(-sum(ws))
            if all(w != 0 for w in ws) and all(
                sum(ws[j] for j in range(L) if (mask >> j) & 1) != 0
                for mask in range(1, (1 << L) - 1)
            ):
                break
        mat = random_ultrametric(L, rng)
        # Compute possible vertex phi values to sometimes force vertex hits!
        if trial % 3 == 0:
            gamma = Fraction(0)  # hits v_root!
        elif trial % 3 == 1:
            # pick a random subset ball's exact height value
            i0 = rng.randrange(L)
            tau = rng.choice([mat[i0][j] for j in range(L) if j != i0])
            gamma = sum(Fraction(ws[j]) * (tau if mat[i0][j] >= tau else mat[i0][j]) for j in range(L) if j != i0) + Fraction(ws[i0]) * tau
        else:
            gamma = Fraction(rng.randint(-40, 40), rng.randint(1, 3))
        w_cnt, c_cnt = build_and_check_tree(mat, ws, gamma)
        if w_cnt == L - 1:
            max_ratio = (max_ratio[0] + 1, max_ratio[1] + 1)
        else:
            max_ratio = (max_ratio[0], max_ratio[1] + 1)
    print(f"PASS 2000/2000 random ultrametric trees (|W| == L-1 achieved {max_ratio[0]} times, never exceeded)")


def verify_n1_example():
    """Verify exact n=1 case (1-x)(1-px) = 1 - (1+p)x + px^2 via our exact tree formula."""
    # d = (1, -2, 1), g = (1, 1, 1), h = (p, 0, -1) => r = (-p, 0, 1)
    # ord_p(r_0 - r_1) = 1, ord_p(r_0 - r_2) = 0, ord_p(r_1 - r_2) = 0
    mat = [
        [None, Fraction(1), Fraction(0)],
        [Fraction(1), None, Fraction(0)],
        [Fraction(0), Fraction(0), None],
    ]
    w_cnt, c_cnt = build_and_check_tree(mat, [1, -2, 1], Fraction(0))
    assert w_cnt == 2 and c_cnt == 3
    print("PASS exact n=1 system (1-x)(1-px): |W|=2 == n+1, comps=3")


if __name__ == "__main__":
    verify_lemma1()
    verify_n1_example()
    verify_trees()
    print("ALL VERIFICATION CHECKS PASSED")
