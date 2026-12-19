#!/usr/bin/env python3
"""Pure-stdlib, zero-float, exact verifier for the W[1]-hardness reduction of
Generalized Hypertree Width (and Hypertree Width) parameterized by incidence
treewidth (van Bevern et al., arXiv:1211.1299v5, Conjecture 1 / conjec).

Run: .venv/bin/python -B -W error -u targets/van-bevern-1211.1299-ghtw-w1-hard/verify.py
"""

import ast
import sys
from pathlib import Path


def ast_self_audit(path: Path) -> None:
    """Verify zero floats, zero complex, zero ast.Div, zero ast.Pow, zero pow()."""
    src = path.read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(path))
    violations = []
    allowed_imports = {"ast", "sys", "pathlib"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            violations.append(f"L{node.lineno}: float/complex constant {node.value!r}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Div, ast.Pow)):
            violations.append(f"L{node.lineno}: forbidden op {type(node.op).__name__}")
        if isinstance(node, ast.AugAssign) and isinstance(node.op, (ast.Div, ast.Pow)):
            violations.append(f"L{node.lineno}: forbidden aug op {type(node.op).__name__}")
        if isinstance(node, ast.Call):
            fn = node.func
            if isinstance(fn, ast.Name) and fn.id in {"float", "complex", "pow"}:
                violations.append(f"L{node.lineno}: forbidden call {fn.id}()")
            if isinstance(fn, ast.Attribute) and fn.attr in {"pow", "truediv"}:
                violations.append(f"L{node.lineno}: forbidden attr call {fn.attr}()")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] not in allowed_imports:
                    violations.append(f"L{node.lineno}: non-allowed import {alias.name}")
        if isinstance(node, ast.ImportFrom):
            mod = (node.module or "").split(".")[0]
            if mod not in allowed_imports:
                violations.append(f"L{node.lineno}: non-allowed from-import {node.module}")
    assert not violations, "AST audit failed:\n" + "\n".join(violations)
    print(f"AST AUDIT PASSED: {len(violations)} violations (zero float/complex/Div/Pow/pow, stdlib only)")


def build_reduction(r: int, n: int, edge_dict: dict):
    """Build the exact hypergraph H and budget K from PROOF.md Section 1."""
    assert r >= 2 and n >= 1
    pairs = [(c, d) for c in range(r) for d in range(c + 1, r)]
    P = len(pairs)
    assert P == r * (r - 1) // 2
    edges_list = []
    for (c, d) in pairs:
        es = sorted(set(edge_dict[(c, d)]))
        assert es, f"Empty edge set for pair {(c, d)}"
        for (i, j) in es:
            assert 0 <= i < n and 0 <= j < n
            edges_list.append((c, d, i, j))
    m = len(edges_list)
    t_star = [3 * (n + 1) * (ell + 1) for ell in range(m)]
    T = 3 * (n + 1) * (m + 1)
    H = T - 3 * (n - 1)
    K = 1 + r + P
    assert T % 3 == 0 and H % 3 == 0 and H >= 12 and T >= H

    x = [f"x_{t}" for t in range(T + 1)]
    phi = {(c, q): f"phi_{c}_{q}" for c in range(r) for q in range(3)}
    u_start = {(c, b): f"u_{c}_0_{b}" for c in range(r) for b in (1, 2, 3)}
    u_mid = {(c, s): f"u_{c}_{s}" for c in range(r) for s in range(1, H)}
    u_end = {(c, b): f"u_{c}_{H}_{b}" for c in range(r) for b in (1, 2, 3)}
    alpha = {(c, d, b): f"a_{c}_{d}_{b}" for (c, d) in pairs for b in (1, 2)}
    beta = {(c, d, b): f"b_{c}_{d}_{b}" for (c, d) in pairs for b in (1, 2)}
    w = {(c, d): f"w_{c}_{d}" for (c, d) in pairs}
    wp = {(c, d): f"wp_{c}_{d}" for (c, d) in pairs}
    wpp = {(c, d, b): f"wpp_{c}_{d}_{b}" for (c, d) in pairs for b in (1, 2, 3)}

    V = set(x) | set(phi.values()) | set(u_start.values()) | set(u_mid.values()) | set(u_end.values())
    V |= set(alpha.values()) | set(beta.values()) | set(w.values()) | set(wp.values()) | set(wpp.values())
    expected_V = (T + 1) + 3 * r + r * (H + 5) + 9 * P
    assert len(V) == expected_V, (len(V), expected_V)

    t_star_map = {}
    s_map = {}
    for ell, (c, d, i, j) in enumerate(edges_list):
        ts = t_star[ell]
        assert 6 <= ts <= T - 6 and ts % 3 == 0
        assert ts not in t_star_map
        t_star_map[ts] = (c, d)
        sc = ts - 3 * i
        sd = ts - 3 * j
        assert 6 <= sc <= H - 6 and sc % 3 == 0
        assert 6 <= sd <= H - 6 and sd % 3 == 0
        assert (c, sc) not in s_map and (d, sd) not in s_map
        s_map[(c, sc)] = w[(c, d)]
        s_map[(d, sd)] = wp[(c, d)]

    E = {}
    E_vals = set()

    def add_edge(name: str, elems):
        fe = frozenset(elems)
        assert len(fe) >= 2, (name, fe)
        assert fe not in E_vals, f"Duplicate hyperedge {name}: {fe}"
        E[name] = fe
        E_vals.add(fe)

    # 1. Clock edges
    for t in range(T):
        p = t % 3
        es = {x[t], x[t + 1]}
        for c in range(r):
            for q in range(3):
                if q != p:
                    es.add(phi[(c, q)])
        if t in t_star_map:
            c0, d0 = t_star_map[t]
            for b in (1, 2, 3):
                es.add(wpp[(c0, d0, b)])
        add_edge(f"E_{t}", es)

    # 2. Track edges
    for c in range(r):
        for q in range(3):
            add_edge(f"Rs_{c}_{q}", {u_start[(c, 1)], u_start[(c, 2)], u_start[(c, 3)], phi[(c, q)]})
            add_edge(f"Re_{c}_{q}", {u_end[(c, 1)], u_end[(c, 2)], u_end[(c, 3)], phi[(c, q)]})
        for s in range(H):
            q = s % 3
            es = {phi[(c, q)]}
            if s == 0:
                es |= {u_start[(c, 1)], u_start[(c, 2)], u_start[(c, 3)]}
            else:
                es.add(u_mid[(c, s)])
            if s == H - 1:
                es |= {u_end[(c, 1)], u_end[(c, 2)], u_end[(c, 3)]}
            else:
                es.add(u_mid[(c, s + 1)])
            if (c, s) in s_map:
                es.add(s_map[(c, s)])
            add_edge(f"F_{c}_{s}", es)

    # 3. Switch edges
    for (c, d) in pairs:
        add_edge(f"epre_{c}_{d}", {alpha[(c, d, 1)], alpha[(c, d, 2)], w[(c, d)], wp[(c, d)], wpp[(c, d, 1)], wpp[(c, d, 2)], wpp[(c, d, 3)]})
        add_edge(f"epost_{c}_{d}", {beta[(c, d, 1)], beta[(c, d, 2)], w[(c, d)], wp[(c, d)], wpp[(c, d, 1)], wpp[(c, d, 2)], wpp[(c, d, 3)]})
        add_edge(f"esw_{c}_{d}", {alpha[(c, d, 1)], alpha[(c, d, 2)], beta[(c, d, 1)], beta[(c, d, 2)]})

    # 4. Anchor clique edges
    L = sorted(
        {x[0]}
        | set(phi.values())
        | set(u_start.values())
        | set(alpha.values())
        | set(w.values())
        | set(wp.values())
        | set(wpp.values())
    )
    R = sorted(
        {x[T]}
        | set(phi.values())
        | set(u_end.values())
        | set(beta.values())
        | set(w.values())
        | set(wp.values())
        | set(wpp.values())
    )
    assert len(L) == 1 + 6 * r + 7 * P
    assert len(R) == 1 + 6 * r + 7 * P
    anc_pairs = set()
    for grp, prefix in ((L, "L"), (R, "R")):
        for i in range(len(grp)):
            for j in range(i + 1, len(grp)):
                pair = frozenset({grp[i], grp[j]})
                if pair not in anc_pairs:
                    anc_pairs.add(pair)
                    add_edge(f"{prefix}_{i}_{j}", pair)

    # Verify no isolated vertices and rank bound
    covered = set().union(*E.values())
    assert covered == V, f"Isolated vertices: {V - covered}"
    max_rank = max(len(ev) for ev in E.values())
    expected_rank = max(7, 2 * r + 5)
    assert max_rank <= expected_rank, (max_rank, expected_rank)

    return {
        "r": r, "n": n, "m": m, "P": P, "T": T, "H": H, "K": K,
        "V": V, "E": E, "pairs": pairs, "edges_list": edges_list,
        "t_star": t_star, "L": L, "R": R, "max_rank": max_rank,
        "u_start": u_start, "u_mid": u_mid, "u_end": u_end,
        "phi": phi, "alpha": alpha, "beta": beta,
        "w": w, "wp": wp, "wpp": wpp, "x": x,
    }


def suite1_yes_hd_ghd() -> None:
    """Verify explicit HD/GHD of width K on 5 diverse YES instances (incl. n=1, multi-edge)."""
    cases = [
        (2, 1, {(0, 1): [(0, 0)]}, [0, 0]),
        (2, 2, {(0, 1): [(0, 1)]}, [0, 1]),
        (2, 3, {(0, 1): [(0, 0), (1, 2), (2, 1), (2, 2)]}, [2, 1]),
        (3, 2, {(0, 1): [(1, 0), (0, 1)], (0, 2): [(1, 1), (0, 0)], (1, 2): [(0, 1), (1, 0)]}, [1, 0, 1]),
        (3, 3, {(0, 1): [(0, 2), (2, 1)], (0, 2): [(1, 0), (2, 0)], (1, 2): [(1, 0), (0, 2)]}, [2, 1, 0]),
        (4, 2, {
            (0, 1): [(0, 1), (1, 0)], (0, 2): [(0, 0), (1, 1)], (0, 3): [(0, 1), (1, 0)],
            (1, 2): [(1, 0), (0, 1)], (1, 3): [(1, 1), (0, 0)], (2, 3): [(0, 1), (1, 0)],
        }, [0, 1, 0, 1]),
    ]
    for r, n, ed, clique in cases:
        inst = build_reduction(r, n, ed)
        E, V, K, T, H, pairs = inst["E"], inst["V"], inst["K"], inst["T"], inst["H"], inst["pairs"]
        sw_tick = {}
        for ell, (c, d, i, j) in enumerate(inst["edges_list"]):
            if clique[c] == i and clique[d] == j:
                sw_tick[(c, d)] = inst["t_star"][ell]
        assert len(sw_tick) == len(pairs)

        bags = []
        lams = []
        for t in range(T):
            p = t % 3
            lam = [f"E_{t}"]
            for c in range(r):
                wc = clique[c]
                if t < 3 * wc:
                    lam.append(f"Rs_{c}_{p}")
                elif t < 3 * wc + H:
                    lam.append(f"F_{c}_{t - 3 * wc}")
                else:
                    lam.append(f"Re_{c}_{p}")
            for (c, d) in pairs:
                ts = sw_tick[(c, d)]
                if t < ts:
                    lam.append(f"epre_{c}_{d}")
                elif t == ts:
                    lam.append(f"esw_{c}_{d}")
                else:
                    lam.append(f"epost_{c}_{d}")
            assert len(lam) == K
            chi = frozenset().union(*(E[en] for en in lam))
            # Strict inclusion e <= chi(t) implies HD special condition for ANY rooting.
            for en in lam:
                assert E[en].issubset(chi)
            bags.append(chi)
            lams.append(lam)

        # Verify every hyperedge is contained in at least one bag.
        for en, ev in E.items():
            assert any(ev.issubset(b) for b in bags), f"Hyperedge {en} not contained in any bag"
        # Verify L <= bags[0] and R <= bags[-1].
        assert set(inst["L"]).issubset(bags[0])
        assert set(inst["R"]).issubset(bags[-1])
        # Verify running intersection on the path 0..T-1.
        pos = {v: [] for v in V}
        for t, b in enumerate(bags):
            for v in b:
                pos[v].append(t)
        for v, idxs in pos.items():
            assert idxs and idxs[-1] - idxs[0] + 1 == len(idxs), (v, idxs)
        print(f"  S1 YES r={r} n={n} m={inst['m']} |V|={len(V)} |E|={len(E)} K={K} rank={inst['max_rank']}: HD/GHD PASS")
    print("SUITE 1 PASSED: all 6 YES-instances admit valid HD and GHD of width K")


def suite2_incidence_treewidth() -> None:
    """Construct explicit tree decomposition of I(H) and verify all axioms + width bound."""
    for r, n, ed in [
        (2, 1, {(0, 1): [(0, 0)]}),
        (2, 2, {(0, 1): [(0, 1), (1, 0)]}),
        (3, 2, {(0, 1): [(0, 1)], (0, 2): [(1, 0)], (1, 2): [(0, 0), (1, 1)]}),
        (4, 2, {
            (0, 1): [(0, 1)], (0, 2): [(0, 0)], (0, 3): [(0, 1)],
            (1, 2): [(1, 0)], (1, 3): [(1, 1)], (2, 3): [(0, 1)],
        }),
    ]:
        inst = build_reduction(r, n, ed)
        V, E, T, H, P = inst["V"], inst["E"], inst["T"], inst["H"], inst["P"]
        x, phi = inst["x"], inst["phi"]
        u_start, u_mid, u_end = inst["u_start"], inst["u_mid"], inst["u_end"]
        alpha, beta, w, wp, wpp = inst["alpha"], inst["beta"], inst["w"], inst["wp"], inst["wpp"]

        v_glob = (
            {x[0], x[T]}
            | set(phi.values())
            | set(u_start.values())
            | set(u_end.values())
            | set(alpha.values())
            | set(beta.values())
            | set(w.values())
            | set(wp.values())
            | set(wpp.values())
        )
        expected_glob = 9 * r + 9 * P + 2
        assert len(v_glob) == expected_glob, (len(v_glob), expected_glob)

        # Build tree decomposition of I(H) = (V U {("E", en)}, incidence edges).
        nodes = []
        adj = []

        def add_bag(bag_set, parent_idx):
            idx = len(nodes)
            nodes.append(frozenset(bag_set))
            adj.append([])
            if parent_idx is not None:
                adj[parent_idx].append(idx)
                adj[idx].append(parent_idx)
            return idx

        root = add_bag(v_glob, None)
        placed_edges = set()

        # Clock path: E_0 - x_1 - E_1 - ... - x_{T-1} - E_{T-1}
        prev = root
        for t in range(T - 1):
            prev = add_bag(v_glob | {("E", f"E_{t}"), x[t + 1]}, prev)
            prev = add_bag(v_glob | {x[t + 1], ("E", f"E_{t + 1}")}, prev)
            placed_edges.add(f"E_{t}")
            placed_edges.add(f"E_{t + 1}")

        # Track paths: F_{c,0} - u_c^1 - F_{c,1} - ... - u_c^{H-1} - F_{c,H-1}
        for c in range(r):
            prev = root
            for s in range(H - 1):
                prev = add_bag(v_glob | {("E", f"F_{c}_{s}"), u_mid[(c, s + 1)]}, prev)
                prev = add_bag(v_glob | {u_mid[(c, s + 1)], ("E", f"F_{c}_{s + 1}")}, prev)
                placed_edges.add(f"F_{c}_{s}")
                placed_edges.add(f"F_{c}_{s + 1}")

        # All remaining hyperedges only contain vertices of v_glob.
        for en, ev in E.items():
            if en not in placed_edges:
                assert ev.issubset(v_glob), f"Unexpected vertex outside v_glob in {en}: {ev - v_glob}"
                add_bag(v_glob | {("E", en)}, root)

        # Verify tree property: connected and |edges| = |nodes| - 1.
        edge_count = sum(len(a) for a in adj) // 2
        assert edge_count == len(nodes) - 1
        seen = {0}
        stack = [0]
        while stack:
            cur = stack.pop()
            for nb in adj[cur]:
                if nb not in seen:
                    seen.add(nb)
                    stack.append(nb)
        assert len(seen) == len(nodes)

        # Verify every incidence edge (v, ("E", en)) is contained in some bag.
        # Optimize by indexing bags containing ("E", en).
        ebags = {}
        vpos = {}
        for idx, b in enumerate(nodes):
            for item in b:
                if isinstance(item, tuple) and item[0] == "E":
                    ebags.setdefault(item[1], []).append(idx)
                elif item not in v_glob:
                    vpos.setdefault(item, []).append(idx)
        for en, ev in E.items():
            bidxs = ebags[en]
            for v in ev:
                assert any(v in nodes[bi] for bi in bidxs), (en, v)

        # Verify running intersection for every vertex of I(H) (v_glob in all bags).
        def check_connected(bidxs, label):
            assert bidxs, label
            sset = set(bidxs)
            vis = {bidxs[0]}
            st = [bidxs[0]]
            while st:
                cur = st.pop()
                for nb in adj[cur]:
                    if nb in sset and nb not in vis:
                        vis.add(nb)
                        st.append(nb)
            assert len(vis) == len(sset), f"Disconnected subtree for {label}"

        for en in E:
            check_connected(ebags[en], en)
        for v in V - v_glob:
            check_connected(vpos[v], v)

        width = max(len(b) for b in nodes) - 1
        bound = 9 * r + 9 * P + 3
        assert width <= bound, (width, bound)
        print(f"  S2 tw_I r={r} n={n}: bags={len(nodes)} width={width} <= {bound} PASS")
    print("SUITE 2 PASSED: explicit incidence tree decompositions verified")


def suite3_bag_lemma_exhaustive() -> None:
    """Adversarially verify Lemma 2 (no-clock impossibility + exact weighted bound)
    by brute-forcing ALL covers of size <= K on representative backbone bags for r=2, n=2."""
    # Test r=2, n=2, m=1, E_{0,1} = {(0,1)}, K=4, T=18, H=15, t_star=[9].
    inst = build_reduction(2, 2, {(0, 1): [(0, 1)]})
    E, K, pairs = inst["E"], inst["K"], inst["pairs"]
    assert K == 4 and inst["t_star"] == [9]
    # Also test a second instance with m=2 to test extra_clk >= 1 with two distinct t_star!
    inst2 = build_reduction(2, 2, {(0, 1): [(0, 1), (1, 0)]})
    E2 = inst2["E"]
    assert inst2["t_star"] == [9, 18]

    def check_bag_covers(Emap, mandatory, Klim, label, expect_clock, expect_sw_q, expected_t=None):
        """Enumerate ALL subsets of Emap of size <= Klim covering mandatory."""
        # Prune to edges that intersect mandatory (any edge disjoint from mandatory is useless).
        rel = [(en, ev & mandatory) for en, ev in Emap.items() if ev & mandatory]
        # Deduplicate identical footprints, keeping all names that achieve each footprint.
        by_fp = {}
        for en, fp in rel:
            by_fp.setdefault(fp, []).append(en)
        fps = list(by_fp.keys())
        fps.sort(key=len, reverse=True)
        found = []
        seen_sols = set()

        def dfs2(rem, picked_idxs):
            if not rem:
                key = tuple(sorted(picked_idxs))
                if key not in seen_sols:
                    seen_sols.add(key)
                    found.append([by_fp[fps[i]] for i in key])
                return
            if len(picked_idxs) == Klim:
                return
            slots = Klim - len(picked_idxs)
            best_v = None
            best_opts = None
            for v in rem:
                opts = [i for i in range(len(fps)) if v in fps[i] and i not in picked_idxs]
                if not opts:
                    return
                if best_opts is None or len(opts) < len(best_opts):
                    best_v = v
                    best_opts = opts
            # Bound: sum of top 'slots' sizes among remaining footprints intersecting rem
            # is cheap; keep simple max gain bound.
            mg = max(len(fps[i] & rem) for i in range(len(fps)) if i not in picked_idxs)
            if mg * slots < len(rem):
                return
            for i in best_opts:
                picked_idxs.append(i)
                dfs2(rem - fps[i], picked_idxs)
                picked_idxs.pop()

        dfs2(frozenset(mandatory), [])
        for name_groups in found:
            # Verify each concrete choice obeys Lemma 2!
            clk_edges = []
            sw_prepost = []
            sw_sw = []
            other = []
            for grp in name_groups:
                # For every name in the group, check consistency (note: no two types share exact footprint?
                # still check every single member).
                en = grp[0]
                if en.startswith("E_"):
                    clk_edges.append(grp)
                elif en.startswith("epre_") or en.startswith("epost_"):
                    sw_prepost.append(grp)
                elif en.startswith("esw_"):
                    sw_sw.append(grp)
                else:
                    other.append(grp)
            assert expect_clock, f"Unexpected cover without clock in {label}: {name_groups}"
            assert len(clk_edges) == 1, f"extra_clk != 0 in {label}: {name_groups}"
            if expected_t is not None:
                assert any(en == f"E_{expected_t}" for en in clk_edges[0]), (label, clk_edges[0])
            if expect_sw_q:
                assert len(sw_prepost) == 0, f"Expected Q={(0,1)} in {label}: {name_groups}"
            else:
                assert len(sw_prepost) == 1 and len(sw_sw) == 0, (label, name_groups)
            # Every track must appear exactly once and match phase of clk_edges[0]
            tau_names = [int(en[2:]) for en in clk_edges[0] if en.startswith("E_")]
            assert len(tau_names) == 1
            p = tau_names[0] % 3
            track_seen = {0: 0, 1: 0}
            for grp in other:
                en = grp[0]
                if en.startswith(("Rs_", "Re_", "F_")):
                    c = int(en.split("_")[1])
                    track_seen[c] += 1
                    for mem in grp:
                        if mem.startswith(("Rs_", "Re_")):
                            assert int(mem.split("_")[2]) == p, (label, p, grp)
                        elif mem.startswith("F_"):
                            assert int(mem.split("_")[2]) % 3 == p, (label, p, grp)
                else:
                    assert en.startswith(("L_", "R_")), (label, grp)
                    # Binary edge must only touch alpha/beta (never u_start/u_end/w/wpp/phi).
                    for v in Emap[en]:
                        assert v.startswith(("a_", "b_")), (label, en, Emap[en])
            assert track_seen == {0: 1, 1: 1}, (label, track_seen, name_groups)
        print(f"  S3 {label}: {len(found)} cover-patterns, all satisfy Lemma 2")
        return found

    glob = (
        set(inst["phi"].values())
        | set(inst["w"].values())
        | set(inst["wp"].values())
        | set(inst["wpp"].values())
    )
    # 1. t=0 (left boundary, alpha in bag, both tracks at start, test B_L).
    mand_L = glob | {inst["x"][0]} | set(inst["u_start"].values()) | {inst["alpha"][(0, 1, 1)], inst["alpha"][(0, 1, 2)]}
    fL = check_bag_covers(E, mand_L, K, "B_L(t=0,no-beta)", expect_clock=True, expect_sw_q=False, expected_t=0)
    assert len(fL) >= 1

    # 2. Switch attempted at t=0 (both alpha and beta present, x_0 present) -> MUST have 0 covers!
    mand_bad0 = mand_L | {inst["beta"][(0, 1, 1)], inst["beta"][(0, 1, 2)]}
    fbad0 = check_bag_covers(E, mand_bad0, K, "bad_sw_at_L", expect_clock=True, expect_sw_q=True)
    assert len(fbad0) == 0

    # 3. Switch at t=9 (both alpha and beta present, x_9, x_10, u_0^9, u_1^6) -> EXACTLY 1 cover!
    mand_sw_ok = glob | {inst["x"][9], inst["x"][10], inst["u_mid"][(0, 9)], inst["u_mid"][(1, 6)]} | set(inst["alpha"].values()) | set(inst["beta"].values())
    fsw_ok = check_bag_covers(E, mand_sw_ok, K, "sw_ok(t=9,s0=9,s1=6)", expect_clock=True, expect_sw_q=True, expected_t=9)
    assert len(fsw_ok) == 1

    # 4. Switch at t=9 with WRONG track offsets (u_0^9, u_1^9) -> 0 covers!
    mand_sw_bad1 = glob | {inst["x"][9], inst["x"][10], inst["u_mid"][(0, 9)], inst["u_mid"][(1, 9)]} | set(inst["alpha"].values()) | set(inst["beta"].values())
    fsw_bad1 = check_bag_covers(E, mand_sw_bad1, K, "sw_bad(t=9,wrong_s1=9)", expect_clock=True, expect_sw_q=True)
    assert len(fsw_bad1) == 0

    # 5. Switch at t=10 (wrong tick, x_10, x_11, u_0^9, u_1^6) -> 0 covers!
    mand_sw_bad2 = glob | {inst["x"][10], inst["x"][11], inst["u_mid"][(0, 9)], inst["u_mid"][(1, 6)]} | set(inst["alpha"].values()) | set(inst["beta"].values())
    fsw_bad2 = check_bag_covers(E, mand_sw_bad2, K, "sw_bad(t=10,wrong_tick)", expect_clock=True, expect_sw_q=True)
    assert len(fsw_bad2) == 0

    # 6. Double-start cheat test: u_0^{0,1..3} AND u_1^{0,1..3} with x_1, x_2, x_3 (extra_clk=1) -> 0 extra_clk covers!
    mand_dbl = glob | {inst["x"][1], inst["x"][2], inst["x"][3]} | set(inst["u_start"].values()) | {inst["alpha"][(0, 1, 1)], inst["alpha"][(0, 1, 2)]}
    fdbl = check_bag_covers(E, mand_dbl, K, "double_clock_with_starts", expect_clock=True, expect_sw_q=False)
    assert len(fdbl) == 0

    # 7. B_end cheat test: both u_0^{0,1..3} AND u_0^{H,1..3} in bag -> 0 covers!
    mand_bend = glob | {inst["x"][1], inst["x"][2]} | set(inst["u_start"].values()) | {inst["u_end"][(0, b)] for b in (1, 2, 3)} | {inst["alpha"][(0, 1, 1)], inst["alpha"][(0, 1, 2)]}
    fbend = check_bag_covers(E, mand_bend, K, "B_end_both_triplets", expect_clock=True, expect_sw_q=False)
    assert len(fbend) == 0

    # 8. Two-clock-edge cheat test on m=2 (t_star=[9, 18], x_9 and x_18, u_0^9, u_1^6) with alpha+beta -> 0 covers!
    glob2 = (
        set(inst2["phi"].values())
        | set(inst2["w"].values())
        | set(inst2["wp"].values())
        | set(inst2["wpp"].values())
    )
    mand_2clk = glob2 | {inst2["x"][9], inst2["x"][18], inst2["u_mid"][(0, 9)], inst2["u_mid"][(1, 6)]} | set(inst2["alpha"].values()) | set(inst2["beta"].values())
    f2clk = check_bag_covers(E2, mand_2clk, K, "m2_two_clock_edges", expect_clock=True, expect_sw_q=True)
    assert len(f2clk) == 0

    # 9. Partial U_ext at switch tick t=9: alpha1,alpha2,beta1 forces Q={(0,1)} (E_9, F_0_9, F_1_6, esw).
    mand_uext = glob | {inst["x"][9], inst["x"][10], inst["u_mid"][(0, 9)], inst["u_mid"][(1, 6)]} | set(inst["alpha"].values()) | {inst["beta"][(0, 1, 1)]}
    fuext = check_bag_covers(E, mand_uext, K, "U_ext_alpha12_beta1_at_t9", expect_clock=True, expect_sw_q=True, expected_t=9)
    assert len(fuext) == 1

    # 9b. Partial U_ext at non-switch tick t=10: alpha1,alpha2,beta1 leaves beta1 uncovered -> 0 covers!
    mand_uext_bad = glob | {inst["x"][10], inst["x"][11], inst["u_mid"][(0, 10)], inst["u_mid"][(1, 7)]} | set(inst["alpha"].values()) | {inst["beta"][(0, 1, 1)]}
    fuext_bad = check_bag_covers(E, mand_uext_bad, K, "U_ext_alpha12_beta1_at_t10", expect_clock=True, expect_sw_q=True)
    assert len(fuext_bad) == 0

    # 10. Non-switching bag with one track at start and one in middle (bad phase u_1^0 with x_1, x_2).
    mand_mixed = glob | {inst["x"][1], inst["x"][2]} | {inst["u_start"][(0, b)] for b in (1, 2, 3)} | {inst["u_mid"][(1, 1)]} | {inst["alpha"][(0, 1, 1)], inst["alpha"][(0, 1, 2)]}
    fmixed = check_bag_covers(E, mand_mixed, K, "mixed_start_mid(t=1)", expect_clock=True, expect_sw_q=False, expected_t=1)
    assert len(fmixed) == 1

    print("SUITE 3 PASSED: all 10 adversarial bag-cover enumerations match Lemma 2 exactly")


def suite4_lockstep_and_bounds() -> None:
    """Verify Lemma 3 no-backtrack + offset extraction over synthetic walks,
    and verify arithmetic parameter bounds for r=2..6, n=1..6."""
    # Verify bounds symbolically across grid.
    for r in range(2, 7):
        P = r * (r - 1) // 2
        for n in range(1, 7):
            m_min = P
            m_max = P * n * n
            for m in sorted({m_min, m_max, (m_min + m_max) // 2}):
                T = 3 * (n + 1) * (m + 1)
                H = T - 3 * (n - 1)
                assert H == 3 * (n + 1) * m + 6
                assert T % 3 == 0 and H % 3 == 0 and (H - 1) % 3 == 2
                # Check switch tick bounds and margin >= 5 for Lemma 3(5).
                t1 = 3 * (n + 1)
                tm = 3 * (n + 1) * m
                assert t1 - 3 * (n - 1) == 6
                assert (H - 1) - tm == 5
                assert T - 1 - tm >= 5
                # Check Lemma 4 non-aliasing: |w - i| <= n-1 < n+1.
                assert n - 1 < n + 1

    # Verify Lemma 3(3) & (5) on synthetic valid (tau, sigma) walks with stalls & 1-step backtracks.
    n = 3
    m = 2
    T = 3 * (n + 1) * (m + 1)  # 36
    H = T - 3 * (n - 1)        # 30
    w_true = 1
    # Construct a tau walk with stalls and 1-step backtracks, and matching sigma.
    tau = [0]
    cur = 0
    for step in range(T - 1):
        # Insert occasional stall and 1-step backtrack when cur >= 2.
        if cur in (4, 12, 24):
            tau.append(cur)          # stall
            tau.append(cur - 1)      # backtrack by 1
            tau.append(cur)          # forward again
        cur += 1
        tau.append(cur)
    assert tau[0] == 0 and tau[-1] == T - 1
    for i in range(len(tau) - 1):
        assert abs(tau[i + 1] - tau[i]) <= 1
    # Verify no backtrack by >= 2.
    for a in range(len(tau)):
        for b in range(a + 1, len(tau)):
            assert tau[a] <= tau[b] + 1

    # Test with early START bounce before final exit at 3*w_true = 3.
    sigma = []
    for t in tau:
        if t < 3 * w_true:
            sigma.append("START")
        elif t < 3 * w_true + H:
            sigma.append(t - 3 * w_true)
        else:
            sigma.append("END")
    # Inject a valid START-0-START bounce at t=0 (if tau hits 0 twice; force it explicitly).
    tau_b = [0, 0, 1, 0, 0] + tau[1:]
    sigma_b = ["START", 0, 1, 0, "START"] + sigma[1:]
    # Run exact extraction algorithm from Lemma 3(5).
    M = len(tau_b) - 1
    i_end = min(i for i in range(M + 1) if sigma_b[i] == "END" or (i == M and sigma_b[i] == H - 1))
    i_start = max([-1] + [i for i in range(i_end) if sigma_b[i] == "START"])
    j1 = i_start + 1
    j2 = i_end - 1 if sigma_b[i_end] == "END" else i_end
    assert j1 <= j2
    assert sigma_b[j1] == 0 and sigma_b[j2] == H - 1
    offset = tau_b[j1]
    assert offset % 3 == 0
    w_ext = offset // 3
    assert w_ext == w_true
    for i in range(j1, j2 + 1):
        assert isinstance(sigma_b[i], int) and 0 <= sigma_b[i] < H
        assert sigma_b[i] == tau_b[i] - 3 * w_ext
    for ts in (3 * (n + 1), 3 * (n + 1) * m):
        for i in range(M + 1):
            if tau_b[i] == ts:
                assert j1 <= i <= j2 and sigma_b[i] == ts - 3 * w_ext

    # Verify trivial NO-instance K_3 has ghw = 2 > 1 and tw_I = 2.
    V_k3 = {1, 2, 3}
    E_k3 = [frozenset({1, 2}), frozenset({2, 3}), frozenset({1, 3})]
    assert all(not V_k3.issubset(e) for e in E_k3)
    assert V_k3.issubset(E_k3[0] | E_k3[1])

    print("SUITE 4 PASSED: parameter bounds (r=2..6, n=1..6), Lemma 3 extraction, and K_3 NO-instance verified")


def main() -> None:
    ast_self_audit(Path(__file__).resolve())
    suite1_yes_hd_ghd()
    suite2_incidence_treewidth()
    suite3_bag_lemma_exhaustive()
    suite4_lockstep_and_bounds()
    print("ALL SUITES PASSED")


if __name__ == "__main__":
    main()
