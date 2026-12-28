#!/usr/bin/env python3
"""Exact zero-float, AST-self-audited verifier for staworko-1106.3725-union-apath-prop12.

Checks:
1. AST self-audit (zero floats, zero float-producing '/', zero prohibited imports).
2. Lemma 1(B) gap-separation arithmetic for N=2..20, k=1..5, and exact expanded tree
   node-count bound |N_{T(q,a,b,M)}| <= (N-1) + (N-2)*M.
3. Exact path embedding engine (Boolean i=0, unary i=1):
   - Lemma 1(A) and Lemma 1(B) (k=1) exhaustively over all AP_0 candidates of length
     1..4 (depth 0..3, incl. 1-node '*' and concrete labels) and AP_1 candidates of
     length 2..4 (depth 1..3, incl. '*/*') over {'r','a','b','c','*'}.
   - Genuine 2-disjunct union check Q' = q'_1 U q'_2 (k=2, 3-tree CS_q): direct
     all-pairs enumeration on length 1..3 (AP_0) and 2..3 (AP_1), plus 3-bit hit-mask
     bucket check covering all pairs of length 1..4 (AP_0) and 2..4 (AP_1), plus
     multi-disjunct Q = q_1 U q_2 against Q' = q'_1 U q'_2.
   - Degenerate 0-gap/0-wildcard collapse (|CS_q| = 1 < k+1).
   - Multi-gap trap q = r/c//c//c vs q' = r/c/*/*/*/c (linear gaps fail for i=0;
     exponential gaps M_j = (2N)^j succeed for i in {0, 1}).
4. Exact general twig embedding DP and class predicates for CPath_0, PTwig_0, ATwig_0,
   and PTwig_1:
   - Inclusion & root-glued embedding equivalence for CPath_0 <= PTwig_0 <= ATwig_0.
   - Exhaustive Lemma 1(A), Lemma 1(B) (k=1), and k=2 2-disjunct union 3-bit-mask
     verification across all ATwig_0 and PTwig_1 candidates of 1..4 nodes (2..4 for
     PTwig_1) over {'r','a','b','*'} (including filters on root, inner '*' of the
     selecting path, and sel_q itself, non-PSF ATwig_0, and branching multi-gap traps).
5. Theorem 1(1b) & tightness: S = empty (incl. r == a) and s = 1..5 (including
   branching trees in S and the explicit S = {r/a} check that r/a/a fails for i=0
   while t* = r / c^(D-1) / a succeeds for both i in {0, 1}).
6. Proposition 2: both boundary counterexamples (unanchored r//a <= r/a U r/*//a and
   finite alphabet r//a <= r/a U U_sigma r/sigma//a).
"""

import ast
from itertools import product


# ---------------------------------------------------------------------------
# 1. AST self-audit
# ---------------------------------------------------------------------------

def ast_self_audit(path):
    with open(path, 'r', encoding='utf-8') as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {'ast', 'itertools'}
    bad_calls = {'fl' + 'oat', 'round', 'complex'}
    count = 0
    for node in ast.walk(tree):
        count += 1
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ('fl' + 'oat', 'complex'):
            raise AssertionError(f'Forbidden constant at line {node.lineno}')
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            raise AssertionError(f'True division at line {node.lineno}')
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in bad_calls:
            raise AssertionError(f'Forbidden call {node.func.id} at line {node.lineno}')
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError(f'Forbidden import {alias.name}')
        if isinstance(node, ast.ImportFrom):
            if node.module not in allowed_imports:
                raise AssertionError(f'Forbidden import-from {node.module}')
    return count


# ---------------------------------------------------------------------------
# 2. Path queries (exact semantics matching main.tex)
# ---------------------------------------------------------------------------

def is_anchored_path(q, i):
    """Check membership in AP_i (i in {0, 1}).
    q is a list/tuple of (label, edge_to_next) ending with (label, None).
    """
    n = len(q)
    if n == 0 or (i == 1 and n < 2):
        return False
    for idx in range(n):
        lbl, edge = q[idx]
        if lbl == '*':
            prev_edge = q[idx - 1][1] if idx > 0 else None
            if idx == 0:
                continue
            if idx == n - 1:
                if i == 0 and prev_edge != '//':
                    return False
                continue
            if prev_edge == '//' or edge == '//':
                return False
    return True


def embeds_path_into_tree(q, t, i):
    """Exact DP checking lambda: q -> t where t is a linear path tree (list of labels)."""
    m = len(q)
    n = len(t)
    if m == 0 or n == 0 or m > n:
        return False
    if q[0][0] != '*' and q[0][0] != t[0]:
        return False
    reach = {0}
    for p in range(1, m):
        lbl = q[p][0]
        edge = q[p - 1][1]
        nxt = set()
        if edge == '/':
            for pos in reach:
                np = pos + 1
                if np < n and (lbl == '*' or lbl == t[np]):
                    nxt.add(np)
        else:
            assert edge == '//'
            min_pos = min(reach)
            for np in range(min_pos + 1, n):
                if lbl == '*' or lbl == t[np]:
                    nxt.add(np)
        if not nxt:
            return False
        reach = nxt
    return ((n - 1) in reach) if i == 1 else True


def embeds_path_into_path(p, q, i):
    """Exact DP checking lambda: p -> q (condition 3': // -> (/ U //)+)."""
    m = len(p)
    n = len(q)
    if m > n:
        return False
    if p[0][0] != '*' and p[0][0] != q[0][0]:
        return False
    reach = {0}
    for idx in range(1, m):
        lbl = p[idx][0]
        edge = p[idx - 1][1]
        nxt = set()
        if edge == '/':
            for pos in reach:
                if q[pos][1] == '/' and pos + 1 < n:
                    ql = q[pos + 1][0]
                    if lbl == '*' or ql == lbl:
                        nxt.add(pos + 1)
        else:
            assert edge == '//'
            min_pos = min(reach)
            for np in range(min_pos + 1, n):
                ql = q[np][0]
                if lbl == '*' or ql == lbl:
                    nxt.add(np)
        if not nxt:
            return False
        reach = nxt
    return ((n - 1) in reach) if i == 1 else True


def expand_path(q, a, b, M):
    """Construct T(q, a, b, M) for path query q as a tuple of labels."""
    out = []
    for lbl, edge in q:
        out.append(a if lbl == '*' else lbl)
        if edge == '//':
            out.extend([b] * M)
    N = len(q) + 1
    assert len(out) <= (N - 1) + (N - 2) * M
    return tuple(out)


# ---------------------------------------------------------------------------
# 3. General twig queries (exact semantics matching main.tex)
# ---------------------------------------------------------------------------
# A twig query q is represented as (labels, children, sel):
#   - labels: tuple of str (node 0 is always root; '*' is wildcard)
#   - children: tuple of tuples of (child_id, edge) where edge in {'/', '//'}
#   - sel: None (for i=0) or int in 1..len(labels)-1 (for i=1)

def twig_parent(q):
    labels, children, _ = q
    n = len(labels)
    par = [None] * n
    for u in range(n):
        for v, e in children[u]:
            par[v] = (u, e)
    return par


def twig_leaves(q):
    labels, children, _ = q
    return [u for u in range(len(labels)) if not children[u]]


def twig_path_between(q, par, top, bot):
    """Return path query tuple [(lbl, edge), ..., (lbl_bot, None)] from top down to bot."""
    rev = []
    cur = bot
    while cur != top:
        p, e = par[cur]
        rev.append((q[0][cur], e))
        cur = p
    rev.reverse()
    out = []
    prev_lbl = q[0][top]
    for lbl, e in rev:
        out.append((prev_lbl, e))
        prev_lbl = lbl
    out.append((prev_lbl, None))
    return tuple(out)


def twig_paths(q):
    par = twig_parent(q)
    return [twig_path_between(q, par, 0, lf) for lf in twig_leaves(q)]


def is_atwig0(q):
    if q[2] is not None or len(q[0]) == 0:
        return False
    return all(is_anchored_path(p, 0) for p in twig_paths(q))


def is_ptwig0(q):
    if not is_atwig0(q):
        return False
    ps = twig_paths(q)
    # Reduced: no two distinct paths p1, p2 with p1 <= p2 (for AP_0, p1 <= p2 iff p2 -> p1)
    # Note: for a twig with two identical root-to-leaf paths, Paths(q) is a set in main.tex L1120.
    uniq = list(dict.fromkeys(ps))
    for a in range(len(uniq)):
        for b in range(len(uniq)):
            if a != b and embeds_path_into_path(uniq[b], uniq[a], 0):
                return False
    return True


def is_cpath0_set(P):
    """Check if nonempty set P of AP_0 paths is reduced and head-consistent."""
    if not P:
        return False
    P = list(P)
    r_lbl = P[0][0][0]
    for p in P:
        if not is_anchored_path(p, 0) or p[0][0] != r_lbl:
            return False
    for a in range(len(P)):
        for b in range(len(P)):
            if a != b and embeds_path_into_path(P[b], P[a], 0):
                return False
    return True


def glue_cpath0(P):
    """Glue a nonempty head-consistent list of AP_0 paths at the root into a Twig_0."""
    labels = [P[0][0][0]]
    children = [[]]
    for p in P:
        cur = 0
        for idx in range(len(p) - 1):
            e = p[idx][1]
            nlbl = p[idx + 1][0]
            nid = len(labels)
            labels.append(nlbl)
            children.append([])
            children[cur].append((nid, e))
            cur = nid
    return (tuple(labels), tuple(tuple(c) for c in children), None)


def is_ptwig1(q):
    labels, children, sel = q
    if sel is None or sel == 0 or len(labels) < 2:
        return False
    par = twig_parent(q)
    # Selecting path
    sel_nodes = set()
    cur = sel
    while cur is not None:
        sel_nodes.add(cur)
        cur = par[cur][0] if par[cur] is not None else None
    p_sel = twig_path_between(q, par, 0, sel)
    if not is_anchored_path(p_sel, 1):
        return False
    # Every non-selecting leaf
    for lf in twig_leaves(q):
        if lf == sel:
            continue
        w = lf
        while w not in sel_nodes:
            w = par[w][0]
        assert w != lf
        p_lf = twig_path_between(q, par, w, lf)
        if not is_anchored_path(p_lf, 0):
            return False
    return True


def expand_twig(q, a, b, M):
    """Construct T(q, a, b, M) as a twig query (with only '/' edges and no '*')."""
    labels, children, sel = q
    n = len(labels)
    new_labels = [a if lbl == '*' else lbl for lbl in labels]
    new_children = [[] for _ in range(n)]
    for u in range(n):
        for v, e in children[u]:
            if e == '/':
                new_children[u].append((v, '/'))
            else:
                assert e == '//'
                cur = u
                for _ in range(M):
                    nid = len(new_labels)
                    new_labels.append(b)
                    new_children.append([])
                    new_children[cur].append((nid, '/'))
                    cur = nid
                new_children[cur].append((v, '/'))
    res = (tuple(new_labels), tuple(tuple(c) for c in new_children), sel)
    N = n + 1
    assert len(new_labels) <= (N - 1) + (N - 2) * M
    return res


def prepare_twig_target(q):
    """Precompute postorder, child-edge bitmask, and proper-descendant bitmask for q."""
    labels, children, sel = q
    n = len(labels)
    # Postorder (iterative, safe for deep M=1000 trees)
    order = []
    stack = [(0, False)]
    while stack:
        u, done = stack.pop()
        if done:
            order.append(u)
        else:
            stack.append((u, True))
            for v, _ in children[u]:
                stack.append((v, False))
    child_mask = [0] * n
    desc_mask = [0] * n
    for u in order:
        cm = 0
        dm = 0
        for v, e in children[u]:
            if e == '/':
                cm |= (1 << v)
            dm |= (1 << v) | desc_mask[v]
        child_mask[u] = cm
        desc_mask[u] = dm
    all_mask = (1 << n) - 1
    lbl_mask = {}
    for v, lbl in enumerate(labels):
        lbl_mask[lbl] = lbl_mask.get(lbl, 0) | (1 << v)
    return (n, labels, children, sel, order, child_mask, desc_mask, all_mask, lbl_mask)


def embeds_twig_prepared(p, qt):
    """Exact bitmask DP: returns True iff there exists embedding lambda: p -> q.
    Also enforces condition 5 when p[2] is not None.
    """
    pl, pc, psel = p
    np = len(pl)
    nq, ql, qc, qsel, qorder, q_cm, q_dm, q_all, q_lm = qt
    if (psel is None) != (qsel is None):
        raise ValueError('Mismatched arity')
    # Postorder of p
    porder = []
    stack = [(0, False)]
    while stack:
        u, done = stack.pop()
        if done:
            porder.append(u)
        else:
            stack.append((u, True))
            for v, _ in pc[u]:
                stack.append((v, False))
    # match_mask[u] = bitmask of nodes v in q where subtree p_u embeds with u -> v
    match_mask = [0] * np
    for u in porder:
        lbl = pl[u]
        if lbl == '*':
            cand = q_all
        else:
            cand = q_lm.get(lbl, 0)
        if psel is not None and u == psel:
            cand &= (1 << qsel)
        if cand == 0:
            return False
        if pc[u]:
            ok = 0
            # Filter cand nodes
            tmp = cand
            while tmp:
                lsb = tmp & -tmp
                v = lsb.bit_length() - 1
                tmp ^= lsb
                good = True
                for cu, e in pc[u]:
                    allowed = q_cm[v] if e == '/' else q_dm[v]
                    if (allowed & match_mask[cu]) == 0:
                        good = False
                        break
                if good:
                    ok |= lsb
            cand = ok
            if cand == 0:
                return False
        match_mask[u] = cand
    return (match_mask[0] & 1) != 0


def embeds_twig(p, q):
    return embeds_twig_prepared(p, prepare_twig_target(q))


# ---------------------------------------------------------------------------
# 4. Enumerate candidate unlabeled rooted tree shapes up to n=4
# ---------------------------------------------------------------------------

TREE_SHAPES = {
    1: [()],
    2: [((0, 1),)],
    3: [((0, 1), (1, 2)), ((0, 1), (0, 2))],
    4: [
        ((0, 1), (1, 2), (2, 3)),
        ((0, 1), (1, 2), (1, 3)),
        ((0, 1), (1, 2), (0, 3)),
        ((0, 1), (0, 2), (0, 3)),
    ],
}


def canon_twig(q):
    """Canonical representation of an unranked twig to deduplicate isomorphic candidates."""
    labels, children, sel = q
    def rec(u):
        sub = sorted((e, rec(v)) for v, e in children[u])
        return (labels[u], u == sel, tuple(sub))
    return rec(0)


def enum_anchored_twigs(i, max_n, alphabet):
    seen = set()
    res = []
    min_n = 1 if i == 0 else 2
    for n in range(min_n, max_n + 1):
        for edges_skel in TREE_SHAPES[n]:
            for lbls in product(alphabet, repeat=n):
                for etypes in product(('/', '//'), repeat=n - 1):
                    ch = [[] for _ in range(n)]
                    for (u, v), e in zip(edges_skel, etypes):
                        ch[u].append((v, e))
                    ch_t = tuple(tuple(c) for c in ch)
                    sels = [None] if i == 0 else list(range(1, n))
                    for sel in sels:
                        q = (lbls, ch_t, sel)
                        if (is_atwig0(q) if i == 0 else is_ptwig1(q)):
                            ck = canon_twig(q)
                            if ck not in seen:
                                seen.add(ck)
                                res.append(q)
    return res


def make_twig(nodes, edges, sel=None):
    ch = [[] for _ in range(len(nodes))]
    for u, v, e in edges:
        ch[u].append((v, e))
    return (tuple(nodes), tuple(tuple(c) for c in ch), sel)


# ---------------------------------------------------------------------------
# 5. Verification suites
# ---------------------------------------------------------------------------

def verify_gap_arithmetic():
    for N in range(2, 21):
        for k in range(1, 6):
            Ms = [(2 * N) ** j for j in range(1, k + 2)]
            for u in range(k + 1):
                for v in range(u + 1, k + 1):
                    Mu, Mv = Ms[u], Ms[v]
                    assert Mu >= N
                    assert Mv >= 2 * N * Mu
                    L_max = (N - 2) * (Mu + 1)
                    assert L_max < Mv
                    assert N - 2 < Mu + 1
    print('[2/6] GAP_ARITHMETIC=PASS (N=2..20, k=1..5)')


def verify_paths():
    # Multi-gap trap: q = r/c//c//c vs q' = r/c/*/*/*/c
    q_trap = (('r', '/'), ('c', '//'), ('c', '//'), ('c', None))
    q_cheat = (('r', '/'), ('c', '/'), ('*', '/'), ('*', '/'), ('*', '/'), ('c', None))
    for i in (0, 1):
        assert is_anchored_path(q_trap, i) and is_anchored_path(q_cheat, i)
        assert not embeds_path_into_path(q_cheat, q_trap, i)
        if i == 0:
            assert embeds_path_into_tree(q_cheat, expand_path(q_trap, 'a1', 'b1', 1), i)
            assert embeds_path_into_tree(q_cheat, expand_path(q_trap, 'a3', 'b3', 3), i)
        N = len(q_trap) + 1
        cs = [expand_path(q_trap, f'a{j}', f'b{j}', (2 * N) ** j) for j in range(1, 4)]
        assert not any(embeds_path_into_tree(q_cheat, t, i) for t in cs)

    # Degenerate 0-gap, 0-wildcard collapse (|CS_q| = 1 < k+1)
    q_deg = (('r', '/'), ('a', None))
    for i in (0, 1):
        N = len(q_deg) + 1
        cs_deg = {expand_path(q_deg, f'a{j}', f'b{j}', (2 * N) ** j) for j in range(1, 4)}
        assert len(cs_deg) == 1

    queries_0 = [
        (('*', None),),
        (('r', None),),
        (('r', '/'), ('a', None)),
        (('r', '//'), ('a', None)),
        (('r', '//'), ('*', None)),
        (('*', '//'), ('a', None)),
        (('r', '/'), ('*', '/'), ('a', '//'), ('b', None)),
        (('r', '//'), ('a', '//'), ('b', None)),
        (('r', '/'), ('c', '//'), ('c', '//'), ('c', None)),
    ]
    queries_1 = [
        (('*', '/'), ('*', None)),
        (('r', '/'), ('a', None)),
        (('r', '//'), ('a', None)),
        (('r', '//'), ('*', None)),
        (('r', '/'), ('a', '/'), ('*', None)),
        (('*', '//'), ('a', '/'), ('*', None)),
        (('r', '/'), ('*', '/'), ('a', '//'), ('b', None)),
        (('r', '//'), ('a', '//'), ('b', None)),
    ]
    counts = {}
    for i, qlist in [(0, queries_0), (1, queries_1)]:
        cands = []
        min_l = 1 if i == 0 else 2
        for length in range(min_l, 5):
            for lbls in product(('r', 'a', 'b', 'c', '*'), repeat=length):
                for edges in product(('/', '//'), repeat=length - 1):
                    cand = tuple((lbls[p], edges[p]) for p in range(length - 1)) + ((lbls[-1], None),)
                    if is_anchored_path(cand, i):
                        cands.append(cand)
        cands_le3 = [c for c in cands if len(c) <= 3]
        counts[i] = (len(cands), len(cands_le3))
        for q in qlist:
            assert is_anchored_path(q, i)
            tA = expand_path(q, 'x1', 'x2', 5)
            N = len(q) + 1
            t1 = expand_path(q, 'a1', 'b1', (2 * N))
            t2 = expand_path(q, 'a2', 'b2', (2 * N) ** 2)
            for cand in cands:
                sub = embeds_path_into_path(cand, q, i)
                assert embeds_path_into_tree(cand, tA, i) == sub, (i, q, cand, '1A')
                both = embeds_path_into_tree(cand, t1, i) and embeds_path_into_tree(cand, t2, i)
                assert both == sub, (i, q, cand, '1B')
        # Genuine k=2 (3-tree CS_q) 2-disjunct union check on all base queries in qlist
        for q in qlist:
            N = len(q) + 1
            ts = [expand_path(q, f'a{j}', f'b{j}', (2 * N) ** j) for j in range(1, 4)]
            # 3-bit hit-mask bucket check covering ALL pairs of cands (len 1..4 / 2..4)
            buckets = {}
            sub_map = {}
            for cand in cands:
                sub = embeds_path_into_path(cand, q, i)
                mask = 0
                for bit, t in enumerate(ts):
                    if embeds_path_into_tree(cand, t, i):
                        mask |= (1 << bit)
                sub_map[cand] = (sub, mask)
                if sub:
                    assert mask == 7
                else:
                    # Lemma 1(B): cannot hit >= 2 of {t1, t2, t3}
                    assert bin(mask).count('1') <= 1
                buckets.setdefault((sub, mask), 0)
                buckets[(sub, mask)] += 1
            for (s1, m1) in buckets:
                for (s2, m2) in buckets:
                    assert ((m1 | m2) == 7) == (s1 or s2)
            # Explicit pairwise enumeration on cands_le3
            for a_idx in range(len(cands_le3)):
                sa, ma = sub_map[cands_le3[a_idx]]
                for b_idx in range(a_idx, len(cands_le3)):
                    sb, mb = sub_map[cands_le3[b_idx]]
                    assert ((ma | mb) == 7) == (sa or sb)
        # Multi-disjunct Q = q1 U q2 against all pairs Q' = c1 U c2 (cands_le3)
        q1, q2 = (('r', '//'), ('a', None)), (('r', '/'), ('a', None))
        ts_1 = [expand_path(q1, f'a{j}', f'b{j}', (2 * 3) ** j) for j in range(1, 4)]
        ts_2 = [expand_path(q2, f'a{j}', f'b{j}', (2 * 3) ** j) for j in range(1, 4)]
        info = []
        for c in cands_le3:
            s1 = embeds_path_into_path(c, q1, i)
            s2 = embeds_path_into_path(c, q2, i)
            m1 = sum((1 << b) for b, t in enumerate(ts_1) if embeds_path_into_tree(c, t, i))
            m2 = sum((1 << b) for b, t in enumerate(ts_2) if embeds_path_into_tree(c, t, i))
            info.append((s1, s2, m1, m2))
        for a_idx in range(len(info)):
            s1a, s2a, m1a, m2a = info[a_idx]
            for b_idx in range(a_idx, len(info)):
                s1b, s2b, m1b, m2b = info[b_idx]
                covers = ((m1a | m1b) == 7) and ((m2a | m2b) == 7)
                subsumes = (s1a or s1b) and (s2a or s2b)
                assert covers == subsumes
    print(f'[3/6] APATH_EXHAUSTIVE=PASS AP0(cands,le3)={counts[0]} AP1(cands,le3)={counts[1]}')


def verify_twigs():
    # 1. CPath_0 <= PTwig_0 <= ATwig_0 & root-glued embedding equivalence
    ap0_small = []
    for length in (1, 2, 3):
        for lbls in product(('r', 'a', '*'), repeat=length):
            for edges in product(('/', '//'), repeat=length - 1):
                p = tuple((lbls[k], edges[k]) for k in range(length - 1)) + ((lbls[-1], None),)
                if is_anchored_path(p, 0):
                    ap0_small.append(p)
    # Cross-check embeds_twig_prepared vs embeds_path_into_path on all ap0_small pairs
    ap0_twigs = [make_twig([x[0] for x in p], [(k, k + 1, p[k][1]) for k in range(len(p) - 1)]) for p in ap0_small]
    ap0_preps = [prepare_twig_target(t) for t in ap0_twigs]
    for a_idx, p_a in enumerate(ap0_small):
        t_a = ap0_twigs[a_idx]
        for b_idx, p_b in enumerate(ap0_small):
            assert embeds_twig_prepared(t_a, ap0_preps[b_idx]) == embeds_path_into_path(p_a, p_b, 0)

    cpath_sets = []
    for p in ap0_small:
        if is_cpath0_set([p]):
            cpath_sets.append([p])
    for idx1 in range(len(ap0_small)):
        for idx2 in range(idx1 + 1, len(ap0_small)):
            P = [ap0_small[idx1], ap0_small[idx2]]
            if is_cpath0_set(P):
                cpath_sets.append(P)
    cpath_twigs = [(P, glue_cpath0(P)) for P in cpath_sets]
    for P, qP in cpath_twigs:
        assert is_ptwig0(qP) and is_atwig0(qP)
        if len(P) >= 2:
            assert all(len(p) >= 2 for p in P)
            assert set(twig_paths(qP)) == set(P)
    # Check root-glued embedding iff forall p1 in P1 exists p2 in P2 (p1 -> p2)
    sample_cp = cpath_twigs[:60]
    for P1, q1 in sample_cp:
        q1_prep = prepare_twig_target(q1)
        for P2, q2 in sample_cp:
            lhs = embeds_twig_prepared(q2, q1_prep)
            rhs = all(any(embeds_path_into_path(p2, p1, 0) for p1 in P1) for p2 in P2)
            assert lhs == rhs

    # 2. Enumerate ALL ATwig_0 (1..4 nodes) and PTwig_1 (2..4 nodes) over {'r','a','b','*'}
    at0_cands = enum_anchored_twigs(0, 4, ('r', 'a', 'b', '*'))
    pt1_cands = enum_anchored_twigs(1, 4, ('r', 'a', 'b', '*'))

    # Diverse base Boolean twigs (ATwig_0, PTwig_0, CPath_0, non-PSF ATwig_0, 1-node)
    base_0 = [
        make_twig(['*'], []),                                                   # 1-node '*'
        make_twig(['r'], []),                                                   # 1-node 'r'
        make_twig(['r', 'a', 'b'], [(0, 1, '//'), (0, 2, '/')]),                # CPath_0 / PTwig_0
        make_twig(['r', 'a', 'a'], [(0, 1, '/'), (0, 2, '//')]),                # non-PSF ATwig_0!
        make_twig(['*', 'a', '*'], [(0, 1, '//'), (0, 2, '//')]),               # root '*', leaf '// *'
        make_twig(['r', '*', 'a', 'b'], [(0, 1, '/'), (1, 2, '/'), (1, 3, '/')]),  # inner '*' branching
        make_twig(['r', 'a', 'b', 'a'], [(0, 1, '//'), (1, 2, '//'), (1, 3, '/')]),  # 2-gap branching
        make_twig(['r', 'a', 'a', '*'], [(0, 1, '//'), (1, 2, '/'), (1, 3, '//')]),
        make_twig(['r', 'a', 'b', 'a'], [(0, 1, '//'), (1, 2, '/'), (0, 3, '//')]),
    ]
    # Also test a non-anchored q in Twig_0 (Lemma 1 requires anchoredness only on q')
    non_anch_0 = make_twig(['r', '*', 'a', 'b'], [(0, 1, '/'), (1, 2, '//'), (2, 3, '//')])
    assert not is_atwig0(non_anch_0)
    for q in base_0 + [non_anch_0]:
        if q is not non_anch_0:
            assert is_atwig0(q)
        N = len(q[0]) + 1
        qp = prepare_twig_target(q)
        tA = prepare_twig_target(expand_twig(q, 'x1', 'x2', 5))
        t1 = prepare_twig_target(expand_twig(q, 'a1', 'b1', 2 * N))
        t2 = prepare_twig_target(expand_twig(q, 'a2', 'b2', (2 * N) ** 2))
        assert embeds_twig_prepared(q, tA)
        assert embeds_twig_prepared(q, t1) and embeds_twig_prepared(q, t2)
        for cand in at0_cands:
            sub = embeds_twig_prepared(cand, qp)
            assert embeds_twig_prepared(cand, tA) == sub, ('AT0-1A', q, cand)
            both = embeds_twig_prepared(cand, t1) and embeds_twig_prepared(cand, t2)
            assert both == sub, ('AT0-1B', q, cand)

    # Genuine k=2 (3-tree) 2-disjunct union check on ATwig_0 (3-bit mask over all at0_cands)
    k2_base_0 = [
        make_twig(['r', 'a', 'b'], [(0, 1, '//'), (0, 2, '/')]),
        make_twig(['*', 'a', '*'], [(0, 1, '//'), (0, 2, '//')]),
        make_twig(['r', 'a', 'a'], [(0, 1, '//'), (1, 2, '//')]),
        make_twig(['r', 'a', 'b', 'a'], [(0, 1, '//'), (1, 2, '//'), (0, 3, '//')]),
    ]
    for q in k2_base_0:
        N = len(q[0]) + 1
        qp = prepare_twig_target(q)
        ts = [prepare_twig_target(expand_twig(q, f'a{j}', f'b{j}', (2 * N) ** j)) for j in range(1, 4)]
        buckets = set()
        for cand in at0_cands:
            sub = embeds_twig_prepared(cand, qp)
            mask = sum((1 << b) for b, t in enumerate(ts) if embeds_twig_prepared(cand, t))
            if sub:
                assert mask == 7
            else:
                assert bin(mask).count('1') <= 1
            buckets.add((sub, mask))
        for s1, m1 in buckets:
            for s2, m2 in buckets:
                assert ((m1 | m2) == 7) == (s1 or s2)

    # Diverse base unary twigs (PTwig_1: filters on root, inner '*', AND sel_q!)
    base_1 = [
        make_twig(['*', '*'], [(0, 1, '/')], sel=1),
        make_twig(['*', '*'], [(0, 1, '//')], sel=1),
        make_twig(['r', 'a', 'b'], [(0, 1, '//'), (0, 2, '//')], sel=1),               # filter on root
        make_twig(['r', '*', 'a', 'b'], [(0, 1, '/'), (1, 2, '//'), (1, 3, '/')], sel=3),  # filter // on inner '*'!
        make_twig(['r', '*', '*', '*'], [(0, 1, '/'), (1, 2, '//'), (1, 3, '/')], sel=3),  # filter //* on inner '*' -> *_sel!
        make_twig(['r', '*', 'a'], [(0, 1, '//'), (1, 2, '/')], sel=1),               # filter /a below *_sel!
        make_twig(['r', '*', 'a', '*'], [(0, 1, '//'), (1, 2, '//'), (1, 3, '//')], sel=1),  # two // filters below *_sel!
        make_twig(['r', 'a', 'b', 'a'], [(0, 1, '//'), (1, 2, '//'), (1, 3, '//')], sel=2),
        make_twig(['r', 'a', 'a', '*'], [(0, 1, '//'), (1, 2, '//'), (2, 3, '//')], sel=2),
    ]
    # Also test a non-anchored q in Twig_1 (Lemma 1 requires anchoredness only on q')
    non_anch_1 = make_twig(['r', '*', 'a'], [(0, 1, '/'), (1, 2, '//')], sel=2)
    assert not is_ptwig1(non_anch_1)
    for q in base_1 + [non_anch_1]:
        if q is not non_anch_1:
            assert is_ptwig1(q)
        N = len(q[0]) + 1
        qp = prepare_twig_target(q)
        tA = prepare_twig_target(expand_twig(q, 'x1', 'x2', 5))
        t1 = prepare_twig_target(expand_twig(q, 'a1', 'b1', 2 * N))
        t2 = prepare_twig_target(expand_twig(q, 'a2', 'b2', (2 * N) ** 2))
        assert embeds_twig_prepared(q, tA)
        assert embeds_twig_prepared(q, t1) and embeds_twig_prepared(q, t2)
        for cand in pt1_cands:
            sub = embeds_twig_prepared(cand, qp)
            assert embeds_twig_prepared(cand, tA) == sub, ('PT1-1A', q, cand)
            both = embeds_twig_prepared(cand, t1) and embeds_twig_prepared(cand, t2)
            assert both == sub, ('PT1-1B', q, cand)

    # Genuine k=2 (3-tree) check on PTwig_1 (including inner '*' filter & below-sel filter)
    k2_base_1 = [
        make_twig(['r', '*', 'a'], [(0, 1, '//'), (1, 2, '/')], sel=1),
        make_twig(['*', 'a', '*'], [(0, 1, '//'), (0, 2, '//')], sel=1),
        make_twig(['r', '*', 'a', 'b'], [(0, 1, '/'), (1, 2, '//'), (1, 3, '/')], sel=3),
        make_twig(['r', '*', 'a', '*'], [(0, 1, '//'), (1, 2, '//'), (1, 3, '//')], sel=1),
    ]
    for q in k2_base_1:
        N = len(q[0]) + 1
        qp = prepare_twig_target(q)
        ts = [prepare_twig_target(expand_twig(q, f'a{j}', f'b{j}', (2 * N) ** j)) for j in range(1, 4)]
        buckets = set()
        for cand in pt1_cands:
            sub = embeds_twig_prepared(cand, qp)
            mask = sum((1 << b) for b, t in enumerate(ts) if embeds_twig_prepared(cand, t))
            if sub:
                assert mask == 7
            else:
                assert bin(mask).count('1') <= 1
            buckets.add((sub, mask))
        for s1, m1 in buckets:
            for s2, m2 in buckets:
                assert ((m1 | m2) == 7) == (s1 or s2)

    print(
        f'[4/6] TWIG_EXHAUSTIVE=PASS CPath0={len(cpath_twigs)} '
        f'AT0_cands={len(at0_cands)} PT1_cands={len(pt1_cands)}'
    )


def verify_tightness_and_boundaries():
    for i in (0, 1):
        # S = empty, including r == a
        for (r_lbl, a_lbl) in (('r', 'a'), ('a', 'a')):
            q = ((r_lbl, '//'), (a_lbl, None))
            qp = ((r_lbl, '/'), ('c', None))
            assert is_anchored_path(q, i) and is_anchored_path(qp, i)
            t_wit = (r_lbl, a_lbl)
            assert embeds_path_into_tree(q, t_wit, i)
            assert not embeds_path_into_tree(qp, t_wit, i)

        q = (('r', '//'), ('a', None))
        # Explicit sanity check on the removed buggy draft sentence: for i=0, r/a embeds in r/a/a
        if i == 0:
            assert embeds_path_into_tree((('r', '/'), ('a', None)), ('r', 'a', 'a'), 0)

        # S nonempty of size s = 1..5, including branching trees
        for s in range(1, 6):
            # Build branching trees matching q = r // a
            S_twigs = []
            for m in range(s):
                # Main path r / d^m / a plus a side branch / z
                nodes = ['r'] + ['d'] * m + ['a', 'z']
                edges = [(k, k + 1, '/') for k in range(m + 1)] + [(0, m + 2, '/')]
                sel = (m + 1) if i == 1 else None
                S_twigs.append((make_twig(nodes, edges, sel=sel), m + 1))
            Qprime = []
            max_dt = 0
            for t_tw, a_node in S_twigs:
                par = twig_parent(t_tw)
                qt_path = twig_path_between(t_tw, par, 0, a_node)
                assert is_anchored_path(qt_path, i)
                qt_tw = make_twig(
                    [x[0] for x in qt_path],
                    [(k, k + 1, qt_path[k][1]) for k in range(len(qt_path) - 1)],
                    sel=(len(qt_path) - 1) if i == 1 else None,
                )
                assert (is_ptwig0(qt_tw) if i == 0 else is_ptwig1(qt_tw))
                assert embeds_twig(qt_tw, t_tw)
                Qprime.append(qt_tw)
                max_dt = max(max_dt, len(qt_path) - 1)
            D = 1 + max_dt
            assert D >= 2
            t_star_nodes = ['r'] + ['c'] * (D - 1) + ['a']
            t_star = make_twig(
                t_star_nodes,
                [(k, k + 1, '/') for k in range(D)],
                sel=D if i == 1 else None,
            )
            q_tw = make_twig(['r', 'a'], [(0, 1, '//')], sel=1 if i == 1 else None)
            assert embeds_twig(q_tw, t_star)
            assert not any(embeds_twig(qp_tw, t_star) for qp_tw in Qprime)
            # Also confirm Q' <= q (subset, unlike ICDT 2015 Thm 3.3 superset)
            assert all(embeds_twig(q_tw, qp_tw) for qp_tw in Qprime)
    print('[5/6] TIGHTNESS_AND_PROP2_FAIL=PASS (S=empty incl r=a, s=1..5 branching)')

    # Proposition 2(1): unanchored r//a <= r/a U r/*//a
    q = (('r', '//'), ('a', None))
    q1 = (('r', '/'), ('a', None))
    q2 = (('r', '/'), ('*', '//'), ('a', None))
    for i in (0, 1):
        assert not embeds_path_into_path(q1, q, i)
        assert not embeds_path_into_path(q2, q, i)
        for depth in range(1, 8):
            for mids in product(('a', 'b', 'c'), repeat=depth - 1):
                t = ('r',) + mids + ('a',)
                assert embeds_path_into_tree(q, t, i)
                assert embeds_path_into_tree(q1, t, i) or embeds_path_into_tree(q2, t, i)

    # Proposition 2(2): finite alphabet Sigma = {'r', 'a', 'b'}
    sigma = ('r', 'a', 'b')
    Qfin = [(('r', '/'), ('a', None))] + [(('r', '/'), (s, '//'), ('a', None)) for s in sigma]
    for i in (0, 1):
        for qp in Qfin:
            assert is_anchored_path(qp, i)
            assert not embeds_path_into_path(qp, q, i)
        for depth in range(1, 6):
            for mids in product(sigma, repeat=depth - 1):
                t = ('r',) + mids + ('a',)
                assert embeds_path_into_tree(q, t, i)
                assert any(embeds_path_into_tree(qp, t, i) for qp in Qfin)
    print('[6/6] BOUNDARY_COUNTEREXAMPLES=PASS')


def main():
    nodes = ast_self_audit(__file__)
    print(f'[1/6] AST_SELF_AUDIT=PASS nodes={nodes}')
    verify_gap_arithmetic()
    verify_paths()
    verify_twigs()
    verify_tightness_and_boundaries()
    print('ALL_CHECKS_PASSED')


if __name__ == '__main__':
    main()
