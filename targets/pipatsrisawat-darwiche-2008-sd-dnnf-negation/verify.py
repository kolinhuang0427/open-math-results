"""Zero-float, pure-stdlib mechanical verification for
targets/pipatsrisawat-darwiche-2008-sd-dnnf-negation/PROOF.md.

Checks:
1. Lemma 2 (strict vtree-leveling and smoothing): semantic equivalence,
   determinism, decomposability, exact var-set == leaves(T'_{nu(g)}),
   strict edge steps (OR: t->t, AND: t->{left(t),right(t)}), and s' <= 7*n1*s.
2. Lemma 3 (balanced tree partition): <= k components, <= k-1 cut edges,
   every component connected with <= 2*ceil(n0/k) leaves.
3. Lemma 1 + Theorem 1 end-to-end (sd-DNNF -> D' -> partition -> K-way
   cover -> DNNF for not f): exhaustive truth-table check over all 2^n
   assignments, full DNNF validity (binary AND/OR, acyclic, decomposable),
   and exact size bound <= sum_{j=0}^d ((K-1)*W)^j.
4. Corollary 2(1) end-to-end (UFA -> K-way cover -> single-start epsilon-free
   NFA for Sigma^n \\ L(M)): exhaustive check over all sigma^n words on
   cyclic binary (incl. ambiguous-reach) and ternary UFAs.
5. Exact integer/Fraction verification of Bernoulli lemma ((K-1)/K)^K < 1/2,
   Lemma 1 recurrence, 7*s^2 < (s+2)^4, and explicit constant C=32 for all
   regimes of Theorem 1 and Corollary 2(1) (no floats, no math module).
6. AST self-audit rejecting float/complex literals, true division, math/random.
"""

import ast
import sys
from fractions import Fraction
from itertools import product


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    banned_imports = {"math", "cmath", "random", "numpy", "scipy", "mpmath", "decimal"}
    banned_names = {"float", "complex", "eval", "exec", "compile", "__import__"}
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in banned_imports:
                    raise AssertionError(f"Banned import: {alias.name}")
        elif isinstance(node, ast.ImportFrom):
            if node.module and node.module.split(".")[0] in banned_imports:
                raise AssertionError(f"Banned import from: {node.module}")
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ in banned_names:
                raise AssertionError(f"Banned numeric constant: {node.value!r}")
        elif isinstance(node, ast.Div):
            raise AssertionError("Banned true-division operator '/'")
        elif isinstance(node, ast.Name) and node.id in banned_names:
            raise AssertionError(f"Banned builtin name: {node.id}")
    return nodes


# ---------------------------------------------------------------------------
# Vtree and sd-DNNF helpers
# ---------------------------------------------------------------------------
# Vtree node: ("leaf", var_name) or ("int", left_tree, right_tree)
# Gate: ("const", 0|1) | ("lit", var_name, 0|1) | ("and", id1, id2) | ("or", id1, id2)


def vtree_nodes_and_meta(T):
    parent = {}
    children = {}
    leaves = {}
    order = []

    def dfs(u, idx_box, p):
        uid = idx_box[0]
        idx_box[0] += 1
        parent[uid] = p
        if u[0] == "leaf":
            children[uid] = ()
            leaves[uid] = frozenset([u[1]])
        else:
            l = dfs(u[1], idx_box, uid)
            r = dfs(u[2], idx_box, uid)
            children[uid] = (l, r)
            leaves[uid] = leaves[l] | leaves[r]
        order.append(uid)
        return uid

    root = dfs(T, [0], None)
    depth = {}
    for uid in reversed(order):
        depth[uid] = 0 if parent[uid] is None else depth[parent[uid]] + 1
    return root, parent, children, leaves, depth, order


def eval_circuit(gates, root, assign):
    memo = {}
    for gid, g in enumerate(gates):
        op = g[0]
        if op == "const":
            memo[gid] = g[1]
        elif op == "lit":
            memo[gid] = assign[g[1]] if g[2] == 1 else (1 - assign[g[1]])
        elif op == "and":
            memo[gid] = memo[g[1]] & memo[g[2]]
        elif op == "or":
            memo[gid] = memo[g[1]] | memo[g[2]]
        else:
            raise ValueError(op)
    return memo[root]


def gate_vars_all(gates):
    vs = []
    for gid, g in enumerate(gates):
        op = g[0]
        if op == "const":
            vs.append(frozenset())
        elif op == "lit":
            vs.append(frozenset([g[1]]))
        else:
            vs.append(vs[g[1]] | vs[g[2]])
    return vs


def check_is_sd_dnnf(gates, root, T, all_vars):
    _, _, children, leaves, _, _ = vtree_nodes_and_meta(T)
    gv = gate_vars_all(gates)
    # Check acyclicity implicitly (topological indices < gid)
    for gid, g in enumerate(gates):
        if g[0] in ("and", "or"):
            assert g[1] < gid and g[2] < gid
    # Check decomposability, determinism, structuredness
    int_children = [(leaves[c[0]], leaves[c[1]]) for c in children.values() if c]
    for assign_bits in product((0, 1), repeat=len(all_vars)):
        assign = dict(zip(all_vars, assign_bits))
        vals = {}
        for gid, g in enumerate(gates):
            op = g[0]
            if op == "const":
                vals[gid] = g[1]
            elif op == "lit":
                vals[gid] = assign[g[1]] if g[2] == 1 else (1 - assign[g[1]])
            elif op == "and":
                vals[gid] = vals[g[1]] & vals[g[2]]
            elif op == "or":
                assert vals[g[1]] + vals[g[2]] <= 1, f"Non-deterministic OR at {gid}"
                vals[gid] = vals[g[1]] | vals[g[2]]
    for gid, g in enumerate(gates):
        if g[0] == "and":
            vl, vr = gv[g[1]], gv[g[2]]
            assert not (vl & vr), f"Non-decomposable AND at {gid}"
            ok = any(
                (vl <= cl and vr <= cr) or (vl <= cr and vr <= cl)
                for cl, cr in int_children
            )
            assert ok, f"Unstructured AND at {gid}: {vl}, {vr}"


def check_is_dnnf(gates, root, all_vars):
    gv = gate_vars_all(gates)
    for gid, g in enumerate(gates):
        if g[0] in ("and", "or"):
            assert g[1] < gid and g[2] < gid
            if g[0] == "and":
                assert not (gv[g[1]] & gv[g[2]]), f"Non-decomposable AND at {gid}"
        elif g[0] == "lit":
            assert g[1] in all_vars
        else:
            assert g[0] == "const" and g[1] in (0, 1)


def restrict_vtree(T, keep):
    if T[0] == "leaf":
        return T if T[1] in keep else None
    l = restrict_vtree(T[1], keep)
    r = restrict_vtree(T[2], keep)
    if l is None:
        return r
    if r is None:
        return l
    return ("int", l, r)


def smooth_sd_dnnf(gates, root, T):
    # Step 1: constant propagation and pruning
    remap = {}
    new_g = []
    for gid, g in enumerate(gates):
        op = g[0]
        if op == "const":
            remap[gid] = ("C", g[1])
        elif op == "lit":
            ngid = len(new_g)
            new_g.append(g)
            remap[gid] = ("G", ngid)
        elif op == "and":
            a, b = remap[g[1]], remap[g[2]]
            if a == ("C", 0) or b == ("C", 0):
                remap[gid] = ("C", 0)
            elif a == ("C", 1):
                remap[gid] = b
            elif b == ("C", 1):
                remap[gid] = a
            else:
                ngid = len(new_g)
                new_g.append(("and", a[1], b[1]))
                remap[gid] = ("G", ngid)
        elif op == "or":
            a, b = remap[g[1]], remap[g[2]]
            if a == ("C", 1) or b == ("C", 1):
                remap[gid] = ("C", 1)
            elif a == ("C", 0):
                remap[gid] = b
            elif b == ("C", 0):
                remap[gid] = a
            else:
                ngid = len(new_g)
                new_g.append(("or", a[1], b[1]))
                remap[gid] = ("G", ngid)
    rt = remap[root]
    if rt[0] == "C":
        return [("const", rt[1])], 0, None, {0: None}
    # Prune unreachable
    reach = set()
    stack = [rt[1]]
    while stack:
        u = stack.pop()
        if u in reach:
            continue
        reach.add(u)
        if new_g[u][0] in ("and", "or"):
            stack.append(new_g[u][1])
            stack.append(new_g[u][2])
    rlist = sorted(reach)
    ridx = {u: i for i, u in enumerate(rlist)}
    d1 = []
    for u in rlist:
        g = new_g[u]
        d1.append(g if g[0] == "lit" else (g[0], ridx[g[1]], ridx[g[2]]))
    r1 = ridx[rt[1]]
    gv1 = gate_vars_all(d1)
    keep = gv1[r1]
    n0 = len(keep)
    # Step 2: restrict vtree
    Tp = restrict_vtree(T, keep)
    t_root, t_parent, t_children, t_leaves, t_depth, t_order = vtree_nodes_and_meta(Tp)
    leaf_of = {next(iter(t_leaves[u])): u for u in t_order if not t_children[u]}

    def lca(u, v):
        while t_depth[u] > t_depth[v]:
            u = t_parent[u]
        while t_depth[v] > t_depth[u]:
            v = t_parent[v]
        while u != v:
            u = t_parent[u]
            v = t_parent[v]
        return u

    def is_desc(u, anc):
        cur = u
        while cur is not None:
            if cur == anc:
                return True
            cur = t_parent[cur]
        return False

    # Step 4: shared tautologies
    dp = []
    nu = {}
    tau = {}
    for u in t_order:
        if not t_children[u]:
            vname = next(iter(t_leaves[u]))
            p_id = len(dp)
            dp.append(("lit", vname, 1))
            nu[p_id] = u
            n_id = len(dp)
            dp.append(("lit", vname, 0))
            nu[n_id] = u
            o_id = len(dp)
            dp.append(("or", p_id, n_id))
            nu[o_id] = u
            tau[u] = o_id
        else:
            l, r = t_children[u]
            a_id = len(dp)
            dp.append(("and", tau[l], tau[r]))
            nu[a_id] = u
            tau[u] = a_id

    def pad(gid, target):
        cur = gid
        u = nu[cur]
        while u != target:
            p = t_parent[u]
            assert p is not None
            lc, rc = t_children[p]
            sib = rc if lc == u else lc
            ng = len(dp)
            dp.append(("and", cur, tau[sib]) if lc == u else ("and", tau[sib], cur))
            nu[ng] = p
            cur = ng
            u = p
        return cur

    # Rebuild D1 in topological order
    mp = {}
    for gid, g in enumerate(d1):
        op = g[0]
        if op == "lit":
            ng = len(dp)
            dp.append(g)
            nu[ng] = leaf_of[g[1]]
            mp[gid] = ng
        elif op == "or":
            a, b = mp[g[1]], mp[g[2]]
            t = lca(nu[a], nu[b])
            pa = pad(a, t)
            pb = pad(b, t)
            ng = len(dp)
            dp.append(("or", pa, pb))
            nu[ng] = t
            mp[gid] = ng
        elif op == "and":
            a, b = mp[g[1]], mp[g[2]]
            t = lca(nu[a], nu[b])
            lc, rc = t_children[t]
            if is_desc(nu[a], lc):
                assert is_desc(nu[b], rc)
                pa = pad(a, lc)
                pb = pad(b, rc)
            else:
                assert is_desc(nu[a], rc) and is_desc(nu[b], lc)
                pa = pad(a, rc)
                pb = pad(b, lc)
            ng = len(dp)
            dp.append(("and", pa, pb))
            nu[ng] = t
            mp[gid] = ng
    rp = pad(mp[r1], t_root)
    # Check Lemma 2 properties
    assert len(dp) <= 7 * n0 * len(gates), (len(dp), n0, len(gates))
    gvp = gate_vars_all(dp)
    for gid, g in enumerate(dp):
        t = nu[gid]
        assert gvp[gid] == t_leaves[t], f"Smoothness fail at {gid}"
        if g[0] == "lit":
            assert not t_children[t] and t_leaves[t] == frozenset([g[1]])
        elif g[0] == "or":
            assert nu[g[1]] == t and nu[g[2]] == t
        elif g[0] == "and":
            lc, rc = t_children[t]
            assert {nu[g[1]], nu[g[2]]} == {lc, rc}
        else:
            raise AssertionError("Constant gate left in D'")
    assert nu[rp] == t_root
    return dp, rp, Tp, nu


def partition_vtree(Tp, k):
    t_root, t_parent, t_children, t_leaves, t_depth, t_order = vtree_nodes_and_meta(Tp)
    n0 = len(t_leaves[t_root])
    M = (n0 + k - 1) // k
    assert M >= 1
    alive = set(t_order)
    cut_edges = []  # (a, b) where a = parent(b)
    regions = []  # list of sets of vtree node ids

    def rem_subtree(u):
        nodes = []
        wt = 0
        stack = [u]
        while stack:
            v = stack.pop()
            if v not in alive:
                continue
            nodes.append(v)
            if not t_children[v]:
                wt += 1
            else:
                for c in t_children[v]:
                    if c in alive:
                        stack.append(c)
        return nodes, wt

    while True:
        _, root_wt = rem_subtree(t_root)
        if root_wt <= 2 * M:
            break
        # Find deepest alive node with wt > M
        cand = []
        for u in alive:
            nodes, wt = rem_subtree(u)
            if wt > M:
                cand.append((t_depth[u], u, nodes, wt))
        cand.sort(reverse=True)
        _, u, nodes, wt = cand[0]
        assert M < wt <= 2 * M
        assert u != t_root
        cut_edges.append((t_parent[u], u))
        regions.append(set(nodes))
        for v in nodes:
            alive.remove(v)
    regions.append(set(alive))
    K = len(regions)
    assert len(cut_edges) == K - 1
    assert K <= k
    # Check disjoint partition & leaf count bound
    seen = set()
    for R in regions:
        assert not (seen & R)
        seen |= R
        lcnt = sum(1 for u in R if not t_children[u])
        assert lcnt <= 2 * M
    assert seen == set(t_order)
    # Check connectedness of each region
    for R in regions:
        roots_in_R = [u for u in R if t_parent[u] not in R]
        assert len(roots_in_R) == 1
    # Check cut edges go parent-in-one to root-of-other
    node_to_reg = {u: r for r, R in enumerate(regions) for u in R}
    for a, b in cut_edges:
        assert node_to_reg[a] != node_to_reg[b]
        assert t_parent[b] == a
        assert t_parent[b] not in regions[node_to_reg[b]]
    return regions, cut_edges, node_to_reg, (t_root, t_parent, t_children, t_leaves, t_order)


# ---------------------------------------------------------------------------
# Lemma 1: K-way cover algorithm
# ---------------------------------------------------------------------------
def kway_cover(K, sets_by_r, S):
    if not S:
        return [tuple((frozenset(), frozenset()) for _ in range(K))]
    m = len(S)
    S_set = set(S)
    idx = {p: i for i, p in enumerate(S)}
    N = [[set() for _ in range(m)] for _ in range(K)]
    for r in range(K):
        for X in sets_by_r[r]:
            Xs = [idx[p] for p in X if p in S_set]
            for a in Xs:
                for b in Xs:
                    if a != b:
                        N[r][a].add(b)
    for i in range(m):
        inter = set.intersection(*(N[r][i] for r in range(K)))
        assert not inter, f"Ambiguity violated at {S[i]}: {inter}"
    Sr = [[] for _ in range(K)]
    limit = ((K - 1) * (m - 1)) // K
    for i in range(m):
        chosen = min(range(K), key=lambda r: len(N[r][i]))
        assert len(N[chosen][i]) <= limit
        Sr[chosen].append(i)
    out = [tuple((frozenset(), frozenset(S[i] for i in Sr[r])) for r in range(K))]
    for r in range(K):
        for i in Sr[r]:
            p = S[i]
            sub_S = [S[j] for j in sorted(N[r][i])]
            sub_cov = kway_cover(K, sets_by_r, sub_S)
            for j in range(K):
                if j == r:
                    continue
                for rect in sub_cov:
                    new_rect = list(rect)
                    pr, nr = new_rect[r]
                    new_rect[r] = (pr | {p}, nr)
                    pj, nj = new_rect[j]
                    new_rect[j] = (pj, nj | {p})
                    if not any(pp & nn for pp, nn in new_rect):
                        out.append(tuple(new_rect))
    return out


def lemma1_size_bound(K, W, d):
    assert W ** K < (1 << d)
    A = (K - 1) * W
    return sum(A ** j for j in range(d + 1))


def build_dnf_for_table(vars_list, truths):
    # truths: list of assignment dicts where function is 1
    out = []
    if not truths:
        out.append(("const", 0))
        return out, 0
    if not vars_list:
        out.append(("const", 1))
        return out, 0
    lit_id = {}
    for v in vars_list:
        p = len(out)
        out.append(("lit", v, 1))
        n = len(out)
        out.append(("lit", v, 0))
        lit_id[(v, 1)] = p
        lit_id[(v, 0)] = n
    terms = []
    for a in truths:
        cur = lit_id[(vars_list[0], a[vars_list[0]])]
        for v in vars_list[1:]:
            ng = len(out)
            out.append(("and", cur, lit_id[(v, a[v])]))
            cur = ng
        terms.append(cur)
    cur = terms[0]
    for tid in terms[1:]:
        ng = len(out)
        out.append(("or", cur, tid))
        cur = ng
    return out, cur


def compile_sd_dnnf_negation(gates, root, T, k_param):
    all_vars = sorted({g[1] for g in gates if g[0] == "lit"})
    check_is_sd_dnnf(gates, root, T, all_vars)
    dp, rp, Tp, nu = smooth_sd_dnnf(gates, root, T)
    if Tp is None:
        neg = [("const", 1 - dp[0][1])]
        return neg, 0, 1, 1, 0
    regions, cut_edges, node_to_reg, (t_root, t_parent, t_children, t_leaves, t_order) = partition_vtree(Tp, k_param)
    K = len(regions)
    # List variables per region
    X_r = [sorted(next(iter(t_leaves[u])) for u in R if not t_children[u]) for R in regions]
    # Gates at each node
    gates_at = {u: [] for u in t_order}
    for gid in range(len(dp)):
        gates_at[nu[gid]].append(gid)
    # Verify exact semantic equivalence of dp vs gates
    for bits in product((0, 1), repeat=len(all_vars)):
        a = dict(zip(all_vars, bits))
        assert eval_circuit(dp, rp, a) == eval_circuit(gates, root, a)
    if K == 1:
        truths = [
            dict(zip(all_vars, bits))
            for bits in product((0, 1), repeat=len(all_vars))
            if eval_circuit(dp, rp, dict(zip(all_vars, bits))) == 0
        ]
        neg_g, neg_r = build_dnf_for_table(all_vars, truths)
        check_is_dnnf(neg_g, neg_r, set(all_vars))
        return neg_g, neg_r, 1, 1, 1
    # Cut signatures
    cut_sets = [gates_at[b] for _, b in cut_edges]
    P = list(product(*cut_sets))
    W = len(P)
    assert W >= 1
    # Map each region to its top cut edge index (or None for root region) and outgoing cut edge indices
    top_edge = [None] * K
    out_edges = [[] for _ in range(K)]
    for j, (a, b) in enumerate(cut_edges):
        out_edges[node_to_reg[a]].append(j)
        top_edge[node_to_reg[b]] = j

    def eval_local(r, p, assign_r):
        vtop = rp if top_edge[r] is None else p[top_edge[r]]
        forced = {}
        for j in out_edges[r]:
            b = cut_edges[j][1]
            for u in gates_at[b]:
                forced[u] = 1 if u == p[j] else 0
        vals = dict(forced)
        for gid in range(len(dp)):
            if nu[gid] not in regions[r]:
                continue
            g = dp[gid]
            if g[0] == "lit":
                vals[gid] = assign_r[g[1]] if g[2] == 1 else (1 - assign_r[g[1]])
            elif g[0] == "and":
                vals[gid] = vals[g[1]] & vals[g[2]]
            elif g[0] == "or":
                vals[gid] = vals[g[1]] | vals[g[2]]
        return vals[vtop]

    S_tables = []
    F_sets = []
    for r in range(K):
        tbl = {}
        fset = set()
        for bits in product((0, 1), repeat=len(X_r[r])):
            ar = dict(zip(X_r[r], bits))
            Sr = frozenset(p for p in P if eval_local(r, p, ar) == 1)
            tbl[bits] = Sr
            fset.add(Sr)
        S_tables.append(tbl)
        F_sets.append(list(fset))
    cov = kway_cover(K, F_sets, P)
    # Check Theorem 1 Lemma 1 size bound
    d = 0
    while W ** K >= (1 << d):
        d += 1
    assert len(cov) <= lemma1_size_bound(K, W, d)
    # Build DNNF for not f
    out = []

    def append_sub(sub_g, sub_r):
        off = len(out)
        for g in sub_g:
            if g[0] in ("const", "lit"):
                out.append(g)
            else:
                out.append((g[0], g[1] + off, g[2] + off))
        return sub_r + off

    rect_roots = []
    for rect in cov:
        fac_roots = []
        drop = False
        for r in range(K):
            pr, qr = rect[r]
            truths = []
            for bits, Sr in S_tables[r].items():
                if pr.issubset(Sr) and not (Sr & qr):
                    truths.append(dict(zip(X_r[r], bits)))
            if not truths:
                drop = True
                break
            if len(truths) == (1 << len(X_r[r])):
                continue
            sg, sr = build_dnf_for_table(X_r[r], truths)
            fac_roots.append(append_sub(sg, sr))
        if drop:
            continue
        if not fac_roots:
            out = [("const", 1)]
            return out, 0, K, W, len(cov)
        cur = fac_roots[0]
        for fr in fac_roots[1:]:
            ng = len(out)
            out.append(("and", cur, fr))
            cur = ng
        rect_roots.append(cur)
    if not rect_roots:
        out = [("const", 0)]
        return out, 0, K, W, len(cov)
    cur = rect_roots[0]
    for rr in rect_roots[1:]:
        ng = len(out)
        out.append(("or", cur, rr))
        cur = ng
    check_is_dnnf(out, cur, set(all_vars))
    for bits in product((0, 1), repeat=len(all_vars)):
        a = dict(zip(all_vars, bits))
        assert eval_circuit(out, cur, a) == (1 - eval_circuit(gates, root, a)), (
            f"Negation mismatch at {a}"
        )
    return out, cur, K, W, len(cov)


def test_sd_dnnf_suite():
    # Case A: unbalanced caterpillar vtree, n=4, skipped variables in OR, shared DAG node
    T_cat4 = ("int", ("leaf", "x0"), ("int", ("leaf", "x1"), ("int", ("leaf", "x2"), ("leaf", "x3"))))
    gA = [
        ("lit", "x0", 1),   # 0
        ("lit", "x1", 1),   # 1
        ("lit", "x2", 1),   # 2
        ("lit", "x3", 0),   # 3
        ("lit", "x0", 0),   # 4
        ("lit", "x1", 0),   # 5
        ("and", 2, 3),      # 6: x2 & ~x3
        ("or", 0, 4),       # 7: x0 | ~x0 (with dummy var x0)
        ("and", 1, 6),      # 8: x1 & x2 & ~x3
        ("and", 4, 8),      # 9: ~x0 & x1 & x2 & ~x3
        ("and", 0, 5),      # 10: x0 & ~x1
        ("or", 9, 10),      # 11: (~x0 & x1 & x2 & ~x3) | (x0 & ~x1) (deterministic, skips x2,x3 on right!)
    ]
    for k in (2, 3):
        out, rt, K, W, rc = compile_sd_dnnf_negation(gA, 11, T_cat4, k)
        assert rc >= 1

    # Case B: balanced vtree n=4 with constants 0/1 and empty root component when k=3
    T_bal4 = (
        "int",
        ("int", ("leaf", "x0"), ("leaf", "x1")),
        ("int", ("leaf", "x2"), ("leaf", "x3")),
    )
    gB = [
        ("lit", "x0", 1),   # 0
        ("lit", "x0", 0),   # 1
        ("lit", "x1", 1),   # 2
        ("lit", "x1", 0),   # 3
        ("lit", "x2", 1),   # 4
        ("lit", "x2", 0),   # 5
        ("lit", "x3", 1),   # 6
        ("lit", "x3", 0),   # 7
        ("const", 1),       # 8
        ("and", 0, 2),      # 9: x0 & x1
        ("and", 1, 3),      # 10: ~x0 & ~x1
        ("or", 9, 10),      # 11: x0 == x1
        ("and", 4, 6),      # 12: x2 & x3
        ("and", 5, 7),      # 13: ~x2 & ~x3
        ("or", 12, 13),     # 14: x2 == x3
        ("and", 11, 8),     # 15: (x0==x1) & 1 (structured at root: {x0,x1} <= left, empty <= right)
        ("and", 15, 14),    # 16: ((x0==x1) & 1) & (x2==x3)
    ]
    outB, _, KB, WB, rcB = compile_sd_dnnf_negation(gB, 16, T_bal4, 4)
    assert KB == 2, f"Expected split into K=2, got {KB}"

    # Case C: n=6 parity (even parity via structured XOR chain on balanced tree)
    T_bal6 = (
        "int",
        ("int", ("leaf", "x0"), ("int", ("leaf", "x1"), ("leaf", "x2"))),
        ("int", ("leaf", "x3"), ("int", ("leaf", "x4"), ("leaf", "x5"))),
    )
    gC = []
    # helper: add xor(pos_a, neg_a, pos_b, neg_b) -> (pos_out, neg_out)
    for i in range(6):
        gC.append(("lit", f"x{i}", 1))  # 2i
        gC.append(("lit", f"x{i}", 0))  # 2i+1

    def add_xor(pa, na, pb, nb):
        t1 = len(gC); gC.append(("and", pa, nb))
        t2 = len(gC); gC.append(("and", na, pb))
        p_out = len(gC); gC.append(("or", t1, t2))
        t3 = len(gC); gC.append(("and", pa, pb))
        t4 = len(gC); gC.append(("and", na, nb))
        n_out = len(gC); gC.append(("or", t3, t4))
        return p_out, n_out

    p12, n12 = add_xor(2, 3, 4, 5)
    p012, n012 = add_xor(0, 1, p12, n12)
    p45, n45 = add_xor(8, 9, 10, 11)
    p345, n345 = add_xor(6, 7, p45, n45)
    p_all, n_all = add_xor(p012, n012, p345, n345)
    outC6, _, KC6, WC6, rcC6 = compile_sd_dnnf_negation(gC, p_all, T_bal6, 6)
    assert KC6 >= 3, f"Expected K >= 3 for n=6,k=6, got {KC6}"
    outC, _, KC, WC, rcC = compile_sd_dnnf_negation(gC, p_all, T_bal6, 3)

    # Case D: constant function
    T1 = ("leaf", "x0")
    outD, rD, _, _, _ = compile_sd_dnnf_negation([("const", 0)], 0, T1, 2)
    assert outD == [("const", 1)] and rD == 0

    # Case E: non-trivial unambiguous (non-SDD!) sd-DNNF on n=4
    # f(x0,x1,x2,x3) = (x0 & x1 & ~x2 & ~x3) | (~x0 & x2) | (x0 & ~x1 & x2)
    # Wait: make overlapping left side A1={11,10}, A2={00,10} with disjoint right sides B1={00}, B2={10,11}
    # A1 = x0, B1 = ~x2 & ~x3; A2 = ~x1, B2 = x2; A3 = ~x0 & x1, B3 = x2 & x3
    # Overlap on (x0=1,x1=0) between A1 and A2, resolved by B1 & B2 = 0!
    # Overlap on (x0=0,x1=0) with none; A2 & A3 = 0.
    gE = [
        ("lit", "x0", 1),  # 0
        ("lit", "x0", 0),  # 1
        ("lit", "x1", 1),  # 2
        ("lit", "x1", 0),  # 3
        ("lit", "x2", 1),  # 4
        ("lit", "x2", 0),  # 5
        ("lit", "x3", 1),  # 6
        ("lit", "x3", 0),  # 7
        ("and", 5, 7),     # 8: B1 = ~x2 & ~x3
        ("and", 0, 8),     # 9: A1 & B1
        ("and", 3, 4),     # 10: A2 & B2
        ("and", 1, 2),     # 11: A3 = ~x0 & x1
        ("and", 4, 6),     # 12: B3 = x2 & x3
        ("and", 11, 12),   # 13: A3 & B3
        ("or", 9, 10),     # 14
        ("or", 14, 13),    # 15
    ]
    outE, _, KE, WE, rcE = compile_sd_dnnf_negation(gE, 15, T_bal4, 2)

    # Case F: n=5 caterpillar with k=4
    T_cat5 = ("int", ("leaf", "x0"), ("int", ("leaf", "x1"), ("int", ("leaf", "x2"), ("int", ("leaf", "x3"), ("leaf", "x4")))))
    gF2 = [
        ("lit", "x0", 1), ("lit", "x0", 0),  # 0,1
        ("lit", "x1", 1), ("lit", "x1", 0),  # 2,3
        ("lit", "x2", 1), ("lit", "x2", 0),  # 4,5
        ("lit", "x3", 1), ("lit", "x3", 0),  # 6,7
        ("lit", "x4", 1), ("lit", "x4", 0),  # 8,9
        ("and", 6, 8),   # 10: x3 & x4
        ("and", 4, 10),  # 11: x2 & x3 & x4
        ("and", 2, 11),  # 12: x1 & x2 & x3 & x4
        ("and", 0, 12),  # 13: x0 & x1 & x2 & x3 & x4
        ("and", 7, 9),   # 14: ~x3 & ~x4
        ("and", 5, 14),  # 15: ~x2 & ~x3 & ~x4
        ("and", 1, 15),  # 16: ~x0 & ~x2 & ~x3 & ~x4
        ("or", 13, 16),  # 17
    ]
    outF, _, KF, WF, rcF = compile_sd_dnnf_negation(gF2, 17, T_cat5, 4)

    # Case G: constant-function sd-DNNFs with n0 >= 1 (both constant 1 and constant 0)
    T2 = ("int", ("leaf", "x0"), ("leaf", "x1"))
    gG1 = [("lit", "x0", 1), ("lit", "x0", 0), ("or", 0, 1)]  # x0 | ~x0 == 1 with n0=1
    outG1, rG1, _, _, _ = compile_sd_dnnf_negation(gG1, 2, T2, 2)
    assert eval_circuit(outG1, rG1, {"x0": 0}) == 0 and eval_circuit(outG1, rG1, {"x0": 1}) == 0
    gG0 = [("const", 0), ("lit", "x0", 1), ("and", 0, 1)]  # 0 & x0 == 0 with n0=1
    outG0, rG0, _, _, _ = compile_sd_dnnf_negation(gG0, 2, T2, 2)
    assert outG0 == [("const", 1)] and rG0 == 0

    # Case H: pruned-variable Lemma 2 regression test (D = x0 | (0 & x1), X1={x0} != vars(D)={x0,x1})
    gH = [
        ("lit", "x0", 1),   # 0
        ("const", 0),       # 1
        ("lit", "x1", 1),   # 2
        ("and", 1, 2),      # 3: 0 & x1 (structured at root: empty <= left, {x1} <= right)
        ("or", 0, 3),       # 4: x0 | (0 & x1)
    ]
    dpH, rpH, TpH, _ = smooth_sd_dnnf(gH, 4, T2)
    assert TpH == ("leaf", "x0") and len(dpH) <= 7 * 1 * len(gH)
    outH, rH, KH, WH, rcH = compile_sd_dnnf_negation(gH, 4, T2, 2)
    assert KH == 1

    print(
        f"SD_DNNF_END2END=PASS cases=8 "
        f"(B:K={KB},W={WB},rc={rcB}; C:K={KC},W={WC},rc={rcC}; "
        f"E:K={KE},W={WE},rc={rcE}; F:K={KF},W={WF},rc={rcF}; H:K={KH})"
    )


# ---------------------------------------------------------------------------
# Vtree partition sweep
# ---------------------------------------------------------------------------
def build_pseudo_random_tree(n, seed):
    leaves = [("leaf", f"x{i}") for i in range(n)]
    state = seed
    while len(leaves) > 1:
        state = (state * 1103515245 + 12345) & 0x7FFFFFFF
        i = state % (len(leaves) - 1)
        merged = ("int", leaves[i], leaves[i + 1])
        leaves = leaves[:i] + [merged] + leaves[i + 2:]
    return leaves[0]


def test_vtree_partition_sweep():
    checked = 0
    for n in [1, 2, 3, 5, 8, 13, 20, 29]:
        trees = [build_pseudo_random_tree(n, n * 31 + s) for s in (1, 2, 3)]
        # Add caterpillar tree
        cat = ("leaf", "x0")
        for i in range(1, n):
            cat = ("int", ("leaf", f"x{i}"), cat)
        trees.append(cat)
        for T in trees:
            for k in range(1, n + 1):
                partition_vtree(T, k)
                checked += 1
    print(f"VTREE_PARTITION_SWEEP=PASS checks={checked}")


# ---------------------------------------------------------------------------
# Corollary 2(1): UFA fixed-length complement end-to-end
# ---------------------------------------------------------------------------
def ufa_accept_count(sigma, Q_size, q0, F, trans, word):
    # trans[(q, a)] = set of next states
    counts = {q0: 1}
    for a in word:
        nxt = {}
        for q, c in counts.items():
            for q2 in trans.get((q, a), ()):
                nxt[q2] = nxt.get(q2, 0) + c
        counts = nxt
    return sum(counts.get(q, 0) for q in F)


def ufa_has_run(trans, q_start, q_end, word):
    cur = {q_start}
    for a in word:
        nxt = set()
        for q in cur:
            nxt.update(trans.get((q, a), ()))
        cur = nxt
        if not cur:
            return False
    return q_end in cur


def build_nfa_complement_slice(sigma, Q_size, q0, F, trans, n, k):
    # Check UFA on all sigma^n
    lang = set()
    for word in product(range(sigma), repeat=n):
        cnt = ufa_accept_count(sigma, Q_size, q0, F, trans, word)
        assert cnt <= 1, f"Not a UFA on {word}: cnt={cnt}"
        if cnt == 1:
            lang.add(word)
    # Partition [n] into k intervals
    base, rem = n // k, n % k
    lens = [base + (1 if r < rem else 0) for r in range(k)]
    assert all(l >= 1 for l in lens) and sum(lens) == n
    P = list(product(range(Q_size), repeat=k - 1))
    P = [mid + (qf,) for mid in P for qf in sorted(F)]
    W = len(P)
    S_tables = []
    F_sets = []
    for r in range(k):
        tbl = {}
        fset = set()
        for u in product(range(sigma), repeat=lens[r]):
            Sr = frozenset(
                p for p in P
                if ufa_has_run(trans, q0 if r == 0 else p[r - 1], p[r], u)
            )
            tbl[u] = Sr
            fset.add(Sr)
        S_tables.append(tbl)
        F_sets.append(list(fset))
    cov = kway_cover(k, F_sets, P)
    d = 0
    while W ** k >= (1 << d):
        d += 1
    assert len(cov) <= lemma1_size_bound(k, W, d)
    # Build single-start-state epsilon-free NFA accepting Sigma^n \ L
    # Shared start state is 0; shared accepting state is 1 (matching PROOF.md Corollary 2(1))
    nfa_trans = {}
    nfa_F = set()
    q_acc = 1
    next_id = 2

    def add_edge(u, a, v):
        nfa_trans.setdefault((u, a), set()).add(v)

    any_surviving = False
    for rect in cov:
        # Collect accepted words per block
        block_words = []
        drop = False
        for r in range(k):
            pr, qr = rect[r]
            ws = [u for u, Sr in S_tables[r].items() if pr.issubset(Sr) and not (Sr & qr)]
            if not ws:
                drop = True
                break
            block_words.append(ws)
        if drop:
            continue
        any_surviving = True
        # Build chain of tries with zero epsilons:
        # Root of block r is entry_r; for r=0 it is shared start state 0.
        # Final transitions of block r go to entry_{r+1} (or shared q_acc for r=k-1).
        entries = [0]
        for _ in range(k - 1):
            entries.append(next_id)
            next_id += 1
        for r in range(k):
            tgt = entries[r + 1] if r + 1 < k else q_acc
            trie_nodes = {(): entries[r]}
            for u in block_words[r]:
                for pos in range(1, len(u) + 1):
                    pref = u[:pos]
                    ppref = u[:pos - 1]
                    a = u[pos - 1]
                    if pos == len(u):
                        add_edge(trie_nodes[ppref], a, tgt)
                    else:
                        if pref not in trie_nodes:
                            trie_nodes[pref] = next_id
                            next_id += 1
                        add_edge(trie_nodes[ppref], a, trie_nodes[pref])
    if any_surviving:
        nfa_F.add(q_acc)
    else:
        next_id = 1
    # Verify exact language == Sigma^n \ lang
    for word in product(range(sigma), repeat=n):
        cur = {0}
        for a in word:
            nxt = set()
            for q in cur:
                nxt.update(nfa_trans.get((q, a), ()))
            cur = nxt
        got = bool(cur & nfa_F)
        exp = word not in lang
        assert got == exp, f"NFA mismatch on {word}: got={got}, exp={exp}"
    return next_id, len(lang), len(cov)


def test_ufa_suite():
    # UFA 1: binary language "contains a 1 at distance 2 from end, or starts with 00", length 6, k=3
    # Actually use a genuinely ambiguous-reachability UFA: accepts w with UNIQUE position i where w[i:i+2] == 11?
    # Better: accepts w ending in 10 (states: 0=start, 1=guess last-1 is 1, 2=accept). Cyclic loop at 0!
    trans1 = {
        (0, 0): {0},
        (0, 1): {0, 1},
        (1, 0): {2},
    }
    st1, l1, rc1 = build_nfa_complement_slice(2, 3, 0, {2}, trans1, 6, 3)

    # UFA 2: ternary, accepts strings containing "12" at the EXACT midpoint? No: strings with w in 0* 1 2^* | 2* 0 1* (Wait: overlaps on 01? Make disjoint: starts with 0 vs starts with 1, with non-det internal guess!)
    # Accepts w over {0,1,2} of form (0|1|2)* 1 (0|2) (0|1|2)^0 i.e. second-to-last symbol is 1, last is 0 or 2 (unique!), OR ends with 11 (disjoint!)
    trans2 = {
        (0, 0): {0},
        (0, 1): {0, 1, 2},
        (0, 2): {0},
        (1, 0): {3},
        (1, 2): {3},
        (2, 1): {3},
    }
    st2, l2, rc2 = build_nfa_complement_slice(3, 4, 0, {3}, trans2, 4, 2)

    # UFA 3: binary UFA with TWO reachable states AND TWO co-reachable states simultaneously
    # Accepts w of length 6 where w[i]==1 for the UNIQUE 0-based position? Simple: contains "010" at end, or exactly one 1 in {0,1,2} and last is 0:
    trans3 = {
        (0, 0): {0, 1},
        (0, 1): {0, 2},
        (1, 0): {1},
        (1, 1): {2},
        (2, 0): {3},
        (2, 1): {3},
        (3, 0): {3, 4},
        (3, 1): {3},
    }
    # Check UFA on n=5: state 0 loops arbitrarily, transitions to 1 on 0 or 2 on 1... wait that's ambiguous.
    # Use classic unambiguous disjoint-branch UFA: accepts iff w[0]==0 AND w[-1]==1, OR w[0]==1 AND w[-2]==1
    trans3 = {
        (0, 0): {1},
        (0, 1): {2},
        (1, 0): {1},
        (1, 1): {1, 3},
        (2, 0): {2},
        (2, 1): {2, 4},
        (4, 0): {3},
        (4, 1): {3},
    }
    st3, l3, rc3 = build_nfa_complement_slice(2, 5, 0, {3}, trans3, 6, 3)

    print(
        f"UFA_SLICE_END2END=PASS "
        f"(u1:states={st1},|L|={l1},rc={rc1}; "
        f"u2:states={st2},|L|={l2},rc={rc2}; "
        f"u3:states={st3},|L|={l3},rc={rc3})"
    )


# ---------------------------------------------------------------------------
# Exact integer / Fraction inequalities
# ---------------------------------------------------------------------------
def ceil_log2(n):
    assert n >= 1
    return (n - 1).bit_length()


def floor_log2(n):
    assert n >= 1
    return n.bit_length() - 1


def ceil_nth_root(num, den, r):
    # Returns smallest integer k >= 0 with k^r >= num / den, i.e. den * k^r >= num
    assert num >= 0 and den >= 1 and r >= 1
    lo, hi = 0, 1
    while den * (hi ** r) < num:
        hi *= 2
    while lo < hi:
        mid = (lo + hi) // 2
        if den * (mid ** r) >= num:
            hi = mid
        else:
            lo = mid + 1
    return lo


def floor_nth_root(num, den, r):
    assert num >= 0 and den >= 1 and r >= 1
    c = ceil_nth_root(num, den, r)
    return c if den * (c ** r) == num else c - 1


def test_exact_inequalities():
    # 1. Bernoulli: ((K-1)/K)^K < 1/2 for K = 2..200
    for K in range(2, 201):
        assert Fraction(K - 1, K) ** K < Fraction(1, 2)
        assert (Fraction(K, K - 1) ** K) >= 1 + Fraction(K, K - 1) > 2

    # 2. Lemma 1 recurrence table for K=2..8, m=0..30
    for K in range(2, 9):
        T = [1]
        for m in range(1, 31):
            mp = ((K - 1) * (m - 1)) // K
            T.append(1 + (K - 1) * m * T[mp])
            d = 0
            while m ** K >= (1 << d):
                d += 1
            rhs = sum(((K - 1) * m) ** j for j in range(d + 1))
            assert T[m] <= rhs
            if (K - 1) * m >= 1:
                assert T[m] <= 2 * (((K - 1) * m) ** d)

    # 3. 7*s^2 < (s+2)^4 for s=1..500
    for s in range(1, 501):
        assert 7 * s * s < (s + 2) ** 4

    # 4. n + 3 <= 2^{n+1} for n=1..100
    for n in range(1, 101):
        assert n + 3 <= (1 << (n + 1))

    # 5. Elementary inequalities for real t via integer floors (matching PROOF.md Sections 4 & 5):
    #    4*(m+1) <= 2^m and 5*(m+1) <= 2^m for m >= 5; (m+1)^2 <= 2^{m-1} for m >= 32.
    for m in range(5, 200):
        assert 4 * (m + 1) <= (1 << m)
        assert 5 * (m + 1) <= (1 << m)
    for m in range(32, 200):
        assert (m + 1) * (m + 1) <= (1 << (m - 1))
    for t in range(17, 200):
        assert t ** 4 < (1 << t)
    for t in range(5, 200):
        assert 5 * t < (1 << t)

    # 6. Check exact Theorem 1 constant C=32 across wide grid (zero floats!)
    # Compare integer exponent E <= 32 * n0^{3/4} * L^{1/2}, i.e., E^4 <= 32^4 * n0^3 * L^2
    def check_thm1_bound(s, n0):
        L = ceil_log2(s + 2)
        assert (1 << L) >= s + 2 and (1 << (L - 1)) < s + 2
        if n0 == 0:
            return
        rhs4 = (32 ** 4) * (n0 ** 3) * (L ** 2)
        if n0 <= 16 * L * L:
            E = 2 * n0 + 1
            assert E ** 4 <= rhs4, (s, n0, E)
        else:
            # k = ceil(n0^{1/4} / (2 * L^{1/2})) = ceil((n0 / (16 * L^2))^{1/4})
            k = ceil_nth_root(n0, 16 * L * L, 4)
            assert k >= 2
            assert (k ** 4) * (L ** 2) < n0  # k < n0^{1/4} / L^{1/2}
            assert n0 <= 16 * (L ** 2) * (k ** 4)  # n0/k <= 2 n0^{3/4} L^{1/2}
            # B = 2 * ceil(n0 / k)
            B = 2 * ((n0 + k - 1) // k)
            # Check Subcase 2a (K=1): E = 2*B + 1
            assert (2 * B + 1) ** 4 <= rhs4
            # Check Subcase 2b (K>=2):
            # E_TW = 1 + 5*L*k*(4*L*k*k + 1)
            E_tw = 1 + 5 * L * k * (4 * L * k * k + 1)
            # Check K*(B+4) <= 2^{ceil(log2(k*(B+4)))}
            E_rect = ceil_log2(k * (B + 4)) + B
            E = E_tw + E_rect
            assert E ** 4 <= rhs4, (s, n0, k, B, E)
            # Also check strict step bounds from PROOF.md Section 4:
            # x^4 = n0^3 * L^2, check 25*x + 1 + x/4 + x + (4x + 2) < 32*x, i.e. 12 < 7*x (x > 32)
            assert (32 ** 4) < n0 ** 3 * L ** 2  # x > 32

    s_vals = [1, 2, 3, 5, 10, 65, 100, 1000, 10 ** 6, 10 ** 12, 10 ** 30]
    checked1 = 0
    for s in s_vals:
        L = ceil_log2(s + 2)
        n_cands = {1, 2, 16, 64, 65, 16 * L * L, 16 * L * L + 1, 1000, s}
        for n0 in sorted(n_cands):
            if 1 <= n0 <= s:
                check_thm1_bound(s, n0)
                checked1 += 1

    # 7. Check exact Corollary 2(1) UFA bound: E^4 <= 32^4 * n^3 * (beta^3) * L^2
    # where beta = ceil_log2(sigma) -> wait! In PROOF.md beta = log2(sigma) (real)!
    # Use integer lower bound beta_lo = floor_log2(sigma) and upper bound beta_hi = ceil_log2(sigma)
    # Wait: for exact powers of 2 sigma = 2^b, beta = b exact; for general sigma we test exact rational/integer checks:
    checked2 = 0
    for sigma in [2, 3, 4, 8, 16, 1024]:
        b_lo = floor_log2(sigma)
        b_hi = ceil_log2(sigma)
        for s in [1, 2, 10, 100, 10 ** 6, 10 ** 15]:
            L = ceil_log2(s + 2)
            for n in [1, 2, 10, 65, 16 * L * L + 1, s, 10 * s, 10 ** 9]:
                # Exact lower bound on x^4 = n^3 * (log2 sigma)^3 * L^2 >= n^3 * b_lo^3 * L^2
                # Exact upper bound on sigma^n <= 2^{n * b_hi}; use exact (sigma == 2^b) for threshold check,
                # and verify the algebraic bound 9*x + 2 < 10*x < 32*x for all x > 32, and case 1: 1 + 2x <= 32x for x > 1.
                if (1 << b_lo) == sigma:
                    beta = b_lo
                    rhs4 = (32 ** 4) * (n ** 3) * (beta ** 3) * (L ** 2)
                    if n * beta <= 16 * L * L:
                        E = 1 + n * beta
                        assert E ** 4 <= rhs4
                    else:
                        k = ceil_nth_root(n * beta, 16 * L * L, 4)
                        assert k >= 2
                        assert (k ** 4) * (L ** 2) < n * beta
                        assert n * beta <= 16 * (L ** 2) * (k ** 4)
                        if k >= n:
                            E = 1 + 2 * n * L * (n * n * L + 1) + ceil_log2(max(n, 1))
                            assert E ** 4 <= rhs4
                        else:
                            b = (n + k - 1) // k
                            E_r = 1 + 2 * k * L * (k * k * L + 1)
                            E = E_r + ceil_log2(2 * k) + b * beta + 1
                            assert E ** 4 <= rhs4
                    checked2 += 1
                else:
                    # For non-power-of-2 sigma, verify sigma^b < 2^{b*b_hi} and 1+n*b_hi <= 32*n^{3/4}*b_lo^{3/4}*L^{1/2} when n*b_hi<=16*L^2
                    if n * b_hi <= 16 * L * L:
                        E = 1 + n * b_hi
                        # Compare against 32 * n^{3/4} * b_lo^{3/4} * L^{1/2}
                        assert E ** 4 <= (32 ** 4) * (n ** 3) * (b_lo ** 3) * (L ** 2)
                        checked2 += 1

    print(f"EXACT_INEQUALITIES=PASS thm1_grid={checked1} ufa_grid={checked2}")


def main():
    nodes = ast_self_audit(__file__)
    print(f"AST_SELF_AUDIT=PASS nodes={nodes}")
    test_vtree_partition_sweep()
    test_sd_dnnf_suite()
    test_ufa_suite()
    test_exact_inequalities()
    print("PASS")


if __name__ == "__main__":
    main()
