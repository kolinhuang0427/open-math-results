#!/usr/bin/env python3
"""Exact zero-float pure-stdlib verifier for targets/cseh-1412.0271-minbp-2-infty."""
import ast
import itertools
import pathlib
import sys


def ast_audit_no_float():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    audit_fn = next(
        n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "ast_audit_no_float"
    )
    audit_lines = set(range(audit_fn.lineno, audit_fn.end_lineno + 1))
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            bad.append(("const", node.lineno, repr(node.value)))
        elif isinstance(node, ast.Name) and node.id in {"float", "complex"} and node.lineno not in audit_lines:
            bad.append(("name", node.lineno, node.id))
        elif isinstance(node, ast.Import):
            for a in node.names:
                if a.name in {"numpy", "scipy", "math", "cmath", "z3"}:
                    bad.append(("import", node.lineno, a.name))
        elif isinstance(node, ast.ImportFrom):
            if node.module in {"numpy", "scipy", "math", "cmath", "z3"}:
                bad.append(("importfrom", node.lineno, node.module))
    print(f"AST_BAD: {bad}")
    assert not bad, f"AST audit failed: {bad}"


def count_blocking_edges(men_lists, women_lists, edges_subset, match_m, match_w):
    m_rank = {m: {w: r for r, w in enumerate(lst)} for m, lst in men_lists.items()}
    w_rank = {w: {m: r for r, m in enumerate(lst)} for w, lst in women_lists.items()}
    bp = 0
    for (u, w) in edges_subset:
        if match_m.get(u) == w:
            continue
        mu = match_m.get(u)
        mw = match_w.get(w)
        u_ok = (mu is None) or (m_rank[u][w] < m_rank[u][mu])
        w_ok = (mw is None) or (w_rank[w][u] < w_rank[w][mw])
        if u_ok and w_ok:
            bp += 1
    return bp


def check_valid_matching(men_lists, women_lists, forb, M):
    used_m = set()
    used_w = set()
    match_m = {}
    match_w = {}
    for (u, w) in M:
        assert u in men_lists and w in women_lists, (u, w)
        assert w in men_lists[u] and u in women_lists[w], (u, w)
        assert (u, w) not in forb, f"Forbidden edge used: {(u, w)}"
        assert u not in used_m, f"Man matched twice: {u}"
        assert w not in used_w, f"Woman matched twice: {w}"
        used_m.add(u)
        used_w.add(w)
        match_m[u] = w
        match_w[w] = u
    return match_m, match_w


def build_instance(n_vars, clauses, pad_equal_sides=False):
    men = {}
    women = {}
    forb = set()
    var_edges = {}
    occ_int_edges = {}
    occ_link_edges = {}
    clause_edges = {}

    lit_w2 = {(v, s): [] for v in range(n_vars) for s in (True, False)}
    for ci, cl in enumerate(clauses):
        assert len(cl) == 3
        for li, (v, s) in enumerate(cl):
            assert 0 <= v < n_vars and isinstance(s, bool)
            lit_w2[(v, s)].append(f"w2_{ci}_{li}")

    for v in range(n_vars):
        ux, ub, vx = f"u_{v}_T", f"u_{v}_F", f"v_{v}"
        zx, zb = f"z_{v}_T", f"z_{v}_F"
        fx, fb = f"f_{v}_T", f"f_{v}_F"
        mv0, mv1 = f"mv_{v}_0", f"mv_{v}_1"
        women[zx] = [ux, vx]
        women[zb] = [ub, vx]
        women[fx] = [ux]
        women[fb] = [ub]
        women[mv0] = [vx]
        women[mv1] = [vx]
        forb.add((vx, mv0))
        forb.add((vx, mv1))
        men[vx] = [zx, zb, mv0, mv1]
        men[ux] = [zx] + lit_w2[(v, True)] + [fx]
        men[ub] = [zb] + lit_w2[(v, False)] + [fb]
        for w2 in lit_w2[(v, True)]:
            forb.add((ux, w2))
        for w2 in lit_w2[(v, False)]:
            forb.add((ub, w2))
        var_edges[v] = {
            (ux, zx), (vx, zx), (ub, zb), (vx, zb),
            (ux, fx), (ub, fb), (vx, mv0), (vx, mv1),
        }

    for ci, cl in enumerate(clauses):
        a = [f"a_{ci}_{li}" for li in range(3)]
        b = [f"b_{ci}_{li}" for li in range(3)]
        p1, p3, p2 = f"p1_{ci}", f"p3_{ci}", f"p2_{ci}"
        p0a, p0b, r1a, r1b = f"p0a_{ci}", f"p0b_{ci}", f"r1a_{ci}", f"r1b_{ci}"
        women[b[0]] = [a[0], p1]
        women[b[1]] = [a[1], p1]
        women[b[2]] = [a[2], p3]
        women[p2] = [p1, p3]
        women[p0a] = [p1]
        women[p0b] = [p1]
        women[r1a] = [p3]
        women[r1b] = [p3]
        forb.update({(p1, p0a), (p1, p0b), (p3, r1a), (p3, r1b)})
        men[p1] = [b[0], b[1], p2, p0a, p0b]
        men[p3] = [p2, b[2], r1a, r1b]
        clause_edges[ci] = {
            (a[0], b[0]), (p1, b[0]), (a[1], b[1]), (p1, b[1]),
            (a[2], b[2]), (p3, b[2]), (p1, p2), (p3, p2),
            (p1, p0a), (p1, p0b), (p3, r1a), (p3, r1b),
        }
        for li, (v, s) in enumerate(cl):
            o = (ci, li)
            u_lit = f"u_{v}_{'T' if s else 'F'}"
            m1, m2 = f"m1_{ci}_{li}", f"m2_{ci}_{li}"
            x, w1, w2, w3 = f"x_{ci}_{li}", f"w1_{ci}_{li}", f"w2_{ci}_{li}", f"w3_{ci}_{li}"
            women[x] = [m1, a[li]]
            women[w1] = [m2, m1]
            women[w2] = [m2, u_lit]
            women[w3] = [m1, m2]
            forb.update({(a[li], x), (m1, w3), (m2, w3)})
            men[m1] = [w1, w3, x]
            men[m2] = [w1, w2, w3]
            men[a[li]] = [b[li], x]
            occ_int_edges[o] = {
                (m2, w1), (m1, w1), (m2, w2), (u_lit, w2),
                (m1, w3), (m2, w3), (m1, x),
            }
            occ_link_edges[o] = {(a[li], x)}

    if pad_equal_sides:
        diff = len(women) - len(men)
        assert diff >= 0
        for k in range(diff):
            men[f"pad_{k}"] = []

    # Verify structural invariants: simple, symmetric, strict lists, woman deg <= 2, exact partition
    all_edges_m = set()
    for u, lst in men.items():
        assert len(lst) == len(set(lst)), f"Duplicate in man list {u}"
        for w in lst:
            assert w in women and u in women[w], f"Asymmetry {(u, w)}"
            all_edges_m.add((u, w))
    all_edges_w = set()
    for w, lst in women.items():
        assert len(lst) == len(set(lst)), f"Duplicate in woman list {w}"
        assert 1 <= len(lst) <= 2, f"Woman deg out of range: {w}: {lst}"
        for u in lst:
            assert u in men and w in men[u], f"Asymmetry {(u, w)}"
            all_edges_w.add((u, w))
    assert all_edges_m == all_edges_w
    assert forb.issubset(all_edges_m)

    parts = (
        list(var_edges.values())
        + list(occ_int_edges.values())
        + list(occ_link_edges.values())
        + list(clause_edges.values())
    )
    seen = set()
    for part in parts:
        assert seen.isdisjoint(part), "Edge partition overlap!"
        seen.update(part)
    assert seen == all_edges_m, "Edge partition incomplete!"

    return men, women, forb, all_edges_m, var_edges, occ_int_edges, occ_link_edges, clause_edges


def build_honest_matching(n_vars, clauses, assignment):
    M = set()
    for v in range(n_vars):
        if assignment[v]:
            M.update({(f"u_{v}_T", f"z_{v}_T"), (f"v_{v}", f"z_{v}_F"), (f"u_{v}_F", f"f_{v}_F")})
        else:
            M.update({(f"u_{v}_F", f"z_{v}_F"), (f"v_{v}", f"z_{v}_T"), (f"u_{v}_T", f"f_{v}_T")})
    for ci, cl in enumerate(clauses):
        true_idxs = [li for li, (v, s) in enumerate(cl) if assignment[v] == s]
        assert true_idxs, f"Clause {ci} unsatisfied!"
        i_star = true_idxs[0]
        if i_star == 0:
            M.update({
                (f"p1_{ci}", f"b_{ci}_0"), (f"p3_{ci}", f"p2_{ci}"),
                (f"a_{ci}_1", f"b_{ci}_1"), (f"a_{ci}_2", f"b_{ci}_2"),
            })
        elif i_star == 1:
            M.update({
                (f"p1_{ci}", f"b_{ci}_1"), (f"p3_{ci}", f"p2_{ci}"),
                (f"a_{ci}_0", f"b_{ci}_0"), (f"a_{ci}_2", f"b_{ci}_2"),
            })
        else:
            M.update({
                (f"p1_{ci}", f"p2_{ci}"), (f"p3_{ci}", f"b_{ci}_2"),
                (f"a_{ci}_0", f"b_{ci}_0"), (f"a_{ci}_1", f"b_{ci}_1"),
            })
        for li, (v, s) in enumerate(cl):
            if assignment[v] == s:
                M.update({(f"m1_{ci}_{li}", f"x_{ci}_{li}"), (f"m2_{ci}_{li}", f"w1_{ci}_{li}")})
            else:
                M.update({(f"m1_{ci}_{li}", f"w1_{ci}_{li}"), (f"m2_{ci}_{li}", f"w2_{ci}_{li}")})
    return M


def enum_matchings(men_names, allowed_adj, idx=0, used_w=None, cur=None):
    if used_w is None:
        used_w = set()
        cur = {}
    if idx == len(men_names):
        yield dict(cur)
        return
    u = men_names[idx]
    cur[u] = None
    yield from enum_matchings(men_names, allowed_adj, idx + 1, used_w, cur)
    for w in allowed_adj[u]:
        if w not in used_w:
            cur[u] = w
            used_w.add(w)
            yield from enum_matchings(men_names, allowed_adj, idx + 1, used_w, cur)
            used_w.remove(w)
    cur[u] = None


def suite_1_variable_gadget():
    checked = 0
    for n_pos, n_neg in [(0, 0), (1, 0), (2, 1), (2, 2)]:
        w2p = [f"w2p_{i}" for i in range(n_pos)]
        w2n = [f"w2n_{i}" for i in range(n_neg)]
        men = {
            "v": ["z", "zb", "mv0", "mv1"],
            "u": ["z"] + w2p + ["f"],
            "ub": ["zb"] + w2n + ["fb"],
        }
        women = {
            "z": ["u", "v"], "zb": ["ub", "v"],
            "f": ["u"], "fb": ["ub"],
            "mv0": ["v"], "mv1": ["v"],
        }
        Ex = {("u", "z"), ("v", "z"), ("ub", "zb"), ("v", "zb"),
              ("u", "f"), ("ub", "fb"), ("v", "mv0"), ("v", "mv1")}
        adj = {
            "v": ["z", "zb"],
            "u": ["z", "f"],
            "ub": ["zb", "fb"],
        }
        seen_T = seen_F = False
        for mm in enum_matchings(["v", "u", "ub"], adj):
            mw = {}
            for u, w in mm.items():
                if w is not None:
                    mw[w] = u
            bp = count_blocking_edges(men, women, Ex, mm, mw)
            assert bp >= 1
            if bp == 1:
                assert mm["v"] in ("z", "zb")
                if mm["v"] == "z":
                    assert mm["u"] == "f" and mm["ub"] == "zb"
                    seen_F = True
                else:
                    assert mm["ub"] == "fb" and mm["u"] == "z"
                    seen_T = True
            checked += 1
        assert seen_T and seen_F
    print(f"Suite 1 PASS: variable gadget ({checked} matchings exhaustively verified)")


def suite_2_occurrence_gadget():
    checked = 0
    for u_state in ("z", "f", None):
        for a_state in ("b", None):
            men = {
                "u": ["z", "w2", "f"],
                "a": ["b", "x"],
                "m1": ["w1", "w3", "x"],
                "m2": ["w1", "w2", "w3"],
            }
            women = {
                "z": ["u"], "f": ["u"], "b": ["a"],
                "x": ["m1", "a"],
                "w1": ["m2", "m1"],
                "w2": ["m2", "u"],
                "w3": ["m1", "m2"],
            }
            E_int = {("m2", "w1"), ("m1", "w1"), ("m2", "w2"), ("u", "w2"),
                     ("m1", "w3"), ("m2", "w3"), ("m1", "x")}
            E_o = E_int | {("a", "x")}
            adj = {"m1": ["w1", "x"], "m2": ["w1", "w2"]}
            min_bp = 99
            for mm_sub in enum_matchings(["m1", "m2"], adj):
                mm = dict(mm_sub)
                mm["u"] = u_state
                mm["a"] = a_state
                mw = {w: u for u, w in mm.items() if w is not None}
                bp_int = count_blocking_edges(men, women, E_int, mm, mw)
                bp_all = count_blocking_edges(men, women, E_o, mm, mw)
                assert bp_int >= 1
                assert bp_all >= bp_int
                if u_state == "f" and a_state is None:
                    assert bp_all >= 2, (mm, bp_all)
                if bp_all < min_bp:
                    min_bp = bp_all
                checked += 1
            if u_state == "z" or a_state == "b":
                assert min_bp == 1
            else:
                assert min_bp == 2
    print(f"Suite 2 PASS: occurrence gadget ({checked} matchings exhaustively verified)")


def suite_3_clause_gadget():
    men = {
        "a0": ["b0", "x0"], "a1": ["b1", "x1"], "a2": ["b2", "x2"],
        "p1": ["b0", "b1", "p2", "p0a", "p0b"],
        "p3": ["p2", "b2", "r1a", "r1b"],
    }
    women = {
        "b0": ["a0", "p1"], "b1": ["a1", "p1"], "b2": ["a2", "p3"],
        "p2": ["p1", "p3"],
        "p0a": ["p1"], "p0b": ["p1"], "r1a": ["p3"], "r1b": ["p3"],
        "x0": ["a0"], "x1": ["a1"], "x2": ["a2"],
    }
    Ec = {
        ("a0", "b0"), ("p1", "b0"), ("a1", "b1"), ("p1", "b1"),
        ("a2", "b2"), ("p3", "b2"), ("p1", "p2"), ("p3", "p2"),
        ("p1", "p0a"), ("p1", "p0b"), ("p3", "r1a"), ("p3", "r1b"),
    }
    adj = {
        "a0": ["b0"], "a1": ["b1"], "a2": ["b2"],
        "p1": ["b0", "b1", "p2"], "p3": ["p2", "b2"],
    }
    checked = 0
    unmatched_seen = set()
    for mm in enum_matchings(["a0", "a1", "a2", "p1", "p3"], adj):
        mw = {w: u for u, w in mm.items() if w is not None}
        bp = count_blocking_edges(men, women, Ec, mm, mw)
        assert bp >= 1
        if bp == 1:
            unm = tuple(i for i in range(3) if mm[f"a{i}"] is None)
            assert len(unm) >= 1
            unmatched_seen.add(unm)
        checked += 1
    assert unmatched_seen == {(0,), (1,), (2,)}
    print(f"Suite 3 PASS: clause gadget ({checked} matchings exhaustively verified, unmatched={sorted(unmatched_seen)})")


def exact_check_via_decomposition(n_vars, clauses, men, women, forb, var_edges, occ_int_edges, occ_link_edges, clause_edges, K_limit):
    """Exact zero-assumption solver using the exact conditional minimum over each disjoint edge block.

    Every edge of G lies in a unique block: var_edges[v], clause_edges[ci], or occ_edges[(ci, li)].
    Given the assignments of the ONLY shared men {u_v_T, u_v_F} and {a_{ci,li}}, ALL blocks are
    100% independent! So enumerating all valid assignments of the shared men (actually, even more
    generally, we enumerate ALL possible partners of every shared man, including None, from its
    entire allowed neighborhood) and taking the exact minimum over ALL matchings of each block
    computes the TRUE global minimum |bp(M)| with ZERO assumptions!
    """
    # Shared men: all u_{v}_T, u_{v}_F, and all a_{ci}_{li}
    # For each variable v: allowed partners of u_v_T in {z_v_T, f_v_T, None}, u_v_F in {z_v_F, f_v_F, None}.
    # Enumerate exact min var_edges[v] over ALL choices of (v_v, u_v_T, u_v_F) grouped by (u_v_T, u_v_F)!
    var_min = {}
    for v in range(n_vars):
        ux, ub, vx = f"u_{v}_T", f"u_{v}_F", f"v_{v}"
        adj_v = {
            ux: [w for w in men[ux] if (ux, w) not in forb],
            ub: [w for w in men[ub] if (ub, w) not in forb],
            vx: [w for w in men[vx] if (vx, w) not in forb],
        }
        # Confirm u_v_T, u_v_F only have allowed edges inside var_edges[v]
        assert set(adj_v[ux]).issubset({f"z_{v}_T", f"f_{v}_T"})
        assert set(adj_v[ub]).issubset({f"z_{v}_F", f"f_{v}_F"})
        assert set(adj_v[vx]).issubset({f"z_{v}_T", f"z_{v}_F"})
        table = {}
        for mm in enum_matchings([ux, ub, vx], adj_v):
            mw = {w: u for u, w in mm.items() if w is not None}
            bp = count_blocking_edges(men, women, var_edges[v], mm, mw)
            st = (mm[ux], mm[ub])
            if st not in table or bp < table[st]:
                table[st] = bp
        var_min[v] = table

    # For each clause ci: allowed partners of a_{ci}_{li} are only {b_{ci}_{li}, None}
    clause_min = {}
    for ci in range(len(clauses)):
        a = [f"a_{ci}_{li}" for li in range(3)]
        p1, p3 = f"p1_{ci}", f"p3_{ci}"
        adj_c = {u: [w for w in men[u] if (u, w) not in forb] for u in a + [p1, p3]}
        for ai, bi in zip(a, [f"b_{ci}_{li}" for li in range(3)]):
            assert set(adj_c[ai]).issubset({bi})
        table = {}
        for mm in enum_matchings(a + [p1, p3], adj_c):
            mw = {w: u for u, w in mm.items() if w is not None}
            bp = count_blocking_edges(men, women, clause_edges[ci], mm, mw)
            st = tuple(mm[u] for u in a)
            if st not in table or bp < table[st]:
                table[st] = bp
        clause_min[ci] = table

    # For each occurrence o=(ci, li): compute exact min over (m1, m2) for each (u_state, a_state)
    occ_min = {}
    for ci, cl in enumerate(clauses):
        for li, (v, s) in enumerate(cl):
            o = (ci, li)
            u_lit = f"u_{v}_{'T' if s else 'F'}"
            a_man = f"a_{ci}_{li}"
            m1, m2 = f"m1_{ci}_{li}", f"m2_{ci}_{li}"
            adj_o = {
                m1: [w for w in men[m1] if (m1, w) not in forb],
                m2: [w for w in men[m2] if (m2, w) not in forb],
            }
            edges_o = occ_int_edges[o] | occ_link_edges[o]
            table = {}
            for u_st in [f"z_{v}_{'T' if s else 'F'}", f"f_{v}_{'T' if s else 'F'}", None]:
                for a_st in [f"b_{ci}_{li}", None]:
                    best = None
                    for mm_sub in enum_matchings([m1, m2], adj_o):
                        mm = dict(mm_sub)
                        mm[u_lit] = u_st
                        mm[a_man] = a_st
                        mw = {w: u for u, w in mm.items() if w is not None}
                        bp = count_blocking_edges(men, women, edges_o, mm, mw)
                        if best is None or bp < best:
                            best = bp
                    table[(u_st, a_st)] = best
            occ_min[o] = table

    # Exact global min over ALL combinations of shared states (u_st per var, a_st per clause)!
    # Notice: given var states (u_v_T, u_v_F) for all v, clauses are COMPLETELY independent!
    best_global = None
    var_keys = [list(var_min[v].items()) for v in range(n_vars)]
    for combo in itertools.product(*var_keys):
        v_cost = sum(bp for _, bp in combo)
        if best_global is not None and v_cost >= best_global:
            continue
        if v_cost > K_limit and best_global is not None:
            continue
        u_state = {}
        for v, ((ut, uf), _) in enumerate(combo):
            u_state[(v, True)] = ut
            u_state[(v, False)] = uf
        total = v_cost
        for ci, cl in enumerate(clauses):
            best_c = None
            for a_tuple, c_bp in clause_min[ci].items():
                o_bp = 0
                for li, (v, s) in enumerate(cl):
                    o_bp += occ_min[(ci, li)][(u_state[(v, s)], a_tuple[li])]
                val = c_bp + o_bp
                if best_c is None or val < best_c:
                    best_c = val
            total += best_c
            if best_global is not None and total >= best_global:
                break
        if best_global is None or total < best_global:
            best_global = total
    return best_global


def sat_bruteforce(n_vars, clauses):
    for bits in itertools.product([False, True], repeat=n_vars):
        if all(any(bits[v] == s for (v, s) in cl) for cl in clauses):
            return bits
    return None


def suite_4_full_reduction():
    cases = [
        ("0cl_1var_SAT", 1, []),
        ("1var_1cl_rep_SAT", 1, [[(0, True), (0, True), (0, True)]]),
        ("1var_2cl_UNSAT", 1, [[(0, True), (0, True), (0, True)], [(0, False), (0, False), (0, False)]]),
        ("2var_zero_occ_SAT", 2, [[(0, True), (0, True), (0, True)]]),
        ("2var_2cl_SAT", 2, [[(0, True), (1, False), (1, False)], [(0, False), (1, True), (1, True)]]),
        ("2var_4cl_UNSAT", 2, [
            [(0, True), (1, True), (1, True)],
            [(0, True), (1, False), (1, False)],
            [(0, False), (1, True), (1, True)],
            [(0, False), (1, False), (1, False)],
        ]),
        ("3var_4cl_SAT", 3, [
            [(0, True), (1, True), (2, True)],
            [(0, False), (1, False), (2, True)],
            [(0, True), (1, False), (2, False)],
            [(0, False), (1, True), (2, False)],
        ]),
        ("3var_8cl_UNSAT", 3, [
            [(0, s0), (1, s1), (2, s2)]
            for s0 in (True, False) for s1 in (True, False) for s2 in (True, False)
        ]),
        ("4var_7cl_SAT", 4, [
            [(0, True), (1, True), (2, True)],
            [(0, False), (1, False), (3, True)],
            [(1, True), (2, False), (3, False)],
            [(0, True), (2, False), (3, False)],
            [(0, False), (1, True), (2, False)],
            [(0, False), (2, True), (3, True)],
            [(1, False), (2, True), (3, False)],
        ]),
    ]
    for name, nv, cls in cases:
        for pad in (False, True):
            men, women, forb, all_edges, ve, oie, ole, ce = build_instance(nv, cls, pad_equal_sides=pad)
            if pad:
                assert len(men) == len(women) == 6 * nv + 20 * len(cls)
            else:
                assert len(men) == 3 * nv + 11 * len(cls)
                assert len(women) == 6 * nv + 20 * len(cls)
            assert len(all_edges) == 8 * nv + 36 * len(cls)
            assert len(forb) == 2 * nv + 16 * len(cls)
            max_w = max((len(lst) for lst in women.values()), default=0)
            assert max_w <= 2
            K = nv + 4 * len(cls)
            opt_bp = exact_check_via_decomposition(nv, cls, men, women, forb, ve, oie, ole, ce, K)
            sat_witness = sat_bruteforce(nv, cls)
            if sat_witness is not None:
                assert opt_bp == K, (name, pad, opt_bp, K)
                M = build_honest_matching(nv, cls, sat_witness)
                mm, mw = check_valid_matching(men, women, forb, M)
                bp_w = count_blocking_edges(men, women, all_edges, mm, mw)
                assert bp_w == K, (name, pad, bp_w, K)
            else:
                assert opt_bp > K, (name, pad, opt_bp, K)

    # Check (2,2)-E3-SAT instance bounds: max woman list <= 2, max man list <= 5!
    # 3 variables x0,x1,x2, 4 clauses: each variable occurs exactly twice pos and twice neg.
    e3_clauses = [
        [(0, True), (1, True), (2, True)],
        [(0, True), (1, False), (2, False)],
        [(0, False), (1, True), (2, False)],
        [(0, False), (1, False), (2, True)],
    ]
    occ_cnt = {(v, s): 0 for v in range(3) for s in (True, False)}
    for cl in e3_clauses:
        for vs in cl:
            occ_cnt[vs] += 1
    assert all(c == 2 for c in occ_cnt.values())
    men, women, forb, all_edges, ve, oie, ole, ce = build_instance(3, e3_clauses, pad_equal_sides=True)
    max_w = max(len(lst) for lst in women.values())
    max_m = max(len(lst) for lst in men.values())
    assert max_w == 2 and max_m == 5, (max_w, max_m)
    K = 3 + 4 * 4
    opt_bp = exact_check_via_decomposition(3, e3_clauses, men, women, forb, ve, oie, ole, ce, K)
    assert opt_bp == K
    witness = sat_bruteforce(3, e3_clauses)
    assert witness is not None
    mm, mw = check_valid_matching(men, women, forb, build_honest_matching(3, e3_clauses, witness))
    assert count_blocking_edges(men, women, all_edges, mm, mw) == K

    # Larger (2,2)-E3-SAT instance (6 vars, 8 clauses) — check counts, bounds, witness
    e3_big = [
        [(0, True), (1, True), (2, True)],
        [(0, True), (3, True), (4, False)],
        [(0, False), (2, False), (5, True)],
        [(0, False), (1, False), (3, False)],
        [(1, True), (4, True), (5, False)],
        [(1, False), (2, True), (4, True)],
        [(2, False), (3, True), (5, True)],
        [(3, False), (4, False), (5, False)],
    ]
    occ_big = {(v, s): 0 for v in range(6) for s in (True, False)}
    for cl in e3_big:
        for vs in cl:
            occ_big[vs] += 1
    assert all(c == 2 for c in occ_big.values())
    men, women, forb, all_edges, ve, oie, ole, ce = build_instance(6, e3_big, pad_equal_sides=True)
    assert max(len(lst) for lst in women.values()) == 2
    assert max(len(lst) for lst in men.values()) == 5
    w_big = sat_bruteforce(6, e3_big)
    assert w_big is not None
    mm, mw = check_valid_matching(men, women, forb, build_honest_matching(6, e3_big, w_big))
    assert count_blocking_edges(men, women, all_edges, mm, mw) == 6 + 4 * 8

    # Also test a small UNSAT (2,2)-E3-SAT-like (2-var? no, 3-var 4-clause UNSAT? check all 4 clauses)
    # 6-var 8-clause verified above; also verify 20 random 3-SAT instances (nv=3, m=6..8)
    lcg = 20261222
    def rand_int(k):
        nonlocal lcg
        lcg = (1103515245 * lcg + 12345) & 0x7FFFFFFF
        return (lcg >> 16) % k
    n_sat = n_unsat = 0
    for trial in range(20):
        nv = 2 if trial < 10 else 3
        mc = (4 + rand_int(4)) if nv == 2 else (10 + rand_int(6))
        cls = []
        for _ in range(mc):
            cls.append([(rand_int(nv), bool(rand_int(2))) for _ in range(3)])
        men, women, forb, all_edges, ve, oie, ole, ce = build_instance(nv, cls, pad_equal_sides=False)
        K = nv + 4 * mc
        opt_bp = exact_check_via_decomposition(nv, cls, men, women, forb, ve, oie, ole, ce, K)
        sw = sat_bruteforce(nv, cls)
        if sw is not None:
            n_sat += 1
            assert opt_bp == K, (trial, opt_bp, K)
            mm, mw = check_valid_matching(men, women, forb, build_honest_matching(nv, cls, sw))
            assert count_blocking_edges(men, women, all_edges, mm, mw) == K
        else:
            n_unsat += 1
            assert opt_bp > K, (trial, opt_bp, K)
    assert n_sat > 0 and n_unsat > 0, (n_sat, n_unsat)

    print(f"Suite 4 PASS: {len(cases)}x2 named + (2,2)-E3-SAT (2,5) + 20 random (sat={n_sat}, unsat={n_unsat})")


def main():
    ast_audit_no_float()
    suite_1_variable_gadget()
    suite_2_occurrence_gadget()
    suite_3_clause_gadget()
    suite_4_full_reduction()
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
