"""Independent exact-arithmetic verifier for targets/araujo-2611.14191-strong-monophonic-interval/.

Derived directly from Araujo, Maia, Marcilon, Nisse & Sampaio arXiv:2611.14191v1
(Section 1 L265-276, Theorem 18 / thm:inm-bip L913-1010, Section 6 L911 & Section 7 L1019)
and targets/araujo-2611.14191-strong-monophonic-interval/PROOF.md without reading verify.py.
Zero floating-point arithmetic is used anywhere.

Checks:
1. Direct brute-force minimal (oifm / oinm) and induced (oifsm / oinsm) interval numbers,
   including explicit oriented & bipartite oriented digraphs separating oinm < oinsm.
2. Exact Lemma 2 verification on D'_2 (every simple A-to-A path is chordless in both directions).
3. Full Theorem 18 (D) and Corollary 4 (D^(k), plus K_{1,k} empty-arc fallback) verification
   across multiple 2-LINKAGE yes/no instances (cycles, opposite arcs, loops, isolated vertices):
   - D and D^(k) (k = 2, 3, 4) are weakly connected, oriented, and bipartite;
   - Exact brute-force oinsm(D) <= 2 iff oinsm(D^(k)) <= k iff 2-LINKAGE is YES;
   - All 4 path families on YES-instances have zero forward and zero backward chords.
"""

from __future__ import annotations

from collections import deque
from itertools import combinations


class Digraph:
    """Simple directed graph (no duplicate arcs; supports self-loops initially before cleanup)."""

    def __init__(self, vertices: list, arcs: list[tuple]):
        self.verts = list(vertices)
        self.vset = set(self.verts)
        self.arcs = set(arcs)
        self.out_nbrs: dict = {v: set() for v in self.verts}
        self.in_nbrs: dict = {v: set() for v in self.verts}
        for u, v in self.arcs:
            assert u in self.vset and v in self.vset
            self.out_nbrs[u].add(v)
            self.in_nbrs[v].add(u)

    def has_arc(self, u, v) -> bool:
        return (u, v) in self.arcs

    def is_oriented(self) -> bool:
        return all((u != v) and ((v, u) not in self.arcs) for (u, v) in self.arcs)

    def bipartition(self) -> tuple[set, set] | None:
        color: dict = {}
        adj = {v: self.out_nbrs[v] | self.in_nbrs[v] for v in self.verts}
        for start in self.verts:
            if start in color:
                continue
            color[start] = 0
            dq = deque([start])
            while dq:
                u = dq.popleft()
                for w in adj[u]:
                    if w == u:
                        return None
                    if w not in color:
                        color[w] = 1 - color[u]
                        dq.append(w)
                    elif color[w] == color[u]:
                        return None
        return {v for v, c in color.items() if c == 0}, {v for v, c in color.items() if c == 1}

    def is_weakly_connected(self) -> bool:
        if not self.verts:
            return True
        adj = {v: self.out_nbrs[v] | self.in_nbrs[v] for v in self.verts}
        seen = {self.verts[0]}
        dq = deque([self.verts[0]])
        while dq:
            u = dq.popleft()
            for w in adj[u]:
                if w not in seen:
                    seen.add(w)
                    dq.append(w)
        return len(seen) == len(self.verts)


def is_minimal_path(D: Digraph, path: tuple) -> bool:
    """No forward chord (v_i, v_j) for i < j - 1."""
    L = len(path)
    for i in range(L - 1):
        if not D.has_arc(path[i], path[i + 1]):
            return False
    for i in range(L):
        for j in range(i + 2, L):
            if D.has_arc(path[i], path[j]):
                return False
    return True


def is_induced_path(D: Digraph, path: tuple) -> bool:
    """Neither forward chord (v_i, v_j) nor backward chord (v_j, v_i) for i < j - 1."""
    if not is_minimal_path(D, path):
        return False
    L = len(path)
    for i in range(L):
        for j in range(i + 2, L):
            if D.has_arc(path[j], path[i]):
                return False
    return True


def all_simple_paths_between(D: Digraph, start, end, chord_check_mode: str) -> list[tuple]:
    """Enumerate all minimal or induced simple directed paths from start to end."""
    results: list[tuple] = []

    def dfs(cur, path: list, visited: set) -> None:
        if cur == end and len(path) >= 2:
            results.append(tuple(path))
            return
        for nxt in D.out_nbrs[cur]:
            if nxt in visited:
                continue
            # Prune partial chords incrementally for speed
            ok = True
            L = len(path)
            for idx in range(L - 1):
                if D.has_arc(path[idx], nxt):
                    ok = False
                    break
                if chord_check_mode == "induced" and D.has_arc(nxt, path[idx]):
                    ok = False
                    break
            if ok:
                path.append(nxt)
                visited.add(nxt)
                dfs(nxt, path, visited)
                visited.remove(nxt)
                path.pop()

    dfs(start, [start], {start})
    return results


def interval_cover(D: Digraph, S: set, mode: str) -> set:
    """Compute oifm(S) (mode='minimal') or oifsm(S) (mode='induced')."""
    covered = set(S)
    s_list = list(S)
    for u in s_list:
        for v in s_list:
            if u == v:
                continue
            for p in all_simple_paths_between(D, u, v, mode):
                covered.update(p)
    return covered


def exact_interval_number(D: Digraph, mode: str, max_k: int | None = None) -> int:
    """Exact oinm(D) or oinsm(D) using forced sources/sinks optimization."""
    sources = {v for v in D.verts if len(D.in_nbrs[v]) == 0}
    sinks = {v for v in D.verts if len(D.out_nbrs[v]) == 0}
    forced = sources | sinks
    if interval_cover(D, forced, mode) == D.vset:
        return len(forced)
    others = [v for v in D.verts if v not in forced]
    limit = len(D.verts) if max_k is None else min(len(D.verts), max_k)
    for k in range(len(forced) + 1, limit + 1):
        need = k - len(forced)
        for extra in combinations(others, need):
            if interval_cover(D, forced | set(extra), mode) == D.vset:
                return k
    return limit + 1


def solve_2_linkage_exact(Dp: Digraph, s1, t1, s2, t2) -> tuple[bool, tuple | None]:
    """Brute-force exact solver for 2-LINKAGE on small digraph D'."""
    # Remove self-loops
    D_clean = Digraph(Dp.verts, [(u, v) for (u, v) in Dp.arcs if u != v])
    p1_list = all_simple_paths_between(D_clean, s1, t1, "minimal")
    # Actually 2-LINKAGE allows ANY simple directed path, not just minimal!
    def all_simple(u, target) -> list[tuple]:
        res = []
        def dfs(cur, path, vis):
            if cur == target:
                res.append(tuple(path))
                return
            for nxt in D_clean.out_nbrs[cur]:
                if nxt not in vis:
                    vis.add(nxt)
                    path.append(nxt)
                    dfs(nxt, path, vis)
                    path.pop()
                    vis.remove(nxt)
        dfs(u, [u], {u})
        return res

    for p1 in all_simple(s1, t1):
        used1 = set(p1)
        if s2 in used1 or t2 in used1:
            continue
        for p2 in all_simple(s2, t2):
            if used1.isdisjoint(p2):
                return True, (p1, p2)
    return False, None


def build_theorem18_reduction(Dp: Digraph, s1, t1, s2, t2):
    """Build D'_1, D'_2, D from Theorem 18 (thm:inm-bip) verbatim from mono-dir-conv-v4.tex."""
    clean_arcs = [(u, v) for (u, v) in Dp.arcs if u != v]
    if not clean_arcs:
        # Empty non-loop arc fallback: K_{1,2}
        K12 = Digraph(["z0", "z1", "z2"], [("z0", "z1"), ("z0", "z2")])
        return None, None, K12, None

    # 1. D'_1: add vertex c and arcs (t1, c), (c, s2)
    d1_verts = list(Dp.verts) + ["c"]
    d1_arcs = list(clean_arcs) + [(t1, "c"), ("c", s2)]

    # 2. D'_2: subdivide every arc (u, v) via w_{uv}
    A = list(d1_verts)
    B = []
    d2_arcs = []
    sub_map = {}
    for (u, v) in d1_arcs:
        w = ("w", u, v)
        B.append(w)
        sub_map[(u, v)] = w
        d2_arcs.append((u, w))
        d2_arcs.append((w, v))
    D2p = Digraph(A + B, d2_arcs)

    p = sub_map[(t1, "c")]
    q = sub_map[("c", s2)]
    A_prime = [v for v in A if v != "c"]
    B_prime = [w for w in B if w not in (p, q)]
    assert len(B_prime) > 0

    # 3. D: add 10 gadget vertices
    ten = ["x", "y", "x_A", "y_A", "x_B", "y_B", "xp_B", "yp_B", "xpp_B", "ypp_B"]
    d_verts = A + B + ten
    d_arcs = list(d2_arcs) + [
        ("x", "x_B"), ("x", "xp_B"), ("x", "xpp_B"),
        ("xpp_B", "x_A"), ("xp_B", s1), (t2, "yp_B"),
        ("y_A", "ypp_B"), ("y_B", "y"), ("yp_B", "y"), ("ypp_B", "y"),
    ]
    for v in A_prime:
        d_arcs.append(("x_B", v))
        d_arcs.append((v, "y_B"))
    for w in B_prime:
        d_arcs.append(("x_A", w))
        d_arcs.append((w, "y_A"))
    D = Digraph(d_verts, d_arcs)
    meta = {"A": set(A), "B": set(B), "A_prime": A_prime, "B_prime": B_prime,
            "p": p, "q": q, "sub_map": sub_map}
    return D2p, meta, D, (ten)


def build_corollary4_extension(D: Digraph, k: int, empty_arc_case: bool) -> Digraph:
    """Build D^(k) for k >= 2 (using K_{1,k} fallback when empty_arc_case is True)."""
    if k == 2:
        return D
    if empty_arc_case:
        verts = ["z0"] + [f"z{i}" for i in range(1, k + 1)]
        arcs = [("z0", f"z{i}") for i in range(1, k + 1)]
        return Digraph(verts, arcs)
    new_u = [f"u_{i}" for i in range(1, k)]
    new_arcs = [(u, "x") for u in new_u]
    return Digraph(D.verts + new_u, list(D.arcs) + new_arcs)


def check_part1_separation() -> None:
    """Verify explicit digraphs where oinm < oinsm (minimal vs induced paths differ)."""
    # 5-vertex oriented graph where backward chord blocks 3-path from being induced
    # Vertices 0..4: 0->1->2->3->4, plus backward chord 3->1 and shortcut/cover via minimal path
    # Take oriented graph: 0->1, 1->2, 2->3, 3->4, 3->1? Wait: let's build an explicit bipartite oriented
    # 6-vertex graph and verify oinm < oinsm directly!
    # Bipartite on A={a0,a1,a2}, B={b0,b1,b2}:
    # Directed path a0 -> b0 -> a1 -> b1 -> a2 -> b2, plus backward chord b1 -> a0 and a2 -> b0?
    # Better: simple 5-vertex oriented cycle + tail or 6-vertex bipartite oriented:
    # a0->b0->a1->b1->a2 (a0 source? Add b1->a0? No, then a0 not source).
    # Actually just take a0->b0, b0->a1, a1->b1, b1->a2, plus b1->a0 (backward chord!), plus a0->b2, b2->a2?
    # On S={a0, a2} (Wait: a0 has in-deg 1 from b1, so S={b0,a2}? No, take source x, sink y, path x->b0->a1->b1->y with b1->x? No).
    # Use: x->a->b->c->y (bipartite: {x,b} vs {a,c,y}: 5 vertices), wait: (x,a,b,c,y) has bipartite {x,b,y} vs {a,c}? Length 4 => y in same part as x,b!
    # Add backward chord (c, x)? Wait: x->a->b->c->y and c->x would make x in-deg 1. Add source u->x and sink y->v: u->x->a->b->c->y with backward chord c->x!
    # Wait: u (B), x (A), a (B), b (A), c (B), y (A): 6-vertex bipartite oriented graph!
    # Arcs: u->x, x->a, a->b, b->c, c->y, and backward chord c->x (from B to A!).
    D_bip = Digraph(["u", "x", "a", "b", "c", "y"],
                    [("u", "x"), ("x", "a"), ("a", "b"), ("b", "c"), ("c", "y"), ("c", "x")])
    assert D_bip.is_oriented() and D_bip.bipartition() is not None and D_bip.is_weakly_connected()
    assert exact_interval_number(D_bip, "minimal") == 2   # {u, y}: (u,x,a,b,c,y) is minimal!
    assert exact_interval_number(D_bip, "induced") == 3   # backward chord c->x forces {u, a, y} (or {u, b, y}) for oinsm=3!
    print("Part 1 (bipartite oriented oinm vs oinsm separation): oinm=2 < oinsm=3: OK")


def check_part2_reduction_instances() -> None:
    """Test Theorem 18 & Corollary 4 reduction across diverse 2-LINKAGE yes/no instances."""
    instances = [
        # (name, verts, arcs, s1, t1, s2, t2, expected_yes)
        ("empty_no", [0, 1, 2, 3], [], 0, 1, 2, 3, False),
        ("loop_only_no", [0, 1, 2, 3], [(0, 0), (1, 1)], 0, 1, 2, 3, False),
        ("direct_yes", [0, 1, 2, 3], [(0, 1), (2, 3)], 0, 1, 2, 3, True),
        ("opposite_arcs_yes", [0, 1, 2, 3, 4], [(0, 4), (4, 1), (4, 0), (2, 3), (3, 2)], 0, 1, 2, 3, True),
        ("shared_vertex_no", [0, 1, 2, 3, 4], [(0, 4), (4, 1), (2, 4), (4, 3)], 0, 1, 2, 3, False),
        ("cycle_and_isolated_yes", [0, 1, 2, 3, 4, 5, 6],
         [(0, 4), (4, 5), (5, 0), (4, 1), (2, 3), (0, 0)], 0, 1, 2, 3, True),
        ("crossing_no", [0, 1, 2, 3, 4, 5],
         [(0, 4), (4, 5), (5, 1), (2, 5), (4, 3), (5, 4)], 0, 1, 2, 3, False),
    ]

    for name, verts, arcs, s1, t1, s2, t2, expected in instances:
        Dp = Digraph(verts, arcs)
        yes_2l, witness = solve_2_linkage_exact(Dp, s1, t1, s2, t2)
        assert yes_2l == expected, f"Instance {name} 2-LINKAGE mismatch"

        D2p, meta, D, _ = build_theorem18_reduction(Dp, s1, t1, s2, t2)
        assert D.is_weakly_connected() and D.is_oriented() and D.bipartition() is not None

        # Check Lemma 2 directly on D'_2 for every simple A-to-A path (when D2p exists)
        if D2p is not None:
            for a1 in meta["A"]:
                for a2 in meta["A"]:
                    if a1 == a2:
                        continue
                    for p_min in all_simple_paths_between(D2p, a1, a2, "minimal"):
                        assert is_induced_path(D2p, p_min), f"Lemma 2 failed in {name}"

            # Check explicit 4 induced path families when YES
            if expected:
                p1, p2 = witness
                sub = meta["sub_map"]
                Q_list = []
                for idx in range(len(p1) - 1):
                    Q_list.extend([p1[idx], sub[(p1[idx], p1[idx + 1])]])
                Q_list.extend([t1, meta["p"], "c", meta["q"]])
                for idx in range(len(p2) - 1):
                    Q_list.extend([p2[idx], sub[(p2[idx], p2[idx + 1])]])
                Q_list.append(t2)
                P_main = ("x", "xp_B") + tuple(Q_list) + ("yp_B", "y")
                assert is_induced_path(D, P_main), f"Main P not induced in {name}"

                covered = {"x", "y"} | set(P_main)
                for v in meta["A_prime"]:
                    pv = ("x", "x_B", v, "y_B", "y")
                    assert is_induced_path(D, pv)
                    covered.update(pv)
                for w in meta["B_prime"]:
                    pw = ("x", "xpp_B", "x_A", w, "y_A", "ypp_B", "y")
                    assert is_induced_path(D, pw)
                    covered.update(pw)
                assert is_induced_path(D, ("x", "xp_B", s1, "y_B", "y"))
                assert is_induced_path(D, ("x", "x_B", t2, "yp_B", "y"))
                assert covered == D.vset

        # Verify exact oinsm(D) <= 2 iff expected, and Corollary 4 oinsm(D^(k)) <= k for k = 2, 3, 4
        empty_arc_case = (D2p is None)
        for k in (2, 3, 4):
            Dk = build_corollary4_extension(D, k, empty_arc_case)
            assert Dk.is_weakly_connected() and Dk.is_oriented() and Dk.bipartition() is not None
            val = exact_interval_number(Dk, "induced", max_k=k)
            assert (val <= k) == expected, f"oinsm(D^({k})) <= {k} mismatch on {name}: got {val}"
            # Also check oinm(D) matches expected for k=2
            if k == 2:
                val_min = exact_interval_number(Dk, "minimal", max_k=2)
                assert (val_min <= 2) == expected

        print(f"Instance {name} (expected={expected}): Theorem 18 & Corollary 4 (k=2,3,4): OK")


def main() -> None:
    check_part1_separation()
    check_part2_reduction_instances()
    print("PASS")


if __name__ == "__main__":
    main()
