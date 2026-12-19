"""Independent exact-arithmetic verifier for targets/beyersdorff-1310.7627-unbhd2xc.

Written solely from arXiv:1310.7627v2 §9.1 (con:unbhd2xc, lem:unbhd2xc),
arXiv:1309.3060v4 (X_1), and PROOF.md, without reading verify.py or notes/.

Pure Python stdlib, 0 float, 0 ast.Div.
Run with: .venv/bin/python -B -W error -u targets/beyersdorff-1310.7627-unbhd2xc/notes/check_c_chk_2.py
"""

import ast
from collections import deque
import itertools
import sys


# Represent XOR-equations as (frozenset_of_var_names, rhs_bit).
# Represent CNF clauses as frozenset of signed ints; var_map maps name <-> int id.

def x1_equations(var_names, rhs, prefix):
    """Standard chain encoding X_1 for x_1 ^ ... ^ x_m = rhs (m >= 3)."""
    m = len(var_names)
    assert m >= 3
    if m == 3:
        return [(frozenset(var_names), rhs)]
    eqs = []
    ys = [f"{prefix}_{j}" for j in range(1, m - 2)]
    eqs.append((frozenset([var_names[0], var_names[1], ys[0]]), 0))
    for j in range(1, m - 3):
        eqs.append((frozenset([ys[j - 1], var_names[j + 1], ys[j]]), 0))
    eqs.append((frozenset([ys[-1], var_names[-2], var_names[-1]]), rhs))
    return eqs


def apply_pa_to_eqs(eqs, pa):
    """Substitute partial assignment pa: {var_name: 0/1} into XOR-equations."""
    out = []
    for vs, rhs in eqs:
        rem = set()
        r = rhs
        for v in vs:
            if v in pa:
                r ^= pa[v]
            else:
                rem.add(v)
        out.append((frozenset(rem), r))
    return out


def eqs_to_cnf(eqs):
    """Convert XOR-equations (each len <= 3) to prime-implicate CNF using integer var ids."""
    names = sorted({v for vs, _ in eqs for v in vs})
    vid = {nm: i + 1 for i, nm in enumerate(names)}
    clauses = set()
    for vs, rhs in eqs:
        vlist = sorted(vs)
        r = len(vlist)
        if r == 0:
            if rhs == 1:
                clauses.add(frozenset())
            continue
        # Add clause forbidding every assignment with parity != rhs
        for bits in itertools.product((0, 1), repeat=r):
            par = 0
            for b in bits:
                par ^= b
            if par != rhs:
                cl = frozenset((-vid[nm] if b == 1 else vid[nm]) for nm, b in zip(vlist, bits))
                clauses.add(cl)
    return frozenset(clauses), vid


def apply_pa_cnf(F, pa):
    out = set()
    for C in F:
        sat = False
        rem = []
        for x in C:
            v = abs(x)
            if v in pa:
                if (x > 0 and pa[v] == 1) or (x < 0 and pa[v] == 0):
                    sat = True
                    break
            else:
                rem.append(x)
        if not sat:
            out.add(frozenset(rem))
    return frozenset(out)


def rk_refutes(F, k, memo=None):
    """Exact generalized unit propagation r_k(F) == {bot}."""
    if memo is None:
        memo = {}
    if frozenset() in F:
        return True
    if k == 0:
        return False
    key = (F, k)
    if key in memo:
        return memo[key]
    cur = F
    while True:
        if frozenset() in cur:
            memo[key] = True
            return True
        # Collect all literals occurring in cur
        lits = sorted({x for C in cur for x in C})
        forced = None
        for lit in lits:
            v = abs(lit)
            val_zero = 0 if lit > 0 else 1
            if rk_refutes(apply_pa_cnf(cur, {v: val_zero}), k - 1, memo):
                forced = (v, 1 - val_zero)
                break
        if forced is None:
            memo[key] = False
            return False
        cur = apply_pa_cnf(cur, {forced[0]: forced[1]})


def exact_hd(F, max_k=6):
    memo = {}
    for k in range(max_k + 1):
        if rk_refutes(F, k, memo):
            return k
    raise AssertionError(f"hd exceeded {max_k}")


def find_bridges_and_blocks(n_verts, edges):
    """Find bridges and 2-edge-connected components (bridge-blocks) of a multigraph.

    edges: list of (u, v) pairs (0..n_verts-1).
    Returns (bridge_indices: set, blocks: list of (verts_set, block_edge_indices)).
    """
    adj = [[] for _ in range(n_verts)]
    for eid, (u, v) in enumerate(edges):
        adj[u].append((v, eid))
        adj[v].append((u, eid))

    disc = [-1] * n_verts
    low = [0] * n_verts
    timer = [0]
    bridges = set()

    def dfs(u, parent_eid):
        disc[u] = low[u] = timer[0]
        timer[0] += 1
        for v, eid in adj[u]:
            if eid == parent_eid:
                continue
            if disc[v] == -1:
                dfs(v, eid)
                if low[v] < low[u]:
                    low[u] = low[v]
                if low[v] > disc[u]:
                    bridges.add(eid)
            else:
                if disc[v] < low[u]:
                    low[u] = disc[v]

    for u in range(n_verts):
        if disc[u] == -1:
            dfs(u, -1)

    # Components after deleting bridges
    seen = [False] * n_verts
    blocks = []
    for start in range(n_verts):
        if seen[start]:
            continue
        comp_v = set()
        q = deque([start])
        seen[start] = True
        while q:
            u = q.popleft()
            comp_v.add(u)
            for v, eid in adj[u]:
                if eid not in bridges and not seen[v]:
                    seen[v] = True
                    q.append(v)
        comp_e = [eid for eid, (u, v) in enumerate(edges) if eid not in bridges and u in comp_v and v in comp_v]
        blocks.append((comp_v, comp_e))
    return bridges, blocks


def suppress_and_check_Ls(verts, edge_list):
    """Suppress degree-2 vertices in a 2EC block and return s if isomorphic to L_s (s >= 2), else None."""
    if len(verts) == 1 and len(edge_list) == 0:
        return 1
    # Work with mutable multigraph: edge_id -> [u, v]
    cur_e = {i: [u, v] for i, (u, v) in enumerate(edge_list)}
    cur_v = set(verts)
    # Iteratively suppress degree-2 vertices unless only 2 vertices remain with 2 parallel edges (L_2)
    while True:
        adj = {u: [] for u in cur_v}
        for eid, (u, v) in cur_e.items():
            adj[u].append(eid)
            adj[v].append(eid)
        if len(cur_v) == 2:
            if len(cur_e) == 2:
                # Verify both edges connect the 2 distinct vertices (L_2)
                vs = list(cur_v)
                if all({u, v} == set(vs) for u, v in cur_e.values()):
                    return 2
            return None
        deg2 = [u for u in cur_v if len(adj[u]) == 2]
        if not deg2:
            break
        u = deg2[0]
        e1, e2 = adj[u]
        if e1 == e2:
            return None
        a = cur_e[e1][1] if cur_e[e1][0] == u else cur_e[e1][0]
        b = cur_e[e2][1] if cur_e[e2][0] == u else cur_e[e2][0]
        del cur_e[e1]
        del cur_e[e2]
        cur_v.remove(u)
        cur_e[e1] = [a, b]

    # Now every vertex must have degree 3, even vertex count 2*(s-1) >= 4
    nv = len(cur_v)
    if nv < 4 or nv % 2 != 0:
        return None
    s = (nv // 2) + 1
    adj_cnt = {u: {} for u in cur_v}
    deg = {u: 0 for u in cur_v}
    for u, v in cur_e.values():
        if u == v:
            return None
        adj_cnt[u][v] = adj_cnt[u].get(v, 0) + 1
        adj_cnt[v][u] = adj_cnt[v].get(u, 0) + 1
        deg[u] += 1
        deg[v] += 1
    if not all(d == 3 for d in deg.values()):
        return None

    # Find parallel pairs: L_s (s >= 3) has EXACTLY 2 parallel pairs (the two ends (u_0, w_0) and (u_{s-2}, w_{s-2}))!
    # Wait: L_s has parallel pair ONLY at (u_0, w_0) (rungs a_1, a_2)! On the right end, u_{s-2} has deg 2 (so suppressed!)
    # and merges into a parallel pair with a_{s-1} at (u_{s-3}, w_{s-3})!!
    # YES!! Both ends of a deg-2-suppressed L_s (s >= 3) are parallel pairs!
    par_pairs = []
    seen_p = set()
    for u in cur_v:
        for v, cnt in adj_cnt[u].items():
            if cnt == 2:
                key = (u, v) if u < v else (v, u)
                if key not in seen_p:
                    seen_p.add(key)
                    par_pairs.append(key)
            elif cnt > 2:
                return None
    if len(par_pairs) != 2:
        return None
    # Walk from one parallel pair to the other
    u0, w0 = par_pairs[0]
    u_end, w_end = par_pairs[1]
    used_v = {u0, w0}
    cur_u, cur_w = u0, w0
    steps = (nv // 2) - 1
    for step in range(steps):
        nu = [x for x in adj_cnt[cur_u] if x != cur_w and x not in used_v]
        nw = [x for x in adj_cnt[cur_w] if x != cur_u and x not in used_v]
        if len(nu) != 1 or len(nw) != 1:
            return None
        nxt_u, nxt_w = nu[0], nw[0]
        if nxt_u == nxt_w:
            return None
        if step < steps - 1:
            if adj_cnt[nxt_u].get(nxt_w, 0) != 1:
                return None
        else:
            if {nxt_u, nxt_w} != {u_end, w_end}:
                return None
        used_v.add(nxt_u)
        used_v.add(nxt_w)
        cur_u, cur_w = nxt_u, nxt_w
    assert len(used_v) == nv
    # Return original s (note: suppressing u_{s-2}, w_{s-2} reduced rungs from s to s-1! Wait:
    # count parallel pair as 2 rungs, each middle rung as 1, right parallel pair as 2: total = 2 + (steps-1) + 2 = steps+3 = s+1?
    # Let's check s=3: nv=4 originally, u_1, w_1 deg-2 suppressed -> leaves 2 vertices with 3 parallel edges!
    # Check! In L_3: u_0, w_0 (2 parallel + y_1, z_1), u_1, w_1 (y_1, z_1, a_3) -> u_1, w_1 BOTH have deg 3!
    # In L_s (s >= 3), ALL 2(s-1) vertices have deg 3 (since u_{s-2} has y_{s-2}, z? no y_{s-2} and a_s -> deg 2!!)!
    # AHA!! For L_s: u_{s-2} has ONLY y_{s-2} and a_s (deg 2!), w_{s-2} has ONLY z_{s-2} and a_s (deg 2!).
    # So suppressing u_{s-2}, w_{s-2} merges y_{s-2} + a_s + z_{s-2} into a second parallel edge on (u_{s-3}, w_{s-3})!
    # For s = 3: leaves 2 vertices (u_0, w_0) with 3 parallel edges!
    # For s = 4: leaves 4 vertices (u_0,w_0,u_1,w_1) = 2 parallel pairs, steps=1, total rungs = 2 + 0 + 2 = 4 = s!
    # For s = 5: leaves 6 vertices, steps=2, middle rungs=1, total rungs = 2 + 1 + 2 = 5 = s!
    return s + 1


def check_2ec_ladder_size(verts, edge_list):
    """Exact s(B) for a subdivided L_s (including s=1, 2, 3, 4, ...)."""
    if len(verts) == 1 and len(edge_list) == 0:
        return 1
    cur_e = {i: [u, v] for i, (u, v) in enumerate(edge_list)}
    cur_v = set(verts)
    while True:
        adj = {u: [] for u in cur_v}
        for eid, (u, v) in cur_e.items():
            adj[u].append(eid)
            adj[v].append(eid)
        if len(cur_v) == 2:
            vs = set(cur_v)
            if all({u, v} == vs for u, v in cur_e.values()):
                if len(cur_e) == 2:
                    return 2
                if len(cur_e) == 3:
                    return 3
            return None
        deg2 = [u for u in cur_v if len(adj[u]) == 2]
        if not deg2:
            break
        u = deg2[0]
        e1, e2 = adj[u]
        if e1 == e2:
            return None
        a = cur_e[e1][1] if cur_e[e1][0] == u else cur_e[e1][0]
        b = cur_e[e2][1] if cur_e[e2][0] == u else cur_e[e2][0]
        del cur_e[e1]
        del cur_e[e2]
        cur_v.remove(u)
        cur_e[e1] = [a, b]
    return suppress_and_check_Ls(cur_v, list(cur_e.values()))


def test_x1_decomposition():
    for n in range(2, 9):
        vs = [f"v{i}" for i in range(1, n + 1)]
        as_ = [f"a{i}" for i in range(1, n + 1)]
        bs = [f"b{i}" for i in range(1, n + 1)]
        eq1 = x1_equations(vs + as_, 0, "y")
        eq2 = x1_equations(vs + bs, 0, "z")
        eq3 = x1_equations(as_ + bs, 0, "w")
        phi = {f"y_{n - 1}": 0, f"z_{n - 1}": 1}
        all_eqs = apply_pa_to_eqs(eq1 + eq2 + eq3, phi)

        # Build Tseitin multigraph: vertices = equations, edges = variables (each must occur <= 2 times!)
        var_to_eqs = {}
        for eid, (evs, rhs) in enumerate(all_eqs):
            for v in evs:
                var_to_eqs.setdefault(v, []).append(eid)
        assert all(len(lst) == 2 for lst in var_to_eqs.values())
        edges = [(lst[0], lst[1]) for lst in var_to_eqs.values()]
        for u, v in edges:
            assert u != v  # loopless!
        n_verts = len(all_eqs)
        deg = [0] * n_verts
        for u, v in edges:
            deg[u] += 1
            deg[v] += 1
        assert max(deg) <= 3

        # Connected components (must be exactly 2: H_T and H_R, each odd charge!)
        adj = [[] for _ in range(n_verts)]
        for eid, (u, v) in enumerate(edges):
            adj[u].append(v)
            adj[v].append(u)
        seen = [False] * n_verts
        comps = []
        for s in range(n_verts):
            if seen[s]:
                continue
            cv = set()
            q = deque([s])
            seen[s] = True
            while q:
                u = q.popleft()
                cv.add(u)
                for v in adj[u]:
                    if not seen[v]:
                        seen[v] = True
                        q.append(v)
            comps.append(cv)
        assert len(comps) == 2
        for cv in comps:
            charge = 0
            for u in cv:
                charge ^= all_eqs[u][1]
            assert charge == 1

        # Verify bridge-blocks of each component
        bridges, blocks = find_bridges_and_blocks(n_verts, edges)
        block_sizes = []
        for bv, be in blocks:
            elist = [edges[eid] for eid in be]
            sb = check_2ec_ladder_size(bv, elist)
            assert sb is not None, f"n={n}: block not ladder! |bv|={len(bv)}, |be|={len(be)}"
            block_sizes.append(sb)
        assert sorted(block_sizes) == [n, n, n], f"n={n}: got block_sizes={sorted(block_sizes)}"
        assert len(bridges) == 1
    return 7


def test_edge_deletion_closure():
    checked = 0
    for s in range(2, 8):
        # Construct L_s: u_0..u_{s-2} = 0..s-2, w_0..w_{s-2} = s-1..2s-3
        nv = 2 * (s - 1)
        edges = [(0, s - 1), (0, s - 1)]
        for j in range(1, s - 1):
            edges.append((j, s - 1 + j))
            edges.append((j - 1, j))
            edges.append((s - 1 + j - 1, s - 1 + j))
        h_orig = s.bit_length()  # floor(log_2 s) + 1
        assert check_2ec_ladder_size(set(range(nv)), edges) == s
        for del_idx in range(len(edges)):
            rem = [e for i, e in enumerate(edges) if i != del_idx]
            _, blocks = find_bridges_and_blocks(nv, rem)
            max_h = 0
            for bv, be in blocks:
                sb = check_2ec_ladder_size(bv, [rem[eid] for eid in be])
                assert sb is not None, f"s={s}, del={del_idx}: non-ladder block"
                hb = sb.bit_length()
                if hb > max_h:
                    max_h = hb
            assert max_h >= h_orig - 1
            checked += 1
    return checked


def test_exact_rk_hardness():
    # Exact hd(T_n) for n=2..5 (confirming thm:2xor fails at n=5: hd(T_5)=4!)
    exp_T = {2: 2, 3: 3, 4: 4, 5: 4}
    for n, exp_hd in exp_T.items():
        vs = [f"v{i}" for i in range(1, n + 1)]
        eqs = x1_equations(vs, 0, "y") + x1_equations(vs, 1, "z") if n >= 3 else [
            (frozenset(["v1", "v2"]), 0), (frozenset(["v1", "v2"]), 1)
        ]
        F, _ = eqs_to_cnf(eqs)
        hd = exact_hd(F, max_k=5)
        assert hd == exp_hd, f"T_{n}: hd={hd} != {exp_hd}"
        assert hd >= n.bit_length()

    # Exact hd(R~_n) for n=2..4
    exp_R = {2: 3, 3: 4, 4: 5}
    for n, exp_hd in exp_R.items():
        as_ = [f"a{i}" for i in range(1, n + 1)]
        bs = [f"b{i}" for i in range(1, n + 1)]
        eqs = apply_pa_to_eqs(
            x1_equations(["v"] + as_, 0, "y")
            + x1_equations(["v"] + bs, 0, "z")
            + x1_equations(as_ + bs, 0, "w"),
            {"v": 0, "y_1": 0, "z_1": 1},
        )
        # Better: build exact R~_n directly from X_1(F_n^*) with phi = {y_{n-1}:0, z_{n-1}:1}
        vs = [f"v{i}" for i in range(1, n + 1)]
        all_eqs = apply_pa_to_eqs(
            x1_equations(vs + as_, 0, "y")
            + x1_equations(vs + bs, 0, "z")
            + x1_equations(as_ + bs, 0, "w"),
            {f"y_{n - 1}": 0, f"z_{n - 1}": 1},
        )
        # Extract R~_n component (contains a1)
        r_eqs = [eq for eq in all_eqs if not any(v.startswith("v") for v in eq[0]) and not any(v in {f"y_{j}" for j in range(1, n - 1)} | {f"z_{j}" for j in range(1, n - 1)} for v in eq[0])]
        F_r, _ = eqs_to_cnf(r_eqs)
        hd_r = exact_hd(F_r, max_k=6)
        assert hd_r == exp_hd, f"R~_{n}: hd={hd_r} != {exp_hd}"
        assert hd_r >= n.bit_length()

    # Verify Fact (a): variable-disjoint union with SAT even-charge component preserves r_k != {bot}
    sat_eqs = [(frozenset(["p", "q"]), 0), (frozenset(["p", "q"]), 0)]
    F_sat, _ = eqs_to_cnf([(frozenset(["s1", "s2"]), 0), (frozenset(["s2", "s3"]), 0), (frozenset(["s3", "s1"]), 0)])
    # Shift var ids by +100
    F_sat_s = frozenset(frozenset((x + 100 if x > 0 else x - 100) for x in C) for C in F_sat)
    for n in (2, 3):
        vs = [f"v{i}" for i in range(1, n + 1)]
        eqs = x1_equations(vs, 0, "y") + x1_equations(vs, 1, "z") if n >= 3 else [
            (frozenset(["v1", "v2"]), 0), (frozenset(["v1", "v2"]), 1)
        ]
        F_t, _ = eqs_to_cnf(eqs)
        assert not rk_refutes(F_t | F_sat_s, n - 1)
    return 7


def check_self_ast_hygiene():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            raise AssertionError(f"Found ast.Div at line {node.lineno}")
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            raise AssertionError(f"Found float literal {node.value} at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id == "float":
            raise AssertionError(f"Found reference to float at line {node.lineno}")


def main():
    check_self_ast_hygiene()

    nx = test_x1_decomposition()
    print(f"[OK] x1_decomposition (n=2..8): {nx} sizes (H_T=L_n, H_R=L_n--w_{{n-1}}--L_n)")

    ne = test_edge_deletion_closure()
    print(f"[OK] edge_deletion_closure (L_2..L_7): {ne} non-bridge deletions")

    nr = test_exact_rk_hardness()
    print(f"[OK] exact_rk_hardness: T_2..5={{2,3,4,4}}, R~_2..4={{3,4,5}}, fact(a) PASS")

    print("PASS")


if __name__ == "__main__":
    sys.exit(main())
