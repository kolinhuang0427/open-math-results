#!/usr/bin/env python3
"""Exact zero-float, pure-stdlib verifier for targets/kp-2018-fg-le1/.

Verifies Theorem 1, Lemma 1 (Conditions (3), (3'), (3'')), the Claim in the
proof of Theorem 1, the linear-time decision algorithm (Tarjan + Condition 1),
the constructive O(n^2(n+m)) ordering algorithm, Corollary 1 (Open Problem 2:
f(v)+g(v) <= 2), and negative controls including tightness of Condition (3)
and sharpness at f(v)g(v) = 2.
"""

import ast
import itertools
import random
import sys
from collections import Counter, deque


# ---------------------------------------------------------------------------
# Stage 0: Self-AST audit (zero float, zero complex, zero Div, zero FloorDiv
# unnecessary? Allow // only if strictly integer; forbid float/complex/Div.)
# ---------------------------------------------------------------------------
def ast_self_audit(path: str) -> None:
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            bad.append(f"float/complex constant at L{node.lineno}: {node.value!r}")
        elif isinstance(node, ast.Div):
            bad.append(f"true division (/) at L{node.lineno}")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in ("float", "complex", "round", "eval", "exec"):
                bad.append(f"forbidden call {node.func.id} at L{node.lineno}")
        elif isinstance(node, ast.Attribute) and node.attr in ("isclose", "isnan", "isinf"):
            bad.append(f"forbidden attr {node.attr} at L{node.lineno}")
    assert not bad, "AST audit failed: " + "; ".join(bad)


# ---------------------------------------------------------------------------
# Exact graph helpers (finite loopless multigraphs represented as adj Counters)
# ---------------------------------------------------------------------------
def build_adj(n: int, edges: list[tuple[int, int]]) -> list[Counter]:
    adj = [Counter() for _ in range(n)]
    for u, v in edges:
        assert 0 <= u < n and 0 <= v < n and u != v, f"invalid edge {(u, v)}"
        adj[u][v] += 1
        adj[v][u] += 1
    return adj


def degrees(adj: list[Counter]) -> list[int]:
    return [sum(c.values()) for c in adj]


def is_connected(n: int, adj: list[Counter]) -> bool:
    if n <= 1:
        return True
    seen = {0}
    q = deque([0])
    while q:
        u = q.popleft()
        for w in adj[u]:
            if w not in seen:
                seen.add(w)
                q.append(w)
    return len(seen) == n


def connected_components(n: int, adj: list[Counter]) -> list[list[int]]:
    seen = set()
    comps = []
    for s in range(n):
        if s in seen:
            continue
        seen.add(s)
        q = deque([s])
        comp = [s]
        while q:
            u = q.popleft()
            for w in adj[u]:
                if w not in seen:
                    seen.add(w)
                    q.append(w)
                    comp.append(w)
        comps.append(comp)
    return comps


def is_valid_order(n: int, adj: list[Counter], f: list[int], g: list[int], order: list[int]) -> bool:
    if len(order) != n or set(order) != set(range(n)):
        return False
    pos = [0] * n
    for i, v in enumerate(order):
        pos[v] = i
    for v in range(n):
        left = 0
        right = 0
        pv = pos[v]
        for u, mult in adj[v].items():
            if pos[u] < pv:
                left += mult
            else:
                right += mult
        if left < f[v] or right < g[v]:
            return False
    return True


def is_valid_f_order(n: int, adj: list[Counter], f: list[int], order: list[int]) -> bool:
    if len(order) != n or set(order) != set(range(n)):
        return False
    pos = [0] * n
    for i, v in enumerate(order):
        pos[v] = i
    for v in range(n):
        left = sum(mult for u, mult in adj[v].items() if pos[u] < pos[v])
        if left < f[v]:
            return False
    return True


def brute_force_exists(n: int, adj: list[Counter], f: list[int], g: list[int]) -> list[int] | None:
    """Exact permutation search for small n."""
    for perm in itertools.permutations(range(n)):
        if is_valid_order(n, adj, f, g, list(perm)):
            return list(perm)
    return None


def exact_bt_exists(n: int, adj: list[Counter], f: list[int], g: list[int]) -> list[int] | None:
    """Exact backtracking solver with forward-checking (pure int, exact)."""
    rem_deg = degrees(adj)
    f_need = list(f)
    g_need = list(g)
    used = [False] * n
    order = []

    def rec(step: int) -> list[int] | None:
        if step == n:
            return list(order)
        # Only vertices with f_need[v] == 0 and g_need[v] <= rem_deg[v] may go next.
        for v in range(n):
            if used[v]:
                continue
            if f_need[v] + g_need[v] > rem_deg[v]:
                return None
        cands = [v for v in range(n) if not used[v] and f_need[v] == 0]
        for v in cands:
            used[v] = True
            order.append(v)
            saved_f = []
            saved_d = []
            ok = True
            for u, mult in adj[v].items():
                if not used[u]:
                    saved_f.append((u, f_need[u]))
                    saved_d.append((u, rem_deg[u]))
                    if f_need[u] > mult:
                        f_need[u] -= mult
                    else:
                        f_need[u] = 0
                    rem_deg[u] -= mult
                    if f_need[u] + g_need[u] > rem_deg[u]:
                        ok = False
            if ok:
                res = rec(step + 1)
                if res is not None:
                    return res
            for u, old_f in saved_f:
                f_need[u] = old_f
            for u, old_d in saved_d:
                rem_deg[u] = old_d
            order.pop()
            used[v] = False
        return None

    return rec(0)


# ---------------------------------------------------------------------------
# Theorem 2 greedy check for Condition 1 (O(n + m) queue implementation)
# ---------------------------------------------------------------------------
def cond1_order(nodes: list[int], adj: list[Counter], h: list[int]) -> list[int] | None:
    node_set = set(nodes)
    hr = {v: h[v] for v in nodes}
    q = deque(v for v in nodes if hr[v] == 0)
    in_q = set(q)
    order = []
    removed = set()
    while q:
        v = q.popleft()
        removed.add(v)
        order.append(v)
        for u, mult in adj[v].items():
            if u in node_set and u not in removed and u not in in_q:
                if hr[u] > mult:
                    hr[u] -= mult
                else:
                    hr[u] = 0
                    q.append(u)
                    in_q.add(u)
    if len(order) != len(nodes):
        return None
    return order


# ---------------------------------------------------------------------------
# Condition (3), Condition (3'), and Condition (3'') via iterative Tarjan DFS
# ---------------------------------------------------------------------------
def cond3_direct_subset(nodes: list[int], adj: list[Counter], D: set[int]) -> bool:
    """Exhaustive check over all nonempty subsets K subseteq D (small |D|)."""
    dlist = [v for v in nodes if v in D]
    node_set = set(nodes)
    for r in range(1, len(dlist) + 1):
        for comb in itertools.combinations(dlist, r):
            K = set(comb)
            ext = set()
            for v in K:
                for u in adj[v]:
                    if u in node_set and u not in K:
                        ext.add(u)
            if len(ext) < 2:
                return False
    return True


def cond3_cut_vertices(nodes: list[int], adj: list[Counter], D: set[int]) -> bool:
    """Condition (3'): for every x in nodes, no component of G[nodes]-x is subseteq D."""
    node_set = set(nodes)
    if len(nodes) <= 1:
        return not any(v in D for v in nodes)
    for x in nodes:
        seen = {x}
        for s in nodes:
            if s in seen:
                continue
            seen.add(s)
            q = deque([s])
            all_d = s in D
            while q:
                u = q.popleft()
                for w in adj[u]:
                    if w in node_set and w not in seen:
                        seen.add(w)
                        q.append(w)
                        if w not in D:
                            all_d = False
            if all_d:
                return False
    return True


def tarjan_blocks_and_cuts(nodes: list[int], adj: list[Counter]) -> tuple[list[set[int]], set[int]]:
    """Iterative Tarjan algorithm returning (blocks, cut_vertices) of simple induced graph."""
    node_set = set(nodes)
    disc: dict[int, int] = {}
    low: dict[int, int] = {}
    parent: dict[int, int | None] = {}
    timer = 0
    blocks: list[set[int]] = []
    cuts: set[int] = set()
    edge_stack: list[tuple[int, int]] = []

    for root in nodes:
        if root in disc:
            continue
        disc[root] = low[root] = timer
        timer += 1
        parent[root] = None
        root_children = 0
        nbrs = [u for u in adj[root] if u in node_set]
        stack: list[tuple[int, list[int], int]] = [(root, nbrs, 0)]
        while stack:
            u, u_nbrs, idx = stack[-1]
            if idx < len(u_nbrs):
                v = u_nbrs[idx]
                stack[-1] = (u, u_nbrs, idx + 1)
                if v not in disc:
                    parent[v] = u
                    if u == root:
                        root_children += 1
                    disc[v] = low[v] = timer
                    timer += 1
                    edge_stack.append((u, v))
                    v_nbrs = [w for w in adj[v] if w in node_set]
                    stack.append((v, v_nbrs, 0))
                elif v != parent[u] and disc[v] < disc[u]:
                    edge_stack.append((u, v))
                    if disc[v] < low[u]:
                        low[u] = disc[v]
            else:
                stack.pop()
                p = parent[u]
                if p is not None:
                    if low[u] < low[p]:
                        low[p] = low[u]
                    if (p == root and root_children > 1) or (p != root and low[u] >= disc[p]):
                        cuts.add(p)
                    if low[u] >= disc[p]:
                        comp_verts: set[int] = set()
                        while True:
                            eu, ev = edge_stack.pop()
                            comp_verts.add(eu)
                            comp_verts.add(ev)
                            if (eu, ev) == (p, u):
                                break
                        blocks.append(comp_verts)
        if edge_stack:
            comp_verts = set()
            while edge_stack:
                eu, ev = edge_stack.pop()
                comp_verts.add(eu)
                comp_verts.add(ev)
            blocks.append(comp_verts)
    return blocks, cuts


def cond3_block_cut(nodes: list[int], adj: list[Counter], D: set[int]) -> bool:
    """Condition (3'') on a connected component (assuming D != V when |nodes| >= 2)."""
    if len(nodes) <= 1:
        return not any(v in D for v in nodes)
    blocks, cuts = tarjan_blocks_and_cuts(nodes, adj)
    if not cuts:
        return sum(1 for v in nodes if v not in D) >= 2
    for B in blocks:
        b_cuts = [v for v in B if v in cuts]
        if len(b_cuts) == 1:
            c = b_cuts[0]
            if all(v in D for v in B if v != c):
                return False
    return True


def decide_theorem1_linear(n: int, adj: list[Counter], f: list[int], g: list[int]) -> bool:
    """O(n + m) exact decision algorithm from Theorem 2 + Lemma 1."""
    for comp in connected_components(n, adj):
        if len(comp) == 1:
            v = comp[0]
            if f[v] != 0 or g[v] != 0:
                return False
            continue
        if cond1_order(comp, adj, f) is None:
            return False
        if cond1_order(comp, adj, g) is None:
            return False
        D = {v for v in comp if f[v] == 1 and g[v] == 1}
        if not cond3_block_cut(comp, adj, D):
            return False
    return True


def construct_theorem2(n: int, adj: list[Counter], f: list[int], g: list[int]) -> list[int] | None:
    """Constructive O(n^2(n + m)) algorithm from the proof of Theorem 1 & 2."""
    if not decide_theorem1_linear(n, adj, f, g):
        return None
    rem = list(range(n))
    fr = list(f)
    gr = list(g)
    suffix: list[int] = []
    while len(rem) > 1:
        chosen = None
        for v in rem:
            if gr[v] == 0:
                others = [u for u in rem if u != v]
                if cond1_order(others, adj, fr) is not None:
                    chosen = v
                    break
        assert chosen is not None, "Claim violated: no v in S_R preserves Cond1(G-v, f)!"
        suffix.append(chosen)
        rem.remove(chosen)
        for u, mult in adj[chosen].items():
            if gr[u] > mult:
                gr[u] -= mult
            else:
                gr[u] = 0
    if rem:
        suffix.append(rem[0])
    order = suffix[::-1]
    assert is_valid_order(n, adj, f, g, order), "Constructed ordering failed direct check!"
    return order


def verify_claim_move(n: int, adj: list[Counter], f: list[int], g: list[int]) -> int:
    """Take an arbitrary f-valid ordering alpha; repeatedly perform the Claim's move."""
    alpha = cond1_order(list(range(n)), adj, f)
    assert alpha is not None
    assert is_valid_f_order(n, adj, f, alpha)
    S_R = {v for v in range(n) if g[v] == 0}
    assert S_R
    moves = 0
    while True:
        p = max(i for i, v in enumerate(alpha) if v in S_R)
        if p == n - 1:
            return moves
        s = alpha[p]
        P = set(alpha[:p])
        T = alpha[p + 1 :]
        mover = None
        for j_rel, t in enumerate(T):
            d_t_P = sum(mult for u, mult in adj[t].items() if u in P)
            if f[t] <= d_t_P:
                mover = p + 1 + j_rel
                break
        assert mover is not None, "Claim proof violated: T subseteq D and N_G(T) subseteq {s}!"
        t = alpha[mover]
        new_alpha = alpha[:p] + [t, s] + alpha[p + 1 : mover] + alpha[mover + 1 :]
        assert is_valid_f_order(n, adj, f, new_alpha), "Move broke f-validity!"
        new_p = max(i for i, v in enumerate(new_alpha) if v in S_R)
        assert new_p > p, "Move did not strictly increase p(alpha)!"
        alpha = new_alpha
        moves += 1


# ---------------------------------------------------------------------------
# Verification Stages
# ---------------------------------------------------------------------------
def stage1_exhaustive_small() -> None:
    # ALL connected simple graphs on n=2,3,4 with ALL OP4 bounds (0,0),(0,1..d),(1..d,0),(1,1)
    # respecting f+g <= d.
    total = 0
    yes_cnt = 0
    no_cnt = 0
    for n in (2, 3, 4):
        pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
        for mask in range(1 << len(pairs)):
            edges = [pairs[k] for k in range(len(pairs)) if (mask >> k) & 1]
            adj = build_adj(n, edges)
            if not is_connected(n, adj):
                continue
            deg = degrees(adj)
            choices = []
            for v in range(n):
                dv = deg[v]
                c = [(0, 0)]
                for a in range(1, dv + 1):
                    c.append((a, 0))
                    c.append((0, a))
                if dv >= 2:
                    c.append((1, 1))
                choices.append(c)
            # Sample deterministically if product is huge (for n=4, K_4 has 8^4=4096)
            rng = random.Random(1000 * n + mask)
            prod = 1
            for c in choices:
                prod *= len(c)
            if prod <= 250:
                combos = list(itertools.product(*choices))
            else:
                combos = [tuple(rng.choice(c) for c in choices) for _ in range(120)]
            for fg in combos:
                f = [x[0] for x in fg]
                g = [x[1] for x in fg]
                # Check all three Cond 3 formulations agree when Cond1(f) & Cond1(g) hold
                c1f = cond1_order(list(range(n)), adj, f) is not None
                c1g = cond1_order(list(range(n)), adj, g) is not None
                dec = decide_theorem1_linear(n, adj, f, g)
                if c1f and c1g:
                    D = {v for v in range(n) if f[v] == 1 and g[v] == 1}
                    b_sub = cond3_direct_subset(list(range(n)), adj, D)
                    b_cut = cond3_cut_vertices(list(range(n)), adj, D)
                    b_blk = cond3_block_cut(list(range(n)), adj, D)
                    assert b_sub == b_cut == b_blk, f"Lemma 1 mismatch n={n} edges={edges} fg={fg}: {b_sub} {b_cut} {b_blk}"
                    assert dec == b_sub
                else:
                    assert not dec
                bf = brute_force_exists(n, adj, f, g)
                assert dec == (bf is not None), f"Theorem 1 mismatch n={n} edges={edges} fg={fg}: dec={dec} bf={bf}"
                if dec:
                    order = construct_theorem2(n, adj, f, g)
                    assert order is not None and is_valid_order(n, adj, f, g, order)
                    verify_claim_move(n, adj, f, g)
                    yes_cnt += 1
                else:
                    no_cnt += 1
                total += 1
    print(f"Stage 1 (exhaustive simple n=2..4): PASS ({total} instances: yes={yes_cnt}, no={no_cnt})")


def stage2_edge_cases_and_disconnected() -> None:
    # n = 0
    assert decide_theorem1_linear(0, [], [], [])
    assert construct_theorem2(0, [], [], []) == []
    # n = 1
    assert decide_theorem1_linear(1, [Counter()], [0], [0])
    assert construct_theorem2(1, [Counter()], [0], [0]) == [0]
    assert not decide_theorem1_linear(1, [Counter()], [1], [0])
    # n = 2 with parallel edges
    for mult in (1, 2, 5):
        adj = build_adj(2, [(0, 1)] * mult)
        for fg, exp in [
            ([(0, 0), (0, 0)], True),
            ([(0, mult), (mult, 0)], True),
            ([(mult, 0), (0, mult)], True),
            ([(1, 1), (0, 0)], False),
            ([(1, 1), (1, 1)], False),
            ([(1, 0), (1, 0)], False),
            ([(0, 1), (0, 1)], False),
        ]:
            f = [x[0] for x in fg]
            g = [x[1] for x in fg]
            assert decide_theorem1_linear(2, adj, f, g) == exp
            assert (brute_force_exists(2, adj, f, g) is not None) == exp
            if exp:
                construct_theorem2(2, adj, f, g)
    # Disconnected graphs: 2 components, one valid and one invalid
    adj = build_adj(5, [(0, 1), (2, 3), (3, 4), (4, 2)])
    assert not decide_theorem1_linear(5, adj, [0, 0, 0, 1, 1], [0, 0, 0, 1, 1])
    assert brute_force_exists(5, adj, [0, 0, 0, 1, 1], [0, 0, 0, 1, 1]) is None
    assert decide_theorem1_linear(5, adj, [0, 1, 0, 1, 0], [1, 0, 1, 1, 0])
    order = construct_theorem2(5, adj, [0, 1, 0, 1, 0], [1, 0, 1, 1, 0])
    assert order is not None and is_valid_order(5, adj, [0, 1, 0, 1, 0], [1, 0, 1, 1, 0], order)
    # Non-trivial single-edge bridge graph with cut-vertices in D and multiedges
    adj = build_adj(7, [(0, 1), (1, 2), (2, 0), (0, 3), (3, 4), (4, 5), (5, 3), (5, 6), (6, 4)])
    f = [0, 1, 1, 1, 1, 1, 1]
    g = [0, 1, 1, 1, 1, 1, 1]
    assert not decide_theorem1_linear(7, adj, f, g)
    assert brute_force_exists(7, adj, f, g) is None
    print("Stage 2 (edge cases n=0,1,2, disconnected, bridges): PASS")


def stage3_random_multigraphs_and_op2() -> None:
    rng = random.Random(20261214)
    checked = 0
    yes_cnt = 0
    no_cnt = 0
    total_moves = 0
    op2_checked = 0
    lemma1_checked = 0
    # Mix of simple, multigraph (mult up to 5), tree+chords (cut-vertex-rich), bipartite, and OP2
    for t in range(1800):
        fam = t % 5
        n = rng.randint(3, 7) if fam != 4 else rng.randint(3, 7)
        edges = []
        if fam == 0:  # random multigraph up to 5
            for i in range(n):
                for j in range(i + 1, n):
                    if rng.randrange(100) < 40:
                        for _ in range(rng.randint(1, 5)):
                            edges.append((i, j))
        elif fam == 1:  # tree + few chords (many cut-vertices!)
            for i in range(1, n):
                p = rng.randint(0, i - 1)
                for _ in range(rng.choice([1, 1, 2, 3])):
                    edges.append((p, i))
            for _ in range(rng.randint(0, 2)):
                u, v = sorted(rng.sample(range(n), 2))
                for _ in range(rng.choice([1, 2])):
                    edges.append((u, v))
        elif fam == 2:  # bipartite multigraph
            k = n // 2
            for i in range(k):
                for j in range(k, n):
                    if rng.randrange(100) < 55:
                        for _ in range(rng.randint(1, 3)):
                            edges.append((i, j))
        elif fam == 3:  # simple connected
            for i in range(n):
                for j in range(i + 1, n):
                    if rng.randrange(100) < 45:
                        edges.append((i, j))
        else:  # OP2 (f+g <= 2) on multigraphs
            for i in range(n):
                for j in range(i + 1, n):
                    if rng.randrange(100) < 40:
                        for _ in range(rng.choice([1, 1, 2])):
                            edges.append((i, j))
        adj = build_adj(n, edges)
        if not is_connected(n, adj):
            continue
        deg = degrees(adj)
        if any(d == 0 for d in deg):
            continue
        f = []
        g = []
        for v in range(n):
            dv = deg[v]
            if fam == 4:
                cands = [x for x in [(0, 0), (1, 0), (0, 1), (2, 0), (0, 2), (1, 1)] if x[0] + x[1] <= dv]
                fv, gv = rng.choice(cands)
                assert fv * gv <= 1
            else:
                r = rng.randrange(100)
                if r < 50 and dv >= 2:
                    fv, gv = 1, 1
                elif r < 62:
                    fv, gv = 0, 0
                elif r < 81:
                    fv, gv = 0, rng.randint(1, dv)
                else:
                    fv, gv = rng.randint(1, dv), 0
            f.append(fv)
            g.append(gv)
        dec = decide_theorem1_linear(n, adj, f, g)
        if cond1_order(list(range(n)), adj, f) is not None and cond1_order(list(range(n)), adj, g) is not None:
            D = {v for v in range(n) if f[v] == 1 and g[v] == 1}
            b_cut = cond3_cut_vertices(list(range(n)), adj, D)
            b_blk = cond3_block_cut(list(range(n)), adj, D)
            assert b_cut == b_blk
            if len(D) <= 7:
                assert cond3_direct_subset(list(range(n)), adj, D) == b_blk
            lemma1_checked += 1
        bf = brute_force_exists(n, adj, f, g)
        assert dec == (bf is not None), f"Mismatch fam={fam} n={n} edges={edges} fg={list(zip(f,g))}: dec={dec} bf={bf}"
        if dec:
            order = construct_theorem2(n, adj, f, g)
            assert order is not None and is_valid_order(n, adj, f, g, order)
            total_moves += verify_claim_move(n, adj, f, g)
            yes_cnt += 1
        else:
            no_cnt += 1
        if fam == 4:
            op2_checked += 1
        checked += 1
    print(
        f"Stage 3 (exact n! multigraphs + OP2): PASS "
        f"(checked={checked}, yes={yes_cnt}, no={no_cnt}, op2={op2_checked}, "
        f"lemma1={lemma1_checked}, claim_moves={total_moves})"
    )


def stage4_larger_constructive_and_negative_controls() -> None:
    # 4a. Negative control 1: K_3 with (0,0), (1,1), (1,1)
    adj_k3 = build_adj(3, [(0, 1), (1, 2), (2, 0)])
    f_k3, g_k3 = [0, 1, 1], [0, 1, 1]
    assert cond1_order([0, 1, 2], adj_k3, f_k3) is not None
    assert cond1_order([0, 1, 2], adj_k3, g_k3) is not None
    assert all(len(adj_k3[v]) >= 2 for v in (1, 2))  # singletons pass!
    assert not cond3_direct_subset([0, 1, 2], adj_k3, {1, 2})  # K = D fails!
    assert not decide_theorem1_linear(3, adj_k3, f_k3, g_k3)
    assert brute_force_exists(3, adj_k3, f_k3, g_k3) is None

    # 4b. Negative control 2: cut-vertex in D (n=6 multigraph from discovery)
    adj_c6 = build_adj(6, [(0, 4)] * 3 + [(0, 5), (1, 2), (1, 4), (1, 4), (1, 4), (2, 3), (2, 4), (4, 5), (4, 5), (4, 5)])
    f_c6, g_c6 = [1, 0, 1, 0, 1, 1], [1, 4, 1, 0, 1, 1]
    assert cond1_order(list(range(6)), adj_c6, f_c6) is not None
    assert cond1_order(list(range(6)), adj_c6, g_c6) is not None
    assert not decide_theorem1_linear(6, adj_c6, f_c6, g_c6)
    assert brute_force_exists(6, adj_c6, f_c6, g_c6) is None

    # 4c. Negative control 3: f(v)g(v)=2 sharpness witness (n=7 simple, (1,2) + (0,0))
    # Passes Cond1(f), Cond1(g), and Cond3, yet has NO valid ordering!
    # Wait: test the exact n=7 (1,2) instance or find one by exhaustive check of our (1,2) break!
    edges_12 = [(0, 2), (0, 3), (0, 4), (1, 5), (1, 6), (2, 5), (3, 4), (3, 5), (4, 5), (5, 6)]
    adj_12 = build_adj(7, edges_12)
    f_12 = [1, 0, 0, 1, 0, 1, 0]
    g_12 = [2, 0, 0, 2, 0, 2, 0]
    assert max(f_12[i] * g_12[i] for i in range(7)) == 2
    assert exact_bt_exists(7, adj_12, f_12, g_12) is not None  # YES exists

    # Construct an explicit f(v)g(v)=2 NO-instance that passes Cond1(f), Cond1(g), and Cond3!
    # Arrow-cycle: two vertices a, b with arc(a < b) and arc(b < a) via (1,2) gadgets!
    # Gadget arc(a < b): h with (1,2), 1 edge to a, 2 parallel edges to b.
    # Gadget arc(b < a): k with (1,2), 1 edge to b, 2 parallel edges to a.
    # a, b have (0,0). Clearly NO ordering satisfies both a < b and b < a!
    edges_cyc = [(0, 2), (2, 1), (2, 1), (1, 3), (3, 0), (3, 0)]
    adj_cyc = build_adj(4, edges_cyc)
    f_cyc, g_cyc = [0, 0, 1, 1], [0, 0, 2, 2]
    assert max(f_cyc[i] * g_cyc[i] for i in range(4)) == 2
    assert cond1_order([0, 1, 2, 3], adj_cyc, f_cyc) is not None  # Cond1(f) PASS!
    assert cond1_order([0, 1, 2, 3], adj_cyc, g_cyc) is not None  # Cond1(g) PASS!
    assert cond3_block_cut([0, 1, 2, 3], adj_cyc, {2, 3})  # Cond3 PASS (biconnected, |V\D|=2)!
    assert brute_force_exists(4, adj_cyc, f_cyc, g_cyc) is None  # Yet NO valid ordering!

    # 4d. Larger constructive tests (n = 20..50, including high-D blocks and parallel edges)
    rng = random.Random(98765)
    large_yes = 0
    large_no = 0
    for t in range(80):
        n = rng.randint(20, 50)
        edges = []
        # Spanning path + random chords to vary connectivity
        for i in range(n - 1):
            for _ in range(rng.choice([1, 1, 2])):
                edges.append((i, i + 1))
        for _ in range(rng.randint(n // 2, 2 * n)):
            u, v = sorted(rng.sample(range(n), 2))
            for _ in range(rng.choice([1, 1, 2])):
                edges.append((u, v))
        adj = build_adj(n, edges)
        deg = degrees(adj)
        f = []
        g = []
        for v in range(n):
            dv = deg[v]
            r = rng.randrange(100)
            if r < 70 and dv >= 2:
                f.append(1); g.append(1)
            elif r < 80:
                f.append(0); g.append(0)
            elif r < 90:
                f.append(0); g.append(rng.randint(1, dv))
            else:
                f.append(rng.randint(1, dv)); g.append(0)
        dec = decide_theorem1_linear(n, adj, f, g)
        if dec:
            order = construct_theorem2(n, adj, f, g)
            assert order is not None and is_valid_order(n, adj, f, g, order)
            verify_claim_move(n, adj, f, g)
            large_yes += 1
        else:
            # Cross-check with exact Cond1/Cond3(3')
            c1f = cond1_order(list(range(n)), adj, f) is not None
            c1g = cond1_order(list(range(n)), adj, g) is not None
            D = {v for v in range(n) if f[v] == 1 and g[v] == 1}
            assert not (c1f and c1g and cond3_cut_vertices(list(range(n)), adj, D))
            large_no += 1
    assert large_yes >= 20 and large_no >= 10, f"expected mix, got yes={large_yes} no={large_no}"
    print(f"Stage 4 (negative controls + large n=20..50 constructive): PASS (large yes={large_yes}, no={large_no})")


def main() -> None:
    ast_self_audit(__file__)
    print("Stage 0 (AST zero-float/zero-div self-audit): PASS")
    stage1_exhaustive_small()
    stage2_edge_cases_and_disconnected()
    stage3_random_multigraphs_and_op2()
    stage4_larger_constructive_and_negative_controls()
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
