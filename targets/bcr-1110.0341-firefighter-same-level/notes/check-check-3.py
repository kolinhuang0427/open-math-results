"""Independent zero-float & CP-SAT verifier for targets/bcr-1110.0341-firefighter-same-level/PROOF.md.

Written strictly from primary source (arXiv:1110.0341v2, dam.tex) and PROOF.md
before reading verify.py. Uses only Python stdlib int + ortools CP-SAT (zero floats, zero /).
"""

from collections import deque
from ortools.sat.python import cp_model


def pad_tree(n: int, edges: list[tuple[int, int]], s: int, b: int):
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    dist = [-1] * n
    dist[s] = 0
    dq = deque([s])
    while dq:
        u = dq.popleft()
        for w in adj[u]:
            if dist[w] == -1:
                dist[w] = dist[u] + 1
                dq.append(w)
    assert all(d >= 0 for d in dist)
    assert len(adj[s]) >= 2
    S = sorted([v for v in range(n) if len(adj[v]) == 1])
    assert s not in S
    h = max(dist)
    H = h + 1
    K = b * H + n + 1

    nxt = n
    edges_p = list(edges)
    s_leaf_p = []
    for ell in S:
        L_ell = H - dist[ell]
        assert 1 <= L_ell <= h
        for _ in range(K):
            prev = ell
            for _step in range(L_ell):
                u = nxt
                nxt += 1
                edges_p.append((prev, u))
                prev = u
            s_leaf_p.append(prev)
    N_new = nxt - n
    assert nxt <= n + n * K * h

    # Verify Lemma 1: tree, deg(s)>=2, leaves == s_leaf_p, all at exact distance H from s
    assert len(edges_p) == nxt - 1
    adj_p = [[] for _ in range(nxt)]
    for u, v in edges_p:
        adj_p[u].append(v)
        adj_p[v].append(u)
    dist_p = [-1] * nxt
    dist_p[s] = 0
    dq = deque([s])
    while dq:
        u = dq.popleft()
        for w in adj_p[u]:
            if dist_p[w] == -1:
                dist_p[w] = dist_p[u] + 1
                dq.append(w)
    assert all(d >= 0 for d in dist_p)
    assert len(adj_p[s]) >= 2
    actual_leaves = sorted([v for v in range(nxt) if len(adj_p[v]) == 1])
    assert actual_leaves == sorted(s_leaf_p)
    assert all(dist_p[v] == H for v in actual_leaves)
    return nxt, edges_p, S, s_leaf_p, N_new, H, K


def solve_firefighter_cpsat(n: int, edges: list[tuple[int, int]], s: int, b: int, target: set[int]):
    """Zero-assumption exact CP-SAT solver for maximum saved vertices in target on raw tree (n, edges).

    On a rooted tree, a vertex v is saved iff some vertex on the path s->v is protected
    strictly before fire arrives at it, i.e., at some step t in {1, ..., dist(s, v)}.
    (And defending a vertex at step t <= dist(s, v) is valid iff no ancestor was protected earlier;
     dropping any redundant later protection preserves feasibility and saved set, so simple constraint
     sum_v p[v, t] <= b and saved[v] <= sum_{u on s..v, u!=s} sum_{t=1..dist(s, u)} p[u, t] is EXACT!)
    """
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    dist = [-1] * n
    par = [-1] * n
    dist[s] = 0
    dq = deque([s])
    while dq:
        u = dq.popleft()
        for w in adj[u]:
            if dist[w] == -1:
                dist[w] = dist[u] + 1
                par[w] = u
                dq.append(w)
    H = max(dist)
    model = cp_model.CpModel()
    # p[v, t] = vertex v protected at step t in 1..dist[v]
    p = {}
    for t in range(1, H + 1):
        step_vs = []
        for v in range(n):
            if v != s and dist[v] >= t:
                bv = model.NewBoolVar(f"p_{v}_{t}")
                p[(v, t)] = bv
                step_vs.append(bv)
        if step_vs:
            model.Add(sum(step_vs) <= b)
    # Each vertex protected at most once
    for v in range(n):
        if v != s:
            model.Add(sum(p[(v, t)] for t in range(1, dist[v] + 1)) <= 1)
    # saved[v] for v in target
    saved = {}
    for v in sorted(target):
        if v == s:
            sv = model.NewConstant(0)
            saved[v] = sv
            continue
        ancs = []
        cur = v
        while cur != s:
            ancs.append(cur)
            cur = par[cur]
        sv = model.NewBoolVar(f"sv_{v}")
        model.Add(sv <= sum(p[(u, t)] for u in ancs for t in range(1, dist[u] + 1)))
        saved[v] = sv
    model.Maximize(sum(saved.values()))
    solver = cp_model.CpSolver()
    st = solver.Solve(model)
    assert st == cp_model.OPTIMAL
    return int(solver.ObjectiveValue())


def sim_strategy(n: int, edges: list[tuple[int, int]], s: int, b: int, sched: dict[int, list[int]]):
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    burned = {s}
    protected = set()
    max_t = max(sched.keys(), default=0)
    for t in range(1, max_t + n + 1):
        phi = sched.get(t, [])
        assert len(phi) <= b
        for v in phi:
            assert v not in burned and v not in protected
            protected.add(v)
        new_burn = set()
        for u in burned:
            for w in adj[u]:
                if w not in burned and w not in protected:
                    new_burn.add(w)
        if not new_burn:
            break
        burned |= new_burn
    return set(range(n)) - burned


def main():
    # Small mixed-depth rooted trees tested with ZERO reduction assumptions on raw unreduced T'!
    # (1) Y-like tree, b=1: s=0, children 1 (leaf, d=1) and 2 (child 3, d=2) -> 1-Save is YES (protect 1 at t=1, wait: 2 burns at t=1, then protect 3 at t=2 -> saves BOTH 1 and 3!)
    # (2) 3-branch tree, b=1: s=0, children 1 (leaf), 2 (leaf), 3 (leaf) -> 1-Save is NO!
    # (3) 4-branch mixed tree, b=2: s=0, leaves 1,2,3 and path 4-5 -> 2-Save is YES (protect 1,2 at t=1; wait 3 burns at t=1 -> NO!)
    # (4) 3-branch mixed tree, b=2: s=0, leaves 1,2 and path 3-4-5 -> 2-Save is YES (protect 1,2 at t=1, protect 4 at t=2 -> saves 1,2,5!)
    # (5) b=2 NO tree: s=0, path 1-2, 1-3, 4-5, 4-6, 7-8 (3 branches at d=1) -> 2-Save is NO!
    tests = [
        ("b1_YES_mixed", 4, [(0, 1), (0, 2), (2, 3)], 0, 1, True),
        ("b1_NO_3leaf", 4, [(0, 1), (0, 2), (0, 3)], 0, 1, False),
        ("b1_NO_mixed", 5, [(0, 1), (0, 2), (0, 3), (3, 4)], 0, 1, False),
        ("b1_YES_deep", 6, [(0, 1), (0, 2), (2, 3), (3, 4), (4, 5)], 0, 1, True),
        ("b2_YES_mixed", 6, [(0, 1), (0, 2), (0, 3), (3, 4), (4, 5)], 0, 2, True),
        ("b2_NO_3leaf", 4, [(0, 1), (0, 2), (0, 3)], 0, 2, False),
        ("b2_NO_mixed", 6, [(0, 1), (0, 2), (0, 3), (0, 4), (4, 5)], 0, 2, False),
    ]
    for name, n, es, s, b, exp_yes in tests:
        np, esp, S, s_leaf_p, N_new, H, K = pad_tree(n, es, s, b)
        orig_max = solve_firefighter_cpsat(n, es, s, b, set(S))
        assert (orig_max == len(S)) == exp_yes
        # Test exact raw T' CP-SAT for BOTH S'=S'_leaf AND S'=V(T')!
        opt_leaf = solve_firefighter_cpsat(np, esp, s, b, set(s_leaf_p))
        opt_all = solve_firefighter_cpsat(np, esp, s, b, set(range(np)))
        if exp_yes:
            assert opt_leaf == len(s_leaf_p)
            assert opt_all >= N_new
        else:
            assert opt_leaf <= len(s_leaf_p) - (n + 1)
            assert opt_all <= N_new - 2
        print(f"  CP-SAT raw T' {name} (b={b}, n={n} -> n'={np}, H={H}): leaf={opt_leaf}/{len(s_leaf_p)}, all={opt_all} vs N_new={N_new} PASS")

    # Literal simulation check on b1_YES_mixed and b2_YES_mixed
    np1, esp1, _, sl1, N1, _, _ = pad_tree(4, [(0, 1), (0, 2), (2, 3)], 0, 1)
    saved1 = sim_strategy(np1, esp1, 0, 1, {1: [1], 2: [3]})
    assert set(sl1) <= saved1 and len(saved1) >= N1
    np2, esp2, _, sl2, N2, _, _ = pad_tree(6, [(0, 1), (0, 2), (0, 3), (3, 4), (4, 5)], 0, 2)
    saved2 = sim_strategy(np2, esp2, 0, 2, {1: [1, 2], 2: [4]})
    assert set(sl2) <= saved2 and len(saved2) >= N2
    print("  Literal step-by-step burn simulations: PASS")
    print("CHECK-3 ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
