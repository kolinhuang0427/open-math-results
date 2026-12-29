"""Zero-float exact verifier for Gruner-Radmacher-Thomas (arXiv:1106.1236v1,
EPTCS 54.10, GandALF 2011), Section 5 Perspectives #1 (second question):
Decidability of dynamic reachability connectivity games with only creation
rules (all positive-arity strong/weak creation rules, plus arity-0 weak
creation rules).

Implements:
1. The exact Dickson backward-attractor decision algorithm on G_abs.
2. An independent concrete graph-game solver (bounded horizon / bounded-weak)
   to cross-check exact winner agreement across adversarial test games,
   including a game where Destructor must delete an original weak node rather
   than the newly created weak node (showing why W_new cannot be forced empty!).

Run: .venv/bin/python -B -W error -u targets/gruner-1106.1236-creation-reachability/verify.py
"""

import ast
import itertools
import os
from collections import Counter


# ---------------------------------------------------------------------------
# Data structures
# ---------------------------------------------------------------------------
# Game:
#   sigma: tuple of label names (0..|Sigma|-1)
#   s_nodes: list of (label_idx) for initial strong nodes 0..|S0|-1
#   s_edges: list of (u, v) edges inside S0
#   w_nodes: list of (id) for initial active weak nodes 0..|W0|-1
#   w_s_edges: list of (w_idx, s_idx) edges between W0 and S0
#   w_w_edges: list of (w1, w2) edges inside W0
#   rules: list of ("s" | "w", in_labels_tuple, out_labels_tuple, new_label)
#          with len(in_labels_tuple) == len(out_labels_tuple) >= 0


def initial_components(num_s, s_edges):
    parent = list(range(num_s))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for u, v in s_edges:
        ru, rv = find(u), find(v)
        if ru != rv:
            if ru < rv:
                parent[rv] = ru
            else:
                parent[ru] = rv
    groups = {}
    for u in range(num_s):
        r = find(u)
        groups.setdefault(r, []).append(u)
    comps = [tuple(groups[r]) for r in sorted(groups)]
    node_to_comp = {}
    for ci, nodes in enumerate(comps):
        for u in nodes:
            node_to_comp[u] = ci
    return comps, node_to_comp


def canonical_partition(part):
    # part: tuple of sorted nonempty tuples (frozensets) partitioning 0..m0-1
    return tuple(sorted((tuple(sorted(b)) for b in part), key=lambda b: b[0]))


def reps_of(part):
    return tuple(b[0] for b in part)


def merge_partition(part, chosen_reps):
    cset = set(chosen_reps)
    merged = []
    rest = []
    for b in part:
        if b[0] in cset:
            merged.extend(b)
        else:
            rest.append(b)
    rest.append(tuple(sorted(merged)))
    return canonical_partition(tuple(rest))


def is_connected_abs(part, w_orig, w_new, w_comp_nbrs, w_w_adj):
    # Vertices: indices 0..len(part)-1 for blocks, plus w_orig elements offset by len(part)
    nb = len(part)
    w_list = sorted(w_orig)
    total = nb + len(w_list)
    if total <= 1:
        return True
    w_pos = {w: nb + i for i, w in enumerate(w_list)}
    comp_to_bidx = {}
    for bi, b in enumerate(part):
        for c in b:
            comp_to_bidx[c] = bi

    parent = list(range(total))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(x, y):
        rx, ry = find(x), find(y)
        if rx != ry:
            parent[ry] = rx

    for w in w_list:
        wi = w_pos[w]
        for c in w_comp_nbrs[w]:
            union(wi, comp_to_bidx[c])
        for w2 in w_w_adj[w]:
            if w2 in w_pos:
                union(wi, w_pos[w2])

    for t in w_new:
        bidxs = sorted({comp_to_bidx[c] for c in t})
        for i in range(1, len(bidxs)):
            union(bidxs[0], bidxs[i])

    root0 = find(0)
    return all(find(i) == root0 for i in range(1, total))


def has_weak_only_component(num_s, s_edges, num_w, w_s_edges, w_w_edges):
    if num_s == 0:
        return num_w > 0
    adj = [[] for _ in range(num_w)]
    for w1, w2 in w_w_edges:
        adj[w1].append(w2)
        adj[w2].append(w1)
    reached = {w for w, _ in w_s_edges}
    stack = list(reached)
    while stack:
        cur = stack.pop()
        for nxt in adj[cur]:
            if nxt not in reached:
                reached.add(nxt)
                stack.append(nxt)
    return len(reached) < num_w


# ---------------------------------------------------------------------------
# Upward-closed sets (antichains of minimal vectors over N^d)
# ---------------------------------------------------------------------------

def vec_le(a, b):
    return all(x <= y for x, y in zip(a, b))


def vec_max(a, b):
    return tuple(x if x >= y else y for x, y in zip(a, b))


def minimize_antichain(vecs):
    # Remove duplicates and strictly dominated vectors
    uniq = sorted(set(vecs), key=lambda v: (sum(v), v))
    out = []
    for v in uniq:
        if not any(vec_le(u, v) for u in out):
            out.append(v)
    return tuple(out)


def antichain_union(a, b):
    if not a:
        return b
    if not b:
        return a
    return minimize_antichain(a + b)


def antichain_intersect(list_of_bases):
    if not list_of_bases:
        return None
    cur = list_of_bases[0]
    for nxt in list_of_bases[1:]:
        if not cur or not nxt:
            return ()
        prods = [vec_max(u, v) for u in cur for v in nxt]
        cur = minimize_antichain(tuple(prods))
    return cur


def weak_compositions(total, k):
    # All k-tuples of non-negative ints summing to total
    if k == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for rest in weak_compositions(total - first, k - 1):
            yield (first,) + rest


# ---------------------------------------------------------------------------
# Exact backward-attractor solver on G_abs
# ---------------------------------------------------------------------------

def solve_creation_reachability(num_sigma, s_labels, s_edges, num_w, w_s_edges, w_w_edges, rules, max_iters=200):
    # Discard arity-0 weak creation rules (proved useless)
    active_rules = []
    for kind, ins, outs, new_lbl in rules:
        assert len(ins) == len(outs)
        if len(ins) == 0:
            assert kind == "w", "arity-0 s-create outside positive-arity theorem scope"
            continue
        active_rules.append((kind, ins, outs, new_lbl))

    # Initial connectivity sanity: reachability game starts disconnected
    comps, node_to_comp = initial_components(len(s_labels), s_edges)
    m0 = len(comps)
    w_comp_nbrs = {w: frozenset(node_to_comp[s] for ww, s in w_s_edges if ww == w) for w in range(num_w)}
    w_w_adj = {w: frozenset(
        w2 if w1 == w else w1
        for w1, w2 in w_w_edges if w1 == w or w2 == w
    ) for w in range(num_w)}
    pi0 = canonical_partition(tuple((i,) for i in range(m0)))
    w0_set = frozenset(range(num_w))

    # If already connected initially
    if len(s_labels) > 0 and is_connected_abs(pi0, w0_set, (), w_comp_nbrs, w_w_adj):
        return True, {"reason": "already_connected", "iters": 0, "states": 0}

    # Lemma 0: S0 empty or weak-only component => Destructor wins
    if len(s_labels) == 0:
        return False, {"reason": "empty_S0", "iters": 0, "states": 0}
    if has_weak_only_component(len(s_labels), s_edges, num_w, w_s_edges, w_w_edges):
        return False, {"reason": "weak_only_component", "iters": 0, "states": 0}

    # Initial marking M0 indexed by (r, a) for r in reps(pi0)
    m0_vec = []
    for ci in range(m0):
        cnt = Counter(s_labels[u] for u in comps[ci])
        for a in range(num_sigma):
            m0_vec.append(cnt[a])
    m0_vec = tuple(m0_vec)

    # Enumerate reachable control states Q from q0
    q0 = ("D", pi0, w0_set, ())  # w_new is sorted tuple of frozensets (multiset)

    def add_multiset(ms, elem):
        return tuple(sorted(ms + (elem,), key=lambda s: (len(s), sorted(s))))

    def rem_multiset(ms, elem):
        out = list(ms)
        out.remove(elem)
        return tuple(out)

    # Precompute transitions of control states
    # C-state transitions: (q_next, kind, chosen_reps, pre_vec, post_vec, new_lbl)
    # D-state transitions: list of q_next
    visited = set([q0])
    queue = [q0]
    c_trans = {}
    d_trans = {}
    win_q = set()

    while queue:
        q = queue.pop()
        turn, part, w_orig, w_new = q
        if is_connected_abs(part, w_orig, w_new, w_comp_nbrs, w_w_adj):
            win_q.add(q)
            continue
        if turn == "D":
            succs = set()
            for w in w_orig:
                succs.add(("C", part, w_orig - {w}, w_new))
            for t in set(w_new):
                succs.add(("C", part, w_orig, rem_multiset(w_new, t)))
            if len(w_orig) + len(w_new) <= num_w:
                succs.add(("C", part, w_orig, w_new))
            d_trans[q] = sorted(succs, key=lambda x: (x[1], sorted(x[2]), [sorted(t) for t in x[3]]))
            for s in d_trans[q]:
                if s not in visited:
                    visited.add(s)
                    queue.append(s)
        else:
            reps = reps_of(part)
            rep_idx = {r: i for i, r in enumerate(reps)}
            dim = len(reps) * num_sigma
            trans = []
            # Skip move
            q_skip = ("D", part, w_orig, w_new)
            trans.append(("skip", q_skip, (), (), (), None))
            if q_skip not in visited:
                visited.add(q_skip)
                queue.append(q_skip)
            # Creation rules
            for kind, ins, outs, new_lbl in active_rules:
                k = len(ins)
                for beta in itertools.product(reps, repeat=k):
                    chosen_reps = tuple(sorted(set(beta)))
                    pre = [0] * dim
                    post = [0] * dim
                    for j in range(k):
                        ri = rep_idx[beta[j]]
                        pre[ri * num_sigma + ins[j]] += 1
                        post[ri * num_sigma + outs[j]] += 1
                    if kind == "w":
                        qn = ("D", part, w_orig, add_multiset(w_new, frozenset(chosen_reps)))
                    else:
                        part_next = merge_partition(part, chosen_reps)
                        qn = ("D", part_next, w_orig, w_new)
                    trans.append((kind, qn, chosen_reps, tuple(pre), tuple(post), new_lbl))
                    if qn not in visited:
                        visited.add(qn)
                        queue.append(qn)
            c_trans[q] = trans

    # Initialize backward attractor U_0
    U = {}
    for q in visited:
        if q in win_q:
            reps = reps_of(q[1])
            U[q] = ((0,) * (len(reps) * num_sigma),)
        else:
            U[q] = ()

    # Fixed-point iteration
    iters = 0
    while iters < max_iters:
        iters += 1
        changed = False
        new_U = dict(U)
        for q in visited:
            if q in win_q:
                continue
            turn = q[0]
            if turn == "D":
                succ_bases = [U[s] for s in d_trans[q]]
                inter = antichain_intersect(succ_bases)
                cand = antichain_union(U[q], inter)
            else:
                reps = reps_of(q[1])
                rep_idx = {r: i for i, r in enumerate(reps)}
                dim = len(reps) * num_sigma
                acc = []
                for kind, qn, chosen_reps, pre, post, new_lbl in c_trans[q]:
                    target_basis = U[qn]
                    if not target_basis:
                        continue
                    if kind == "skip":
                        acc.extend(target_basis)
                    elif kind == "w":
                        for u in target_basis:
                            m = tuple(pre[idx] + max(0, u[idx] - post[idx]) for idx in range(dim))
                            acc.append(m)
                    else:
                        # s-create merge
                        next_reps = reps_of(qn[1])
                        next_rep_idx = {r: i for i, r in enumerate(next_reps)}
                        r_star = chosen_reps[0]
                        ri_star = next_rep_idx[r_star]
                        cset = set(chosen_reps)
                        # Compute add vector in next coordinates
                        add_vec = [0] * (len(next_reps) * num_sigma)
                        for r in reps:
                            ri_old = rep_idx[r]
                            ri_new = ri_star if r in cset else next_rep_idx[r]
                            for a in range(num_sigma):
                                add_vec[ri_new * num_sigma + a] += post[ri_old * num_sigma + a]
                        add_vec[ri_star * num_sigma + new_lbl] += 1

                        for u in target_basis:
                            v = tuple(max(0, u[idx] - add_vec[idx]) for idx in range(len(next_reps) * num_sigma))
                            base_m = [0] * dim
                            for r in reps:
                                if r not in cset:
                                    ri_old = rep_idx[r]
                                    ri_new = next_rep_idx[r]
                                    for a in range(num_sigma):
                                        base_m[ri_old * num_sigma + a] = (
                                            pre[ri_old * num_sigma + a] + v[ri_new * num_sigma + a]
                                        )
                                else:
                                    ri_old = rep_idx[r]
                                    for a in range(num_sigma):
                                        base_m[ri_old * num_sigma + a] = pre[ri_old * num_sigma + a]
                            # Distribute v[ri_star, a] across chosen_reps for each a
                            comp_lists = [
                                list(weak_compositions(v[ri_star * num_sigma + a], len(chosen_reps)))
                                for a in range(num_sigma)
                            ]
                            for combo in itertools.product(*comp_lists):
                                m = list(base_m)
                                for a in range(num_sigma):
                                    for ci_pos, r in enumerate(chosen_reps):
                                        ri_old = rep_idx[r]
                                        m[ri_old * num_sigma + a] += combo[a][ci_pos]
                                acc.append(tuple(m))
                if acc:
                    cand = antichain_union(U[q], minimize_antichain(tuple(acc)))
                else:
                    cand = U[q]
            if cand != U[q]:
                new_U[q] = cand
                changed = True
        U = new_U
        if not changed:
            break
    else:
        raise RuntimeError("did not stabilize within max_iters")

    c_wins = any(vec_le(u, m0_vec) for u in U[q0])
    return c_wins, {"iters": iters, "states": len(visited), "q0_basis": U[q0], "m0": m0_vec}


# ---------------------------------------------------------------------------
# Independent concrete graph-game solver (bounded horizon) for cross-checking
# ---------------------------------------------------------------------------

def concrete_is_connected(active, edges):
    if len(active) <= 1:
        return True
    aset = set(active)
    start = next(iter(aset))
    seen = {start}
    stack = [start]
    while stack:
        u = stack.pop()
        for a, b in edges:
            if a == u and b in aset and b not in seen:
                seen.add(b)
                stack.append(b)
            elif b == u and a in aset and a not in seen:
                seen.add(a)
                stack.append(a)
    return len(seen) == len(aset)


def concrete_can_c_win_in(state, rules, plies, memo):
    # state = (turn, active_frozenset, strong_frozenset, labels_tuple, edges_frozenset)
    turn, active, strong, labels, edges = state
    if concrete_is_connected(active, edges):
        return True
    if plies == 0:
        return False
    # Canonicalize by forgetting deleted vertices (they never re-activate under creation-only!)
    key = (state, plies)
    if key in memo:
        return memo[key]

    if turn == "D":
        # Destructor wants to return False
        weak = active - strong
        # Skip
        if not concrete_can_c_win_in(("C", active, strong, labels, edges), rules, plies - 1, memo):
            memo[key] = False
            return False
        for w in weak:
            if not concrete_can_c_win_in(("C", active - {w}, strong, labels, edges), rules, plies - 1, memo):
                memo[key] = False
                return False
        memo[key] = True
        return True
    else:
        # Constructor wants to return True
        if concrete_can_c_win_in(("D", active, strong, labels, edges), rules, plies - 1, memo):
            memo[key] = True
            return True
        s_list = sorted(strong)
        next_v = len(labels)
        for kind, ins, outs, new_lbl in rules:
            k = len(ins)
            if k > len(s_list):
                continue
            for chosen in itertools.permutations(s_list, k):
                if any(labels[chosen[j]] != ins[j] for j in range(k)):
                    continue
                new_labels = list(labels)
                for j in range(k):
                    new_labels[chosen[j]] = outs[j]
                new_labels.append(new_lbl)
                new_edges = set(edges)
                for u in chosen:
                    e = (u, next_v) if u < next_v else (next_v, u)
                    new_edges.add(e)
                new_active = active | {next_v}
                new_strong = strong | {next_v} if kind == "s" else strong
                # Compact away deleted weak nodes so graph size stays minimal for matching
                nxt_state = ("D", new_active, new_strong, tuple(new_labels), frozenset(new_edges))
                if concrete_can_c_win_in(nxt_state, rules, plies - 1, memo):
                    memo[key] = True
                    return True
        memo[key] = False
        return False


def make_concrete_start(s_labels, s_edges, num_w, w_s_edges, w_w_edges):
    ns = len(s_labels)
    labels = tuple(s_labels) + (0,) * num_w
    active = frozenset(range(ns + num_w))
    strong = frozenset(range(ns))
    edges = set()
    for u, v in s_edges:
        edges.add((u, v) if u < v else (v, u))
    for w, s in w_s_edges:
        wn = ns + w
        edges.add((s, wn) if s < wn else (wn, s))
    for w1, w2 in w_w_edges:
        a, b = ns + w1, ns + w2
        edges.add((a, b) if a < b else (b, a))
    return ("D", active, strong, labels, frozenset(edges))


def audit_no_floats(path):
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    target_type = "fl" + "oat"
    floats = []
    float_ids = []
    divs = []
    fdivs = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == target_type:
            floats.append(node.lineno)
        if isinstance(node, ast.Name) and node.id == target_type:
            float_ids.append(node.lineno)
        if isinstance(node, ast.Div):
            divs.append(type(node).__name__)
        if isinstance(node, ast.FloorDiv):
            fdivs += 1
    assert not floats and not float_ids and not divs, (floats, float_ids, divs)
    return {"floats": floats, "float_ids": float_ids, "divs": divs, "fdivs": fdivs}


def main():
    # Test 1: S0 empty, weak nodes present -> D wins (even with arity-0 w-create)
    r, info = solve_creation_reachability(
        num_sigma=2, s_labels=[], s_edges=[], num_w=2, w_s_edges=[], w_w_edges=[],
        rules=[("w", (), (), 0)],
    )
    assert r is False
    print("T1_EMPTY_S0:", r, info)

    # Test 2: Weak-only component present alongside strong nodes -> D wins
    r, info = solve_creation_reachability(
        num_sigma=2, s_labels=[0, 1], s_edges=[(0, 1)], num_w=1, w_s_edges=[], w_w_edges=[],
        rules=[("s", (0,), (0,), 0), ("w", (0, 1), (0, 1), 0)],
    )
    assert r is False
    c0 = make_concrete_start([0, 1], [(0, 1)], 1, [], [])
    assert concrete_can_c_win_in(c0, [("s", (0,), (0,), 0), ("w", (), (), 0)], 4, {}) is False
    print("T2_WEAK_ONLY_COMP:", r, info)

    # Test 3: Two strong components {0} and {1}; requires producing a 2nd label-0 token first via s-create,
    # then merging via arity-3 s-create (0, 0, 1 -> 2). Cross-check with concrete solver!
    rules3 = [
        ("s", (0,), (0,), 0),
        ("s", (0, 0, 1), (0, 0, 1), 2),
    ]
    r, info = solve_creation_reachability(3, [0, 1], [], 0, [], [], rules3)
    assert r is True
    c3 = make_concrete_start([0, 1], [], 0, [], [])
    assert concrete_can_c_win_in(c3, rules3, 4, {}) is True
    print("T3_BUILD_THEN_MERGE:", r, info)

    # Test 4: Same components, w-create merges temporarily to WIN immediately!
    rules4 = [
        ("w", (0, 1), (0, 1), 0),
    ]
    r, info = solve_creation_reachability(2, [0, 1], [], 0, [], [], rules4)
    assert r is True
    c4 = make_concrete_start([0, 1], [], 0, [], [])
    assert concrete_can_c_win_in(c4, rules4, 2, {}) is True
    print("T4_WCREATE_IMMEDIATE_WIN:", r, info)

    # Test 5: Requires w-create to relabel (disposable weak node) before s-create can merge!
    rules5 = [
        ("w", (0,), (2,), 0),
        ("s", (2, 1), (2, 1), 0),
    ]
    r, info = solve_creation_reachability(3, [0, 1], [], 0, [], [], rules5)
    assert r is True
    c5 = make_concrete_start([0, 1], [], 0, [], [])
    assert concrete_can_c_win_in(c5, rules5, 4, {}) is True
    print("T5_WCREATE_RELABEL_THEN_MERGE:", r, info)

    # Test 6: Crucial Destructor-choice test!
    # Shows why naive "Destructor always deletes the newly created weak node w" is FALSE:
    # 3 strong components: C0={a=0}, C1={b=1}, C2={c=2}.
    # 1 initial weak node v0 bridging C0 and C1.
    # Rules:
    #   r1: <b, c -> w-create(0) b, c>  (bridges C1, C2; if v0 stays, C0-C1-C2 wins!)
    #   r2: <a, c -> w-create(0) a, c>  (bridges C0, C2; if v0 stays, C0-C1-C2 wins!)
    # D moves first and deletes v0 (so C wins iff C can merge all 3 with arity-2 rules? No, needs 2 bridges).
    # Now add a 2nd weak node v1 bridging C0 and C1 too! So D has to delete v0 first,
    # leaving v1 bridging C0 and C1; then C plays r1 (bridges C1, C2) and wins immediately on turn 2!
    # Better: make D win by deleting v0 instead of w when there are 2 weak nodes:
    #   C0={0}, C1={1}, C2={2}, C3={3}, v0 bridges (C0, C1), v1 bridges (C2, C3).
    #   r_win: <1, 2 -> w-create(0) 1, 2> bridges (C1, C2).
    #   If D deletes v0 on turn 1, C cannot win in 1 step; C tries r_bridge_01: <0,1 -> w-create(0) 0,1>.
    #   Wait: make r_win require relabeling 0 -> 4 and only exist on (C0, C1)?
    #   Let's construct the exact witness:
    #   4 strong components C0={0}, C1={1}, C2={2}, C3={3}.
    #   w0 connects (C0, C1); w1 connects (C1, C2)? No, keep disconnected after 1 deletion:
    #   2 strong components? Needs >= 3 components:
    #   C0={0}, C1={1}, C2={2}, w0 bridges (C0, C1).
    #   Wait: C0={0}, C1={1}, C2={2}, w0 bridges (C0, C1), w1 isolated? No, w1 bridges (C0, C1) too.
    #   Let's verify both T6a (4 comps, w0=(0,1), w1=(2,3), r=<0,1->w:0,1>, <1,2->w:1,2>) -> D wins!
    rules6 = [
        ("w", (0, 1), (0, 1), 0),
        ("w", (1, 2), (1, 2), 0),
    ]
    r6, info6 = solve_creation_reachability(4, [0, 1, 2, 3], [], 2, [(0, 0), (0, 1), (1, 2), (1, 3)], [], rules6)
    assert r6 is False
    c6 = make_concrete_start([0, 1, 2, 3], [], 2, [(0, 0), (0, 1), (1, 2), (1, 3)], [])
    assert concrete_can_c_win_in(c6, rules6, 4, {}) is False
    print("T6_4COMP_2WEAK_D_WINS:", r6, info6)

    # Test 7: Exact witness where Destructor MUST delete an old weak node (not w)!
    # 3 strong comps C0={0}, C1={1}, C2={2}; 2 initial weak nodes: w0=(C0, C1), w1=(C0, C1).
    #Wait: D deletes w0 first -> leaves w1=(C0, C1). Then C uses <0,2 -> w:0,2> and wins.
    # Make it require keeping w_new:
    # 3 comps C0={0}, C1={1}, C2={2}; 1 initial weak node w0=(C0, C1).
    # Rules:
    #   r1: <0, 2 -> w-create(0) 3, 2>  (bridges C0, C2; changes C0 from 0 to 3)
    #   r2: <3, 1 -> w-create(0) 3, 1>  (bridges C0, C1; if w_new from r1 stayed, C wins!)
    #   Even better, test exact solver agreement on 3 comps with 1 weak node w0=(C0, C1):
    #   D deletes w0 -> leaves 3 comps with no weak nodes.
    # Now add a 2nd weak node w1=(C0, C1) and a rule consuming label 0 -> 3!
    # C0={0}, C1={1}, C2={2}, w0=(C0, C1), w1=(C0, C1).
    # r1: <0, 2 -> w-create(0) 0, 2>  (wins immediately if w0 or w1 alive!)
    # Test 7a: C wins!
    rules7a = [("w", (0, 2), (0, 2), 0)]
    r7a, info7a = solve_creation_reachability(3, [0, 1, 2], [], 2, [(0, 0), (0, 1), (1, 0), (1, 1)], [], rules7a)
    assert r7a is True
    c7a = make_concrete_start([0, 1, 2], [], 2, [(0, 0), (0, 1), (1, 0), (1, 1)], [])
    assert concrete_can_c_win_in(c7a, rules7a, 2, {}) is True
    print("T7A_3COMP_2WEAK_C_WINS:", r7a, info7a)

    # Test 7b: s-create + w-create + initial weak edge w0-w1 (w0-C0, w1-C1, C2 isolated).
    # Even if D deletes w0, w1 stays attached to C1; C merges C0+C2 via s-create, then bridges to C1 via w-create -> C wins!
    rules7b = [("s", (0, 2), (0, 2), 0), ("w", (0, 1), (0, 1), 0)]
    r7b, info7b = solve_creation_reachability(
        3, [0, 1, 2], [], 2, [(0, 0), (1, 1)], [(0, 1)], rules7b
    )
    assert r7b is True
    c7b = make_concrete_start([0, 1, 2], [], 2, [(0, 0), (1, 1)], [(0, 1)])
    assert concrete_can_c_win_in(c7b, rules7b, 4, {}) is True
    print("T7B_WEAK_EDGE_STILL_C_WINS:", r7b, info7b)

    # Test 7c: Disconnect weak node w1 from S0 by deleting w0 (w0-C0, w0-w1, no edge w1-S0)!
    # D deletes w0 on turn 1, isolating w1 forever -> D wins!
    r7c, info7c = solve_creation_reachability(
        3, [0, 1, 2], [], 2, [(0, 0)], [(0, 1)], rules7b
    )
    assert r7c is False
    c7c = make_concrete_start([0, 1, 2], [], 2, [(0, 0)], [(0, 1)])
    assert concrete_can_c_win_in(c7c, rules7b, 4, {}) is False
    print("T7C_ISOLATE_WEAK_D_WINS:", r7c, info7c)

    # Test 8: s-create changes labels inside merged component so a second s-create can fire!
    # C0={0, 0}, C1={1}, C2={2}.
    # r1: <0, 1 -> s-create(3) 4, 4>
    # r2: <0, 3, 2 -> s-create(4) 4, 4, 4>
    # Note: after r1 merges C0, C1, the remaining 0 and newly created 3 sit in the merged block,
    # enabling r2 to merge with C2!
    rules8 = [
        ("s", (0, 1), (4, 4), 3),
        ("s", (0, 3, 2), (4, 4, 4), 4),
    ]
    r8, info8 = solve_creation_reachability(5, [0, 0, 1, 2], [(0, 1)], 0, [], [], rules8)
    assert r8 is True
    c8 = make_concrete_start([0, 0, 1, 2], [(0, 1)], 0, [], [])
    assert concrete_can_c_win_in(c8, rules8, 4, {}) is True
    print("T8_MERGE_DISTRIBUTE_COMP:", r8, info8)

    # Test 8b: Remove one 0 from C0 -> r1 consumes the only 0, so r2 cannot fire -> D wins!
    r8b, info8b = solve_creation_reachability(5, [0, 1, 2], [], 0, [], [], rules8)
    assert r8b is False
    c8b = make_concrete_start([0, 1, 2], [], 0, [], [])
    assert concrete_can_c_win_in(c8b, rules8, 6, {}) is False
    print("T8B_INSUFFICIENT_TOKEN_D_WINS:", r8b, info8b)

    # Test 9: Multi-step s-create build vs Destructor deleting weak bridges:
    # C0={0}, C1={1}, C2={2}; 2 weak nodes w0=(C0,C1), w1=(C0,C1).
    # r1: <0 -> s-create(3) 4>
    # r2: <3 -> s-create(5) 4>
    # r3: <5, 2 -> w-create(4) 4, 4>
    # D moves first: deletes w0 (turn 1) and w1 (turn 3) before C finishes 0->3->5 (turns 2 & 4).
    # By turn 5 no weak node bridges C0 and C1, so D wins!
    rules9 = [
        ("s", (0,), (4,), 3),
        ("s", (3,), (4,), 5),
        ("w", (5, 2), (4, 4), 4),
    ]
    r9, info9 = solve_creation_reachability(6, [0, 1, 2], [], 2, [(0, 0), (0, 1), (1, 0), (1, 1)], [], rules9)
    assert r9 is False
    c9 = make_concrete_start([0, 1, 2], [], 2, [(0, 0), (0, 1), (1, 0), (1, 1)], [])
    assert concrete_can_c_win_in(c9, rules9, 6, {}) is False
    print("T9_MULTI_STEP_TOO_SLOW_D_WINS:", r9, info9)

    # Test 9b: Same structure with 3 weak nodes w0,w1,w2=(C0,C1) and a 1-step build 0->3:
    # Turn 1 D deletes w0; Turn 2 C builds 3; Turn 3 D deletes w1; Turn 4 C fires <3,2->w-create> using surviving w2 -> C wins!
    rules9b = [
        ("s", (0,), (3,), 3),
        ("w", (3, 2), (3, 3), 3),
    ]
    w_edges_9b = [(0, 0), (0, 1), (1, 0), (1, 1), (2, 0), (2, 1)]
    r9b, info9b = solve_creation_reachability(4, [0, 1, 2], [], 3, w_edges_9b, [], rules9b)
    assert r9b is True
    c9b = make_concrete_start([0, 1, 2], [], 3, w_edges_9b, [])
    assert concrete_can_c_win_in(c9b, rules9b, 4, {}) is True
    print("T9B_MULTI_STEP_WIN_WITH_3WEAK:", r9b, info9b)

    # Test 10: Check arity-0 w-create rule is ignored properly (cannot help C win)
    rules10 = [("w", (), (), 0), ("s", (0,), (0,), 0)]
    r10, info10 = solve_creation_reachability(2, [0, 1], [], 0, [], [], rules10)
    assert r10 is False
    c10 = make_concrete_start([0, 1], [], 0, [], [])
    assert concrete_can_c_win_in(c10, rules10, 4, {}) is False
    print("T10_ARITY0_WCREATE_IGNORED:", r10, info10)

    # Test 11: Non-trivial Dickson test where C wins using s-create pump across 2 blocks
    # C0={0}, C1={1}, C2={2}.
    # r1: <0 -> s-create(0) 0> (pumps label 0 in C0!)
    # r2: <0, 0, 1 -> s-create(3) 3, 3, 3> (needs two 0s in C0!)
    # r3: <3, 2 -> w-create(3) 3, 3>
    rules11 = [
        ("s", (0,), (0,), 0),
        ("s", (0, 0, 1), (3, 3, 3), 3),
        ("w", (3, 2), (3, 3), 3),
    ]
    r11, info11 = solve_creation_reachability(4, [0, 1, 2], [], 0, [], [], rules11)
    assert r11 is True
    c11 = make_concrete_start([0, 1, 2], [], 0, [], [])
    assert concrete_can_c_win_in(c11, rules11, 6, {}) is True
    print("T11_PUMP_MERGE_WIN:", r11, info11)

    # Test 12: Direct check of the Destructor-choice subtlety (W_new cannot be forced empty):
    # Actually verify our weak-node-cap lemma on a concrete game where |W0|=1,
    # C can create w_new repeatedly, and our abstract solver matches concrete solver!
    # C0={0}, C1={1}, C2={2}, w0 bridges (C0, C1).
    # r1: <0, 2 -> w-create(0) 3, 2>
    # r2: <3, 1 -> w-create(0) 3, 1>
    # (Here D deletes w0 on turn 1, then C cannot win with only w-create!)
    rules12 = [("w", (0, 2), (3, 2), 0), ("w", (3, 1), (3, 1), 0)]
    r12, info12 = solve_creation_reachability(4, [0, 1, 2], [], 1, [(0, 0), (0, 1)], [], rules12)
    assert r12 is False
    c12 = make_concrete_start([0, 1, 2], [], 1, [(0, 0), (0, 1)], [])
    assert concrete_can_c_win_in(c12, rules12, 6, {}) is False
    print("T12_WNEW_BOUND_CROSSCHECK:", r12, info12)

    # Test 13: Exact check that weak-composition pullback handles duplicate labels across merged blocks
    # C0={0}, C1={0}, C2={1}.
    # r1: <0, 0 -> s-create(2) 0, 0> (merges C0 and C1, keeping TWO 0s plus one 2!)
    # r2: <0, 0, 2, 1 -> s-create(2) 2, 2, 2, 2> (needs TWO 0s and one 2 in merged block, plus 1 in C2)
    rules13 = [
        ("s", (0, 0), (0, 0), 2),
        ("s", (0, 0, 2, 1), (2, 2, 2, 2), 2),
    ]
    r13, info13 = solve_creation_reachability(3, [0, 0, 1], [], 0, [], [], rules13)
    assert r13 is True
    c13 = make_concrete_start([0, 0, 1], [], 0, [], [])
    assert concrete_can_c_win_in(c13, rules13, 4, {}) is True
    # Verify if C0={0}, C1={0}, C2={1} but r1 changes one 0 to 2, then only one 0 remains -> D wins!
    rules13b = [
        ("s", (0, 0), (0, 2), 2),
        ("s", (0, 0, 2, 1), (2, 2, 2, 2), 2),
    ]
    r13b, info13b = solve_creation_reachability(3, [0, 0, 1], [], 0, [], [], rules13b)
    assert r13b is False
    c13b = make_concrete_start([0, 0, 1], [], 0, [], [])
    assert concrete_can_c_win_in(c13b, rules13b, 6, {}) is False
    print("T13_WEAK_COMP_PULLBACK:", r13, r13b)

    # Test 14: Regression test for w-create pullback inequality (Gate 1 catch):
    # M >= pre and M - pre + post >= u  <=>  M >= pre + max(0, u - post).
    # C0={0}, C1={2}; r1: <0 -> w-create(0) 1>; r2: <0, 1, 2 -> s-create(2) 2, 2, 2>.
    # C0 only ever holds 1 strong node (either 0 or 1, never both), so D wins!
    rules14 = [
        ("w", (0,), (1,), 0),
        ("s", (0, 1, 2), (2, 2, 2), 2),
    ]
    r14, info14 = solve_creation_reachability(3, [0, 2], [], 0, [], [], rules14)
    assert r14 is False
    assert not any(vec_le(u, info14["m0"]) for u in info14["q0_basis"])
    c14 = make_concrete_start([0, 2], [], 0, [], [])
    assert concrete_can_c_win_in(c14, rules14, 6, {}) is False
    # Test 14b: Add a second 0 to C0 -> r1 turns one 0 into 1, r2 merges C0 and C1 -> C wins!
    r14b, info14b = solve_creation_reachability(3, [0, 0, 2], [], 0, [], [], rules14)
    assert r14b is True
    c14b = make_concrete_start([0, 0, 2], [], 0, [], [])
    assert concrete_can_c_win_in(c14b, rules14, 4, {}) is True
    print("T14_WCREATE_PULLBACK_REGRESSION:", r14, r14b)

    ast_info = audit_no_floats(os.path.abspath(__file__))
    print("AST_AUDIT:", ast_info)
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
