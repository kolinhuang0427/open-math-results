"""Exact zero-float verifier for menton-1206.2111-ppvc-npc.

Checks Theorem 1 (Clique -> PPVC onto simple oriented digraphs, valid for
every deleting limit 2rn - 2r <= k <= |V|) and Corollary 1 (MI-PPVC and
C-PPVC specializations from arXiv:2405.08956v1) with pure-stdlib integer
arithmetic and zero floating-point operations.
"""

from collections import deque
from itertools import combinations
import random


def build_ppvc_instance(n, edges, r, budget_mode="tight"):
    """Build the reduction digraph G = (V, E), terminals (s, t), budget k,
    and vertex layer map from undirected graph H0 = ([n], edges) and r >= 0.
    """
    edge_set = set()
    for a, b in edges:
        if a == b:
            raise ValueError("self-loop in H0")
        edge_set.add((a, b) if a < b else (b, a))

    if r == 0 or (r == 1 and n == 1):
        # Fixed YES instance (simple oriented digraph, k = 1 = |V| - 2).
        verts = ["t", "x", "s"]
        arcs = [("t", "x"), ("x", "s")]
        layers = {"t": 0, "x": 1, "s": 2}
        k = 1 if budget_mode != "all" else len(verts)
        return verts, arcs, "s", "t", k, layers, True

    if r > n:
        # Fixed NO instance (simple oriented digraph, k = 1).
        verts = ["s", "t"]
        arcs = [("s", "t")]
        layers = {"s": 0, "t": 1}
        k = 1 if budget_mode != "all" else len(verts)
        return verts, arcs, "s", "t", k, layers, True

    verts = []
    layers = {}

    def add_v(name, layer):
        verts.append(name)
        layers[name] = layer

    add_v("t", 0)
    add_v("u_start", 1)
    for alpha in range(1, r + 1):
        for i in range(1, n + 1):
            add_v(f"u_{alpha}_{i}", 1 + alpha)
    add_v("mid", r + 2)
    for beta in range(1, r + 1):
        for j in range(1, n + 1):
            add_v(f"w_{beta}_{j}", r + 2 + beta)
    add_v("w_end", 2 * r + 3)
    add_v("s", 2 * r + 4)

    fwd = []
    fwd.append(("t", "u_start"))
    for i in range(1, n + 1):
        fwd.append(("u_start", f"u_1_{i}"))
    for alpha in range(1, r):
        for i in range(1, n + 1):
            for ip in range(i + 1, n + 1):
                fwd.append((f"u_{alpha}_{i}", f"u_{alpha + 1}_{ip}"))
    for i in range(1, n + 1):
        fwd.append((f"u_{r}_{i}", "mid"))
    for j in range(1, n + 1):
        fwd.append(("mid", f"w_1_{j}"))
    for beta in range(1, r):
        for j in range(1, n + 1):
            for jp in range(j + 1, n + 1):
                fwd.append((f"w_{beta}_{j}", f"w_{beta + 1}_{jp}"))
    for j in range(1, n + 1):
        fwd.append((f"w_{r}_{j}", "w_end"))
    fwd.append(("w_end", "s"))

    back = []
    for beta in range(1, r + 1):
        for j in range(1, n + 1):
            back.append(("s", f"w_{beta}_{j}"))
    for alpha in range(1, r + 1):
        for i in range(1, n + 1):
            back.append((f"u_{alpha}_{i}", "t"))
    for alpha in range(1, r + 1):
        for beta in range(1, r + 1):
            for i in range(1, n + 1):
                for j in range(1, n + 1):
                    if alpha == beta:
                        if i != j:
                            back.append((f"w_{beta}_{j}", f"u_{alpha}_{i}"))
                    else:
                        pair = (i, j) if i < j else (j, i)
                        if i == j or pair not in edge_set:
                            back.append((f"w_{beta}_{j}", f"u_{alpha}_{i}"))

    arcs = fwd + back
    k_tight = 2 * r * n - 2 * r
    if budget_mode == "tight":
        k = k_tight
    elif budget_mode == "vacuous":
        k = len(verts) - 2
    elif budget_mode == "all":
        k = len(verts)
    else:
        raise ValueError(f"unknown budget_mode: {budget_mode}")

    return verts, arcs, "s", "t", k, layers, False


def check_structural_invariants(n, edges, r, verts, arcs, s, t, k, layers, trivial):
    """Assert simple, oriented (zero 2-cycles), exact |V|, exact |E|, and layer jumps."""
    assert s != t
    assert s in layers and t in layers
    vset = set(verts)
    assert len(vset) == len(verts), "duplicate vertex"

    arc_set = set(arcs)
    assert len(arc_set) == len(arcs), "parallel edge detected"
    for a, b in arcs:
        assert a in vset and b in vset
        assert a != b, f"self-loop {a}"
        assert (b, a) not in arc_set, f"2-cycle between {a} and {b}"

    if not trivial:
        m = len({(a, b) if a < b else (b, a) for a, b in edges})
        expected_v = 2 * r * n + 5
        expected_fwd = 2 + 4 * n + (r - 1) * n * (n - 1)
        expected_back = 2 * r * n + r * n * (n - 1) + r * (r - 1) * (n * n - 2 * m)
        assert len(verts) == expected_v, (len(verts), expected_v)
        assert len(arcs) == expected_fwd + expected_back, (len(arcs), expected_fwd + expected_back)
        assert k >= 2 or (r == 1 and n == 1 and k >= 0)
        for a, b in arcs:
            diff = layers[b] - layers[a]
            assert diff == 1 or diff <= -2, f"unexpected layer jump {diff} on {(a, b)}"


def make_adj(verts, arcs):
    adj = {v: [] for v in verts}
    for a, b in arcs:
        adj[a].append(b)
    return adj


def reachable(adj, src, dst, removed):
    if src in removed or dst in removed:
        return False
    seen = {src}
    q = deque([src])
    while q:
        u = q.popleft()
        if u == dst:
            return True
        for v in adj[u]:
            if v not in removed and v not in seen:
                seen.add(v)
                q.append(v)
    return False


def is_valid_ppvc(adj, s, t, removed):
    return reachable(adj, t, s, removed) and not reachable(adj, s, t, removed)


def has_clique(n, edges, r):
    if r == 0:
        return ()
    if r > n:
        return None
    edge_set = {(a, b) if a < b else (b, a) for a, b in edges}
    for comb in combinations(range(1, n + 1), r):
        ok = True
        for idx_a in range(r):
            for idx_b in range(idx_a + 1, r):
                if (comb[idx_a], comb[idx_b]) not in edge_set:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            return comb
    return None


def solve_ppvc_bruteforce_subsets(verts, arcs, s, t, k):
    """Exact solver enumerating ALL subsets V' <= V \\ {s, t} with |V'| <= k."""
    adj = make_adj(verts, arcs)
    others = [v for v in verts if v != s and v != t]
    max_sz = min(k, len(others))
    for sz in range(max_sz + 1):
        for comb in combinations(others, sz):
            rem = set(comb)
            if is_valid_ppvc(adj, s, t, rem):
                return rem
    return None


def solve_ppvc_unrestricted_simple_paths(verts, arcs, s, t, k):
    """Independent exact solver enumerating ALL simple t -> s paths P in G
    (with NO pruning by conflict edges) and checking whether G[V(P)] has no
    s -> t path and |V \\ V(P)| <= k.
    """
    adj = make_adj(verts, arcs)
    vset = set(verts)

    def dfs(curr, visited):
        if curr == s:
            rem = vset - visited
            if len(rem) <= k and not reachable(adj, s, t, rem):
                return rem
            return None
        for nxt in adj[curr]:
            if nxt not in visited:
                visited.add(nxt)
                ans = dfs(nxt, visited)
                if ans is not None:
                    return ans
                visited.remove(nxt)
        return None

    return dfs(t, {t})


def verify_clique_witness_and_all_layered_paths(n, edges, r, verts, arcs, s, t, k_tight):
    """For larger graphs, verify:
    1. If H0 has an r-clique C, V' = V \\ V(P_C) has |V'| == k_tight <= k,
       P_C survives, and R = {s, w_end} U {w_{beta, i_beta}} is out-closed in G[V(P_C)].
    2. Every layered forward t -> s path P either encodes an r-clique or has an
       explicit 3-edge path s -> w_{beta, j_beta} -> u_{alpha, i_alpha} -> t in G[V(P)].
    """
    adj = make_adj(verts, arcs)
    arc_set = set(arcs)
    vset = set(verts)
    clique = has_clique(n, edges, r)
    if clique is not None:
        p_verts = {"t", "u_start", "mid", "w_end", "s"}
        r_set = {"s", "w_end"}
        for idx, val in enumerate(clique, 1):
            p_verts.add(f"u_{idx}_{val}")
            p_verts.add(f"w_{idx}_{val}")
            r_set.add(f"w_{idx}_{val}")
        rem = vset - p_verts
        assert len(rem) == k_tight
        assert is_valid_ppvc(adj, s, t, rem)
        # Check R is closed under outgoing edges in G[p_verts].
        for u in r_set:
            for v in adj[u]:
                if v in p_verts:
                    assert v in r_set, f"edge {(u, v)} escapes R"
        assert "s" in r_set and "t" not in r_set
    else:
        edge_set = {(a, b) if a < b else (b, a) for a, b in edges}
        for u_seq in combinations(range(1, n + 1), r):
            for w_seq in combinations(range(1, n + 1), r):
                # Must find an explicit 3-edge path s -> w -> u -> t inside G[V(P)].
                found_block = False
                for alpha in range(1, r + 1):
                    for beta in range(1, r + 1):
                        wv = f"w_{beta}_{w_seq[beta - 1]}"
                        uv = f"u_{alpha}_{u_seq[alpha - 1]}"
                        if ("s", wv) in arc_set and (wv, uv) in arc_set and (uv, "t") in arc_set:
                            found_block = True
                            break
                    if found_block:
                        break
                assert found_block, f"non-clique pair {u_seq}, {w_seq} unblocked!"
                # Sanity: ensure edge_set check agrees with non-clique.
                if u_seq == w_seq:
                    assert any((u_seq[a], u_seq[b]) not in edge_set for a in range(r) for b in range(a + 1, r))


def solve_mippvc_bruteforce(verts, arcs, v_labeled, s, t, x, y):
    adj = make_adj(verts, arcs)
    others = [v for v in verts if v != s and v != t]
    for sz in range(len(others) + 1):
        for comb in combinations(others, sz):
            rem = set(comb)
            if len(rem - v_labeled) <= x and len(rem & v_labeled) >= y:
                if is_valid_ppvc(adj, s, t, rem):
                    return rem
    return None


def solve_cppvc_bruteforce(verts, arcs, col, s, t, k):
    adj = make_adj(verts, arcs)
    by_col = {}
    for v in verts:
        by_col.setdefault(col[v], set()).add(v)
    forbidden = {col[s], col[t]}
    usable_cols = [c for c in by_col if c not in forbidden]
    for sz in range(len(usable_cols) + 1):
        for comb in combinations(usable_cols, sz):
            rem = set()
            for c in comb:
                rem |= by_col[c]
            if len(rem) <= k and is_valid_ppvc(adj, s, t, rem):
                return rem
    return None


def named_graph(name):
    if name == "empty_1":
        return 1, []
    if name == "empty_2":
        return 2, []
    if name == "K_2":
        return 2, [(1, 2)]
    if name == "K_3":
        return 3, [(1, 2), (1, 3), (2, 3)]
    if name == "P_3":
        return 3, [(1, 2), (2, 3)]
    if name == "empty_3":
        return 3, []
    if name == "C_4":
        return 4, [(1, 2), (2, 3), (3, 4), (4, 1)]
    if name == "K_4_minus_e":
        return 4, [(1, 2), (1, 3), (1, 4), (2, 3), (2, 4)]
    if name == "K_4":
        return 4, [(1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4)]
    raise ValueError(name)


def run_suite_1():
    # Exact edge cases and named graphs across all 3 budget modes.
    cases = [
        ("empty_1", 0), ("empty_1", 1), ("empty_1", 2),
        ("empty_2", 0), ("empty_2", 1), ("empty_2", 2), ("empty_2", 3),
        ("K_2", 1), ("K_2", 2),
        ("empty_3", 1), ("empty_3", 2),
        ("P_3", 2), ("P_3", 3),
        ("K_3", 2), ("K_3", 3), ("K_3", 4),
        ("C_4", 2), ("C_4", 3),
        ("K_4_minus_e", 3), ("K_4_minus_e", 4),
        ("K_4", 3), ("K_4", 4),
    ]
    bf_checked = 0
    path_checked = 0
    witness_checked = 0
    for gname, r in cases:
        n, edges = named_graph(gname)
        expected = has_clique(n, edges, r) is not None
        for mode in ("tight", "vacuous", "all"):
            verts, arcs, s, t, k, layers, trivial = build_ppvc_instance(n, edges, r, mode)
            check_structural_invariants(n, edges, r, verts, arcs, s, t, k, layers, trivial)
            if len(verts) - 2 <= 13:
                ans_bf = solve_ppvc_bruteforce_subsets(verts, arcs, s, t, k) is not None
                assert ans_bf == expected, (gname, r, mode, ans_bf, expected)
                bf_checked += 1
            if trivial or r * n <= 6:
                ans_path = solve_ppvc_unrestricted_simple_paths(verts, arcs, s, t, k) is not None
                assert ans_path == expected, (gname, r, mode, ans_path, expected)
                path_checked += 1
        if r >= 1 and r <= n and n >= 2:
            verts, arcs, s, t, k_tight, layers, trivial = build_ppvc_instance(n, edges, r, "tight")
            verify_clique_witness_and_all_layered_paths(n, edges, r, verts, arcs, s, t, k_tight)
            witness_checked += 1
    print(
        f"SUITE 1 PASS: {len(cases)} named/edge cases "
        f"(bf_subsets={bf_checked}, unrestricted_paths={path_checked}, witness_all_layered={witness_checked})"
    )


def run_suite_2():
    # Deterministic random graphs (pure integer arithmetic, zero floats).
    rng = random.Random(20261222)
    bf_checked = 0
    path_checked = 0
    witness_checked = 0
    yes_count = 0
    no_count = 0

    # Exhaustive small random tests (both full subset enumeration & unrestricted simple-path DFS).
    small_specs = [(2, 1), (2, 2), (3, 1), (3, 2)]
    for trial in range(40):
        n, r = small_specs[trial % len(small_specs)]
        pct = rng.randrange(15, 90)
        edges = [(i, j) for i in range(1, n + 1) for j in range(i + 1, n + 1) if rng.randrange(100) < pct]
        expected = has_clique(n, edges, r) is not None
        if expected:
            yes_count += 1
        else:
            no_count += 1
        for mode in ("tight", "vacuous", "all"):
            verts, arcs, s, t, k, layers, trivial = build_ppvc_instance(n, edges, r, mode)
            check_structural_invariants(n, edges, r, verts, arcs, s, t, k, layers, trivial)
            if len(verts) - 2 <= 13:
                ans_bf = solve_ppvc_bruteforce_subsets(verts, arcs, s, t, k) is not None
                assert ans_bf == expected, (n, r, edges, mode, ans_bf, expected)
                bf_checked += 1
            ans_path = solve_ppvc_unrestricted_simple_paths(verts, arcs, s, t, k) is not None
            assert ans_path == expected, (n, r, edges, mode, ans_path, expected)
            path_checked += 1
        verts, arcs, s, t, k_tight, layers, trivial = build_ppvc_instance(n, edges, r, "tight")
        verify_clique_witness_and_all_layered_paths(n, edges, r, verts, arcs, s, t, k_tight)
        witness_checked += 1

    # Larger random graphs: structural invariants + clique witness + all layered forward paths blocked.
    for _ in range(80):
        n = rng.randrange(4, 9)
        r = rng.randrange(2, min(n, 4) + 1)
        pct = rng.randrange(20, 85)
        edges = [(i, j) for i in range(1, n + 1) for j in range(i + 1, n + 1) if rng.randrange(100) < pct]
        expected = has_clique(n, edges, r) is not None
        if expected:
            yes_count += 1
        else:
            no_count += 1
        verts, arcs, s, t, k_tight, layers, trivial = build_ppvc_instance(n, edges, r, "tight")
        check_structural_invariants(n, edges, r, verts, arcs, s, t, k_tight, layers, trivial)
        verify_clique_witness_and_all_layered_paths(n, edges, r, verts, arcs, s, t, k_tight)
        witness_checked += 1

    assert yes_count > 0 and no_count > 0
    print(
        f"SUITE 2 PASS: 120 random graphs (yes={yes_count}, no={no_count}, "
        f"bf_subsets={bf_checked}, unrestricted_paths={path_checked}, witness_all_layered={witness_checked})"
    )


def run_suite_3():
    # Direct verification of Corollary 1: MI-PPVC and C-PPVC specializations.
    cases = [
        ("empty_2", 1), ("K_2", 2), ("empty_2", 2),
        ("empty_3", 1), ("P_3", 1), ("K_3", 1),
    ]
    checked = 0
    for gname, r in cases:
        n, edges = named_graph(gname)
        expected = has_clique(n, edges, r) is not None
        for mode in ("tight", "vacuous"):
            verts, arcs, s, t, k, layers, trivial = build_ppvc_instance(n, edges, r, mode)
            # MI-PPVC with isolated labeled vertex z (strict nonempty V_l, x = k, y = 1).
            z = "__isolated_labeled__"
            verts_plus = verts + [z]
            ans_mi_z = solve_mippvc_bruteforce(verts_plus, arcs, {z}, s, t, k, 1) is not None
            assert ans_mi_z == expected, ("MI-z", gname, r, mode)
            # MI-PPVC with empty V_l, x = k, y = 0.
            ans_mi_empty = solve_mippvc_bruteforce(verts, arcs, set(), s, t, k, 0) is not None
            assert ans_mi_empty == expected, ("MI-empty", gname, r, mode)
            # C-PPVC with distinct colors.
            col = {v: idx for idx, v in enumerate(verts)}
            ans_col = solve_cppvc_bruteforce(verts, arcs, col, s, t, k) is not None
            assert ans_col == expected, ("C-PPVC", gname, r, mode)
            checked += 1

    # Negative sanity check confirming the color constraint is genuinely enforced.
    # Path t -> a -> s with a sharing s's color cannot delete a, so NO if edge s -> t is added.
    neg_verts = ["t", "a", "s"]
    neg_arcs = [("t", "a"), ("a", "s"), ("s", "a"), ("a", "t")]
    assert solve_ppvc_bruteforce_subsets(neg_verts, neg_arcs, "s", "t", 1) is None
    # Two disjoint paths t -> b -> s and s -> a -> t: PPVC is YES (delete a), C-PPVC with col(a)=col(b) is NO.
    dis_verts = ["t", "a", "b", "s"]
    dis_arcs = [("t", "b"), ("b", "s"), ("s", "a"), ("a", "t")]
    assert solve_ppvc_bruteforce_subsets(dis_verts, dis_arcs, "s", "t", 1) == {"a"}
    assert solve_cppvc_bruteforce(dis_verts, dis_arcs, {"t": 0, "s": 1, "a": 2, "b": 2}, "s", "t", 1) is None
    assert solve_cppvc_bruteforce(dis_verts, dis_arcs, {"t": 0, "s": 1, "a": 2, "b": 3}, "s", "t", 1) == {"a"}

    print(f"SUITE 3 PASS: {checked} MI-PPVC (z & empty) + C-PPVC checks + color-enforcement sanity checks")


def main():
    run_suite_1()
    run_suite_2()
    run_suite_3()
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
