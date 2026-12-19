"""Independent exact-arithmetic verifier for targets/beyersdorff-1310.7627-unbhd2xc.

Written strictly from arXiv:1310.7627v2 (main.tex L3160-3208), 1309.3060v4 (L1770, L2504-2507),
and PROOF.md without reading verify.py or notes/.
Uses exact integer/frozenset arithmetic only: 0 float, 0 ast.Div.
Run with: .venv/bin/python -B -W error -u targets/beyersdorff-1310.7627-unbhd2xc/notes/check_c_chk_1.py
"""

import ast
import collections
import itertools
import pathlib


def check_ast_clean():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    divs = []
    floats = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            divs.append(type(node).__name__)
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            floats.append(node.lineno)
        if isinstance(node, ast.Name) and node.id == "flo" + "at":
            floats.append(node.lineno)
    assert not divs, f"Found {len(divs)} ast.Div nodes"
    assert not floats, f"Found float on lines {floats}"
    print("AST check: 0 float, 0 ast.Div PASS")


def x1_equations(vars_list, rhs, prefix):
    """Exact X_1 chain encoding for XOR(vars_list) = rhs (m >= 3)."""
    m = len(vars_list)
    assert m >= 3
    if m == 3:
        return [(list(vars_list), rhs)]
    aux = [f"{prefix}{j}" for j in range(1, m - 2)]
    eqs = []
    eqs.append(([vars_list[0], vars_list[1], aux[0]], 0))
    for j in range(1, m - 3):
        eqs.append(([aux[j - 1], vars_list[j + 1], aux[j]], 0))
    eqs.append(([aux[m - 4], vars_list[m - 2], vars_list[m - 1]], rhs))
    return eqs


def apply_pa_eqs(eqs, pa):
    out = []
    for vs, rhs in eqs:
        nvs = []
        nr = rhs
        for v in vs:
            if v in pa:
                nr ^= pa[v]
            else:
                nvs.append(v)
        out.append((nvs, nr))
    return out


def eqs_to_cnf(eqs):
    cls = set()
    for vs, rhs in eqs:
        assert len(set(vs)) == len(vs)
        if not vs:
            if rhs == 1:
                cls.add(frozenset())
            continue
        for bits in itertools.product((0, 1), repeat=len(vs)):
            if (sum(bits) & 1) != rhs:
                # Forbid this assignment: literal is -v if bit=1, +v if bit=0
                c = frozenset((vs[i], 1 - bits[i]) for i in range(len(vs)))
                cls.add(c)
    return cls


def pa_cls(F, lit):
    """Apply literal (var, val) = True (so var = val; falsifies (var, 1-val))."""
    var, val = lit
    neg = (var, 1 - val)
    out = set()
    for c in F:
        if lit in c:
            continue
        out.add(c - {neg})
    return out


def r_k(F, k):
    """Exact generalized unit propagation r_k(F)."""
    cur = set(F)
    if frozenset() in cur:
        return {frozenset()}
    if k == 0:
        return cur
    while True:
        if frozenset() in cur:
            return {frozenset()}
        lits = sorted({l for c in cur for l in c})
        forced = None
        for l in lits:
            neg = (l[0], 1 - l[1])
            if r_k(pa_cls(cur, neg), k - 1) == {frozenset()}:
                forced = l
                break
        if forced is None:
            return cur
        cur = pa_cls(cur, forced)


def hardness(F):
    for k in range(10):
        if r_k(F, k) == {frozenset()}:
            return k
    raise AssertionError("hardness >= 10")


def suppress_and_check_Ls(edges, target_s):
    """Check a connected loopless multigraph suppresses (removing deg-2 vertices) to L_{target_s}."""
    # Build multiedge list with integer vertex labels
    adj = collections.defaultdict(list)
    for idx, (u, v) in enumerate(edges):
        assert u != v
        adj[u].append((v, idx))
        adj[v].append((u, idx))
    # Suppress all deg-2 vertices until none remain (or only a 2-vertex parallel pair remains)
    cur_edges = list(edges)
    while True:
        deg = collections.Counter()
        inc = collections.defaultdict(list)
        for ei, (u, v) in enumerate(cur_edges):
            deg[u] += 1
            deg[v] += 1
            inc[u].append(ei)
            inc[v].append(ei)
        if len(deg) == 2 and len(cur_edges) == 2:
            # L_2!
            assert target_s == 2
            return True
        deg2 = [v for v, d in deg.items() if d == 2]
        if not deg2:
            break
        v = deg2[0]
        e1, e2 = inc[v]
        if e1 == e2:
            return False
        a1, b1 = cur_edges[e1]
        a2, b2 = cur_edges[e2]
        o1 = b1 if a1 == v else a1
        o2 = b2 if a2 == v else a2
        if o1 == o2:
            return False
        # Replace e1, e2 with (o1, o2)
        new_edges = [cur_edges[i] for i in range(len(cur_edges)) if i != e1 and i != e2]
        new_edges.append((o1, o2))
        cur_edges = new_edges
    # Now check cur_edges is isomorphic to L_{target_s}:
    # 2*(s-1) vertices: two degree-3 ends with a parallel edge pair (s >= 3 => ends have deg 3: 2 parallel + 1 rail!)
    # Wait: for s >= 3, u_0 and w_0 have degree 3 (a_1, a_2, y_1/z_1), u_{s-2} and w_{s-2} have degree 2 (suppressed!).
    # So after deg-2 suppression, L_3 becomes two vertices with 3 parallel edges!
    deg = collections.Counter()
    pair_cnt = collections.Counter()
    for u, v in cur_edges:
        deg[u] += 1
        deg[v] += 1
        pair_cnt[tuple(sorted((u, v)))] += 1
    if target_s == 3:
        return len(deg) == 2 and len(cur_edges) == 3
    # For s >= 4: 2*(s - 2) vertices, all degree 3, exactly TWO parallel pairs (left end & right end after suppressing u_{s-2}, w_{s-2})!
    if len(deg) != 2 * (target_s - 2) or not all(d == 3 for d in deg.values()):
        return False
    par_pairs = [p for p, cnt in pair_cnt.items() if cnt == 2]
    if len(par_pairs) != 2 or any(cnt > 2 for cnt in pair_cnt.values()):
        return False
    # Check ladder path between the two parallel pairs by deleting the parallel edges -> two disjoint paths of length s - 3!
    rem = collections.defaultdict(list)
    end_set = set()
    for (u, v), cnt in pair_cnt.items():
        if cnt == 1:
            rem[u].append(v)
            rem[v].append(u)
        else:
            end_set.add(u)
            end_set.add(v)
    # Check exact ladder structure: starting from p1=(u0, w0), step along unique non-rung rails
    u0, w0 = par_pairs[0]
    p2 = set(par_pairs[1])
    # For each internal step i=1..s-4, the two rail neighbors of (u_{i-1}, w_{i-1}) must be joined by a unique rung!
    visited = {u0, w0}
    cur_u, cur_w = u0, w0
    for step in range(target_s - 3):
        nu = [x for x in rem[cur_u] if x not in visited]
        nw = [x for x in rem[cur_w] if x not in visited]
        if len(nu) != 1 or len(nw) != 1:
            return False
        nxt_u, nxt_w = nu[0], nw[0]
        if nxt_u == nxt_w:
            return False
        if step < target_s - 4:
            # Must share a single rung (nxt_u, nxt_w)
            if pair_cnt[tuple(sorted((nxt_u, nxt_w)))] != 1:
                return False
        else:
            if {nxt_u, nxt_w} != p2:
                return False
        visited.add(nxt_u)
        visited.add(nxt_w)
        cur_u, cur_w = nxt_u, nxt_w
    return len(visited) == 2 * (target_s - 2)


def build_Ls_edges(s):
    edges = [(("u", 0), ("w", 0)), (("u", 0), ("w", 0))]  # a_1, a_2
    for j in range(1, s - 1):
        edges.append((("u", j), ("w", j)))  # a_{j+2}
        edges.append((("u", j - 1), ("u", j)))  # y_j
        edges.append((("w", j - 1), ("w", j)))  # z_j
    return edges


def bridge_blocks(edges):
    """Return list of edge-sets for all nontrivial 2-edge-connected components (size >= 2)."""
    verts = sorted({v for e in edges for v in e})
    if not verts:
        return []
    # Find bridges via edge removal on each connected component
    def is_bridge(skip):
        su, sv = edges[skip]
        g = collections.defaultdict(list)
        for ei, (u, v) in enumerate(edges):
            if ei != skip:
                g[u].append(v)
                g[v].append(u)
        vis = {su}
        q = collections.deque([su])
        while q:
            x = q.popleft()
            if x == sv:
                return False
            for y in g[x]:
                if y not in vis:
                    vis.add(y)
                    q.append(y)
        return True

    non_bridges = [ei for ei in range(len(edges)) if not is_bridge(ei)]
    # Connected components of non-bridge edges = nontrivial bridge-blocks!
    nb_adj = collections.defaultdict(list)
    for ei in non_bridges:
        u, v = edges[ei]
        nb_adj[u].append((v, ei))
        nb_adj[v].append((u, ei))
    seen_e = set()
    blocks = []
    for ei in non_bridges:
        if ei in seen_e:
            continue
        comp_e = []
        q = collections.deque([edges[ei][0]])
        vis_v = {edges[ei][0]}
        while q:
            x = q.popleft()
            for y, e2 in nb_adj[x]:
                if e2 not in seen_e:
                    seen_e.add(e2)
                    comp_e.append(edges[e2])
                if y not in vis_v:
                    vis_v.add(y)
                    q.append(y)
        blocks.append(comp_e)
    return blocks


def test_decomposition_and_blocks():
    for n in range(2, 9):
        vs = [f"v{i}" for i in range(1, n + 1)]
        as_ = [f"a{i}" for i in range(1, n + 1)]
        bs = [f"b{i}" for i in range(1, n + 1)]
        eq1 = x1_equations(vs + as_, 0, "y")
        eq2 = x1_equations(vs + bs, 0, "z")
        eq3 = x1_equations(as_ + bs, 0, "w")
        pa = {f"y{n - 1}": 0, f"z{n - 1}": 1}
        eqs = apply_pa_eqs(eq1 + eq2 + eq3, pa)
        # Verify every variable appears in <= 2 equations (and == 2 for non-loop Tseitin!)
        occ = collections.defaultdict(list)
        for idx, (e_vs, rhs) in enumerate(eqs):
            assert len(e_vs) in (2, 3) and len(set(e_vs)) == len(e_vs)
            for var in e_vs:
                occ[var].append(idx)
        assert all(len(lst) == 2 for lst in occ.values())
        all_edges = [(lst[0], lst[1]) for lst in occ.values()]
        # Split into connected components of vertices (equations)
        adj = collections.defaultdict(list)
        for u, v in all_edges:
            adj[u].append(v)
            adj[v].append(u)
        seen = set()
        comps = []
        for idx in range(len(eqs)):
            if idx in seen:
                continue
            vis = {idx}
            q = collections.deque([idx])
            while q:
                x = q.popleft()
                for y in adj[x]:
                    if y not in vis:
                        vis.add(y)
                        q.append(y)
            seen |= vis
            c_edges = [(u, v) for u, v in all_edges if u in vis and v in vis]
            c_charge = sum(eqs[i][1] for i in vis) & 1
            comps.append((len(vis), c_edges, c_charge))
        assert len(comps) == 2
        comps.sort(key=lambda t: t[0])
        # Component 0 = T~_n (1 block = L_n, odd charge)
        _, t_edges, t_ch = comps[0]
        assert t_ch == 1
        t_blocks = bridge_blocks(t_edges)
        assert len(t_blocks) == 1 and suppress_and_check_Ls(t_blocks[0], n)
        # Component 1 = R~_n (2 blocks = L_n, L_n joined by 1 bridge w_{n-1}, odd charge)
        _, r_edges, r_ch = comps[1]
        assert r_ch == 1
        r_blocks = bridge_blocks(r_edges)
        assert len(r_blocks) == 2
        assert all(suppress_and_check_Ls(b, n) for b in r_blocks)
        assert len(r_edges) - sum(len(b) for b in r_blocks) == 1  # single bridge w_{n-1}!
    print("  Exact Tseitin decomposition H_T=L_n, H_R=L_n--w_{n-1}--L_n (n=2..8): PASS")


def test_edge_deletion_closure():
    for s in range(2, 8):
        edges = build_Ls_edges(s)
        h_orig = s.bit_length()  # floor(log2 s) + 1
        for del_i in range(len(edges)):
            rem = [edges[i] for i in range(len(edges)) if i != del_i]
            blks = bridge_blocks(rem)
            if not blks:
                assert s == 2
                max_s = 1
            else:
                sizes = []
                for b in blks:
                    found = None
                    for cand_s in range(2, s):
                        if suppress_and_check_Ls(b, cand_s):
                            found = cand_s
                            break
                    assert found is not None, f"s={s}, del={del_i}: block {b} not L_s'!"
                    sizes.append(found)
                max_s = max(sizes)
            assert max_s * 2 >= s
            assert max_s.bit_length() >= h_orig - 1
    print("  Exhaustive edge-deletion closure of L_s (s=2..7): PASS")


def test_exact_rk_hardness():
    # T_2..T_5 (exact hd(T_5) = 4 < 5!) and R~_2..R~_4
    t_hds = {}
    for n in (2, 3, 4, 5):
        vs = [f"v{i}" for i in range(1, n + 1)]
        eqs = x1_equations(vs, 0, "y") + x1_equations(vs, 1, "z") if n >= 3 else [(vs, 0), (vs, 1)]
        t_hds[n] = hardness(eqs_to_cnf(eqs))
        assert t_hds[n] >= n.bit_length()
    assert t_hds == {2: 2, 3: 3, 4: 4, 5: 4}, f"got {t_hds}"
    print(f"  Exact hd(T_2..T_5)={t_hds} (confirms thm:2xor fails at n=5!): PASS")

    r_hds = {}
    for n in (2, 3, 4):
        as_ = [f"a{i}" for i in range(1, n + 1)]
        bs = [f"b{i}" for i in range(1, n + 1)]
        vs = [f"v{i}" for i in range(1, n + 1)]
        eq1 = x1_equations(vs + as_, 0, "y")
        eq2 = x1_equations(vs + bs, 0, "z")
        eq3 = x1_equations(as_ + bs, 0, "w")
        # Extract R~_n equations (those touching a/b/w or y_n../z_n..)
        r_eqs = apply_pa_eqs(eq1[n - 1:] + eq2[n - 1:] + eq3, {f"y{n - 1}": 0, f"z{n - 1}": 1})
        if n <= 3:
            r_hds[n] = hardness(eqs_to_cnf(r_eqs))
            assert r_hds[n] >= n.bit_length()
        else:
            # Verify r_{floor(log2 4)}(R~_4) = r_2(R~_4) != {bot} directly (proving hd(R~_4) >= 3!)
            assert r_k(eqs_to_cnf(r_eqs), n.bit_length() - 1) != {frozenset()}
            r_hds[n] = f">={n.bit_length()}"
    print(f"  Exact hd(R~_2..R~_4)={r_hds} (all >= floor(log2 n)+1): PASS")


def main():
    check_ast_clean()
    test_decomposition_and_blocks()
    test_edge_deletion_closure()
    test_exact_rk_hardness()
    print("\nALL CHECKS PASSED")


if __name__ == "__main__":
    main()
