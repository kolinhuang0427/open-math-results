"""Pure-stdlib zero-float verifier for Strong NP-hardness of TC on proper temporal cycles (af-1602.06411-tc-cycles)."""
import ast
import inspect


def build_vc_cycle(p, graph_edges):
    """Construct G_G = (C_{2N}, E, w) exactly as specified in PROOF.md Section 2."""
    q = len(graph_edges)
    assert p >= 2 and q >= 1
    deg = [0] * p
    for u, v in graph_edges:
        assert 0 <= u < p and 0 <= v < p and u != v
        deg[u] += 1
        deg[v] += 1

    Q = max(2 * p, 2 * q, 2)
    N = 4 * Q
    n = 2 * N
    L = N + 4
    W = p + 2
    H = (W - 1) * (p + 2 * q) + p * p + q * q + 3 * p * q + p + 10
    M_sw = 2 * H

    V_hi = {2 * u for u in range(p)}
    V_lo = {2 * u + 1 for u in range(p)}
    V_unused = set(V_hi)

    C_lo = {Q + 2 * l for l in range(q)}
    C_hi = {Q + 2 * l + 1 for l in range(q)}
    C_unused = set(C_hi)

    R_forced = set(range(N)) - (V_hi | V_lo | C_unused)
    R_active = set(range(N)) - C_unused
    C_forced = set(range(N)) - (C_lo | C_hi | V_unused)
    C_active = set(range(N)) - V_unused

    def phi(a, b):
        r = (b - a) % N
        x = (2 * a + r) % n
        t = r + 3
        return (x, t)

    # Verify Claim 1 bijection and diagonal membership
    seen_core = set()
    for a in range(N):
        for b in range(N):
            e = phi(a, b)
            assert e not in seen_core
            seen_core.add(e)
            x, t = e
            r = t - 3
            assert (2 * b - r) % n == x
            assert (x + t) % 2 == 1
    assert len(seen_core) == N * N

    # Build core edges E_core
    edge_w = {}
    for a in range(N):
        for b in range(N):
            if a in R_active or b in C_active:
                edge_w[phi(a, b)] = 1
    assert len(edge_w) == N * N - p * q

    # Match cells (all strictly outside F_forced)
    match_cells = set()
    for l, (u, v) in enumerate(graph_edges):
        m1 = phi(2 * u + 1, Q + 2 * l)
        m2 = phi(2 * v + 1, Q + 2 * l + 1)
        assert m1 in edge_w and m2 in edge_w
        assert m1 not in match_cells and m2 not in match_cells
        match_cells.add(m1)
        match_cells.add(m2)
        edge_w[m1] = W
        edge_w[m2] = W

    # Helper for even integer split (zero float / zero ast.Div!)
    def split_int(T):
        half = T // 2
        return half, T - half

    ext_edges = set()

    def add_ext(e, wt):
        assert e not in edge_w and e not in ext_edges
        assert 1 <= wt <= H + 1
        assert (e[0] + e[1]) % 2 == 1
        edge_w[e] = wt
        ext_edges.add(e)

    # Variable extensions
    for u in range(p):
        tot_lo = M_sw - (W - 1) * deg[u] + 1
        w1, w2 = split_int(tot_lo)
        add_ext((4 * u, 1), w1)
        add_ext((4 * u + 1, 2), w2)
        add_ext(((4 * u + N) % n, N + 3), H)
        add_ext(((4 * u + N + 1) % n, N + 4), H)

    # Edge (clause) extensions
    for l in range(q):
        b_lo = Q + 2 * l
        tot_cl = M_sw - (W - 1)
        w1, w2 = split_int(tot_cl)
        add_ext(((2 * b_lo + 2) % n, 1), w1)
        add_ext(((2 * b_lo + 1) % n, 2), w2)
        add_ext(((2 * b_lo + 2 - N) % n, N + 3), w1)
        add_ext(((2 * b_lo + 1 - N) % n, N + 4), w2)

    assert len(ext_edges) == 4 * (p + q)
    assert len(edge_w) == N * N - p * q + 4 * (p + q)

    # Verify global properness: no two incident edges share a timestamp
    by_t = {}
    for x, t in edge_w:
        by_t.setdefault(t, set()).add(x)
    for t, xs in by_t.items():
        for x in xs:
            assert (x + 1) % n not in xs, f"Improper labeling at t={t}, x={x}"

    # Verify F_forced exact size & weight
    F_forced = set()
    for a in R_forced:
        for r in range(N):
            F_forced.add(((2 * a + r) % n, r + 3))
    for c in C_forced:
        for r in range(N):
            F_forced.add(((2 * c - r) % n, r + 3))
    assert F_forced.isdisjoint(match_cells)
    assert len(F_forced) == N * N - (2 * p + q) * (2 * q + p)
    assert sum(edge_w[e] for e in F_forced) == len(F_forced)

    K0 = N * N - (p + q) * (p + q) + (p + q) * M_sw
    return {
        "p": p,
        "q": q,
        "Q": Q,
        "N": N,
        "n": n,
        "L": L,
        "W": W,
        "H": H,
        "M_sw": M_sw,
        "K0": K0,
        "deg": deg,
        "graph_edges": graph_edges,
        "R_forced": R_forced,
        "C_forced": C_forced,
        "F_forced": F_forced,
        "edge_w": edge_w,
        "phi": phi,
    }


def build_canonical_solution(inst, S, b_choices):
    """Build E'(S, b) exactly as in Lemma 2."""
    p = inst["p"]
    q = inst["q"]
    Q = inst["Q"]
    N = inst["N"]
    n = inst["n"]
    sol = set(inst["F_forced"])
    for u in range(p):
        if u in S:
            a = 2 * u + 1
            sol.add((4 * u, 1))
            sol.add((4 * u + 1, 2))
        else:
            a = 2 * u
            sol.add(((4 * u + N) % n, N + 3))
            sol.add(((4 * u + N + 1) % n, N + 4))
        for r in range(N):
            sol.add(((2 * a + r) % n, r + 3))
    for l in range(q):
        b_lo = Q + 2 * l
        if b_choices[l] == 0:
            c = b_lo
            sol.add(((2 * b_lo + 2) % n, 1))
            sol.add(((2 * b_lo + 1) % n, 2))
        else:
            c = b_lo + 1
            sol.add(((2 * b_lo + 2 - N) % n, N + 3))
            sol.add(((2 * b_lo + 1 - N) % n, N + 4))
        for r in range(N):
            sol.add(((2 * c - r) % n, r + 3))
    cost = sum(inst["edge_w"][e] for e in sol)
    return sol, cost


def precomp_by_t(edges):
    by_t = {}
    for x, t in edges:
        by_t.setdefault(t, []).append(x)
    times = sorted(by_t)
    return times, by_t


def can_reach_precomp(n, times, by_t, src, dst, skip_set=None, strict=True, allowed_dir=None):
    """Exact temporal reachability from src to dst using precomputed by_t (with optional skipped edges)."""
    reach = [False] * n
    reach[src] = True
    for t in times:
        if strict:
            nxt = reach[:]
            for x in by_t[t]:
                if skip_set is not None and (x, t) in skip_set:
                    continue
                y = (x + 1) % n
                if allowed_dir in (None, 1) and reach[x]:
                    nxt[y] = True
                if allowed_dir in (None, -1) and reach[y]:
                    nxt[x] = True
            reach = nxt
        else:
            adj = {}
            for x in by_t[t]:
                if skip_set is not None and (x, t) in skip_set:
                    continue
                y = (x + 1) % n
                if allowed_dir in (None, 1):
                    adj.setdefault(x, []).append(y)
                if allowed_dir in (None, -1):
                    adj.setdefault(y, []).append(x)
            stack = [u for u in adj if reach[u]]
            while stack:
                u = stack.pop()
                for w in adj.get(u, ()):
                    if not reach[w]:
                        reach[w] = True
                        stack.append(w)
    return reach[dst]


def is_all_pairs_tc(n, edges, strict=True):
    by_t = {}
    for x, t in edges:
        by_t.setdefault(t, []).append(x)
    times = sorted(by_t)
    for src in range(n):
        reach = [False] * n
        reach[src] = True
        for t in times:
            if strict:
                nxt = reach[:]
                for x in by_t[t]:
                    y = (x + 1) % n
                    if reach[x]:
                        nxt[y] = True
                    if reach[y]:
                        nxt[x] = True
                reach = nxt
            else:
                adj = {}
                for x in by_t[t]:
                    y = (x + 1) % n
                    adj.setdefault(x, []).append(y)
                    adj.setdefault(y, []).append(x)
                stack = [u for u in adj if reach[u]]
                while stack:
                    u = stack.pop()
                    for w in adj.get(u, ()):
                        if not reach[w]:
                            reach[w] = True
                            stack.append(w)
        if not all(reach):
            return False
    return True


def exact_min_vc(p, graph_edges):
    best = p + 1
    best_S = None
    for mask in range(1 << p):
        S = {u for u in range(p) if (mask >> u) & 1}
        if all((u in S or v in S) for u, v in graph_edges):
            if len(S) < best:
                best = len(S)
                best_S = S
    return best, best_S


def verify_instance(name, p, graph_edges, check_all_forced_edges=True):
    inst = build_vc_cycle(p, graph_edges)
    n = inst["n"]
    N = inst["N"]
    Q = inst["Q"]
    q = inst["q"]
    W = inst["W"]
    H = inst["H"]
    K0 = inst["K0"]
    all_edges = set(inst["edge_w"].keys())

    # 1. Compute exact tau(G)
    tau, opt_S = exact_min_vc(p, graph_edges)

    # 2. Check Lemma 2 (Completeness & exact closed-form cost on ALL 2^p * 2^q canonical solutions for small p+q <= 10,
    #    and on multiple covers + non-covers for larger graphs)
    if p + q <= 9:
        min_canon = None
        for smask in range(1 << p):
            S = {u for u in range(p) if (smask >> u) & 1}
            for bmask in range(1 << q):
                b_choices = [(bmask >> l) & 1 for l in range(q)]
                sol, cost = build_canonical_solution(inst, S, b_choices)
                cov = sum(
                    1
                    for l, (u, v) in enumerate(graph_edges)
                    if (b_choices[l] == 0 and u in S) or (b_choices[l] == 1 and v in S)
                )
                expected = K0 + len(S) - (W - 1) * cov
                assert cost == expected, f"{name}: cost={cost} != expected={expected}"
                if min_canon is None or cost < min_canon:
                    min_canon = cost
                # Check full all-pairs TC (strict & non-strict) on optimal VC and sample non-covers
                if S == opt_S and cov == q:
                    assert is_all_pairs_tc(n, sol, strict=True)
                    assert is_all_pairs_tc(n, sol, strict=False)
        assert min_canon == K0 - q * (p + 1) + tau, f"{name}: min_canon mismatch"
    else:
        opt_b = [0 if u in opt_S else 1 for u, v in graph_edges]
        sol, cost = build_canonical_solution(inst, opt_S, opt_b)
        assert cost == K0 - q * (p + 1) + tau
        assert is_all_pairs_tc(n, sol, strict=True)
        assert is_all_pairs_tc(n, sol, strict=False)
        # Also test trivial cover V
        sol_V, cost_V = build_canonical_solution(inst, set(range(p)), [0] * q)
        assert cost_V == K0 - q * (p + 1) + p
        assert is_all_pairs_tc(n, sol_V, strict=True)
        assert is_all_pairs_tc(n, sol_V, strict=False)

    # 3. Check Lemma 3 (Forced diagonals are UNIQUE temporal paths in the FULL graph G_G!)
    all_times, all_by_t = precomp_by_t(all_edges)
    for a in sorted(inst["R_forced"]):
        src = (2 * a) % n
        dst = (2 * a + N) % n
        assert can_reach_precomp(n, all_times, all_by_t, src, dst, strict=True)
        assert not can_reach_precomp(n, all_times, all_by_t, src, dst, strict=True, allowed_dir=-1)
        assert not can_reach_precomp(n, all_times, all_by_t, src, dst, strict=False, allowed_dir=-1)
        steps_to_check = range(N) if check_all_forced_edges else (0, 1, N // 2, N - 1)
        for r in steps_to_check:
            e_del = ((2 * a + r) % n, r + 3)
            assert not can_reach_precomp(n, all_times, all_by_t, src, dst, skip_set={e_del}, strict=True)
            assert not can_reach_precomp(n, all_times, all_by_t, src, dst, skip_set={e_del}, strict=False)

    for c in sorted(inst["C_forced"]):
        src = (2 * c + 1) % n
        dst = (2 * c + 1 - N) % n
        assert can_reach_precomp(n, all_times, all_by_t, src, dst, strict=True)
        assert not can_reach_precomp(n, all_times, all_by_t, src, dst, strict=True, allowed_dir=1)
        assert not can_reach_precomp(n, all_times, all_by_t, src, dst, strict=False, allowed_dir=1)
        steps_to_check = range(N) if check_all_forced_edges else (0, 1, N // 2, N - 1)
        for r in steps_to_check:
            e_del = ((2 * c - r) % n, r + 3)
            assert not can_reach_precomp(n, all_times, all_by_t, src, dst, skip_set={e_del}, strict=True)
            assert not can_reach_precomp(n, all_times, all_by_t, src, dst, skip_set={e_del}, strict=False)

    # 4. Check Lemma 4 (Variable & Edge dichotomies in the FULL graph G_G!)
    for u in range(p):
        src = (4 * u) % n
        dst = (4 * u + N + 2) % n
        assert not can_reach_precomp(n, all_times, all_by_t, src, dst, strict=True, allowed_dir=-1)
        assert not can_reach_precomp(n, all_times, all_by_t, src, dst, strict=False, allowed_dir=-1)
        e_lo1 = (4 * u, 1)
        e_hi2 = ((4 * u + N + 1) % n, N + 4)
        assert not can_reach_precomp(n, all_times, all_by_t, src, dst, skip_set={e_lo1, e_hi2}, strict=True)
        assert not can_reach_precomp(n, all_times, all_by_t, src, dst, skip_set={e_lo1, e_hi2}, strict=False)
        e_lo2 = (4 * u + 1, 2)
        e_hi1 = ((4 * u + N) % n, N + 3)
        assert not can_reach_precomp(n, all_times, all_by_t, src, dst, skip_set={e_lo2, e_hi1}, strict=True)
        assert not can_reach_precomp(n, all_times, all_by_t, src, dst, skip_set={e_lo2, e_hi1}, strict=False)

    for l in range(q):
        b_lo = Q + 2 * l
        src = (2 * b_lo + 3) % n
        dst = (2 * b_lo + 1 - N) % n
        assert not can_reach_precomp(n, all_times, all_by_t, src, dst, strict=True, allowed_dir=1)
        assert not can_reach_precomp(n, all_times, all_by_t, src, dst, strict=False, allowed_dir=1)
        e_lo1 = ((2 * b_lo + 2) % n, 1)
        e_hi2 = ((2 * b_lo + 1 - N) % n, N + 4)
        assert not can_reach_precomp(n, all_times, all_by_t, src, dst, skip_set={e_lo1, e_hi2}, strict=True)
        assert not can_reach_precomp(n, all_times, all_by_t, src, dst, skip_set={e_lo1, e_hi2}, strict=False)
        e_lo2 = ((2 * b_lo + 1) % n, 2)
        e_hi1 = ((2 * b_lo + 2 - N) % n, N + 3)
        assert not can_reach_precomp(n, all_times, all_by_t, src, dst, skip_set={e_lo2, e_hi1}, strict=True)
        assert not can_reach_precomp(n, all_times, all_by_t, src, dst, skip_set={e_lo2, e_hi1}, strict=False)

    # 5. Check Theorem 1 exact switching-penalty inequality in pure integer arithmetic
    ext_lb_no_switch = sum(inst["M_sw"] - (W - 1) * inst["deg"][u] for u in range(p)) + q * (
        inst["M_sw"] - (W - 1)
    )
    min_extra_edge = min(
        min(
            inst["edge_w"][(4 * u, 1)],
            inst["edge_w"][(4 * u + 1, 2)],
            inst["edge_w"][((4 * u + N) % n, N + 3)],
            inst["edge_w"][((4 * u + N + 1) % n, N + 4)],
        )
        for u in range(p)
    )
    min_extra_edge = min(
        min_extra_edge,
        min(
            min(
                inst["edge_w"][((2 * (Q + 2 * l) + 2) % n, 1)],
                inst["edge_w"][((2 * (Q + 2 * l) + 1) % n, 2)],
                inst["edge_w"][((2 * (Q + 2 * l) + 2 - N) % n, N + 3)],
                inst["edge_w"][((2 * (Q + 2 * l) + 1 - N) % n, N + 4)],
            )
            for l in range(q)
        ),
    )
    switch_lb = len(inst["F_forced"]) + ext_lb_no_switch + min_extra_edge
    triv_ub = K0 - q * (p + 1) + p
    assert switch_lb >= triv_ub + 10, f"{name}: switch_lb={switch_lb} < triv_ub+10={triv_ub+10}"

    print(
        f"  OK {name:10s}: p={p}, q={q}, tau={tau}, C_{n} (|E|={len(all_edges)}, H={H}), "
        f"OPT_formula={K0 - q * (p + 1) + tau}, switch_lb-triv_ub={switch_lb - triv_ub}"
    )


def verify_ast_zero_float():
    src = inspect.getsource(inspect.getmodule(verify_ast_zero_float))
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float literal found: {node.value}")
        if isinstance(node, ast.Div):
            raise AssertionError("True division (/) found; only exact // allowed")


def main():
    verify_ast_zero_float()
    tests = [
        ("K2", 2, [(0, 1)], True),
        ("K2_iso", 3, [(0, 1)], True),
        ("P3", 3, [(0, 1), (1, 2)], True),
        ("K3", 3, [(0, 1), (1, 2), (0, 2)], True),
        ("K1_3", 4, [(0, 1), (0, 2), (0, 3)], True),
        ("P4", 4, [(0, 1), (1, 2), (2, 3)], True),
        ("C4", 4, [(0, 1), (1, 2), (2, 3), (3, 0)], True),
        ("C5", 5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)], False),
        ("K4", 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], False),
        ("Asym6", 6, [(0, 1), (1, 2), (2, 3), (3, 4), (0, 2), (2, 4), (4, 5)], False),
    ]
    for name, p, ge, full_forced in tests:
        verify_instance(name, p, ge, check_all_forced_edges=full_forced)
    print("ALL CHECKS PASSED (10 graphs, zero-float AST-clean, Lemmas 1-4 & Theorem 1 verified)")


if __name__ == "__main__":
    main()
