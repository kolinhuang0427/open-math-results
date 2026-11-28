"""Independent exact verifier for targets/diester-2611.13917-fvs-strong-product."""

from __future__ import annotations

import pathlib
import tarfile
from collections import deque


# ---------------------------------------------------------------------------
# Graph & exact forest helpers (integer-only, zero floats)
# ---------------------------------------------------------------------------

def is_forest_and_components(
    num_v: int, edges: list[tuple[int, int]], subset_mask: int
) -> tuple[bool, list[int], list[int]]:
    """Return (is_acyclic, deg_in_T, comp_id) for induced subgraph on subset_mask."""
    adj: list[list[int]] = [[] for _ in range(num_v)]
    deg = [0] * num_v
    active = [(subset_mask >> v) & 1 for v in range(num_v)]
    for u, v in edges:
        if active[u] and active[v]:
            adj[u].append(v)
            adj[v].append(u)
            deg[u] += 1
            deg[v] += 1

    comp = [-1] * num_v
    cid = 0
    for s in range(num_v):
        if not active[s] or comp[s] != -1:
            continue
        q = deque([s])
        comp[s] = cid
        parent: dict[int, int] = {s: -1}
        while q:
            x = q.popleft()
            for y in adj[x]:
                if comp[y] == -1:
                    comp[y] = cid
                    parent[y] = x
                    q.append(y)
                elif y != parent[x]:
                    return False, deg, comp
        cid += 1
    return True, deg, comp


def verify_planar_face_walk(
    num_v: int, edges: list[tuple[int, int]], faces: list[list[int]]
) -> None:
    """Verify combinatorial planar embedding via directed-edge face traversal & Euler V-E+F=2."""
    directed_count: dict[tuple[int, int], int] = {}
    edge_set = {(min(u, v), max(u, v)) for u, v in edges}
    assert len(edge_set) == len(edges), "Duplicate edge in planar embedding check"
    for f in faces:
        L = len(f)
        assert L >= 3
        for i in range(L):
            a, b = f[i], f[(i + 1) % L]
            assert (min(a, b), max(a, b)) in edge_set, f"Non-edge {(a, b)} in face {f}"
            directed_count[(a, b)] = directed_count.get((a, b), 0) + 1
    for u, v in edge_set:
        assert directed_count.get((u, v), 0) == 1, f"Edge ({u},{v}) missing one orientation"
        assert directed_count.get((v, u), 0) == 1, f"Edge ({v},{u}) missing reverse orientation"
    assert len(directed_count) == 2 * len(edge_set)
    assert num_v - len(edge_set) + len(faces) == 2, (
        f"Euler formula failed: V={num_v}, E={len(edge_set)}, F={len(faces)}"
    )


# ---------------------------------------------------------------------------
# Gadget definitions (vertices 0..k-1 internal; k = u, k+1 = v)
# ---------------------------------------------------------------------------

def gadget_b3():
    # Internal: 0=a, 1=b, 2=c, 3=d, 4=e; Ports: u=5, v=6
    edges = [
        (5, 0), (0, 1), (1, 2), (2, 3), (1, 3), (3, 4), (4, 6),
    ]
    return 5, edges, 5, 6, 0, 4


def gadget_b7():
    # Internal: 0=a, 1=p, 2=q, 3=r, 4=x, 5=y, 6=z, 7=e; Ports: u=8, v=9
    edges = [
        (8, 0), (0, 1),
        (1, 2), (2, 3), (1, 3),
        (2, 4), (3, 6),
        (4, 5), (5, 6), (4, 6),
        (5, 7), (7, 9),
    ]
    return 8, edges, 8, 9, 0, 7


def gadget_b9_cube():
    # Internal: 0=a, 1=p, 2=q, 3=r, 4=x, 5=y, 6=z, 7=e; Ports: u=8, v=9
    edges = [
        (8, 0), (0, 1),
        (1, 2), (1, 3),
        (2, 4), (3, 4), (2, 5), (3, 5),
        (4, 6), (5, 6),
        (6, 7), (7, 9),
    ]
    return 8, edges, 8, 9, 0, 7


def analyze_gadget(
    k_internal: int,
    edges: list[tuple[int, int]],
    u_idx: int,
    v_idx: int,
    port_a: int,
    port_e: int,
    ell: int,
    charge_per_missing_port: int,
) -> dict[tuple[int, int], list[tuple[int, int, int, int]]]:
    """
    Enumerate all 2^k_internal internal subsets for each (u_in, v_in).
    Returns pareto_modes[(u_in, v_in)] = list of (p_u, p_v, connects_uv, internal_w_contrib).
    Also returns raw stats per (u_in, v_in, p_u, p_v) for proof verification.
    """
    k_iso = ell // 2
    k_base = k_iso + 1
    assert k_base + k_iso == ell

    total_v = k_internal + 2
    modes_best: dict[tuple[int, int, int, int, int], int] = {}
    max_by_boundary: dict[tuple[int, int, int, int], int] = {}
    max_tilde: dict[tuple[int, int], int] = {}

    for u_in in (0, 1):
        for v_in in (0, 1):
            best_t = -10**9
            for mask in range(1 << k_internal):
                full_mask = mask | (u_in << u_idx) | (v_in << v_idx)
                ok, deg, comp = is_forest_and_components(total_v, edges, full_mask)
                if not ok:
                    continue
                w_int = 0
                for x in range(k_internal):
                    if (mask >> x) & 1:
                        w_int += ell if deg[x] == 0 else k_base
                p_u = (mask >> port_a) & 1
                p_v = (mask >> port_e) & 1
                conn_uv = 1 if (u_in and v_in and comp[u_idx] == comp[v_idx]) else 0
                key = (u_in, v_in, p_u, p_v, conn_uv)
                if key not in modes_best or w_int > modes_best[key]:
                    modes_best[key] = w_int

                bkey = (u_in, v_in, p_u, p_v)
                if bkey not in max_by_boundary or w_int > max_by_boundary[bkey]:
                    max_by_boundary[bkey] = w_int

                charge = charge_per_missing_port * (
                    (1 if (u_in == 1 and p_u == 0) else 0)
                    + (1 if (v_in == 1 and p_v == 0) else 0)
                )
                if w_int + charge > best_t:
                    best_t = w_int + charge
            max_tilde[(u_in, v_in)] = best_t

    pareto: dict[tuple[int, int], list[tuple[int, int, int, int]]] = {}
    for u_in in (0, 1):
        for v_in in (0, 1):
            lst = []
            for p_u in (0, 1):
                for p_v in (0, 1):
                    for conn in (0, 1):
                        key = (u_in, v_in, p_u, p_v, conn)
                        if key in modes_best:
                            lst.append((p_u, p_v, conn, modes_best[key]))
            pareto[(u_in, v_in)] = lst
    return pareto, max_by_boundary, max_tilde


def check_lower_bound_subset(
    k_internal: int,
    edges: list[tuple[int, int]],
    u_idx: int,
    v_idx: int,
    port_a: int,
    port_e: int,
    ell: int,
    u_in: int,
    v_in: int,
    chosen_internal: list[int],
    expected_w: int,
    failures: list[str] | None = None,
    label: str = "",
) -> None:
    k_iso = ell // 2
    k_base = k_iso + 1
    mask = 0
    for x in chosen_internal:
        mask |= 1 << x
    full_mask = mask | (u_in << u_idx) | (v_in << v_idx)
    ok, deg, comp = is_forest_and_components(k_internal + 2, edges, full_mask)
    if not ok:
        msg = f"{label}: Lower-bound choice {chosen_internal} for ({u_in},{v_in}) has a cycle!"
        if failures is not None:
            failures.append(msg)
            return
        raise AssertionError(msg)
    if (mask >> port_a) & 1 and (mask >> port_e) & 1:
        if comp[port_a] == comp[port_e]:
            msg = f"{label}: Ports {port_a},{port_e} are in the same component for {chosen_internal}!"
            if failures is not None:
                failures.append(msg)
                return
            raise AssertionError(msg)
    w_int = sum((ell if deg[x] == 0 else k_base) for x in chosen_internal)
    if w_int != expected_w:
        msg = f"{label}: Expected internal weight {expected_w}, got {w_int} for {chosen_internal}"
        if failures is not None:
            failures.append(msg)
            return
        raise AssertionError(msg)


def verify_all_gadgets(failures: list[str]) -> dict[str, dict]:
    # 1. Planarity & degrees of B_3 + uv and B_7 + uv
    _, e3, u3, v3, pa3, pe3 = gadget_b3()
    e3_closed = e3 + [(u3, v3)]
    # Outer face (u-v-e-d-b-a-u) is reversed vs internal:
    # Faces of B_3 + uv:
    # F0 (outer): [u, v, e, d, c, b, a] -> wait, chord (b,d) splits outer cycle into (b,c,d) and (u,a,b,d,e,v)
    faces_b3 = [
        [5, 0, 1, 3, 4, 6],     # u-a-b-d-e-v
        [1, 2, 3],              # b-c-d
        [6, 4, 3, 2, 1, 0, 5],  # reverse outer: v-e-d-c-b-a-u
    ]
    verify_planar_face_walk(7, e3_closed, faces_b3)

    _, e7, u7, v7, pa7, pe7 = gadget_b7()
    e7_closed = e7 + [(u7, v7)]
    # Outer cycle: u(8)-a(0)-p(1)-r(3)-z(6)-y(5)-e(7)-v(9)-u(8)
    # Chords & internal path: p(1)-q(2)-x(4)-y(5), q(2)-r(3), x(4)-z(6)
    faces_b7 = [
        [8, 0, 1, 2, 4, 5, 7, 9],   # top face
        [1, 3, 2],                  # triangle p-r-q
        [2, 3, 6, 4],               # quad q-r-z-x
        [4, 6, 5],                  # triangle x-z-y
        [9, 7, 5, 6, 3, 1, 0, 8],   # outer reversed face
    ]
    verify_planar_face_walk(10, e7_closed, faces_b7)
    print("PLANAR_EMBEDDINGS: B_3+uv (7V,8E,3F) and B_7+uv (10V,13E,5F) verified by Euler V-E+F=2")

    # 2. Exhaustive subset checks
    p3, mb3, mt3 = analyze_gadget(5, e3, u3, v3, pa3, pe3, ell=3, charge_per_missing_port=1)
    assert mt3[(0, 0)] == 9
    assert mt3[(0, 1)] == 9 and mt3[(1, 0)] == 9
    assert mt3[(1, 1)] == 8
    # Check lower-bound constructions from PROOF.md L29-32 (a=0,b=1,c=2,d=3,e=4)
    check_lower_bound_subset(5, e3, u3, v3, pa3, pe3, 3, 0, 0, [0, 2, 3, 4], 9)
    check_lower_bound_subset(5, e3, u3, v3, pa3, pe3, 3, 0, 1, [0, 2, 3, 4], 9)
    check_lower_bound_subset(5, e3, u3, v3, pa3, pe3, 3, 1, 0, [0, 1, 2, 4], 9)
    check_lower_bound_subset(5, e3, u3, v3, pa3, pe3, 3, 1, 1, [0, 2, 3, 4], 8)
    print("B3_EXACT (2^5=32 subsets): w~=(9,9,9,8) and lower-bound witnesses verified")

    p7, mb7, mt7 = analyze_gadget(8, e7, u7, v7, pa7, pe7, ell=7, charge_per_missing_port=3)
    assert mb7[(0, 0, 0, 0)] <= 28 and mt7[(0, 0)] == 28
    assert max(mb7[(0, 1, 0, 1)], mb7[(0, 1, 1, 1)]) == 27
    assert max(mb7.get((0, 1, pu, 0), 0) for pu in (0, 1)) == 23
    assert mt7[(0, 1)] == 27 and mt7[(1, 0)] == 27
    assert mb7[(1, 1, 1, 1)] == 24
    assert max(mb7[(1, 1, 1, 0)], mb7[(1, 1, 0, 1)]) == 20
    assert mb7[(1, 1, 0, 0)] == 16
    assert mt7[(1, 1)] == 24
    # Lower-bound L80-83 (0=a,1=p,2=q,3=r,4=x,5=y,6=z,7=e)
    check_lower_bound_subset(8, e7, u7, v7, pa7, pe7, 7, 0, 0, [0, 3, 4, 7], 28, failures, "B7_L7_L80")
    check_lower_bound_subset(8, e7, u7, v7, pa7, pe7, 7, 0, 1, [0, 2, 3, 4, 5, 7], 27, failures, "B7_L7_L81")
    check_lower_bound_subset(8, e7, u7, v7, pa7, pe7, 7, 1, 0, [0, 1, 2, 4, 6, 7], 27, failures, "B7_L7_L82")
    check_lower_bound_subset(8, e7, u7, v7, pa7, pe7, 7, 1, 1, [0, 1, 3, 4, 5, 7], 24, failures, "B7_L7_L83")
    print("B7_L7_EXACT (2^8=256 subsets): exact PROOF.md L92-94 table (28/27/23+3/24/20+3/16+6) verified")

    _, e9c, u9c, v9c, pa9c, pe9c = gadget_b9_cube()
    p9c, mb9c, mt9c = analyze_gadget(8, e9c, u9c, v9c, pa9c, pe9c, ell=9, charge_per_missing_port=0)
    assert mt9c[(0, 0)] == 37 and mt9c[(0, 1)] == 37 and mt9c[(1, 0)] == 37 and mt9c[(1, 1)] == 33
    # Lower-bound L119-121 (0=a,1=p,2=q,3=r,4=x,5=y,6=z,7=e)
    check_lower_bound_subset(8, e9c, u9c, v9c, pa9c, pe9c, 9, 0, 0, [0, 1, 4, 5, 7], 37, failures, "B9_cube_L119")
    check_lower_bound_subset(8, e9c, u9c, v9c, pa9c, pe9c, 9, 0, 1, [0, 2, 3, 6, 7], 37, failures, "B9_cube_L120")
    check_lower_bound_subset(8, e9c, u9c, v9c, pa9c, pe9c, 9, 1, 0, [0, 1, 4, 5, 7], 37, failures, "B9_cube_L121")
    print("B9_CUBE_EXACT (2^8=256 subsets): exact PROOF.md L136 bounds (37,37,33) verified")

    p9b7, mb9b7, mt9b7 = analyze_gadget(8, e7, u7, v7, pa7, pe7, ell=9, charge_per_missing_port=2)
    assert mt9b7[(0, 0)] == 36
    assert max(mb9b7[(0, 1, 0, 1)], mb9b7[(0, 1, 1, 1)]) == 34
    assert max(mb9b7.get((0, 1, pu, 0), 0) for pu in (0, 1)) == 29
    assert mt9b7[(0, 1)] == 34 and mt9b7[(1, 0)] == 34
    assert mb9b7[(1, 1, 1, 1)] == 30
    assert max(mb9b7[(1, 1, 1, 0)], mb9b7[(1, 1, 0, 1)]) == 25
    assert mb9b7[(1, 1, 0, 0)] == 20
    assert mt9b7[(1, 1)] == 30
    # Lower-bound L123-125
    check_lower_bound_subset(8, e7, u7, v7, pa7, pe7, 9, 0, 0, [0, 3, 4, 7], 36, failures, "B7_L9_L123")
    check_lower_bound_subset(8, e7, u7, v7, pa7, pe7, 9, 0, 1, [0, 2, 3, 4, 5, 7], 34, failures, "B7_L9_L124")
    check_lower_bound_subset(8, e7, u7, v7, pa7, pe7, 9, 1, 0, [0, 1, 2, 4, 6, 7], 34, failures, "B7_L9_L125")
    print("B7_L9_EXACT (2^8=256 subsets): exact PROOF.md L138-140 table (36/34/29+2/30/25+2/20+4) verified")

    return {"b3": p3, "b7_l7": p7, "b9_cube": p9c, "b9_b7": p9b7}


# ---------------------------------------------------------------------------
# End-to-end exact global solver over ALL induced forests of G_H
# ---------------------------------------------------------------------------

def alpha_bruteforce(n: int, edges: list[tuple[int, int]]) -> int:
    adj_mask = [0] * n
    for u, v in edges:
        adj_mask[u] |= 1 << v
        adj_mask[v] |= 1 << u
    best = 0
    for mask in range(1 << n):
        ok = True
        for u in range(n):
            if ((mask >> u) & 1) and (adj_mask[u] & mask):
                ok = False
                break
        if ok:
            sz = mask.bit_count()
            if sz > best:
                best = sz
    return best


def exact_max_w_on_gh(
    n: int,
    edges: list[tuple[int, int]],
    ell: int,
    edge_modes: list[dict[tuple[int, int], list[tuple[int, int, int, int]]]],
) -> int:
    """
    Exact global maximum of w_ell(T) over ALL induced forests T of G_H.
    Enumerates S subset V(H) and branches over bridge port-connectivity modes,
    enforcing global acyclicity of the multigraph of conn=1 bridges on S and exact
    degree/isolation accounting on V(H). Zero assumptions on component separation.
    """
    k_iso = ell // 2
    k_base = k_iso + 1
    m = len(edges)
    best_total = 0

    for s_mask in range(1 << n):
        # For each edge i, filter to non-dominated modes for (u_in, v_in).
        # A mode m1=(pu, pv, conn, w) dominates m2=(pu, pv, conn, w') if w >= w'.
        # Even further, for fixed conn: adding a port (pu=1 or pv=1) can ONLY help
        # if it turns an isolated vertex u in S into non-isolated (saving k_iso).
        per_edge_opts: list[list[tuple[int, int, int, int]]] = []
        upper_rem = [0] * (m + 1)
        for i, (u, v) in enumerate(edges):
            u_in = (s_mask >> u) & 1
            v_in = (s_mask >> v) & 1
            opts = edge_modes[i][(u_in, v_in)]
            # Sort descending by internal weight for tight branch-and-bound
            opts_sorted = sorted(opts, key=lambda t: (-t[3], t[2]))
            per_edge_opts.append(opts_sorted)
        for i in range(m - 1, -1, -1):
            upper_rem[i] = upper_rem[i + 1] + per_edge_opts[i][0][3]

        base_s = k_base * s_mask.bit_count()
        max_iso_bonus = k_iso * s_mask.bit_count()
        if base_s + max_iso_bonus + upper_rem[0] <= best_total:
            continue

        # Union-find on S for conn=1 cycle detection, and port-deg counters
        parent = list(range(n))
        deg_s = [0] * n

        def find(x: int) -> int:
            while parent[x] != x:
                x = parent[x]
            return x

        def dfs(idx: int, cur_w: int) -> None:
            nonlocal best_total
            # Optimistic bound: assume every remaining undecided vertex in S gets +k_iso
            rem_iso = 0
            for x in range(n):
                if ((s_mask >> x) & 1) and deg_s[x] == 0:
                    rem_iso += k_iso
            if cur_w + rem_iso + upper_rem[idx] <= best_total:
                return
            if idx == m:
                total = cur_w + rem_iso
                if total > best_total:
                    best_total = total
                return

            u, v = edges[idx]
            for pu, pv, conn, w_e in per_edge_opts[idx]:
                if conn:
                    ru = find(u)
                    rv = find(v)
                    if ru == rv:
                        continue
                    # Union by saving old parent
                    old_rv = parent[rv]
                    parent[rv] = ru
                    deg_s[u] += pu
                    deg_s[v] += pv
                    dfs(idx + 1, cur_w + w_e)
                    deg_s[u] -= pu
                    deg_s[v] -= pv
                    parent[rv] = old_rv
                else:
                    deg_s[u] += pu
                    deg_s[v] += pv
                    dfs(idx + 1, cur_w + w_e)
                    deg_s[u] -= pu
                    deg_s[v] -= pv

        dfs(0, base_s)

    return best_total


def verify_end_to_end_graphs(gadgets: dict[str, dict]) -> None:
    # Named cubic graphs (planar: K4, Prism, Q3; non-planar bridgeless: K33, Petersen)
    # Note: K4 has 4V/6E, Prism has 6V/9E, K33 has 6V/9E, Q3 has 8V/12E, Petersen has 10V/15E.
    # Also specify a perfect matching M for each!
    named = [
        (
            "K4",
            4,
            [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)],
            {(0, 1), (2, 3)},
        ),
        (
            "Prism",
            6,
            [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5), (0, 3), (1, 4), (2, 5)],
            {(0, 3), (1, 4), (2, 5)},
        ),
        (
            "K3,3",
            6,
            [(0, 3), (0, 4), (0, 5), (1, 3), (1, 4), (1, 5), (2, 3), (2, 4), (2, 5)],
            {(0, 3), (1, 4), (2, 5)},
        ),
        (
            "Q3_Cube",
            8,
            [
                (0, 1), (1, 2), (2, 3), (0, 3),
                (4, 5), (5, 6), (6, 7), (4, 7),
                (0, 4), (1, 5), (2, 6), (3, 7),
            ],
            {(0, 4), (1, 5), (2, 6), (3, 7)},
        ),
        (
            "Petersen",
            10,
            [
                (0, 1), (1, 2), (2, 3), (3, 4), (0, 4),
                (5, 7), (7, 9), (6, 9), (6, 8), (5, 8),
                (0, 5), (1, 6), (2, 7), (3, 8), (4, 9),
            ],
            {(0, 5), (1, 6), (2, 7), (3, 8), (4, 9)},
        ),
    ]

    for name, n, edges, pm in named:
        # Verify 3-regularity and perfect matching
        deg = [0] * n
        for u, v in edges:
            deg[u] += 1
            deg[v] += 1
        assert all(d == 3 for d in deg), f"{name} not cubic"
        pm_v = {x for e in pm for x in e}
        assert len(pm) * 2 == n and len(pm_v) == n

        alpha = alpha_bruteforce(n, edges)

        w3 = exact_max_w_on_gh(n, edges, 3, [gadgets["b3"] for _ in edges])
        assert w3 == 14 * n + alpha, f"{name} L=3: got {w3}, expected {14*n + alpha}"

        w7 = exact_max_w_on_gh(n, edges, 7, [gadgets["b7_l7"] for _ in edges])
        assert w7 == 42 * n + alpha, f"{name} L=7: got {w7}, expected {42*n + alpha}"

        b9_modes = [
            gadgets["b9_cube"] if (min(u, v), max(u, v)) in pm else gadgets["b9_b7"]
            for (u, v) in edges
        ]
        w9 = exact_max_w_on_gh(n, edges, 9, b9_modes)
        assert w9 == (109 * n) // 2 + alpha, (
            f"{name} L=9: got {w9}, expected {(109*n)//2 + alpha}"
        )
        print(f"E2E_{name}: alpha={alpha}, w3={w3}==14n+a, w7={w7}==42n+a, w9={w9}==109n/2+a")


def verify_obs_ell_weighted_forest() -> None:
    """Directly verify obs:ell_weighted_forest on K4 x P_3 (12 vertices, 2^12 subsets)."""
    n = 4
    edges = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    # Max w_3(T) on K4
    best_w3 = 0
    for mask in range(1 << n):
        ok, deg, _ = is_forest_and_components(n, edges, mask)
        if ok:
            w = sum((3 if deg[v] == 0 else 2) for v in range(n) if (mask >> v) & 1)
            if w > best_w3:
                best_w3 = w

    # Strong product K4 x P_3: vertex (v, t) -> 3*v + t for v in 0..3, t in 0..2
    adj_set = set(edges) | {(v, u) for u, v in edges}
    sp_edges = []
    for v1 in range(n):
        for t1 in range(3):
            for v2 in range(n):
                for t2 in range(3):
                    a = 3 * v1 + t1
                    b = 3 * v2 + t2
                    if a >= b:
                        continue
                    same_or_adj_v = (v1 == v2) or ((v1, v2) in adj_set)
                    same_or_adj_t = abs(t1 - t2) <= 1
                    if same_or_adj_v and same_or_adj_t:
                        sp_edges.append((a, b))
    best_sp = 0
    for mask in range(1 << (3 * n)):
        ok, _, _ = is_forest_and_components(3 * n, sp_edges, mask)
        if ok and mask.bit_count() > best_sp:
            best_sp = mask.bit_count()
    assert best_w3 == best_sp == 4, f"obs:ell_weighted_forest check failed: {best_w3} vs {best_sp}"
    print(f"OBS_ELL_WEIGHTED_FOREST: K4 boxtimes P_3 exact 2^12 check = {best_sp} == max w_3(K4) = {best_w3}")


def check_sources_and_proof_audit() -> list[str]:
    failures: list[str] = []
    root = pathlib.Path(__file__).resolve().parents[3]
    tar_path = root / "tools" / ".arxiv_cache" / "eprint" / "2611.13917.src"
    tdir = root / "targets" / "diester-2611.13917-fvs-strong-product"
    target_md = (tdir / "TARGET.md").read_text(encoding="utf-8")
    proof_md = (tdir / "PROOF.md").read_text(encoding="utf-8")

    quote = "What is the computational complexity of \\fvs for $G \\boxtimes P_\\ell$ for odd $\\ell$ if \\fvs is efficiently solvable for $G$?"
    if quote not in target_md:
        failures.append("TARGET.md Question 7.3 quote missing")
    if not tar_path.exists():
        print("[SKIP] local tools/.arxiv_cache not present; skipping TeX snippet check")
    else:
        with tarfile.open(tar_path, "r:*") as tf:
            tex = tf.extractfile("arxiv.tex").read().decode("utf-8")
        if quote not in tex:
            failures.append("TARGET.md Question 7.3 quote mismatch with arxiv.tex")

    # Audit known citation / bridge-elimination issues in PROOF.md
    if "J. Combin. Theory Ser. B* 81 (2001)" in proof_md:
        failures.append(
            "PROOF.md L9 cites Mohar in J. Combin. Theory Ser. B Vol. 81 (2001), "
            "whereas Mohar's 'Face covers and the genus problem for apex graphs' is Vol. 82 (2001), pp. 102-117."
        )
    if "diamond edge-subdivision gadget" in proof_md or "diamond-chain" in proof_md:
        failures.append(
            "PROOF.md L9/L107 claims replacing a bridge edge xy in a cubic graph with a "
            "4-vertex diamond gadget/diamond-chain yields a bridgeless cubic graph, which is FALSE: "
            "replacing a bridge edge with any 2-terminal gadget leaves the two attachment edges as bridges! "
            "(Also general planar cubic graphs can have bridges.) Use 2-connected planar cubic graphs directly "
            "(Mohar, JCTB 82 (2001), 102-117) or a genuine bridge-eliminating reduction."
        )
    return failures


def main() -> int:
    failures: list[str] = []
    verify_obs_ell_weighted_forest()
    gadgets = verify_all_gadgets(failures)
    verify_end_to_end_graphs(gadgets)
    failures.extend(check_sources_and_proof_audit())
    if failures:
        for msg in failures:
            print(f"ERROR: {msg}")
        print("FAIL")
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
