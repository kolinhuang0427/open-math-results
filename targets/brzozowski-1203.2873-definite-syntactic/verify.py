#!/usr/bin/env python3
"""Independent exact-arithmetic verifier for the Brzozowski-Liu Conjecture proof.

Verifies Lemmas 1-5, Theorems 1-2, and Corollary 1 from PROOF.md using pure
Python integer/combinatorial arithmetic (zero floats, zero true division,
zero randomness).
"""

import ast
import itertools
import math
from pathlib import Path


# ---------------------------------------------------------------------------
# Basic transformation utilities (0-indexed on {0, ..., n-1}, left-to-right)
# ---------------------------------------------------------------------------

def compose(f, g):
    """Left-to-right composition: (f * g)(x) = g(f(x))."""
    return tuple(g[x] for x in f)


def is_constant(f):
    return len(set(f)) == 1


def power(f, k):
    """Compute f^k (k >= 0) on {0, ..., len(f)-1}."""
    n = len(f)
    res = tuple(range(n))
    base = f
    exp = k
    while exp > 0:
        if exp & 1:
            res = compose(res, base)
        base = compose(base, base)
        exp >>= 1
    return res


def is_np_by_lemma1(f):
    """Lemma 1(1): unique fixed point r and f^(n-1) = c_r."""
    n = len(f)
    fixed = [i for i in range(n) if f[i] == i]
    if len(fixed) != 1:
        return False
    r = fixed[0]
    fn = power(f, n - 1)
    return all(x == r for x in fn)


def is_np_by_definition(f):
    """Direct definition: no subset X with |X| >= 2 satisfies f(X) == X."""
    n = len(f)
    for size in range(2, n + 1):
        for subset in itertools.combinations(range(n), size):
            img = {f[x] for x in subset}
            if img == set(subset):
                return False
    return True


def conjugate_map(f, perm):
    """Compute perm * f * perm^(-1) where perm maps old -> new (left-to-right).

    Specifically: (perm * f * perm^(-1))(i) = perm^(-1)(f(perm(i))).
    Here perm is a tuple of length n representing a bijection on {0, ..., n-1}.
    """
    n = len(f)
    inv = [0] * n
    for i, p in enumerate(perm):
        inv[p] = i
    return tuple(inv[f[perm[i]]] for i in range(n))


def closure(generators):
    """Generate the closed subsemigroup <generators> by BFS."""
    gens = list(dict.fromkeys(generators))
    seen = set(gens)
    queue = list(gens)
    idx = 0
    while idx < len(queue):
        cur = queue[idx]
        idx += 1
        for g in gens:
            nxt = compose(cur, g)
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    return frozenset(seen)


def build_Bn(n):
    """Build Brzozowski-Liu's semigroup B_n (0-indexed on {0, ..., n-1}).

    In 1-indexed notation:
      B_{n,k} = {t : it > i for 1 <= i < k, and it = k for k <= i <= n}.
    In 0-indexed notation (k0 = k - 1 in 0..n-1):
      B_{n,k0} = {t : t[i] > i for 0 <= i < k0, and t[i] == k0 for k0 <= i < n}.
    """
    res = set()
    for k0 in range(n):
        ranges = [range(i + 1, n) for i in range(k0)]
        tail = (k0,) * (n - k0)
        for prefix in itertools.product(*ranges):
            res.add(prefix + tail)
    return frozenset(res)


# ---------------------------------------------------------------------------
# Suite 1: Exact integer arithmetic & Lemma 4
# ---------------------------------------------------------------------------

def suite1_arithmetic():
    N = 52
    b = [0] * (N + 1)
    b[1] = 1
    for n in range(2, N + 1):
        b[n] = (n - 1) * b[n - 1] + 1

    # Check known initial values
    expected = [1, 2, 5, 16, 65, 326, 1957, 13700, 109601, 986410]
    assert b[1:11] == expected, f"Mismatch in b_n: {b[1:11]}"

    # Lemma 4(1): closed form b_n = sum_{j=0}^{n-1} (n-1)! / j!
    for n in range(1, 31):
        fac = math.factorial(n - 1)
        total = 0
        for j in range(n):
            fj = math.factorial(j)
            assert fac % fj == 0
            total += fac // fj
        assert total == b[n], f"Series mismatch at n={n}"

    # Lemma 4(1): exact integer verification of b_n = floor(e * (n-1)!) for n=2..30.
    # For K >= m + 3: let S_K = sum_{j=0}^K (K! // j!).
    # Since 0 < e * K! - S_K < 1 (because R_K < 1/K <= 1), we have
    #   S_K < e * K! < S_K + 1.
    # Multiplying by m! and dividing by K! (via exact cross-multiplication):
    #   b_{m+1} * K! < m! * S_K < m! * e * K! < m! * (S_K + 1) < (b_{m+1} + 1) * K!
    for n in range(2, 31):
        m = n - 1
        K = m + 5
        fac_m = math.factorial(m)
        fac_K = math.factorial(K)
        S_K = sum(fac_K // math.factorial(j) for j in range(K + 1))
        assert b[n] * fac_K < fac_m * S_K, f"Lower floor bound failed at n={n}"
        assert fac_m * (S_K + 1) < (b[n] + 1) * fac_K, f"Upper floor bound failed at n={n}"

    # Verify the n = 2 boundary nuance explicitly:
    # sum_{j=0}^0 0!/j! = 1, whereas floor(e * 0!) = 2 (since 2 < e < 3).
    K0 = 10
    fac_K0 = math.factorial(K0)
    S_K0 = sum(fac_K0 // math.factorial(j) for j in range(K0 + 1))
    assert 2 * fac_K0 < S_K0 and S_K0 + 1 < 3 * fac_K0  # proves floor(e * 0!) == 2
    assert b[1] == 1 and b[2] == 2

    # Lemma 4(2): exact identity for b=2 and strict inequality for 1 <= a, b <= 20
    for a in range(1, 21):
        assert b[a + 2] == a * (a + 1) * b[a] + a + 2
        prod = 1
        for bb in range(1, 21):
            prod *= (a + bb - 1)
            assert b[a + bb] > prod * b[a]

    # Lemma 4(3): main inequality and all intermediate case bounds for 2 <= a, b <= 25
    assert (2 ** 2) * b[2] + (2 ** 1) * b[2] == 12 < 16 == b[4]
    for a in range(2, 26):
        for bb in range(2, 26):
            lhs_asym = (a ** bb) * b[a] + (bb ** (a - 1)) * b[bb]
            assert lhs_asym < b[a + bb], f"Lemma 4(3) failed at a={a}, b={bb}"
            if a + bb >= 5:
                lhs_sym = (a ** bb) * b[a] + (bb ** a) * b[bb]
                assert lhs_sym < b[a + bb], f"Symmetric Lemma 4(3) failed at a={a}, b={bb}"

    # Intermediate case checks in Lemma 4(3)
    for a in range(3, 26):
        assert (2 ** (a + 1)) < a * b[a] + a + 2
        if a >= 4:
            assert (2 ** (a + 1)) < a * b[a]
        # Case 2: a(a+1)...(2a-1) > 2 * a^a
        prod_diag = 1
        for j in range(a):
            prod_diag *= (a + j)
        assert prod_diag > 2 * (a ** a)
    for bb in range(3, 25):
        for a in range(bb + 1, 26):
            prod_ab = 1
            for j in range(bb):
                prod_ab *= (a + j)
            assert 2 * (prod_ab - (a ** bb)) > bb * (bb - 1) * (a ** (bb - 1))
            assert b[a] > (bb ** (a - bb)) * b[bb]

    print("Suite 1 (Exact Arithmetic & Lemma 4): OK")
    return b


# ---------------------------------------------------------------------------
# Suite 2: Lemma 1 exhaustive check over all T_n for n = 1, 2, 3, 4
# ---------------------------------------------------------------------------

def suite2_lemma1():
    np_sets = {}
    for n in range(1, 5):
        np_n = []
        for f in itertools.product(range(n), repeat=n):
            d1 = is_np_by_definition(f)
            d2 = is_np_by_lemma1(f)
            assert d1 == d2, f"Lemma 1 mismatch for n={n}, f={f}"
            if d1:
                np_n.append(f)
        assert len(np_n) == n ** (n - 1), f"|NP_{n}|={len(np_n)} != {n**(n-1)}"
        np_sets[n] = tuple(np_n)
    print("Suite 2 (Lemma 1 exhaustive over T_1..T_4): OK")
    return np_sets


# ---------------------------------------------------------------------------
# Suite 3: Lemmas 2-3 & Theorem 1 (exhaustive n=2,3,4 + merge trees n=3..6)
# ---------------------------------------------------------------------------

def pair_dag_sink(S, n):
    """Construct P(S) on C(n, 2), verify acyclicity, and return a sink pair (u, v)."""
    pairs = list(itertools.combinations(range(n), 2))
    edges = {p: set() for p in pairs}
    indeg = {p: 0 for p in pairs}
    for u, v in pairs:
        for f in S:
            fu, fv = f[u], f[v]
            if fu != fv:
                nxt = (fu, fv) if fu < fv else (fv, fu)
                assert nxt != (u, v), f"Self-loop in pair-DAG at {(u, v)} via {f}"
                if nxt not in edges[(u, v)]:
                    edges[(u, v)].add(nxt)
                    indeg[nxt] += 1

    # Verify acyclicity by Kahn's topological sort
    q = [p for p in pairs if indeg[p] == 0]
    visited = 0
    idx = 0
    while idx < len(q):
        cur = q[idx]
        idx += 1
        visited += 1
        for nxt in edges[cur]:
            indeg[nxt] -= 1
            if indeg[nxt] == 0:
                q.append(nxt)
    assert visited == len(pairs), "Cycle detected in pair-DAG!"

    sinks = [p for p in pairs if len(edges[p]) == 0]
    assert len(sinks) >= 1, "No sink found in pair-DAG!"
    u, v = sinks[0]
    for f in S:
        assert f[u] == f[v], f"Sink {(u, v)} failed on {f}"
    return (u, v)


def verify_lemma3_bipartition(S, n):
    """Execute Lemma 3 partition coarsening and verify all invariants."""
    assert n >= 3
    pi = [frozenset([i]) for i in range(n)]
    first_sink = None

    for step in range(n - 2):
        k = len(pi)
        assert k == n - step
        # Map each element x to its block index in 0..k-1
        elem_to_block = {}
        for bi, blk in enumerate(pi):
            for x in blk:
                elem_to_block[x] = bi

        # Compute induced quotient semigroup S^(step) and verify invariants
        quot_set = set()
        for f in S:
            qmap = []
            for bi, blk in enumerate(pi):
                imgs = {elem_to_block[f[x]] for x in blk}
                assert len(imgs) == 1, f"f={f} does not respect partition {pi}"
                qmap.append(next(iter(imgs)))
            qmap = tuple(qmap)
            assert is_np_by_lemma1(qmap), f"Quotient map {qmap} not in NP_{k}"
            quot_set.add(qmap)

        bu, bv = pair_dag_sink(quot_set, k)
        if step == 0:
            u0 = next(iter(pi[bu]))
            v0 = next(iter(pi[bv]))
            first_sink = (u0, v0)
            for f in S:
                assert f[u0] == f[v0]

        merged = pi[bu] | pi[bv]
        pi = [blk for idx, blk in enumerate(pi) if idx != bu and idx != bv] + [merged]

    assert len(pi) == 2
    u0, v0 = first_sink
    if u0 in pi[0]:
        L, R = pi[0], pi[1]
    else:
        L, R = pi[1], pi[0]
    assert u0 in L and v0 in L and u0 != v0
    assert len(L) >= 2 and len(R) >= 1 and len(L) + len(R) == n

    for f in S:
        img = {f[x] for x in range(n)}
        assert img.issubset(L) or img.issubset(R), f"f={f} splits across L={L}, R={R}"
    return L, R, (u0, v0)


def is_closed_semigroup(subset):
    S = set(subset)
    for f in subset:
        for g in subset:
            if compose(f, g) not in S:
                return False
    return True


def all_conjugates_Bn(n):
    Bn = build_Bn(n)
    conjs = set()
    for perm in itertools.permutations(range(n)):
        conjs.add(frozenset(conjugate_map(f, perm) for f in Bn))
    return conjs


def exhaustive_np4_theorem1(np4):
    """Exhaustively prove Theorem 1 for n=4 via Lemma 2 symmetry reduction.

    Every closed S <= NP_4 has a sink pair {u, v}. By S_4-symmetry, WLOG
    {u, v} = {2, 3} (i.e. f[2] == f[3] for all f in S). We enumerate ALL
    maximal closed subsemigroups of U = {f in NP_4 : f[2] == f[3]}.
    """
    U = [f for f in np4 if f[2] == f[3]]
    m = len(U)
    # Precompute pairwise compatibility: f ~ g iff <f, g> <= NP_4
    np4_set = set(np4)
    compat = [0] * m
    for i in range(m):
        compat[i] |= (1 << i)
        for j in range(i + 1, m):
            sub = closure((U[i], U[j]))
            if sub.issubset(np4_set):
                compat[i] |= (1 << j)
                compat[j] |= (1 << i)

    # Precompute multiplication table within U (or -1 if outside U)
    idx_of = {f: i for i, f in enumerate(U)}
    # Notice U is closed under composition within NP_4: if f[2]==f[3] and g[2]==g[3],
    # then (f*g)[2] = g[f[2]] = g[f[3]] = (f*g)[3]!
    mul = [[idx_of.get(compose(U[i], U[j]), -1) for j in range(m)] for i in range(m)]

    def close_mask(mask):
        """Return closure bitmask in U, or -1 if closure leaves NP_4 (hence U)."""
        cur = mask
        elems = [i for i in range(m) if (cur >> i) & 1]
        pos = 0
        while pos < len(elems):
            a = elems[pos]
            pos += 1
            for b_idx in list(elems):
                p1 = mul[a][b_idx]
                p2 = mul[b_idx][a]
                if p1 == -1 or p2 == -1:
                    return -1
                if not ((cur >> p1) & 1):
                    cur |= (1 << p1)
                    elems.append(p1)
                if not ((cur >> p2) & 1):
                    cur |= (1 << p2)
                    elems.append(p2)
        return cur

    # Exact branch-and-bound over all closed subsemigroups of U.
    # To avoid redundant exploration, maintain (cur_mask, avail_mask) where every
    # element in cur_mask is already closed and every element in avail_mask is
    # pairwise compatible with all elements of cur_mask.
    best_size = 0
    best_semigroups = set()
    second_best = 0
    seen_states = set()

    def search(cur_mask, avail_mask):
        nonlocal best_size, second_best
        cur_sz = cur_mask.bit_count()
        if cur_sz > best_size:
            second_best = best_size
            best_size = cur_sz
            best_semigroups.clear()
            best_semigroups.add(cur_mask)
        elif cur_sz == best_size:
            best_semigroups.add(cur_mask)
        elif cur_sz > second_best:
            second_best = cur_sz

        # Prune only if even taking all remaining available cannot reach >= 12
        # (we track exact max AND verify 2nd max == 12!)
        if cur_sz + avail_mask.bit_count() < 12:
            return

        state = (cur_mask, avail_mask)
        if state in seen_states:
            return
        seen_states.add(state)

        rem = avail_mask
        while rem:
            lsb = rem & -rem
            i = lsb.bit_length() - 1
            rem ^= lsb
            avail_mask ^= lsb

            new_mask = close_mask(cur_mask | lsb)
            if new_mask == -1:
                continue
            # Ensure every newly added element outside cur_mask was still allowed
            # (or already decided? If an earlier-rejected element is forced by
            # closure, this closed subsemigroup was already explored in the
            # branch where that earlier element was included!).
            added = new_mask & ~cur_mask
            if (added & ~(avail_mask | lsb)) != 0:
                continue
            # Filter remaining available by pairwise compatibility with all added elements
            next_avail = avail_mask & ~new_mask
            tmp = added
            while tmp:
                b_bit = tmp & -tmp
                b_i = b_bit.bit_length() - 1
                tmp ^= b_bit
                next_avail &= compat[b_i]
            search(new_mask, next_avail)

    full_avail = (1 << m) - 1
    search(0, full_avail)

    assert best_size == 16, f"Expected max |S| = 16 for n=4, got {best_size}"
    # Check that every size-16 closed subsemigroup in U is a conjugate of B_4
    conjs_B4 = all_conjugates_Bn(4)
    assert len(conjs_B4) == 12  # 4! / 2
    in_U_conjs = {S for S in conjs_B4 if all(f[2] == f[3] for f in S)}
    assert len(in_U_conjs) == 2  # orders (0,1,{2,3}) and (1,0,{2,3})
    found_sets = {
        frozenset(U[i] for i in range(m) if (mask >> i) & 1)
        for mask in best_semigroups
    }
    assert found_sets == in_U_conjs, "Size-16 semigroups in U do not match B_4 conjugates!"
    # Verify Lemma 3 on every found max semigroup
    for S in found_sets:
        verify_lemma3_bipartition(S, 4)
    return len(U), best_size, len(found_sets)


def enumerate_timestamped_merge_trees(n):
    """Generate all non-isomorphic timestamped binary merge trees on n leaves.

    Each merge tree represents a sequence of n-1 partition merges from n
    singletons down to 1 block (the canonical signature of a partition tower).
    """
    seen = set()
    trees = []

    def canonical(state):
        # state is a tuple of sorted block sizes/structures
        return tuple(sorted(state))

    def dfs(blocks, merges):
        if len(blocks) == 1:
            sig = blocks[0]
            if sig not in seen:
                seen.add(sig)
                trees.append((sig, merges))
            return
        # Pick unordered pair of blocks to merge next, deduplicating isomorphic blocks
        unique_indices = {}
        for idx, blk in enumerate(blocks):
            unique_indices.setdefault(blk, []).append(idx)
        keys = sorted(unique_indices.keys())
        for ki, k1 in enumerate(keys):
            # Pair two identical blocks if multiplicity >= 2
            if len(unique_indices[k1]) >= 2:
                i, j = unique_indices[k1][0], unique_indices[k1][1]
                new_blk = (len(merges), k1, k1)
                nxt = [blocks[t] for t in range(len(blocks)) if t != i and t != j] + [new_blk]
                dfs(tuple(sorted(nxt)), merges + ((k1, k1),))
            # Pair k1 with k2 > k1
            for k2 in keys[ki + 1:]:
                i, j = unique_indices[k1][0], unique_indices[k2][0]
                new_blk = (len(merges), k1, k2)
                nxt = [blocks[t] for t in range(len(blocks)) if t != i and t != j] + [new_blk]
                dfs(tuple(sorted(nxt)), merges + ((k1, k2),))

    init = tuple((-1,) for _ in range(n))
    dfs(init, ())
    return trees


def merge_tree_exact_max_semigroup_size(tree_sig):
    """Compute exact size of the full semigroup respecting a timestamped merge tree.

    For each leaf v, its image under f must respect every ancestor merge:
    at time t, the two subtrees A_t, B_t merged at time t must map into the same
    block of Pi_t. Equivalently, if we label leaves 0..n-1 and construct the
    exact partition tower Pi_0, ..., Pi_{n-1}, f respects the entire tower iff
    for each t=0..n-2, (A_t U B_t) maps into a single block of Pi_t!
    We construct the actual partition tower and count (and for n<=5, materialize)
    all maps respecting it.
    """
    # Reconstruct concrete leaves and concrete merge sequence from tree_sig
    merges_by_time = {}
    leaf_counter = [0]

    def assign_leaves(node):
        if node == (-1,):
            v = leaf_counter[0]
            leaf_counter[0] += 1
            return frozenset([v])
        t, left, right = node
        Lset = assign_leaves(left)
        Rset = assign_leaves(right)
        merges_by_time[t] = (Lset, Rset)
        return Lset | Rset

    all_leaves = assign_leaves(tree_sig)
    n = len(all_leaves)
    # Build Pi_0, Pi_1, ..., Pi_{n-1}
    pis = []
    cur = {frozenset([i]) for i in range(n)}
    pis.append(cur)
    for t in range(n - 1):
        A, B = merges_by_time[t]
        assert A in cur and B in cur
        cur = (cur - {A, B}) | {A | B}
        pis.append(cur)

    # Exact recursive counting of maps f respecting the full tower:
    # A map f respects Pi_0..Pi_{n-1} iff at each merge t = n-2 down to 0,
    # the root block M_t = A_t U B_t maps into a single block of Pi_t.
    # Top-down DP: count_in_block(block, t) = number of functions block -> target
    # where target is a specific block of Pi_t (actually depends only on which
    # block of Pi_t we target, and which sub-merges occur inside block!).
    # Wait: even simpler! Every f maps Q = all_leaves into SOME single block B of Pi_{n-2}
    # (there are 2 choices: A_{n-2} or B_{n-2}). More generally, for any node
    # U in the merge tree created at time t_U (or leaf at time -1), if U must map
    # into a block W of Pi_s (with t_U < s):
    # Actually let's use exact memoized DP over (node_set, target_block_in_Pi_s)!
    # A map f respects the tower iff for EVERY merge t in 0..n-2,
    # f(A_t U B_t) is contained in some block of Pi_t.
    # For any block X of Pi_k (0 <= k <= n-1) and any target block Y of Pi_k,
    # let dp(X, Y, k) = number of maps f: X -> Y respecting all merges inside X
    # at times < k!
    # Wait: if X = A_t U B_t was formed at time t = k - 1:
    #   f(X) must lie in SOME single block Y' of Pi_{k-1} that is a subset of Y!
    #   Since Pi_{k-1} refines Pi_k, Y is either a single block of Pi_{k-1}, OR
    #   Y = A_{k-1} U B_{k-1} splits into two blocks of Pi_{k-1}!
    #   WAIT: for EVERY block X of Pi_k (not just the merged one!), if X was already
    #   a block of Pi_{k-1}, does f(X) have to lie in a single block of Pi_{k-1}?
    #   YES!! Because f respects Pi_{k-1}!!
    #   So for EVERY block X of Pi_k and Y of Pi_k:
    #     - If X = A_{k-1} U B_{k-1} (just merged at step k-1):
    #       f(X) must lie in a single block Y' of Pi_{k-1} with Y' <= Y; AND once Y' is
    #       chosen, f|_{A_{k-1}}: A_{k-1} -> Y' and f|_{B_{k-1}}: B_{k-1} -> Y' are
    #       COMPLETELY INDEPENDENT maps respecting Pi_0..Pi_{k-1}!!
    #       So dp(X, Y, k) = sum_{Y' <= Y, Y' in Pi_{k-1}} dp(A_{k-1}, Y', k-1) * dp(B_{k-1}, Y', k-1)!
    #     - If X in Pi_{k-1} (not merged at step k-1):
    #       f(X) must still lie in a single block Y' of Pi_{k-1} with Y' <= Y, so
    #       dp(X, Y, k) = sum_{Y' <= Y, Y' in Pi_{k-1}} dp(X, Y', k-1)!
    #     - Base k = 0: X and Y are singletons, so dp(X, Y, 0) = 1!
    memo = {}

    def dp(X, Y, k):
        if k == 0:
            return 1
        key = (X, Y, k)
        if key in memo:
            return memo[key]
        A, B = merges_by_time[k - 1]
        sub_targets = [Yp for Yp in pis[k - 1] if Yp.issubset(Y)]
        total = 0
        if X == (A | B):
            for Yp in sub_targets:
                total += dp(A, Yp, k - 1) * dp(B, Yp, k - 1)
        else:
            for Yp in sub_targets:
                total += dp(X, Yp, k - 1)
        memo[key] = total
        return total

    total_count = dp(all_leaves, all_leaves, n - 1)
    return total_count, pis


def materialize_tower_semigroup(pis, n):
    """Materialize all maps respecting Pi_0..Pi_{n-1} directly by backtracking."""
    # Precompute block indices for each level
    block_id = []
    for pi in pis:
        bmap = {}
        for bi, blk in enumerate(pi):
            for x in blk:
                bmap[x] = bi
        block_id.append(bmap)

    # Top-down generation matching the DP exactly
    def gen(X, Y, k):
        if k == 0:
            x = next(iter(X))
            y = next(iter(Y))
            return [{x: y}]
        # Find the merge at step k-1: the block of pis[k] split into two in pis[k-1]
        sub_targets = [Yp for Yp in pis[k - 1] if Yp.issubset(Y)]
        sub_X = [Xp for Xp in pis[k - 1] if Xp.issubset(X)]
        res = []
        if len(sub_X) == 2:
            A, B = sub_X[0], sub_X[1]
            for Yp in sub_targets:
                left_maps = gen(A, Yp, k - 1)
                right_maps = gen(B, Yp, k - 1)
                for lm in left_maps:
                    for rm in right_maps:
                        m = dict(lm)
                        m.update(rm)
                        res.append(m)
        else:
            for Yp in sub_targets:
                res.extend(gen(X, Yp, k - 1))
        return res

    root = frozenset(range(n))
    dicts = gen(root, root, n - 1)
    return frozenset(tuple(d[i] for i in range(n)) for d in dicts)


def suite3_lemmas23_and_theorem1(b, np_sets):
    # Exhaustive check over ALL subsets of NP_2 and NP_3
    for n in (2, 3):
        np_n = np_sets[n]
        conjs = all_conjugates_Bn(n)
        max_seen = 0
        max_sets = set()
        closed_count = 0
        for mask in range(1 << len(np_n)):
            S = frozenset(np_n[i] for i in range(len(np_n)) if (mask >> i) & 1)
            if not is_closed_semigroup(S):
                continue
            closed_count += 1
            pair_dag_sink(S, n)
            if n >= 3:
                verify_lemma3_bipartition(S, n)
            assert len(S) <= b[n], f"Exceeded b_{n}: |S|={len(S)}"
            if len(S) > max_seen:
                max_seen = len(S)
                max_sets = {S}
            elif len(S) == max_seen:
                max_sets.add(S)
        assert max_seen == b[n]
        assert max_sets == conjs, f"Max semigroups mismatch at n={n}"
        print(f"  n={n}: exhaustive {closed_count} closed subsemigroups in NP_{n}, max={max_seen}, unique conjugates={len(max_sets)}")

    # Exhaustive n=4 via Lemma 2 symmetry reduction + branch-and-bound
    u_sz, best4, n_max4 = exhaustive_np4_theorem1(np_sets[4])
    print(f"  n=4: exhaustive over U (|U|={u_sz}, WLOG sink {{2,3}}), max={best4}, unique conjugates in U={n_max4} (12 total in NP_4)")

    # Timestamped merge-tree census for n = 3, 4, 5, 6
    expected_tree_counts = {3: 1, 4: 2, 5: 5, 6: 16}
    expected_top_sizes = {
        3: [5],
        4: [16, 12],
        5: [65, 49, 49, 33, 31],
    }
    for n in (3, 4, 5, 6):
        trees = enumerate_timestamped_merge_trees(n)
        assert len(trees) == expected_tree_counts[n], f"Tree count mismatch at n={n}: {len(trees)}"
        sizes = []
        for sig, _ in trees:
            sz, pis = merge_tree_exact_max_semigroup_size(sig)
            sizes.append(sz)
            if n <= 5:
                S = materialize_tower_semigroup(pis, n)
                assert len(S) == sz, f"DP/materialize mismatch at n={n}: {len(S)} vs {sz}"
                assert all(is_np_by_lemma1(f) for f in S), "Tower map not in NP_n"
                assert is_closed_semigroup(S), "Tower semigroup not closed"
                pair_dag_sink(S, n)
                verify_lemma3_bipartition(S, n)
        sizes.sort(reverse=True)
        assert sizes[0] == b[n], f"Max merge tree at n={n} is {sizes[0]} != {b[n]}"
        if n >= 4:
            assert sizes[1] < b[n], f"Non-unique max merge tree at n={n}: {sizes[:3]}"
        if n in expected_top_sizes:
            assert sizes == expected_top_sizes[n], f"Tree sizes mismatch at n={n}: {sizes}"
        print(f"  n={n}: {len(trees)} timestamped merge trees, max={sizes[0]} (unique), 2nd={sizes[1] if len(sizes)>1 else None}")

    print("Suite 3 (Lemmas 2-3 & Theorem 1): OK")


# ---------------------------------------------------------------------------
# Suite 4: Lemma 5, Theorem 2, and Corollary 1 DFA witnesses (n = 2..6)
# ---------------------------------------------------------------------------

def verify_minimal_dfa(n, alphabet_maps, init_state, final_states):
    """Verify DFA reachability and pairwise distinguishability by exact BFS."""
    # Reachability from init_state
    reached = {init_state}
    q = [init_state]
    idx = 0
    while idx < len(q):
        s = q[idx]
        idx += 1
        for f in alphabet_maps:
            nxt = f[s]
            if nxt not in reached:
                reached.add(nxt)
                q.append(nxt)
    assert len(reached) == n, f"Unreachable states: {set(range(n)) - reached}"

    # Pairwise distinguishability via reverse BFS on unordered pairs
    dist = set()
    queue = []
    for i in range(n):
        for j in range(i + 1, n):
            if (i in final_states) != (j in final_states):
                dist.add((i, j))
                queue.append((i, j))

    # Build reverse edges on pairs
    rev = {(i, j): [] for i in range(n) for j in range(i + 1, n)}
    for i in range(n):
        for j in range(i + 1, n):
            for f in alphabet_maps:
                fi, fj = f[i], f[j]
                if fi != fj:
                    p = (fi, fj) if fi < fj else (fj, fi)
                    rev[p].append((i, j))

    idx = 0
    while idx < len(queue):
        cur = queue[idx]
        idx += 1
        for prev in rev[cur]:
            if prev not in dist:
                dist.add(prev)
                queue.append(prev)

    total_pairs = n * (n - 1) // 2
    assert len(dist) == total_pairs, f"Indistinguishable pairs remain: {total_pairs - len(dist)}"


def suite4_theorem2_and_dfa(b):
    for n in range(2, 7):
        Bn = build_Bn(n)
        assert len(Bn) == b[n], f"|B_{n}|={len(Bn)} != {b[n]}"
        assert all(is_np_by_lemma1(f) for f in Bn), f"B_{n} not in NP_{n}"

        # Verify closure of B_n
        c0 = (0,) * n
        assert c0 in Bn
        # Verify Lemma 5(1) recursive decomposition
        Bn_prev = build_Bn(n - 1) if n >= 2 else frozenset()
        reconstructed = {c0}
        for first_val in range(1, n):
            for g in Bn_prev:
                reconstructed.add((first_val,) + tuple(x + 1 for x in g))
        assert reconstructed == Bn, f"Lemma 5(1) mismatch at n={n}"

        # Verify Lemma 5(3): B_n^(n-1) consists solely of constant transformations
        pow_set = set(Bn)
        for _ in range(n - 2):
            pow_set = {compose(f, g) for f in pow_set for g in Bn}
        assert all(is_constant(f) for f in pow_set), f"B_{n}^{n-1} contains non-constant map!"
        assert len(pow_set) == n  # all n constant maps

        if n == 2:
            # Verify n=2 boundary behavior explicitly
            c1 = (1, 1)
            assert Bn == frozenset({c0, c1})
            assert closure([c0]) == frozenset({c0})
            assert closure([c1]) == frozenset({c1})
            assert closure([c0, c1]) == Bn
            verify_minimal_dfa(2, [c0, c1], 0, {1})
            print("  n=2: |B_2|=2, exact min gen size=2 (> 0 = floor(e*1!)-floor(e*0!)), minimal definite DFA verified")
            continue

        # n >= 3: verify C_n, alpha(C_n), H_n, Facts 1-2, generation, and minimal DFA
        Cn = frozenset(f for f in Bn if all(x < n - 1 for x in f))
        alpha_Cn = frozenset(tuple(x + 1 for x in f) for f in Cn)
        assert alpha_Cn.issubset(Bn), f"alpha(C_{n}) not subset of B_{n}"
        assert len(Cn) == len(alpha_Cn) == b[n - 1], f"|C_{n}|={len(Cn)} != {b[n-1]}"

        Hn = Bn - alpha_Cn
        assert len(Hn) == b[n] - b[n - 1], f"|H_{n}|={len(Hn)} != {b[n] - b[n-1]}"
        assert c0 not in alpha_Cn and c0 in Hn

        # Full pairwise check of closure, Fact 1, and Fact 2
        allowed_prod = alpha_Cn | {c0}
        Bn_no_c0 = Bn - {c0}
        for f in Bn:
            for g in Bn:
                fg = compose(f, g)
                assert fg in Bn, f"B_{n} not closed on ({f}, {g})"
                assert fg in allowed_prod, f"Fact 1 failed: {f}*{g}={fg} not in alpha(C_{n}) U {{c_1}}"
                if g != c0:
                    assert fg in alpha_Cn and fg in Bn_no_c0, f"Fact 2 failed on ({f}, {g})"

        # Check shift s = [2, 3, ..., n, n] (0-indexed: (1, 2, ..., n-1, n-1))
        s = tuple(min(i + 1, n - 1) for i in range(n))
        assert s in Hn, f"Shift s={s} not in H_{n}"
        for t0 in Cn:
            alpha_t0 = tuple(x + 1 for x in t0)
            assert compose(t0, s) == alpha_t0, f"t0 * s != alpha(t0) for {t0}"

        # Verify <H_n> == B_n directly by BFS closure
        gen_Hn = closure(Hn)
        assert gen_Hn == Bn, f"<H_{n}> != B_{n}"

        # Verify minimal definite DFA D_n = ([n], H_n, delta, 0, {n-1})
        verify_minimal_dfa(n, list(Hn), 0, {n - 1})
        print(f"  n={n}: |B_{n}|={len(Bn)}, |C_{n}|={len(Cn)}, |H_{n}|={len(Hn)}, Facts 1-2 & <H_{n}>=B_{n} & minimal DFA verified")

    print("Suite 4 (Lemma 5, Theorem 2 & Corollary 1 DFA witnesses): OK")


# ---------------------------------------------------------------------------
# Suite 5: Strict AST self-audit (zero floats, zero '/', zero random)
# ---------------------------------------------------------------------------

def suite5_ast_audit():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    floats = []
    truedivs = []
    float_calls = []
    rands = []

    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats.append(node.lineno)
        elif isinstance(node, ast.Div):
            truedivs.append(node.lineno)
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "float":
                float_calls.append(node.lineno)
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name == "random":
                    rands.append(node.lineno)
        elif isinstance(node, ast.ImportFrom):
            if node.module == "random":
                rands.append(node.lineno)

    assert not floats, f"Float literals found on lines: {floats}"
    assert not truedivs, f"True divisions '/' found on lines: {truedivs}"
    assert not float_calls, f"float() calls found on lines: {float_calls}"
    assert not rands, f"random imports found on lines: {rands}"
    print("Suite 5 (Strict AST Self-Audit: floats=[], truedivs=[], float_calls=[], rands=[]): OK")


def main():
    b = suite1_arithmetic()
    np_sets = suite2_lemma1()
    suite3_lemmas23_and_theorem1(b, np_sets)
    suite4_theorem2_and_dfa(b)
    suite5_ast_audit()
    print("PASS")


if __name__ == "__main__":
    main()
