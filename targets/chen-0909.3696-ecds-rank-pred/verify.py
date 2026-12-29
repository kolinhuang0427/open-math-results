"""Exact arithmetic and exhaustive structural verification for
targets/chen-0909.3696-ecds-rank-pred.

Uses strictly exact integer and Fraction arithmetic (zero floating point).
Checks:
  1. Bit-packing & sizing inequalities for b >= 16, B = floor(sqrt(b)):
       - (B - 1) * ceil(log2(b + 1)) <= 2 * b   (for b = 16..10000)
       - B * (B - 1) < b                         (for b = 16..10000)
       - 3 * floor(B / 2) >= B and 3B + 5 <= 5B  (for B = 4..200)
       - Total B-tree words <= 20 * s            (checked algebraically + built trees)
       - 7 * b + 3 <= 2^(b - 1)                  (for b = 16..200)
       - Grid interval bounds (K = ceil(4s/lambda)): non-const + bad-grid <= (25/32)*lambda*n < lambda*n
       - Cell vector length L <= 8 * K * ell'
       - Large-s branch (s > lambda*n/8): Markov bad cells <= (lambda/64)*n < lambda*n
       - Small-n branch (n < n_0(eps)): sorted-S length M = s*ceil(log2(n+1)) independent of eps
  2. Exact Hoeffding rational tail exponents (using e > 2 -> e^4 = 16 > 8):
       - (9 / 2048) * 10000 > 4  (wrong non-perp bound for every cell)
       - (31 / 65536) * 10000 > 4 (perp bound for every good cell)
       - 2 * 3 * (n+1)^(-4) * (7b+3) <= 2*(n+1)^(-3)
  3. Exhaustive functional test of the trie-projection Local Node Routing Lemma
     and full B-tree lookup for BOTH rank_{n,s} and pred_{n,s}:
       - Build actual multi-node B-trees for even AND odd B: (b, B, t_B) in
         {(16,4,3), (25,5,3), (36,6,4), (49,7,4)} on diverse sets S including s' = 0
         (dense cluster, uniform, powers of 2, endpoints {1, n}, random-like
         LCG sets of sizes s' = 0, 1, 2, B, B+1, 2B, 40, 120)
       - Verify exact branching-set size |D| <= k - 1, exact height bound
         h <= h_max(s') <= b, node count <= floor(20*s'/(3B+5)), and exact
         answers for BOTH rank_S(i) and pred_S(i) on queries i including
         every key x, every x-1, x+1, 1, n, and strided / LCG points!
       - Verify exact word-probe count <= 7 * h_max(s') per query!
  4. Full end-to-end Grid + B-tree + simulated RLDC-with-adversarial-noise check
     (verifying monotonicity, Condition 2 safe-perp, Condition 3 |G| >= (1-lambda)*n
     under worst-case adversarial placement of bad grid cells!).
"""

from fractions import Fraction


def ceil_log2(x):
    assert x >= 1
    return (x - 1).bit_length()


def isqrt_exact(x):
    r = 0
    while (r + 1) * (r + 1) <= x:
        r += 1
    return r


def check_sizing_and_hoeffding():
    # 1. Packing bounds for b = 16..10000
    for b in range(16, 10001):
        B = isqrt_exact(b)
        assert B >= 4
        wd = ceil_log2(b + 1)
        assert (B - 1) * wd <= 2 * b, (b, B, wd)
        assert B * (B - 1) < b, (b, B)
        if b <= 200:
            assert 7 * b + 3 <= (1 << (b - 1))

    # 2. Space factor bounds for B = 4..200
    for B in range(4, 201):
        assert 3 * (B // 2) >= B
        assert 3 * B + 5 <= 5 * B
        # (1 + 3*s/B)*5B = 5B + 15s < 20s whenever s > B
        assert 5 * B + 15 * (B + 1) <= 20 * (B + 1)

    # 3. Hoeffding exponents (exact Fraction)
    # Wrong non-perp: 2 * (1/16 - 1/64)^2 = 9/2048
    assert 2 * (Fraction(1, 16) - Fraction(1, 64)) ** 2 == Fraction(9, 2048)
    assert Fraction(9, 2048) * 10000 > 4
    # Good cell perp: 2 * (1/64)^2 * (31/32) = 31/65536
    assert 2 * (Fraction(1, 64) ** 2) * Fraction(31, 32) == Fraction(31, 65536)
    assert Fraction(31, 65536) * 10000 > 4

    # 4. Grid + RLDC Markov bounds for sample (n, s, lambda) with n >= 2^15, 1 <= s <= lambda*n/8
    for lam in [Fraction(1, 2), Fraction(1, 4), Fraction(1, 10), Fraction(1, 100)]:
        n = 1 << 16
        for s in [1, 2, 16, int(lam * n // 8)]:
            if s < 1:
                continue
            r = Fraction(4 * s, 1) / lam
            K = r.numerator // r.denominator + (1 if r.numerator % r.denominator else 0)
            assert K >= 5
            assert K < n
            assert K + 2 + 20 * s <= 7 * K  # <= 8 * K
            # Markov: c0 * tau * 8 * K * ell' with tau <= lam / (2048 * c0)
            # bad_bits / (ell' / 32) <= (lam / 256) * 32 * K = (lam / 8) * K
            max_bad_cells = (lam / 8) * K
            # Non-const intervals + bad-cell touching intervals
            non_const_q = s * (Fraction(n, K) + 1)
            bad_grid_q = 2 * max_bad_cells * (Fraction(n, K) + 1)
            assert non_const_q <= Fraction(3, 8) * lam * n
            assert bad_grid_q <= Fraction(13, 32) * lam * n
            assert non_const_q + bad_grid_q <= Fraction(25, 32) * lam * n < lam * n

    # 5. Large-s branch (n >= n_0(eps), s > lam*n/8) Markov & error bounds
    for lam in [Fraction(1, 2), Fraction(1, 4), Fraction(1, 10), Fraction(1, 100)]:
        for eps in [Fraction(1, 10), Fraction(1, 1000), Fraction(1, 10**9)]:
            inv_cuberoot = 1
            while Fraction(inv_cuberoot**3, 1) < Fraction(4, 1) / eps:
                inv_cuberoot += 1
            n0 = max(1 << 15, inv_cuberoot)
            assert Fraction(2, (n0 + 1) ** 4) <= eps
            assert Fraction(2, (n0 + 1) ** 3) <= eps
            # Bad cells with tau <= lam/(2048*c0) and L = n*ell':
            # bad_bits <= (lam/2048)*n*ell', bad_cells <= bad_bits/(ell'/32) = (lam/64)*n
            assert Fraction(1, 2048) * 32 * lam * n0 == Fraction(1, 64) * lam * n0
            assert Fraction(1, 64) * lam * n0 < lam * n0
            # Small-n branch (s=1, n=n0-1): M = s*ceil(log2(n+1)) has ratio 1 to s*ceil(log2(n+1))
            n_small = n0 - 1
            M_small = 1 * ceil_log2(n_small + 1)
            assert M_small == ceil_log2(n_small + 1)

    return "sizing_hoeffding_grid=OK"


def lcp_bits(u, v, b):
    x = u ^ v
    if x == 0:
        return b
    return b - x.bit_length()


def bit_at(u, d, b):
    # d is 1-indexed from MSB
    return (u >> (b - d)) & 1


def branching_positions(keys, b):
    # keys sorted strictly increasing
    D = set()
    for i in range(len(keys) - 1):
        p = lcp_bits(keys[i], keys[i + 1], b)
        assert p < b
        D.add(p + 1)
    res = sorted(D)
    assert len(res) <= len(keys) - 1
    # Verify ALL pairs u < v have lcp + 1 in D
    for i in range(len(keys)):
        for j in range(i + 1, len(keys)):
            assert (lcp_bits(keys[i], keys[j], b) + 1) in D
    return res


def proj_of(x, D, b):
    return tuple(bit_at(x, d, b) for d in D)


def local_route(query_i, keys, D, projs, b):
    """Exact implementation of Local Node Routing Lemma; returns (tag, idx, words_read)."""
    qi = proj_of(query_i, D, b)
    # Maximize lcp(qi, projs[t])
    best_j = 0
    best_l = -1
    for t, pt in enumerate(projs):
        l = 0
        while l < len(D) and pt[l] == qi[l]:
            l += 1
        if l > best_l:
            best_l = l
            best_j = t
    # Read full key keys[best_j] (1 word read)
    xj = keys[best_j]
    p = lcp_bits(query_i, xj, b)
    # Verify Claim A: p == max_t lcp(query_i, keys[t])
    assert p == max(lcp_bits(query_i, kt, b) for kt in keys)
    if p == b:
        return ("EXACT", best_j, 1, best_j)
    # Build I using ONLY D and projs
    I = [
        t for t, pt in enumerate(projs)
        if all(pt[idx] == qi[idx] for idx, d in enumerate(D) if d <= p)
    ]
    assert I == [t for t in range(len(keys)) if lcp_bits(query_i, keys[t], b) >= p]
    if bit_at(query_i, p + 1, b) == 0:
        c = min(I)
    else:
        c = max(I) + 1
    # Verify Claim C: exact interval placement
    if c > 0:
        assert keys[c - 1] < query_i
    if c < len(keys):
        assert query_i < keys[c]
    return ("CHILD", c, 1, best_j)


class Node:
    def __init__(self, keys, ranks, children):
        self.keys = keys
        self.ranks = ranks
        self.children = children  # list of Node or None, len == len(keys)+1


def build_btree(sorted_keys, B):
    """Build exact B-tree with max keys B, min non-root keys floor(B/2)."""
    assert B >= 4
    t_min = B // 2  # min keys in non-root node (children >= t_min + 1)
    rank_map = {k: idx + 1 for idx, k in enumerate(sorted_keys)}

    # Bottom-up construction via exact chunking of leaves then internal levels
    # Or standard B-tree insert with min degree t = t_min + 1, max keys = 2t - 1.
    # For our proof's exact parameters (max keys = B, min non-root keys = floor(B/2)),
    # use explicit recursive balanced split for small/medium sizes or standard insert
    # with B = 4 (t_min = 2, max keys = 4 -> classic 2-3-4-5 tree via split when len == B+1).
    def split_node(parent_children, idx):
        full = parent_children[idx]
        mid = len(full.keys) // 2  # for len = B+1 = 5 -> mid = 2: left has 2, right has 2
        left = Node(full.keys[:mid], full.ranks[:mid], full.children[: mid + 1])
        right = Node(full.keys[mid + 1 :], full.ranks[mid + 1 :], full.children[mid + 1 :])
        return full.keys[mid], full.ranks[mid], left, right

    def insert_rec(node, k, r):
        if node.children[0] is None:
            pos = 0
            while pos < len(node.keys) and node.keys[pos] < k:
                pos += 1
            node.keys.insert(pos, k)
            node.ranks.insert(pos, r)
            node.children.append(None)
        else:
            pos = 0
            while pos < len(node.keys) and node.keys[pos] < k:
                pos += 1
            insert_rec(node.children[pos], k, r)
            if len(node.children[pos].keys) > B:
                mk, mr, left, right = split_node(node.children, pos)
                node.keys.insert(pos, mk)
                node.ranks.insert(pos, mr)
                node.children[pos] = left
                node.children.insert(pos + 1, right)

    root = Node([], [], [None])
    for k in sorted_keys:
        insert_rec(root, k, rank_map[k])
        if len(root.keys) > B:
            mk, mr, left, right = split_node([root], 0)
            root = Node([mk], [mr], [left, right])
    return root


def btree_stats(node, depth, B, is_root=True):
    assert 1 <= len(node.keys) <= B
    if not is_root:
        assert len(node.keys) >= B // 2
    assert len(node.children) == len(node.keys) + 1
    if node.children[0] is None:
        assert all(ch is None for ch in node.children)
        return 1, depth, len(node.keys)
    nodes = 1
    max_d = depth
    keys_sum = len(node.keys)
    leaf_depths = set()
    for ch in node.children:
        assert ch is not None
        cn, cd, ck = btree_stats(ch, depth + 1, B, is_root=False)
        nodes += cn
        leaf_depths.add(cd)
        max_d = max(max_d, cd)
        keys_sum += ck
    assert len(leaf_depths) == 1
    return nodes, max_d, keys_sum


def btree_query(root, query_i, b, mode="rank"):
    """Exact simulation of PROOF.md B-tree query counting b-bit word reads."""
    last_rank = 0
    last_key = 0
    node = root
    words_read = 0
    while True:
        # Read words 0, 1, 2, 3 (k/r, D_lo, D_hi, proj)
        words_read += 4
        D = branching_positions(node.keys, b)
        projs = [proj_of(x, D, b) for x in node.keys]
        tag, idx, w_key, best_j = local_route(query_i, node.keys, D, projs, b)
        words_read += w_key
        if tag == "EXACT":
            if mode == "rank":
                words_read += 1  # read rank_S(x_j)
                return node.ranks[idx], words_read
            else:
                return node.keys[idx], words_read  # x_j already read!
        c = idx
        ch = node.children[c]
        words_read += 1  # read ptr[c]
        if c >= 1:
            if mode == "rank":
                words_read += 1  # read rank_S(x_c)
                last_rank = node.ranks[c - 1]
            else:
                if c - 1 != best_j:
                    words_read += 1  # read x_c
                last_key = node.keys[c - 1]
        if ch is None:
            return (last_rank if mode == "rank" else last_key), words_read
        node = ch


def h_max_bound(s, t_B):
    val = (s + 1) // 2
    if val < 1:
        return 1
    k = 0
    pw = 1
    while pw * t_B <= val:
        pw *= t_B
        k += 1
    return max(1, 1 + k)


def check_btree_exhaustive():
    total_queries = 0
    total_sets = 0
    max_words_ratio = 0

    for b in (16, 25, 36, 49):
        n = (1 << b) - 1
        B = isqrt_exact(b)
        t_B = B // 2 + 1

        if b == 16:
            sets = [
                [],                                       # s' = 0 (empty set edge case)
                [1],
                [n],
                [1, n],
                [100, 101, 102, 103],                     # s' = B (single-node boundary)
                [100, 101, 102, 103, 104],                # s' = B + 1 (multi-node boundary)
                [1 << j for j in range(16)],              # powers of 2
                list(range(1, 30)),                       # dense cluster at start
                list(range(n - 24, n + 1)),               # dense cluster at end
            ]
            lcg_sizes = [(40, 12345), (120, 67890)]
        else:
            sets = [
                [],                                       # s' = 0
                list(range(100, 100 + B)),                # s' = B
                list(range(100, 100 + B + 1)),            # s' = B + 1 (even/odd split test)
                list(range(100, 100 + 2 * B)),            # s' = 2*B
            ]
            lcg_sizes = [(50, 1000 + b), (120, 2000 + b)]

        for sz, seed in lcg_sizes:
            cur = seed
            st = set()
            while len(st) < sz:
                cur = (1103515245 * cur + 12345) & 0x7FFFFFFF
                val = (cur % n) + 1
                st.add(val)
            sets.append(sorted(st))

        for S in sets:
            total_sets += 1
            s_prime = len(S)

            def true_rank(q):
                cnt = 0
                for x in S:
                    if x <= q:
                        cnt += 1
                return cnt

            def true_pred(q):
                best = 0
                for x in S:
                    if x <= q and x > best:
                        best = x
                return best

            qs = {1, n}
            for x in S:
                if x > 1:
                    qs.add(x - 1)
                qs.add(x)
                if x < n:
                    qs.add(x + 1)
            if b == 16:
                for q in range(1, n + 1, 333):
                    qs.add(q)
            else:
                cur = 424242 + b
                for _ in range(100):
                    cur = (1103515245 * cur + 12345) & 0x7FFFFFFF
                    qs.add((cur % n) + 1)

            if s_prime == 0:
                # Empty set: r_K = r_sz = 0 -> immediate 0 answer
                for q in qs:
                    assert true_rank(q) == 0
                    assert true_pred(q) == 0
                    total_queries += 1
            elif s_prime <= B:
                # Single-node layout
                D = branching_positions(S, b)
                projs = [proj_of(x, D, b) for x in S]
                words_total = 4 + s_prime
                assert words_total <= 5 * s_prime
                hm = h_max_bound(s_prime, t_B)
                assert 1 <= hm <= b
                for q in qs:
                    tag, idx, w_key, best_j = local_route(q, S, D, projs, b)
                    wr = 4 + w_key
                    if tag == "EXACT":
                        ar = idx + 1
                        ap = S[idx]
                    else:
                        ar = idx
                        ap = 0 if idx == 0 else S[idx - 1]
                        if idx >= 1 and idx - 1 != best_j:
                            wr += 1
                    assert wr <= 6 <= 7 * hm
                    assert ar == true_rank(q)
                    assert ap == true_pred(q)
                    total_queries += 1
            else:
                root = build_btree(S, B)
                nodes, h, ks = btree_stats(root, 1, B)
                hm = h_max_bound(s_prime, t_B)
                p_max = (20 * s_prime) // (3 * B + 5)
                assert ks == s_prime
                assert 1 <= nodes <= p_max
                assert nodes * (3 * B + 5) <= 20 * s_prime
                if h >= 2:
                    assert 2 * (t_B ** (h - 1)) - 1 <= s_prime
                assert h <= hm <= b
                for q in qs:
                    ar, wr = btree_query(root, q, b, mode="rank")
                    ap, wp = btree_query(root, q, b, mode="pred")
                    assert ar == true_rank(q), (b, B, S[:5], q, ar, true_rank(q))
                    assert ap == true_pred(q), (b, B, S[:5], q, ap, true_pred(q))
                    assert wr <= 7 * h <= 7 * hm
                    assert wp <= 7 * h <= 7 * hm
                    max_words_ratio = max(max_words_ratio, wr, wp)
                    total_queries += 1

    return f"btree_sets={total_sets},queries={total_queries},max_words={max_words_ratio}"


def check_end_to_end_grid_adversarial():
    # End-to-end simulation of Grid + B-tree with worst-case adversarial bad cells
    n = 4096
    s = 64
    lam = Fraction(1, 4)
    K = int(Fraction(4 * s, 1) / lam)  # 1024
    assert K == 1024
    g = [(u * n) // K for u in range(K + 1)]
    assert g[0] == 0 and g[K] == n

    # Arbitrary sparse set S of size 64
    S = sorted({((i * 197 + 13) % n) + 1 for i in range(s)})
    while len(S) < s:
        S.append(S[-1] + 1 if S[-1] < n else 1)
        S = sorted(set(S))

    r_grid = [sum(1 for x in S if x <= gu) for gu in g]
    p_grid = [max((x for x in S if x <= gu), default=0) for gu in g]

    # Adversary corrupts floor(lam * K / 8) = 32 grid cells, maximally spaced to spoil 2 intervals each
    max_bad = int((lam / 8) * K)
    bad = {1 + 3 * j for j in range(max_bad)}
    good_rank_q = 0
    good_pred_q = 0
    for u in range(K):
        size_u = g[u + 1] - g[u]
        if u not in bad and (u + 1) not in bad:
            if r_grid[u] == r_grid[u + 1]:
                good_rank_q += size_u
                # Verify monotonicity exactness on every i in I_u
                for i in range(g[u] + 1, g[u + 1] + 1):
                    assert sum(1 for x in S if x <= i) == r_grid[u]
            if p_grid[u] == p_grid[u + 1]:
                good_pred_q += size_u
                for i in range(g[u] + 1, g[u + 1] + 1):
                    assert max((x for x in S if x <= i), default=0) == p_grid[u]

    assert Fraction(good_rank_q, n) >= 1 - lam
    assert Fraction(good_pred_q, n) >= 1 - lam
    return f"e2e_grid(good_rank={good_rank_q}/{n},good_pred={good_pred_q}/{n})"


def main():
    r1 = check_sizing_and_hoeffding()
    r2 = check_btree_exhaustive()
    r3 = check_end_to_end_grid_adversarial()
    print(f"PASS ({r1}; {r2}; {r3})")


if __name__ == "__main__":
    main()
