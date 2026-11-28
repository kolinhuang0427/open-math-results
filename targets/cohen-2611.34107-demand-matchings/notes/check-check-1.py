"""Independent exact verifier for targets/cohen-2611.34107-demand-matchings."""

from __future__ import annotations

import itertools
import pathlib
import random
import tarfile
from collections import deque


def matchings_of(n: int, edges: list[tuple[int, int]]):
    """Enumerate all matchings as tuples of edges."""
    out: list[list[tuple[int, int]]] = [[]]
    for u, v in edges:
        cur_len = len(out)
        for i in range(cur_len):
            m = out[i]
            used = {x for e in m for x in e}
            if u not in used and v not in used:
                out.append(m + [(u, v)])
    return out


def color_mults(n: int, colors: list[int], m_edges: list[tuple[int, int]]) -> dict[int, int]:
    mult: dict[int, int] = {}
    for u, v in m_edges:
        mult[colors[u]] = mult.get(colors[u], 0) + 1
        mult[colors[v]] = mult.get(colors[v], 0) + 1
    return mult


def phi_k(mult: dict[int, int], demands: dict[int, int]) -> int:
    return sum(min(mult.get(eta, 0), k) for eta, k in demands.items())


def pi_k(mult: dict[int, int], demands: dict[int, int]) -> tuple[tuple[int, int], ...]:
    return tuple((eta, min(mult.get(eta, 0), demands[eta])) for eta in sorted(demands))


def augment_once_blossom(n: int, adj: list[list[int]], match: list[int]) -> list[int] | None:
    """Find an augmenting path via Edmonds blossom, flip it, and return the new valid matching."""
    match = list(match)
    for root in range(n):
        if match[root] != -1:
            continue
        parent = [-1] * n
        base = list(range(n))
        used = [False] * n
        blossom = [False] * n
        used[root] = True
        q = deque([root])

        def lca(a: int, b: int) -> int:
            seen = [False] * n
            while True:
                a = base[a]
                seen[a] = True
                if match[a] == -1:
                    break
                a = parent[match[a]]
            while True:
                b = base[b]
                if seen[b]:
                    return b
                b = parent[match[b]]

        def mark_path(v: int, b: int, children: int) -> None:
            while base[v] != b:
                blossom[base[v]] = blossom[base[match[v]]] = True
                parent[v] = children
                children = match[v]
                v = parent[match[v]]

        aug_end = -1
        while q and aug_end == -1:
            v = q.popleft()
            for to in adj[v]:
                if base[v] == base[to] or match[v] == to:
                    continue
                if to == root or (match[to] != -1 and parent[match[to]] != -1):
                    curbase = lca(v, to)
                    blossom = [False] * n
                    mark_path(v, curbase, to)
                    mark_path(to, curbase, v)
                    for i in range(n):
                        if blossom[base[i]]:
                            base[i] = curbase
                            if not used[i]:
                                used[i] = True
                                q.append(i)
                elif parent[to] == -1:
                    parent[to] = v
                    if match[to] == -1:
                        aug_end = to
                        break
                    to2 = match[to]
                    used[to2] = True
                    q.append(to2)
        if aug_end != -1:
            orig = list(match)
            v = aug_end
            while v != -1:
                pv = parent[v]
                ppv = match[pv] if pv != -1 else -1
                match[v] = pv
                match[pv] = v
                v = ppv
            # Verify valid matching & exact single augmenting-path symmetric difference
            adj_sets = [set(nbrs) for nbrs in adj]
            for u in range(n):
                w = match[u]
                if w != -1:
                    assert match[w] == u and w in adj_sets[u]
            sym_deg = [0] * n
            for u in range(n):
                if orig[u] != -1 and orig[u] != match[u]:
                    sym_deg[u] += 1
                if match[u] != -1 and match[u] != orig[u]:
                    sym_deg[u] += 1
            assert all(d in (0, 1, 2) for d in sym_deg)
            assert sym_deg.count(1) == 2
            return match
    return None


def project_g_matching(n: int, edge_set: set[tuple[int, int]], match_aux: list[int]) -> list[tuple[int, int]]:
    out = [(u, match_aux[u]) for u in range(n) if 0 <= match_aux[u] < n and u < match_aux[u]]
    used: set[int] = set()
    for u, v in out:
        assert (u, v) in edge_set
        assert u not in used and v not in used
        used.add(u)
        used.add(v)
    return out


def max_matching(n: int, edges: list[tuple[int, int]]) -> list[tuple[int, int]]:
    adj: list[list[int]] = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    match = [-1] * n
    while True:
        # Standard Edmonds augmentation
        found = False
        for root in range(n):
            if match[root] != -1:
                continue
            parent = [-1] * n
            base = list(range(n))
            used = [False] * n
            used[root] = True
            q = deque([root])

            def lca(a: int, b: int) -> int:
                seen = [False] * n
                while True:
                    a = base[a]
                    seen[a] = True
                    if match[a] == -1:
                        break
                    a = parent[match[a]]
                while True:
                    b = base[b]
                    if seen[b]:
                        return b
                    b = parent[match[b]]

            def mark(v: int, b: int, ch: int, bl: list[bool]) -> None:
                while base[v] != b:
                    bl[base[v]] = bl[base[match[v]]] = True
                    parent[v] = ch
                    ch = match[v]
                    v = parent[match[v]]

            aug_end = -1
            while q and aug_end == -1:
                v = q.popleft()
                for to in adj[v]:
                    if base[v] == base[to] or match[v] == to:
                        continue
                    if to == root or (match[to] != -1 and parent[match[to]] != -1):
                        cb = lca(v, to)
                        bl = [False] * n
                        mark(v, cb, to, bl)
                        mark(to, cb, v, bl)
                        for i in range(n):
                            if bl[base[i]]:
                                base[i] = cb
                                if not used[i]:
                                    used[i] = True
                                    q.append(i)
                    elif parent[to] == -1:
                        parent[to] = v
                        if match[to] == -1:
                            aug_end = to
                            break
                        to2 = match[to]
                        used[to2] = True
                        q.append(to2)
            if aug_end != -1:
                v = aug_end
                while v != -1:
                    pv = parent[v]
                    ppv = match[pv] if pv != -1 else -1
                    match[v] = pv
                    match[pv] = v
                    v = ppv
                found = True
                break
        if not found:
            break
    return [(u, match[u]) for u in range(n) if u < match[u]]


def build_g_prime(
    n: int,
    edges: list[tuple[int, int]],
    colors: list[int],
    demands: dict[int, int],
    m_edges: list[tuple[int, int]],
) -> tuple[int, list[list[int]], list[int]]:
    mult = color_mults(n, colors, m_edges)
    cov = [False] * n
    match_m = [-1] * n
    for u, v in m_edges:
        cov[u] = cov[v] = True
        match_m[u] = v
        match_m[v] = u

    next_id = n
    a_star = next_id
    next_id += 1
    z_sink = next_id
    next_id += 1

    r_node: dict[int, int] = {}
    for v in range(n):
        if not cov[v]:
            r_node[v] = next_id
            next_id += 1

    present_colors = sorted(set(colors))
    s_node: dict[int, int] = {}
    t_node: dict[int, int] = {}
    for eta in present_colors:
        if mult.get(eta, 0) <= demands[eta]:
            s_node[eta] = next_id
            t_node[eta] = next_id + 1
            next_id += 2

    adj: list[list[int]] = [[] for _ in range(next_id)]

    def add_e(u: int, v: int) -> None:
        adj[u].append(v)
        adj[v].append(u)

    for u, v in edges:
        add_e(u, v)

    match_g = [-1] * next_id
    for u, v in m_edges:
        match_g[u] = v
        match_g[v] = u
    for v, rv in r_node.items():
        add_e(v, rv)
        match_g[v] = rv
        match_g[rv] = v
        eta = colors[v]
        if mult.get(eta, 0) < demands[eta]:
            add_e(a_star, rv)

    for eta, sn in s_node.items():
        tn = t_node[eta]
        add_e(sn, tn)
        match_g[sn] = tn
        match_g[tn] = sn
        for v in range(n):
            if colors[v] == eta:
                if cov[v]:
                    add_e(sn, v)
                else:
                    add_e(tn, r_node[v])

    for v in range(n):
        if cov[v] and mult.get(colors[v], 0) > demands[colors[v]]:
            add_e(v, z_sink)

    return next_id, adj, match_g


def build_h_graph(
    n: int,
    edges: list[tuple[int, int]],
    colors: list[int],
    demands: dict[int, int],
    m_edges: list[tuple[int, int]],
) -> tuple[int, list[list[int]], list[int]]:
    """Build H(G^c, M, k) exactly as defined in PROOF.md Definition 3.4."""
    mult = color_mults(n, colors, m_edges)
    cov = [False] * n
    for u, v in m_edges:
        cov[u] = cov[v] = True

    next_id = n
    r_node = {}
    for v in range(n):
        if not cov[v]:
            r_node[v] = next_id
            next_id += 1

    present_colors = sorted(set(colors))
    c_eta_map: dict[int, list[int]] = {eta: [] for eta in present_colors}
    f_eta_map: dict[int, list[int]] = {eta: [] for eta in present_colors}
    for v in range(n):
        if cov[v]:
            c_eta_map[colors[v]].append(v)
        else:
            f_eta_map[colors[v]].append(v)

    s_nodes: dict[int, list[int]] = {}
    t_nodes: dict[int, list[int]] = {}
    for eta in present_colors:
        mu_eta = mult.get(eta, 0)
        if mu_eta >= demands[eta] + 2:
            c_eta = 0
        elif mu_eta == demands[eta] + 1:
            c_eta = min(1, len(c_eta_map[eta]), len(f_eta_map[eta]))
        else:
            c_eta = min(2, len(c_eta_map[eta]), len(f_eta_map[eta]))
        s_nodes[eta] = []
        t_nodes[eta] = []
        for _ in range(c_eta):
            s_nodes[eta].append(next_id)
            t_nodes[eta].append(next_id + 1)
            next_id += 2

    b_single: dict[int, int] = {}
    for eta in present_colors:
        if mult.get(eta, 0) == demands[eta] + 1:
            b_single[eta] = next_id
            next_id += 1

    b1 = next_id
    b2 = next_id + 1
    next_id += 2

    adj: list[list[int]] = [[] for _ in range(next_id)]

    def add_e(u: int, v: int) -> None:
        adj[u].append(v)
        adj[v].append(u)

    for u, v in edges:
        add_e(u, v)

    match_h = [-1] * next_id
    for u, v in m_edges:
        match_h[u] = v
        match_h[v] = u
    for v, rv in r_node.items():
        add_e(v, rv)
        match_h[v] = rv
        match_h[rv] = v
    for eta in present_colors:
        for sn, tn in zip(s_nodes[eta], t_nodes[eta]):
            add_e(sn, tn)
            match_h[sn] = tn
            match_h[tn] = sn
            for u in c_eta_map[eta]:
                add_e(sn, u)
            for v in f_eta_map[eta]:
                add_e(tn, r_node[v])
    for v in range(n):
        if cov[v]:
            eta = colors[v]
            if mult.get(eta, 0) == demands[eta] + 1:
                add_e(v, b_single[eta])
            elif mult.get(eta, 0) >= demands[eta] + 2:
                add_e(v, b1)
                add_e(v, b2)

    return next_id, adj, match_h


def verify_g_prime_vs_bruteforce() -> None:
    rng = random.Random(261134107)
    for _ in range(100):
        n = rng.randint(4, 8)
        edges = [(u, v) for u in range(n) for v in range(u + 1, n) if rng.randint(0, 2) == 0]
        edge_set = set(edges)
        num_c = rng.randint(2, 4)
        colors = [rng.randrange(num_c) for _ in range(n)]
        demands = {eta: rng.randint(1, 3) for eta in range(num_c)}
        all_m = matchings_of(n, edges)
        max_sz = max(len(m) for m in all_m)
        max_ms = [m for m in all_m if len(m) == max_sz]
        best_phi = max(phi_k(color_mults(n, colors, m), demands) for m in max_ms)

        m0 = max_matching(n, edges)
        assert len(m0) == max_sz
        phi0 = phi_k(color_mults(n, colors, m0), demands)
        n_gp, adj_gp, match_gp = build_g_prime(n, edges, colors, demands, m0)
        assert n_gp <= 4 * n + 2
        flipped = augment_once_blossom(n_gp, adj_gp, match_gp)
        has_aug = flipped is not None
        assert has_aug == (phi0 < best_phi), f"G' mismatch: has_aug={has_aug}, phi0={phi0}, best_phi={best_phi}"
        if flipped is not None:
            m1 = project_g_matching(n, edge_set, flipped)
            assert len(m1) == len(m0)
            assert phi_k(color_mults(n, colors, m1), demands) == phi0 + 1
    print("G_PRIME_EXACT: 100/100 graphs matched brute-force Theorem 2.4 / Prop 2.7 (with path flip)")


def verify_h_and_docs() -> list[str]:
    failures: list[str] = []

    # 0. Verify Section 1(1) 6-vertex example (no critical colors, G' succeeds)
    m_sec1 = [(1, 2), (4, 5)]
    c_sec1 = [0, 2, 1, 1, 2, 2]
    d_sec1 = {0: 1, 1: 2, 2: 1}
    e_sec1 = [(0, 1), (1, 2), (3, 4), (4, 5)]
    n_gp1, adj_gp1, match_gp1 = build_g_prime(6, e_sec1, c_sec1, d_sec1, m_sec1)
    flip_gp1 = augment_once_blossom(n_gp1, adj_gp1, match_gp1)
    assert flip_gp1 is not None
    m_sec1_new = project_g_matching(6, set(e_sec1), flip_gp1)
    assert len(m_sec1_new) == len(m_sec1)
    assert phi_k(color_mults(6, c_sec1, m_sec1_new), d_sec1) == 3
    print("G_PRIME_SECTION1_6V: missing-color relay detected & flipped by G'")

    # 1. Re-test 8-vertex k=(1,2,1) witness with updated Def 3.4 H(G^c, M, k)
    n = 8
    colors = [0, 0, 1, 1, 1, 1, 2, 2]
    demands = {0: 1, 1: 2, 2: 1}
    edges = [(0, 1), (1, 2), (3, 4), (5, 6), (6, 7)]
    m_cur = [(0, 1), (3, 4), (6, 7)]
    n_smaller = [(1, 2), (5, 6)]
    assert pi_k(color_mults(n, colors, m_cur), demands) == pi_k(color_mults(n, colors, n_smaller), demands)
    nh, adj_h, match_h = build_h_graph(n, edges, colors, demands, m_cur)
    flip_h = augment_once_blossom(nh, adj_h, match_h)
    h_has_aug = flip_h is not None
    print(f"H_WITNESS_8V: H_has_aug={h_has_aug}")
    if flip_h is None:
        failures.append("Updated Def 3.4 H failed on 8-vertex witness")
    else:
        m_red = project_g_matching(n, set(edges), flip_h)
        assert len(m_red) == len(m_cur) - 1
        assert pi_k(color_mults(n, colors, m_red), demands) == pi_k(color_mults(n, colors, m_cur), demands)

    # 2. Verify Section 1(2) 4-vertex tight k-tropical graph has H_has_aug=False
    nh4, adj_h4, match_h4 = build_h_graph(
        4, [(0, 1), (1, 2), (2, 3)], [0, 0, 1, 1], {0: 2, 1: 1}, [(0, 1), (2, 3)]
    )
    h4_has_aug = augment_once_blossom(nh4, adj_h4, match_h4) is not None
    assert not h4_has_aug
    print("H_SECTION1_4V: tight k-tropical graph has H_has_aug=False")

    # 3. Exhaustive brute-force comparison for tightened Def 3.4 H (c_eta <= 2) across 300 random graphs
    rng = random.Random(261134108)
    aug_yes = 0
    aug_no = 0
    for _ in range(300):
        n_r = rng.randint(4, 8)
        edges_r = [(u, v) for u in range(n_r) for v in range(u + 1, n_r) if rng.randint(0, 2) == 0]
        edge_set_r = set(edges_r)
        num_c = rng.randint(2, 4)
        colors_r = [rng.randrange(num_c) for _ in range(n_r)]
        demands_r = {eta: rng.randint(1, 4) for eta in range(num_c)}
        all_m = matchings_of(n_r, edges_r)
        m_test = rng.choice(all_m)
        prof_m = pi_k(color_mults(n_r, colors_r, m_test), demands_r)
        has_smaller_same_pi = any(
            len(m2) < len(m_test) and pi_k(color_mults(n_r, colors_r, m2), demands_r) == prof_m
            for m2 in all_m
        )
        nh_r, adj_r, match_r = build_h_graph(n_r, edges_r, colors_r, demands_r, m_test)
        assert nh_r <= 5 * n_r + 2
        e_h = sum(len(nbrs) for nbrs in adj_r) // 2
        assert e_h <= len(edges_r) + 7 * n_r
        flip_r = augment_once_blossom(nh_r, adj_r, match_r)
        h_aug = flip_r is not None
        assert h_aug == has_smaller_same_pi, (
            f"Def 3.4 mismatch: h_aug={h_aug}, has_smaller_same_pi={has_smaller_same_pi}"
        )
        if flip_r is not None:
            m_next = project_g_matching(n_r, edge_set_r, flip_r)
            assert len(m_next) == len(m_test) - 1
            assert pi_k(color_mults(n_r, colors_r, m_next), demands_r) == prof_m
            aug_yes += 1
        else:
            aug_no += 1
    print(f"H_DEF34_EXACT: 300/300 graphs matched brute-force Theorem 3.2 (with path flip; aug={aug_yes}, no={aug_no})")

    # 4. Check TARGET.md quote and PROOF.md consistency
    root = pathlib.Path(__file__).resolve().parents[3]
    tar_path = root / "tools" / ".arxiv_cache" / "eprint" / "2611.34107.src"
    target_md = (
        root / "targets" / "cohen-2611.34107-demand-matchings" / "TARGET.md"
    ).read_text(encoding="utf-8")
    proof_md = (
        root / "targets" / "cohen-2611.34107-demand-matchings" / "PROOF.md"
    ).read_text(encoding="utf-8")
    quote = "We leave the extension of these two theorems to demands open."
    if quote not in target_md:
        failures.append("TARGET.md L14 quote missing")
    if not tar_path.exists():
        print("[SKIP] local tools/.arxiv_cache not present; skipping TeX snippet check")
    else:
        with tarfile.open(tar_path, "r:*") as tf:
            tex = tf.extractfile("redaction-article.tex").read().decode("utf-8")
        if quote not in tex:
            failures.append("TARGET.md L14 quote mismatch with redaction-article.tex")

    if "Theorem 3.1" in proof_md or "Theorem 4.1" in proof_md:
        failures.append("Stale wrong theorem number Theorem 3.1 / 4.1 in PROOF.md")
    if "Theorem 3.4 (`th:MaxTM`), Theorem 4.4 (`th:red`)" not in proof_md:
        failures.append("Expected compiled theorem numbers Theorem 3.4 / 4.4 missing in PROOF.md")
    if "its $M$-covered start $x_i$ to its $M$-covered end $x'_i$" in proof_md:
        failures.append("Broken Def 3.1 L92 phrasing still present in PROOF.md")
    if "all $q_\\eta$ relays of color $\\eta$ share the same orientation" in proof_md:
        failures.append("Stale false orientation claim still present in PROOF.md")
    if "no two relays of color $\\eta$ in $\\mathcal{P}$ can share the same orientation" not in proof_md:
        failures.append("Expected corrected Lemma 3.3 orientation proof missing in PROOF.md")
    if "P = (u_1, u_2, v_1, v_2)" not in proof_md:
        failures.append("Expected L21 fix P = (u_1, u_2, v_1, v_2) missing in PROOF.md")

    return failures


def main() -> int:
    verify_g_prime_vs_bruteforce()
    failures = verify_h_and_docs()
    if failures:
        for msg in failures:
            print(f"ERROR: {msg}")
        print("FAIL")
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
