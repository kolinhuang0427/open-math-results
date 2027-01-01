"""Independent, AST-audited, pure-integer verifier for minimal-transition NFAs for L(E_n).

Verifies Lemmas & Theorems of:
  E. H. el Abdalaoui, M. Dahmoune, and D. Ziadi,
  'On the transition reduction problem for finite automata' (arXiv:1301.3751v1;
  Fund. Inform. 132(1):79-94, 2014, doi:10.3233/fi-2014-1033).

Checks:
  (1) Lemma 1 (k(q)-quotient, arbitrary |Q|): 50 deterministic LCG-randomized
      single-initial eps-free NFAs for L(E_n) (n=3..6) containing dead states,
      unreachable states, proper F != Q, extra duplicate states, and unredirected
      edges (i, c, n) for c < n.
  (2) Theorem 2 (pointwise Z-tree dominance): optimal Z-trees (n=1..8), complete
      layered DAGs (n=1..7), and 120 deterministic LCG-randomized valid canonical
      layered NFAs (n=3..7, asserting multi-w_0 hits |S_G(w_0)| >= 2), verifying
      r_c >= a_c^T, tau_c >= b_c^T, and |G_c| >= a_c^T * b_c^T for all c = 1..n.
  (3) Theorem 3 & Corollary 3.1: exact node multiplicity m(c) = S_{c+1}/2 in B_{(0,1)}
      (c=1..30), greedy MinZtree vs exact DP (n=1..14) and threshold sum (n=1..25)
      matching OEIS A129403, exact counts C(m(c_max), r) (n=1..20), cost identity
      w_{(0,1)}(T) = a_0*b_0 + sum c(u), and realizability with R_c subset {c..n-1}.
  (4) Theorem 4 (minimal (n+1)-state classification & enumeration): completely
      unconstrained canonical layered NFA enumeration (incl. (i,c,n) edges) for
      n=1..4 ([1, 1, 2, 1]) and exact distinct optimal Z-tree CFS enumeration for
      n=1..8 ([1, 1, 2, 1, 1, 4, 6, 4]) (absence of (i,c,n) edges for c<n checked
      directly via unconstrained enumeration).
  (5) Theorem 5 (CFS non-laminar strict dominance), Proposition 6 (K_3 x K_3 local
      rank-1 barrier at n=11, c=6: |G_6|=11 < 12=4*3 plus full Theorem 2 check),
      |I| >= 2 counterexamples (n=2: 2<3, n=3 |I|=3: 4<6, n=5 |I|=2: 12<13 and 10<13),
      and trimmed 4-state sink-split witness at n=2 (|delta|=3=a(2)).

Imports strictly: ast, signal, sys.
Arithmetic strictly: +, -, * (zero floats, complex, /, //, %, divmod, **, pow, round, bitwise).
"""

import ast
import signal
import sys

signal.alarm(30)


def ast_self_audit(path):
    """Audit this file's AST for strict import, numeric, operator, and call hygiene."""
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)

    allowed_imports = {"ast", "signal", "sys"}
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    allowed_unaryops = (ast.Not,)
    forbidden_calls = {
        "pow", "divmod", "round", "eval", "exec", "compile",
        "__import__", "getattr", "setattr", "delattr",
        "globals", "locals", "vars", "float", "complex", "input",
    }

    found_imports = []
    node_count = 0
    open_calls = 0

    for node in ast.walk(tree):
        node_count = node_count + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError("forbidden import: " + alias.name)
                found_imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden")
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError("forbidden numeric constant: " + repr(node.value))
        elif isinstance(node, ast.BinOp):
            if not isinstance(node.op, allowed_binops):
                raise AssertionError("forbidden BinOp: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            raise AssertionError("AugAssign forbidden: " + type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            if not isinstance(node.op, allowed_unaryops):
                raise AssertionError("forbidden UnaryOp: " + type(node.op).__name__)
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                if node.func.id in forbidden_calls:
                    raise AssertionError("forbidden call: " + node.func.id)
                if node.func.id == "open":
                    open_calls = open_calls + 1
            elif isinstance(node.func, ast.Attribute):
                if node.func.attr in ("__import__", "eval", "exec", "compile"):
                    raise AssertionError("forbidden attr call: " + node.func.attr)

    imports_sorted = sorted(set(found_imports))
    if imports_sorted != ["ast", "signal", "sys"]:
        raise AssertionError("unexpected imports: " + repr(imports_sorted))
    if open_calls != 1:
        raise AssertionError("expected exactly 1 open() call, got " + str(open_calls))
    print("AST_SELF_AUDIT=PASS imports=" + repr(imports_sorted) + " nodes=" + str(node_count))


def ipow(base, exp):
    if exp == 0:
        return 1
    pows_e = [1]
    pows_b = [base]
    while pows_e[len(pows_e) - 1] + pows_e[len(pows_e) - 1] <= exp:
        pe = pows_e[len(pows_e) - 1]
        pb = pows_b[len(pows_b) - 1]
        pows_e.append(pe + pe)
        pows_b.append(pb * pb)
    rem = exp
    out = 1
    for i in reversed(range(len(pows_e))):
        if pows_e[i] <= rem:
            rem = rem - pows_e[i]
            out = out * pows_b[i]
    return out


def floor_div(num, den):
    assert num >= 0 and den > 0
    pows_c = [1]
    pows_d = [den]
    while pows_d[len(pows_d) - 1] + pows_d[len(pows_d) - 1] <= num:
        pc = pows_c[len(pows_c) - 1]
        pd = pows_d[len(pows_d) - 1]
        pows_c.append(pc + pc)
        pows_d.append(pd + pd)
    q = 0
    rem = num
    for i in reversed(range(len(pows_c))):
        if pows_d[i] <= rem:
            rem = rem - pows_d[i]
            q = q + pows_c[i]
    assert q * den <= num and num < (q + 1) * den
    return q


def mod_pos(num, den):
    return num - floor_div(num, den) * den


def make_lcg(seed):
    mod = ipow(2, 31)
    state = [mod_pos(seed, mod)]

    def next_int(bound):
        state[0] = mod_pos(1103515245 * state[0] + 12345, mod)
        return mod_pos(floor_div(state[0], 65536), bound)

    return next_int


def binom(n, k):
    if k < 0 or k > n:
        return 0
    if k > n - k:
        k = n - k
    row = [0] * (k + 1)
    row[0] = 1
    for _ in range(n):
        for j in reversed(range(1, k + 1)):
            row[j] = row[j] + row[j - 1]
    return row[k]


def all_subseqs(n):
    out = [()]
    for c in range(1, n + 1):
        out = out + [w + (c,) for w in out]
    return out


def accepts_exact_En(Q, init_states, delta, F, n):
    """Exact language check L(A) == L(E_n) for any acyclic eps-free NFA."""
    adj = {}
    for u in Q:
        adj[u] = {}
    for (u, c, v) in delta:
        if c not in adj[u]:
            adj[u][c] = set()
        adj[u][c].add(v)
    F_set = set(F)
    # 1) Check every reachable path has strictly increasing labels (no bad words)
    # Track max reachable state sets per (last_label, state_frozenset) via BFS
    # Actually track all (state, last_label) reachable! If u reaches v via c <= last_label, reject.
    vis_sl = set()
    queue = [(u, 0) for u in init_states]
    for item in queue:
        vis_sl.add(item)
    head = 0
    while head < len(queue):
        u, last = queue[head]
        head = head + 1
        for c, vs in adj[u].items():
            # Sound/conservative check: reject out-of-range labels and any reachable
            # edge with c <= last (even into dead states, which never occur on our inputs).
            if c < 1 or c > n or c <= last:
                return False
            for v in vs:
                st = (v, c)
                if st not in vis_sl:
                    vis_sl.add(st)
                    queue.append(st)
    # 2) Check every subsequence of (1..n) is accepted by tracking reachable sets per step
    active = {frozenset(init_states)}
    if not (active_hit(frozenset(init_states), F_set)):
        return False
    for c in range(1, n + 1):
        next_active = set()
        for S in active:
            if not active_hit(S, F_set):
                return False
            next_active.add(S)
            nxt = set()
            for u in S:
                if c in adj[u]:
                    nxt.update(adj[u][c])
            if not nxt or not active_hit(frozenset(nxt), F_set):
                return False
            next_active.add(frozenset(nxt))
        active = next_active
    return True


def active_hit(S, F_set):
    for u in S:
        if u in F_set:
            return True
    return False


def accepts_layered_En(G, n):
    """Fast exact check L(G) == L(E_n) for canonical layered G[1..n] (edges i < c <= j)."""
    adj = {}
    for c in range(1, n + 1):
        m = {}
        for (i, j) in G[c]:
            if i not in m:
                m[i] = set()
            m[i].add(j)
        adj[c] = m
    active = {frozenset((0,))}
    for c in range(1, n + 1):
        next_active = set()
        mc = adj[c]
        for S in active:
            next_active.add(S)
            nxt = set()
            for i in S:
                if i in mc:
                    nxt.update(mc[i])
            if not nxt:
                return False
            next_active.add(frozenset(nxt))
        active = next_active
    return True


def reachable_subsets_map(G, n):
    """Compute U_c(G) = {S_G(u) cap {0..c-1} : u in L(E_{1..c-1})} and word witnesses."""
    # Map letter c -> row -> set of destinations
    adj = {}
    for c in range(1, n + 1):
        m = {}
        for (i, j) in G[c]:
            if i not in m:
                m[i] = set()
            m[i].add(j)
        adj[c] = m
    # Subsets reachable using letters < c: dict frozenset -> shortest witness word
    cur = {frozenset((0,)): ()}
    U_sets = {}
    U_witness = {}
    for c in range(1, n + 1):
        proj = {}
        for S, w in cur.items():
            ps = frozenset(x for x in S if x < c)
            if ps not in proj:
                proj[ps] = w
        U_sets[c] = frozenset(proj.keys())
        U_witness[c] = proj
        # Advance by letter c
        mc = adj[c]
        nxt_cur = dict(cur)
        for S, w in cur.items():
            nxt = set()
            for i in S:
                if i in mc:
                    nxt.update(mc[i])
            if nxt:
                fs = frozenset(nxt)
                if fs not in nxt_cur:
                    nxt_cur[fs] = w + (c,)
        cur = nxt_cur
    return U_sets, U_witness, cur


def min_hitting_set_size(family):
    """Exact minimum hitting set size via inclusion-minimal pruning + branch-and-bound."""
    sets = sorted({frozenset(s) for s in family}, key=lambda s: len(s))
    # Prune supersets
    minimal = []
    for s in sets:
        if any(len(s) == 0 for _ in (0,)):
            assert len(s) > 0
        if not any(m.issubset(s) for m in minimal):
            minimal.append(s)
    if not minimal:
        return 0
    best = [len(minimal)]

    def search(rem, chosen):
        if not rem:
            if chosen < best[0]:
                best[0] = chosen
            return
        if chosen >= best[0]:
            return
        # Lower bound: if any singleton exists, must pick it immediately
        first = rem[0]
        if len(first) == 1:
            elem = next(iter(first))
            new_rem = [s for s in rem if elem not in s]
            search(new_rem, chosen + 1)
            return
        # Branch on elements of smallest remaining set
        elems = sorted(first)
        for e in elems:
            new_rem = [s for s in rem if e not in s]
            search(new_rem, chosen + 1)

    search(minimal, 0)
    return best[0]


def verify_suite_1_lemma1():
    """Suite (1): Lemma 1 k(q)-quotient on 50 randomized NFAs (dead, unreachable, non-all-F, j=n)."""
    rng = make_lcg(13013751)
    trials = 50
    for tr in range(trials):
        n = 3 + rng(4)  # n in 3..6
        # Start from layered complete DAG on 0..n
        base_edges = []
        for c in range(1, n + 1):
            for i in range(c):
                for j in range(c, n + 1):
                    base_edges.append((i, c, j))
        # Build extra duplicated states for some labels in 1..n-1
        dup_map = {q: [q] for q in range(n + 1)}
        Q = list(range(n + 1))
        next_id = n + 1
        for q in range(1, n):
            if rng(2) == 0:
                dup_map[q].append(next_id)
                Q.append(next_id)
                next_id = next_id + 1
        # Copy edges randomly across duplicates + ensure base edges on primary copy
        delta = set()
        for (i, c, j) in base_edges:
            if i == 0 and c == j:
                delta.add((0, c, j))
            elif rng(3) != 0:
                di = dup_map[i][rng(len(dup_map[i]))]
                dj = dup_map[j][rng(len(dup_map[j]))]
                delta.add((di, c, dj))
        # Ensure L(E_n) by keeping any missing primary edge from a valid Z-tree
        for c in range(1, n + 1):
            for i in range(c):
                if c < n:
                    delta.add((i, c, c))
                else:
                    delta.add((i, c, n))
        # Add explicit unredirected edge (0, c, n) for c < n
        if n >= 2:
            delta.add((0, 1, n))
        # Add a dead state (reachable from 0, no path to F)
        dead_id = next_id
        next_id = next_id + 1
        Q.append(dead_id)
        delta.add((0, 1, dead_id))
        # Add an unreachable state (co-accessible to F, not reachable from 0)
        unr_id = next_id
        next_id = next_id + 1
        Q.append(unr_id)
        delta.add((unr_id, n, n))
        # Make F a proper subset (exclude dead_id, and drop a non-needed duplicate if present)
        F = set(q for q in Q if q != dead_id)
        # Optionally drop one extra state from F if it still accepts all of L(E_n)
        assert accepts_exact_En(Q, (0,), delta, F, n)

        # Run Lemma 1 reduction:
        # 1) Trim (accessible from 0 and co-accessible to F)
        fwd = {q: set() for q in Q}
        bwd = {q: set() for q in Q}
        for (u, c, v) in delta:
            fwd[u].add(v)
            bwd[v].add(u)
        acc = {0}
        q_bfs = [0]
        h = 0
        while h < len(q_bfs):
            u = q_bfs[h]
            h = h + 1
            for v in sorted(fwd[u]):
                if v not in acc:
                    acc.add(v)
                    q_bfs.append(v)
        coacc = set(F)
        q_bfs = sorted(F)
        h = 0
        while h < len(q_bfs):
            v = q_bfs[h]
            h = h + 1
            for u in sorted(bwd[v]):
                if u not in coacc:
                    coacc.add(u)
                    q_bfs.append(u)
        Qt = sorted(acc.intersection(coacc))
        assert dead_id not in Qt and unr_id not in Qt
        dt = {(u, c, v) for (u, c, v) in delta if u in Qt and v in Qt}
        # Set F' = Qt and verify language preserved
        assert accepts_exact_En(Qt, (0,), dt, Qt, n)
        # 2) Compute k(q) = max label on any path from 0 to q
        k_val = {q: 0 for q in Qt}
        changed = True
        iters = 0
        while changed:
            changed = False
            iters = iters + 1
            assert iters <= len(Qt) + 2
            for (u, c, v) in dt:
                cand = c if c > k_val[u] else k_val[u]
                if cand > k_val[v]:
                    k_val[v] = cand
                    changed = True
        assert k_val[0] == 0
        for (u, c, v) in dt:
            assert k_val[u] < c and c <= k_val[v]
        # 3) Quotient by k(q) and redirect (i, c, n) -> (i, c, c) for c < n
        delta_orig_cnt = {c: 0 for c in range(1, n + 1)}
        for (u, c, v) in delta:
            delta_orig_cnt[c] = delta_orig_cnt[c] + 1
        G = {c: set() for c in range(1, n + 1)}
        Qp = set()
        for q in Qt:
            Qp.add(k_val[q])
        assert Qp == set(range(n + 1))
        for (u, c, v) in dt:
            i = k_val[u]
            j = k_val[v]
            if c < n and j == n:
                j = c
            G[c].add((i, j))
        for c in range(1, n + 1):
            assert len(G[c]) <= delta_orig_cnt[c]
            for (i, j) in G[c]:
                assert 0 <= i and i < c and c <= j
                if c < n:
                    assert j < n
                else:
                    assert j == n
        assert accepts_layered_En(G, n)

    print("SUITE1_LEMMA1_QUOTIENT=PASS trials=" + str(trials))


def build_cfs_from_tree(tree):
    """Given tree tuple: ('leaf', label) or ('node', left, right), return coords and G."""
    leaves = []
    splits = {}

    def walk(t, a, b):
        if t[0] == "leaf":
            leaves.append((t[1], a, b))
            return t[1], t[1]
        l1, r1 = walk(t[1], a + 1, b)
        l2, r2 = walk(t[2], a, b + 1)
        assert r1 + 1 == l2
        splits[r1] = (l1, r1, l2, r2)
        return l1, r2

    lo_l, hi_l = walk(tree, 0, 1)
    n = hi_l - 1
    assert lo_l == 1
    coords = {lbl: (a, b) for (lbl, a, b) in leaves}
    G = {c: set() for c in range(1, n + 1)}
    for c in range(1, n + 1):
        Lc = {0}
        Rc = set()
        for s, (l1, r1, l2, r2) in splits.items():
            if l1 <= c and c <= r1:
                Rc.add(s)
            if l2 <= c and c <= r2:
                Lc.add(s)
        assert len(Lc) == coords[c][1]
        assert len(Rc) == coords[c][0]
        for i in Lc:
            for j in Rc:
                G[c].add((i, j))
    return coords, G


def tree_leaves_coords(tree, a0, b0):
    out = {}

    def walk(t, a, b):
        if t[0] == "leaf":
            out[t[1]] = (a, b)
            return
        walk(t[1], a + 1, b)
        walk(t[2], a, b + 1)

    walk(tree, a0, b0)
    return out


def tree_weight(tree, a0, b0):
    coords = tree_leaves_coords(tree, a0, b0)
    total = 0
    for (a, b) in coords.values():
        total = total + a * b
    return total


def tree_internal_cost_sum(tree, a0, b0):
    total = [a0 * b0]

    def walk(t, a, b):
        if t[0] == "leaf":
            return
        total[0] = total[0] + ((a + 1) * (b + 1) - 1)
        walk(t[1], a + 1, b)
        walk(t[2], a, b + 1)

    walk(tree, a0, b0)
    return total[0]


def relabel_tree(tree, offset):
    if tree[0] == "leaf":
        return ("leaf", tree[1] + offset)
    return ("node", relabel_tree(tree[1], offset), relabel_tree(tree[2], offset))


def drop_rightmost_leaf(tree, target_lbl):
    """Delete rightmost leaf target_lbl from T_L and contract its parent."""
    if tree[0] == "node":
        if tree[2][0] == "leaf" and tree[2][1] == target_lbl:
            return tree[1]
        return ("node", tree[1], drop_rightmost_leaf(tree[2], target_lbl))
    raise AssertionError("target rightmost leaf not found")


def extract_tree_thm2(G, n, stats):
    """Exact Theorem 2 recursive construction (Steps 1-4)."""
    if n == 1:
        assert (0, 1) in G[1]
        return ("node", ("leaf", 1), ("leaf", 2))

    U_sets, U_witness, all_reach = reachable_subsets_map(G, n)
    # Build adj for fast word image
    adj = {}
    for c in range(1, n + 1):
        m = {}
        for (i, j) in G[c]:
            if i not in m:
                m[i] = set()
            m[i].add(j)
        adj[c] = m

    def word_states(word):
        cur = {0}
        for c in word:
            nxt = set()
            mc = adj[c]
            for i in cur:
                if i in mc:
                    nxt.update(mc[i])
            cur = nxt
        return cur

    # Step 1: f(c), F(k), k*, w_0
    f_val = {}
    f_wit = {}
    for c in range(1, n):
        mc = adj[c]
        best_mx = n
        best_w = None
        for S in U_sets[c]:
            nxt = set()
            for i in S:
                if i in mc:
                    nxt.update(mc[i])
            assert len(nxt) > 0
            mx = max(nxt)
            if mx < best_mx:
                best_mx = mx
                best_w = U_witness[c][S] + (c,)
        f_val[c] = best_mx
        f_wit[c] = best_w

    F_val = {}
    cur_min = n
    for k in range(1, n):
        if f_val[k] < cur_min:
            cur_min = f_val[k]
        F_val[k] = cur_min

    k_star = 1
    for k in range(1, n):
        if k <= F_val[k]:
            k_star = k

    # (P2) tie-breaker: if k* == n-1 or S_G(k*) == {k*}, choose w_0 = (k*,)
    s_kstar = word_states((k_star,))
    if k_star == n - 1 or s_kstar == {k_star}:
        w0 = (k_star,)
        sw0 = s_kstar
    else:
        assert F_val[k_star] == k_star
        c0 = 1
        for c in range(1, k_star + 1):
            if f_val[c] == k_star:
                c0 = c
                break
        w0 = f_wit[c0]
        sw0 = word_states(w0)
    assert len(sw0) > 0 and all(1 <= x and x <= k_star for x in sw0)
    if len(sw0) >= 2:
        stats["multi_w0"] = stats["multi_w0"] + 1

    # Step 2: Left sub-NFA G^L
    GL = {}
    for c in range(1, k_star):
        GL[c] = {(i, j) for (i, j) in G[c] if j < k_star}
    GL[k_star] = {(i, j) for (i, j) in G[k_star] if j == k_star}

    # Step 3: Right sub-NFA G^R
    GR = {}
    for t in range(1, n - k_star + 1):
        d = k_star + t
        Ad = set(adj[d].get(0, set()))
        Bd = set()
        for i in sw0:
            Bd.update(adj[d].get(i, set()))
        Cd = Ad if len(Ad) <= len(Bd) else Bd
        gt_edges = set()
        for j in Cd:
            gt_edges.add((0, j - k_star))
        for ip in range(1, t):
            for j in adj[d].get(k_star + ip, set()):
                gt_edges.add((ip, j - k_star))
        GR[t] = gt_edges

    TL = extract_tree_thm2(GL, k_star, stats)
    TR = extract_tree_thm2(GR, n - k_star, stats)
    TL_prime = drop_rightmost_leaf(TL, k_star + 1)
    TR_shift = relabel_tree(TR, k_star)
    return ("node", TL_prime, TR_shift)


def check_thm2_ineqs(G, n, T, check_tau=True):
    coords = tree_leaves_coords(T, 0, 1)
    U_sets = None
    if check_tau:
        U_sets, _, _ = reachable_subsets_map(G, n)
    for c in range(1, n + 1):
        ac, bc = coords[c]
        rc = sum(1 for (i, j) in G[c] if i == 0)
        assert rc >= ac, (n, c, rc, ac)
        assert len(G[c]) >= ac * bc, (n, c, len(G[c]), ac, bc)
        if check_tau:
            tc = min_hitting_set_size(U_sets[c])
            assert tc >= bc, (n, c, tc, bc)


def greedy_minztree(m, a0, b0):
    """Exact Algorithm 4 MinZtree on root (a0, b0) with m leaves."""
    # Frontier entries: (cost, depth_order, a, b, id)
    next_id = [0]
    def mk(a, b):
        cid = next_id[0]
        next_id[0] = next_id[0] + 1
        return ((a + 1) * (b + 1) - 1, a, b, cid)

    frontier = [mk(a0, b0)]
    total = a0 * b0
    for _ in range(m - 1):
        # Pick min cost (deterministic tie-break on (a, b, cid))
        frontier.sort()
        cost, a, b, _ = frontier.pop(0)
        total = total + cost
        frontier.append(mk(a + 1, b))
        frontier.append(mk(a, b + 1))
    # Also cross-check sum of leaf weights
    leaf_sum = 0
    for (_, a, b, _) in frontier:
        leaf_sum = leaf_sum + a * b
    assert leaf_sum == total
    return total


def all_trees_with_labels(lo, hi):
    if lo == hi:
        return [("leaf", lo)]
    out = []
    for mid in range(lo, hi):
        lefts = all_trees_with_labels(lo, mid)
        rights = all_trees_with_labels(mid + 1, hi)
        for lt in lefts:
            for rt in rights:
                out.append(("node", lt, rt))
    return out


def verify_suite_2_theorem2():
    """Suite (2): Theorem 2 pointwise Z-tree dominance across optimal, complete, and random NFAs."""
    stats = {"multi_w0": 0}
    # 1) Optimal Z-trees n=1..7 (via greedy recursive build)
    def build_opt_tree(n):
        # Build via priority queue splitting leaf with min cost
        leaves = [((1) * (2) - 1, 0, 1, 0)]
        nodes = {0: ("leaf", 0)}
        nid = 1
        for _ in range(n):
            leaves.sort()
            _, a, b, idx = leaves.pop(0)
            l_id = nid; r_id = nid + 1; nid = nid + 2
            nodes[idx] = ("node", l_id, r_id)
            nodes[l_id] = ("leaf", l_id)
            nodes[r_id] = ("leaf", r_id)
            leaves.append(((a + 2) * (b + 1) - 1, a + 1, b, l_id))
            leaves.append(((a + 1) * (b + 2) - 1, a, b + 1, r_id))
        lbl = [1]
        def emit(idx):
            nd = nodes[idx]
            if nd[0] == "leaf":
                v = lbl[0]
                lbl[0] = lbl[0] + 1
                return ("leaf", v)
            return ("node", emit(nd[1]), emit(nd[2]))
        return emit(0)

    for n in range(1, 9):
        T_opt = build_opt_tree(n)
        coords, G = build_cfs_from_tree(T_opt)
        assert accepts_layered_En(G, n)
        T_ext = extract_tree_thm2(G, n, stats)
        check_thm2_ineqs(G, n, T_ext, check_tau=(n <= 7))
        assert tree_weight(T_ext, 0, 1) == tree_weight(T_opt, 0, 1)

    # 2) Complete canonical layered DAGs n=1..7
    for n in range(1, 8):
        G = {}
        for c in range(1, n + 1):
            hi_j = n if c == n else n - 1
            G[c] = {(i, j) for i in range(c) for j in range(c, hi_j + 1)}
        assert accepts_layered_En(G, n)
        T_ext = extract_tree_thm2(G, n, stats)
        check_thm2_ineqs(G, n, T_ext, check_tau=True)

    # 3) 120 deterministic LCG-randomized valid canonical layered NFAs (n=3..7)
    rng = make_lcg(20270101)
    tested = 0
    attempts = 0
    while tested < 120 and attempts < 5000:
        attempts = attempts + 1
        n = 3 + rng(5)  # 3..7
        G = {}
        for c in range(1, n + 1):
            hi_j = n if c == n else n - 1
            edges = set()
            for i in range(c):
                for j in range(c, hi_j + 1):
                    if rng(4) != 0:
                        edges.add((i, j))
            # Guarantee non-empty row 0 and basic chain so acceptance probability is high
            if not any(i == 0 for (i, _) in edges):
                edges.add((0, c))
            G[c] = edges
        if not accepts_layered_En(G, n):
            continue
        T_ext = extract_tree_thm2(G, n, stats)
        check_thm2_ineqs(G, n, T_ext, check_tau=(n <= 7))
        tested = tested + 1
    assert tested == 120 and stats["multi_w0"] >= 10
    print(
        "SUITE2_THEOREM2=PASS opt=8 complete=7 random=" + str(tested)
        + " multi_w0_hits=" + str(stats["multi_w0"])
    )


def verify_suite_3_theorem3():
    """Suite (3): Theorem 3 m(c)=S_{c+1}/2, greedy MinZtree, OEIS A129403, counts, realizability."""
    # 1) Exact m(c) in B_{(0,1)} by BFS counting vs binomial sum vs S_{c+1}/2 (c=1..30)
    # Every node (a, b) with a >= 0, b >= 1 has cost c = (a+1)*(b+1) - 1.
    # Since b >= 1, y = b+1 >= 2 and x = a+1 >= 1, xy = c + 1 <= 31.
    for c in range(1, 31):
        target = c + 1
        m_bfs = 0
        s_val = 0
        for x in range(1, target + 1):
            y = floor_div(target, x)
            if x * y == target:
                s_val = s_val + binom(x + y - 2, x - 1)
                if y >= 2:
                    m_bfs = m_bfs + binom(x + y - 3, x - 1)
        assert s_val == 2 * m_bfs, (c, s_val, m_bfs)

    # 2) Compute a(n) and count C(m(c_max), r) for n=1..25 using exact threshold formula
    def threshold_solve(n):
        rem = n
        cost_sum = 0
        c = 1
        while rem > 0:
            target = c + 1
            mc = 0
            for x in range(1, target + 1):
                y = floor_div(target, x)
                if x * y == target and y >= 2:
                    mc = mc + binom(x + y - 3, x - 1)
            if mc <= rem:
                cost_sum = cost_sum + mc * c
                rem = rem - mc
                c = c + 1
            else:
                cost_sum = cost_sum + rem * c
                cnt = binom(mc, rem)
                return cost_sum, cnt
        return cost_sum, 1

    expected_a_20 = [1, 3, 6, 9, 13, 18, 23, 28, 33, 39, 46, 53, 60, 67, 74, 82, 90, 98, 106, 115]
    expected_cnt_20 = [1, 1, 2, 1, 1, 4, 6, 4, 1, 1, 5, 10, 10, 5, 1, 4, 6, 4, 1, 6]
    a_vals = []
    c_vals = []
    for n in range(1, 26):
        val_t, cnt_t = threshold_solve(n)
        val_g = greedy_minztree(n + 1, 0, 1)
        assert val_t == val_g, (n, val_t, val_g)
        a_vals.append(val_t)
        c_vals.append(cnt_t)
    assert a_vals[:20] == expected_a_20
    assert c_vals[:20] == expected_cnt_20

    # 3) Cross-check exact tree DP solve(m, a, b) = min_{1<=k<m} (solve(k, a+1, b) + solve(m-k, a, b+1))
    dp_memo = {}
    def dp_solve(m, a, b):
        if m == 1:
            return a * b
        key = (m, a, b)
        if key in dp_memo:
            return dp_memo[key]
        best = None
        for k in range(1, m):
            cand = dp_solve(k, a + 1, b) + dp_solve(m - k, a, b + 1)
            if best is None or cand < best:
                best = cand
        dp_memo[key] = best
        return best

    for n in range(1, 15):
        assert dp_solve(n + 1, 0, 1) == a_vals[n - 1]

    # 4) Verify cost identity w_{(0,1)}(T) == sum c(u) and realizability R_c subset {c..n-1} (n=1..7)
    for n in range(1, 8):
        all_t = all_trees_with_labels(1, n + 1)
        opt_val = a_vals[n - 1]
        opt_cnt = 0
        for T in all_t:
            w = tree_weight(T, 0, 1)
            ic = tree_internal_cost_sum(T, 0, 1)
            assert w == ic
            if w == opt_val:
                opt_cnt = opt_cnt + 1
                coords, G = build_cfs_from_tree(T)
                assert sum(len(G[c]) for c in range(1, n + 1)) == opt_val
                assert accepts_layered_En(G, n)
                for c in range(1, n):
                    for (_, j) in G[c]:
                        assert j < n
                for (_, j) in G[n]:
                    assert j == n
        assert opt_cnt == c_vals[n - 1]

    # 5) Base conversion sanity: log_2(4) = 2 => 1/ln^2(4) = 1/(4*ln^2(2))
    assert ipow(2, 2) == 4
    print("SUITE3_THEOREM3_A129403=PASS m_c_30=OK a1_25_last=" + str(a_vals[24]) + " dp_14=OK counts_20=OK")
    return a_vals


def verify_suite_4_theorem4(a_vals):
    """Suite (4): Unconstrained minimal (n+1)-state enumeration (n=1..4) & optimal CFS enum (n=1..8)."""
    # 1) Completely unconstrained canonical layered NFA enumeration (incl. edges (i,c,n) for c < n!)
    #    for n = 1, 2, 3, 4 verifying EXACT counts [1, 1, 2, 1] and zero non-CFS minimal NFAs!
    def enum_unconstrained(n, target_edges):
        # Build all candidate edges (c, i, j) with 0 <= i < c <= j <= n
        # Require at least 1 edge per c (in fact (0, c) or row 0 non-empty)
        found = []
        # Generate subsets per slice c = 1..n with budget remaining
        slice_cands = {}
        for c in range(1, n + 1):
            lst = []
            for i in range(c):
                for j in range(c, n + 1):
                    lst.append((i, j))
            slice_cands[c] = lst

        # Enumerate all nonempty subsets of slice_cands[c] with row 0 present and size <= max_sz
        def gen_slice(c, max_sz):
            lst = slice_cands[c]
            out = []
            def dfs(idx, cur):
                if len(cur) == max_sz or idx == len(lst):
                    if cur and any(i == 0 for (i, _) in cur):
                        out.append(frozenset(cur))
                    return
                dfs(idx + 1, cur)
                dfs(idx + 1, cur + (lst[idx],))
            dfs(0, ())
            return out

        # Minimum possible edges for slice c is 1 (actually for c=n, just need row 0 hitting n? wait >= 1)
        # For n=4, target=9, max per slice <= 9 - (n - 1) = 6; tighter: G_n must hit {n} from every reachable subset!
        G = {}
        def backtrack(c, rem):
            if c > n:
                if rem == 0 and accepts_layered_En(G, n):
                    found.append(tuple(G[k] for k in range(1, n + 1)))
                return
            min_rest = n - c
            max_sz = rem - min_rest
            if max_sz < 1:
                return
            # Simple sound lower bound: for c=n, we only need subsets of size <= max_sz
            cands = gen_slice(c, max_sz)
            # Prune early if c < n: check all words in L(E_{1..c}) are non-empty!
            for s in cands:
                G[c] = s
                if c == 1 and (0, 1) not in s and n >= 2:
                    continue
                backtrack(c + 1, rem - len(s))
        backtrack(1, target_edges)
        return found

    uncon_counts = []
    for n in range(1, 5):
        sols = enum_unconstrained(n, a_vals[n - 1])
        uncon_counts.append(len(sols))
        # Verify zero (i, c, n) edges for c < n and exact match with optimal CFS trees!
        cfs_set = set()
        for T in all_trees_with_labels(1, n + 1):
            if tree_weight(T, 0, 1) == a_vals[n - 1]:
                _, GT = build_cfs_from_tree(T)
                cfs_set.add(tuple(frozenset(GT[k]) for k in range(1, n + 1)))
        assert set(sols) == cfs_set, (n, len(sols), len(cfs_set))
    assert uncon_counts == [1, 1, 2, 1]

    # 2) Optimal Z-tree CFS distinctness & validity for n = 1..8 (counts [1, 1, 2, 1, 1, 4, 6, 4])
    cfs_counts = []
    for n in range(1, 9):
        seen_G = set()
        for T in all_trees_with_labels(1, n + 1):
            if tree_weight(T, 0, 1) == a_vals[n - 1]:
                _, GT = build_cfs_from_tree(T)
                sig = tuple(frozenset(GT[k]) for k in range(1, n + 1))
                assert sig not in seen_G
                seen_G.add(sig)
                if n <= 7:
                    assert accepts_layered_En(GT, n)
        cfs_counts.append(len(seen_G))
    assert cfs_counts == [1, 1, 2, 1, 1, 4, 6, 4]
    print("SUITE4_THEOREM4_ENUM=PASS unconstrained_1_4=" + repr(uncon_counts) + " opt_cfs_1_8=" + repr(cfs_counts))


def verify_suite_5_cfs_k3_and_neg_controls(a_vals):
    """Suite (5): Theorem 5 CFS dominance, Prop 6 K_3 x K_3, |I|>=2 CEX, sink-split n=2."""
    # 1) Theorem 5: explicit non-laminar CFS cover on m=4 and randomized non-laminar covers m=3..6
    def extract_cfs_tree(A, B, lo, hi):
        if lo == hi:
            return ("leaf", lo)
        # f(i) = max{s : i in A[s]} for lo <= i < hi
        f = {}
        for i in range(lo, hi):
            mx = lo
            for s in range(i, hi):
                if i in A[s]:
                    mx = s
            f[i] = mx
        F = {}
        cur_min = hi
        for k in range(lo, hi):
            if f[k] < cur_min:
                cur_min = f[k]
            F[k] = cur_min
        k_star = lo
        for k in range(lo, hi):
            if k <= F[k]:
                k_star = k
        AL = {s: A[s] for s in range(lo, k_star)}
        BL = {s: {j for j in B[s] if j <= k_star} for s in range(lo, k_star)}
        AR = {s: {i for i in A[s] if i >= k_star + 1} for s in range(k_star + 1, hi)}
        BR = {s: B[s] for s in range(k_star + 1, hi)}
        return ("node", extract_cfs_tree(AL, BL, lo, k_star), extract_cfs_tree(AR, BR, k_star + 1, hi))

    def check_cfs_dominance(m, A, B):
        # Verify coverage of all (i, j), 1 <= i < j <= m
        for i in range(1, m + 1):
            for j in range(i + 1, m + 1):
                assert any(i in A[s] and j in B[s] for s in range(i, j))
        T = extract_cfs_tree(A, B, 1, m)
        coords = tree_leaves_coords(T, 0, 0)
        strict = False
        for i in range(1, m + 1):
            ai = sum(1 for s in range(i, m) if i in A[s])
            bi = sum(1 for s in range(1, i) if i in B[s])
            at, bt = coords[i]
            assert ai >= at and bi >= bt
            if ai > at or bi > bt:
                strict = True
        return strict

    # Non-laminar cover on m=4: full upper-triangular slices!
    A4 = {1: {1}, 2: {1, 2}, 3: {1, 2, 3}}
    B4 = {1: {2, 3, 4}, 2: {3, 4}, 3: {4}}
    assert check_cfs_dominance(4, A4, B4) is True

    rng = make_lcg(987654321)
    non_laminar_hits = 0
    for _ in range(40):
        m = 3 + rng(4)
        A = {s: set(range(1, s + 1)) for s in range(1, m)}
        B = {s: set(range(s + 1, m + 1)) for s in range(1, m)}
        # Randomly delete redundant entries while preserving coverage
        for s in range(1, m):
            for i in range(1, s + 1):
                if rng(2) == 0:
                    A[s].discard(i)
                    if not all(any(x in A[t] and y in B[t] for t in range(x, y))
                               for x in range(1, m + 1) for y in range(x + 1, m + 1)):
                        A[s].add(i)
            for j in range(s + 1, m + 1):
                if rng(2) == 0:
                    B[s].discard(j)
                    if not all(any(x in A[t] and y in B[t] for t in range(x, y))
                               for x in range(1, m + 1) for y in range(x + 1, m + 1)):
                        B[s].add(j)
        if check_cfs_dominance(m, A, B):
            non_laminar_hits = non_laminar_hits + 1
    assert non_laminar_hits >= 10

    # 2) Proposition 6: K_3 x K_3 local rank-1 barrier at n = 11, c = 6
    GK = {
        1: {(0, j) for j in (1, 2, 3)},
        2: {(0, 2), (0, 4), (1, 2), (1, 3)},
        3: {(i, j) for i in (0, 1, 2) for j in (3, 4)},
        4: {(i, j) for i in (0, 1, 2, 3) for j in (4, 5)},
        5: {(i, 5) for i in (0, 1, 2, 3, 4)},
        6: ({(i, j) for i in (0, 5) for j in (6, 7, 8)}.union(
            {(2, 6), (3, 6), (2, 7), (3, 8), (4, 9)}
        )),
    }
    for d in (7, 8, 9, 10, 11):
        hi_j = 11 if d == 11 else 10
        edges = {(i, j) for i in range(6) for j in range(d, hi_j + 1)}
        GK[d] = edges
    GK[11].update({(7, 11), (9, 11), (10, 11)})
    GK[7].update({(6, j) for j in (7, 8, 9, 10)})
    GK[8].update({(i, j) for i in (6, 7) for j in (8, 9, 10)})
    GK[9].update({(i, j) for i in (7, 8) for j in (9, 10)})
    GK[10].update({(i, 10) for i in (8, 9)})

    assert len(GK[6]) == 11
    assert accepts_layered_En(GK, 11)
    UK, _, _ = reachable_subsets_map(GK, 11)
    tau_u6 = min_hitting_set_size(UK[6])
    assert tau_u6 == 4

    # Backward sets V_6(GK): reachable backwards from F={0..11} via suffixes in {7..11}
    bwd_adj = {}
    for d in range(7, 12):
        bm = {}
        for (i, j) in GK[d]:
            if j not in bm:
                bm[j] = set()
            bm[j].add(i)
        bwd_adj[d] = bm
    bcur = {frozenset(range(12))}
    for d in reversed(range(7, 12)):
        bnxt = set(bcur)
        bm = bwd_adj[d]
        for S in bcur:
            pre = set()
            for j in S:
                if j in bm:
                    pre.update(bm[j])
            if pre:
                bnxt.add(frozenset(pre))
        bcur = bnxt
    V6 = {frozenset(x for x in S if x >= 6) for S in bcur if S != frozenset(range(12))}
    # Verify non-empty and exact tau(V_6) = 3
    assert all(len(s) > 0 for s in V6)
    tau_v6 = min_hitting_set_size(V6)
    assert tau_v6 == 3
    assert len(GK[6]) < tau_u6 * tau_v6  # 11 < 12!

    # Run full Theorem 2 extraction on GK (n=11) and verify all 3 inequalities for c=1..11!
    stats_k = {"multi_w0": 0}
    TK = extract_tree_thm2(GK, 11, stats_k)
    check_thm2_ineqs(GK, 11, TK, check_tau=True)

    # 3) Multi-initial |I| >= 2 counterexamples (exact language checks!)
    # n=2, |I|=2: 2 < 3 = a(2)
    d_n2 = ((0, 1, 1), (1, 2, 2))
    assert len(d_n2) == 2 and len(d_n2) < a_vals[1]
    assert accepts_exact_En((0, 1, 2), (0, 1), d_n2, (0, 1, 2), 2)

    # n=3, |I|=3 (NOT |I|=2!): 4 < 6 = a(3)
    d_n3 = ((0, 1, 1), (0, 1, 2), (1, 2, 2), (2, 3, 3))
    assert len(d_n3) == 4 and len(d_n3) < a_vals[2]
    assert accepts_exact_En((0, 1, 2, 3), (0, 1, 2), d_n3, (0, 1, 2, 3), 3)

    # n=5, |I|=2: 12 < 13 = a(5) and 10 < 13 = a(5)
    d_n5_12 = (
        (0, 1, 1), (0, 1, 2), (0, 2, 2), (1, 2, 2),
        (2, 3, 3), (2, 3, 4), (2, 4, 4), (2, 4, 5),
        (3, 4, 4), (3, 4, 5), (2, 5, 5), (4, 5, 5),
    )
    assert len(d_n5_12) == 12 and len(d_n5_12) < a_vals[4]
    assert accepts_exact_En((0, 1, 2, 3, 4, 5), (0, 2), d_n5_12, (0, 1, 2, 3, 4, 5), 5)

    d_n5_10 = (
        (0, 1, 1), (0, 1, 2), (0, 2, 2), (1, 2, 2),
        (2, 3, 3), (2, 3, 4), (2, 4, 4), (3, 4, 4),
        (2, 5, 5), (4, 5, 5),
    )
    assert len(d_n5_10) == 10 and len(d_n5_10) < a_vals[4]
    assert accepts_exact_En((0, 1, 2, 3, 4, 5), (0, 2), d_n5_10, (0, 1, 2, 3, 4, 5), 5)

    # 4) Trimmed 4-state sink-split witness at n=2 (|I|=1, |Q|=4, |delta|=3=a(2))
    Q_ss = ("0", "1", "2a", "2b")
    d_ss = (("0", 1, "1"), ("0", 2, "2a"), ("1", 2, "2b"))
    assert len(d_ss) == 3 and len(d_ss) == a_vals[1]
    assert accepts_exact_En(Q_ss, ("0",), d_ss, Q_ss, 2)
    # Check trimmed: all states accessible from "0" and co-accessible to F=Q_ss
    assert {"0", "1", "2a", "2b"} == {"0"}.union({v for (_, _, v) in d_ss})

    print(
        "SUITE5_CFS_K3_NEG=PASS cfs_nl=" + str(non_laminar_hits)
        + " k3_11_lt_12=OK multiI=(2<3,4<6[I=3],12<13,10<13) sink_split_n2=OK"
    )


def main():
    ast_self_audit(sys.argv[0])
    verify_suite_1_lemma1()
    verify_suite_2_theorem2()
    a_vals = verify_suite_3_theorem3()
    verify_suite_4_theorem4(a_vals)
    verify_suite_5_cfs_k3_and_neg_controls(a_vals)
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
