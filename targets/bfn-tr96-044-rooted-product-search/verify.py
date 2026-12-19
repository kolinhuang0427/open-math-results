#!/usr/bin/env python3
"""
Exact zero-float verification of the refutation of Ben-Asher-Farchi-Newman
(ECCC TR96-044, 1996, Section 6 Open Problem 3 / Rev. 1 Open Problem 4;
SIAM J. Comput. 28(6):2090-2102, 1999):
  For every integer k >= 1, the finite rooted tree T_k = P_k(k + 2) satisfies
      w(T_k) = (k + 1)(k + 2) + 1 = k^2 + 3k + 3
  and
      w(T_k x T_k) <= 2*w(T_k) - (k + 1),
  so the additive gap w(T_k) + w(T_k) - w(T_k x T_k) >= k + 1 is unbounded.

All arithmetic is exact integer arithmetic (zero floats).
"""

# ---------------------------------------------------------------------------
# 1. Exact rooted-tree helpers (0 = unique greatest element / root)
# ---------------------------------------------------------------------------

def build_tree_order(parent):
    """
    Given parent array with parent[0] = -1 and parent[v] < v for v >= 1,
    compute Euler tour intervals (tin, tout) so that:
        u <= v  (u is in subtree rooted at v)  iff  tin[v] <= tin[u] <= tout[v].
    """
    n = len(parent)
    children = [[] for _ in range(n)]
    for v in range(1, n):
        children[parent[v]].append(v)
    tin = [0] * n
    tout = [0] * n
    timer = 0
    stack = [(0, 0)]
    while stack:
        u, idx = stack[-1]
        if idx == 0:
            timer += 1
            tin[u] = timer
        if idx < len(children[u]):
            stack[-1] = (u, idx + 1)
            stack.append((children[u][idx], 0))
        else:
            tout[u] = timer
            stack.pop()
    return children, tin, tout


def leq(u, v, tin, tout):
    """Return True iff u <= v in the rooted tree (u is in subtree of v)."""
    return tin[v] <= tin[u] <= tout[v]


def exact_w_bruteforce_tree(parent):
    """Exact w(T) by memoized subset DP over reachable rooted subtrees."""
    n = len(parent)
    children = [[] for _ in range(n)]
    for v in range(1, n):
        children[parent[v]].append(v)
    down = [0] * n
    for v in range(n - 1, -1, -1):
        m = 1 << v
        for c in children[v]:
            m |= down[c]
        down[v] = m

    memo = {}
    def solve(S):
        if S.bit_count() <= 1:
            return 0
        if S in memo:
            return memo[S]
        best = n
        tmp = S
        while tmp:
            lsb = tmp & -tmp
            v = lsb.bit_length() - 1
            tmp ^= lsb
            y = S & down[v]
            if y == 0 or y == S:
                continue
            val = 1 + max(solve(y), solve(S ^ y))
            if val < best:
                best = val
        memo[S] = best
        return best

    return solve((1 << n) - 1)


def can_achieve_mask(Bs, R):
    active = list(Bs)
    max_b = R.bit_length()
    for B in active:
        if B.bit_length() > max_b:
            return False
    for b in range(max_b - 1, -1, -1):
        hit = [i for i, B in enumerate(active) if (B >> b) & 1]
        if len(hit) >= 2:
            return False
        bit_in_R = (R >> b) & 1
        if len(hit) == 1:
            if not bit_in_R:
                return False
            active[hit[0]] ^= (1 << b)
        else:
            if bit_in_R and active:
                j = max(range(len(active)), key=lambda i: active[i])
                active.pop(j)
    return len(active) == 0


def min_visible_mask(Bs):
    if not Bs:
        return 0
    k = max(B.bit_length() for B in Bs)
    while not can_achieve_mask(Bs, (1 << k) - 1):
        k += 1
    R = (1 << k) - 1
    for b in range(k - 1, -1, -1):
        cand = R ^ (1 << b)
        if can_achieve_mask(Bs, cand):
            R = cand
    return R


def exact_w_edge_ranking(parent):
    """Exact w(T) and minimum visible integer N*(T) via bottom-up edge-ranking DP."""
    n = len(parent)
    children = [[] for _ in range(n)]
    for v in range(1, n):
        children[parent[v]].append(v)
    L = [0] * n
    for u in range(n - 1, -1, -1):
        kids = children[u]
        if kids:
            # Fast path when all children have identical masks and len(kids) == 1
            if len(kids) == 1:
                L[u] = L[kids[0]] + 1
            else:
                L[u] = min_visible_mask([L[v] for v in kids])
    return L[0].bit_length(), L[0]


# ---------------------------------------------------------------------------
# 2. Construct our counterexample family P_j(d), Q_j(d) and explicit decision trees
# ---------------------------------------------------------------------------

def build_star(d):
    """P_0 = S_d: root 0, leaves 1..d."""
    return [-1] + [0] * d


def build_d_children(d, child_p):
    """Attach d disjoint copies of child_p as children of a new root 0."""
    cn = len(child_p)
    p = [-1] * (1 + d * cn)
    offsets = []
    for i in range(d):
        off = 1 + i * cn
        offsets.append(off)
        p[off] = 0
        for v in range(1, cn):
            p[off + v] = off + child_p[v]
    return p, offsets


def build_chain_above(base_p, m):
    """
    Build base_p o+ L_m: chain nodes 0 (top) -> 1 -> ... -> m-1 (bottom of chain),
    with old root of base_p attached as child of m-1 (at index m).
    """
    bn = len(base_p)
    p = [-1] * (m + bn)
    for i in range(1, m):
        p[i] = i - 1
    if m > 0:
        p[m] = m - 1
    for v in range(1, bn):
        p[m + v] = m + base_p[v]
    return p, m


class TreeSpec:
    """
    Structured representation of P_j(d), P_j(d) o+ 1, Q_j(d), S_d, Y_d, L_m
    recording exact global vertex indices inside an ambient rooted tree T, so we can
    construct explicit binary decision trees for products without copying nodes!
    """
    def __init__(self, kind, nodes, root, **meta):
        self.kind = kind       # 'S', 'Y', 'L', 'Q', 'P', 'P1'
        self.nodes = nodes     # list/range of vertex IDs in this subposet
        self.root = root       # unique greatest element (top) of this subposet
        self.meta = meta


def shift_spec(spec, delta):
    if spec.kind == 'L':
        return TreeSpec('L', [u + delta for u in spec.nodes], spec.root + delta,
                        chain_top_to_bot=[u + delta for u in spec.meta['chain_top_to_bot']])
    elif spec.kind == 'S':
        return TreeSpec('S', [u + delta for u in spec.nodes], spec.root + delta,
                        leaves=[u + delta for u in spec.meta['leaves']])
    elif spec.kind == 'Y':
        return TreeSpec('Y', [u + delta for u in spec.nodes], spec.root + delta,
                        star=shift_spec(spec.meta['star'], delta))
    elif spec.kind == 'Q':
        return TreeSpec('Q', [u + delta for u in spec.nodes], spec.root + delta,
                        j=spec.meta['j'], d=spec.meta['d'],
                        kids=[shift_spec(c, delta) for c in spec.meta['kids']])
    elif spec.kind in ('P', 'P1'):
        return TreeSpec(spec.kind, [u + delta for u in spec.nodes], spec.root + delta,
                        j=spec.meta['j'], d=spec.meta['d'],
                        Q=shift_spec(spec.meta['Q'], delta),
                        chain=shift_spec(spec.meta['chain'], delta))
    raise ValueError(spec.kind)


def build_P_k_with_spec(k, d):
    """Build P_k(d) along with its full recursive TreeSpec."""
    # P_0 = S_d
    p = build_star(d)
    spec = TreeSpec('S', list(range(d + 1)), 0, leaves=list(range(1, d + 1)))
    for j in range(k):
        # Q_j = d copies of P_j attached to root 0
        q_p, offs = build_d_children(d, p)
        kids = [shift_spec(spec, off) for off in offs]
        q_spec = TreeSpec('Q', list(range(len(q_p))), 0, j=j, d=d, kids=kids)
        # M_0 = 2^d; M_j = 2^{(j+1)d} - 1 for j >= 1
        M_j = (1 << d) if j == 0 else ((1 << ((j + 1) * d)) - 1)
        p_next, base_off = build_chain_above(q_p, M_j)
        chain_nodes = list(range(M_j))  # 0=top > 1 > ... > M_j-1=bottom
        chain_spec = TreeSpec('L', chain_nodes, 0, chain_top_to_bot=chain_nodes)
        q_shifted = shift_spec(q_spec, base_off)
        spec = TreeSpec('P', list(range(len(p_next))), 0, j=j + 1, d=d,
                        Q=q_shifted, chain=chain_spec)
        p = p_next
    return p, spec


def add_top_spec(spec, top_node):
    """Form spec o+ {top_node} using an existing node top_node directly above spec.root."""
    if spec.kind == 'S':
        return TreeSpec('Y', [top_node] + spec.nodes, top_node, star=spec)
    elif spec.kind == 'P':
        new_chain_nodes = [top_node] + spec.meta['chain'].meta['chain_top_to_bot']
        new_chain = TreeSpec('L', new_chain_nodes, top_node, chain_top_to_bot=new_chain_nodes)
        return TreeSpec('P1', [top_node] + spec.nodes, top_node,
                        j=spec.meta['j'], d=spec.meta['d'],
                        Q=spec.meta['Q'], chain=new_chain)
    raise ValueError(spec.kind)


# Decision tree representation:
#   Leaf:     ('L', (a, b))
#   Internal: ('Q', (q1, q2), yes_tree, no_tree)

def single_tree_search(spec):
    """
    Build an optimal explicit decision tree for a single TreeSpec (returns ('L', u) or ('Q', q, yes, no)).
    Guarantees height == w(spec) and every query is strictly inside the current candidate set!
    """
    if len(spec.nodes) == 1:
        return ('L', spec.nodes[0])
    if spec.kind == 'L':
        arr = spec.meta['chain_top_to_bot']  # arr[0] = top > arr[1] > ... > arr[-1] = bot
        # Binary search: split into lower half (mid..end) and upper half (0..mid-1)
        mid = len(arr) // 2
        q = arr[mid]  # downset of q is arr[mid:] (size len-mid), complement is arr[:mid] (size mid)
        lo = TreeSpec('L', arr[mid:], arr[mid], chain_top_to_bot=arr[mid:])
        hi = TreeSpec('L', arr[:mid], arr[0], chain_top_to_bot=arr[:mid])
        return ('Q', q, single_tree_search(lo), single_tree_search(hi))
    if spec.kind == 'S':
        leaves = spec.meta['leaves']
        tree = ('L', spec.root)
        for lf in reversed(leaves):
            tree = ('Q', lf, ('L', lf), tree)
        return tree
    if spec.kind == 'Y':
        star = spec.meta['star']
        return ('Q', star.root, single_tree_search(star), ('L', spec.root))
    if spec.kind == 'Q':
        kids = spec.meta['kids']
        d = spec.meta['d']
        # Query roots of kids[0..d-2]; on all NO, remaining is kids[d-1] o+ {spec.root}
        last_ext = add_top_spec(kids[d - 1], spec.root)
        tree = single_tree_search(last_ext)
        for i in range(d - 2, -1, -1):
            tree = ('Q', kids[i].root, single_tree_search(kids[i]), tree)
        return tree
    if spec.kind in ('P', 'P1'):
        Q = spec.meta['Q']
        ch = spec.meta['chain']
        return ('Q', Q.root, single_tree_search(Q), single_tree_search(ch))
    raise ValueError(spec.kind)


def lift_coord1(tree1, b_fixed):
    if tree1[0] == 'L':
        return ('L', (tree1[1], b_fixed))
    return ('Q', (tree1[1], b_fixed), lift_coord1(tree1[2], b_fixed), lift_coord1(tree1[3], b_fixed))


def claim51_product_search(specA, specB):
    """
    BFN Claim 5.1 coordinatewise search on specA x specB:
    first locate t_2 in specB using queries (top_A, y), then locate t_1 in specA using (x, t_2).
    """
    treeA = single_tree_search(specA)
    treeB = single_tree_search(specB)
    topA = specA.root

    def wrap(tb):
        if tb[0] == 'L':
            return lift_coord1(treeA, tb[1])
        return ('Q', (topA, tb[1]), wrap(tb[2]), wrap(tb[3]))

    return wrap(treeB)


def build_product_decision_tree(specA, specB):
    """
    Build our explicit gap-amplifying binary decision tree for specA x specB!
    """
    # Base: Y_d x Y_d
    if specA.kind == 'Y' and specB.kind == 'Y':
        sA, sB = specA.meta['star'], specB.meta['star']
        yes_t = claim51_product_search(sA, sB)
        no_yes_t = lift_coord1(single_tree_search(sA), specB.root)
        # lift_coord2 for {top_A} x Y_d
        tB = single_tree_search(specB)
        def lift2(tb):
            if tb[0] == 'L':
                return ('L', (specA.root, tb[1]))
            return ('Q', (specA.root, tb[1]), lift2(tb[2]), lift2(tb[3]))
        no_no_t = lift2(tB)
        return ('Q', (sA.root, sB.root), yes_t,
                ('Q', (sA.root, specB.root), no_yes_t, no_no_t))

    # Amplification: A x B where A, B in {P_m, P_m o+ 1} with same level m >= 1
    if specA.kind in ('P', 'P1') and specB.kind in ('P', 'P1') and specA.meta['j'] == specB.meta['j']:
        QA, chA = specA.meta['Q'], specA.meta['chain']
        QB, chB = specB.meta['Q'], specB.meta['chain']
        yes_t = build_product_decision_tree(QA, QB)
        no_yes_t = claim51_product_search(QA, chB)
        no_no_t = claim51_product_search(chA, specB)
        return ('Q', (QA.root, QB.root), yes_t,
                ('Q', (QA.root, specB.root), no_yes_t, no_no_t))

    # Branching lift: Q_m x Q_m
    if specA.kind == 'Q' and specB.kind == 'Q' and specA.meta['j'] == specB.meta['j']:
        d = specA.meta['d']
        kidsA = specA.meta['kids']
        kidsB = specB.meta['kids']

        def phase2(curA):
            # Search curA x Q_m by querying (curA.root, kidsB[0..d-2].root)
            lastB = add_top_spec(kidsB[d - 1], specB.root)
            if curA.kind == 'S':
                t = claim51_product_search(curA, lastB)
            else:
                t = build_product_decision_tree(curA, lastB)
            for j in range(d - 2, -1, -1):
                if curA.kind == 'S' or kidsB[j].kind == 'S':
                    yt = claim51_product_search(curA, kidsB[j])
                else:
                    yt = build_product_decision_tree(curA, kidsB[j])
                t = ('Q', (curA.root, kidsB[j].root), yt, t)
            return t

        lastA = add_top_spec(kidsA[d - 1], specA.root)
        tree = phase2(lastA)
        for i in range(d - 2, -1, -1):
            tree = ('Q', (kidsA[i].root, specB.root), phase2(kidsA[i]), tree)
        return tree

    # Fallback: BFN Claim 5.1
    return claim51_product_search(specA, specB)


def verify_decision_tree_exhaustive(tree, parent1, parent2, max_allowed_depth):
    """
    Independently verify a binary decision tree on P1 x P2:
    1. Every internal query (q1, q2) is strictly inside the current candidate set S
       (i.e. consistent with EVERY prior YES and NO answer on the root-to-node path!).
    2. Tree height <= max_allowed_depth.
    3. Every single pair (t1, t2) in P1 x P2, when traced down the tree using ONLY
       the partial order (t1 <= q1 and t2 <= q2), terminates at a leaf labeled (t1, t2)!
    """
    n1, n2 = len(parent1), len(parent2)
    _, tin1, tout1 = build_tree_order(parent1)
    _, tin2, tout2 = build_tree_order(parent2)

    # Check 1 & 2: DFS over decision tree verifying query-in-S and height
    max_depth = 0
    leaf_count = 0
    # Path constraints: YES constraints collapse to coordinatewise min (since trees are meet-semilattices ->
    # simply check all prior yes/no queries directly; depth <= 25 so O(depth) per node is instant!)
    stack = [(tree, 0, [], [])]
    while stack:
        node, depth, yes_list, no_list = stack.pop()
        if depth > max_depth:
            max_depth = depth
        if node[0] == 'L':
            leaf_count += 1
            a, b = node[1]
            assert 0 <= a < n1 and 0 <= b < n2
            for q1, q2 in yes_list:
                assert leq(a, q1, tin1, tout1) and leq(b, q2, tin2, tout2)
            for q1, q2 in no_list:
                assert not (leq(a, q1, tin1, tout1) and leq(b, q2, tin2, tout2))
        else:
            q1, q2 = node[1]
            assert 0 <= q1 < n1 and 0 <= q2 < n2
            # Verify (q1, q2) is STRICTLY INSIDE the current candidate set S!
            for y1, y2 in yes_list:
                assert leq(q1, y1, tin1, tout1) and leq(q2, y2, tin2, tout2), \
                    f"Query {(q1, q2)} violated prior YES {(y1, y2)}"
            for z1, z2 in no_list:
                assert not (leq(q1, z1, tin1, tout1) and leq(q2, z2, tin2, tout2)), \
                    f"Query {(q1, q2)} violated prior NO {(z1, z2)}"
            stack.append((node[2], depth + 1, yes_list + [(q1, q2)], no_list))
            stack.append((node[3], depth + 1, yes_list, no_list + [(q1, q2)]))

    assert max_depth <= max_allowed_depth, f"Height {max_depth} > {max_allowed_depth}"
    assert leaf_count == n1 * n2, f"Leaves {leaf_count} != {n1 * n2}"

    # Check 3: Trace EVERY single target (t1, t2) in P1 x P2!
    for t1 in range(n1):
        t1_in = tin1[t1]
        for t2 in range(n2):
            t2_in = tin2[t2]
            cur = tree
            d = 0
            while cur[0] == 'Q':
                q1, q2 = cur[1]
                if tin1[q1] <= t1_in <= tout1[q1] and tin2[q2] <= t2_in <= tout2[q2]:
                    cur = cur[2]
                else:
                    cur = cur[3]
                d += 1
            assert cur[1] == (t1, t2), f"Target {(t1, t2)} misclassified as {cur[1]}"
            assert d <= max_allowed_depth

    return max_depth, leaf_count


# ---------------------------------------------------------------------------
# 3. Run all verification suites
# ---------------------------------------------------------------------------

def main():
    # Suite 1: Cross-check exact_w_edge_ranking vs exact_w_bruteforce_tree on 300 random trees
    state = 20261212
    def rint(lo, hi):
        nonlocal state
        state = (1103515245 * state + 12345) & 0x7FFFFFFF
        return lo + (state % (hi - lo + 1))

    for t in range(300):
        n = rint(2, 12)
        p = [-1] + [rint(0, v - 1) for v in range(1, n)]
        w_bf = exact_w_bruteforce_tree(p)
        w_er, mask0 = exact_w_edge_ranking(p)
        assert w_bf == w_er
        # Also verify Property B exactness: N*(T o+ 1) == N*(T) + 1
        p1, _ = build_chain_above(p, 1)
        _, mask1 = exact_w_edge_ranking(p1)
        assert mask1 == mask0 + 1
    print("[1] Cross-check exact_w_edge_ranking vs brute-force DP + N*(T o+ 1)=N*(T)+1 on 300/300 random trees: OK")

    # Suite 2: Exhaustive verification of T_1 = P_1(3) (n=21, w=7, w(T_1 x T_1) <= 12, gap >= 2!)
    p1, spec1 = build_P_k_with_spec(1, 3)
    assert len(p1) == 21
    w1_bf = exact_w_bruteforce_tree(p1)
    w1_er, mask1 = exact_w_edge_ranking(p1)
    assert w1_bf == 7 and w1_er == 7 and mask1 == (1 << 6)
    dt1 = build_product_decision_tree(spec1, spec1)
    h1, leaves1 = verify_decision_tree_exhaustive(dt1, p1, p1, 12)
    assert h1 == 12 and leaves1 == 441
    print(f"[2] T_1 = P_1(3): n={len(p1)}, w(T_1)={w1_bf} (brute-force + edge-ranking), "
          f"explicit tree on all {leaves1} targets of T_1 x T_1 has height={h1} <= 12 = 7+7-2 (gap >= 2): OK")

    # Suite 3: Exhaustive verification of T_2 = P_2(4) (n=404, w=13, w(T_2 x T_2) <= 23, gap >= 3!)
    p2, spec2 = build_P_k_with_spec(2, 4)
    assert len(p2) == 404
    w2_er, mask2 = exact_w_edge_ranking(p2)
    assert w2_er == 13 and mask2 == (1 << 12)
    dt2 = build_product_decision_tree(spec2, spec2)
    h2, leaves2 = verify_decision_tree_exhaustive(dt2, p2, p2, 23)
    assert h2 == 23 and leaves2 == 404 * 404
    print(f"[3] T_2 = P_2(4): n={len(p2)}, w(T_2)={w2_er} (N*={mask2}=2^12), "
          f"explicit tree on all {leaves2} targets of T_2 x T_2 has height={h2} <= 23 = 13+13-3 (gap >= 3): OK")

    # Suite 4: Explicit tree build & exact w(T_3) for T_3 = P_3(5) (n=39458, w=21, gap >= 4!)
    p3, _ = build_P_k_with_spec(3, 5)
    w3_er, mask3 = exact_w_edge_ranking(p3)
    assert w3_er == 21 and mask3 == (1 << 20)
    print(f"[4] T_3 = P_3(5): n={len(p3)}, w(T_3)={w3_er} (N*=2^20), theorem gives w(T_3 x T_3) <= 38 = 21+21-4 (gap >= 4): OK")

    # Suite 5: Exact symbolic induction check for k = 1..10 (T_k = P_k(k + 2))
    for k in range(1, 11):
        d = k + 2
        # Lower bound N_P, N_Q via exact recurrence
        N_P = (1 << d) - 1  # j=0: S_d
        w_P = d
        # Upper bound for product:
        # j=0: w(Q_0) = 2d, w(Q_0 x Q_0) <= 4d - 1
        w_Q = 2 * d
        w_QxQ = 4 * d - 1
        N_Q = ((1 << d) - 1) << d
        assert N_Q.bit_length() == 2 * d

        for j in range(k):
            # Step Q_j -> P_{j+1}, P_{j+1}+1
            M_j = (1 << d) if j == 0 else ((1 << ((j + 1) * d)) - 1)
            w_La_P = d if j == 0 else (j + 1) * d
            w_La_P1 = (d + 1) if j == 0 else (j + 1) * d
            assert (M_j - 1).bit_length() == w_La_P
            assert M_j.bit_length() == w_La_P1

            N_P_next = N_Q + M_j
            assert N_P_next == (1 << ((j + 2) * d))
            w_P_next = N_P_next.bit_length()
            assert w_P_next == (j + 2) * d + 1

            # Amplification bound on A x B for A, B in {P_{j+1}, P_{j+1}+1}
            target_AB = 2 * (j + 2) * d - j
            # Check YES, NO-YES, NO-NO for P x P
            assert 1 + w_QxQ <= target_AB
            assert 2 + w_Q + w_La_P <= target_AB
            assert 2 + w_La_P + w_P_next <= target_AB
            # If j < k - 1, we also need P+1 x P and P+1 x P+1 for Branching Lift to Q_{j+1}!
            if j < k - 1:
                assert 2 + w_Q + w_La_P1 <= target_AB
                assert 2 + w_La_P1 + w_P_next <= target_AB
                # Branching lift to Q_{j+1}
                w_Q_next = (d - 1) + w_P_next
                assert w_Q_next == (j + 3) * d
                N_Q_next = (((1 << d) - 1) << ((j + 2) * d)) + 1
                assert N_Q_next.bit_length() == w_Q_next
                w_QxQ_next = (2 * d - 2) + target_AB
                assert w_QxQ_next == 2 * (j + 3) * d - (j + 2)
                w_Q = w_Q_next
                N_Q = N_Q_next
                w_QxQ = w_QxQ_next
            N_P = N_P_next
            w_P = w_P_next
            w_PxP = target_AB

        gap = 2 * w_P - w_PxP
        assert w_P == (k + 1) * (k + 2) + 1
        assert gap == k + 1
    print("[5] Exact symbolic induction verified for k=1..10: w(T_k)=k^2+3k+3, gap(T_k x T_k) >= k+1 (up to gap >= 11): OK")
    print("PASS")


if __name__ == "__main__":
    main()
