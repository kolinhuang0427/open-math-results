#!/usr/bin/env python3
"""Exact, zero-float verifier for the proof of Kliemann-Shirazi-Srivastav
(arXiv:1611.05656v1 / Games 2017, 8(1):14) Conjecture (ii):
No tree on n >= 6 vertices is a swap equilibrium under extreme vertex destruction.

Verifies:
1. Naive definition-level cost/sep/rel computation (pure BFS, Fraction arithmetic, zero floats).
2. Exact witness-swap construction from PROOF.md (no brute-force search!) on:
   - ALL unlabeled trees on n = 6..13 (exact enumeration), verifying every intermediate claim.
   - Targeted adversarial trees exercising every single branch of PROOF.md
     (m=1 k>=3, m=1 k=2, Step 2 d1=1, Step 3a n1=1, Step 3b d1>=3, Step 3c d1=2 n2<=2n1,
      Step 3d d1=2 n2>2n1 with m>=3, m=2 am>a1, m=2 am=a1 L>=1, m=2 am=a1 L=0 Swap1 & Swap2),
     including n up to 403.
3. Uniqueness of P_3, P_4, P_5 for n = 3, 4, 5.
"""
from collections import Counter
from fractions import Fraction


def bfs_components_without(adj, forbidden):
    """Return list of connected components (as lists of vertices) of G - forbidden."""
    n = len(adj)
    seen = [False] * n
    seen[forbidden] = True
    comps = []
    for s in range(n):
        if seen[s]:
            continue
        comp = [s]
        seen[s] = True
        idx = 0
        while idx < len(comp):
            x = comp[idx]
            idx += 1
            for y in adj[x]:
                if not seen[y]:
                    seen[y] = True
                    comp.append(y)
        comps.append(comp)
    return comps


def is_connected_tree(adj):
    n = len(adj)
    edges = sum(len(nbrs) for nbrs in adj)
    if edges != 2 * (n - 1):
        return False
    seen = [False] * n
    stack = [0]
    seen[0] = True
    cnt = 1
    while stack:
        x = stack.pop()
        for y in adj[x]:
            if not seen[y]:
                seen[y] = True
                cnt += 1
                stack.append(y)
    return cnt == n


def exact_sep_and_vmax(adj):
    """Directly from eq:sep-beta & definition of separation (ordered pairs cut off)."""
    n = len(adj)
    seps = []
    for u in range(n):
        comps = bfs_components_without(adj, u)
        # sep(u) = n^2 - 1 - sum |K_i|^2
        s = n * n - 1 - sum(len(c) * len(c) for c in comps)
        seps.append(s)
    smax = max(seps)
    vmax = [u for u in range(n) if seps[u] == smax]
    return seps, smax, vmax


def exact_rel(adj, u, v):
    """Exact rel_G(u, v) = |{w in V : every v-w path visits u}| directly by definition."""
    n = len(adj)
    if u == v:
        return n - 1
    # Vertices reachable from v without passing through u
    seen = [False] * n
    seen[u] = True
    stack = [v]
    seen[v] = True
    reach = 1
    while stack:
        x = stack.pop()
        for y in adj[x]:
            if not seen[y]:
                seen[y] = True
                reach += 1
                stack.append(y)
    return n - reach


def exact_cost(adj, v, vmax=None):
    if vmax is None:
        _, _, vmax = exact_sep_and_vmax(adj)
    return Fraction(sum(exact_rel(adj, u, v) for u in vmax), len(vmax))


def do_swap(adj, a, b, c):
    assert b in adj[a] and c not in adj[a] and c != a and c != b
    new_adj = [list(nbrs) for nbrs in adj]
    new_adj[a].remove(b)
    new_adj[b].remove(a)
    new_adj[a].append(c)
    new_adj[c].append(a)
    assert is_connected_tree(new_adj), f"Swap ({a},{b},{c}) did not yield a tree"
    return new_adj


def component_containing(adj, forbidden, target):
    """Return sorted list of vertices in the component of G - forbidden containing target."""
    seen = {forbidden, target}
    comp = [target]
    idx = 0
    while idx < len(comp):
        x = comp[idx]
        idx += 1
        for y in adj[x]:
            if y not in seen:
                seen.add(y)
                comp.append(y)
    return comp


def find_leaf_in(adj, forbidden, start):
    """Return any leaf of T inside the component of T - forbidden containing start."""
    comp = component_containing(adj, forbidden, start)
    for x in comp:
        if len(adj[x]) == 1:
            return x
    raise AssertionError("No leaf in component")


def proof_witness_swap(adj):
    """Execute PROOF.md verbatim to produce (case_tag, a, b, c) and check every claim."""
    n = len(adj)
    assert n >= 8
    seps, smax, vmax = exact_sep_and_vmax(adj)
    m = len(vmax)
    vmax_set = set(vmax)

    # Lemma 2 (part 1): m == 1 (Kliemann-Shirazi-Srivastav Theorem)
    if m == 1:
        u = vmax[0]
        comps = bfs_components_without(adj, u)
        comps.sort(key=len)
        k = len(comps)
        assert k >= 2, "max-sep vertex cannot be a leaf"
        if k >= 3:
            k1, k2 = comps[0], comps[1]
            n1 = len(k1)
            r1 = next(x for x in k1 if u in adj[x])
            w = find_leaf_in(adj, u, k2[0])
            if n1 == 1:
                return "M1_k>=3_n1=1", r1, u, w, vmax, None
            # Try T'' = T + (a, b, w) with a a leaf of K_1
            a = find_leaf_in(adj, u, k1[0])
            b = adj[a][0]
            t2 = do_swap(adj, a, b, w)
            seps2, _, vm2 = exact_sep_and_vmax(t2)
            s_u2 = n * n - 1 - seps2[u]
            # Check if any z in K_1 or z == w is in vm2 (claimed impossible), or if x in Q \cap K_2 \ {w} has s''(x) <= s''(u)
            k1_set = set(k1)
            assert not (set(vm2) & k1_set) and w not in vm2
            c_old_a = exact_cost(adj, a, vmax)
            c_new_a = exact_cost(t2, a, vm2)
            if c_new_a < c_old_a:
                return "M1_k>=3_leaf", a, b, w, vmax, None
            # Otherwise some x in Q \cap K_2 \ {w} has s''(x) <= s''(u), so T' = T + (r1, u, w) has Vmax' cap (K_1 U {w}) = empty!
            t1 = do_swap(adj, r1, u, w)
            _, _, vm1 = exact_sep_and_vmax(t1)
            assert not (set(vm1) & k1_set) and w not in vm1
            return "M1_k>=3_root_rescue", r1, u, w, vmax, None
        else:
            k1, k2 = comps[0], comps[1]
            n2 = len(k2)
            assert n2 >= 4
            v = next(x for x in k2 if u in adj[x])
            assert len(adj[v]) <= 2, "deg(v) >= 3 contradicts unique max-sep"
            w = next(x for x in adj[v] if x != u)
            assert len(adj[w]) >= 2
            tag = "M1_k=2"
            return tag, u, v, w, vmax, {w}

    # Lemma 2 (part 2): V_max lies on a single path -> exactly 2 endpoints
    endpoints = []
    for u in vmax:
        comps = bfs_components_without(adj, u)
        hit_comps = [c for c in comps if any(x in vmax_set for x in c)]
        assert len(hit_comps) <= 2, "Lemma 2 violated: V_max not on a path!"
        if len(hit_comps) == 1:
            endpoints.append(u)
    assert len(endpoints) == 2, f"Expected 2 endpoints, got {endpoints}"

    def outer_info(u):
        comps = bfs_components_without(adj, u)
        k0 = next(c for c in comps if any(x in vmax_set for x in c))
        others = [c for c in comps if c is not k0]
        assert len(others) >= 1, "Endpoint cannot be a leaf"
        others.sort(key=len)
        alpha = 1 + sum(len(c) for c in others)
        return k0, others, alpha

    e1, e2 = endpoints
    k0_1, oth_1, a1 = outer_info(e1)
    k0_m, oth_m, am = outer_info(e2)
    if a1 > am:
        u1, um = e2, e1
        k0, others, alpha1, alpham = k0_m, oth_m, am, a1
        others_m = oth_1
    else:
        u1, um = e1, e2
        k0, others, alpha1, alpham = k0_1, oth_1, a1, am
        others_m = oth_m

    d1 = len(others)
    dm = len(others_m)
    n0 = len(k0)
    L = n - alpha1 - alpham
    assert L >= 0
    assert alpha1 <= alpham

    # Step 2: d1 == 1 (forces L == 0, m == 2, alpha1 == alpham == n/2, dm == 1)
    if d1 == 1:
        assert n % 2 == 0 and alpha1 == alpham == n // 2 and L == 0 and m == 2
        assert um in adj[u1] and dm == 1
        c = next(x for x in adj[um] if x != u1)
        return "STEP2_d1=1", u1, um, c, vmax, {c}

    # Step 3: d1 >= 2
    sizes = [len(c) for c in others]
    n1, n2 = sizes[0], sizes[1]
    assert n1 <= n2
    # Check fundamental inequality (1): n0^2 > 2 sum_{i<j} n_i n_j
    pair_sum = sum(sizes[i] * sizes[j] for i in range(d1) for j in range(i + 1, d1))
    assert n0 * n0 > 2 * pair_sum

    r1 = next(x for x in others[0] if u1 in adj[x])
    r2 = next(x for x in others[1] if u1 in adj[x])

    # Subcase 3a: n1 == 1
    if n1 == 1:
        c1 = others[0][0]
        return "STEP3a_n1=1", r2, u1, c1, vmax, vmax_set - {u1}

    # Subcase 3b: d1 >= 3, n1 >= 2
    if d1 >= 3:
        assert n0 > 2 * n1
        c1 = find_leaf_in(adj, u1, r1)
        return "STEP3b_d1>=3", r2, u1, c1, vmax, vmax_set - {u1}

    # Subcase 3c: d1 == 2, 2 <= n1 <= n2 <= 2*n1
    assert d1 == 2 and n1 >= 2
    if n2 <= 2 * n1:
        assert 2 * n0 * n1 > n2 * n2
        a = find_leaf_in(adj, u1, r1)
        b = adj[a][0]
        c2 = find_leaf_in(adj, u1, r2)
        return "STEP3c_n2<=2n1", a, b, c2, vmax, vmax_set - {u1}

    # Subcase 3d: d1 == 2, 2 <= n1, n2 > 2*n1
    assert n2 > 2 * n1
    w0 = next(x for x in k0 if u1 in adj[x])
    if m >= 3 or alpham > alpha1:
        return "STEP3d_w0_to_r2", w0, u1, r2, vmax, {r2}

    # Now m == 2 and alpham == alpha1
    if L >= 1:
        assert L <= alpha1 - 2
        assert w0 != um
        # V_max' must be a subset of Q \ {w0}
        return "STEP3d_m=2_L>=1", u1, w0, um, vmax, "SUBSET_Q"

    # Now m == 2, alpham == alpha1, L == 0 (u1 um in E, n = 2*alpha1)
    assert L == 0 and um in adj[u1] and n == 2 * alpha1
    assert dm >= 2
    others_m_sz = [len(c) for c in others_m]
    n1p, n2p = others_m_sz[0], others_m_sz[1]
    r1p = next(x for x in others_m[0] if um in adj[x])
    r2p = next(x for x in others_m[1] if um in adj[x])
    if n1p == 1:
        return "STEP3d_sym_3a", r2p, um, others_m[0][0], vmax, vmax_set - {um}
    if dm >= 3:
        c1p = find_leaf_in(adj, um, r1p)
        return "STEP3d_sym_3b", r2p, um, c1p, vmax, vmax_set - {um}
    if n2p <= 2 * n1p:
        ap = find_leaf_in(adj, um, r1p)
        bp = adj[ap][0]
        c2p = find_leaf_in(adj, um, r2p)
        return "STEP3d_sym_3c", ap, bp, c2p, vmax, vmax_set - {um}
    # Both have d=2, n2>2n1, L=0, alpham=alpha1
    t1 = do_swap(adj, u1, um, r1p)
    _, _, vm1 = exact_sep_and_vmax(t1)
    if vm1 == [r1p]:
        return "STEP3d_L=0_swap1", u1, um, r1p, vmax, {r1p}
    # Otherwise s1'(r1') >= s_min, so Swap 2 (r2', um, r1') yields V_max' = {u1}
    return "STEP3d_L=0_swap2", r2p, um, r1p, vmax, {u1}


def verify_tree(adj, expect_tag=None):
    tag, a, b, c, vmax, expected_vm = proof_witness_swap(adj)
    if expect_tag is not None:
        assert tag == expect_tag, f"Expected tag {expect_tag}, got {tag}"
    adj2 = do_swap(adj, a, b, c)
    _, _, vmax2 = exact_sep_and_vmax(adj2)
    if isinstance(expected_vm, set):
        assert set(vmax2) == expected_vm, f"{tag}: expected Vmax'={expected_vm}, got {vmax2}"
    elif expected_vm == "SUBSET_Q":
        # Compute path Q from b to c in T - a
        par = {b: None}
        q = [b]
        idx = 0
        while idx < len(q):
            x = q[idx]
            idx += 1
            for y in adj[x]:
                if y != a and y not in par:
                    par[y] = x
                    q.append(y)
        qset = set()
        cur = c
        while cur is not None:
            qset.add(cur)
            cur = par[cur]
        qset.discard(b)
        assert set(vmax2).issubset(qset) and len(vmax2) >= 1, f"{tag}: Vmax'={vmax2} not subset of {qset}"
    c_old = exact_cost(adj, a, vmax)
    c_new = exact_cost(adj2, a, vmax2)
    assert c_new < c_old, f"{tag}: swap ({a},{b},{c}) did not strictly improve: {c_old} -> {c_new}"
    return tag, c_old, c_new


def gen_trees(n):
    """Generate all non-isomorphic free trees on n vertices (AHU canonicalization)."""
    rooted = {1: [()]}
    for s in range(2, n + 1):
        res = []
        def part(rem, maxp, idx, cur):
            if rem == 0:
                res.append(tuple(cur))
                return
            for p in range(min(rem, maxp), 0, -1):
                tp = rooted[p]
                start = idx if p == maxp else 0
                for j in range(start, len(tp)):
                    cur.append(tp[j])
                    part(rem - p, p, j, cur)
                    cur.pop()
        part(s - 1, s - 1, 0, [])
        rooted[s] = res

    def to_adj(rt):
        adj = []
        def build(node, parent):
            u = len(adj)
            adj.append([])
            if parent is not None:
                adj[u].append(parent)
                adj[parent].append(u)
            for ch in node:
                build(ch, u)
        build(rt, None)
        return adj

    seen = set()
    trees = []
    half = n // 2
    for rt in rooted[n]:
        adj = to_adj(rt)
        par = [-1] * n
        order = [0]
        for x in order:
            for y in adj[x]:
                if y != par[x]:
                    par[y] = x
                    order.append(y)
        sz = [1] * n
        for x in reversed(order):
            if par[x] != -1:
                sz[par[x]] += sz[x]
        cents = [
            x for x in range(n)
            if max([n - sz[x]] + [sz[y] for y in adj[x] if y != par[x]]) <= half
        ]
        def enc(u, p):
            return "(" + "".join(sorted(enc(v, u) for v in adj[u] if v != p)) + ")"
        c = min(enc(x, -1) for x in cents)
        if c not in seen:
            seen.add(c)
            trees.append(adj)
    return trees


def is_se_exhaustive(adj):
    """Exact exhaustive check of ALL swaps and edge deletions from definition."""
    n = len(adj)
    _, _, vmax = exact_sep_and_vmax(adj)
    costs = [exact_cost(adj, a, vmax) for a in range(n)]
    for a in range(n):
        for b in adj[a]:
            # Removing ab disconnects any tree -> cost inf > costs[a]
            bcomp = component_containing(adj, a, b)
            for c in bcomp:
                if c == b:
                    continue
                adj2 = do_swap(adj, a, b, c)
                c2 = exact_cost(adj2, a)
                if c2 < costs[a]:
                    return False
    return True


def make_double_tree(k1_desc, k2_desc, gap, m_chain=(), k1p_desc=None, k2p_desc=None):
    adj = []
    def new():
        adj.append([])
        return len(adj) - 1
    def add(u, v):
        adj[u].append(v)
        adj[v].append(u)
    def build_branch(parent, spec):
        kind = spec[0]
        r = new()
        add(parent, r)
        if kind == "star":
            for _ in range(spec[1] - 1):
                add(r, new())
        elif kind == "path":
            p = r
            for _ in range(spec[1] - 1):
                x = new()
                add(p, x)
                p = x
        elif kind == "branches":
            for sz in spec[1]:
                c = new()
                add(r, c)
                for _ in range(sz - 1):
                    add(c, new())
    def add_path(u, length):
        p = u
        for _ in range(length):
            x = new()
            add(p, x)
            p = x
        return p
    u1 = new()
    for sp in k1_desc:
        build_branch(u1, sp)
    cur_L = 0
    prev = u1
    for Lj, tj in m_chain:
        prev = add_path(prev, Lj - cur_L)
        u = new()
        add(prev, u)
        prev = u
        add_path(u, tj)
        cur_L = Lj + tj + 1
    prev = add_path(prev, gap - cur_L)
    um = new()
    add(prev, um)
    for sp in (k2_desc if k1p_desc is None else k1p_desc):
        build_branch(um, sp)
    return adj


def main():
    # 1. Exact classification for n = 3, 4, 5, 6, 7
    for n in range(3, 8):
        ts = gen_trees(n)
        ses = [adj for adj in ts if is_se_exhaustive(adj)]
        if n <= 5:
            assert len(ses) == 1 and sorted(len(x) for x in ses[0]) == [1, 1] + [2] * (n - 2)
            print(f"PASS n={n}: {len(ts)} trees, unique SE is P_{n}")
        else:
            assert len(ses) == 0
            print(f"PASS n={n}: {len(ts)} trees, 0 SEs (exhaustive)")

    # 2. Verify PROOF.md verbatim on ALL unlabeled trees for n = 8..13
    tag_counts = Counter()
    for n in range(8, 14):
        ts = gen_trees(n)
        for adj in ts:
            tag, c0, c1 = verify_tree(adj)
            tag_counts[tag] += 1
        print(f"PASS n={n}: all {len(ts)} trees refuted directly by proof_witness_swap")
    print(f"  Tag distribution on n=8..13: {dict(sorted(tag_counts.items()))}")

    # 3. Verify Lemma 0 (Path Swap Formula) explicitly on all swaps of every tree n=6..8
    for n in range(6, 9):
        for adj in gen_trees(n):
            seps, smax, _ = exact_sep_and_vmax(adj)
            sval = [n * n - 1 - x for x in seps]
            for a in range(n):
                for b in adj[a]:
                    bcomp = component_containing(adj, a, b)
                    beta = len(bcomp)
                    alpha = n - beta
                    for c in bcomp:
                        if c == b:
                            continue
                        adj2 = do_swap(adj, a, b, c)
                        seps2, _, _ = exact_sep_and_vmax(adj2)
                        sval2 = [n * n - 1 - x for x in seps2]
                        # Compute path Q from b to c
                        par = {b: None}
                        q = [b]
                        idx = 0
                        while idx < len(q):
                            x = q[idx]
                            idx += 1
                            for y in adj[x]:
                                if y != a and y not in par:
                                    par[y] = x
                                    q.append(y)
                        qpath = []
                        cur = c
                        while cur is not None:
                            qpath.append(cur)
                            cur = par[cur]
                        qpath.reverse()
                        qset = set(qpath)
                        for z in range(n):
                            if z not in qset:
                                assert sval2[z] == sval[z]
                                assert exact_rel(adj2, z, a) == exact_rel(adj, z, a)
                        for i, x in enumerate(qpath):
                            Li = 0 if i == 0 else len(component_containing(adj, x, b)) - alpha
                            Ri = 0 if i == len(qpath) - 1 else len(component_containing(adj, x, c))
                            assert sval2[x] == sval[x] + 2 * alpha * (Ri - Li)
                            assert exact_rel(adj2, x, a) == beta - Ri
    print("PASS Lemma 0 (Path Swap Formula) checked exhaustively on all swaps for n=6..8")

    # 4. Targeted adversarial trees hitting every Step 2 / Step 3 branch!
    # Helper for single-center star-of-branches trees (m=1, k>=3)
    def make_star_branches(specs):
        adj = []
        def new():
            adj.append([])
            return len(adj) - 1
        def add(u, v):
            adj[u].append(v)
            adj[v].append(u)
        u = new()
        for kind, sz in specs:
            r = new()
            add(u, r)
            if kind == "star":
                for _ in range(sz - 1):
                    add(r, new())
            elif kind == "path":
                p = r
                for _ in range(sz - 1):
                    x = new()
                    add(p, x)
                    p = x
        return adj

    # Verify the exact KSS swap-article.tex L878-890 gap witness explicitly
    gap_adj = make_star_branches([("star", 12), ("path", 12), ("path", 12)])
    _, _, gap_vm0 = exact_sep_and_vmax(gap_adj)
    assert gap_vm0 == [0]
    gap_t1 = do_swap(gap_adj, 1, 0, 24)
    _, _, gap_vm1 = exact_sep_and_vmax(gap_t1)
    assert gap_vm1 == [1] and exact_cost(gap_t1, 1, gap_vm1) == 36 > 25 == exact_cost(gap_adj, 1, gap_vm0)
    print("PASS KSS L878-890 gap witness verified: K_1=K_{1,11}, K_2=P_12, K_3=P_12 -> Vmax'={r1}, cost 25->36")

    cases = [
        # m=1, k>=3 where KSS's published swap (r1, u, w) FAILS (Vmax'={r1}), rescued by our leaf->leaf swap!
        ("M1_k>=3_leaf", gap_adj),
        # m=1, k>=3 where leaf->leaf worsens (Vmax''={r2}), rescued by our root->leaf swap!
        ("M1_k>=3_root_rescue", make_star_branches([("star", 4), ("star", 10), ("star", 10)])),
        # m=1, k>=3 with n1=1
        ("M1_k>=3_n1=1", make_star_branches([("star", 1), ("path", 5), ("path", 5)])),
        # Step 2: d1=1, L=0, m=2, n=2k (even)
        # Wait: make d1=1, n=8: path of 3 (n1=3) - u1 - u2 - path of 3 (n1'=3)!
        ("STEP2_d1=1", make_double_tree([("path", 3)], [("path", 3)], 0)),
        # Step 3a: n1=1, d1=2
        ("STEP3a_n1=1", make_double_tree([("star", 1), ("star", 3)], [("star", 1), ("star", 3)], 0)),
        # Step 3b: d1>=3, n1>=2
        ("STEP3b_d1>=3", make_double_tree([("star", 2), ("star", 2), ("star", 2)], [("star", 2), ("star", 2), ("star", 2)], 0)),
        # Step 3c: d1=2, 2<=n1<=n2<=2n1
        ("STEP3c_n2<=2n1", make_double_tree([("star", 5), ("star", 5)], [("star", 5), ("star", 5)], 0)),
        # Step 3d with m=2, L=0, Swap 1 (small K1' so s1'(r1') < s_min): K1'=star(12), K2'=star(25), alpha1=38 -> wait: 2*38+1+11=88 < 144!
        ("STEP3d_L=0_swap1", make_double_tree([("star", 12), ("star", 25)], [("star", 12), ("star", 25)], 0)),
        # Step 3d with m=2, L=0, Swap 2 (s1'(r1') >= s_min): K1' split into [10, 1] (plus r1' -> n1'=12) gives
        # s_K1'(r1')=101, 2*n2'+1+s_K1'(r1')=51+101=152 > 144=n1'^2, so s1'(r1') = s(um)+8 > s_min!
        ("STEP3d_L=0_swap2", make_double_tree(
            [("branches", [10, 1]), ("star", 25)],
            [("branches", [10, 1]), ("star", 25)],
            0,
        )),
        # Step 3d with m=2, L>=1, alpha1=alpham: K1=star(12), K2=star(25), L=10
        ("STEP3d_m=2_L>=1", make_double_tree([("star", 12), ("star", 25)], [("star", 12), ("star", 25)], 10)),
        # Step 3d with m=2, alpham > alpha1: n1=5, n2=11 (a1=17), um has d_m=1 with path(20) (am=21)?
        # Solve s(u1)=s(um) with a1=17 (n1=5,n2=11 -> 146), L=0, dm=1 (am=18 -> 289): no!
        # Take n1=3, n2=7 (a1=11, s_in=58), um has n1'=4, n2'=8 (am=13, s_in=80): check!
        # s(u1) = (13+L)^2 + 58; s(um) = (11+L)^2 + 80 => 4L + 48 = 22 -> impossible.
        # Need s_in(um) > s_in(u1) by (am^2 - a1^2 + 2L(am-a1))!
        # Take a1=11 (n1=3,n2=7, s_in=58), am=12 (n1'=1,n2'=10, s_in=101), L=0:
        # s(u1) = 12^2 + 58 = 202; s(um) = 11^2 + 101 = 222.
        # Take a1=11 (n1=3,n2=7, s_in=58), am=12 (n1'=2,n2'=9, s_in=85): 202 vs 206.
        # Take a1=11 (n1=3,n2=7, s_in=58), am=12 (n1'=3,n2'=8, s_in=73): 202 vs 194.
        # Take a1=16 (n1=5,n2=10? no n2=11,a1=17,s_in=146), am=18 (n1'=1,n2'=16,s_in=257), L=0: 324+146=470 vs 289+257=546.
        # Take a1=17 (n1=5,n2=11, s_in=146), am=18 (n1'=3,n2'=14, s_in=205), L=0: 470 vs 494.
        # Take a1=17 (n1=5,n2=11, s_in=146), am=18 (n1'=4,n2'=13, s_in=185), L=2: (20)^2+146=546 vs 19^2+185=546! EXACT TIE!
        ("STEP3d_w0_to_r2", make_double_tree([("star", 5), ("star", 11)], [("star", 4), ("star", 13)], 2)),
        # Step 3d with m=5 (n=97): n1=12, n2=25, a=38, L=21, chain=[(1,5),(9,4),(14,5)]
        ("STEP3d_w0_to_r2", make_double_tree(
            [("star", 12), ("star", 25)],
            [("star", 12), ("star", 25)],
            21,
            m_chain=[(1, 5), (9, 4), (14, 5)],
        )),
        # Step 3d with m=6 (n=403): n1=25, n2=125, a=151, L=101, chain=[(26,5),(40,3),(57,3),(69,5)]
        ("STEP3d_w0_to_r2", make_double_tree(
            [("star", 25), ("branches", [35, 35] + [1] * 54)],
            [("star", 25), ("branches", [35, 35] + [1] * 54)],
            101,
            m_chain=[(26, 5), (40, 3), (57, 3), (69, 5)],
        )),
    ]
    for expect_tag, adj in cases:
        assert is_connected_tree(adj)
        tag, c0, c1 = verify_tree(adj, expect_tag=expect_tag)
        print(f"PASS adversarial {expect_tag:18s} (n={len(adj):3d}): cost {c0} -> {c1}")

    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
