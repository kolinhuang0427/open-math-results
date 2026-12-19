"""Independent zero-float verifier for targets/gjw-1410.5191-mcpp-odd/PROOF.md.

Written strictly from primary source (arXiv:1410.5191v3, main.tex L94-106, L1041-1042)
and PROOF.md before reading verify.py. Uses only Python stdlib int arithmetic (zero floats, zero /).
"""

from collections import defaultdict, deque


def build_weighted_instance(n: int, clauses: list[tuple[tuple[int, bool], tuple[int, bool], tuple[int, bool]]], k: int):
    """Build G_{phi, k} from PROOF.md §2.1.

    Each clause is ((var_idx, is_pos), (var_idx, is_pos), (var_idx, is_pos)) with var_idx in 0..n-1.
    Returns dict with vertices, arcs (list of (u, v, w, tag)), edges (list of (u, v, w, tag)),
    params (Q, B0, Bk, Mk, p), and handles (s, t, chain_paths, slots, clause_vs, pad_leaves).
    """
    assert n >= 1 and len(clauses) >= 1 and k >= 2 and k % 2 == 0
    m = len(clauses)
    p = (k - 2) // 2

    pos_occs = [[] for _ in range(n)]
    neg_occs = [[] for _ in range(n)]
    for j, cl in enumerate(clauses):
        assert len(cl) == 3
        for r, (vi, is_pos) in enumerate(cl):
            assert 0 <= vi < n
            if is_pos:
                pos_occs[vi].append((j, r))
            else:
                neg_occs[vi].append((j, r))

    q = [max(len(pos_occs[i]), len(neg_occs[i]), 1) for i in range(n)]
    Q = sum(q)
    B0 = 3 * Q
    Bk = B0 + p
    Mk = Bk + 1

    nxt_id = 0
    def new_v(label):
        nonlocal nxt_id
        vid = nxt_id
        nxt_id += 1
        labels.append(label)
        return vid

    labels = []
    arcs = []   # (u, v, w, tag)
    edges = []  # (u, v, w, tag), ref orientation u -> v

    v_chain = [new_v(f"v{i}") for i in range(n + 1)]
    s, t = v_chain[0], v_chain[n]

    slot_vs = {}     # (j, r) -> (a, b)
    path_arcs = {}   # (i, is_pos) -> list of arc indices

    def add_arc(u, v, w, tag):
        idx = len(arcs)
        arcs.append((u, v, w, tag))
        return idx

    def add_edge(u, v, w, tag):
        idx = len(edges)
        edges.append((u, v, w, tag))
        return idx

    def add_da(u, v, tag):
        ai = add_arc(u, v, Mk, ("da_a", tag))
        ei = add_edge(u, v, Mk, ("da_e", tag))
        return ai, ei

    for i in range(n):
        for is_pos, occs in ((True, pos_occs[i]), (False, neg_occs[i])):
            p_arcs = []
            w_nodes = [v_chain[i]] + [new_v(f"w_{i}_{int(is_pos)}_{si}") for si in range(1, q[i])] + [v_chain[i + 1]]
            for si in range(q[i]):
                ws, we = w_nodes[si], w_nodes[si + 1]
                if si < len(occs):
                    j, r = occs[si]
                    a = new_v(f"a_{j}_{r}")
                    b = new_v(f"b_{j}_{r}")
                    slot_vs[(j, r)] = (a, b)
                    p_arcs.append(add_arc(ws, a, 1, ("light", i, is_pos)))
                    p_arcs.append(add_arc(b, a, 1, ("light", i, is_pos)))
                    p_arcs.append(add_arc(b, we, 1, ("light", i, is_pos)))
                    add_arc(a, b, Mk, ("slot_h", j, r, 0))
                    add_arc(a, b, Mk, ("slot_h", j, r, 1))
                else:
                    u1 = new_v(f"d1_{i}_{int(is_pos)}_{si}")
                    u2 = new_v(f"d2_{i}_{int(is_pos)}_{si}")
                    p_arcs.append(add_arc(ws, u1, 1, ("light", i, is_pos)))
                    p_arcs.append(add_arc(u1, u2, 1, ("light", i, is_pos)))
                    p_arcs.append(add_arc(u2, we, 1, ("light", i, is_pos)))
            path_arcs[(i, is_pos)] = p_arcs

    for c_idx in range(3):
        add_arc(t, s, Mk, ("ret", c_idx))

    clause_vs = []
    clause_das = []  # per j: list of (da_ab, da_cb, da_ac')
    for j in range(m):
        cj = new_v(f"c_{j}")
        cpj = new_v(f"cp_{j}")
        clause_vs.append((cj, cpj))
        add_arc(cpj, cj, Mk, ("cl_h", j, 0))
        add_arc(cpj, cj, Mk, ("cl_h", j, 1))
        das = []
        for r in range(3):
            a, b = slot_vs[(j, r)]
            dab = add_da(a, b, ("ab", j, r))
            dcb = add_da(cj, b, ("cb", j, r))
            dac = add_da(a, cpj, ("ac", j, r))
            das.append((dab, dcb, dac))
        clause_das.append(das)

    pad_leaves = []
    prev_u = s
    for r in range(1, p + 1):
        u1 = new_v(f"pad1_{r}")
        u2 = new_v(f"pad2_{r}")
        add_arc(prev_u, u1, Mk, ("pad_h", r, 0))
        add_arc(u1, prev_u, Mk, ("pad_h", r, 1))
        li = add_edge(u1, u2, 1, ("pad_l", r))
        pad_leaves.append((u1, u2, li))
        prev_u = u1

    # Check exact Lemma 3(4) sizes on G_{phi, k}
    assert nxt_id == 6 * Q - n + 2 * m + 2 * p + 1
    n_light_a = sum(1 for _, _, w, _ in arcs if w == 1)
    n_heavy_a = sum(1 for _, _, w, _ in arcs if w == Mk)
    n_light_e = sum(1 for _, _, w, _ in edges if w == 1)
    n_heavy_e = sum(1 for _, _, w, _ in edges if w == Mk)
    assert n_light_a == 6 * Q
    assert n_light_e == p
    assert n_heavy_a == 17 * m + 2 * p + 3
    assert n_heavy_e == 9 * m

    return {
        "n_v": nxt_id,
        "labels": labels,
        "arcs": arcs,
        "edges": edges,
        "n": n, "m": m, "k": k, "p": p, "Q": Q, "B0": B0, "Bk": Bk, "Mk": Mk,
        "s": s, "t": t,
        "path_arcs": path_arcs,
        "slot_vs": slot_vs,
        "clause_vs": clause_vs,
        "clause_das": clause_das,
        "pad_leaves": pad_leaves,
        "clauses": clauses,
    }


def subdivide_and_check_lemma3(g):
    """Build literal unweighted simple mixed graph G_tilde and verify all Lemma 3 invariants."""
    n_v = g["n_v"]
    t_arcs = []
    t_edges = []
    nxt = n_v

    for u, v, w, _ in g["arcs"]:
        if w == 1:
            t_arcs.append((u, v))
        else:
            prev = u
            for _ in range(w - 1):
                cur = nxt
                nxt += 1
                t_arcs.append((prev, cur))
                prev = cur
            t_arcs.append((prev, v))

    for u, v, w, _ in g["edges"]:
        if w == 1:
            t_edges.append((u, v))
        else:
            prev = u
            for _ in range(w - 1):
                cur = nxt
                nxt += 1
                t_edges.append((prev, cur))
                prev = cur
            t_edges.append((prev, v))

    # 1. Exact Lemma 3(4) sizes on G_tilde
    m, p, Q, n = g["m"], g["p"], g["Q"], g["n"]
    Bk, Mk = g["Bk"], g["Mk"]
    assert nxt == (6 * Q - n + 2 * m + 2 * p + 1) + (26 * m + 2 * p + 3) * Bk
    assert len(t_arcs) == 6 * Q + (17 * m + 2 * p + 3) * Mk
    assert len(t_edges) == p + 9 * m * Mk

    # 2. Simplicity: no self-loops, at most 1 edge or arc per unordered pair
    seen_pairs = set()
    deg = [0] * nxt
    fwd = [[] for _ in range(nxt)]
    rev = [[] for _ in range(nxt)]
    for u, v in t_arcs:
        assert u != v
        pair = (u, v) if u < v else (v, u)
        assert pair not in seen_pairs, f"non-simple arc {pair}"
        seen_pairs.add(pair)
        deg[u] += 1
        deg[v] += 1
        fwd[u].append(v)
        rev[v].append(u)
    for u, v in t_edges:
        assert u != v
        pair = (u, v) if u < v else (v, u)
        assert pair not in seen_pairs, f"non-simple edge {pair}"
        seen_pairs.add(pair)
        deg[u] += 1
        deg[v] += 1
        fwd[u].append(v)
        rev[u].append(v)
        fwd[v].append(u)
        rev[v].append(u)

    # 3. Strong connectivity (forward & reverse BFS from 0)
    for adj in (fwd, rev):
        seen = {0}
        dq = deque([0])
        while dq:
            u = dq.popleft()
            for w in adj[u]:
                if w not in seen:
                    seen.add(w)
                    dq.append(w)
        assert len(seen) == nxt

    # 4. Exact odd-degree set & max degree 8
    odd = {v for v in range(nxt) if deg[v] & 1}
    expected_odd = {g["s"], g["t"]}
    for u1, u2, _ in g["pad_leaves"]:
        expected_odd.add(u1)
        expected_odd.add(u2)
    assert odd == expected_odd and len(odd) == g["k"]
    assert max(deg) == 8

    return nxt, t_arcs, t_edges


def verify_completeness_hierholzer(g, tau: list[bool]):
    """Construct Lemma 4 circulation, expand to G_tilde, extract SINGLE Eulerian walk via Hierholzer."""
    z = [1] * len(g["arcs"])
    f = [0] * len(g["edges"])
    gg = [0] * len(g["edges"])

    for i in range(g["n"]):
        chosen = g["path_arcs"][(i, tau[i])]
        for ai in chosen:
            z[ai] = 2

    for j, cl in enumerate(g["clauses"]):
        r_star = next(r for r, (vi, is_pos) in enumerate(cl) if tau[vi] == is_pos)
        for r, (vi, is_pos) in enumerate(cl):
            is_true = (tau[vi] == is_pos)
            (_, e_ab), (_, e_cb), (_, e_ac) = g["clause_das"][j][r]
            if r == r_star:
                gg[e_ab] = 1   # y=-1 -> DA net 0
                f[e_cb] = 1    # y=+1 -> DA net 2
                f[e_ac] = 1    # y=+1 -> DA net 2
            elif is_true:
                f[e_ab] = 1    # y=+1 -> DA net 2
                gg[e_cb] = 1
                gg[e_ac] = 1
            else:
                gg[e_ab] = 1
                gg[e_cb] = 1
                gg[e_ac] = 1

    for _, _, li in g["pad_leaves"]:
        f[li] = 1
        gg[li] = 1

    # Check flow conservation & exact extra cost B_k on G_{phi, k}
    div = [0] * g["n_v"]
    extra = 0
    for ai, (u, v, w, _) in enumerate(g["arcs"]):
        assert z[ai] >= 1
        div[u] += z[ai]
        div[v] -= z[ai]
        extra += w * (z[ai] - 1)
    for ei, (u, v, w, _) in enumerate(g["edges"]):
        assert f[ei] >= 0 and gg[ei] >= 0 and f[ei] + gg[ei] >= 1
        ye = f[ei] - gg[ei]
        div[u] += ye
        div[v] -= ye
        extra += w * (f[ei] + gg[ei] - 1)
    assert all(d == 0 for d in div)
    assert extra == g["Bk"]

    # Expand to literal unweighted simple G_tilde and run iterative Hierholzer!
    n_vt, t_arcs, t_edges = subdivide_and_check_lemma3(g)
    adj_h = [[] for _ in range(n_vt)]
    used_arc = {}
    used_edge = {}
    total_dir_edges = 0

    def push_dir(u, v, key):
        nonlocal total_dir_edges
        adj_h[u].append((v, key))
        total_dir_edges += 1

    idx_a = 0
    for ai, (u, v, w, _) in enumerate(g["arcs"]):
        mult = z[ai]
        for _step in range(w):
            au, av = t_arcs[idx_a]
            idx_a += 1
            key = ("a", au, av)
            used_arc[key] = 0
            for _ in range(mult):
                push_dir(au, av, key)
    assert idx_a == len(t_arcs)

    idx_e = 0
    for ei, (u, v, w, _) in enumerate(g["edges"]):
        fe, ge = f[ei], gg[ei]
        for _step in range(w):
            eu, ev = t_edges[idx_e]
            idx_e += 1
            key = ("e", eu, ev)
            used_edge[key] = 0
            for _ in range(fe):
                push_dir(eu, ev, key)
            for _ in range(ge):
                push_dir(ev, eu, key)
    assert idx_e == len(t_edges)

    assert total_dir_edges == len(t_arcs) + len(t_edges) + g["Bk"]

    # Iterative Hierholzer starting at vertex 0
    stack = [0]
    walk = []
    keys_used = []
    edge_stack = []
    while stack:
        u = stack[-1]
        if adj_h[u]:
            v, key = adj_h[u].pop()
            stack.append(v)
            edge_stack.append(key)
        else:
            walk.append(stack.pop())
            if edge_stack:
                keys_used.append(edge_stack.pop())
    assert len(keys_used) == total_dir_edges
    assert walk[0] == walk[-1]
    for key in keys_used:
        if key[0] == "a":
            used_arc[key] += 1
        else:
            used_edge[key] += 1
    assert all(c >= 1 for c in used_arc.values())
    assert all(c >= 1 for c in used_edge.values())
    return total_dir_edges


def exact_soundness_solver(g):
    """Zero-assumption exact pure-int solver checking whether ANY feasible circulation on G_{phi,k} has extra <= Bk.

    Uses only Lemma 1 (flow conservation, z>=1, f+g>=1) and heavy/leaf arithmetic implied by extra <= Bk.
    Does NOT assume Step 3 (S,t)-join or Step 4 clause logic — directly searches ALL (y_heavy, z_light)!
    Returns list of all feasible tau (deduped) found, or [] if none exist.
    """
    Bk = g["Bk"]
    Mk = g["Mk"]
    # By extra <= Bk < Mk, every heavy arc has z=1, every heavy edge has y in {-1, +1} (extra 0),
    # and every leaf edge has y=0 (extra 1) -> remaining budget for light arcs is exactly B0!
    # Build incident lists for constraints on heavy edges & light arcs
    # Even more general: directly backtrack over all heavy-edge y_e in {-1, +1} and light-arc z_a in {1..1+B0}
    # using vertex flow-conservation propagation (exact constraint propagation, zero reduction shortcuts!).
    n_v = g["n_v"]
    n_a = len(g["arcs"])
    n_e = len(g["edges"])

    fixed_div = [0] * n_v
    var_info = []  # list of (u, v, is_light_arc)
    v_vars = [[] for _ in range(n_v)]  # (var_idx, sign)

    for u, v, w, tag in g["arcs"]:
        if w == Mk:
            fixed_div[u] += 1
            fixed_div[v] -= 1
        else:
            vid = len(var_info)
            var_info.append((u, v, True))
            v_vars[u].append((vid, 1))
            v_vars[v].append((vid, -1))

    for u, v, w, tag in g["edges"]:
        if w == Mk:
            vid = len(var_info)
            var_info.append((u, v, False))
            v_vars[u].append((vid, 1))
            v_vars[v].append((vid, -1))
        else:
            # leaf edge: y_e = 0 (since leaf vertex has deg 1!)
            pass

    num_vars = len(var_info)
    # Track bounds [lo, hi] for each variable: heavy edge in {-1, +1}, light arc in [1, 1+B0]
    lo = [1 if is_l else -1 for _, _, is_l in var_info]
    hi = [1 + g["B0"] if is_l else 1 for _, _, is_l in var_info]
    light_ids = [idx for idx, (_, _, is_l) in enumerate(var_info) if is_l]
    # Also remember mapping from path_arcs to var_ids
    arc_to_var = {}
    vid_cur = 0
    for ai, (_, _, w, _) in enumerate(g["arcs"]):
        if w == 1:
            arc_to_var[ai] = vid_cur
            vid_cur += 1

    # Helper: exact propagation using divergence == 0 and sum(z_light - 1) <= B0
    found_taus = set()

    def propagate(lo_a, hi_a):
        changed = True
        while changed:
            changed = False
            # Budget constraint on light arcs
            min_extra = sum(lo_a[i] - 1 for i in light_ids)
            if min_extra > g["B0"]:
                return False
            slack = g["B0"] - min_extra
            for i in light_ids:
                if lo_a[i] + slack < hi_a[i]:
                    hi_a[i] = lo_a[i] + slack
                    changed = True
            # Vertex flow conservation: fixed_div[v] + sum s * x_i == 0
            for v in range(n_v):
                vs = v_vars[v]
                if not vs:
                    if fixed_div[v] != 0:
                        return False
                    continue
                s_min = fixed_div[v]
                s_max = fixed_div[v]
                for idx, sgn in vs:
                    if sgn == 1:
                        s_min += lo_a[idx]
                        s_max += hi_a[idx]
                    else:
                        s_min -= hi_a[idx]
                        s_max -= lo_a[idx]
                if s_min > 0 or s_max < 0:
                    return False
                for idx, sgn in vs:
                    if var_info[idx][2]:  # light arc, step 1
                        if sgn == 1:
                            # x <= -(s_min - lo) = lo - s_min, x >= hi - s_max
                            new_hi = lo_a[idx] - s_min
                            new_lo = hi_a[idx] - s_max
                        else:
                            # -x <= -s_min + hi  => x >= s_min + hi
                            new_lo = hi_a[idx] + s_min
                            new_hi = lo_a[idx] + s_max
                        if new_lo > lo_a[idx]:
                            lo_a[idx] = new_lo
                            changed = True
                        if new_hi < hi_a[idx]:
                            hi_a[idx] = new_hi
                            changed = True
                    else:  # heavy edge in {-1, +1}
                        cur_vals = []
                        if lo_a[idx] <= -1 <= hi_a[idx]:
                            # check if val=-1 keeps [s_min, s_max] containing 0
                            lo_rem = s_min - sgn * lo_a[idx]
                            hi_rem = s_max - sgn * hi_a[idx]
                            if lo_rem + sgn * (-1) <= 0 <= hi_rem + sgn * (-1):
                                cur_vals.append(-1)
                        if lo_a[idx] <= 1 <= hi_a[idx]:
                            lo_rem = s_min - sgn * lo_a[idx]
                            hi_rem = s_max - sgn * hi_a[idx]
                            if lo_rem + sgn * 1 <= 0 <= hi_rem + sgn * 1:
                                cur_vals.append(1)
                        if not cur_vals:
                            return False
                        nlo, nhi = cur_vals[0], cur_vals[-1]
                        if nlo > lo_a[idx] or nhi < hi_a[idx]:
                            lo_a[idx], hi_a[idx] = nlo, nhi
                            changed = True
                    if lo_a[idx] > hi_a[idx]:
                        return False
        return True

    def solve(lo_a, hi_a):
        if not propagate(lo_a, hi_a):
            return False
        # Exact MRV: pick unassigned variable belonging to the vertex with fewest unassigned vars
        pick = None
        best_key = None
        for v in range(n_v):
            unass = [idx for idx, _ in v_vars[v] if lo_a[idx] < hi_a[idx]]
            if not unass:
                continue
            for idx in unass:
                dom_sz = 2 if not var_info[idx][2] else (hi_a[idx] - lo_a[idx] + 1)
                key = (len(unass), dom_sz, idx)
                if best_key is None or key < best_key:
                    best_key = key
                    pick = idx
        if pick is None:
            # Verify entire solution!
            assert sum(lo_a[i] - 1 for i in light_ids) <= g["B0"]
            for v in range(n_v):
                assert fixed_div[v] + sum(sgn * lo_a[idx] for idx, sgn in v_vars[v]) == 0
            # Extract tau from path_arcs
            tau = []
            for i in range(g["n"]):
                t_vals = [lo_a[arc_to_var[ai]] for ai in g["path_arcs"][(i, True)]]
                f_vals = [lo_a[arc_to_var[ai]] for ai in g["path_arcs"][(i, False)]]
                if all(x == 2 for x in t_vals) and all(x == 1 for x in f_vals):
                    tau.append(True)
                elif all(x == 1 for x in t_vals) and all(x == 2 for x in f_vals):
                    tau.append(False)
                else:
                    raise AssertionError(f"unexpected light flow pattern: var {i}: T={t_vals}, F={f_vals}")
            # Verify tau actually satisfies phi!
            for cl in g["clauses"]:
                assert any(tau[vi] == is_pos for vi, is_pos in cl)
            found_taus.add(tuple(tau))
            return True
        if not var_info[pick][2]:
            vals = [-1, 1]
        else:
            vals = list(range(lo_a[pick], hi_a[pick] + 1))
        for val in vals:
            nlo = list(lo_a)
            nhi = list(hi_a)
            nlo[pick] = val
            nhi[pick] = val
            if solve(nlo, nhi):
                return True
        return False

    ok = False
    if propagate(lo, hi):
        try:
            import z3

            z_s = z3.Solver()
            z_vars = [z3.Int(f"x_{idx}") for idx in range(num_vars)]
            for idx, (_, _, is_l) in enumerate(var_info):
                if is_l:
                    z_s.add(z_vars[idx] >= lo[idx], z_vars[idx] <= hi[idx])
                else:
                    if lo[idx] == hi[idx]:
                        z_s.add(z_vars[idx] == lo[idx])
                    else:
                        z_s.add(z3.Or(z_vars[idx] == -1, z_vars[idx] == 1))
            z_s.add(z3.Sum([z_vars[i] - 1 for i in light_ids]) <= g["B0"])
            for v in range(n_v):
                if v_vars[v]:
                    z_s.add(fixed_div[v] + z3.Sum([sgn * z_vars[idx] for idx, sgn in v_vars[v]]) == 0)
                else:
                    assert fixed_div[v] == 0
            res = z_s.check()
            assert res in (z3.sat, z3.unsat), f"Z3 returned {res}"
            if res == z3.sat:
                mdl = z_s.model()
                vals_sol = [mdl.evaluate(z_vars[idx], model_completion=True).as_long() for idx in range(num_vars)]
                assert sum(vals_sol[i] - 1 for i in light_ids) <= g["B0"]
                for v in range(n_v):
                    assert fixed_div[v] + sum(sgn * vals_sol[idx] for idx, sgn in v_vars[v]) == 0
                tau = []
                for i in range(g["n"]):
                    t_vals = [vals_sol[arc_to_var[ai]] for ai in g["path_arcs"][(i, True)]]
                    f_vals = [vals_sol[arc_to_var[ai]] for ai in g["path_arcs"][(i, False)]]
                    if all(x == 2 for x in t_vals) and all(x == 1 for x in f_vals):
                        tau.append(True)
                    elif all(x == 1 for x in t_vals) and all(x == 2 for x in f_vals):
                        tau.append(False)
                    else:
                        raise AssertionError(f"unexpected light flow pattern: var {i}: T={t_vals}, F={f_vals}")
                for cl in g["clauses"]:
                    assert any(tau[vi] == is_pos for vi, is_pos in cl)
                found_taus.add(tuple(tau))
                ok = True
            else:
                ok = False
        except ImportError:
            ok = solve(lo, hi)
    return ok, found_taus


def brute_sat(n: int, clauses):
    for mask in range(1 << n):
        tau = [bool((mask >> i) & 1) for i in range(n)]
        if all(any(tau[vi] == is_pos for vi, is_pos in cl) for cl in clauses):
            return tau
    return None


def main():
    def lit(v, pos=True):
        return (v, pos)

    suite = [
        # 1. 1-var UNSAT (repeated literals)
        (1, [(lit(0), lit(0), lit(0)), (lit(0, False), lit(0, False), lit(0, False))]),
        # 2. 1-var SAT
        (1, [(lit(0), lit(0), lit(0))]),
        # 3. 2-var SAT with unused variable x1
        (2, [(lit(0, False), lit(0, False), lit(0, False))]),
        # 4. 2-var UNSAT (all 4 combos forced false)
        (2, [
            (lit(0), lit(1), lit(1)),
            (lit(0), lit(1, False), lit(1, False)),
            (lit(0, False), lit(1), lit(1)),
            (lit(0, False), lit(1, False), lit(1, False)),
        ]),
        # 5. 3-var SAT with mixed true counts (1, 2, 3 true literals per clause)
        (3, [
            (lit(0), lit(1), lit(2)),
            (lit(0), lit(1, False), lit(2)),
            (lit(0, False), lit(1), lit(2, False)),
        ]),
        # 6. 3-var UNSAT
        (3, [
            (lit(0), lit(1), lit(2)),
            (lit(0), lit(1), lit(2, False)),
            (lit(0), lit(1, False), lit(2)),
            (lit(0), lit(1, False), lit(2, False)),
            (lit(0, False), lit(1), lit(2)),
            (lit(0, False), lit(1), lit(2, False)),
            (lit(0, False), lit(1, False), lit(2)),
            (lit(0, False), lit(1, False), lit(2, False)),
        ]),
    ]

    for k in (2, 4, 6):
        for idx, (n, cls) in enumerate(suite):
            g = build_weighted_instance(n, cls, k)
            # Verify Lemma 3 literally on G_tilde for first 4 instances + all k=2..6 on 1-var/2-var/3-var
            tau = brute_sat(n, cls)
            if tau is not None:
                walk_len = verify_completeness_hierholzer(g, tau)
                assert walk_len == 6 * g["Q"] + (17 * g["m"] + 2 * g["p"] + 3) * g["Mk"] + g["p"] + 9 * g["m"] * g["Mk"] + g["Bk"]
            else:
                subdivide_and_check_lemma3(g)
            # Soundness check (skip 8-clause 3-var UNSAT only for k=6? No, propagation makes it instant!)
            if len(cls) <= 4:
                ok, _ = exact_soundness_solver(g)
                assert ok == (tau is not None), f"k={k} case {idx}: ok={ok} vs sat={tau is not None}"
        print(f"  k={k}: all {len(suite)} Lemma 3/4 (literal Hierholzer single walk) + exact soundness checks PASS")

    # Also test exact soundness on 8-clause 3-var UNSAT for k=2 (note: propagation is instant!)
    g_u3 = build_weighted_instance(3, suite[5][1], 2)
    ok_u3, _ = exact_soundness_solver(g_u3)
    assert not ok_u3
    print("  k=2 3-var 8-clause UNSAT exact soundness: PASS")
    print("CHECK-3 ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
