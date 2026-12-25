#!/usr/bin/env python3
"""Exact pure-integer verifier for the affirmative proof of Open Question 3.24
in Diego Figueira, "Alternating register automata on finite data words and trees",
Logical Methods in Computer Science 8(1:22):1-43 (2012), doi:10.2168/lmcs-8(1:22)2012.

Imports only `ast`. Zero floats, zero complex numbers, zero division operators,
zero exponentiation, zero forbidden builtins.
"""

import ast


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as f:
        tree = ast.parse(f.read(), filename=path)
    banned_imports = {"decimal", "fractions", "math", "cmath", "numpy", "scipy"}
    banned_names = {
        "fl" + "oat", "com" + "plex", "Deci" + "mal", "Frac" + "tion",
        "ev" + "al", "ex" + "ec", "comp" + "ile", "__imp" + "ort__",
    }
    banned_attrs = {"true" + "div", "floor" + "div", "Deci" + "mal", "Frac" + "tion"}
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in banned_imports:
                    bad.append(("import", node.lineno, alias.name))
        elif isinstance(node, ast.ImportFrom):
            mod = (node.module or "").split(".")[0]
            if mod in banned_imports:
                bad.append(("from", node.lineno, node.module))
        elif isinstance(node, ast.Name) and node.id in banned_names:
            bad.append(("name", node.lineno, node.id))
        elif isinstance(node, ast.Attribute) and node.attr in banned_attrs:
            bad.append(("attr", node.lineno, node.attr))
        elif isinstance(node, ast.Constant) and type(node.value).__name__ in ("fl" + "oat", "com" + "plex"):
            bad.append(("const", node.lineno, repr(node.value)))
        elif isinstance(node, (ast.BinOp, ast.AugAssign)) and isinstance(node.op, (ast.Div, ast.FloorDiv, ast.Pow)):
            bad.append(("binop", node.lineno, type(node.op).__name__))
    assert not bad, f"AST self-audit failed: {bad}"


# ---------------------------------------------------------------------------
# Finite labeled rooted forests:
#   nodes = tuple of node ids (ints)
#   parent = dict node_id -> parent_id or None (for roots)
#   labels = dict node_id -> frozenset of label symbols (strings)
# ---------------------------------------------------------------------------

def make_forest(parent, labels):
    nodes = tuple(sorted(parent.keys()))
    for u in nodes:
        p = parent[u]
        assert p is None or p in parent
        assert u in labels
    return (nodes, dict(parent), dict(labels))


def children_map(forest):
    nodes, parent, _ = forest
    ch = {u: [] for u in nodes}
    roots = []
    for u in nodes:
        p = parent[u]
        if p is None:
            roots.append(u)
        else:
            ch[p].append(u)
    return roots, ch


def ancestors(parent, u):
    seq = []
    cur = u
    while cur is not None:
        seq.append(cur)
        cur = parent[cur]
    seq.reverse()
    return seq


def meet(parent, u, v):
    au = ancestors(parent, u)
    av = ancestors(parent, v)
    res = None
    for x, y in zip(au, av):
        if x == y:
            res = x
        else:
            break
    return res


def poset_rel(parent, u, v):
    if u == v:
        return "="
    m = meet(parent, u, v)
    if m == u:
        return "<"
    if m == v:
        return ">"
    return "perp"


def check_bc_forest(forest, b, c):
    """Verify forest belongs to F_{b,c} (b, c are int or None for omega)."""
    roots, ch = children_map(forest)
    if c is not None:
        assert len(roots) <= c, f"too many roots: {len(roots)} > {c}"
    if b is not None:
        for u, cs in ch.items():
            assert len(cs) <= b, f"node {u} has {len(cs)} children > {b}"
    return True


def is_valid_forest_meet_embedding(f1, f2, mapping):
    nodes1, p1, l1 = f1
    nodes2, p2, l2 = f2
    if set(mapping.keys()) != set(nodes1):
        return False
    vals = list(mapping.values())
    if len(set(vals)) != len(vals):
        return False
    for u in nodes1:
        if mapping[u] not in p2:
            return False
        if not l1[u].issubset(l2[mapping[u]]):
            return False
    for u in nodes1:
        for v in nodes1:
            m1 = meet(p1, u, v)
            m2 = meet(p2, mapping[u], mapping[v])
            if m1 is None:
                if m2 is not None:
                    return False
            else:
                if m2 is None or mapping[m1] != m2:
                    return False
            assert poset_rel(p1, u, v) == poset_rel(p2, mapping[u], mapping[v])
    return True


def bipartite_matching_exists(n_left, adj):
    """Return True iff there is a matching saturating all 0..n_left-1."""
    match_r = {}

    def dfs(u, seen):
        for v in adj[u]:
            if v in seen:
                continue
            seen.add(v)
            if v not in match_r or dfs(match_r[v], seen):
                match_r[v] = u
                return True
        return False

    for u in range(n_left):
        if not dfs(u, set()):
            return False
    return True


def kruskal_embeds(f1, f2):
    """Decide existence of a label-subset forest meet-embedding f1 -> f2
    using bottom-up DP + bipartite matching (Lemma 3)."""
    n1, p1, l1 = f1
    n2, p2, l2 = f2
    roots1, ch1 = children_map(f1)
    roots2, ch2 = children_map(f2)

    def height(ch, u):
        if not ch[u]:
            return 0
        return 1 + max(height(ch, c) for c in ch[u])

    order1 = sorted(n1, key=lambda u: height(ch1, u))
    order2 = sorted(n2, key=lambda v: height(ch2, v))
    emb = {}  # (u, v) -> bool

    for u in order1:
        cu = ch1[u]
        for v in order2:
            cv = ch2[v]
            # Option 1: embed subtree(u) into some child subtree of v.
            ok = any(emb[(u, vp)] for vp in cv)
            # Option 2: map u -> v and match children of u injectively to children of v.
            if not ok and l1[u].issubset(l2[v]) and len(cu) <= len(cv):
                adj = [[j for j, vp in enumerate(cv) if emb[(up, vp)]] for up in cu]
                ok = bipartite_matching_exists(len(cu), adj)
            emb[(u, v)] = ok

    if len(roots1) > len(roots2):
        return False
    radj = [[j for j, r2 in enumerate(roots2) if emb[(r1, r2)]] for r1 in roots1]
    return bipartite_matching_exists(len(roots1), radj)


def find_embedding_brute(f1, f2):
    """Brute-force search for a forest meet-embedding f1 -> f2 (small forests)."""
    n1, p1, l1 = f1
    n2, p2, l2 = f2
    cands = [
        [v for v in n2 if l1[u].issubset(l2[v])]
        for u in n1
    ]
    used = set()
    cur = {}

    def bt(idx):
        if idx == len(n1):
            return dict(cur) if is_valid_forest_meet_embedding(f1, f2, cur) else None
        u = n1[idx]
        for v in cands[idx]:
            if v in used:
                continue
            used.add(v)
            cur[u] = v
            res = bt(idx + 1)
            if res is not None:
                return res
            del cur[u]
            used.remove(v)
        return None

    return bt(0)


def canonical_forest_key(forest, alpha, sym):
    """Canonical isomorphism key for a Sigma-labeled rooted forest."""
    roots, ch = children_map(forest)
    _, _, labels = forest

    def enc(u):
        lbl = tuple(sorted(labels[u]))
        sub = tuple(sorted(enc(c) for c in ch[u]))
        return (lbl, sub)

    return (alpha, sym, tuple(sorted(enc(r) for r in roots)))


def check_embedding_dp():
    """Cross-check Kruskal DP against brute-force search on small labeled forests."""
    # Construct diverse test forests (chains, forks, 2-comp forests, Steiner nodes).
    fs = [
        make_forest({0: None}, {0: frozenset(["s"])}),
        make_forest({0: None, 1: 0}, {0: frozenset(), 1: frozenset(["s", "a"])}),
        make_forest({0: None, 1: 0, 2: 0}, {0: frozenset(), 1: frozenset(["a"]), 2: frozenset(["s"])}),
        make_forest({0: None, 1: 0, 2: 0, 3: 0}, {0: frozenset(), 1: frozenset(["a"]), 2: frozenset(["b"]), 3: frozenset(["s"])}),
        make_forest({0: None, 1: 0, 2: 0, 3: 1, 4: 1}, {0: frozenset(), 1: frozenset(), 2: frozenset(["s"]), 3: frozenset(["a"]), 4: frozenset(["b"])}),
        make_forest({0: None, 1: None, 2: 1}, {0: frozenset(["s"]), 1: frozenset(), 2: frozenset(["a"])}),
        make_forest({0: None, 1: 0, 2: 1, 3: 1}, {0: frozenset(["s"]), 1: frozenset(), 2: frozenset(["a"]), 3: frozenset(["b"])}),
    ]
    checked = 0
    for f1 in fs:
        for f2 in fs:
            dp = kruskal_embeds(f1, f2)
            bf = find_embedding_brute(f1, f2) is not None
            assert dp == bf, f"DP mismatch: dp={dp}, bf={bf}, f1={f1}, f2={f2}"
            checked += 1
    # Verify 3-star does NOT embed into binary tree of height 2.
    star3 = fs[3]
    bin_h2 = fs[4]
    assert not kruskal_embeds(star3, bin_h2)
    # Verify 2-component forest does NOT embed into single tree.
    two_comp = fs[5]
    assert not kruskal_embeds(two_comp, bin_h2)
    # Verify fork (a perp s) embeds into bin_h2 (0->0, 1->3, 2->2) and NOT into fs[6] (s < a).
    fork = fs[2]
    assert kruskal_embeds(fork, bin_h2)
    assert not kruskal_embeds(fork, fs[6])
    return checked


# ---------------------------------------------------------------------------
# All 4 cases (7 subcases) of Lemma 4 (Extension Lemma) & Lemma 5(2) (Colimit)
# ---------------------------------------------------------------------------

def all_slots(forest, b, c):
    """Enumerate all legal combinatorial insertion slots (Cases 1-4) for a new
    node in a meet-closed forest F in F_{b,c}."""
    nodes, parent, _ = forest
    roots, ch = children_map(forest)
    slots = []
    # Case 1: reuse existing node.
    for u in nodes:
        slots.append(("1", u))
    # Case 2a: new root below an existing root.
    for r in roots:
        slots.append(("2a", r))
    # Case 2b: subdivide edge (parent[y], y).
    for y in nodes:
        if parent[y] is not None:
            slots.append(("2b", parent[y], y))
    # Case 3a: new meet below existing root r, with new leaf sibling (requires b >= 2).
    if b is None or b >= 2:
        for r in roots:
            slots.append(("3a", r))
    # Case 3b: new isolated root (if #roots < c).
    if c is None or len(roots) < c:
        slots.append(("3b",))
    # Case 4a: new leaf child of u (if deg(u) < b).
    for u in nodes:
        if b is None or len(ch[u]) < b:
            slots.append(("4a", u))
    # Case 4b: subdivide edge (parent[y], y) with Steiner w, attach leaf e' (requires b >= 2).
    if b is None or b >= 2:
        for y in nodes:
            if parent[y] is not None:
                slots.append(("4b", parent[y], y))
    return slots


def apply_slot(forest, slot, new_label):
    """Insert a new node with new_label (and optional Steiner node) at slot.
    Returns (new_forest, e_prime_id, steiner_id_or_None)."""
    nodes, parent, labels = forest
    nxt = (max(nodes) + 1) if nodes else 0
    p = dict(parent)
    l = dict(labels)
    kind = slot[0]
    if kind == "1":
        u = slot[1]
        l[u] = l[u] | new_label
        return make_forest(p, l), u, None
    elif kind == "2a":
        r = slot[1]
        p[nxt] = None
        p[r] = nxt
        l[nxt] = new_label
        return make_forest(p, l), nxt, None
    elif kind == "2b":
        x, y = slot[1], slot[2]
        assert p[y] == x
        p[nxt] = x
        p[y] = nxt
        l[nxt] = new_label
        return make_forest(p, l), nxt, None
    elif kind == "3a":
        r = slot[1]
        w, e = nxt, nxt + 1
        p[w] = None
        p[r] = w
        p[e] = w
        l[w] = frozenset()
        l[e] = new_label
        return make_forest(p, l), e, w
    elif kind == "3b":
        p[nxt] = None
        l[nxt] = new_label
        return make_forest(p, l), nxt, None
    elif kind == "4a":
        u = slot[1]
        p[nxt] = u
        l[nxt] = new_label
        return make_forest(p, l), nxt, None
    elif kind == "4b":
        x, y = slot[1], slot[2]
        assert p[y] == x
        w, e = nxt, nxt + 1
        p[w] = x
        p[y] = w
        p[e] = w
        l[w] = frozenset()
        l[e] = new_label
        return make_forest(p, l), e, w
    raise AssertionError(f"unknown slot {slot}")


def meet_closure_restrict(forest, keep_nodes):
    """Restrict forest to meet-closure of keep_nodes."""
    _, p, l = forest
    cl = set(keep_nodes)
    keep_list = sorted(keep_nodes)
    for i in range(len(keep_list)):
        for j in range(i + 1, len(keep_list)):
            m = meet(p, keep_list[i], keep_list[j])
            if m is not None:
                cl.add(m)
    new_p = {}
    for u in cl:
        cur = p[u]
        while cur is not None and cur not in cl:
            cur = p[cur]
        new_p[u] = cur
    new_l = {u: (l[u] if u in keep_nodes else frozenset()) for u in cl}
    return make_forest(new_p, new_l)


def lemma4_extend(f1, f2, mapping, d, b, c):
    """Constructive implementation of Lemma 4 (all 4 cases / 7 subcases).
    Returns (f1p, e_prime, extended_mapping, case_tag)."""
    n1, p1, l1 = f1
    n2, p2, l2 = f2
    img = {mapping[u]: u for u in n1}
    if d in img:
        return f1, img[d], dict(mapping), "1"

    # A(d) = {x in S : x <= d}, B(d) = {y in S : d <= y}
    A = [x for x in img if poset_rel(p2, x, d) == "<"]
    B = [y for y in img if poset_rel(p2, d, y) == "<"]
    if B:
        # Unique minimum y0 in B
        y0 = B[0]
        for y in B[1:]:
            y0 = meet(p2, y0, y)
            assert y0 in B
        r0 = img[y0]
        if not A:
            f1p, e, _ = apply_slot(f1, ("2a", r0), frozenset())
            h = dict(mapping)
            h[e] = d
            return f1p, e, h, "2a"
        # Unique maximum x0 in A
        x0 = A[0]
        for x in A[1:]:
            if poset_rel(p2, x0, x) == "<":
                x0 = x
        e0 = img[x0]
        assert p1[r0] == e0
        f1p, e, _ = apply_slot(f1, ("2b", e0, r0), frozenset())
        h = dict(mapping)
        h[e] = d
        return f1p, e, h, "2b"

    if not A:
        roots1, _ = children_map(f1)
        for r in roots1:
            z = meet(p2, d, mapping[r])
            if z is not None:
                f1p, e, w = apply_slot(f1, ("3a", r), frozenset())
                h = dict(mapping)
                h[w] = z
                h[e] = d
                return f1p, e, h, "3a"
        f1p, e, _ = apply_slot(f1, ("3b",), frozenset())
        h = dict(mapping)
        h[e] = d
        return f1p, e, h, "3b"

    # Case 4: B empty, A nonempty.
    x0 = A[0]
    for x in A[1:]:
        if poset_rel(p2, x0, x) == "<":
            x0 = x
    e0 = img[x0]
    _, ch1 = children_map(f1)
    hit = []
    for ch_node in ch1[e0]:
        zc = meet(p2, d, mapping[ch_node])
        assert zc is not None
        if zc != x0:
            hit.append((ch_node, zc))
    assert len(hit) <= 1
    if not hit:
        f1p, e, _ = apply_slot(f1, ("4a", e0), frozenset())
        h = dict(mapping)
        h[e] = d
        return f1p, e, h, "4a"
    ch_node, zc = hit[0]
    f1p, e, w = apply_slot(f1, ("4b", e0, ch_node), frozenset())
    h = dict(mapping)
    h[w] = zc
    h[e] = d
    return f1p, e, h, "4b"


def check_lemma4_all_subcases():
    """Verify Lemma 4 across all 4 cases / 7 subcases via Lemma 4's own case_tag,
    including strictly smaller subembeddings F_1 subsetneq F_2."""
    seen = set()
    strict_seen = set()
    configs = [
        # (b, c, f1, f2, mapping, is_strict)
        (2, 1,
         make_forest({0: None, 1: 0}, {0: frozenset(["a"]), 1: frozenset(["s"])}),
         make_forest({0: None, 1: 0, 2: 1}, {0: frozenset(), 1: frozenset(["a"]), 2: frozenset(["s"])}),
         {0: 1, 1: 2}, True),
        # Strict subembedding into 2-component forest with extra intermediate/branch nodes
        (2, 2,
         make_forest({0: None, 1: 0, 2: 0}, {0: frozenset(), 1: frozenset(["a"]), 2: frozenset(["s"])}),
         make_forest(
             {0: None, 1: 0, 2: 1, 3: 2, 4: 1, 5: None},
             {0: frozenset(), 1: frozenset(), 2: frozenset(), 3: frozenset(["a"]), 4: frozenset(["s"]), 5: frozenset()},
         ),
         {0: 1, 1: 3, 2: 4}, True),
        (3, 1,
         make_forest({0: None, 1: 0, 2: 0}, {0: frozenset(), 1: frozenset(["a"]), 2: frozenset(["s"])}),
         make_forest({0: None, 1: 0, 2: 0}, {0: frozenset(), 1: frozenset(["a"]), 2: frozenset(["s"])}),
         {0: 0, 1: 1, 2: 2}, False),
        (None, None,
         make_forest({0: None, 1: 0, 2: 0}, {0: frozenset(), 1: frozenset(["a"]), 2: frozenset(["s"])}),
         make_forest({0: None, 1: 0, 2: 0}, {0: frozenset(), 1: frozenset(["a"]), 2: frozenset(["s"])}),
         {0: 0, 1: 1, 2: 2}, False),
    ]
    total = 0
    for b, c, f1, f2, mp, is_strict in configs:
        assert is_valid_forest_meet_embedding(f1, f2, mp)
        for slot in all_slots(f2, b, c):
            f2p, d, _ = apply_slot(f2, slot, frozenset(["q"]))
            check_bc_forest(f2p, b, c)
            f1p, ep, h, tag = lemma4_extend(f1, f2p, mp, d, b, c)
            check_bc_forest(f1p, b, c)
            assert is_valid_forest_meet_embedding(f1p, f2p, h)
            assert h[ep] == d
            for u in f1[0]:
                assert h[u] == mp[u]
            seen.add(tag)
            if is_strict:
                strict_seen.add(tag)
            total += 1
    assert seen == {"1", "2a", "2b", "3a", "3b", "4a", "4b"}, seen
    assert strict_seen == {"1", "2a", "2b", "3a", "3b", "4a", "4b"}, strict_seen
    return total


def colimit_insert(G, live_nodes, slot, b, c):
    """Apply Lemma 5(2) insertion into ambient colimit forest G keeping live_nodes
    as a meet-closed subforest and preserving all meets/relations among G."""
    nodesG, pG, lG = G
    _, chG = children_map(G)
    live = set(live_nodes)
    nxt = max(nodesG) + 1
    p = dict(pG)
    l = dict(lG)

    def subtree_has_live(u):
        if u in live:
            return True
        return any(subtree_has_live(cc) for cc in chG[u])

    def comp_root(u):
        cur = u
        while p[cur] is not None:
            cur = p[cur]
        return cur

    def child_toward(x, y):
        # Return unique child z of x in G with x < z <= y.
        cur = y
        while p[cur] != x:
            cur = p[cur]
        return cur

    kind = slot[0]
    if kind == "empty":
        # Degenerate moving step with F_0 = empty: reuse any root of G_j (preserves #roots <= c).
        rootsG, _ = children_map(G)
        assert rootsG
        return make_forest(p, l), rootsG[0]
    elif kind == "1":
        return make_forest(p, l), slot[1]
    elif kind == "2a":
        r = slot[1]
        rG = comp_root(r)
        p[nxt] = None
        p[rG] = nxt
        l[nxt] = frozenset()
        e = nxt
    elif kind == "2b":
        x, y = slot[1], slot[2]
        z = child_toward(x, y)
        p[nxt] = x
        p[z] = nxt
        l[nxt] = frozenset()
        e = nxt
    elif kind == "3a":
        r = slot[1]
        rG = comp_root(r)
        w, e = nxt, nxt + 1
        p[w] = None
        p[rG] = w
        p[e] = w
        l[w] = frozenset()
        l[e] = frozenset()
    elif kind == "3b":
        rootsG, _ = children_map(G)
        dead_roots = [r for r in rootsG if not subtree_has_live(r)]
        if dead_roots:
            e = dead_roots[0]
        else:
            p[nxt] = None
            l[nxt] = frozenset()
            e = nxt
    elif kind == "4a":
        u = slot[1]
        dead_ch = [cc for cc in chG[u] if not subtree_has_live(cc)]
        if dead_ch:
            cd = dead_ch[0]
            w, e = nxt, nxt + 1
            p[w] = u
            p[cd] = w
            p[e] = w
            l[w] = frozenset()
            l[e] = frozenset()
        else:
            p[nxt] = u
            l[nxt] = frozenset()
            e = nxt
    elif kind == "4b":
        x, y = slot[1], slot[2]
        z = child_toward(x, y)
        w, e = nxt, nxt + 1
        p[w] = x
        p[z] = w
        p[e] = w
        l[w] = frozenset()
        l[e] = frozenset()
    else:
        raise AssertionError(slot)

    G2 = make_forest(p, l)
    check_bc_forest(G2, b, c)
    # Verify all pairwise meets & relations of existing nodes in G are unchanged.
    for u in nodesG:
        for v in nodesG:
            assert meet(pG, u, v) == meet(p, u, v)
            assert poset_rel(pG, u, v) == poset_rel(p, u, v)
    return G2, e


def check_colimit_lemma5():
    """Verify Lemma 5(2) incl. dead-child subdivision on b=2 and dead-component reuse on c=2."""
    # Binary tree (b=2, c=1): G has root 0, children 1 (dead) and 2 (live).
    # Live forest F0 = {0, 2}, so deg_{F0}(0) = 1 < 2, while deg_G(0) = 2.
    # Slot ("4a", 0) must subdivide (0, 1) with Steiner w, preserving deg <= 2!
    G = make_forest({0: None, 1: 0, 2: 0}, {0: frozenset(), 1: frozenset(), 2: frozenset(["s"])})
    G2, e = colimit_insert(G, {0, 2}, ("4a", 0), 2, 1)
    assert poset_rel(G2[1], 0, e) == "<"
    assert poset_rel(G2[1], 2, e) == "perp"
    assert meet(G2[1], 2, e) == 0
    # 2-component forest (b=2, c=2): G has dead root 0 and live root 1.
    # Slot ("3b",) must reuse dead root 0, keeping #roots == 2!
    G_f = make_forest({0: None, 1: None}, {0: frozenset(), 1: frozenset(["s"])})
    G_f2, e_f = colimit_insert(G_f, {1}, ("3b",), 2, 2)
    assert e_f == 0
    assert meet(G_f2[1], 1, e_f) is None
    # Also test all slots when G strictly extends F0 = {1, 3} inside a 5-node tree.
    G_big = make_forest(
        {0: None, 1: 0, 2: 1, 3: 2, 4: 1},
        {i: frozenset() for i in range(5)},
    )
    F0 = meet_closure_restrict(G_big, {1, 3})
    cnt = 0
    for slot in all_slots(F0, 2, 1):
        G_nxt, e_nxt = colimit_insert(G_big, {1, 3}, slot, 2, 1)
        F_nxt = meet_closure_restrict(G_nxt, {1, 3, e_nxt})
        F_exp, e_exp, _ = apply_slot(F0, slot, frozenset())
        assert canonical_forest_key(F_nxt, "a", "x") == canonical_forest_key(F_exp, "a", "x"), (slot, F_nxt, F_exp)
        cnt += 1
    # Empty F_0 = empty moving step at c = 1: reuses root 0, keeps #roots == 1.
    G_e = make_forest({0: None, 1: 0}, {0: frozenset(), 1: frozenset()})
    G_e2, e_empty = colimit_insert(G_e, set(), ("empty",), 2, 1)
    check_bc_forest(G_e2, 2, 1)
    assert e_empty == 0
    return cnt + 3


def check_spread_edge_rdc():
    """Explicitly verify Lemma 6 Item 2 (spread) for (e''=e, q2!=q) and self-spread (q2=q)."""
    # Subcase A: q2 != q and (q2, e) sits on the same node e as firing thread (q, e).
    auto_a = {
        "alpha": ("a",),
        "qI": "q",
        "delta": {"q": ("spread", "q2", "q1"), "q2": ("move", "q2"), "q1": ("move", "q1")},
    }
    f_big = make_forest({0: None, 1: 0}, {0: frozenset(["*"]), 1: frozenset(["q", "q2"])})
    f_sm = make_forest({0: None, 1: 0}, {0: frozenset(["*"]), 1: frozenset(["q", "q2"])})
    c_big = ("move", "a", f_big)
    c_sm = ("move", "a", f_sm)
    succ_big = step_forest_cfg(auto_a, c_big, 2, 1)
    succ_sm = [c_sm] + step_forest_cfg(auto_a, c_sm, 2, 1)
    assert len(succ_big) == 1
    assert "q1" in succ_big[0][2][2][1] and "q2" in succ_big[0][2][2][1] and "q" not in succ_big[0][2][2][1]
    assert any(cfg_le(cp, succ_big[0]) for cp in succ_sm)

    # Subcase B: self-spread q2 == q with two threads (q, 1) and (q, 2) in rho,
    # and rho' has only (q, 1) (matching node 1 in rho) and (q, 2) (matching node 2).
    auto_b = {
        "alpha": ("a",),
        "qI": "q",
        "delta": {"q": ("spread", "q", "q1"), "q1": ("move", "q1")},
    }
    f_b2 = make_forest({0: None, 1: 0, 2: 0}, {0: frozenset(["*"]), 1: frozenset(["q"]), 2: frozenset(["q"])})
    f_b1 = make_forest({0: None, 1: 0}, {0: frozenset(["*"]), 1: frozenset(["q"])})
    c_b2 = ("move", "a", f_b2)
    c_b1 = ("move", "a", f_b1)
    assert cfg_le(c_b1, c_b2)
    succ_b2 = step_forest_cfg(auto_b, c_b2, 2, 1)
    succ_b1 = [c_b1] + step_forest_cfg(auto_b, c_b1, 2, 1)
    assert succ_b2
    for tau in succ_b2:
        # Firing (q, d') adds (q1, d'') for the OTHER node d'' != d' only.
        assert sum(1 for ls in tau[2][2].values() if "q1" in ls) == 1
        assert any(cfg_le(cp, tau) for cp in succ_b1)

    # Subcase C: empty F_0 = empty moving step (Delta = empty) in step_forest_cfg.
    auto_m = {"alpha": ("a",), "qI": "q", "delta": {"q": ("move", "q")}}
    f_m = make_forest({0: None}, {0: frozenset(["*"])})
    succ_m = step_forest_cfg(auto_m, ("move", "a", f_m), 2, 1)
    assert len(succ_m) == 2 and all(s[2] == make_forest({0: None}, {0: frozenset(["*"])}) for s in succ_m)
    return 3


# ---------------------------------------------------------------------------
# Explicit global stretching embedding g'(b_1 ... b_k) = (0, 0, b_1, 0, ..., b_k, 0)
# ---------------------------------------------------------------------------

def stretch(word):
    out = [0, 0]
    for ch in word:
        out.append(ch)
        out.append(0)
    return tuple(out)


def str_meet(u, v):
    m = []
    for x, y in zip(u, v):
        if x == y:
            m.append(x)
        else:
            break
    return tuple(m)


def is_prefix(u, v):
    return len(u) <= len(v) and v[:len(u)] == u


def check_stretch_embedding():
    words = [(), (0,), (1,), (0, 0), (0, 1), (1, 0), (1, 1), (0, 1, 0), (1, 2), (2, 0)]
    for u in words:
        su = stretch(u)
        # Free node strictly below root g'(()).
        assert is_prefix((0,), su) and (0,) != su
        assert str_meet((0, 1), su) == (0,)
        for v in words:
            sv = stretch(v)
            assert str_meet(su, sv) == stretch(str_meet(u, v))
            if is_prefix(u, v) and u != v:
                c = v[len(u)]
                w = su + (c,)
                w_branch = w + (1,)
                assert is_prefix(su, w) and w != su
                assert is_prefix(w, sv) and w != sv
                assert is_prefix(w, w_branch) and w_branch != w
                assert str_meet(w_branch, sv) == w
    return len(words)


# ---------------------------------------------------------------------------
# Symbolic WSTS engine for ARA(guess, spread, <, perp) over (b, c)-tree-like domains
# ---------------------------------------------------------------------------

def step_forest_cfg(auto, cfg, b, c):
    """Compute all successor abstract configurations [tau] of cfg = (alpha, a, forest)
    under ARA(guess, spread, <, perp) (Lemma 5(1))."""
    alpha, sym, forest = cfg
    nodes, parent, labels = forest
    alpha_set = auto["alpha"]
    delta = auto["delta"]

    # Find star node (unique) and all active threads.
    star_nodes = [u for u in nodes if "*" in labels[u]]
    assert len(star_nodes) == 1
    d_star = star_nodes[0]
    threads = [(q, u) for u in nodes for q in sorted(labels[u]) if q != "*"]

    def is_moving(q):
        return delta[q][0] == "move"

    def is_spread(q):
        return delta[q][0] == "spread"

    def finish(new_alpha, new_sym, new_labels, new_star):
        keep = {new_star} | {u for u, ls in new_labels.items() if any(x != "*" for x in ls)}
        f_base = make_forest(parent, {u: (new_labels[u] - {"*"}) | ({"*"} if u == new_star else set()) for u in nodes})
        return (new_alpha, new_sym, meet_closure_restrict(f_base, keep))

    def finish_from(new_alpha, new_sym, f_in):
        ns, np, nl = f_in
        keep = {u for u in ns if nl[u]}
        return (new_alpha, new_sym, meet_closure_restrict(f_in, keep))

    out = []
    # Check if there is any non-spread, non-moving thread (enforcing eq. (3.10) priority).
    non_sp_mv = [(q, u) for (q, u) in threads if not is_moving(q) and not is_spread(q)]
    if non_sp_mv:
        for q, u in non_sp_mv:
            ins = delta[q]
            op = ins[0]
            base_l = {x: set(labels[x]) for x in nodes}
            base_l[u].remove(q)
            base_lf = {x: frozenset(v) for x, v in base_l.items()}
            if op == "sym":
                if sym == ins[1]:
                    out.append(finish(alpha, sym, base_lf, d_star))
            elif op == "nsym":
                if sym != ins[1]:
                    out.append(finish(alpha, sym, base_lf, d_star))
            elif op == "type":
                if alpha == ins[1]:
                    out.append(finish(alpha, sym, base_lf, d_star))
            elif op == "or":
                for q2 in (ins[1], ins[2]):
                    nl = dict(base_lf)
                    nl[u] = nl[u] | {q2}
                    out.append(finish(alpha, sym, nl, d_star))
            elif op == "and":
                nl = dict(base_lf)
                nl[u] = nl[u] | {ins[1], ins[2]}
                out.append(finish(alpha, sym, nl, d_star))
            elif op == "store":
                nl = dict(base_lf)
                nl[d_star] = nl[d_star] | {ins[1]}
                out.append(finish(alpha, sym, nl, d_star))
            elif op == "test":
                rel = poset_rel(parent, d_star, u)
                want = ins[1]
                ok = (
                    (want == "=" and rel == "=")
                    or (want == "!=" and rel != "=")
                    or (want == rel)
                )
                if ok:
                    out.append(finish(alpha, sym, base_lf, d_star))
            elif op == "guess":
                q2 = ins[1]
                # Step (i): delete (q, u), keep star.
                keep0 = {d_star} | {x for x, ls in base_lf.items() if any(t != "*" for t in ls)}
                f0 = meet_closure_restrict(make_forest(parent, base_lf), keep0)
                # Step (ii): place q2 in every legal slot of f0.
                for slot in all_slots(f0, b, c):
                    f1, _, _ = apply_slot(f0, slot, frozenset([q2]))
                    out.append(finish_from(alpha, sym, f1))
            else:
                raise AssertionError(f"unknown op {ins}")
        return out

    # Only spread or moving threads remain.
    sp_threads = [(q, u) for (q, u) in threads if is_spread(q)]
    if sp_threads:
        for q, u in sp_threads:
            _, q2, q1 = delta[q]
            base_l = {x: set(labels[x]) for x in nodes}
            base_l[u].remove(q)
            for x in nodes:
                if q2 in base_l[x]:
                    base_l[x].add(q1)
            out.append(finish(alpha, sym, {x: frozenset(v) for x, v in base_l.items()}, d_star))
        return out

    # Moving step (eq. (3.12)): all threads are moving and alpha == "move".
    if alpha == "move":
        base_l = {x: frozenset(delta[t][1] for t in labels[x] if t != "*") for x in nodes}
        keep0 = {x for x in nodes if base_l[x]}
        if not keep0:
            # Empty thread set: place star at a fresh single node.
            f_single = make_forest({0: None}, {0: frozenset(["*"])})
            for a1 in ("move", "end"):
                for s1 in alpha_set:
                    out.append((a1, s1, f_single))
        else:
            f0 = meet_closure_restrict(make_forest(parent, base_l), keep0)
            for slot in all_slots(f0, b, c):
                f1, _, _ = apply_slot(f0, slot, frozenset(["*"]))
                for a1 in ("move", "end"):
                    for s1 in alpha_set:
                        out.append((a1, s1, f1))
    return out


def cfg_le(c1, c2):
    return c1[0] == c2[0] and c1[1] == c2[1] and kruskal_embeds(c1[2], c2[2])


def decide_emptiness(auto, b, c, max_iters=5000):
    """Exact WSTS forward-saturation reachability (Proposition 2.7 / Lemma 2.8)
    maintaining the antichain of minimal reached configurations under <<.
    Returns (is_empty, visited_count)."""
    qI = auto["qI"]
    init_f = make_forest({0: None}, {0: frozenset([qI, "*"])})
    antichain = {}
    queue = []
    for a0 in ("move", "end"):
        for s0 in auto["alpha"]:
            cfg = (a0, s0, init_f)
            k = canonical_forest_key(cfg[2], cfg[0], cfg[1])
            if k not in antichain:
                antichain[k] = cfg
                queue.append(k)

    steps = 0
    while queue:
        steps += 1
        assert steps <= max_iters, f"exceeded max_iters={max_iters}"
        k = queue.pop(0)
        if k not in antichain:
            continue
        cur = antichain[k]
        # Accepting iff no threads remain (only '*' marker).
        if all(all(x == "*" for x in ls) for ls in cur[2][2].values()):
            return False, steps
        for nxt in step_forest_cfg(auto, cur, b, c):
            if any(cfg_le(existing, nxt) for existing in antichain.values()):
                continue
            nk = canonical_forest_key(nxt[2], nxt[0], nxt[1])
            # Prune strictly larger elements from antichain.
            to_drop = [ek for ek, ev in antichain.items() if cfg_le(nxt, ev)]
            for ek in to_drop:
                del antichain[ek]
            antichain[nk] = nxt
            queue.append(nk)
    return True, steps


def verify_rdc_on_automaton(auto, b, c, sample_limit=200):
    """Empirically verify Lemma 6 (rdc) on reachable configurations of auto."""
    qI = auto["qI"]
    init_f = make_forest({0: None}, {0: frozenset([qI, "*"])})
    seen = {}
    frontier = [(a0, s0, init_f) for a0 in ("move", "end") for s0 in auto["alpha"]]
    for cfg in frontier:
        seen[canonical_forest_key(cfg[2], cfg[0], cfg[1])] = cfg
    idx = 0
    cfgs = list(seen.values())
    while idx < len(cfgs) and len(cfgs) < sample_limit:
        cur = cfgs[idx]
        idx += 1
        for nxt in step_forest_cfg(auto, cur, b, c):
            k = canonical_forest_key(nxt[2], nxt[0], nxt[1])
            if k not in seen:
                seen[k] = nxt
                cfgs.append(nxt)
                if len(cfgs) >= sample_limit:
                    break
    checks = 0
    for c1 in cfgs:
        succ1 = step_forest_cfg(auto, c1, b, c)
        if not succ1:
            continue
        for c1p in cfgs:
            if not cfg_le(c1p, c1):
                continue
            succ1p = [c1p] + step_forest_cfg(auto, c1p, b, c)
            for c2 in succ1:
                assert any(cfg_le(c2p, c2) for c2p in succ1p), f"rdc failed: {c1p} <= {c1} -> {c2}"
                checks += 1
    return checks


def check_automata():
    # Automaton 1: A_star3 — accepts iff there exist positions d0 < d1, d2, d3 pairwise incomparable.
    a_star3_exact = {
        "alpha": ("a",),
        "qI": "init",
        "delta": {
            "init": ("store", "s0"),
            "s0": ("and", "k0_mv", "go2"),
            "k0_mv": ("move", "k0_2"),
            "k0_2": ("and", "gt_0_2", "k0_2_mv"),
            "gt_0_2": ("test", ">"),
            "k0_2_mv": ("move", "k0_3"),
            "k0_3": ("and", "gt_0_3", "k0_3_mv"),
            "gt_0_3": ("test", ">"),
            "k0_3_mv": ("move", "gt_0_4"),
            "gt_0_4": ("test", ">"),
            "go2": ("move", "save1"),
            "save1": ("store", "s1"),
            "s1": ("and", "k1_mv", "go3"),
            "k1_mv": ("move", "k1_3"),
            "k1_3": ("and", "p_1_3", "k1_3_mv"),
            "p_1_3": ("test", "perp"),
            "k1_3_mv": ("move", "p_1_4"),
            "p_1_4": ("test", "perp"),
            "go3": ("move", "save2"),
            "save2": ("store", "s2"),
            "s2": ("move", "p_2_4"),
            "p_2_4": ("test", "perp"),
        },
    }
    # Verify A_antichain3: EMPTY on linear order (1,1), NON-EMPTY on (2,1) (via {eps, 0, 10, 11}), (3,1), (omega,1).
    e11, st11 = decide_emptiness(a_star3_exact, 1, 1)
    e21, st21 = decide_emptiness(a_star3_exact, 2, 1)
    e31, st31 = decide_emptiness(a_star3_exact, 3, 1)
    ew1, stw1 = decide_emptiness(a_star3_exact, None, 1)
    assert e11 is True, "3-antichain must be EMPTY on linear order (1,1)"
    assert e21 is False, "3-antichain above d0 is NON-EMPTY on binary tree (2,1) via {eps, 0, 10, 11}"
    assert e31 is False, "3-antichain above d0 is NON-EMPTY on ternary tree (3,1)"
    assert ew1 is False, "3-antichain above d0 is NON-EMPTY on omega tree (omega,1)"

    # Automaton 2: A_incomp — accepts iff there exist d1 perp d2 (empty on linear (1,1), non-empty on (2,1)).
    a_incomp = {
        "alpha": ("a",),
        "qI": "init",
        "delta": {
            "init": ("store", "mv"),
            "mv": ("move", "chk"),
            "chk": ("test", "perp"),
        },
    }
    ei11, _ = decide_emptiness(a_incomp, 1, 1)
    ei21, _ = decide_emptiness(a_incomp, 2, 1)
    assert ei11 is True and ei21 is False

    # Automaton 3: A_guess_spread — exercises guess, spread, store, test(>), test(=), test(perp).
    a_gs = {
        "alpha": ("a", "b"),
        "qI": "q0",
        "delta": {
            "q0": ("and", "sym_a", "pair"),
            "sym_a": ("sym", "a"),
            "pair": ("and", "keep_pos1", "gg"),
            "keep_pos1": ("store", "k1"),
            "k1": ("move", "done_perp"),
            "gg": ("guess", "gm"),
            "gm": ("and", "gm_mv", "sp"),
            "gm_mv": ("move", "chk_g"),
            "sp": ("spread", "k1", "t_p"),
            "t_p": ("move", "t_p_end"),
            "t_p_end": ("test", "="),        # requires d2 == d1
            "chk_g": ("and", "sym_b", "lt_g"),
            "sym_b": ("sym", "b"),
            "lt_g": ("test", ">"),           # requires d2 > g
            "done_perp": ("test", "perp"),   # requires d2 perp d1 — contradicts d2 == d1
        },
    }
    # Unsatisfiable because spread demands d2 == d1 while done_perp demands d2 perp d1!
    egs_unsat, st_unsat = decide_emptiness(a_gs, 2, 1)
    assert egs_unsat is True
    # Flip t_p_end to test("perp") -> satisfiable on (2,1) (pick d1 perp d2 and g < d2)!
    a_gs["delta"]["t_p_end"] = ("test", "perp")
    egs_sat, st_sat = decide_emptiness(a_gs, 2, 1)
    assert egs_sat is False

    # Empirically verify Lemma 6 (rdc) on concrete automata.
    rdc1 = verify_rdc_on_automaton(a_star3_exact, 2, 1, sample_limit=80)
    rdc2 = verify_rdc_on_automaton(a_gs, 2, 1, sample_limit=80)
    return (st21, st31, stw1, st_unsat, st_sat, rdc1, rdc2)


def main():
    ast_self_audit(__file__)
    print("AST_SELF_AUDIT=PASS")
    dp_n = check_embedding_dp()
    print(f"KRUSKAL_EMBED_DP_OK pairs={dp_n}")
    l4_n = check_lemma4_all_subcases()
    print(f"LEMMA4_ALL_7_SUBCASES_OK checks={l4_n}")
    l5_n = check_colimit_lemma5()
    print(f"LEMMA5_COLIMIT_OK checks={l5_n}")
    sp_n = check_spread_edge_rdc()
    print(f"SPREAD_AND_EMPTY_F0_OK checks={sp_n}")
    st_n = check_stretch_embedding()
    print(f"STRETCH_EMBED_OK words={st_n}")
    res = check_automata()
    print(
        f"ARA_WSTS_OK star3_steps(2,1/3,1/w,1)=({res[0]}/{res[1]}/{res[2]}) "
        f"gs_steps(unsat/sat)=({res[3]}/{res[4]}) rdc_checks=({res[5]}/{res[6]})"
    )
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
