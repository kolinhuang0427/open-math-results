r"""Exact integer-only verifier for PROOF.md (gwynne-1406.7398-whdtw).

Verifies all definitions, lemmas, edge cases, and main theorem on finite instances:
1. Self AST purity check (0 float constants/calls, 0 ast.Div).
2. Lemma 2 (step-by-step rooted tree decomposition): implements the exact root-addition
   and edge-subdivision construction and verifies (T1), (T2), (T3), |B_t| <= w + 1,
   B_r == empty, and Copy/Forget/Introduce step conditions on edge cases and 200+
   random tree decompositions across w = 0..4 (including disconnected graphs).
3. Lemma 1 (restricted short-clause closure S_0 under (S1)-(S3) -> explicit w-resolution
   derivations): records exact resolution DAG derivations (and unfolds small proofs to
   explicit full binary trees), verifying every single step directly against main.tex
   L2048 and L2114 (complement-free, |C1 & ~C2| == 1, resolvent == (C1|C2)-{x,-x},
   min(|C1|, |C2|) <= w). Cross-checks S_0 against brute-force enumeration of all
   E in CL_{<= w} (without subsumption) on small formulas.
4. Lemma 3 (top-down consistent local witnesses (ell_t, phi_t) -> global Phi):
   implements the exact top-down construction whenever bot not in S_0, checking
   (I1)-(I4) at every node, (A1)-(A2) at every edge, connectedness of X_C and T_v,
   constancy of ell_t(C) and phi_t(v), identity T_v == X_v | U_{C in C(v)} X_C,
   nonemptiness of X_v & X_C, and Phi * F == top.
5. Main Theorem (Cases 1, 2, 3) and Remarks:
   - Benchmarks: F = top, F = {bot}, {{1}, {-1}}, exp:tw (L3316-3319, exact awid == 2
     and tw* == 2 via width-2 TD + C_4 subgraph), A_w for w = 1..4 (sharpness awid == w),
     and T_3 from main.tex exp:twoxorts (L3126-3156, explicit width-3 TD + 3-res refutation).
   - 260 random bipartite w-tree CNFs across w = 1..4 (plus disconnected/long-clause/
     duplicate-variable-set/non-UP hard MUS instances): for every instance, verifies
     either an explicit w-resolution refutation (when UNSAT) or the full Lemma 3
     top-down witness construction yielding a model Phi (when SAT), plus Corollary 2
     (min |C| <= w for UNSAT).
   - Case 3 (SAT partial-assignment reduction): enumerates all 3^n partial assignments
     on 30 satisfiable CNFs (n <= 7, including clause-collapsing restrictions and pure
     literals), verifies the injective induced-subgraph embedding B(phi * F) -> B(F),
     restricted TD of width <= w, and verified w-resolution refutation whenever
     phi * F is UNSAT.

Pure stdlib Python. Zero floats, zero ast.Div. Prints PASS or raises AssertionError.
"""

import ast
import itertools
import random
from collections import deque

STATS = {
    "s2": 0,
    "s3": 0,
    "copy": 0,
    "forget": 0,
    "3a": 0,
    "3b": 0,
    "4a": 0,
    "4b": 0,
    "unfolded_trees": 0,
}


# ---------------------------------------------------------------------------
# 1. AST purity check
# ---------------------------------------------------------------------------

def check_ast_purity(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    for node in ast.walk(tree):
        assert not isinstance(node, ast.Div), f"Forbidden ast.Div at line {node.lineno}"
        assert not isinstance(node, ast.Constant) or not isinstance(
            node.value, (float, complex)
        ), f"Forbidden float/complex constant at line {node.lineno}"
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id not in ("float", "complex"), (
                f"Forbidden {node.func.id}() at line {node.lineno}"
            )
        if isinstance(node, ast.Attribute):
            assert node.attr != "truediv", f"Forbidden truediv at line {node.lineno}"


# ---------------------------------------------------------------------------
# 2. Core CNF, resolution, and incidence graph definitions (main.tex)
# ---------------------------------------------------------------------------

def neg_lit(x):
    return -x


def neg_set(lits):
    return frozenset(-x for x in lits)


def lit_var(x):
    return -x if x < 0 else x


def is_valid_clause(c):
    if not isinstance(c, frozenset):
        return False
    for x in c:
        if not isinstance(x, int) or isinstance(x, bool) or x == 0:
            return False
        if -x in c:
            return False
    return True


def clause_vars(c):
    return frozenset(lit_var(x) for x in c)


def formula_vars(F):
    vs = set()
    for c in F:
        for x in c:
            vs.add(lit_var(x))
    return frozenset(vs)


def falsified_clause(phi):
    """E_phi = {x in lit(var(phi)) : phi(x) = 0}."""
    lits = set()
    for v, val in phi.items():
        assert val in (0, 1)
        lits.add(v if val == 0 else -v)
    return frozenset(lits)


def eval_lit(phi, x):
    v = lit_var(x)
    assert v in phi
    return phi[v] if x > 0 else 1 - phi[v]


def apply_pass(phi, F):
    """phi * F (main.tex L2000)."""
    E = falsified_clause(phi)
    nE = neg_set(E)
    out = set()
    for c in F:
        if c.isdisjoint(nE):
            out.add(c - E)
    return frozenset(out)


def resolve(c1, c2):
    """Return (resolvent, pivot) if resolvable, else None (main.tex L2048)."""
    clash = c1 & neg_set(c2)
    if len(clash) != 1:
        return None
    x = next(iter(clash))
    r = (c1 | c2) - frozenset((x, -x))
    return r, x


def incidence_graph(F):
    """Return (vertices, edges, c_list) with disjoint tagged vertices (0, v) and (1, C)."""
    c_list = sorted(F, key=lambda c: (len(c), sorted(c)))
    verts = set()
    for v in formula_vars(F):
        verts.add((0, v))
    for c in c_list:
        verts.add((1, c))
    edges = set()
    for c in c_list:
        for v in clause_vars(c):
            edges.add(frozenset(((0, v), (1, c))))
    return frozenset(verts), frozenset(edges), c_list


def dpll_sat(F):
    """Exact deterministic DPLL returning a satisfying assignment dict or None."""
    clauses = list(F)
    assign = {}
    while True:
        if any(len(c) == 0 for c in clauses):
            return None
        if not clauses:
            return assign
        units = [next(iter(c)) for c in clauses if len(c) == 1]
        if not units:
            break
        u = min(units, key=lambda x: (lit_var(x), x))
        v = lit_var(u)
        assign[v] = 1 if u > 0 else 0
        new_c = []
        for c in clauses:
            if u in c:
                continue
            new_c.append(c - frozenset((-u,)))
        clauses = new_c
    # Pick shortest clause first literal
    c0 = min(clauses, key=lambda c: (len(c), sorted(c)))
    lit = min(c0)
    v = lit_var(lit)
    for val in (1, 0):
        t_lit = v if val == 1 else -v
        sub = []
        for c in clauses:
            if t_lit in c:
                continue
            sub.append(c - frozenset((-t_lit,)))
        res = dpll_sat(sub)
        if res is not None:
            out = dict(assign)
            out[v] = val
            out.update(res)
            return out
    return None


def verify_model(F, phi):
    for c in F:
        assert any(lit_var(x) in phi and eval_lit(phi, x) == 1 for x in c)


# ---------------------------------------------------------------------------
# 3. Tree decompositions and Lemma 2 normalization
# ---------------------------------------------------------------------------

def is_connected_induced(adj, subset):
    if not subset:
        return False
    start = next(iter(subset))
    seen = {start}
    q = deque([start])
    while q:
        u = q.popleft()
        for w in adj[u]:
            if w in subset and w not in seen:
                seen.add(w)
                q.append(w)
    return len(seen) == len(subset)


def verify_tree_decomp(verts, edges, t_nodes, t_edges, bags, max_width):
    """Check (T1), (T2), (T3), T is a finite nonempty tree, max |B_t| <= max_width + 1."""
    assert len(t_nodes) >= 1
    adj = {t: set() for t in t_nodes}
    seen_e = set()
    for a, b in t_edges:
        assert a in adj and b in adj and a != b
        e = (a, b) if a < b else (b, a)
        assert e not in seen_e
        seen_e.add(e)
        adj[a].add(b)
        adj[b].add(a)
    assert len(seen_e) == len(t_nodes) - 1
    assert is_connected_induced(adj, set(t_nodes))
    assert set(bags.keys()) == set(t_nodes)
    union_b = set()
    for t in t_nodes:
        b = bags[t]
        assert isinstance(b, frozenset)
        assert len(b) <= max_width + 1
        assert b.issubset(verts)
        union_b.update(b)
    # (T1)
    assert union_b == verts
    # (T2)
    bag_list = list(bags.values())
    for e in edges:
        assert any(e.issubset(b) for b in bag_list)
    # (T3)
    for u in verts:
        xu = {t for t in t_nodes if u in bags[t]}
        assert is_connected_induced(adj, xu)


def normalize_tree_decomp(t_nodes, t_edges, bags):
    """Lemma 2 exact construction: returns (new_nodes, parent_map, children_map, new_bags, root)."""
    adj = {t: [] for t in t_nodes}
    for a, b in t_edges:
        adj[a].append(b)
        adj[b].append(a)
    for t in adj:
        adj[t].sort()
    r0 = min(t_nodes)
    # BFS orient T_0 away from r0
    t1_parent = {r0: None}
    t1_order = [r0]
    q = deque([r0])
    while q:
        u = q.popleft()
        for w in adj[u]:
            if w not in t1_parent:
                t1_parent[w] = u
                t1_order.append(w)
                q.append(w)
    # Add fresh root r with empty bag
    nxt = max(t_nodes) + 1
    root = nxt
    nxt += 1
    a_bags = dict(bags)
    a_bags[root] = frozenset()
    t1_parent[r0] = root
    t1_parent[root] = None
    t1_edges = [(t1_parent[q_node], q_node) for q_node in t1_order]

    new_nodes = set(t_nodes) | {root}
    new_bags = dict(a_bags)
    parent = {root: None}
    children = {u: [] for u in new_nodes}

    def sort_key(u):
        if u[0] == 0:
            return (0, u[1])
        return (1, len(u[1]), sorted(u[1]))

    for p, q_node in t1_edges:
        ap = a_bags[p]
        aq = a_bags[q_node]
        rem = sorted(ap - aq, key=sort_key)
        add = sorted(aq - ap, key=sort_key)
        s = len(rem)
        d = len(add)
        if s == 0 and d == 0:
            parent[q_node] = p
            children[p].append(q_node)
            continue
        L = s + d
        path = [p]
        for _ in range(L - 1):
            path.append(nxt)
            new_nodes.add(nxt)
            children[nxt] = []
            nxt += 1
        path.append(q_node)
        cur = set(ap)
        for i in range(1, s + 1):
            cur.remove(rem[i - 1])
            new_bags[path[i]] = frozenset(cur)
        assert new_bags[path[s]] == (ap & aq)
        for j in range(1, d + 1):
            cur.add(add[j - 1])
            new_bags[path[s + j]] = frozenset(cur)
        assert new_bags[q_node] == aq
        for k_idx in range(L):
            u_p = path[k_idx]
            u_c = path[k_idx + 1]
            parent[u_c] = u_p
            children[u_p].append(u_c)

    return new_nodes, parent, children, new_bags, root


def verify_normalized_td(verts, edges, nodes, parent, children, bags, root, max_width):
    t_edges = [(p, c) for c, p in parent.items() if p is not None]
    verify_tree_decomp(verts, edges, nodes, t_edges, bags, max_width)
    assert root in nodes and parent[root] is None
    assert bags[root] == frozenset()
    for p, c in t_edges:
        assert c in children[p]
        bp = bags[p]
        bc = bags[c]
        diff = bp ^ bc
        assert len(diff) <= 1
        if len(diff) == 1:
            assert bp.issubset(bc) or bc.issubset(bp)


# ---------------------------------------------------------------------------
# 4. Random bipartite w-tree generator with exact tree decomposition
# ---------------------------------------------------------------------------

def random_bipartite_w_tree(rng, w, n_vars_target, n_clauses_target):
    """Build a bipartite graph of tw <= w together with a certified width-<=w TD."""
    assert w >= 1
    # Start with a w-clique of initial tagged vertices (no edge-clashes inside bags)
    # Represent vertices by integer ids; color 0 = var, color 1 = clause.
    color = {}
    init_v = max(1, rng.randint(1, w))
    for i in range(w):
        color[i] = 0 if i < init_v else 1
    cliques = [tuple(range(w))]
    # Track which TD bag contains each clique
    # Bag 0 holds initial clique
    bags_raw = {0: frozenset(range(w))}
    clique_bag = {tuple(range(w)): 0}
    t_edges = []
    nxt_v = w
    nxt_b = 1
    adj = {i: set() for i in range(w)}
    for i in range(w):
        for j in range(i + 1, w):
            if color[i] != color[j]:
                adj[i].add(j)
                adj[j].add(i)

    cur_v = sum(1 for c in color.values() if c == 0)
    cur_c = sum(1 for c in color.values() if c == 1)
    while cur_v < n_vars_target or cur_c < n_clauses_target:
        if cur_v >= n_vars_target:
            col = 1
        elif cur_c >= n_clauses_target:
            col = 0
        else:
            col = rng.randint(0, 1)
        cands = rng.sample(cliques, min(len(cliques), 6))
        cl = max(
            cands,
            key=lambda q: (
                sum(1 for u in q if color[u] != col) * 10 + rng.randint(0, 9)
            ),
        )
        u_new = nxt_v
        nxt_v += 1
        color[u_new] = col
        adj[u_new] = set()
        for u in cl:
            if color[u] != col:
                adj[u_new].add(u)
                adj[u].add(u_new)
        new_bag = frozenset(cl) | frozenset((u_new,))
        b_id = nxt_b
        nxt_b += 1
        bags_raw[b_id] = new_bag
        t_edges.append((clique_bag[cl], b_id))
        for sub in itertools.combinations(cl, w - 1):
            nc = tuple(sorted(sub + (u_new,)))
            cliques.append(nc)
            clique_bag[nc] = b_id
        if col == 0:
            cur_v += 1
        else:
            cur_c += 1

    # Optionally drop some edges to diversify clause lengths (still preserves TD!)
    vs = [u for u in range(nxt_v) if color[u] == 0]
    cs = [u for u in range(nxt_v) if color[u] == 1]
    vmap = {u: idx + 1 for idx, u in enumerate(vs)}
    clause_of = {}
    used_clauses = set()
    for cid in cs:
        nbrs = [vmap[v] for v in adj[cid]]
        if not nbrs:
            continue
        # Optionally drop a random subset of literals (keeping >= 1)
        if len(nbrs) > 1 and rng.randint(0, 3) == 0:
            keep = rng.randint(1, len(nbrs))
            nbrs = rng.sample(nbrs, keep)
        # Random signs
        lits = frozenset(v if rng.randint(0, 1) == 0 else -v for v in nbrs)
        if lits not in used_clauses:
            used_clauses.add(lits)
            clause_of[cid] = lits

    F = frozenset(used_clauses)
    if not F:
        return None
    f_vars = formula_vars(F)
    # Restrict raw TD to tagged vertices of B(F)
    node_map = {}
    for v_id in vs:
        if vmap[v_id] in f_vars:
            node_map[v_id] = (0, vmap[v_id])
    for cid, cl_obj in clause_of.items():
        node_map[cid] = (1, cl_obj)
    bags = {
        b_id: frozenset(node_map[u] for u in b if u in node_map)
        for b_id, b in bags_raw.items()
    }
    t_nodes = set(bags.keys())
    return F, t_nodes, t_edges, bags


# ---------------------------------------------------------------------------
# 5. Lemma 1: Exact w-resolution saturation S_0 + independent proof checker
# ---------------------------------------------------------------------------

def verify_w_res_dag(F, target, derivs, w, check_unfolded_tree=True):
    """Independently verify a w-resolution derivation DAG of `target` from `F`."""
    assert target in derivs
    assert is_valid_clause(target)
    visiting = set()
    verified = set()
    tree_sizes = {}
    steps = 0

    def dfs(c):
        nonlocal steps
        if c in verified:
            return
        assert c not in visiting, "Cycle in resolution DAG!"
        assert is_valid_clause(c)
        visiting.add(c)
        just = derivs[c]
        if just[0] == "ax":
            assert c in F, f"Axiom {c} not in F"
            tree_sizes[c] = 1
        elif just[0] == "res":
            _, c1, c2, piv = just
            dfs(c1)
            dfs(c2)
            assert min(len(c1), len(c2)) <= w, (
                f"Width violation: |{c1}|={len(c1)}, |{c2}|={len(c2)}, w={w}"
            )
            res = resolve(c1, c2)
            assert res is not None, f"Not resolvable: {c1} and {c2}"
            r, x = res
            assert x == piv and r == c, f"Bad resolvent: got {r} (piv {x}), expected {c}"
            tree_sizes[c] = 1 + tree_sizes[c1] + tree_sizes[c2]
            steps += 1
        else:
            raise AssertionError(f"Unknown justification {just}")
        visiting.remove(c)
        verified.add(c)

    dfs(target)

    # Also literally unfold into a full binary tree and verify directly when compact
    if check_unfolded_tree and tree_sizes[target] <= 4000:
        def unfold(c):
            just = derivs[c]
            if just[0] == "ax":
                return (c, None, None)
            _, c1, c2, _ = just
            return (c, unfold(c1), unfold(c2))

        def check_tree(node):
            lbl, left, right = node
            assert is_valid_clause(lbl)
            if left is None and right is None:
                assert lbl in F
                return lbl
            assert left is not None and right is not None
            cl = check_tree(left)
            cr = check_tree(right)
            assert len(cl) <= w or len(cr) <= w
            clash = cl & neg_set(cr)
            assert len(clash) == 1
            x = next(iter(clash))
            assert lbl == (cl | cr) - frozenset((x, -x))
            return lbl

        root_lbl = check_tree(unfold(target))
        assert root_lbl == target
        STATS["unfolded_trees"] += 1

    return steps


def is_subsumed_by(c, short_set):
    lc = len(c)
    if frozenset() in short_set:
        return True
    for d in short_set:
        if len(d) <= lc and d.issubset(c):
            return True
    return False


def saturate_S0(F, w, keep_subsumption=True):
    """Compute restricted closure S_0 <= CL_{<= w} under (S1)-(S3) (up to subsumption).

    Returns (S_min, derivs) where S_min is the set of minimal clauses in S_0
    (or exact S_0 if keep_subsumption=False), and derivs gives exact w-resolution
    derivations from F for every clause ever added to S_min.
    """
    S = set()
    derivs = {}

    def record(c, just):
        if c not in derivs:
            derivs[c] = just

    def add_short(c, just):
        assert len(c) <= w
        if c in S:
            return False
        if keep_subsumption:
            if is_subsumed_by(c, S):
                return False
            to_rem = [d for d in S if c.issubset(d)]
            for d in to_rem:
                S.remove(d)
        record(c, just)
        S.add(c)
        return True

    # (S1)
    for c in F:
        if len(c) <= w:
            add_short(c, ("ax",))
    if frozenset() in S:
        return S, derivs

    long_clauses = [sorted(c) for c in F if len(c) > w]
    long_clauses.sort(key=len)

    while True:
        changed = False
        # Build literal index for S
        lit_idx = {}
        for d in S:
            for x in d:
                lit_idx.setdefault(x, []).append(d)

        # (S2): short-short resolution with |R| <= w
        s_list = list(S)
        s2_new = []
        for i in range(len(s_list)):
            d0 = s_list[i]
            for x in d0:
                if x < 0:
                    continue
                for d1 in lit_idx.get(-x, ()):
                    res = resolve(d0, d1)
                    if res is not None:
                        r, piv = res
                        if len(r) <= w:
                            s2_new.append((r, ("res", d0, d1, piv)))
        for r, just in s2_new:
            if add_short(r, just):
                STATS["s2"] += 1
                changed = True
                if frozenset() in S:
                    return S, derivs
        if changed:
            continue

        # (S3): axiom clause C (|C| > w) resolved against D_x in S (using backtracking)
        for c_lits in long_clauses:
            c_set = frozenset(c_lits)
            nc_set = neg_set(c_set)
            # For each x in C, precompute candidate D in S with -x in D and (D - {-x}) disjoint from -C
            cands = {}
            for x in c_lits:
                lst = []
                for d in lit_idx.get(-x, ()):
                    rest = d - frozenset((-x,))
                    if rest.isdisjoint(nc_set):
                        lst.append((d, rest))
                lst.sort(key=lambda p: len(p[1]))
                cands[x] = lst
            # Order literals by fewest elimination candidates first
            ordered = sorted(c_lits, key=lambda x: (len(cands[x]), x))
            k = len(ordered)
            # Suffix count of literals with 0 candidates (must all enter E)
            forced_after = [0] * (k + 1)
            for idx in range(k - 1, -1, -1):
                forced_after[idx] = forced_after[idx + 1] + (
                    1 if not cands[ordered[idx]] else 0
                )
            if forced_after[0] > w:
                continue

            found_r = []

            def backtrack(idx, cur_u, elim_lits, chosen):
                if len(cur_u) > w:
                    return
                if keep_subsumption and is_subsumed_by(cur_u, S):
                    return
                if idx == k:
                    if not (keep_subsumption and is_subsumed_by(cur_u, S)):
                        found_r.append((cur_u, list(chosen)))
                    return
                x = ordered[idx]
                # Count forced remaining literals not yet in cur_u (cheap bound)
                if len(cur_u) + forced_after[idx] > w:
                    # Refine: only count those not already in cur_u
                    rem_forced = 0
                    for j in range(idx, k):
                        yj = ordered[j]
                        if not cands[yj] and yj not in cur_u:
                            rem_forced += 1
                    if len(cur_u) + rem_forced > w:
                        return
                # If x is already in cur_u (forced by an earlier D_y), x must stay in E
                if x in cur_u:
                    backtrack(idx + 1, cur_u, elim_lits, chosen)
                    return
                # Option B: eliminate x via some D in cands[x]
                for d, rest in cands[x]:
                    if not rest.isdisjoint(elim_lits):
                        continue
                    # Check rest is complement-free with cur_u
                    if not rest.isdisjoint(neg_set(cur_u)):
                        continue
                    nu = cur_u | rest
                    if len(nu) <= w:
                        chosen.append((x, d))
                        backtrack(idx + 1, nu, elim_lits | frozenset((x,)), chosen)
                        chosen.pop()
                # Option A: keep x in E
                if len(cur_u) + 1 <= w:
                    backtrack(idx + 1, cur_u | frozenset((x,)), elim_lits, chosen)

            backtrack(0, frozenset(), frozenset(), [])
            for r_clause, chosen in found_r:
                # Build exact resolution chain R_0 = C, R_i = R_{i-1} <> D_{x_i}
                record(c_set, ("ax",))
                cur_c = c_set
                for x, d in chosen:
                    res = resolve(cur_c, d)
                    assert res is not None
                    nxt_c, piv = res
                    assert piv == x
                    record(nxt_c, ("res", cur_c, d, piv))
                    cur_c = nxt_c
                assert cur_c == r_clause
                if add_short(r_clause, derivs[r_clause]):
                    STATS["s3"] += 1
                    changed = True
                    if frozenset() in S:
                        return S, derivs
            if changed:
                break

        if not changed:
            return S, derivs


def saturate_S0_bruteforce(F, w):
    """Exact unoptimized (S1)-(S3) closure iterating over ALL E in CL_{<= w}."""
    vs = sorted(formula_vars(F))
    all_E = [frozenset()]
    for r in range(1, w + 1):
        for comb in itertools.combinations(vs, r):
            for signs in itertools.product((1, -1), repeat=r):
                all_E.append(frozenset(s * v for s, v in zip(signs, comb)))
    S = {c for c in F if len(c) <= w}
    while True:
        added = set()
        for d0 in S:
            for d1 in S:
                res = resolve(d0, d1)
                if res is not None and len(res[0]) <= w and res[0] not in S:
                    added.add(res[0])
        for c in F:
            for E in all_E:
                if not c.isdisjoint(neg_set(E)):
                    continue
                c_prime = c - E
                witnesses = {}
                ok = True
                for x in c_prime:
                    found = [d for d in S if -x in d and (d - frozenset((-x,))).issubset(E)]
                    if not found:
                        ok = False
                        break
                    witnesses[x] = found
                if ok:
                    if not c_prime:
                        if c not in S:
                            added.add(c)
                    else:
                        # Include all combinations of witnesses (here check one/several;
                        # full cartesian product for small F)
                        for choice in itertools.product(*(witnesses[x] for x in c_prime)):
                            r = set(c & E)
                            for x, d in zip(c_prime, choice):
                                r.update(d - frozenset((-x,)))
                            rf = frozenset(r)
                            if rf not in S:
                                added.add(rf)
        if not added:
            return S
        S |= added


# ---------------------------------------------------------------------------
# 6. Lemma 3: Exact top-down (ell_t, phi_t) witness construction & gluing
# ---------------------------------------------------------------------------

def lemma3_construct_model(F, S, nodes, parent, children, bags, root, w):
    """Execute Lemma 3 top-down, verifying (I1)-(I4), (A1)-(A2), and global gluing."""
    assert frozenset() not in S

    def avoids_S(phi):
        E = falsified_clause(phi)
        return not any(d.issubset(E) for d in S)

    def check_inv(t, ell_t, phi_t):
        vt = {u[1] for u in bags[t] if u[0] == 0}
        ct = {u[1] for u in bags[t] if u[0] == 1}
        assert set(ell_t.keys()) == ct
        # (I1)
        for c, x in ell_t.items():
            assert x in c
        # (I2)
        assert set(phi_t.keys()) == (vt | {lit_var(x) for x in ell_t.values()})
        # (I3)
        for c, x in ell_t.items():
            assert eval_lit(phi_t, x) == 1
        # (I4)
        assert avoids_S(phi_t)

    ell = {root: {}}
    phi = {root: {}}
    check_inv(root, ell[root], phi[root])

    # BFS top-down
    q = deque([root])
    while q:
        t = q.popleft()
        bt = bags[t]
        for tp in children[t]:
            btp = bags[tp]
            if btp == bt:
                # Copy
                STATS["copy"] += 1
                ell_tp = dict(ell[t])
                phi_tp = dict(phi[t])
            elif btp.issubset(bt) and len(bt - btp) == 1:
                # Forget
                STATS["forget"] += 1
                ctp = {u[1] for u in btp if u[0] == 1}
                vtp = {u[1] for u in btp if u[0] == 0}
                ell_tp = {c: ell[t][c] for c in ctp}
                utp = vtp | {lit_var(x) for x in ell_tp.values()}
                assert utp.issubset(set(phi[t].keys()))
                phi_tp = {v: phi[t][v] for v in utp}
            else:
                # Introduce
                assert bt.issubset(btp) and len(btp - bt) == 1
                assert len(bt) <= w
                assert len(phi[t]) <= w
                u = next(iter(btp - bt))
                if u[0] == 0:
                    # Introduce variable
                    v = u[1]
                    ell_tp = dict(ell[t])
                    if v in phi[t]:
                        STATS["3a"] += 1
                        phi_tp = dict(phi[t])
                    else:
                        STATS["3b"] += 1
                        chosen_phi = None
                        for eps in (0, 1):
                            cand = dict(phi[t])
                            cand[v] = eps
                            if avoids_S(cand):
                                chosen_phi = cand
                                break
                        assert chosen_phi is not None, "Lemma 3 Subcase 3b failed!"
                        phi_tp = chosen_phi
                else:
                    # Introduce clause
                    c = u[1]
                    E_t = falsified_clause(phi[t])
                    nE_t = neg_set(E_t)
                    sat_lits = c & nE_t
                    if sat_lits:
                        STATS["4a"] += 1
                        x = min(sat_lits)
                        ell_tp = dict(ell[t])
                        ell_tp[c] = x
                        phi_tp = dict(phi[t])
                    else:
                        STATS["4b"] += 1
                        c_prime = sorted(c - E_t)
                        chosen = None
                        for x in c_prime:
                            assert lit_var(x) not in phi[t]
                            cand = dict(phi[t])
                            cand[lit_var(x)] = 1 if x > 0 else 0
                            if avoids_S(cand):
                                chosen = (x, cand)
                                break
                        assert chosen is not None, "Lemma 3 Subcase 4b failed!"
                        ell_tp = dict(ell[t])
                        ell_tp[c] = chosen[0]
                        phi_tp = chosen[1]

            ell[tp] = ell_tp
            phi[tp] = phi_tp
            check_inv(tp, ell_tp, phi_tp)
            # (A1)
            for c in set(ell[t].keys()) & set(ell_tp.keys()):
                assert ell_tp[c] == ell[t][c]
            # (A2)
            for v in set(phi[t].keys()) & set(phi_tp.keys()):
                assert phi_tp[v] == phi[t][v]
            q.append(tp)

    # Undirected adjacency of T
    adj = {t: set() for t in nodes}
    for tp, p in parent.items():
        if p is not None:
            adj[p].add(tp)
            adj[tp].add(p)

    # Global ell(C)
    ell_glob = {}
    X_C_map = {}
    for c in F:
        xc = {t for t in nodes if (1, c) in bags[t]}
        assert is_connected_induced(adj, xc)
        vals = {ell[t][c] for t in xc}
        assert len(vals) == 1
        ell_glob[c] = next(iter(vals))
        X_C_map[c] = xc

    # Global Phi(v)
    Phi = {}
    for v in formula_vars(F):
        xv = {t for t in nodes if (0, v) in bags[t]}
        cv = {c for c in F if lit_var(ell_glob[c]) == v}
        tv = {t for t in nodes if v in phi[t]}
        expected_tv = set(xv)
        for c in cv:
            assert xv & X_C_map[c]
            expected_tv |= X_C_map[c]
        assert tv == expected_tv
        assert is_connected_induced(adj, tv)
        vals = {phi[t][v] for t in tv}
        assert len(vals) == 1
        Phi[v] = next(iter(vals))

    assert apply_pass(Phi, F) == frozenset()
    return Phi


# ---------------------------------------------------------------------------
# 7. Test suites
# ---------------------------------------------------------------------------

def test_lemma1_bruteforce(rng):
    """Cross-check saturate_S0 (with & without subsumption) vs brute-force on small CNFs."""
    checked = 0
    for w in (0, 1, 2):
        for _ in range(30):
            n = rng.randint(1, 4 if w <= 1 else 4)
            m = rng.randint(1, 8)
            F = set()
            for _m in range(m):
                k = rng.randint(0 if w == 0 else 1, n)
                vs = rng.sample(range(1, n + 1), k)
                F.add(frozenset(v if rng.randint(0, 1) == 0 else -v for v in vs))
            F = frozenset(F)
            S_min, derivs = saturate_S0(F, w, keep_subsumption=True)
            S_full, _ = saturate_S0(F, w, keep_subsumption=False)
            S_bf = saturate_S0_bruteforce(F, w)
            # Same upward closure in CL_{<= w}; and S_full == S_bf when bot not reached early
            for d in S_min:
                assert any(b.issubset(d) for b in S_bf)
                verify_w_res_dag(F, d, derivs, w)
            for b in S_bf:
                assert any(d.issubset(b) for d in S_min)
            assert (frozenset() in S_min) == (frozenset() in S_bf) == (frozenset() in S_full)
            if frozenset() not in S_bf:
                assert S_full == S_bf
            checked += 1
    return checked


def check_instance(F, t_nodes, t_edges, bags, w):
    """Run full pipeline on (F, TD, w): Lemma 2 -> S_0 -> Lemma 1 (UNSAT) or Lemma 3 (SAT)."""
    for c in F:
        assert is_valid_clause(c)
    verts, edges, _ = incidence_graph(F)
    verify_tree_decomp(verts, edges, t_nodes, t_edges, bags, w)
    nodes, parent, children, nbags, root = normalize_tree_decomp(t_nodes, t_edges, bags)
    verify_normalized_td(verts, edges, nodes, parent, children, nbags, root, w)

    S, derivs = saturate_S0(F, w, keep_subsumption=True)
    if frozenset() in S:
        steps = verify_w_res_dag(F, frozenset(), derivs, w)
        assert dpll_sat(F) is None
        assert min(len(c) for c in F) <= w
        return "UNSAT", steps
    else:
        Phi = lemma3_construct_model(F, S, nodes, parent, children, nbags, root, w)
        verify_model(F, Phi)
        return "SAT", len(S)


def test_benchmarks():
    # F = top (Case 1)
    F_top = frozenset()
    assert apply_pass({}, F_top) == frozenset()
    verts, edges, _ = incidence_graph(F_top)
    assert verts == frozenset() and edges == frozenset()

    # F = {bot} (w = 0)
    F_bot = frozenset([frozenset()])
    st, _ = check_instance(F_bot, {0}, [], {0: frozenset([(1, frozenset())])}, 0)
    assert st == "UNSAT"

    # F = {{1}, {-1}} (w = 1)
    c1, c2 = frozenset([1]), frozenset([-1])
    st, _ = check_instance(
        frozenset([c1, c2]),
        {0, 1},
        [(0, 1)],
        {0: frozenset([(0, 1), (1, c1)]), 1: frozenset([(0, 1), (1, c2)])},
        1,
    )
    assert st == "UNSAT"

    # exp:tw (main.tex L3316-3319): {{1,3},{-1,3},{2,-3},{-2,-3}}
    e1, e2, e3, e4 = (
        frozenset([1, 3]),
        frozenset([-1, 3]),
        frozenset([2, -3]),
        frozenset([-2, -3]),
    )
    F_exp = frozenset([e1, e2, e3, e4])
    bags_exp = {
        0: frozenset([(0, 1), (0, 3), (1, e1)]),
        1: frozenset([(0, 1), (0, 3), (1, e2)]),
        2: frozenset([(0, 2), (0, 3), (1, e3)]),
        3: frozenset([(0, 2), (0, 3), (1, e4)]),
    }
    st, _ = check_instance(F_exp, {0, 1, 2, 3}, [(0, 1), (1, 2), (2, 3)], bags_exp, 2)
    assert st == "UNSAT"
    # Verify C_4 subgraph (0,1)-(1,e1)-(0,3)-(1,e2)-(0,1) => tw*(F_exp) >= 2
    _, edges_exp, _ = incidence_graph(F_exp)
    c4 = [(0, 1), (1, e1), (0, 3), (1, e2)]
    for i in range(4):
        assert frozenset((c4[i], c4[(i + 1) % 4])) in edges_exp
    # Verify min |C| == 2 => awid(F_exp) >= 2, hence awid == tw* == 2
    assert min(len(c) for c in F_exp) == 2

    # Sharpness: A_w for w = 1..4 (awid == tw* == w)
    for w in range(1, 5):
        Aw = frozenset(
            frozenset(s * v for s, v in zip(signs, range(1, w + 1)))
            for signs in itertools.product((1, -1), repeat=w)
        )
        assert len(Aw) == (1 << w)
        assert min(len(c) for c in Aw) == w
        v_nodes = frozenset((0, v) for v in range(1, w + 1))
        t_nodes = {0}
        t_edges = []
        bags = {0: v_nodes}
        for idx, c in enumerate(sorted(Aw, key=sorted), start=1):
            t_nodes.add(idx)
            t_edges.append((0, idx))
            bags[idx] = v_nodes | frozenset([(1, c)])
        st, _ = check_instance(Aw, t_nodes, t_edges, bags, w)
        assert st == "UNSAT"

    # T_3 from main.tex exp:twoxorts (L3126-3156):
    # Variables: 1=v1, 2=v2, 3=v3, 4=y2, 5=y2' (5 vars, 12 clauses, len 2 and 3)
    # XOR equations: v1+v2+y2=0, v1+v2+y2'=0, y2+v3=0, y2'+v3=1
    def xor_clauses(vs, rhs):
        out = []
        for signs in itertools.product((1, -1), repeat=len(vs)):
            # Clause falsified iff all lits 0, i.e., val(v)=0 when sign=+1, 1 when -1
            parity = sum(1 for s in signs if s == -1) % 2
            if parity != rhs:
                out.append(frozenset(s * v for s, v in zip(signs, vs)))
        return out

    T3_list = (
        xor_clauses([1, 2, 4], 0)
        + xor_clauses([1, 2, 5], 0)
        + xor_clauses([4, 3], 0)
        + xor_clauses([5, 3], 1)
    )
    T3 = frozenset(T3_list)
    assert len(T3) == 12 and len(formula_vars(T3)) == 5
    # Verify primal tree decomposition has bags {1,2,4}, {1,2,5}, {3,4,5}?
    # Better: explicit incidence TD of width 3 (bags of size <= 4):
    # Path spine: {1,2,4,5} -- {4,5,3}, attach each clause to a bag containing its vars!
    bags_t3 = {
        0: frozenset([(0, 1), (0, 2), (0, 4)]),
        1: frozenset([(0, 1), (0, 2), (0, 4), (0, 5)]),
        2: frozenset([(0, 1), (0, 2), (0, 5)]),
        3: frozenset([(0, 3), (0, 4), (0, 5)]),
    }
    edges_t3 = [(0, 1), (1, 2), (1, 3)]
    nxt = 4
    for c in T3_list:
        cv = frozenset((0, v) for v in clause_vars(c))
        if cv.issubset(bags_t3[0]):
            bags_t3[nxt] = bags_t3[0] | frozenset([(1, c)])
            edges_t3.append((0, nxt))
        elif cv.issubset(bags_t3[2]):
            bags_t3[nxt] = bags_t3[2] | frozenset([(1, c)])
            edges_t3.append((2, nxt))
        else:
            assert cv.issubset(bags_t3[3])
            bags_t3[nxt] = bags_t3[3] | frozenset([(1, c)])
            edges_t3.append((3, nxt))
        nxt += 1
    st, _ = check_instance(T3, set(bags_t3.keys()), edges_t3, bags_t3, 3)
    assert st == "UNSAT"
    # Confirm restricted 2-resolution S_0 fails on T3 (matching awid(T3) == 3, thm:2xor)
    S2_t3, _ = saturate_S0(T3, 2, keep_subsumption=True)
    assert frozenset() not in S2_t3

    # Long-clause UNSAT formula with tw* = 2 (clause length 6 > w = 2)
    c_l6 = frozenset([-1, -2, 3, 4, 5, 6])
    F_long = frozenset([
        frozenset([1, 2]),
        frozenset([-1, 2]),
        frozenset([1, -2]),
        c_l6,
        frozenset([-2, -3]),
        frozenset([-4]),
        frozenset([-1, -5]),
        frozenset([-6]),
    ])
    bags_l = {
        0: frozenset([(0, 1), (0, 2), (1, c_l6)]),
        1: frozenset([(0, 2), (1, c_l6), (0, 3)]),
        2: frozenset([(0, 2), (0, 3), (1, frozenset([-2, -3]))]),
        3: frozenset([(1, c_l6), (0, 4), (1, frozenset([-4]))]),
        4: frozenset([(0, 1), (1, c_l6), (0, 5)]),
        5: frozenset([(0, 1), (0, 5), (1, frozenset([-1, -5]))]),
        6: frozenset([(1, c_l6), (0, 6), (1, frozenset([-6]))]),
        7: frozenset([(0, 1), (0, 2), (1, frozenset([1, 2]))]),
        8: frozenset([(0, 1), (0, 2), (1, frozenset([-1, 2]))]),
        9: frozenset([(0, 1), (0, 2), (1, frozenset([1, -2]))]),
    }
    edges_l = [(0, 1), (1, 2), (0, 3), (0, 4), (4, 5), (0, 6), (0, 7), (0, 8), (0, 9)]
    st, _ = check_instance(F_long, set(bags_l.keys()), edges_l, bags_l, 2)
    assert st == "UNSAT"

    # Disconnected UNSAT and SAT formulas with deliberate copy edge (s = d = 0)
    ca, cb = frozenset([1, 2]), frozenset([-1, 2])
    cc, cd = frozenset([3]), frozenset([-3])
    F_disc = frozenset([ca, cb, cc, cd])
    bags_d = {
        0: frozenset([(0, 1), (0, 2), (1, ca)]),
        1: frozenset([(0, 1), (0, 2), (1, ca)]),  # deliberate copy edge
        2: frozenset([(0, 1), (0, 2), (1, cb)]),
        3: frozenset([(0, 3), (1, cc), (1, cd)]),  # disjoint from bag 2
    }
    st, _ = check_instance(F_disc, {0, 1, 2, 3}, [(0, 1), (1, 2), (2, 3)], bags_d, 2)
    assert st == "UNSAT"

    F_disc_sat = frozenset([ca, cb, cc])
    bags_ds = {
        0: frozenset([(0, 1), (0, 2), (1, ca)]),
        1: frozenset([(0, 1), (0, 2), (1, ca)]),  # exercises Lemma 3 Copy
        2: frozenset([(0, 1), (0, 2), (1, cb)]),
        3: frozenset([(0, 3), (1, cc)]),
    }
    st, _ = check_instance(F_disc_sat, {0, 1, 2, 3}, [(0, 1), (1, 2), (2, 3)], bags_ds, 2)
    assert st == "SAT"


def test_random_w_trees(rng):
    specs = [
        (1, 80, (2, 8), (2, 10)),
        (2, 100, (2, 8), (3, 14)),
        (3, 60, (3, 7), (4, 15)),
        (4, 20, (4, 6), (5, 16)),
    ]
    counts = {}
    hard_non_up_long = 0
    for w, trials, v_rng, c_rng in specs:
        sat_cnt = 0
        unsat_cnt = 0
        for _ in range(trials):
            nv = rng.randint(v_rng[0], v_rng[1])
            nc = rng.randint(c_rng[0], c_rng[1])
            inst = random_bipartite_w_tree(rng, w, nv, nc)
            if inst is None:
                continue
            F, t_nodes, t_edges, bags = inst
            st, _ = check_instance(F, t_nodes, t_edges, bags, w)
            if st == "SAT":
                sat_cnt += 1
            else:
                unsat_cnt += 1
                if min(len(c) for c in F) >= 2 and max(len(c) for c in F) >= w + 1:
                    hard_non_up_long += 1
        counts[w] = (sat_cnt, unsat_cnt)
    return counts, hard_non_up_long


def test_hard_non_up_long_muses(rng):
    """Specifically hunt non-UP UNSAT formulas with max_len > w and verify S_0 refutes them."""
    found = {2: 0, 3: 0}
    for w in (2, 3):
        attempts = 0
        while found[w] < (12 if w == 2 else 6) and attempts < 2000:
            attempts += 1
            inst = random_bipartite_w_tree(rng, w, 4 if w == 2 else 5, 10 if w == 2 else 14)
            if inst is None:
                continue
            F, t_nodes, t_edges, bags = inst
            if min(len(c) for c in F) < 2 or max(len(c) for c in F) < w + 1:
                continue
            if dpll_sat(F) is not None:
                continue
            # Also verify no (w-1)-res? Not required for every instance, just ensure UP (1-res) fails!
            S1, _ = saturate_S0(F, 1, keep_subsumption=True)
            if frozenset() in S1:
                continue
            st, _ = check_instance(F, t_nodes, t_edges, bags, w)
            assert st == "UNSAT"
            found[w] += 1
    return found


def test_case3_sat_restrictions(rng):
    """Exhaustively check Case 3 (all 3^n partial assignments) on satisfiable CNFs."""
    total_unsat_res = 0
    total_collapses = 0
    formulas_tested = 0
    # Deterministic instances including clause-collapsing and pure literals
    c_a, c_b, c_c = frozenset([1, 2]), frozenset([1, -2, 3]), frozenset([-1, 2])
    d1, d2, d3 = frozenset([1, 2]), frozenset([1, 3]), frozenset([-1, 2, 4])
    fixed = [
        # F = {{1}}
        (frozenset([frozenset([1])]), {0}, [], {0: frozenset([(0, 1), (1, frozenset([1]))])}, 1),
        # Pure literal 3 and unit/binary interactions
        (
            frozenset([c_a, c_b, c_c]),
            {0, 1, 2, 3, 4},
            [(0, 1), (0, 2), (2, 3), (0, 4)],
            {
                0: frozenset([(0, 1), (0, 2)]),
                1: frozenset([(0, 1), (0, 2), (1, c_a)]),
                2: frozenset([(0, 1), (0, 2), (1, c_b)]),
                3: frozenset([(1, c_b), (0, 3)]),
                4: frozenset([(0, 1), (0, 2), (1, c_c)]),
            },
            2,
        ),
        # Clause-collapsing: {1, 2} and {1, 3} both collapse to {1} under 2->0, 3->0
        (
            frozenset([d1, d2, d3]),
            {0, 1, 2, 3, 4},
            [(0, 1), (0, 2), (0, 3), (3, 4)],
            {
                0: frozenset([(0, 1), (0, 2)]),
                1: frozenset([(0, 1), (0, 2), (1, d1)]),
                2: frozenset([(0, 1), (0, 3), (1, d2)]),
                3: frozenset([(0, 1), (0, 2), (1, d3)]),
                4: frozenset([(1, d3), (0, 4)]),
            },
            2,
        ),
    ]

    # Add 27 random satisfiable CNFs across w = 1, 2, 3 with n <= 5
    pool = list(fixed)
    for w in (1, 2, 3):
        got = 0
        while got < 9:
            inst = random_bipartite_w_tree(rng, w, rng.randint(2, 5), rng.randint(2, 8))
            if inst is None:
                continue
            F, tn, te, bg = inst
            if len(formula_vars(F)) > 5:
                continue
            if dpll_sat(F) is None:
                continue
            pool.append((F, tn, te, bg, w))
            got += 1

    for F, t_nodes, t_edges, bags, w in pool:
        verts, edges, _ = incidence_graph(F)
        verify_tree_decomp(verts, edges, t_nodes, t_edges, bags, w)
        vs = sorted(formula_vars(F))
        formulas_tested += 1
        found_any_unsat = False
        for vals in itertools.product((None, 0, 1), repeat=len(vs)):
            phi = {v: val for v, val in zip(vs, vals) if val is not None}
            Fp = apply_pass(phi, F)
            if dpll_sat(Fp) is not None:
                continue
            found_any_unsat = True
            total_unsat_res += 1
            E = falsified_clause(phi)
            nE = neg_set(E)
            surv = [c for c in F if c.isdisjoint(nE)]
            if len(Fp) < len(surv):
                total_collapses += 1
            # Build injective representative map iota: Fp -> F
            iota = {}
            for cp in Fp:
                reps = [c for c in surv if (c - E) == cp]
                assert reps
                iota[cp] = min(reps, key=lambda c: (len(c), sorted(c)))
            assert len(set(iota.values())) == len(Fp)
            # Check induced-subgraph isomorphism f: B(Fp) -> B(F)[W]
            vp, ep, _ = incidence_graph(Fp)
            f_map = {}
            for u in vp:
                if u[0] == 0:
                    assert u[1] in formula_vars(F) and u[1] not in phi
                    f_map[u] = (0, u[1])
                else:
                    f_map[u] = (1, iota[u[1]])
            W = frozenset(f_map.values())
            assert len(W) == len(vp)
            inv_f = {img: src for src, img in f_map.items()}
            for u1 in vp:
                for u2 in vp:
                    if u1 == u2:
                        continue
                    assert (frozenset((u1, u2)) in ep) == (
                        frozenset((f_map[u1], f_map[u2])) in edges
                    )
            # Restricted TD
            bags_p = {t: frozenset(inv_f[z] for z in bags[t] if z in W) for t in t_nodes}
            verify_tree_decomp(vp, ep, t_nodes, t_edges, bags_p, w)
            # Verify w-resolution refutation
            S, derivs = saturate_S0(Fp, w, keep_subsumption=True)
            assert frozenset() in S
            verify_w_res_dag(Fp, frozenset(), derivs, w)
        assert found_any_unsat
    return formulas_tested, total_unsat_res, total_collapses


def main():
    check_ast_purity(__file__)
    rng = random.Random(20261217)

    bf_cnt = test_lemma1_bruteforce(rng)
    test_benchmarks()
    counts, non_up_rand = test_random_w_trees(rng)
    hard_found = test_hard_non_up_long_muses(rng)
    ft, ur, col = test_case3_sat_restrictions(rng)

    for key, val in STATS.items():
        assert val > 0, f"Uncovered proof branch: {key}"

    print("AST purity: OK (0 float, 0 ast.Div)")
    print(f"Lemma 1 brute-force cross-check: {bf_cnt} small CNFs matched")
    print("Benchmarks (top, bot, unit, exp:tw, A_1..A_4, T_3, long-clause tw*=2, disconnected): OK")
    print(f"Random bipartite w-trees (SAT, UNSAT): {counts} (non-UP/long: {non_up_rand})")
    print(f"Targeted non-UP long-clause UNSAT instances: {hard_found}")
    print(f"Case 3 exhaustive restrictions: {ft} SAT CNFs, {ur} UNSAT restrictions ({col} with clause collapse)")
    print(f"Branch coverage: {STATS}")
    print("PASS")


if __name__ == "__main__":
    main()
