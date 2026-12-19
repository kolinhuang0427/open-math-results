#!/usr/bin/env python3
"""Zero-float, zero-Div verification script for targets/gst-1210.7269-star-chordal/PROOF.md.

Tests:
  1. Lemma 1 exact characterization of monochromatic maximal stars (incl. isolated
     vertices, true-twin edges, strictly dominated vertices N[v] subsetneq N[u],
     and non-split chordal neighborhoods G[N(v)]) on 300 random chordal graphs +
     named edge cases.
  2. Lemma 2 + Lemma 3 nice-clique-tree DP + bottom-up static bits (e^t, r^t) for
     star k-list-coloring on 150 random chordal K_4-free graphs (k=2), 60 random
     chordal K_5-free graphs (k=3), and an explicit 3-child join-node stress graph.
  3. Part 4 lifted forall-L canonical-list DP for star 2-choosability on 10 named
     chordal K_4-free graphs + 30 random chordal K_4-free graphs (n=4, 5) against
     exact exhaustive enumeration over ALL canonical 2-list assignments (up to n
     colors, which is exact since a color appearing in only one list cannot cause
     a monochromatic maximal star).
  4. k=1 trivial characterization: star 1-colorable <=> star 1-choosable <=> E(G)=empty.
  5. AST check: zero ast.Div and zero float literals/constants in this script.
"""

import ast
import random
from itertools import combinations, product


def make_adj(n, edges):
    adj = [0] * n
    for u, v in edges:
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    return adj


def maximal_stars(n, adj):
    """Exact enumeration of maximal induced stars K_{1,r} (r >= 1)."""
    stars = set()
    # Maximal K_{1,1}: true-twin edges.
    for u in range(n):
        nu = adj[u] | (1 << u)
        for v in range(u + 1, n):
            if ((adj[u] >> v) & 1) and nu == (adj[v] | (1 << v)):
                stars.add((1 << u) | (1 << v))
    # Maximal K_{1,r} (r >= 2): center v + maximal IS of G[N(v)] of size >= 2.
    for v in range(n):
        nb_mask = adj[v]
        if nb_mask.bit_count() < 2:
            continue
        non_adj = [nb_mask & ~adj[u] & ~(1 << u) for u in range(n)]

        def bk(R, P, X):
            if P == 0 and X == 0:
                if R.bit_count() >= 2:
                    stars.add(R | (1 << v))
                return
            u = (P | X) & -(P | X)
            cands = P & ~non_adj[u.bit_length() - 1]
            while cands:
                vb = cands & -cands
                w = vb.bit_length() - 1
                bk(R | vb, P & non_adj[w], X & non_adj[w])
                P &= ~vb
                X |= vb
                cands &= ~vb

        bk(0, nb_mask, 0)
    return list(stars)


def is_star_coloring_from_stars(ms, cols):
    for s in ms:
        c0 = None
        same = True
        m = s
        while m:
            vb = m & -m
            m &= ~vb
            c = cols[vb.bit_length() - 1]
            if c0 is None:
                c0 = c
            elif c != c0:
                same = False
                break
        if same:
            return False
    return True


def is_star_coloring_lemma1(n, adj, cols):
    """Exact Lemma 1 checker (with N_G(v) != empty guard)."""
    # Condition (1): true-twin edge.
    for u in range(n):
        nu = adj[u] | (1 << u)
        for v in range(u + 1, n):
            if ((adj[u] >> v) & 1) and cols[u] == cols[v]:
                if nu == (adj[v] | (1 << v)):
                    return False
    # Condition (2): nonempty IDS I subset A_v(rho) of G[N_G(v)].
    for v in range(n):
        nb_mask = adj[v]
        if nb_mask == 0:
            continue
        nv = nb_mask | (1 << v)
        A = []
        m = nb_mask
        while m:
            vb = m & -m
            m &= ~vb
            u = vb.bit_length() - 1
            if cols[u] == cols[v] and (nv & ~(adj[u] | (1 << u))) != 0:
                A.append(u)
        # Check if exists nonempty independent set I subset A dominating nb_mask.
        for mask in range(1, 1 << len(A)):
            I = 0
            dom = 0
            bad = False
            for b, u in enumerate(A):
                if (mask >> b) & 1:
                    if I & adj[u]:
                        bad = True
                        break
                    I |= 1 << u
                    dom |= (1 << u) | adj[u]
            if not bad and (dom & nb_mask) == nb_mask:
                return False
    return True


def is_star_L_colorable_brute(ms, L):
    for cols in product(*L):
        if is_star_coloring_from_stars(ms, cols):
            return True
    return False


def is_chordal(n, adj):
    """Verify chordality via LexBFS/simplicial elimination check."""
    rem = (1 << n) - 1
    while rem:
        found = None
        m = rem
        while m:
            vb = m & -m
            m &= ~vb
            v = vb.bit_length() - 1
            nb = adj[v] & rem
            ok = True
            mm = nb
            while mm:
                ub = mm & -mm
                mm &= ~ub
                u = ub.bit_length() - 1
                if (adj[u] & (nb ^ ub)) != (nb ^ ub):
                    ok = False
                    break
            if ok:
                found = v
                break
        if found is None:
            return False
        rem ^= 1 << found
    return True


def is_split(n, adj):
    """Check if graph admits a split partition K (clique) + S (IS)."""
    for mask in range(1 << n):
        ok = True
        for i in range(n):
            in_k_i = (mask >> i) & 1
            for j in range(i + 1, n):
                in_k_j = (mask >> j) & 1
                if in_k_i and in_k_j and not ((adj[i] >> j) & 1):
                    ok = False
                    break
                if (not in_k_i) and (not in_k_j) and ((adj[i] >> j) & 1):
                    ok = False
                    break
            if not ok:
                break
        if ok:
            return True
    return False


def gen_chordal_ktree(n, max_clique_minus_1):
    """Generate chordal K_{max_clique_minus_1 + 2}-free graph with reverse-PEO 0..n-1."""
    adj = [0] * n
    bags = [0]
    for i in range(1, n):
        base = random.choice(bags)
        bl = [v for v in range(i) if (base >> v) & 1]
        sz = random.randint(0, min(max_clique_minus_1, len(bl)))
        sub = random.sample(bl, sz)
        m = sum(1 << v for v in sub)
        adj[i] = m
        for v in sub:
            adj[v] |= 1 << i
        bags.append(m | (1 << i))
    return adj


def build_nice_td(n, adj):
    """Build rooted nice clique-tree decomposition from reverse-PEO 0..n-1."""
    children = [[] for _ in range(n)]
    bags = [0] * n
    for i in range(n):
        prev = adj[i] & ((1 << i) - 1)
        bags[i] = prev | (1 << i)
        if i > 0:
            for j in range(i - 1, -1, -1):
                if (prev & bags[j]) == prev:
                    children[j].append(i)
                    break

    def make_forget(node, cur, tgt):
        m = cur & ~tgt
        while m:
            vb = m & -m
            v = vb.bit_length() - 1
            m &= ~vb
            cur &= ~vb
            node = ("forget", cur, v, (node,))
        return node

    def make_intro(node, cur, tgt):
        m = tgt & ~cur
        while m:
            vb = m & -m
            v = vb.bit_length() - 1
            m &= ~vb
            cur |= vb
            node = ("intro", cur, v, (node,))
        return node

    def build(i):
        B = bags[i]
        if not children[i]:
            return make_intro(("leaf", 0, None, ()), 0, B)
        subs = []
        for c in children[i]:
            cn = build(c)
            sep = bags[c] & B
            subs.append(make_intro(make_forget(cn, bags[c], sep), sep, B))
        cur = subs[0]
        for nxt in subs[1:]:
            cur = ("join", B, None, (cur, nxt))
        return cur

    return make_forget(build(0), bags[0], 0)


def static_twins(n, adj):
    twins = [0] * n
    for u in range(n):
        nu = adj[u] | (1 << u)
        for v in range(u + 1, n):
            if ((adj[u] >> v) & 1) and nu == (adj[v] | (1 << v)):
                twins[u] |= 1 << v
                twins[v] |= 1 << u
    return twins


def compute_static_bits(node, n):
    """Bottom-up O_k(1)-per-node static e^t(v) and r^t(v, w), matching PROOF.md."""
    kind, B_mask, x, kids = node
    bl = [v for v in range(n) if (B_mask >> v) & 1]
    if kind == "leaf":
        return {}, {}, {id(node): ({}, {})}
    if kind == "intro":
        ce, cr, cmap = compute_static_bits(kids[0], n)
        c_mask = B_mask ^ (1 << x)
        cl = [v for v in range(n) if (c_mask >> v) & 1]
        e = {}
        r = {}
        for v in bl:
            if v == x:
                e[v] = 1
                for w in bl:
                    if w != v:
                        r[(v, w)] = 1
            else:
                e[v] = ce[v]
                for w in bl:
                    if w != v:
                        r[(v, w)] = ce[v] if w == x else cr[(v, w)]
        cmap[id(node)] = (e, r)
        return e, r, cmap
    if kind == "forget":
        ce, cr, cmap = compute_static_bits(kids[0], n)
        e = {}
        r = {}
        for v in bl:
            e[v] = 0
            for w in bl:
                if w != v:
                    r[(v, w)] = cr[(v, w)]
        cmap[id(node)] = (e, r)
        return e, r, cmap
    e1, r1, cmap = compute_static_bits(kids[0], n)
    e2, r2, cmap2 = compute_static_bits(kids[1], n)
    cmap.update(cmap2)
    e = {}
    r = {}
    for v in bl:
        e[v] = e1[v] & e2[v]
        for w in bl:
            if w != v:
                r[(v, w)] = r1[(v, w)] & r2[(v, w)]
    cmap[id(node)] = (e, r)
    return e, r, cmap


def apply_intro(F_c, c_mask, B_mask, x, Lx, twins, ce, n):
    bl = [v for v in range(n) if (B_mask >> v) & 1]
    cl = [v for v in range(n) if (c_mask >> v) & 1]
    cidx = {v: i for i, v in enumerate(cl)}
    F_t = set()
    for rho_c, pv_c in F_c:
        for col_x in Lx:
            bad = False
            for u in cl:
                if ((twins[x] >> u) & 1) and rho_c[cidx[u]] == col_x:
                    bad = True
                    break
            if bad:
                continue
            rho_t = tuple(col_x if v == x else rho_c[cidx[v]] for v in bl)
            pv_t = []
            for v in bl:
                if v == x:
                    pv_t.append((frozenset(), frozenset(), tuple(1 for w in bl if w != x)))
                else:
                    d1_c, d2_c, hm_c = pv_c[cidx[v]]
                    hm_old = {w: val for w, val in zip([u for u in cl if u != v], hm_c)}
                    hx = 1 if (ce[v] == 1 or d1_c or d2_c) else 0
                    hm_t = tuple(hx if w == x else hm_old[w] for w in bl if w != v)
                    pv_t.append((d1_c, d2_c, hm_t))
            F_t.add((rho_t, tuple(pv_t)))
    return frozenset(F_t)


def apply_forget(F_c, c_mask, B_mask, x, cr, n):
    bl = [v for v in range(n) if (B_mask >> v) & 1]
    cl = [v for v in range(n) if (c_mask >> v) & 1]
    cidx = {v: i for i, v in enumerate(cl)}
    F_t = set()
    for rho_c, pv_c in F_c:
        col_x = rho_c[cidx[x]]
        d1_x, d2_x, hm_x = pv_c[cidx[x]]
        hm_x_map = {w: val for w, val in zip([u for u in cl if u != x], hm_x)}
        bad = False
        for w in bl:
            if rho_c[cidx[w]] == col_x and cr[(x, w)] == 0 and hm_x_map[w] == 1:
                bad = True
                break
        if bad or (B_mask in d2_x):
            continue
        rho_t = tuple(rho_c[cidx[v]] for v in bl)
        pv_t = []
        for v in bl:
            d1_v, d2_v, hm_v = pv_c[cidx[v]]
            hm_v_map = {w: val for w, val in zip([u for u in cl if u != v], hm_v)}
            nd1 = {D & ~(1 << x) for D in d1_v if (D >> x) & 1}
            nd2 = {D & ~(1 << x) for D in d2_v if (D >> x) & 1}
            if rho_c[cidx[v]] == col_x and hm_v_map[x] == 1:
                dom_all = B_mask & ~(1 << v)
                if cr[(v, x)] == 1:
                    nd1.add(dom_all)
                else:
                    nd2.add(dom_all)
            nhm = tuple(hm_v_map[w] for w in bl if w != v)
            pv_t.append((frozenset(nd1), frozenset(nd2), nhm))
        F_t.add((rho_t, tuple(pv_t)))
    return frozenset(F_t)


def apply_join(F_1, F_2, B_mask, e1, e2, n):
    bl = [v for v in range(n) if (B_mask >> v) & 1]
    by1 = {}
    for rho, pv in F_1:
        by1.setdefault(rho, []).append(pv)
    by2 = {}
    for rho, pv in F_2:
        by2.setdefault(rho, []).append(pv)
    F_t = set()
    for rho in by1:
        if rho not in by2:
            continue
        for pv1 in by1[rho]:
            for pv2 in by2[rho]:
                pv_t = []
                for i, v in enumerate(bl):
                    d1_1, d2_1, hm_1 = pv1[i]
                    d1_2, d2_2, hm_2 = pv2[i]
                    nd1 = set()
                    nd2 = set()
                    if e2[v] == 1:
                        nd1 |= d1_1
                        nd2 |= d2_1
                    if e1[v] == 1:
                        nd1 |= d1_2
                        nd2 |= d2_2
                    b1 = d1_1 | d2_1
                    b2 = d1_2 | d2_2
                    for a in b1:
                        for b in b2:
                            nd2.add(a | b)
                    nhm = tuple(a & b for a, b in zip(hm_1, hm_2))
                    pv_t.append((frozenset(nd1), frozenset(nd2), nhm))
                F_t.add((rho, tuple(pv_t)))
    return frozenset(F_t)


def dp_list_star_colorable(n, adj, L):
    twins = static_twins(n, adj)
    root = build_nice_td(n, adj)
    _, _, cmap = compute_static_bits(root, n)

    def eval_node(node):
        kind, B_mask, x, kids = node
        if kind == "leaf":
            return frozenset({((), ())})
        if kind == "intro":
            F_c = eval_node(kids[0])
            ce, _ = cmap[id(kids[0])]
            return apply_intro(F_c, B_mask ^ (1 << x), B_mask, x, L[x], twins, ce, n)
        if kind == "forget":
            F_c = eval_node(kids[0])
            _, cr = cmap[id(kids[0])]
            return apply_forget(F_c, B_mask | (1 << x), B_mask, x, cr, n)
        F_1 = eval_node(kids[0])
        F_2 = eval_node(kids[1])
        e1, _ = cmap[id(kids[0])]
        e2, _ = cmap[id(kids[1])]
        return apply_join(F_1, F_2, B_mask, e1, e2, n)

    return bool(eval_node(root))


def canon_L(L_bag):
    mp = {}
    nxt = 0
    out = []
    for lst in L_bag:
        nl = []
        for c in lst:
            if c not in mp:
                mp[c] = nxt
                nxt += 1
            nl.append(mp[c])
        out.append(tuple(sorted(nl)))
    return tuple(out), mp


def all_canon_lists(m, k):
    res = []

    def rec(idx, used, cur):
        if idx == m:
            res.append(tuple(cur))
            return
        for a in range(min(k, used) + 1):
            fresh = tuple(range(used, used + (k - a)))
            for old in combinations(range(used), a):
                cur.append(tuple(sorted(old + fresh)))
                rec(idx + 1, used + (k - a), cur)
                cur.pop()

    rec(0, 0, [])
    return res


def pull_back(F_can, inv):
    return frozenset((tuple(inv[c] for c in rho), pv) for rho, pv in F_can)


def dp_star_k_choosable(n, adj, k):
    twins = static_twins(n, adj)
    root = build_nice_td(n, adj)
    _, _, cmap = compute_static_bits(root, n)
    canon_cache = {m: all_canon_lists(m, k) for m in range(k + 2)}

    def eval_node(node):
        kind, B_mask, x, kids = node
        bl = [v for v in range(n) if (B_mask >> v) & 1]
        if kind == "leaf":
            return {(): frozenset({frozenset({((), ())})})}
        if kind == "intro":
            T_c = eval_node(kids[0])
            c_mask = B_mask ^ (1 << x)
            cl = [v for v in range(n) if (c_mask >> v) & 1]
            ce, _ = cmap[id(kids[0])]
            T_t = {}
            for L_t in canon_cache[len(bl)]:
                L_t_map = {v: L_t[i] for i, v in enumerate(bl)}
                L_c_can, mp = canon_L(tuple(L_t_map[v] for v in cl))
                inv = {nv: ov for ov, nv in mp.items()}
                new_T = {
                    apply_intro(pull_back(F_c_can, inv), c_mask, B_mask, x, L_t_map[x], twins, ce, n)
                    for F_c_can in T_c[L_c_can]
                }
                T_t[L_t] = frozenset(new_T)
            return T_t
        if kind == "forget":
            T_c = eval_node(kids[0])
            c_mask = B_mask | (1 << x)
            cl = [v for v in range(n) if (c_mask >> v) & 1]
            _, cr = cmap[id(kids[0])]
            T_t = {}
            for L_t in canon_cache[len(bl)]:
                L_t_map = {v: L_t[i] for i, v in enumerate(bl)}
                used = 0
                for lst in L_t:
                    if lst:
                        used = max(used, max(lst) + 1)
                new_T = set()
                for a in range(min(k, used) + 1):
                    fresh = tuple(range(used, used + (k - a)))
                    for old in combinations(range(used), a):
                        Lx = tuple(sorted(old + fresh))
                        L_c_can, mp = canon_L(tuple(Lx if v == x else L_t_map[v] for v in cl))
                        inv = {nv: ov for ov, nv in mp.items()}
                        for F_c_can in T_c[L_c_can]:
                            new_T.add(apply_forget(pull_back(F_c_can, inv), c_mask, B_mask, x, cr, n))
                T_t[L_t] = frozenset(new_T)
            return T_t
        T_1 = eval_node(kids[0])
        T_2 = eval_node(kids[1])
        e1, _ = cmap[id(kids[0])]
        e2, _ = cmap[id(kids[1])]
        T_t = {}
        for L_t in canon_cache[len(bl)]:
            new_T = set()
            for F_1 in T_1[L_t]:
                for F_2 in T_2[L_t]:
                    new_T.add(apply_join(F_1, F_2, B_mask, e1, e2, n))
            T_t[L_t] = frozenset(new_T)
        return T_t

    T_root = eval_node(root)
    return frozenset() not in T_root[()]


def is_2choosable_brute_exact(n, adj):
    """Exact forall-L check over ALL canonical 2-list assignments in N.

    Prunes any color appearing only once in the final assignment, since a unique
    color can never form a monochromatic maximal star (and replacing one color in
    a list by a fresh unique color makes the instance strictly easier). Hence for
    n vertices, every minimal uncolorable 2-list assignment uses at most n colors.
    """
    ms = maximal_stars(n, adj)
    max_cols = n

    def rec(i, used, cur):
        if i == n:
            return is_star_L_colorable_brute(ms, cur)
        for a in range(min(2, used) + 1):
            new_used = used + (2 - a)
            if new_used > max_cols:
                continue
            fresh = tuple(range(used, new_used))
            for old in combinations(range(used), a):
                cur.append(tuple(sorted(old + fresh)))
                if not rec(i + 1, new_used, cur):
                    cur.pop()
                    return False
                cur.pop()
        return True

    return rec(0, 0, [])


def check_ast_no_float_no_div():
    with open(__file__, "r", encoding="utf-8") as f:
        tree = ast.parse(f.read(), filename=__file__)
    divs = []
    floats = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            divs.append(node.lineno)
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats.append(node.lineno)
    assert not divs, f"Found ast.Div at lines {divs}"
    assert not floats, f"Found float constants at lines {floats}"


def main():
    check_ast_no_float_no_div()
    random.seed(20261213)

    # Test 1: Lemma 1 exact characterization on named edge cases + 300 random chordal graphs.
    edge_cases = [
        ("K_1", 1, make_adj(1, [])),
        ("2K_1", 2, make_adj(2, [])),
        ("K_2", 2, make_adj(2, [(0, 1)])),
        ("K_3", 3, make_adj(3, [(0, 1), (1, 2), (0, 2)])),
        ("K_3+leaf", 4, make_adj(4, [(0, 1), (1, 2), (0, 2), (0, 3)])),
        ("diamond", 4, make_adj(4, [(0, 1), (0, 2), (1, 2), (1, 3), (2, 3)])),
        ("butterfly", 5, make_adj(5, [(0, 1), (0, 2), (1, 2), (0, 3), (0, 4), (3, 4)])),
        # Non-split chordal neighborhood G[N(0)] = P_4 (vertices 1-2-3-4), 0 universal.
        ("apex_P4", 5, make_adj(5, [(0, 1), (0, 2), (0, 3), (0, 4), (1, 2), (2, 3), (3, 4)])),
        # Strictly dominated vertex test: 0-1-2 triangle + leaf 3 attached to 1 (N[0] subsetneq N[1]).
        ("strict_dom", 4, make_adj(4, [(0, 1), (1, 2), (0, 2), (1, 3)])),
        # 3-child join stress test: central K_3={0,1,2} with 3 distinct attached K_3's / leaves.
        ("join3", 9, make_adj(9, [
            (0, 1), (1, 2), (0, 2),
            (0, 3), (1, 3), (0, 4), (3, 4),
            (1, 5), (2, 5), (2, 6), (5, 6),
            (0, 7), (2, 7), (7, 8),
        ])),
    ]
    saw_nonsplit_nb = False
    for nm, n, adj in edge_cases:
        assert is_chordal(n, adj), f"{nm} not chordal!"
        ms = maximal_stars(n, adj)
        for _ in range(10):
            cols = tuple(random.randrange(2) for _ in range(n))
            assert is_star_coloring_from_stars(ms, cols) == is_star_coloring_lemma1(n, adj, cols), (nm, cols)
            cols3 = tuple(random.randrange(3) for _ in range(n))
            assert is_star_coloring_from_stars(ms, cols3) == is_star_coloring_lemma1(n, adj, cols3), (nm, cols3)

    for trial in range(300):
        n = random.randint(4, 10)
        adj = gen_chordal_ktree(n, random.choice([2, 3, 4]))
        assert is_chordal(n, adj)
        # Check if any G[N(v)] is non-split chordal.
        for v in range(n):
            nb = [u for u in range(n) if (adj[v] >> u) & 1]
            if 4 <= len(nb) <= 7:
                sub = make_adj(
                    len(nb),
                    [(i, j) for i in range(len(nb)) for j in range(i + 1, len(nb)) if (adj[nb[i]] >> nb[j]) & 1],
                )
                if not is_split(len(nb), sub):
                    saw_nonsplit_nb = True
        ms = maximal_stars(n, adj)
        for _ in range(3):
            cols = tuple(random.randrange(random.choice([2, 3])) for _ in range(n))
            assert is_star_coloring_from_stars(ms, cols) == is_star_coloring_lemma1(n, adj, cols), (trial, cols)
    assert saw_nonsplit_nb, "Expected at least one non-split chordal neighborhood G[N(v)]!"
    print("PASS Test 1: Lemma 1 exact equivalence (10 named + 300 random chordal graphs, non-split G[N(v)] covered)")

    # Test 2: Nice-TD DP + static bits for k=2 (150 graphs) and k=3 (60 graphs) + join3 stress test.
    for k, trials, n_lo, n_hi in [(2, 150, 4, 8), (3, 60, 5, 7)]:
        for trial in range(trials):
            n = random.randint(n_lo, n_hi)
            adj = gen_chordal_ktree(n, k)
            assert is_chordal(n, adj)
            ms = maximal_stars(n, adj)
            # Test both fixed list {0..k-1} (Part 3) and random lists from {0..5}.
            L_fix = [tuple(range(k)) for _ in range(n)]
            assert dp_list_star_colorable(n, adj, L_fix) == is_star_L_colorable_brute(ms, L_fix), (k, trial, "fix")
            L_rand = [tuple(random.sample(range(6), k)) for _ in range(n)]
            assert dp_list_star_colorable(n, adj, L_rand) == is_star_L_colorable_brute(ms, L_rand), (k, trial, "rand")
    # Explicit 3-child join-node stress test (n=9, k=2, K_4-free chordal).
    _, n9, adj9 = edge_cases[-1]
    ms9 = maximal_stars(n9, adj9)
    for _ in range(15):
        L9 = [tuple(random.sample(range(5), 2)) for _ in range(n9)]
        assert dp_list_star_colorable(n9, adj9, L9) == is_star_L_colorable_brute(ms9, L9), ("join3", L9)
    print("PASS Test 2: Nice-TD DP + static bits (150 k=2 + 60 k=3 random + 15 join3 trials, 0 mismatches)")

    # Test 3: Full lifted forall-L canonical-list DP (Part 4) for k=2!
    named_k2 = [
        ("K_3", 3, make_adj(3, [(0, 1), (1, 2), (0, 2)]), False),
        ("diamond", 4, make_adj(4, [(0, 1), (0, 2), (1, 2), (1, 3), (2, 3)]), True),
        ("P_4", 4, make_adj(4, [(0, 1), (1, 2), (2, 3)]), True),
        ("K_{1,3}", 4, make_adj(4, [(0, 1), (0, 2), (0, 3)]), True),
        ("K_3+leaf", 4, make_adj(4, [(0, 1), (1, 2), (0, 2), (0, 3)]), True),
        ("K_3+2leaves", 5, make_adj(5, [(0, 1), (1, 2), (0, 2), (0, 3), (1, 4)]), True),
        ("3_tri_fan", 5, make_adj(5, [(0, 1), (0, 2), (0, 3), (0, 4), (1, 2), (2, 3), (3, 4)]), True),
        ("butterfly", 5, make_adj(5, [(0, 1), (0, 2), (1, 2), (0, 3), (0, 4), (3, 4)]), False),
        ("K_3+3leaves", 6, make_adj(6, [(0, 1), (1, 2), (0, 2), (0, 3), (1, 4), (2, 5)]), True),
        ("diamond+2leaves", 6, make_adj(6, [(0, 1), (0, 2), (1, 2), (1, 3), (2, 3), (0, 4), (3, 5)]), True),
    ]
    for nm, n, adj, expected in named_k2:
        got = dp_star_k_choosable(n, adj, 2)
        assert got == expected, (nm, got, expected)
        if n <= 5:
            b = is_2choosable_brute_exact(n, adj)
            assert got == b, (nm, got, b)
    # 30 random n=4..5 chordal K_4-free graphs vs exact unbounded-color brute force!
    for trial in range(30):
        n = 4 if trial < 15 else 5
        adj = gen_chordal_ktree(n, 2)
        got = dp_star_k_choosable(n, adj, 2)
        b = is_2choosable_brute_exact(n, adj)
        assert got == b, (trial, n, adj, got, b)
    print("PASS Test 3: Part 4 full lifted forall-L star 2-choosability DP (10 named + 30 random exact)")

    # Test 4: k=1 equivalence to E(G)=empty.
    for n, edges in [(1, []), (3, []), (2, [(0, 1)]), (4, [(0, 1), (2, 3)])]:
        adj = make_adj(n, edges)
        ms = maximal_stars(n, adj)
        ok_col = is_star_L_colorable_brute(ms, [(0,) for _ in range(n)])
        assert ok_col == (len(edges) == 0)
    print("PASS Test 4: k=1 trivial equivalence (edgeless)")
    print("ALL CHECKS PASSED (AST CLEAN: 0 ast.Div, 0 float)!")


if __name__ == "__main__":
    main()
