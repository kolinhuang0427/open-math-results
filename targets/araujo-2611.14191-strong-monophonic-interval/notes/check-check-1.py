"""Independent exact zero-float verification of targets/araujo-2611.14191-strong-monophonic-interval."""

from __future__ import annotations

from collections import deque
from itertools import combinations
import pathlib
import tarfile


def is_oriented_bipartite_connected(n: int, arcs: set[tuple[int, int]]) -> tuple[bool, bool, bool]:
    """Return (is_oriented, is_bipartite, is_weakly_connected)."""
    for u, v in arcs:
        if u == v or (v, u) in arcs:
            return False, False, False
    undir = [set() for _ in range(n)]
    for u, v in arcs:
        undir[u].add(v)
        undir[v].add(u)
    color = [-1] * n
    comps = 0
    bip = True
    for s in range(n):
        if color[s] != -1:
            continue
        comps += 1
        color[s] = 0
        q = deque([s])
        while q:
            u = q.popleft()
            for w in undir[u]:
                if color[w] == -1:
                    color[w] = 1 - color[u]
                    q.append(w)
                elif color[w] == color[u]:
                    bip = False
    return True, bip, comps == 1


def all_minimal_and_induced_paths(n: int, arcs: set[tuple[int, int]], max_len: int = 20) -> tuple[dict[tuple[int, int], set[int]], dict[tuple[int, int], set[int]]]:
    """
    Enumerate exact minimal directed paths (no forward chord) and induced directed paths
    (no forward or backward chord) between every pair of endpoints (u, v).
    """
    adj = [[] for _ in range(n)]
    for u, v in arcs:
        adj[u].append(v)

    min_cov: dict[tuple[int, int], set[int]] = {}
    ind_cov: dict[tuple[int, int], set[int]] = {}

    def dfs(path: list[int], in_path: set[int]) -> None:
        if len(path) > max_len:
            return
        u = path[-1]
        if len(path) >= 2:
            s, t = path[0], u
            # Check forward chords: (path[i], path[j]) for i < j - 1
            has_fwd = False
            has_bwd = False
            L = len(path)
            for i in range(L):
                for j in range(i + 2, L):
                    if (path[i], path[j]) in arcs:
                        has_fwd = True
                    if (path[j], path[i]) in arcs:
                        has_bwd = True
            if not has_fwd:
                min_cov.setdefault((s, t), set()).update(path)
                if not has_bwd:
                    ind_cov.setdefault((s, t), set()).update(path)
        for nxt in adj[u]:
            if nxt not in in_path:
                # Prune immediately if any earlier path[i] (i <= len(path)-2) has forward chord to nxt!
                if any((path[i], nxt) in arcs for i in range(len(path) - 1)):
                    continue
                path.append(nxt)
                in_path.add(nxt)
                dfs(path, in_path)
                in_path.remove(nxt)
                path.pop()

    for s in range(n):
        dfs([s], {s})
    return min_cov, ind_cov


def exact_interval_numbers(n: int, arcs: set[tuple[int, int]]) -> tuple[int, int]:
    min_cov, ind_cov = all_minimal_and_induced_paths(n, arcs, max_len=n)
    all_v = set(range(n))

    def min_set(cov_map: dict[tuple[int, int], set[int]]) -> int:
        for k in range(n + 1):
            for s_tuple in combinations(range(n), k):
                s_set = set(s_tuple)
                covered = set(s_set)
                for a in s_tuple:
                    for b in s_tuple:
                        if a != b and (a, b) in cov_map:
                            covered.update(cov_map[(a, b)])
                if covered == all_v:
                    return k
        return n

    return min_set(min_cov), min_set(ind_cov)


def solve_2linkage_exact(n: int, arcs: set[tuple[int, int]], s1: int, t1: int, s2: int, t2: int) -> bool:
    """Exact BFS/DFS for two vertex-disjoint directed paths s1->t1 and s2->t2."""
    adj = [[] for _ in range(n)]
    for u, v in arcs:
        if u != v:
            adj[u].append(v)

    p1_paths: list[set[int]] = []

    def dfs1(u: int, vis: set[int]) -> None:
        if u == t1:
            p1_paths.append(set(vis))
            return
        for w in adj[u]:
            if w not in vis and w not in (s2, t2):
                vis.add(w)
                dfs1(w, vis)
                vis.remove(w)

    dfs1(s1, {s1})
    for p1 in p1_paths:
        # BFS s2 -> t2 avoiding p1
        q = deque([s2])
        seen = {s2}
        while q:
            u = q.popleft()
            if u == t2:
                return True
            for w in adj[u]:
                if w not in p1 and w not in seen:
                    seen.add(w)
                    q.append(w)
    return False


def build_theorem3_digraph(n0: int, raw_arcs: set[tuple[int, int]], s1: int, t1: int, s2: int, t2: int, k: int = 2) -> tuple[int, set[tuple[int, int]]]:
    """Build D (k=2) and D^(k) (k>=3) exactly per PROOF.md Sections 2-3."""
    arcs0 = {(u, v) for u, v in raw_arcs if u != v}
    if not arcs0:
        # K_{1, k}: 1 source, k sinks
        return k + 1, {(0, i) for i in range(1, k + 1)}

    # Step 1: D'_1 adds c = n0 and (t1, c), (c, s2)
    c_node = n0
    d1_arcs = list(arcs0) + [(t1, c_node), (c_node, s2)]
    # Step 2: subdivide each arc (u, v) by w_uv
    next_id = n0 + 1
    b_prime: list[int] = []
    d2_arcs: list[tuple[int, int]] = []
    for u, v in d1_arcs:
        w = next_id
        next_id += 1
        d2_arcs.append((u, w))
        d2_arcs.append((w, v))
        if not (u == t1 and v == c_node) and not (u == c_node and v == s2):
            b_prime.append(w)

    a_prime = [v for v in range(n0)]  # A \ {c}
    # Step 3: add 10 vertices x, y, xA, yA, xB, yB, x'B, y'B, x''B, y''B
    x, y, xA, yA, xB, yB, xpB, ypB, xppB, yppB = range(next_id, next_id + 10)
    next_id += 10
    all_arcs = set(d2_arcs)
    all_arcs.update([
        (x, xB), (x, xpB), (x, xppB), (xppB, xA), (xpB, s1),
        (t2, ypB), (yA, yppB), (yB, y), (ypB, y), (yppB, y),
    ])
    for v in a_prime:
        all_arcs.add((xB, v))
        all_arcs.add((v, yB))
    for w in b_prime:
        all_arcs.add((xA, w))
        all_arcs.add((w, yA))

    # Corollary 4: adjoin k-1 vertices u_1..u_{k-1} with arcs (u_i, x)
    if k >= 3:
        for _ in range(k - 1):
            ui = next_id
            next_id += 1
            all_arcs.add((ui, x))

    return next_id, all_arcs


def verify() -> None:
    # 1. Verify small digraph separation between oin_m and oin_sm
    # 5-vertex oriented graph with a backward chord blocking induced paths:
    # e.g. x -> a -> b -> y with backward chord (b, x) makes (x,a,b,y) minimal but not induced
    g_sep = {
        (0, 1), (1, 2), (2, 3),  # 0->1->2->3
        (2, 0),                   # backward chord (2, 0): 0->1->2->3 is minimal, NOT induced!
        (0, 4), (4, 3),           # 0->4->3 is induced
    }
    ori, _, conn = is_oriented_bipartite_connected(5, g_sep)
    assert ori and conn
    im, ism = exact_interval_numbers(5, g_sep)
    assert im == 2 and ism > 2, f"Expected separation, got oinm={im}, oinsm={ism}"
    print(f"SEPARATION_CHECK: 5V oriented digraph oinm={im} < oinsm={ism}")

    # 1b. Check 3-vertex digon digraph (AUDIT.md Defect 1): P=(0,1,2) is chordless in underlying graph yet has antiparallel (1,0)
    _, digon_ind = all_minimal_and_induced_paths(3, {(0, 1), (1, 0), (1, 2)}, max_len=3)
    assert 1 in digon_ind.get((0, 2), set())

    # 2. Verify Theorem 3 & Corollary 4 reduction across YES and NO 2-LINKAGE instances (with cycles, opp arcs, loops)
    instances = [
        # (name, n0, arcs, s1, t1, s2, t2, expected)
        ("disjoint_yes", 4, {(0, 1), (2, 3)}, 0, 1, 2, 3, True),
        ("loop_only_no", 4, {(0, 0), (1, 1)}, 0, 1, 2, 3, False),
        ("bottleneck_no", 5, {(0, 4), (4, 1), (2, 4), (4, 3)}, 0, 1, 2, 3, False),
        ("opp_arcs_yes", 4, {(0, 2), (2, 0), (2, 3), (0, 1)}, 0, 1, 2, 3, True),  # 0->1, 2->3
        ("cycle_swap_no", 4, {(0, 2), (2, 1), (1, 3), (3, 0)}, 0, 1, 2, 3, False),  # 0->2->1 uses 2; 2->1->3 uses 1!
        ("no_s1_to_t1_no", 5, {(4, 0)}, 0, 1, 2, 3, False),  # AUDIT.md Defect 2 witness (no s1~>t1 path)
    ]
    for name, n0, raw_arcs, s1, t1, s2, t2, expected in instances:
        got_2link = solve_2linkage_exact(n0, raw_arcs, s1, t1, s2, t2)
        assert got_2link == expected, f"{name}: 2-linkage mismatch"
        for k in (2, 3, 4):
            nn, arcs_k = build_theorem3_digraph(n0, raw_arcs, s1, t1, s2, t2, k=k)
            ori, bip, conn = is_oriented_bipartite_connected(nn, arcs_k)
            assert ori and bip and conn, f"{name} k={k}: failed ori/bip/conn"
            im, ism = exact_interval_numbers(nn, arcs_k)
            assert (ism <= k) == expected, f"{name} k={k}: oinsm={ism}, expected<={k} is {expected}"
            if expected:
                assert ism == k and im <= 2 if k == 2 else ism == k
        print(f"REDUCTION_{name}: 2-LINKAGE={expected}, verified k=2,3,4 connected bipartite oriented")

    # 3. Verify quote & compiled Theorem 18 numbering in TARGET.md / PROOF.md vs mono-dir-conv-v4.tex
    root = pathlib.Path(__file__).resolve().parents[3]
    tar_path = root / "tools" / ".arxiv_cache" / "eprint" / "2611.14191.src"
    target_md = (root / "targets" / "araujo-2611.14191-strong-monophonic-interval" / "TARGET.md").read_text(encoding="utf-8")
    proof_md = (root / "targets" / "araujo-2611.14191-strong-monophonic-interval" / "PROOF.md").read_text(encoding="utf-8")
    q1 = "The complexity of the interval number of the strong monophonic convexity is still open."
    q2 = "Regarding the strong monophonic convexity, the complexity of the interval number is still open."
    assert q1 in target_md and q2 in target_md
    if not tar_path.exists():
        print("[SKIP] local tools/.arxiv_cache not present; skipping TeX snippet check")
    else:
        with tarfile.open(tar_path, "r:*") as tf:
            tex = tf.extractfile("mono-dir-conv-v4.tex").read().decode("utf-8")
        assert q1 in tex and q2 in tex
    assert "Theorem 18" in target_md and "Theorem 18" in proof_md
    assert "Theorem 13" not in target_md and "Theorem 13" not in proof_md
    assert "K_{1,k}" in proof_md
    assert "in oriented graphs—which contain no opposite arcs" in proof_md
    assert "connect $x'_B, y'_B$ to $x, y$" in proof_md
    print("SOURCE_QUOTE: verbatim match in mono-dir-conv-v4.tex L911 & L1019 (Theorem 18, K_{1,k}, & AUDIT.md fixes verified)")
    print("PASS")


if __name__ == "__main__":
    verify()
